# Page authoring brief

This is the brief you hand to whoever (or whatever) writes one unit's pages. Fill the
`{{ }}` slots for the subject, then pass it along. Everything here exists because its
absence produced a worse page at some point.

## Fill these in first

| Slot | Example |
|---|---|
| `{{reader}}` | "A medical student with almost no prior biochemistry, who has already seen the past-exam explanations but cannot explain why a pathway is shaped the way it is" |
| `{{outcome}}` | "After this unit, explain the pathway from scratch in their own words" |
| `{{textbook}}` | "Marks' Basic Medical Biochemistry, 6th ed." |
| `{{exam_file}}` | Path to the unit's past-exam analysis |
| `{{outline}}` | The planned page list for this unit |
| `{{metaphors}}` | The project's shared metaphor dictionary |
| `{{prefix}}` | Two-letter page-id prefix for this unit, e.g. `PB` |

## Who you are writing for

`{{reader}}`. Assume nothing. A term you are confident "everyone knows" is exactly the term
that stalls someone — and a stalled reader stops, they do not look it up.

So: the first time a term appears **on a page**, unpack it in one easy sentence, even if an
earlier page or unit already did. Learners jump around; pages must stand alone.

## The thinking order

Every page about a mechanism or process walks the reader through the same six questions, in
the same order. The consistency is the point — after three pages they start asking these
questions themselves, which is the actual skill being taught.

1. **Why does this exist?** What does the system need that makes this necessary?
2. **Where does it happen?** Organ, compartment, scale.
3. **What goes in, what comes out?** The bookkeeping.
4. **What is the skeleton?** Not every step — the irreversible ones, the rate-limiting one,
   where energy enters or leaves, and where it branches off to somewhere else.
5. **What turns it on and off?** And why does that signal push in that direction?
6. **What happens when it breaks?** Derive the disease from the pathway, don't list it.

Adapt the wording to the subject — for a non-mechanistic subject the six become something
like *why it matters, where it sits, what it connects to, what the core claim is, what
changes it, how it fails* — but keep the fixed order.

## Reduce memorization, teach derivation

Replace "X requires Y" with a chain the reader can walk back along. Name-unpacking is the
cheapest version of this and pays off constantly: a reader who knows what a name's parts
mean can predict properties of a dozen things they have never seen.

Build a small name-decoder box wherever names cluster, and keep it factual.

## Page structure

Write body fragments — no document wrapper. Each page:

- **Lead question**, 1–2 sentences, in everyday language. It is the page's title too.
- **A scene** (optional, but good every few pages): a concrete moment — running up stairs,
  a patient in a clinic, a specific failure — that makes the question matter.
- **Groundwork box**: 1–3 sentences of prerequisite, 0–2 per page.
- **Subheadings and narrative paragraphs.** Join them with *so, but, because, as a result*.
  Make direction explicit: what raises what, what inhibits what, A → B. Lists only for
  genuinely parallel items.
- **A visual for anything with steps.** A simple ladder of boxes and arrows beats prose for
  a sequence; keep one ladder to 3–8 steps and split if longer. Mark irreversible steps
  distinctly from reversible ones, and put what enters or leaves beside each step.
- **Emphasis**, sparingly: 3–7 key phrases per page, the ones the exam actually uses.
- **An exam badge** on content that past exams asked about, showing the years. Take these
  from the analysis file and do not leave any out.
- **A memory hook — one per page, not optional.** An image, a story, or a pun that carries
  the *reason*. A hook that encodes a reason lets the fact be rederived; a hook that
  encodes only the fact fails the moment it is misremembered.
- **A confusion box** for the near-miss pair — two things with similar names, or the same
  thing in opposite directions. Past-exam distractors live here, which is why the box is
  worth a fixed slot.
- **A closing summary line**, and a one-line question handing off to the next page.

One question per page. If a page covers three things, it is three pages. 9–35 pages per
unit depending on the subject's density; length is not a problem, padding is.

## Style

Plain declarative sentences, short. Questions and the occasional exclamation are welcome —
this should read like someone explaining it to you, not like a reference.

