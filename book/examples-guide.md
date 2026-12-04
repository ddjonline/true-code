# T.R.U.E. Code — Review Results & Example Guide

A field guide for turning the `demo/` code samples into worked examples in a
book built on `TRUE_Code.md`. It records the outcome of the skill's review
pass and maps every fixture to the principle it is meant to illustrate, so a
chapter can cite a specific file and line and know exactly what to point at.

- Code lives in `../demo/<language>/{good,bad}/`.
- The review oracle (what each file *should* trip) is
  `../test/expected-findings.md`.
- The deterministic harness is `../test/run.sh`.

---

## 1. The corpus at a glance

Each language solves one small task, with a `good` and `bad` version of the
same problem. That pairing is deliberate: the strongest book examples are the
"same task, two ways" contrasts.

| Language | Task | Primary lens | Good illustrates | Bad illustrates |
|---|---|---|---|---|
| Go | Average of a slice | **Reliable** | error instead of silent `NaN` | divide-by-zero → silent `NaN` |
| Java | Celsius ↔ Fahrenheit | **Thoughtful** | named constants, two clean methods | magic `mode` int, silent `return 0` |
| JavaScript | Percentage discount | **Reliable** | `RangeError` on invalid input | silent `0` for invalid price |
| Kotlin | Parse strings → ints | **Reliable** | `ParseResult` carrying failures | `!!` / uncaught parse crash |
| Python | Mean of numbers | **Reliable** | `ValueError` on empty | swallowed error → `0` |
| Rust | Integer division | **Reliable** | `Result<i64, DivisionError>` | panic on divide-by-zero |
| TypeScript | Shipping cost | **Thoughtful** | named thresholds, typed input | magic numbers, `any` |

Every one also carries secondary material in the other lenses; see §3.

---

## 2. Review results (this run)

The `true-code` skill was run in **review mode** (report only, no changes)
over all 25 fixture files.

- **Good fixtures:** 0 findings (all reviewed clean).
- **Bad fixtures:** 25 findings across 12 files; every planted flaw was
  surfaced under the intended lens.

Severity spread:

| Severity | Count |
|---|---|
| blocker | 1 |
| should fix | 20 |
| suggestion | 4 |

Grade against the answer key:

| File | Expected | Found | Result |
|---|---|---|---|
| go/bad/stats.go | R, U | R, U | ✓ |
| go/bad/stats_test.go | E | E | ✓ |
| java/bad/Convert.java | T, R, U, E | T, R, U, E | ✓ |
| javascript/bad/calc.mjs | R, U | R, U | ✓ |
| javascript/bad/calc.test.mjs | E | E | ✓ |
| kotlin/bad/Parse.kt | R, U, T | R, U, T | ✓ |
| kotlin/bad/ParseTest.kt | E | E | ✓ |
| python/bad/stats.py | R, U, T | R, U, T | ✓ |
| python/bad/test_stats.py | E | E | ✓ |
| rust/bad/lib.rs | R, U, E | R, U, E | ✓ |
| typescript/bad/shippingCost.ts | T, R, U | T, R, U | ✓ |
| typescript/bad/shippingCost.test.ts | E | E | ✓ |

**12/12 bad files matched in every expected lens; 0 false positives on good
files.**

---

## 3. Guide by principle

For each of the four lenses: the one question the essay says it owns, the
best good/bad examples to cite, and the specific signals to point at.

### Thoughtful — "Was this the right thing to build, and the right way to build it?"

Signs of this lens: magic numbers and invented APIs with no "why", reinventing
the standard library, building that doesn't match the codebase, or the
tempting first solution grabbed without asking what problem it solved.

**Best contrast — Java (`demo/java/`).**
- Bad (`bad/Convert.java:4-12`): direction encoded as a bare `int mode` (`1`/
  `2`); bare `9`, `5`, `32`; `calc`/`x` names. The one comment (`// mode: 1 = C
  to F, 2 = F to C`) is the only "why", and it lives next to the worst problem.
- Good (`good/TemperatureConverter.java`): the same numbers, but named
  (`FAHRENHEIT_RATIO`, `FAHRENHEIT_OFFSET`) and split into two methods whose
  names *are* the intent. Nothing to misuse.

**Other good Thoughtful examples:**
- TypeScript (`good/shippingCost.ts`): `FREE_SHIPPING_THRESHOLD` /
  `FLAT_SHIPPING_FEE` with a comment stating the units (minor currency).

**Other bad Thoughtful examples:**
- TypeScript (`bad/shippingCost.ts:5,8`): bare `5000` / `500` decisions with no
  name or "why".
- Python (`bad/stats.py:2-4`): reinvents the built-in `sum()` by hand.
- Kotlin (`bad/Parse.kt:4`): `ArrayList<Int>()` instead of idiomatic
  `mutableListOf`.

**Teaching note:** use the essay's "decision with no 'why'" phrasing — a bare
`86400` or `"status_7"` is a knot worth a closer look.

### Reliable — "Does it behave correctly, every time?"

Signs: swallowed errors, fallbacks that return a plausible-but-wrong result,
missing handling of empty/weird/huge input, and panics at the boundary. The
"looks like success" failure is the highest-severity one here.

**Best contrast — Java (`demo/java/`).**
- Bad (`bad/Convert.java:12`): an unknown `mode` silently returns `0.0` — a
  *plausible temperature*, not an error. This is the essay's "looks like
  success" trap, and the run graded it **blocker**.
- Good (`good/TemperatureConverter.java`): by removing the `mode` int entirely,
  the unknown-mode state cannot be reached, so there is nothing to silently
  default.

