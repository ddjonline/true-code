# Chapter 4: Reliable

> Does it do the job correctly, every time, and fast enough to be useful?

**The question it owns:** *Does it behave correctly, every time?*

## More than the happy path

By reliable, I mean it gets the right answer, and keeps getting it. Getting the answer right once, for one scenario and one set of inputs, is the easy part. The harder part is building something that holds up over the long haul, at a reasonable speed, and that handles more than the "happy path." It takes time and discipline to plan for when things go wrong.

Take a piece of code whose job is to put a list of data in a certain order. I would want to know:

- Does it produce the correct results, and does it do so predictably every time it is given the same input?
- What happens when the input is invalid? Does the code handle it, or at least clearly tell the caller something went wrong?
- Does it still behave reasonably with a tiny list and with a huge one, or is it just a "works on my machine" solution?

Now picture the same code reading that list from a service over the network. What happens when the service is slow, or returns half the data, or is simply down? Does the code retry, fail loudly, or quietly return a wrong answer?

## The failure that looks like success

That last one worries me most, because it looks like success. Code that only handles the happy path tends to look fine until the first bad Friday night, and I have been paged for enough of those to spot the pattern now.

It is worth being precise about why the quiet failure is worse than the loud one. When code crashes, someone notices. There is a stack trace, an alert, an angry message in a chat channel. It is unpleasant, but the problem is visible, and visible problems get fixed. When code quietly returns a wrong answer, *nobody* notices. The wrong value flows downstream into a report, a database, an invoice, or another service's decision. By the time someone spots it, it may have been wrong for weeks, and now the job isn't fixing one function. It's finding and repairing everything that trusted it.

In this chapter's examples you will see the quiet failure in several costumes: a `NaN`, a `0`, a plausible temperature, a flat shipping fee. The costume changes. The shape is always the same: the code was asked a question it couldn't answer, and instead of saying so, it made something up.

## Same task, two ways: the average of nothing

Here is a small Go function that computes the average of a slice of numbers.

*Listing 4.1 · `demo/go/bad/stats.go`*

```go
package stats

// process the data
func process(d []float64) float64 {
	var t float64
	for _, x := range d {
		t += x
	}
	return t / float64(len(d))
}
```

Give it `[1, 2, 3]` and it returns `2`. Correct. Now ask the first of the "what if?" questions from Chapter 7: **what if it's empty?**

With an empty slice, `t` is `0` and `len(d)` is `0`, so line 9 computes `0.0 / 0.0`. In many languages that would crash. In Go, floating-point division by zero doesn't panic. It follows the IEEE 754 rules and produces `NaN`, "not a number." The function returns it, with no error, and carries on.

`NaN` is a particularly sneaky passenger. It doesn't look like an error. Any arithmetic you do with it produces more `NaN`, and every comparison with it is false, so `if avg > threshold` and `if avg <= threshold` are both false at once. An average of `NaN` that lands in a dashboard shows up as a blank or a broken chart. One that lands in a sort can scramble the order. One that is serialized to JSON may fail somewhere far away, in code that had nothing to do with averages.

*Listing 4.2 · `demo/go/good/stats.go`*

```go
// Package stats provides small helpers for summarizing slices of numbers.
package stats

import "fmt"

// Average returns the arithmetic mean of values.
//
// It reports an error for an empty slice instead of silently dividing by
// zero, so callers are forced to decide what "the average of nothing" means.
func Average(values []float64) (float64, error) {
	if len(values) == 0 {
		return 0, fmt.Errorf("stats: cannot average an empty slice")
	}

	sum := 0.0
	for _, v := range values {
		sum += v
	}
	return sum / float64(len(values)), nil
}
```

The math is identical. The difference is lines 11 to 13 and the return type. The function now returns `(float64, error)`, which is how Go says "this can fail." For an empty slice, it says so, with a message that names the package and the problem.

And the doc comment explains the *why*, which is the part I like best: "so callers are forced to decide what 'the average of nothing' means." That is exactly right. There is no correct average of an empty list. Maybe the caller wants to show "no data." Maybe they want to skip the row. Maybe, in their context, zero really is the right answer. The function can't know, so it doesn't guess. It hands the decision to the one place that has enough context to make it.

That is the core move of reliable code, and you will see it in every good example in this chapter: **when the code can't give a correct answer, it says so, clearly, and lets the caller decide.**