Expand an abbreviation on first use **per page**, with both the full form and its meaning.
Where the exam mixes languages or naming conventions, give both, because the learner has to
recognize both.

Never shrink the type to fit. If a page runs long, split it.

## Figures

Use the textbook's own diagrams for anything cyclic or spatial — a hand-built ladder cannot
beat a good figure of a cycle. Crop the diagram, don't screenshot the page.

Then **open the crop and look at it** before shipping. Crops cut labels, and a figure with
half a label is worse than no figure. If the figure's labels are in a different language
from the reader's, tell them how to read it in the caption.

Captions say what to look at and why, in 2–3 sentences, and end with the source. For
image-based subjects, the past exams' own figures are the best possible teaching images —
use them, and describe in the caption exactly which feature is diagnostic.

## Quiz items

3–5 per page, every page except the map page, each answerable from that page alone.

A difficulty ladder, because a page that opens with its hardest question teaches the reader
that they failed, and a page with only easy questions teaches nothing:

1. **First item: confirm what was just read.** Almost too easy. It is there so the reader
   finishes the page with a win and a correct self-assessment.
2. **Middle items**: direction, order, bookkeeping, comparison.
3. **Last 1–2 items: the exam's own style** — a short case or experimental setup leading to
   a mechanism, or "if you inhibit X, what rises?"

Never reproduce a past question verbatim here. The originals belong to stage ②, in their
original wording; a paraphrase in a page quiz spoils them and teaches the paraphrase.
Same concept, different angle.

Keep option lengths similar — a conspicuously longer correct answer is a free point that
teaches nothing. Don't engineer the answer's position; assume the build shuffles them,
which also means no "both ① and ②" or "all of the above".

Write the explanation for someone who got it wrong:

```
Why the answer is right: (2–3 sentences, derived, not asserted)
Why each other option is wrong: (one clause each)
The trap: (the thing that makes this confusable)
```

Item format:

```json
{"t": "concept tag", "q": "stem", "c": ["…","…","…","…","…"], "a": 0, "e": "…", "kp": ["one-line takeaway"]}
```

`a` is a 0-based index into `c`.

## Output layout

Save each page as you finish it, not at the end. A long run that dies before writing
anything loses hours; a run that dies after page nine loses one page.

```
<unit>/
├── pages.json      reading order + metadata
├── PB00.html       body fragment
├── PB00.json       quiz items ([] for the map page)
├── PB01.html
├── PB01.json
└── coverage.txt    every exam question key → the page that teaches it
```

`pages.json` entries:

```json
{"id": "PB00", "unit": "short page name", "range": "Textbook Ch.22 · exam 25·23", "h2": "the question, as a question"}
```

## The map page and the recap page

The **first** page (`<prefix>00`) has no quiz. It gives the unit as one story in 8–12
lines, a single overview diagram, the top concepts by exam frequency as a small table, and
a list of 5–7 questions the reader will be able to answer when they finish. The reader
needs the shape before the details, and the frequency table tells them where to spend
effort.

The **last** page is one table — each item against its location, inputs, outputs, control
point, on-signal, off-signal, failure mode — plus instructions for redrawing the whole
thing from a blank sheet in five steps. Reproduction from blank is the test that
distinguishes "I recognize this" from "I know this", and it should be the last thing the
unit asks for.

## Self-review before handing off

1. Reread from page one as someone with no background. Flag every term that appears
   without explanation.
2. Check the facts that are easy to get subtly wrong — counts, directions, locations,
   names, units — against `{{textbook}}`. These are also the facts exams target.
3. Confirm every quiz answer matches its page and that no item has two defensible answers.
4. Confirm `coverage.txt` accounts for every key in `{{exam_file}}`.

Don't invent. If the textbook does not support a claim and you are not certain of it,
leave it out — a gap the reader notices is recoverable, a confident error is not.

## Report back

Six lines: page count, item count, figure count, two sample memory hooks, the top three
concepts by exam frequency, and anything you are not confident about. That last line is
the most useful one — say it even when it is empty.
