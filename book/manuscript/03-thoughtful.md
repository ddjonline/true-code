# Chapter 3: Thoughtful

> Does this code show that someone stopped to understand what we're really trying to do, or did we just grab the first thing that worked?

**The question it owns:** *Was this the right thing to build, and the right way to build it?*

## The first thing that worked

We have all been there. The request needs to be done "yesterday," the pressure is on, and the temptation is to go with the first option that comes to mind (or the first search result, written, naturally, by someone who was also in a hurry). To be fair, the first option is sometimes the best one. But I always wonder whether the author and the team took the time to "move slow in order to move fast."

I have seen this play out many times. Someone pastes in a snippet to hedge against an edge case, or to satisfy the single sample input given in a sparse requirements document. The code works. It ships, and everyone moves on. Six months later it may still handle that one case, but it falls over on an input nobody thought about. The original author has long since moved on to "bigger and brighter things," and the poor person stuck debugging it has no idea why it was written that way. Nobody ever asked what realistic problems it was supposed to handle. It only had to meet a narrow set of requirements that have long since been forgotten.

On a farm, the equivalent is the fence post set wherever the auger happened to hit soft ground. It went in fast. It is also a few feet off the line, and every post after it has to bend around it, for as long as that fence stands.

## Thinking before the first line

Being thoughtful starts well before the first line is written. The best code I have worked with began with someone asking a few plain questions.

**What problem are we actually solving, and for whom?** The request as written is often a proposed solution wearing the costume of a problem. "Add a button that exports to CSV" might really mean "the finance team needs these numbers in their monthly report," and the best answer might be a scheduled email, not a button. Asking "what are you trying to accomplish?" is not being difficult. It is some of the cheapest debugging you will ever do.

**Do we need to build this at all?** Sometimes the most thoughtful code is none, because an existing library, a feature already in the system, or a small change to a process does the job with far less to maintain. Every line you don't write is a line nobody has to read, test, or fix.

The rest are more practical:

- **What is the simplest thing that could work, and what would make it stop working?**
- **What does this need to fit into?** A technically better approach that ignores the conventions, tools, and skills of the team around it is often the worse choice. A board can be perfect and still be wrong for the spot.
- **What are we trading away?**

Every choice costs something: speed for clarity, flexibility for simplicity, time now for time later. That is fine, as long as it is chosen with eyes open, even when the choice is "the quick way, for now."

## The marks thoughtfulness leaves

You usually can't check this off a list, but it leaves marks in the code itself. Maybe it is a comment explaining a tradeoff, a name that reflects the real problem, or a note on an alternative that was considered and rejected. The marks are not always in the source file either. A commit message that says why, a pull request description with the context, or a short design note in the README all count. Those marks tell you not just the "what" but the "why." The code feels artisanal and bespoke, not cheap and copy/pasted.

When I see a decision with no "why," I have learned to expect that the next person will either preserve it out of fear or rip it out and rediscover the reason the hard way.

The rest of this chapter looks at what those marks look like, and what their absence looks like, in real code.

## Same task, two ways: the temperature converter

You met this pair in Chapter 2. Let's look at it again, this time only through the Thoughtful lens.

*Listing 3.1 · `demo/java/bad/Convert.java`*

```java
package demo;

public class Convert {
    // mode: 1 = C to F, 2 = F to C
    public static double calc(double x, int mode) {
        if (mode == 1) {
            return x * 9 / 5 + 32;
        }
        if (mode == 2) {
            return (x - 32) * 5 / 9;
        }
        return 0;
    }
}
```

I can picture how this was written, because I have written code like it. The first requirement was "convert Celsius to Fahrenheit." Later someone needed the reverse. The quickest change was to add a parameter and an `if`. And once there was a parameter, it needed values, so `1` and `2` were picked and a comment was added so the author would remember which was which.

Each step was reasonable on its own. Nobody stopped to ask the plain question: *what does the caller actually want?* They want one of two specific conversions. They never want "a conversion, chosen by a number." That dial is an invented API, and it is the root of almost everything wrong with this file:

- **It creates a state that has no meaning.** Modes `0`, `3`, `-1`, and four billion others exist only because an `int` can hold them. The author then had to decide what to do with them, and the decision was `return 0`. (Chapter 4 picks that line up.)
- **It moves knowledge out of the code and into a comment.** The comment on line 4 is the only place that says what `1` means. Callers never see it.
- **It doesn't fit how the language wants to be used.** Java has methods with names. A method name is free, checked by the compiler, and shows up in every editor's autocomplete. An `int` flag is none of those things.

The bare numbers are the second mark. `9`, `5`, and `32` are correct, and anyone who remembers school science will recognize them. But "anyone who remembers" is doing a lot of work in that sentence. A bare number is a decision with no "why," and here the decision happens to be a law of physics, which is about as safe as a bare number gets. Most bare numbers are not that lucky.