## The empty-input family

The Go pair is not alone. Three of the demo languages tackle almost the same problem, a calculation that can be asked to divide by nothing, and each bad version fails in a different way. Lined up together, they make a useful table.

| Language | Bad version, empty or zero input | What the caller sees | Good version |
|---|---|---|---|
| Go | `0.0 / 0.0` | `NaN`, no error | returns an `error` |
| Python | catches `ZeroDivisionError`, returns `0` | a mean of `0` | raises `ValueError` |
| Rust | `a / b` with `b == 0` | the program panics | returns `Err(DivisionError::ZeroDivisor)` |

Go fails silently by accident. Python fails silently *on purpose*, which is worse. Rust fails loudly, which is better than silently, but in the wrong way.

### Python: swallowing the error

You saw the Python version in Chapter 3. Here is the part that matters for reliability:

*Listing 4.3 · `demo/python/bad/stats.py` (lines 5 to 8)*

```python
    try:
        return total / len(data)
    except ZeroDivisionError:
        return 0
```

Python did the right thing here. It noticed the division by zero and raised an error. Then the author caught that error and replaced it with `0`. Someone saw the problem coming, and chose to hide it.

I understand the impulse. A crash in production is embarrassing, and `0` feels like a safe, neutral value. But `0` is not neutral for an average. It is a real number, and it means "these values balance out around zero." If this function feeds a report of average order sizes, a store with no orders this week now looks like a store whose orders averaged out to nothing. If it feeds an alert that fires when the average drops below some level, it will fire for every empty week, or someone will learn to ignore it.

The good version (Listing 3.6) does the opposite: `raise ValueError("mean of an empty sequence is undefined")`. Loud, specific, and impossible to mistake for a real result.

There is a second, quieter lesson in Listing 4.3. The `try` only wraps the division. If `data` is `None`, the loop on line 3 raises a `TypeError` before the `try` is ever reached. So this "safe" function isn't even consistently safe. It swallows one error and lets another through, depending on which line happens to trip. Error handling that only covers the one case the author pictured is a knot of its own.

### Rust: loud, but in the wrong way

*Listing 4.4 · `demo/rust/bad/lib.rs` (lines 1 to 3)*

```rust
pub fn divide(a: i64, b: i64) -> i64 {
    a / b
}
```

Rust is strict about integer division by zero: `divide(1, 0)` panics with "attempt to divide by zero." That's not silent, and I'll give it credit for that. But a panic in a library function is the caller's whole program stopping, not the caller getting a chance to handle the problem. The function signature, `-> i64`, promises an integer every time. It breaks that promise without warning.

*Listing 4.5 · `demo/rust/good/lib.rs` (lines 1 to 22)*

```rust
//! A deliberately tiny math helper that reports errors instead of panicking.

/// Divides `numerator` by `denominator`.
///
/// Dividing by zero, or dividing `i64::MIN` by `-1` (whose result does not
/// fit in an `i64`), is reported as an [`Err`] so callers decide how to
/// handle it, rather than the program panicking.
pub fn divide(numerator: i64, denominator: i64) -> Result<i64, DivisionError> {
    if denominator == 0 {
        return Err(DivisionError::ZeroDivisor);
    }
    numerator
        .checked_div(denominator)
        .ok_or(DivisionError::Overflow)
}

/// The reason [`divide`] rejected its input.
#[derive(Debug, PartialEq, Eq)]
pub enum DivisionError {
    ZeroDivisor,
    Overflow,
}
```

The return type is now `Result<i64, DivisionError>`, which makes the possibility of failure part of the function's contract. A Rust caller can't use the answer without first dealing with the chance that there isn't one. The compiler enforces that. The error is also a named type rather than a string, so callers can match on it.

This is the same move as the Go version, adjusted to the grain of the language. Go uses a second return value. Rust uses `Result`. Python uses an exception. The *idea* is identical in all three: don't pretend; tell the caller.

There is a second error in that enum, and it is worth a moment, because it is the kind of case that only turns up when you ask "what if it's weird?" on purpose. Zero is not the only denominator that makes Rust integer division panic. The smallest `i64` is `-9,223,372,036,854,775,808`. Divide it by `-1` and the true answer is one more than the largest `i64` can hold, so Rust panics with "attempt to divide with overflow," in every build mode. An earlier draft of this file checked only for zero and still made the "instead of panicking" promise in its first line. Nobody would hit it by accident. But this is a library function whose whole point is not to panic, and its inputs may come from users or other systems, which is exactly where someone will eventually send the one pair of numbers that breaks it.

