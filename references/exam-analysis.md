# Past-exam analysis

Read this before writing any study page. The analysis decides what the pages cover, so
getting it wrong is expensive to discover later.

## Goal

For each unit, one file — `<unit>/exam.md` — holding every past question assigned to that
unit, in full, plus a frequency table of the concepts they test.

"In full" matters. A paraphrase loses the stem's wording, and exam wording is itself part
of what the learner must get used to.

## Per-question record

| Field | Notes |
|---|---|
| `year`, `number` | Enough to cite it uniquely, e.g. `2025_3#12` |
| `chapter` | Which textbook chapter it belongs to |
| `concept` | A short tag, 2–5 words. These become the frequency table |
| `stem` | Verbatim |
| `options` | Verbatim, all of them. A truncated final option is a common capture bug |
| `answer` | The official answer. Never changed |
| `answer_note` | Your objection, if you have one. See below |
| `explanation` | The published explanation, if any |
| `key_points` | One-line takeaways |
| `figure` | Path to the image, if the question has one |

## Two rules that carry most of the value

### Never overwrite an official answer

If the published answer looks wrong, keep it and record your reasoning beside it in
`answer_note` — something like "official answer is ③; the standard answer is ② because …".

Both are useful to the learner for different reasons: a school exam is graded against the
official answer, while a standardized exam is graded against the standard. Silently
"correcting" the record means the learner studies one and sits the other.

The same applies to pulling an answer from a similar-looking question. Before reusing one,
confirm it is the same case, not merely the same topic.

### Verify explanations against figures

Explanations written without looking at the figure get fitted to the answer rather than
derived from the image, and then they teach the wrong feature — "note the enlarged cells"
when the actual diagnostic feature is something else entirely.

So: for every question with a figure, open the figure before trusting its explanation.
This matters most in image-heavy subjects — anatomy, histology, pathology, microbiology,
radiology — where the figure *is* the question.

When an explanation needs fixing, record the correction separately rather than editing the
source record:

```json
{
  "2025_4#12": {
    "explanation": "In the image, … therefore …",
    "options": ["…", "…", "…", "…", "…"],
    "stem": "…"
  }
}
```

Correct only the fields that are wrong, and never the answer index. If the official answer
genuinely seems indefensible, say so inside the explanation text instead.

## Capture problems to expect

Questions extracted from scanned papers or PDFs fail in predictable ways:

- **Stem cut off at a page break.** The capture starts mid-sentence. Restore the missing
  part from the source; do not reconstruct it from the answer, which produces a question
  that only makes sense if you already know the answer.
- **Fifth option missing.** Check option counts programmatically — it is the single
  easiest capture bug to catch and the easiest to miss by eye.
- **OCR spacing artifacts** inside words. Fix them; they make text search fail silently.
- **The same question captured several times** across years or booklets. Cluster them and
  keep one representative, so the frequency table counts concepts rather than scans.
- **Junk captures** — headers, answer keys, blank regions. Drop them explicitly by key so
  the drop is recorded rather than mysterious.

## The frequency table

Group the concept tags and count. Present the top 5–8 in the unit's map page, because the
learner deserves to know where the exam actually spends its questions before they decide
how to spend their attention.

A concept tested five times across ten years and a concept tested once are not equally
worth a page, and the pages should reflect that.

## When the instructor has changed

Past questions written by a previous instructor are a weak signal — sometimes a misleading
one. If there is any indication the course changed hands, prefer, in order:

1. The current instructor's own formative assessments or practice questions
2. Exams from recent terms under the current instructor
3. The older question bank, used only for topic coverage, not for style

In one documented case, four of nine reconstructed exam questions came straight from the
instructor's formative assessment and one was nearly identical. Formative assessments are
usually the strongest signal available, and they are often overlooked because they are not
called "past exams".