*Listing 3.2 · `demo/java/good/TemperatureConverter.java`*

```java
package demo;

/**
 * Converts temperatures between Celsius and Fahrenheit.
 */
public final class TemperatureConverter {
    private static final double FAHRENHEIT_OFFSET = 32.0;
    private static final double FAHRENHEIT_RATIO = 9.0 / 5.0;

    private TemperatureConverter() {
        // Static utility class: not meant to be instantiated.
    }

    public static double celsiusToFahrenheit(double celsius) {
        return celsius * FAHRENHEIT_RATIO + FAHRENHEIT_OFFSET;
    }

    public static double fahrenheitToCelsius(double fahrenheit) {
        return (fahrenheit - FAHRENHEIT_OFFSET) / FAHRENHEIT_RATIO;
    }
}
```

The same numbers are here. They just have names now: `FAHRENHEIT_OFFSET` and `FAHRENHEIT_RATIO`. The two conversions are two methods, and the names of those methods *are* the intent. There is nothing to misuse, because there is no dial to set wrong.

A couple of smaller marks are worth pointing out, because they are the kind of thing that only shows up when someone was paying attention:

- `FAHRENHEIT_RATIO` is written as `9.0 / 5.0`, not `1.8`. Both are correct. But `9.0 / 5.0` shows *where the number comes from*, and it keeps the math in floating point on purpose. A future edit that rearranges the formula into something like `5 / 9 * (f - 32)` with bare integers would quietly compute `0` for the ratio, and every result would be wrong. Naming the ratio once, as a `double`, removes that trap.
- The private constructor has a one-line comment that says *why* it exists, not what it is. That is the kind of comment Chapter 5 asks for.

Notice what the good version does *not* do. It does not add an enum of conversion types, a strategy interface, a factory, or a configuration file of units. Any of those could be defended in a much larger system. For two conversions, they would be overbuilding, and they would bury two lines of math under a lot of scaffolding. Thoughtful does not mean elaborate. It means the shape of the code matches the shape of the problem.

## A number is a decision: shipping cost

Physics constants are the friendly kind of bare number. Business rules are not. Here is a TypeScript function that works out the shipping charge for an order.

*Listing 3.3 · `demo/typescript/bad/shippingCost.ts`*

```typescript
export function calcCost(x: any, m?: any): number {
  if (m) {
    return 0;
  }
  if (x > 5000) {
    return 0;
  }
  return 500;
}
```

There are a lot of things wrong with this function, and we will come back to it in later chapters (the `any` types in Chapter 4 and the names in Chapter 5). For now, just look at `5000` and `500` on lines 5 and 8.

What are they? Dollars? Cents? Euros? Is `5000` the free-shipping threshold because marketing picked it, because the warehouse loses money below it, or because it was the example in the ticket? Is it supposed to change at holiday time? If finance raises the flat fee next quarter, how would anyone find every place that `500` lives, and tell it apart from every other `500` in the codebase?

And here is the one that really matters: **is an order of exactly 5000 free, or not?** This code says no. `x > 5000` charges the fee at 5000 and waives it at 5001. Maybe that is right. Maybe the promotion said "orders over $50." Or maybe it said "orders of $50 or more," and every customer who hit the threshold exactly has been overcharged since launch. The code can't tell us, because nothing in it records what the rule was supposed to be.

That is what I mean by "a decision with no 'why.'" The bare number isn't the bug. The bug is that the *decision* behind it was never written down, so nobody can check whether the code matches it.

*Listing 3.4 · `demo/typescript/good/shippingCost.ts`*

```typescript
const FREE_SHIPPING_THRESHOLD = 5000; // minor currency units (cents)
const FLAT_SHIPPING_FEE = 500; // minor currency units (cents)

/**
 * Returns the shipping cost for an order, in minor currency units.
 *
 * @param subtotal Order subtotal in minor units. Negative values are rejected.
 * @param isMember Whether the customer has free-shipping membership.
 * @throws RangeError if `subtotal` is negative or not a finite number.
 */
export function shippingCost(subtotal: number, isMember: boolean): number {
  if (!Number.isFinite(subtotal) || subtotal < 0) {
    throw new RangeError(`subtotal must be a non-negative finite number, got ${subtotal}`);
  }
  if (isMember) {
    return 0;
  }
  return subtotal >= FREE_SHIPPING_THRESHOLD ? 0 : FLAT_SHIPPING_FEE;
}
```

The same two numbers, but now they have names, and the comment on each one states the unit. Money is in cents, so there is no floating-point rounding to worry about, and anyone reading the code knows `5000` is $50.00, not $5,000. The boundary is explicit: `>=`, "at or above," and as we will see in Chapter 6, there is a test with exactly that name.

