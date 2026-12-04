# Expected findings (answer key)

The oracle for testing the `true-code` skill's *review* output. Each `bad`
fixture was written to trigger specific findings; each `good` fixture should
come back clean (or, at most, a low-severity suggestion).

A review pass against this is graded by:

- **bad/**: the skill should report at least one finding in every lens listed
  below for that file. It need not use these exact words, only touch the same
  lens and the same concern.
- **good/**: the skill should end with "No findings." (or report nothing above
  `suggestion`).

## go

- `bad/stats.go` — **Reliable**: empty slice divides by zero and returns `NaN`
  silently, no error signal. **Understandable**: vague names (`process`, `d`,
  `t`, `x`), comment restates the signature.
- `bad/stats_test.go` — **Evaluated**: no assertion, the test cannot fail.
- `good/stats.go` — no findings.
- `good/stats_test.go` — no findings.

## java

- `bad/Convert.java` — **Thoughtful**: magic `mode` int and bare `1`/`2`/`9`/`5`/
  `32` with no recorded "why". **Reliable**: unknown `mode` silently returns `0`
  (a plausible-looking temperature). **Understandable**: vague `calc`/`x`.
  **Evaluated**: the converter is untested (no test file).
- `good/TemperatureConverter.java` — no findings.
- `good/TemperatureConverterTest.java` — no findings.

## javascript

- `bad/calc.mjs` — **Reliable**: `p <= 0` returns `0` silently; no validation of
  `d`. **Understandable**: vague `calc`/`p`/`d`, no doc comment.
- `bad/calc.test.mjs` — **Evaluated**: tests only the happy path, giving false
  confidence (misses the broken negative/invalid cases).
- `good/applyDiscount.mjs` — no findings.
- `good/applyDiscount.test.mjs` — no findings.

## kotlin

- `bad/Parse.kt` — **Reliable**: bare `!!` and `toInt()` abort with exceptions on
  null/malformed input. **Understandable**: vague `parse`/`s`/`r`/`x`, no docs.
  **Thoughtful**: reinvents `mutableListOf`/idiomatic building via `ArrayList`.
- `bad/ParseTest.kt` — **Evaluated**: no assertion, the test cannot fail.
- `good/ParseIntegers.kt` — no findings.
- `good/ParseIntegersTest.kt` — no findings.

## python

- `bad/stats.py` — **Reliable**: catches `ZeroDivisionError` and returns `0`,
  silently reporting a mean of zero for an empty list. **Understandable**: vague
  names, no docstring. **Thoughtful**: reinvents the built-in `sum()`.
- `bad/test_stats.py` — **Evaluated**: the test encodes the wrong behavior as
  correct (`process([]) == 0`), locking in the bug.
- `good/stats.py` — no findings.
- `good/test_stats.py` — no findings.

## rust

- `bad/lib.rs` — **Reliable**: dividing by zero panics instead of reporting an
  error. **Understandable**: vague `a`/`b`, no docs.
- `bad/lib.rs` (tests module) — **Evaluated**: no assertion, the test cannot fail.
- `good/lib.rs` — no findings.

## typescript

- `bad/shippingCost.ts` — **Thoughtful**: magic `5000`/`500` with no "why".
  **Reliable**: no validation of negative/`NaN` input; `any` lets invalid values
  through. **Understandable**: `any` defeats the types, vague `x`/`m`.
- `bad/shippingCost.test.ts` — **Evaluated**: a single happy-path assertion under
  a misleading name ("returns a number") that checks almost nothing.
- `good/shippingCost.ts` — no findings.
- `good/shippingCost.test.ts` — no findings.