The fix leans on the standard library rather than a hand-written check: `checked_div` returns `None` when the division would overflow (or divide by zero), and `ok_or` turns that `None` into a named error. The explicit zero check stays, so the two failures get two different names, and the caller can tell them apart.

## Plausible is the dangerous kind of wrong

Back to the Java converter from Chapter 2 for a moment. Here is the line that the book's review graded as the single **blocker** in the entire set of examples:

```java
        return 0;
```

It's line 12 of `demo/java/bad/Convert.java` (Listing 2.1). It runs whenever `mode` is anything other than `1` or `2`.

Why was this one rated worse than the Go `NaN`, or the Python `0`? Because of how plausible it is. A `NaN` at least looks strange if anyone prints it. A mean of `0` is suspicious for data that is always positive. But `0` degrees is an entirely ordinary temperature. It is the freezing point of water. It will pass every sanity check anyone would think to write. Nothing about it says "I am an error."

That is the rule of thumb I use for ranking these: **the more plausible the wrong answer, the more dangerous it is.** A wrong answer that looks wrong gets caught. A wrong answer that looks right gets trusted.

As we saw in Chapter 2, the good version doesn't fix this by validating `mode` more carefully. It removes `mode` altogether, so there is no wrong answer to give. When you can make the bad state impossible to reach, that is usually better than checking for it.

## Boundaries: where money comes in

The examples so far have been about math. The next few are about money, which raises the stakes, and about the *boundaries* of a function: the line where values from somewhere else come in. Validating input at those boundaries is one of the cheapest and most effective reliability habits there is.

### A discount that can make prices negative

*Listing 4.6 · `demo/javascript/bad/calc.mjs`*

```javascript
export function calc(p, d) {
  if (p <= 0) {
    return 0;
  }
  return p - (p * d) / 100;
}
```

This applies a percentage discount `d` to a price `p`. It has a check on line 2, which shows that the author thought about bad input. But look at what the check does and doesn't cover:

- A price of `0` returns `0`. That's actually correct.
- A price of `-5` also returns `0`. A negative price is a bug somewhere upstream, and this function hides it by turning it into a free item.
- `d` isn't checked at all. `calc(1000, 150)` returns `-500`. A 150% discount turns a $10 item into a $5 refund.
- `calc(NaN, 10)` returns `NaN`, because `NaN <= 0` is false, so the guard doesn't catch it.

You can run these yourself with Node, and they behave exactly as described. Every one of them is a quiet failure. None of them throws.

*Listing 4.7 · `demo/javascript/good/applyDiscount.mjs`*

```javascript
/**
 * Applies a percentage discount to a price.
 *
 * Prices are passed and returned in whole minor currency units (e.g. cents)
 * so money is never represented as a fractional value. Savings that land on
 * a fraction of a unit are rounded to the nearest whole unit, halves up.
 *
 * @param {number} price       Non-negative whole price in minor units.
 * @param {number} percentOff  Discount percentage, from 0 to 100 inclusive.
 * @returns {{ original: number, discounted: number, savings: number }}
 * @throws {RangeError} If price is not a non-negative integer or percentOff is out of range.
 */
export function applyDiscount(price, percentOff) {
  if (!Number.isInteger(price) || price < 0) {
    throw new RangeError(`price must be a non-negative integer in minor units, got ${price}`);
  }
  if (!Number.isFinite(percentOff) || percentOff < 0 || percentOff > 100) {
    throw new RangeError(`percentOff must be between 0 and 100, got ${percentOff}`);
  }

  const savings = Math.round((price * percentOff) / 100);
  return { original: price, discounted: price - savings, savings };
}
```

Both inputs are checked, and the checks match the documented rules exactly: price is a non-negative whole number of cents, discount is between 0 and 100. `Number.isInteger` catches `NaN`, `Infinity`, non-numbers, and fractional prices in one go, and `Number.isFinite` does the same job for the discount, which is allowed to be fractional (12.5% off is a real promotion). When the input is wrong, the function throws a `RangeError` whose message includes the bad value, so whoever reads the log knows exactly what went wrong and doesn't have to reproduce it to find out.