I want to be careful not to overclaim here. The good version doesn't prove the threshold is *right*. Only the person who owns the business rule can say that. What it does is make the rule visible, in one place, with its unit, so that the person who owns the rule can actually check it. That is most of what being thoughtful about a number looks like.

## Do we need to build this at all? Reinventing `sum`

The plainest of the Thoughtful questions is "do we need to build this?" It usually comes up for big things: a framework, a service, a homegrown queue. But it applies at every size. Here is a Python function that computes the average of a list.

*Listing 3.5 · `demo/python/bad/stats.py`*

```python
def process(data):
    total = 0
    for x in data:
        total = total + x
    try:
        return total / len(data)
    except ZeroDivisionError:
        return 0
```

Lines 2 to 4 add up the numbers by hand. Python already has a function for that: `sum()`. It is built in, it is faster, it is well understood by every Python developer alive, and it is one word instead of three lines.

*Listing 3.6 · `demo/python/good/stats.py`*

```python
"""Small statistics helpers that fail loudly instead of guessing."""

from __future__ import annotations


def mean(values: list[float]) -> float:
    """Return the arithmetic mean of *values*.

    Raises:
        ValueError: If *values* is empty, because there is no meaningful
            "average of nothing" to return.
    """
    if not values:
        raise ValueError("mean of an empty sequence is undefined")
    return sum(values) / len(values)
```

Is a hand-rolled loop a disaster? No. It gives the right total. But it is a small sign that the author reached for the first thing that came to mind rather than the tool that was already in the box. In my experience, those small signs travel in packs. Code that reinvents `sum` tends to also reinvent date parsing, and retry logic, and string escaping, and those are much harder to get right. When I see one, I start looking for the others.

(Python actually goes one step further: the standard library has `statistics.mean`. Whether to use it here is a fair judgment call. It raises its own error on empty input, and it brings a slightly different error type and a module import. For a tiny helper with its own clear rule, writing two lines is reasonable. The point is that it should be a choice, not an accident.)

## Fitting the codebase: a suggestion, not a sermon

Not every Thoughtful finding is serious, and part of being thoughtful is knowing which ones aren't. Here is the first line of a Kotlin function:

*Listing 3.7 · `demo/kotlin/bad/Parse.kt` (excerpt)*

```kotlin
fun parse(s: List<String?>): List<Int> {
    val r = ArrayList<Int>()
```

`ArrayList<Int>()` works perfectly well. But idiomatic Kotlin builds lists with `mutableListOf()`, and that is what the good version uses (Listing 4.9, in the next chapter). It reads more naturally to a Kotlin developer, and it doesn't tie the code to a specific Java collection class for no reason.

When this file was reviewed for the book, this was graded as a **suggestion**, the lowest level, and that is the right call. It is a small mismatch with the grain of the language. It would be worth fixing on the way past, but it is not worth holding up a release, and it is certainly not worth a twenty-comment debate in code review. The real problems in that file are elsewhere, and we will get to them.

I include it because "fit" matters at every scale, from language idioms up to architecture, and because it shows that the Thoughtful lens has a volume knob. Turn it all the way up on everything and you become the reviewer nobody wants to get.

## How to take it too far

A few disclaimers, because "be thoughtful" can be bent into some unhelpful shapes.

**It does not mean never borrowing.** A snippet from StackOverflow, a library, or a suggestion from an AI assistant can be perfectly good, as long as someone understood it, checked that it fits, and could explain why it is there. Where the code came from matters less than whether anyone thought about it on the way in. The signs that it wasn't thought about are usually easy to spot: it only fits the one example it was written for, it clashes with the style around it, it has leftover tutorial names like `foo` or `myList`, or it includes code that is never used.

**It does not mean endless deliberation.** A team that spends three weeks debating a decision that takes ten minutes to reverse is just slow (and the meeting invites are multiplying). Save the careful thought for what would be expensive or hard to undo: data formats, public APIs, database schemas, anything other teams will build on. A variable name can be changed later. A field that a hundred other services depend on, much less so.

**It does not mean building for every future you can imagine.** Overbuilding usually comes from never deciding what the problem really is, so you cover every possibility instead. If the Java converter had grown a `TemperatureUnit` enum, a `ConversionStrategy` interface, and a registry of converters to support Kelvin "someday," it would have been harder to read, harder to test, and no more correct. When a design feels heavy, the most useful question is often, "what problem were we actually trying to solve?" If nobody can answer it in a sentence, that is the finding.

## Questions to carry

- What problem was this meant to solve, and for whom? Can I find the answer in the code, the commit, or the pull request?
- Was building this needed at all, or was there a tool, library, or built-in that already did it?
- Does it fit the conventions of the language and the codebase around it?
- Which decisions here have no "why"? Bare numbers, flags, odd branches, workarounds?
- If this decision turns out to be wrong, how expensive is it to undo? Did the amount of thought match that cost?