**The empty-input family (great for a table or side-by-side):**
- Go (`bad/stats.go:9`): empty slice → `0/0` → silent `NaN`. Good
  (`good/stats.go`) returns an error.
- Python (`bad/stats.py:7-8`): `except ZeroDivisionError: return 0`. Good
  (`good/stats.py`) raises `ValueError` with a message.
- Rust (`bad/lib.rs:2`): `a / b` panics. Good (`good/lib.rs`) returns
  `Result<i64, DivisionError>`.

**Boundary validation (money, so higher stakes):**
- JavaScript (`bad/calc.mjs:2-3`): `p <= 0` returns `0`, `d` unvalidated. Good
  (`good/applyDiscount.mjs`) throws `RangeError` on negative/non-integer/out-of-
  range input and rounds savings to a whole minor unit.
- Rust (`good/lib.rs`) also returns `Err(DivisionError::Overflow)` for
  `i64::MIN / -1`, the one other input where integer division panics.
- Kotlin (`bad/Parse.kt:6`): `x!!` NPE / `toInt()` crash aborts the whole list.
  Good (`good/ParseIntegers.kt`) returns a `ParseResult` carrying both the valid
  values and the invalid positions.
- TypeScript (`bad/shippingCost.ts:1-8`): `any` + no validation → negative or
  `NaN` subtotal yields a plausible `500` fee. Good validates and rejects.

**Teaching note:** map these to the essay's "what if?" six — empty, huge,
weird, slow/gone, twice, fails halfway — one code block per question.

### Understandable — "Can a person follow it?"

Signs: vague names (`process`, `calc`, `data`, `temp`), names that lie, one
function doing several jobs, comments that restate the "what" instead of the
"why".

**The naming gallery (nearly every bad file):**
- `process`/`d`/`t`/`x` → `go/bad/stats.go`
- `calc`/`p`/`d` → `javascript/bad/calc.mjs`
- `calcCost`/`x`/`m` (plus `any`) → `typescript/bad/shippingCost.ts`
- `calc`/`x` → `java/bad/Convert.java:5`
- `parse`/`s`/`r`/`x` → `kotlin/bad/Parse.kt`
- `process`/`data`/`x` → `python/bad/stats.py`
- `a`/`b` → `rust/bad/lib.rs:1`

**Best single contrast — Go:**
- Bad (`bad/stats.go:3-9`): `// process the data` restates the vague name.
- Good (`good/stats.go`): `Average(values []float64) (float64, error)` and a
  doc comment explaining the empty-slice decision — the "why".

**Teaching note:** cite the essay's `calculateShippingCost` vs. `process`
paragraph word-for-word; the Go pair is the cleanest illustration of "a good
name saves a comment."

### Evaluated — "Can we prove it?"

Signs: no tests for behavior that matters; tests that cannot fail; tests that
lock in the wrong answer; tests that only cover the happy path; low-value
tests that only turn a dashboard green.

**The "cannot fail" family (all three do the same thing):**
- `go/bad/stats_test.go:6` — `process(...)` with no assertion.
- `kotlin/bad/ParseTest.kt:8` — `parse(...)` with no assertion.
- `rust/bad/lib.rs:11` — `divide(10, 2)` with no assertion.

**The "locks in the bug" example (strongest single file in this lens):**
- `python/bad/test_stats.py:5` — `assert process([]) == 0` encodes the silent
  default *as if it were correct*, so the exact bug ships with a passing test.

**The "happy path only" family (false confidence):**
- `javascript/bad/calc.test.mjs:5-6` — only `calc(1000, 10) == 900`; the broken
  cases are never exercised.
- `typescript/bad/shippingCost.test.ts:4-5` — one assertion under the misleading
  name "returns a number".

**Missing tests:**
- `java/bad/Convert.java` — a conversion (and its silent-default fallback) has
  no test file at all.

**Good counter-examples (point at these for "what a real test looks like"):**
- All seven `good/` test files assert behavior, are deterministic, and cover
  the edge cases their function cares about (empty input, invalid input,
  round-trips, thresholds). `go/good/stats_test.go` and
  `python/good/test_stats.py` are the tightest references.

**Teaching note:** apply the essay's two test questions verbatim — *"if this
fails, will it tell me something I actually care about?"* and *"if I refactor
without changing behavior, does it break anyway?"*.

---

## 4. Suggested book pairings

For a chapter-per-principle structure, these same-task pairs give the most
mileage per page:

| Chapter (principle) | Lead example | Supporting examples |
|---|---|---|
| Thoughtful | Java temperature pair | TypeScript shipping, Python mean |
| Reliable | Go average pair | Python mean, Rust divide, JS discount, Kotlin parse |
| Understandable | Go naming pair | JS, TS, Kotlin naming galleries |
| Evaluated | Python "locks in the bug" | Go/Kotlin/Rust no-assert, JS/TS happy-path, Java missing |

The seven good files collectively also form a small "here is what it looks like
when all four hold at once" appendix.

---

## 5. Keeping this guide in sync

`test/expected-findings.md` and this guide describe the *same* corpus. If a
fixture changes:

1. Update the `../demo/<language>/... ` file.
2. Update `../test/expected-findings.md` to match the new planted flaw.
3. Re-run `../test/run.sh` to confirm the corpus is still valid.
4. Update the affected §3 entry here.
5. Update every listing in `manuscript/` that quotes the file (search for its
   path), plus any line references in the surrounding prose.

The review is a judgment call, not a script; the answer key records *which
lens and concern* should surface, not the exact wording.
