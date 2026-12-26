# study-loop

A [Claude Skill](https://code.claude.com/docs/en/skills) that packages a method for turning
a textbook plus a pile of past exam questions into study material someone will actually
finish.

It was built for medical school exam prep — physiology, pathology, pharmacology,
biochemistry, immunology, microbiology — but nothing in it is specific to medicine. It
works for any subject where past exams exist.

## The problem it addresses

A summary is organized around the material. This method is organized around two things the
material does not know about: **what the exam actually asks**, and **what the learner
cannot yet do**.

The failure mode it exists to prevent is familiar: you read a well-made summary, feel like
you understood it, and then cannot answer a single exam question. The countermeasures are
structural — every page carries its own questions, every past-exam concept is traced to a
page that teaches it, and the learner commits an answer in writing before seeing any
explanation.

## What it produces

```
textbook chapters      ┐            unit pages (one question per page)
past exam archive      ├──────────► per-page quiz items
the learner's mistakes ┘            a five-stage loop they work through
```

The five stages, each separate because the one before it leaves something undone:

| | Stage | What the learner does |
|---|---|---|
| ⓪ | Skim | 10–15 min, whole unit, no questions — builds the map first |
| ① | Concept + quiz | Read a page, answer, **write the reasoning before revealing anything** |
| ② | Past exams | Re-solve the originals they got wrong, in the original wording |
| ③ | Supplement | Ask for an explanation of what is still unclear |
| ④ | Weak points | Practice only concepts missed twice or more |

## Layout

```
study-loop/
├── SKILL.md                    the method
├── references/
│   ├── exam-analysis.md        building the past-exam record
│   ├── page-authoring.md       the brief you hand to a page author
│   └── loop-stages.md          what each stage needs in the data
├── scripts/
│   └── check_unit.py           structural validation, no dependencies
└── assets/
    └── example-unit/           a worked two-page unit that passes the checker
```

## Using it

Drop the folder into your skills directory — `~/.claude/skills/study-loop` for Claude Code,
or upload it where your client manages skills — and it will load when you ask for exam prep
material. Or just read `SKILL.md`; the method does not depend on any tooling.

The checker runs on its own:

```bash
python3 scripts/check_unit.py assets/example-unit --exam-keys assets/example-unit/exam-keys.txt
```

It finds the mistakes that are tedious for a person and trivial for a script — missing
files, answer indices out of range, unbalanced HTML, options that reference other options,
past-exam questions no page claims to teach. It deliberately checks nothing about whether
the content is *true*; that is the point, because it leaves your attention free for exactly
that.

## Two details worth stealing even if you ignore the rest

**Commit the reasoning before revealing the answer.** Reading produces a feeling of
understanding only weakly correlated with understanding. Writing down *why* you chose what
you chose turns that feeling into something checkable. Build it so the answer cannot be
seen early — it is tempting to make that a convenience toggle; don't.

**Keep item IDs stable.** Once an ID is issued, changing it silently discards that item's
review history. Revise an item's content and keep its ID.

## License

MIT. See [LICENSE](LICENSE).
