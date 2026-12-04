# Appendix B: About the Examples

This appendix explains where the code in this book comes from, how it was reviewed, and how to check it yourself.

## The corpus

All the listings come from the `demo/` directory in this book's repository. It holds seven languages. Each one solves one small task, twice: a `good/` version and a `bad/` version of the same problem.

| Language | Task | Primary lens | Good illustrates | Bad illustrates |
|---|---|---|---|---|
| Go | Average of a slice | Reliable | error instead of silent `NaN` | divide by zero, silent `NaN` |
| Java | Celsius and Fahrenheit | Thoughtful | named constants, two clean methods | magic `mode` int, silent `return 0` |
| JavaScript | Percentage discount | Reliable | `RangeError` on invalid input | silent `0` for invalid price |
| Kotlin | Parse strings to ints | Reliable | `ParseResult` carrying failures | `!!` and uncaught parse crash |
| Python | Mean of numbers | Reliable | `ValueError` on empty | swallowed error, returns `0` |
| Rust | Integer division | Reliable | `Result<i64, DivisionError>` | panic on divide by zero |
| TypeScript | Shipping cost | Thoughtful | named thresholds, typed input | magic numbers, `any` |

Every pair also has material for the other lenses. That's how the same files can appear in several chapters.

The layout is:

```text
demo/
  <language>/
    good/   code that should review cleanly
    bad/    code with deliberate flaws, one or more per lens
```

The files are deliberately small and self-contained so each pair isolates a narrow set of signals. The bad versions are realistic rather than nonsense. They compile and run, but they contain the kinds of flaws the book is about: swallowed errors, plausible-but-wrong defaults, vague names, magic numbers with no recorded "why," untested behavior, and tests that cannot fail.

## The answer key

`test/expected-findings.md` records which lens and which concern every file is supposed to trip. For example, for `java/bad/Convert.java` it lists all four lenses: the magic `mode` int (Thoughtful), the silent `return 0` (Reliable), the vague `calc` and `x` (Understandable), and the missing test file (Evaluated). For every good file, it says "no findings."

The answer key records *concerns*, not exact wording. A review counts as finding a flaw if it names the same lens and the same underlying problem, however it phrases it.

If you're using the demo for practice (Chapter 7), this is the file to check your notes against.

## How the examples were reviewed

The repository also contains an agent skill, `skill/true-code/SKILL.md` (introduced and quoted in full in Chapter 8), which gives an AI coding assistant instructions for reviewing code through the four T.R.U.E. lenses. It was run in **review mode** (report only, change nothing) over all 25 demo files, and the results were graded against the answer key.

The results:

- **Good files:** no findings on any of them.
- **Bad files:** 25 findings across 12 files. Every planted flaw was found, under the intended lens.

| Severity | Count |
|---|---|
| blocker | 1 |
| should fix | 20 |
| suggestion | 4 |

The one blocker was the silent `return 0` in `java/bad/Convert.java`, discussed in Chapters 2 and 4.

| File | Expected | Found | Result |
|---|---|---|---|
| `go/bad/stats.go` | R, U | R, U | ✓ |
| `go/bad/stats_test.go` | E | E | ✓ |
| `java/bad/Convert.java` | T, R, U, E | T, R, U, E | ✓ |
| `javascript/bad/calc.mjs` | R, U | R, U | ✓ |
| `javascript/bad/calc.test.mjs` | E | E | ✓ |
| `kotlin/bad/Parse.kt` | R, U, T | R, U, T | ✓ |
| `kotlin/bad/ParseTest.kt` | E | E | ✓ |
| `python/bad/stats.py` | R, U, T | R, U, T | ✓ |
| `python/bad/test_stats.py` | E | E | ✓ |
| `rust/bad/lib.rs` | R, U, E | R, U, E | ✓ |
| `typescript/bad/shippingCost.ts` | T, R, U | T, R, U | ✓ |
| `typescript/bad/shippingCost.test.ts` | E | E | ✓ |

Twelve out of twelve bad files matched in every expected lens, with no false positives on good files.

That's a good result, and I want to be careful about what it does and doesn't mean. It means the review found what it was told to look for. It doesn't mean the good files are flawless. After this review, two real flaws were found in good files it had graded clean (the Rust overflow and the JavaScript fractional cents), and both files were fixed. Appendix A describes them. A review, like a test suite, is only as strong as what it checks.

## Checking it yourself

The repository includes a small test harness that checks that the demo code and the skill document are in the shape the book describes.

On Linux or macOS:

```sh
./test/run.sh
```

On Windows, from `cmd.exe`:

```bat
test\run.bat
```

It checks that:

- The skill document exists and has a section for each of the four lenses.
- Every `demo/<language>/{good,bad}` folder has between one and three non-empty files.
- The examples that can run locally behave as the book says:
  - Python: the good mean is correct and rejects empty input; the bad one silently returns `0`.
  - JavaScript: `node --test` passes on *both* versions. The bad one passes because its test only covers the happy path, which is exactly the point of Chapter 6.
  - Java: the sources compile.
  - Go, Rust, Kotlin, and TypeScript: skipped when their toolchains aren't installed.

The script exits with an error if anything fails, so it can gate a CI step.

The behavioral review (running the skill and comparing its report to the answer key) is not a script. It's a judgment call, made by an agent or a person, which is fitting for a book that argues judgment can't be replaced by a checklist.

## Keeping the book and the code in sync

The demo files are the source of truth. Every listing in this book is quoted verbatim from them, and each listing's caption gives the path it came from. If a demo file changes:

1. Update the file in `demo/<language>/`.
2. Update `test/expected-findings.md` to match the new planted flaw.
3. Re-run `test/run.sh` to confirm the corpus is still valid.
4. Update the matching entry in `book/examples-guide.md`.
5. Update every listing in `book/manuscript/` that quotes the file, and any line references in the surrounding prose.

The same goes for the skill. Chapter 8 quotes `skill/true-code/SKILL.md` in full (Listing 8.1). If the skill changes, copy the new version into that listing, and check that the rules the chapter quotes and its section-by-section map still match.