And notice the price of `0`. It's allowed: `0 < 0` is false, so a free item passes straight through and gets a discount of nothing. The bad version "handled" zero too, but by lumping it in with negative numbers. The good version handles it because it is a legitimate value.

The `Math.round` on the savings line is there because of a promise in the doc comment. Whole cents in doesn't guarantee whole cents out: ten percent of 999 cents is 99.9 cents. An earlier draft of this file made the "never a fractional value" promise but returned `savings: 99.9` and `discounted: 899.1` for exactly that input. The comment wasn't stale; it was true in the author's head, because the *inputs* were whole. Nobody had checked the outputs. The fix is partly code and partly a decision: what happens to the fraction? Here it rounds to the nearest cent, with halves going up. Another business might round in the customer's favor, or use banker's rounding. Whichever rule is chosen, it belongs in the doc comment and in a test, and now it is in both.

### Shipping, and the cost of `any`

In Chapter 3 we looked at the bare numbers in the TypeScript shipping function (Listing 3.3). Look at its first line again with reliability in mind:

```typescript
export function calcCost(x: any, m?: any): number {
```

TypeScript's whole purpose is to catch wrong types before the code runs. `any` switches that off. Anything can be passed in, and the compiler will say nothing. So, with no validation in the body:

- A negative subtotal, or `NaN`, isn't over `5000`, so it gets charged the flat `500` fee. A broken order gets a perfectly reasonable shipping charge, which is the most plausible kind of wrong.
- `m` is only checked for truthiness. A value like the string `"false"`, from a form field or a query string, is truthy, so the customer gets free shipping.

The good version (Listing 3.4) types both parameters (`subtotal: number, isMember: boolean`) so the compiler catches most of this before it ships, and then checks `Number.isFinite(subtotal) || subtotal < 0` at runtime for the values the types can't rule out. It's both belt and suspenders, but each one is doing a different job: the types protect the callers inside your codebase, and the runtime check protects you from the data that arrives from outside it.

### Parsing: one bad entry spoils the batch

*Listing 4.8 · `demo/kotlin/bad/Parse.kt`*

```kotlin
package demo

fun parse(s: List<String?>): List<Int> {
    val r = ArrayList<Int>()
    for (x in s) {
        r.add(x!!.toInt())
    }
    return r
}
```

This converts a list of strings to integers. Line 6 does two risky things at once. `x!!` tells Kotlin "trust me, this is never null," and throws a `NullPointerException` the moment it is. Then `toInt()` throws a `NumberFormatException` for anything that isn't a clean integer, including `"abc"`, `""`, and `" 7"` with a stray space.

The bigger problem is what happens to the rest of the list. If entry 9,999 out of 10,000 is malformed, the exception throws away all 9,998 good ones. The caller gets nothing, and the error message only tells them about the first bad entry. If they fix it and try again, they find out about the next one. It's the "what if it fails halfway?" question in miniature: halfway through the loop, it blows up, and all the work done so far is lost.

*Listing 4.9 · `demo/kotlin/good/ParseIntegers.kt`*

```kotlin
package demo

/**
 * The outcome of parsing a list of strings into integers.
 *
 * Carrying the invalid positions alongside the valid values lets callers
 * distinguish "all values parsed" from a partial failure, instead of having
 * to guess from an empty or short list.
 */
data class ParseResult(val values: List<Int>, val invalid: List<Int>)

/**
 * Converts each string in [input] into an integer.
 *
 * Blank or malformed entries are collected in [ParseResult.invalid] by their
 * original index rather than aborting the whole parse.
 */
fun parseIntegers(input: List<String>): ParseResult {
    val values = mutableListOf<Int>()
    val invalid = mutableListOf<Int>()

    input.forEachIndexed { index, raw ->
        val parsed = raw.trim().toIntOrNull()
        if (parsed != null) {
            values.add(parsed)
        } else {
            invalid.add(index)
        }
    }

    return ParseResult(values, invalid)
}
```

This one makes a different decision from the others in the chapter, and I think it's an equally good one. Instead of failing the whole call, it returns a `ParseResult` with two lists: the values that parsed, and the positions of the ones that didn't. `toIntOrNull()` replaces the throwing `toInt()`, `trim()` forgives the stray-space case, and the input type is `List<String>`, not `List<String?>`, so nulls are ruled out by the compiler before the function is ever called.

