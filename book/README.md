# T.R.U.E. Code (book draft)

The book-length version of [`../TRUE_Code.md`](../TRUE_Code.md). The essay
stays as the short form. This directory expands it chapter by chapter and works
the `demo/` code samples in as worked examples, selected and mapped using
[`examples-guide.md`](examples-guide.md). It also introduces the `true-code`
agent skill and quotes it in full.

## Status

First draft, about 28,000 words across nine chapters, a preface, and two
appendices. Every chapter is written end to end. None has had an editing pass
yet.

## Layout

```text
book/
  AGENTS.md            working rules and the tone and voice guide; read first
  README.md            this file
  examples-guide.md    which demo file to cite for what, and the review results
  manuscript/          the chapters, in reading order
```

The book draws on three other parts of the repository, which stay the source
of truth:

| Source | Used for |
|---|---|
| [`../TRUE_Code.md`](../TRUE_Code.md) | The original essay. Its text is kept and expanded in Chapters 1 to 7 and 9. |
| [`../demo/`](../demo/) | Every code listing in Chapters 2 to 7 |
| [`../skill/true-code/SKILL.md`](../skill/true-code/SKILL.md) | Quoted in full in Chapter 8 (Listing 8.1) |
| [`../test/`](../test/) | The answer key and harness described in Appendix B |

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
| A | Seven True Boards | [manuscript/appendix-a-seven-true-boards.md](manuscript/appendix-a-seven-true-boards.md) | All seven `good/` files, and the two fixed after review |
| B | About the Examples | [manuscript/appendix-b-about-the-examples.md](manuscript/appendix-b-about-the-examples.md) | Corpus, review results, harness |

## Conventions

- **Listings are verbatim.** Every listing is copied exactly from its source
  file and captioned with its path, for example
  `Listing 4.1 · demo/go/bad/stats.go`. Excerpts give the line range in the
  caption. Listings are numbered by chapter (`4.1`, `4.2`, ...), and the prose
  refers to them by number.
- **The skill is quoted in full.** Chapter 8 reproduces `SKILL.md` verbatim as
  Listing 8.1 so readers can copy and adapt it, rather than just pointing to
  the file.
- **Line references** in the prose (`Convert.java:12`) match the source files
  as they are today.
- **Voice.** First person, conversational, quietly funny, with the essay's
  woodworking and farm analogies. The full guide, including punctuation rules
  and known drift in the current draft, is in [`AGENTS.md`](AGENTS.md).
- **One lens per chapter, overlap on purpose.** A file can show up in more than
  one chapter. Each chapter only discusses it through its own lens and points
  elsewhere for the rest.
- **Illustrations are labelled.** Anything that isn't quoted from a real file
  (for example the sample review report in Chapter 8) says so in the text.

## Keeping the book in sync

When a source file changes:

1. **Demo files:** follow
   [`examples-guide.md` §5](examples-guide.md#5-keeping-this-guide-in-sync),
   then update every listing that quotes the file (search the manuscript for
   its path), the line ranges in captions, and line references in the prose.
2. **The skill:** copy the new `SKILL.md` into Listing 8.1, then check that the
   rules Chapter 8 quotes and its section-by-section table still match.
3. **Install paths:** the install table in Chapter 8 is condensed from the
   top-level [`README.md`](../README.md). Update both together.

To confirm every listing still matches its source, and that no em dashes have
crept into the prose, run this from the repository root:

```sh
python3 - <<'EOF'
import re, glob
bad = n = 0
for f in sorted(glob.glob('book/manuscript/*.md')):
    t = open(f).read()
    for m in re.finditer(r'\*Listing ([\d.]+) · `([^`]+)`[^\n]*\*\n\n```\w*\n(.*?)```', t, re.S):
        n += 1
        if m.group(3) not in open(m.group(2)).read():
            bad += 1
            print("MISMATCH", f, "Listing", m.group(1), m.group(2))
    if '\u2014' in re.sub(r'```.*?```', '', t, flags=re.S):
        print("EM DASH", f)
print(n, "listings checked,", bad, "mismatches")
EOF
```

## Revision notes

- **First draft.** The essay was expanded into Chapters 1 to 7 and 9, the
  preface and both appendices were added, and the demo pairs were worked in
  following `examples-guide.md` §4.
- **Two good fixtures fixed.** Drafting Appendix A turned up two real flaws in
  `good/` files that the review had graded clean:
  - `demo/rust/good/lib.rs` panicked on `i64::MIN / -1`. It now uses
    `checked_div` and returns `DivisionError::Overflow`, with a regression
    test.
  - `demo/javascript/good/applyDiscount.mjs` returned fractional cents
    (`applyDiscount(999, 10)` gave `savings: 99.9`) despite its doc comment.
    It now rounds savings to a whole minor unit, halves up, rejects
    non-integer prices, and has tests for both.

  Chapters 4 and 6 show the fixed code, and Appendix A tells the story of how
  the flaws were missed. `examples-guide.md` §3 was updated to match.
  `../test/expected-findings.md` needed no change.
- **Chapter 8 added.** A new chapter on applying T.R.U.E. to AI-generated
  code, introducing the `true-code` skill and quoting it in full. The old
  Chapter 8 (Conclusion) became Chapter 9, and the preface, conclusion, and
  Appendix B were updated to point to it.

- **Voice guide added.** `AGENTS.md` sets out working rules and a tone and
  voice guide drawn from the essay, and lists places where the draft has
  drifted from the essay's style.

## Open items

- **Voice editing pass.** Work through "Known drift" in `AGENTS.md`.

- **Re-run the review.** The results in `examples-guide.md` §2 and Appendix B
  were recorded before the Rust and JavaScript fixes. Re-run the skill on both
  files to confirm they still come back clean, then update the results if
  anything changes.
- **Compile the Rust fix.** `demo/rust/good/lib.rs` hasn't been built or
  tested locally (no Rust toolchain installed). `test/run.sh` passes, but it
  skips Rust.
- **Rounding rule.** The discount fix rounds savings to the nearest whole
  minor unit, halves up. Confirm that's the rule the book should model.
- **Sample review report.** The `Convert.java` report in Chapter 8 is an
  illustration written to the skill's output rules. Consider replacing it with
  real output from a review run.
- **Gaps in the corpus.** The demo covers the "what if it's empty?" and "what
  if it's weird?" questions well, and "what if it fails halfway?" only
  loosely (Kotlin parse). There is no example yet for "huge," "slow or gone,"
  or "twice." Chapter 4 says so openly. New fixtures (for example a network
  fetch with a timeout, or an idempotent submit) would fill these.
- **Chapter 8 has no AI-specific fixtures.** Its patterns (invented APIs,
  tests changed to pass, overbuilding) are described in prose and tied back to
  existing listings. A pair of generated-versus-reviewed examples would
  strengthen it.
- **Front and back matter.** Title page, acknowledgments, further reading
  (Clean Code and others the essay nods to), index.
- **Build.** No build tooling yet. The chapters are plain Markdown so they can
  go through Pandoc, mdBook, or similar later.
