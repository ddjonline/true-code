# T.R.U.E. Code (book draft)

The book-length version of [`../TRUE_Code.md`](../TRUE_Code.md). The essay
stays as the short form. This directory expands it chapter by chapter and works
the `demo/` code samples in as worked examples, selected and mapped using
[`examples-guide.md`](examples-guide.md).

## Status

First draft. Every chapter is written end to end, but none has had an
editing pass yet.

## Contents

| # | Chapter | File | Lead example |
|---|---|---|---|
| | Preface | [manuscript/00-preface.md](manuscript/00-preface.md) | |
| 1 | A True Piece of Lumber | [manuscript/01-a-true-piece-of-lumber.md](manuscript/01-a-true-piece-of-lumber.md) | |
| 2 | Four Ways to Read the Grain | [manuscript/02-four-ways-to-read-the-grain.md](manuscript/02-four-ways-to-read-the-grain.md) | Java `Convert` (trips all four) |
| 3 | Thoughtful | [manuscript/03-thoughtful.md](manuscript/03-thoughtful.md) | Java temperature pair |
| 4 | Reliable | [manuscript/04-reliable.md](manuscript/04-reliable.md) | Go average pair |
| 5 | Understandable | [manuscript/05-understandable.md](manuscript/05-understandable.md) | Go naming pair |
| 6 | Evaluated | [manuscript/06-evaluated.md](manuscript/06-evaluated.md) | Python "locks in the bug" |
| 7 | Reading the Grain Without the Years | [manuscript/07-reading-the-grain-without-the-years.md](manuscript/07-reading-the-grain-without-the-years.md) | TypeScript shipping, worked end to end |
| 8 | Reading the Grain When the Code Writes Itself | [manuscript/08-reading-the-grain-in-an-ai-world.md](manuscript/08-reading-the-grain-in-an-ai-world.md) | The `true-code` skill, quoted in full |
| 9 | Conclusion | [manuscript/09-conclusion.md](manuscript/09-conclusion.md) | |
| A | Seven True Boards | [manuscript/appendix-a-seven-true-boards.md](manuscript/appendix-a-seven-true-boards.md) | All seven `good/` files |
| B | About the Examples | [manuscript/appendix-b-about-the-examples.md](manuscript/appendix-b-about-the-examples.md) | Corpus, review results, harness |

## Conventions

- **Code is quoted, not copied.** Every listing is taken verbatim from
  `../demo/` and captioned with its path, for example
  `Listing 4.1 · demo/go/bad/stats.go`. The demo files are the source of
  truth. If a fixture changes, follow the sync steps in
  [`examples-guide.md` §5](examples-guide.md#5-keeping-this-guide-in-sync),
  then update every listing that quotes it (search the manuscript for the
  path).
- **The skill is quoted in full.** Chapter 8 (Listing 8.1) reproduces
  `../skill/true-code/SKILL.md` verbatim so readers can copy and adapt it. Any
  change to the skill must be copied into that listing, and the quoted rules
  and section map in the chapter checked against it.
- **Line references** in the prose (`Convert.java:12`) match the demo files as
  they are today.
- **Voice.** First person, plain words, the essay's woodworking and farm
  analogies. No em dashes. Hedge claims that come from experience ("in my
  experience") and state the ones that come from the code as plain fact.
- **One lens per chapter, overlap on purpose.** A file can show up in more than
  one chapter. Each chapter only discusses it through its own lens and points
  elsewhere for the rest.

## Open items

- **Gaps in the corpus.** The demo covers the "what if it's empty?" and "what
  if it's weird?" questions well, and "what if it fails halfway?" only
  loosely (Kotlin parse). There is no example yet for "huge," "slow or gone,"
  or "twice." Chapter 4 says so openly. New fixtures (for example a network
  fetch with a timeout, or an idempotent submit) would fill these.
- **Re-run the review.** `rust/good/lib.rs` (overflow on `i64::MIN / -1`) and
  `javascript/good/applyDiscount.mjs` (fractional minor units) were fixed after
  the review recorded in `examples-guide.md` §2. Chapter 4 and Appendix A
  describe the fixes. The review should be re-run on both to confirm they
  still come back clean. The Rust change has not been compiled locally (no
  toolchain installed).
- **Rounding rule.** The discount fix rounds savings to the nearest whole
  minor unit, halves up. Confirm that's the rule the book should model.
- **Front and back matter.** Title page, acknowledgments, further reading
  (Clean Code and others the essay nods to), index.
- **Build.** No build tooling yet. The chapters are plain Markdown so they can
  go through Pandoc, mdBook, or similar later.