Is that "failing loudly"? Not quite, and that's the interesting part. Reliable doesn't always mean "throw." It means *don't hide the failure*. The doc comment says it plainly: the result lets callers "distinguish 'all values parsed' from a partial failure, instead of having to guess from an empty or short list." The failure is reported, in full, every bad position at once, and the caller decides whether a partial result is good enough. For a batch of user-entered data, that is often more useful than an exception.

The right choice between "throw" and "report" depends on the job. For a single value where no answer is meaningful (the average of nothing, division by zero), throwing or returning an error is usually right. For a batch where some answers are still useful, reporting can be better. Both are honest. Neither makes something up.

## The "what if?" questions, applied

Chapter 7 introduces six "what if?" questions you can ask of any code on purpose. Here is how the examples in this chapter line up against them:

| What if...? | Example in this chapter | What the bad version does | What the good version does |
|---|---|---|---|
| **it's empty?** | Go average (Listings 4.1, 4.2) | returns `NaN` | returns an error |
| | Python mean (Listing 4.3) | returns `0` | raises `ValueError` |
| | Rust divide (Listings 4.4, 4.5) | panics | returns `Err` |
| **it's weird?** | JS discount (Listings 4.6, 4.7) | negative price, `NaN`, 150% all slip through | `RangeError` with the bad value; fractions of a cent rounded |
| | Rust divide (Listing 4.5) | `i64::MIN / -1` panics | returns `Err(DivisionError::Overflow)` |
| | TS shipping (Listing 3.3) | `"false"` means free shipping | typed `boolean`, plus a runtime check |
| | Kotlin parse (Listings 4.8, 4.9) | `" 7"` and `null` crash | trims, and the type rules out `null` |
| **it fails halfway?** | Kotlin parse | one bad entry loses the whole batch | keeps the good values, reports the bad positions |
| **it's huge?** | *no example yet* | | |
| **it's slow or gone?** | *no example yet* | | |
| **it happens twice?** | *no example yet* | | |

I'm leaving those last three rows empty on purpose, rather than inventing examples to fill them. The demo code is a set of small, pure functions with no network, no database, and no shared state, and those three questions mostly live where those things are. They are real and important, especially "slow or gone": a network call with no timeout is one of the most common causes of the Friday night page I keep mentioning. But they deserve real examples, and those will come in a later revision.

## How to take it too far

A word of caution, though, because this principle is easy to take too far. Reliable does not mean "defend against everything."

I have seen code with retries wrapped in fallbacks wrapped in circuit breakers, with layers of abstraction and configuration built to survive failures that were never likely to happen. All that scaffolding is code too, and it has bugs of its own. Every extra layer is something else that can break, something else a reader has to understand, and something else that has to be tested. Sometimes the safety net is what ends up failing, and in ways that are much harder to diagnose than the original problem. A fence tall enough to keep out every conceivable animal also keeps you from getting your tractor through the gate.

The goal is to match the protection to the risk. Ask how likely a failure is, how bad it would be, and what the safeguard itself costs in complexity. If the mitigation is more fragile or harder to understand than the problem it guards against, congratulations, you have a more elaborate system. More reliable, maybe not. Handle the failures that are realistic and costly, fail loudly on the rest, and resist building for problems you only imagine. The simplest code that handles the risks you actually face is usually the most reliable code, because there is less in it to go wrong.

Look back at the good examples in this chapter with that in mind. Not one of them has a retry, a fallback value, a logging framework, a configuration flag, or a wrapper class. The Go version added three lines. The JavaScript version added two `if` statements. The Java version got *more* reliable by removing a parameter. That is what proportionate protection looks like for small functions. The protection is as small as the risk.

If I had to rank the four principles, this is the one I would put first. If the code doesn't work, there is really no point in asking whether it looks clean or is easy to understand. That said, the other three are what keep it working after the first release.

## Questions to carry

- What is the worst thing that happens if this goes wrong? Who notices, and how soon?
- When this code can't give a correct answer, does it say so, or does it make one up?
- How plausible is the wrong answer it would give? (The more plausible, the more dangerous.)
- Is input validated where it enters, at the boundary, with a message that names the bad value?
- Could the bad state be made impossible instead of checked for?
- Is the protection proportionate to the risk, or is the safety net more fragile than the thing it guards?
