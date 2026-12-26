---
name: study-loop
description: Build a staged self-study system ("study loop") from a textbook plus an archive of past exam questions — past-exam analysis, narrative study pages with per-page quizzes, and a five-stage review loop ending in targeted weak-point practice. Use this whenever someone wants to turn a textbook, lecture set, syllabus, or question bank into material they will actually work through: asks for a study guide, study book, revision material, exam prep, or question bank; wants past exam questions organized into something teachable; or asks how to study a subject where past exams exist (medical boards, licensing exams, finals, certification). Prefer it over writing a plain summary whenever the goal is to pass an exam rather than to read about a topic.
---

# Study Loop

A method for turning a textbook and a pile of past exam questions into study material
someone will finish. It was developed for medical school exam prep and has been used for
physiology, pathology, pharmacology, biochemistry, immunology and microbiology, but nothing
in it is specific to medicine — it works for any subject where past exams exist.

## Why this instead of a summary

A summary is organized around the material. This is organized around two things the
material does not know about: **what the exam actually asks**, and **what the learner
cannot yet do**. Those two constraints drive every decision below.

The failure mode this method exists to prevent: a learner reads a beautiful summary,
feels like they understood it, and then cannot answer a single exam question. The
countermeasure is that every page carries its own questions, and every past-exam concept
is traced to a page that teaches it.

## What you are building

```
source material                     output
─────────────────                   ──────
textbook chapters      ┐            unit pages (one question per page)
past exam archive      ├──────────► per-page quiz items
learner's wrong answers┘            a five-stage loop they work through
```

Three artifacts, in this order. Do not skip ahead — pages written before the exam
analysis will cover the wrong things, and the loop is meaningless without both.

## Inputs you need before starting

Ask for whatever is missing rather than guessing:

| Input | Why it matters | If absent |
|---|---|---|
| Textbook (PDF or named edition) | Source of truth for every claim | Write from standard knowledge, cite chapter not page, and say so |
| Past exam questions with official answers | Drives coverage and question style | The method still works but loses its main signal — say this plainly |
| The learner's own wrong/flagged answers | Turns a generic guide into a targeted one | Skip stage ④; everything else works |
| Who the learner is, and what they already know | Decides how much to explain | Ask. Guessing wastes the whole effort |

That last row is the one most often skipped and most expensive to get wrong. "A student
with almost no background in this subject" and "a student who has already seen the
material once and is now revising" produce completely different pages.

## The five stages

The output is not a document. It is a loop the learner moves through, and each stage
exists because the one before it leaves something undone.

| Stage | What the learner does | Why it is separate |
|---|---|---|
| ⓪ Skim | 10–15 min, whole unit, no questions | Builds a map first. Without it, every later page is context-free |
| ① Concept + quiz | Read one page, answer its questions, write their own reasoning before checking | Writing the reasoning down is what exposes a gap. Reading alone hides it |
| ② Past exams | Re-solve the original questions they got wrong, then the same topic from other years | The real questions, in the real wording. Your paraphrases are not a substitute |
| ③ Supplement | Ask for an explanation of anything still unclear | Catches what the pages left implicit |
| ④ Weak points | Practice only concepts missed twice or more | Spaced effort goes where it pays |

Stage ① asking the learner to commit an answer *before* revealing the explanation is the
single highest-value detail in this method. Preserve it in whatever you build.

See `references/loop-stages.md` for what each stage needs in the data.

## Step 1 — Analyze the past exams

For each unit, produce one analysis file holding every past question assigned to that
unit: year, number, textbook chapter, concept tag, full stem, options, official answer,
explanation, key points, and image path if any. Then a frequency table of concepts.

Two rules that are worth more than they look:

- **Never change an official answer.** If it looks wrong, keep it and record your
  objection beside it. School exams reward the official answer; standardized exams reward
  the standard. The learner needs to know both.
- **Verify the explanation against the image.** Explanations written without looking at
  the figure get retrofitted to the answer and teach the wrong feature. If a question has
  a figure, open it before trusting its explanation.

`references/exam-analysis.md` has the file format and the verification checklist.

