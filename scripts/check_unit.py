#!/usr/bin/env python3
"""Structural check for one study-loop unit directory.

Finds the mistakes that are tedious for a person to catch and trivial for a script:
missing files, malformed quiz items, answer indices out of range, unbalanced HTML,
and past-exam questions that no page claims to teach.

It deliberately checks nothing about whether the content is *true*. That is the
human's job, and the point of this script is to leave attention free for it.

Usage:
    python check_unit.py <unit-dir> [--exam-keys <file>] [--strict]

<unit-dir>      directory holding pages.json, <id>.html, <id>.json, coverage.txt
--exam-keys     file with one past-exam question key per line (e.g. "2025_3#12");
                coverage.txt is then required to account for every one of them
--strict        treat warnings as errors

Exit code is 0 when there are no errors.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

# Tags that never need a closing tag, so an unbalanced one is not a mistake.
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}

# A page is a fragment pasted into a template; a wrapper here breaks the build.
FORBIDDEN_WRAPPERS = {"html", "head", "body", "section", "doctype"}

ID_RE = re.compile(r"^[A-Za-z]{1,3}\d{2,3}$")
KEY_RE = re.compile(r"^\S+#\d+$")


class TagBalance(HTMLParser):
    """Reports unclosed and stray-closing tags with line numbers."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, int]] = []
        self.problems: list[str] = []
        self.wrappers: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in FORBIDDEN_WRAPPERS:
            self.wrappers.append(f"line {self.getpos()[0]}: <{tag}>")
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for unclosed, line in self.stack[i + 1:]:
                    self.problems.append(f"line {line}: <{unclosed}> never closed")
                del self.stack[i:]
                return
        self.problems.append(f"line {self.getpos()[0]}: </{tag}> with no opening tag")

    def finish(self) -> list[str]:
        for tag, line in self.stack:
            self.problems.append(f"line {line}: <{tag}> never closed")
        return self.problems


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, msg: str) -> None:
        self.errors.append(f"{where}: {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"{where}: {msg}")


def load_json(path: Path, rep: Report):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        rep.error(path.name, "missing")
    except json.JSONDecodeError as exc:
        rep.error(path.name, f"invalid JSON — {exc}")
    return None


def check_pages_index(unit: Path, rep: Report) -> list[dict]:
    pages = load_json(unit / "pages.json", rep)
    if pages is None:
        return []
    if not isinstance(pages, list) or not pages:
        rep.error("pages.json", "must be a non-empty list of page entries")
        return []

    seen: set[str] = set()
    for i, entry in enumerate(pages):
        where = f"pages.json[{i}]"
        if not isinstance(entry, dict):
            rep.error(where, "entry is not an object")
            continue
        for field in ("id", "unit", "h2"):
            if not str(entry.get(field, "")).strip():
                rep.error(where, f"'{field}' is missing or empty")
        if not str(entry.get("range", "")).strip():
            rep.warn(where, "'range' is empty — the source citation is how a reader "
                            "checks a claim, so it is worth filling in")
        pid = str(entry.get("id", ""))
        if pid:
            if pid in seen:
                rep.error(where, f"duplicate page id '{pid}'")
            seen.add(pid)
            if not ID_RE.match(pid):
                rep.warn(where, f"page id '{pid}' is not <prefix><number>, e.g. PB03")
        h2 = str(entry.get("h2", ""))
        if h2 and "?" not in h2:
            rep.warn(where, "'h2' is not phrased as a question — one question per page is "
                            "what keeps pages from sprawling")
    return pages


def check_page_html(path: Path, rep: Report) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        rep.error(path.name, "missing")
        return
    if not text.strip():
        rep.error(path.name, "is empty")
        return

    parser = TagBalance()
    try:
        parser.feed(text)
        parser.close()
    except Exception as exc:  # malformed beyond parsing
        rep.error(path.name, f"could not be parsed — {exc}")
        return
    for problem in parser.finish():
        rep.error(path.name, problem)
    for wrapper in parser.wrappers:
        rep.error(path.name, f"{wrapper} — pages are body fragments, not documents")

    if "font-size" in text:
        rep.warn(path.name, "sets font-size inline — shrinking type to fit is how a page "
                            "that should have been split stays one page")


def check_page_quiz(path: Path, rep: Report, *, is_map: bool) -> list[str]:
    items = load_json(path, rep)
    if items is None:
        return []
    if not isinstance(items, list):
        rep.error(path.name, "must be a list of quiz items")
        return []

    if is_map:
        if items:
            rep.warn(path.name, "the map page carries questions — it is meant to be read "
                                "before any testing, so this is usually a mistake")
        return []

    if not 3 <= len(items) <= 5:
        rep.warn(path.name, f"has {len(items)} items; 3–5 keeps the ladder from easy "
                            f"confirmation to exam style without padding")

    tags: list[str] = []
    for i, item in enumerate(items):
        where = f"{path.name}[{i}]"
        if not isinstance(item, dict):
            rep.error(where, "item is not an object")
            continue

        for field in ("q", "e"):
            if not str(item.get(field, "")).strip():
                rep.error(where, f"'{field}' is missing or empty")
        tag = str(item.get("t", "")).strip()
        if not tag:
            rep.error(where, "'t' (concept tag) is missing — weak-point tracking keys on it")
        else:
            tags.append(tag)

        choices = item.get("c")
        if not isinstance(choices, list) or len(choices) < 2:
            rep.error(where, "'c' must be a list of at least 2 options")
            continue
        if len(choices) not in (4, 5):
            rep.warn(where, f"has {len(choices)} options; most exams use 4 or 5")
        if any(not str(c).strip() for c in choices):
            rep.error(where, "an option is empty")

        answer = item.get("a")
        if not isinstance(answer, int) or isinstance(answer, bool):
            rep.error(where, "'a' must be an integer index into 'c' (0-based)")
        elif not 0 <= answer < len(choices):
            rep.error(where, f"'a' is {answer}, outside 0..{len(choices) - 1}")
        else:
            lengths = [len(str(c)) for c in choices]
            longest = max(lengths)
            if lengths[answer] == longest and longest > 1.6 * (
                sum(lengths) - longest
            ) / max(len(lengths) - 1, 1):
                rep.warn(where, "the correct option is conspicuously the longest — "
                                "that is a free point that teaches nothing")

        joined = " ".join(str(c).lower() for c in choices)
        for phrase in ("all of the above", "none of the above",
                       "both a and b", "both 1 and 2"):
            if phrase in joined:
                rep.error(where, f"option refers to other options ({phrase!r}); "
                                 f"options get shuffled, so this breaks")

        explanation = str(item.get("e", ""))
        if explanation and len(explanation) < 40:
            rep.warn(where, "explanation is very short — it is read by someone who got "
                            "the item wrong and needs the reasoning, not the answer")
    return tags


def check_coverage(unit: Path, page_ids: set[str], exam_keys: Path | None,
                   rep: Report) -> None:
    path = unit / "coverage.txt"
    if not path.exists():
        if exam_keys:
            rep.error("coverage.txt", "missing, but past-exam keys were supplied — "
                                      "coverage is what makes 'we covered the exam' checkable")
        return

    mapped: dict[str, str] = {}
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) < 2:
            rep.error("coverage.txt", f"line {n}: expected '<exam-key> <page-id|SKIP>'")
            continue
        key, target = parts[0], parts[1]
        if not KEY_RE.match(key):
            rep.warn("coverage.txt", f"line {n}: '{key}' is not of the form 2025_3#12")
        if key in mapped:
            rep.warn("coverage.txt", f"line {n}: '{key}' already mapped to {mapped[key]}")
        mapped[key] = target
        if target == "SKIP":
            if len(parts) == 2:
                rep.error("coverage.txt", f"line {n}: SKIP needs a reason after it")
        elif page_ids and target not in page_ids:
            rep.error("coverage.txt", f"line {n}: page '{target}' is not in pages.json")

    skips = sum(1 for t in mapped.values() if t == "SKIP")
    if mapped and skips > max(2, 0.1 * len(mapped)):
        rep.warn("coverage.txt", f"{skips} of {len(mapped)} questions are SKIPped — that "
                                 f"usually means the unit boundaries are wrong, not that "
                                 f"the questions are irrelevant")

    if exam_keys:
        try:
            wanted = {ln.strip() for ln in
                      exam_keys.read_text(encoding="utf-8").splitlines()
                      if ln.strip() and not ln.startswith("#")}
        except FileNotFoundError:
            rep.error(str(exam_keys), "missing")
            return
        for key in sorted(wanted - set(mapped)):
            rep.error("coverage.txt", f"past-exam question '{key}' is not mapped to any page")
        for key in sorted(set(mapped) - wanted):
            rep.warn("coverage.txt", f"'{key}' is mapped but not in the exam key list")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("unit", type=Path, help="unit directory")
    ap.add_argument("--exam-keys", type=Path, default=None,
                    help="file of past-exam question keys, one per line")
    ap.add_argument("--strict", action="store_true",
                    help="treat warnings as errors")
    args = ap.parse_args()

    unit: Path = args.unit
    if not unit.is_dir():
        print(f"error: {unit} is not a directory", file=sys.stderr)
        return 2

    rep = Report()
    pages = check_pages_index(unit, rep)
    page_ids = {str(p.get("id")) for p in pages if isinstance(p, dict) and p.get("id")}

    all_tags: list[str] = []
    for i, entry in enumerate(pages):
        if not isinstance(entry, dict):
            continue
        pid = str(entry.get("id", ""))
        if not pid:
            continue
        check_page_html(unit / f"{pid}.html", rep)
        all_tags += check_page_quiz(unit / f"{pid}.json", rep, is_map=(i == 0))

    stray = sorted(p.stem for p in unit.glob("*.html") if p.stem not in page_ids)
    for name in stray:
        rep.warn(f"{name}.html", "exists but is not listed in pages.json, so no reader "
                                 "will ever see it")

    check_coverage(unit, page_ids, args.exam_keys, rep)

    for warning in rep.warnings:
        print(f"warn   {warning}")
    for error in rep.errors:
        print(f"ERROR  {error}")

    n_items = len(all_tags)
    print(f"\n{len(pages)} pages, {n_items} quiz items, "
          f"{len(set(all_tags))} distinct concept tags, "
          f"{len(rep.errors)} errors, {len(rep.warnings)} warnings")

    if rep.errors or (args.strict and rep.warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
