# The five stages

The output of this method is not a document to read — it is a loop to work through. Each
stage exists because the stage before it leaves something undone, and the order is load-bearing.

```
⓪ skim ──► ① concept + quiz ──► ② past exams ──► ③ supplement ──► ④ weak points
                  ▲                                                      │
                  └──────────────────────────────────────────────────────┘
```

## ⓪ Skim

**What the learner does:** reads the whole unit end to end, 10–15 minutes, no questions.

**Why it is separate:** details land differently once there is a shape to hang them on.
Without the map, page 7 is a disconnected fact; with it, page 7 is a fact that fills a
known hole. This is also the cheapest stage to skip and the one whose absence is hardest
to attribute later.

**What it needs:** the map page, plus the pages rendered in reading order with the quizzes
suppressed.

## ① Concept + quiz

**What the learner does:** reads one page, answers its questions, and — before revealing
anything — writes down why they chose what they chose.

**Why the written reasoning matters:** reading produces a feeling of understanding that is
only weakly correlated with understanding. Committing a reason in writing turns that
feeling into something checkable, which is the whole mechanism. A learner who writes "I
picked B because the enzyme is in the mitochondria" and then reads that it is cytosolic
has learned something specific. A learner who just reads the explanation has learned that
the explanation sounded reasonable.

**What it needs:** per-page quiz items, a field for the learner's own reasoning captured
*before* the answer is shown, and the explanation revealed only after they commit.

Build this so the answer cannot be seen early. It is tempting to make it a convenience
toggle; don't.

## ② Past exams

**What the learner does:** re-solves the original questions they got wrong or flagged, in
the original wording, then the same concept as asked in other years.

**Why not paraphrases:** exam wording is itself an obstacle. Learners who can answer a
clean paraphrase and fail the original have a reading problem, not a knowledge problem, and
only the original exposes it. This is also why page quizzes must not reuse past questions —
doing so burns the one chance to test on the real thing.

**What it needs:** the verbatim stems, options, official answers and explanations from the
analysis; the learner's previous answers so the wrong and flagged ones can be served first;
and a grouping by concept so other years' versions follow.

## ③ Supplement

**What the learner does:** asks for an explanation of whatever is still unclear.

**Why it is a stage and not an afterthought:** pages necessarily leave things implicit, and
the learner is the only one who knows which implicit thing broke for them. Giving this a
named slot in the loop changes "I'll look that up sometime" into a step they complete.

**What it needs:** a way to ask in context — on the page, about the specific sentence —
rather than as a separate conversation that has to re-establish what is being asked about.

## ④ Weak points

**What the learner does:** practices only concepts missed twice or more.

**Why twice:** once is noise. A single miss can be a misread, a slip, or a genuine gap, and
sorting them costs more than it saves. Twice is a signal worth spending scarce review time
on.

**What it needs:** per-concept miss counts accumulated across stages ① and ②, and a way to
serve items filtered to concepts over the threshold.

## Carrying progress forward

Everything above depends on the learner's history surviving between sessions, so **item IDs
are a contract**. Once an ID is issued, changing it silently discards that item's history
and resets the learner's progress on it.

Compose IDs from things that don't change — subject tag, unit, kind, index — and when you
need to revise an item, revise its content and keep its ID.

The same holds for any spaced-repetition schema: model IDs, deck tags, field layouts. These
can be changed, but the cost is the learner's review schedule, which is usually the most
valuable thing in the system.