## Step 2 — Plan units

Units follow the textbook's chapter order, because that order usually encodes
dependencies. Weight by exam frequency: a concept that appears five times gets more pages
than one that appears once. 9–35 pages per unit is the working range.

Write the plan down as a per-unit outline before any page is written. The outline can be
improved later, but nothing in it may be silently dropped.

## Step 3 — Write the pages

**One unit per agent, working in its own folder, saving each page as it finishes.** Parallel
agents are safe here because units do not share files. Incremental saving matters because
a long authoring run that dies at the end loses everything otherwise.

The page contract, in brief:

- **One question per page.** The page is titled with the question, opens with it, and
  closes by handing the next question to the next page. A page covering "three topics"
  should be three pages.
- **Narrative, not bullets.** Short paragraphs joined by causal connectives — *so, but,
  because, as a result*. State direction explicitly: what raises what, what inhibits what.
  Bullets only for genuinely parallel lists. This costs 1.3–1.7× the page count. Pay it.
- **Explain every term the first time it appears on that page**, even if an earlier unit
  explained it. Learners do not read in order.
- **One memory hook per page.** Not a mnemonic for its own sake — an image or a story that
  carries the *reason*, so the fact can be rederived rather than recalled.
- **3–5 quiz items per page**, answerable from that page alone, on a difficulty ladder:
  the first confirms what was just read, the last is written in the exam's own style.
- **Never reuse a past question verbatim in a page quiz.** The originals belong to stage ②.
  Same concept, different angle.

`references/page-authoring.md` is the full brief — read it before writing pages, and adapt
its `{{ }}` slots to the subject.

### The shared metaphor dictionary

If several agents write units in parallel, fix the analogies **before** they start and put
them in every brief. One unit calling a molecule "cash" while another calls it "a battery"
does more damage than no analogy at all. Write the dictionary once per project, keep it
short, and never revise it mid-project.

## Step 4 — Validate before reviewing

Run a structural check before reading anything. Machines are better at finding an
unbalanced tag, a quiz answer index out of range, or an uncovered exam question; your
attention should go to whether the explanation is true.

```bash
python scripts/check_unit.py <unit-dir> --exam-keys <analysis-dir>/keys.txt
```

Fix until it reports zero errors. Then do the content pass:

1. Reread from page one as a learner with no background. Flag any term that appears
   without explanation.
2. Check the facts that are easy to get subtly wrong — counts, directions, locations,
   names — against the textbook.
3. Confirm every quiz answer matches the page, and that no item has two defensible answers.

## Step 5 — The coverage contract

Every past question in the unit maps to the page that teaches its concept:

```
2025_3#12  PC04
2024_3#07  PC11
2022_3#19  SKIP  outside this unit's scope — belongs to the renal unit
```

`SKIP` is for genuine scope mismatches and should be rare. A unit with many SKIPs usually
means the unit boundaries are wrong, not that the questions are irrelevant.

This file is the method's main guarantee. Without it, "we covered the exam material" is a
feeling. With it, it is checkable.

## Pitfalls worth knowing in advance

| Pitfall | What to do |
|---|---|
| The instructor changed since the past exams were written | Prefer the current instructor's formative assessments and recent quarters over the old question bank |
| Explanation and official answer disagree | Keep the official answer, record the objection beside it, never silently "fix" it |
| Transcript or OCR errors in source material | Resolve against the textbook. If still unsure, leave it out rather than guess |
| A question's stem is cut off mid-capture | Restore it explicitly; do not infer the missing half from the answer |
| An authoring agent reports "terminated early" | Check its output folder first — usually the pages are written and only the final step died |
| Safety filter blocks a section | Do not retry the same text reworded. Split smaller; if still blocked, skip it and report |
| Files copied and renamed in bulk | Verify by opening content, not by filename. Off-by-one renames are silent and ruin a set |

## When someone asks for "more questions"

Add to the existing unit rather than regenerating it. Rebuilding is cheap; rewriting is
expensive. Keep item IDs stable — the learner's review history is keyed to them, and
changing an ID silently resets their progress.
