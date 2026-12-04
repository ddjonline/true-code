# Appendix A: Seven True Boards

The chapters each looked at the good examples through one lens at a time. This appendix puts all seven back together and asks the question from Chapter 2 of each one: does it hold up from all four angles at once?

Each entry lists the files, the task, and a short note on each lens. The full listings are in the chapters, so this appendix points to them instead of repeating them.

When the demo code was reviewed for this book (Appendix B), all seven good examples came back with no findings. At the end of this appendix, I'll explain why two of them were changed after that review anyway, because even true boards have knots.

## Go: average of a slice

**Files:** `demo/go/good/stats.go`, `demo/go/good/stats_test.go` (Listings 4.2 and 6.11)

- **Thoughtful.** It solves the actual problem, an average, and makes a deliberate, documented decision about the one case with no answer.
- **Reliable.** An empty slice returns an error instead of `NaN`. The `(float64, error)` signature follows Go's own convention.
- **Understandable.** `Average(values)` reads naturally at the call site. The doc comment spends its words on the *why*.
- **Evaluated.** A table-driven test with named cases, a floating-point tolerance, clear failure messages, and a separate test for the error.

## Java: temperature conversion

**Files:** `demo/java/good/TemperatureConverter.java`, `demo/java/good/TemperatureConverterTest.java` (Listings 3.2 and 6.10)

- **Thoughtful.** Two operations, two methods. Named constants. No dial to set wrong.
- **Reliable.** The unknown-mode state from the bad version cannot exist.
- **Understandable.** `celsiusToFahrenheit(reading)` needs no comment.
- **Evaluated.** Freezing and boiling points anyone can check from memory, plus a round trip test that checks the two methods agree.

## JavaScript: percentage discount

**Files:** `demo/javascript/good/applyDiscount.mjs`, `demo/javascript/good/applyDiscount.test.mjs` (Listing 4.7)

- **Thoughtful.** Money in whole minor units, documented, with an explicit rounding rule for fractional savings. Returns the original, discounted, and savings amounts, so callers don't recompute them.
- **Reliable.** Both inputs validated against their documented ranges, including rejecting fractional prices. A `RangeError` names the bad value.
- **Understandable.** `applyDiscount(price, percentOff)`, with a JSDoc block stating units, ranges, and what it throws.
- **Evaluated.** The ordinary case, the zero-percent edge, rounding, and invalid inputs on both parameters.

## Kotlin: parsing strings to integers

**Files:** `demo/kotlin/good/ParseIntegers.kt`, `demo/kotlin/good/ParseIntegersTest.kt` (Listing 4.9)

- **Thoughtful.** It chose to report partial failure instead of throwing, and explained why in the doc comment. Idiomatic `mutableListOf` and `toIntOrNull`.
- **Reliable.** One bad entry no longer loses the batch. `trim()` forgives stray whitespace. The non-nullable input type rules out `null` at compile time.
- **Understandable.** `ParseResult(values, invalid)` says exactly what comes back.
- **Evaluated.** Valid input, an invalid entry with its reported position, and the empty list.

## Python: mean of numbers

**Files:** `demo/python/good/stats.py`, `demo/python/good/test_stats.py` (Listings 3.6 and 6.2)

- **Thoughtful.** Uses the built-in `sum()` instead of reinventing it. The module docstring states its whole philosophy in one line: "fail loudly instead of guessing."
- **Reliable.** An empty list raises `ValueError` with a clear message.
- **Understandable.** `mean(values)`, with type hints and a docstring that documents what it raises and why.
- **Evaluated.** Ordinary case, single value, and the empty case, using `math.isclose` for the floating-point comparison.

## Rust: integer division

**File:** `demo/rust/good/lib.rs` (Listings 4.5 and 6.6)

- **Thoughtful.** Failure is part of the contract: `Result<i64, DivisionError>`, with a named error type callers can match on.
- **Reliable.** Division by zero and overflow (`i64::MIN / -1`) both return `Err` instead of panicking.
- **Understandable.** `numerator` and `denominator`, and doc comments on the function and the error type.
- **Evaluated.** Ordinary division, the truncation behavior a newcomer might not expect, the zero divisor, and the overflow case.

## TypeScript: shipping cost

**Files:** `demo/typescript/good/shippingCost.ts`, `demo/typescript/good/shippingCost.test.ts` (Listings 3.4 and 6.9)

- **Thoughtful.** Named threshold and fee, units stated, the boundary chosen explicitly (`>=`).
- **Reliable.** Real types instead of `any`, plus a runtime check for non-finite or negative subtotals.
- **Understandable.** The signature alone, `shippingCost(subtotal: number, isMember: boolean)`, tells you how to use it.
- **Evaluated.** The test names read like the business rule, and one of them sits exactly on the threshold.

## Even true boards have knots

The review in Appendix B graded all seven of these clean, and it was right about everything it was looking for. But while this book was being written, a closer read turned up two real flaws in the good examples that the review had missed. Both have since been fixed, and the listings in the chapters show the fixed versions. I want to record them here anyway, because how they were missed is more instructive than the flaws themselves.

### The Rust divide could still panic

The first line of `demo/rust/good/lib.rs` promises to report errors "instead of panicking." The original version checked for a zero denominator and nothing else. But `i64::MIN / -1` also panics in Rust, in every build mode, because the true answer is one more than the largest `i64`. So the promise was broken by exactly one pair of inputs.

The fix uses `checked_div`, adds a `DivisionError::Overflow` variant, and adds a regression test, `rejects_overflowing_division`. Chapter 4 walks through it.

### The JavaScript discount could return fractions of a cent

`demo/javascript/good/applyDiscount.mjs` promised that money "is never represented as a floating-point value." But the original version computed `(price * percentOff) / 100` and returned it as is, so `applyDiscount(999, 10)` gave `savings: 99.9` and `discounted: 899.1`. Whole cents in, fractional cents out.

The fix rounds the savings to the nearest whole cent (halves up), rejects non-integer prices with `Number.isInteger`, states the rounding rule in the doc comment, and adds a test, `rounds savings to a whole minor unit`. Chapter 4 walks through this one too, including the fact that the rounding rule is a business decision, not just a line of code.

### What they have in common

Neither flaw was in the code's main path. Both were in a *promise*: a doc comment that said more than the code guaranteed. The Rust comment promised "never panics," and the JavaScript comment promised "never fractional." In both cases the author was checking the inputs they had in mind, and the promise was about something slightly wider.

And both were missed by a careful review, which was looking hard at the planted flaws and found every one of them. That's normal. Every review, human or automated, is shaped by what it expects to find. It's why the questions in Chapter 7 are habits to practice rather than a checklist to finish, and why "does the code keep every promise its comments make?" is worth asking even of code that has already been called good.

A clean pass doesn't guarantee a true board. It just means nobody has found the knot yet.
