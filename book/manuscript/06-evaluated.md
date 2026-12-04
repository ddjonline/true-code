# Chapter 6: Evaluated

> How do we know it still works after the next change, and can we show someone else?

**The question it owns:** *Can we prove it?*

## Only one sure way

How do you know whether a piece of code, or an entire project, actually works?

It is rare to find a project that still has the requirements, the meeting notes, and every change request from its early days. Features and modifications get added over time, and the behavior can end up dramatically different from the original intention. So how does a project give an organization confidence that it still "works"? How does a developer know that a dependency update didn't break something?

I believe there is really only one sure way: tests. And by tests, I mean anything repeatable that gives a clear pass or fail, not just code.

Tests, unit or integration or both, are how we build confidence that a project still works as intended (or at least as implemented) and that its behavior is predictable. Not everything is worth the time to test. My rule of thumb: if the behavior would be called a "bug" when it doesn't do what the requestor expected (not what the developer interpreted), or if a change in the results would matter, it should be tested somehow.

Tests can take many forms:

- Code "unit tests" (JUnit, Jest, pytest, and so on)
- Documented steps for a human to perform
- Lists of requests and the expected responses (for example, Postman collections and tests)

The less ambiguity and the less room for human error, the better. Code with no tests is code where every change is a small bet. I have watched teams stop touching files like that, and then the file quietly turns into a place nobody dares to go.

## What makes a test worth having

So what makes a test worth having? A few things, I think:

- **It checks what the code is supposed to *do*, not how it happens to do it.**
- **It passes when the code is right and fails when it is wrong, every time.**
- **It is fast.**
- **It says clearly what broke and what was expected.**

The first matters more than people think. A test that locks in the internal steps breaks whenever someone improves the implementation, even though nothing the user cares about has changed.

The second is about trust, and it has two halves that are easy to forget. A test that fails randomly teaches the team to shrug at red builds, and then a real failure gets shrugged at too. But a test that *can't* fail is just as useless, and much harder to spot, because it looks exactly like a working test. It's green. It's in the count. It's in the coverage number.

And fast matters because the quicker the feedback, the more often people run it. A suite that takes an hour to run is, in my experience, a suite people stop running.

## A green build is not evidence

Before we look at any individual test, here is the single most important fact about the demo code in this chapter:

**Every bad test file in the demo passes.**

All six of them. The Go one, the Kotlin one, the Rust one, the Python one, the JavaScript one, and the TypeScript one. If you ran them in a build pipeline, the build would be green. The test harness in this repository (Appendix B) even checks that the bad JavaScript test passes, on purpose, to prove the point: a test suite can be fully green over code that is broken.

A green build tells you that the tests ran and none of them failed. It does not tell you that the tests checked anything that matters. The rest of this chapter is about telling those two apart.

## Same task, two ways: the test that locks in the bug

This is the strongest single example in the chapter, and probably the one I'd show first to anyone who asked why tests need reviewing too.

*Listing 6.1 · `demo/python/bad/test_stats.py`*

```python
from stats import process


def test_empty_data_returns_zero():
    assert process([]) == 0
```

At first glance, this looks like a good test. It has a real assertion. It tests an edge case, the empty list, which is exactly the kind of case the "what if?" questions tell you to check. It has a descriptive name. If you were scanning a test file for problems, you might well skip right past it.

But think back to Chapter 4. The `0` this test checks for is the bug. It's the swallowed `ZeroDivisionError`, the "average of nothing" made up and passed off as a real number. This test doesn't catch that bug. It *guarantees* it. If someone later notices the problem and changes `process` to raise an error, this test will fail, and the build will go red, and the person who fixed the bug will be told they broke something.

That is what I mean by "locks in the bug." The wrong behavior has been written down as the right behavior, and the test suite will now defend it.

How does a test like this get written? Usually honestly. The developer writes the code, then writes a test that checks what the code does. The code returns `0` for an empty list, so the test checks for `0`. It describes the implementation, not the requirement. The question that would have caught it is the one from my rule of thumb: *would the requestor call this a bug?* Ask anyone who wanted an average whether "the average of no orders is zero" is right, and I suspect most of them would say no.

*Listing 6.2 · `demo/python/good/test_stats.py`*

```python
import math

import pytest

from stats import mean


def test_mean_of_positive_numbers():
    assert math.isclose(mean([1.0, 2.0, 3.0, 4.0]), 2.5)


def test_mean_of_single_value():
    assert mean([5.0]) == 5.0


def test_mean_raises_on_empty_input():
    with pytest.raises(ValueError):
        mean([])
```

Three tests. One for the ordinary case, one for the smallest non-empty case, and one for the empty case, which now asserts that the function *refuses* to answer. Each test name says what behavior it protects. The first uses `math.isclose` instead of `==`, because comparing floating-point results exactly is a classic way to get a test that fails for reasons nobody can see.

That's the whole file. It's short, and that's a feature. Every one of these tests would tell you something you care about if it failed.

## Tests that cannot fail

The next three examples are all the same mistake, in three languages.

*Listing 6.3 · `demo/go/bad/stats_test.go`*

```go
package stats

import "testing"

func TestProcess(t *testing.T) {
	process([]float64{1, 2, 3})
}
```

*Listing 6.4 · `demo/kotlin/bad/ParseTest.kt`*

```kotlin
package demo

import kotlin.test.Test

class ParseTest {
    @Test
    fun `parses`() {
        parse(listOf("1", "2", "3"))
    }
}
```

*Listing 6.5 · `demo/rust/bad/lib.rs` (lines 5 to 13)*

```rust
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_divide() {
        divide(10, 2);
    }
}
```

Each of these calls the function and then... nothing. There is no assertion. The result is thrown away. The test passes as long as the function doesn't crash on one friendly input.

Ask the first of my two questions: *if this fails, will it tell me something I actually care about?* It will only fail if the function panics or throws on `[1, 2, 3]`, or `"1", "2", "3"`, or `10 / 2`. If `process` started returning the sum instead of the average, the Go test would pass. If `parse` started returning an empty list, the Kotlin test would pass. If `divide` started returning `a * b`, the Rust test would pass. The tests would never notice any of the things that would actually be bugs.

So these tests aren't evidence. They are worse than nothing, in a way, because they show up in the test count and in the coverage report. Every line of `process` is "covered." A dashboard would say this function is fully tested. That's the false confidence I worry about most with tests: a number that looks like safety, measuring how much code ran, not whether anything was checked.

In my experience, tests like this are often written in a hurry, with the honest intention of "I'll add the assertions later." Later rarely comes. Sometimes they come from a rule like "every function must have a test," which is satisfied perfectly by a test that checks nothing.

The fix is simple: assert the result. Compare with the good Rust tests from the same file, which are just as short:

*Listing 6.6 · `demo/rust/good/lib.rs` (lines 24 to 47)*

```rust
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn divides_whole_numbers() {
        assert_eq!(divide(10, 2), Ok(5));
    }

    #[test]
    fn truncates_fractional_results() {
        assert_eq!(divide(5, 2), Ok(2));
    }

    #[test]
    fn rejects_division_by_zero() {
        assert_eq!(divide(1, 0), Err(DivisionError::ZeroDivisor));
    }

    #[test]
    fn rejects_overflowing_division() {
        assert_eq!(divide(i64::MIN, -1), Err(DivisionError::Overflow));
    }
}
```

Same function call, `divide(10, 2)`, but now with `assert_eq!` and the expected answer. And three more tests that earn their place. `truncates_fractional_results` is my favorite: it pins down the behavior that would surprise a newcomer (integer division drops the remainder, so `5 / 2` is `2`) and turns it into a documented, checked fact. That test is doing the Understandable lens's job as well as the Evaluated one. It tells the next reader something about the code that they might not have guessed.

`rejects_overflowing_division` is the regression test for the overflow case from Chapter 4. It was added at the same time as the fix, which is the cheapest moment there will ever be to write it. If someone later "simplifies" `checked_div` back to a plain `/`, this test will say so.

## Tests that only walk the happy path

The last two bad tests do have assertions. They check real results. And they still give false confidence, because they only check the one case that was never in doubt.

*Listing 6.7 · `demo/javascript/bad/calc.test.mjs`*

```javascript
import { test } from "node:test";
import assert from "node:assert/strict";
import { calc } from "./calc.mjs";

test("normal discount", () => {
  assert.equal(calc(1000, 10), 900);
});
```

This is a real test. `calc(1000, 10)` should be `900`, and if the formula broke, this would catch it. But Chapter 4 found four separate problems with `calc`: negative prices become `0`, discounts over 100% make prices negative, `NaN` slips through, and nothing is reported. This test exercises none of them. It walks down the middle of the road, where the function was always going to be fine.

*Listing 6.8 · `demo/typescript/bad/shippingCost.test.ts`*

```typescript
import { calcCost } from "./shippingCost";

describe("calcCost", () => {
  it("returns a number", () => {
    expect(calcCost(1000, false)).toBe(500);
  });
});
```

This one adds a second problem: the name. "Returns a number" describes the *type* of the result, not the behavior. It actually checks something more specific (a sub-threshold, non-member order pays the flat fee), but anyone reading the test report will see "returns a number ✓" and learn nothing. When it eventually fails, the message will be just as unhelpful.

And look at what it doesn't test: members, orders at the threshold, orders above it, invalid input. Remember the `>` versus `>=` question from Chapter 3? An order of exactly `5000` is the single most important case to pin down in this function, because it's where the business rule lives. Nobody tested it, so nobody had to decide what the answer should be.

Here is the good version:

*Listing 6.9 · `demo/typescript/good/shippingCost.test.ts`*

```typescript
import { shippingCost } from "./shippingCost";

describe("shippingCost", () => {
  it("waives shipping for members", () => {
    expect(shippingCost(1000, true)).toBe(0);
  });

  it("charges a flat fee below the free-shipping threshold", () => {
    expect(shippingCost(1000, false)).toBe(500);
  });

  it("waives shipping at or above the threshold", () => {
    expect(shippingCost(5000, false)).toBe(0);
  });

  it("rejects a negative subtotal", () => {
    expect(() => shippingCost(-1, false)).toThrow(RangeError);
  });
});
```

Read just the test names, top to bottom: "waives shipping for members," "charges a flat fee below the free-shipping threshold," "waives shipping at or above the threshold," "rejects a negative subtotal." That's the business rule, in plain English. A product manager could read it and tell you whether it's right. The third test uses exactly `5000`, the boundary, so the `>=` decision is now checked, not just written down.

Notice that the second test is almost identical to the bad version's only test: `1000, false` gives `500`. The bad test wasn't wrong. It was just alone.

## The test that isn't there

One bad example has no test at all: `demo/java/bad/Convert.java`. There's no `ConvertTest.java` beside it. So the formulas, the `mode` values, and the silent `return 0` from Chapter 4 have never been checked by anything repeatable. If someone edits the formula, the only way to find out whether they broke it is to notice a wrong temperature somewhere downstream.

The good version comes with a test file:

*Listing 6.10 · `demo/java/good/TemperatureConverterTest.java`*

```java
package demo;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

class TemperatureConverterTest {
    @Test
    void celsiusToFahrenheit_freezingPoint() {
        assertEquals(32.0, TemperatureConverter.celsiusToFahrenheit(0.0), 0.0001);
    }

    @Test
    void celsiusToFahrenheit_boilingPoint() {
        assertEquals(212.0, TemperatureConverter.celsiusToFahrenheit(100.0), 0.0001);
    }

    @Test
    void fahrenheitToCelsius_freezingPoint() {
        assertEquals(0.0, TemperatureConverter.fahrenheitToCelsius(32.0), 0.0001);
    }

    @Test
    void conversions_roundTrip() {
        assertEquals(37.0, TemperatureConverter.fahrenheitToCelsius(
                TemperatureConverter.celsiusToFahrenheit(37.0)), 0.0001);
    }
}
```

The test values aren't random. Freezing and boiling are the two points anyone can verify from memory, so a reader can check the tests themselves without a calculator. The round-trip test is a clever, cheap one: whatever the formulas are, converting there and back should give you what you started with. It doesn't care *how* the conversion works, only that the two methods agree with each other. That's testing behavior, not implementation. And every comparison uses a tolerance (`0.0001`), because floating-point math rarely lands exactly on the number you expect.

There's no test for an "unknown mode," because there's no such thing anymore. The best test for a bad state is sometimes not needing one.

## A good test suite, in full

If you want one file to hold up as "this is what a real test looks like," the Go suite is the tightest in the demo.

*Listing 6.11 · `demo/go/good/stats_test.go`*

```go
package stats

import (
	"math"
	"testing"
)

func TestAverage(t *testing.T) {
	tests := []struct {
		name   string
		values []float64
		want   float64
	}{
		{name: "single value", values: []float64{5}, want: 5},
		{name: "whole numbers", values: []float64{1, 2, 3, 4}, want: 2.5},
		{name: "negative and positive", values: []float64{-2, -1, 0, 1, 2}, want: 0},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got, err := Average(tt.values)
			if err != nil {
				t.Fatalf("Average(%v) returned error: %v", tt.values, err)
			}
			if math.Abs(got-tt.want) > 1e-9 {
				t.Errorf("Average(%v) = %v, want %v", tt.values, got, tt.want)
			}
		})
	}
}

func TestAverageEmptySlice(t *testing.T) {
	if _, err := Average(nil); err == nil {
		t.Error("Average(nil) returned no error; want an error")
	}
}
```

Check it against the four things that make a test worth having:

- **It checks behavior.** Every case is "given these values, the average is this." Nothing about loops or intermediate sums. You could rewrite `Average` any way you like, and as long as it gave the right answers, these tests wouldn't care.
- **It passes when right and fails when wrong.** There's no randomness, no clock, no network. And the `negative and positive` case is chosen well: its values only cancel out if the signs are respected, so it would catch an implementation that mishandled negative numbers (say, by summing absolute values).
- **It's fast.** It's pure arithmetic, so it runs in microseconds.
- **It says clearly what broke.** `Average([1 2 3 4]) = 2, want 2.5` tells you the input, what you got, and what you expected, without opening the debugger.

And `TestAverageEmptySlice` asserts the error case on its own, passing `nil`, which in Go has length zero just like an empty slice. It's the exact case that Listing 6.3's bad test and Listing 6.1's bad assertion got wrong.

## How to take it too far

Where to spend your tests follows from the rule of thumb at the top of the chapter: the core behavior the business depends on, the boundaries where your code meets other systems, the tricky edge cases you found with the "what if?" questions, and every bug you fix. That last one is cheap and valuable. A bug that has been fixed once, with a test to prove it, is much less likely to come back unnoticed.

The other ditch is too many tests. I warned about overbuilding in Chapter 4, and tests are code too, so the same warning applies. A bigger suite is not a better suite, and tests that do not protect behavior anyone cares about are not free insurance.

Every test adds time to every run, for every developer, every day. A few seconds multiplied across a team and a year is a lot of lost hours, and in my experience a slow build changes behavior: people batch up their changes, skip the checks, or wander off and lose their focus. Each test also has to be read, updated, and fixed when it breaks, and tests tied to implementation details turn every refactor into two jobs. When hundreds of low-value tests fail together over a trivial change, the one failure that matters is hard to find, and noise trains people to ignore the results.

Worst of all is the false confidence. A high count or coverage number feels like safety, but it measures how much code ran, not whether the right things were checked. A suite can be 95% covered and still miss the one behavior that matters. The three no-assertion tests in this chapter would each give their function 100% line coverage.

Some common signs of tests that are mostly bloat:

- Tests for simple getters, setters, and pass-through code that has no logic of its own.
- Tests that verify the framework or a library works. That is the maintainers' job, not yours.
- Tests that mock out so much that they only confirm the code calls what the test told it to call. The code has been thoroughly tested against itself.
- Many near-duplicate tests that exercise the same behavior with trivially different inputs.
- Tests written only to turn a coverage dashboard green.

Look at the good test files in the demo with that list in mind. The biggest one has four tests. None of them mocks anything. None tests a getter. No two of them check the same behavior. They are small because the functions are small, and they would grow, sensibly, if the functions did.

## The two questions

Here is how I judge a test: *if this fails, will it tell me something I actually care about?* And the reverse: *if I refactor the code without changing its behavior, does this test break anyway?*

If the first answer is "no" or the second is "yes," the test is costing more than it gives, and I would not be afraid to delete it. Gardeners prune. It is not a character flaw.

Apply them to every bad test in this chapter, and you get a quick verdict:

| Test | Will its failure tell me something I care about? | Does it break on a harmless refactor? | Verdict |
|---|---|---|---|
| Python `test_empty_data_returns_zero` | No: it fails when the bug is *fixed* | No | Delete or reverse it |
| Go `TestProcess` | No: no assertion | No | Add an assertion |
| Kotlin `parses` | No: no assertion | No | Add an assertion |
| Rust `test_divide` | No: no assertion | No | Add an assertion |
| JavaScript `normal discount` | Yes, for one case | No | Keep, and add the edge cases |
| TypeScript `returns a number` | Yes, for one case | No | Keep, rename, and add the edge cases |

None of this means testing less where it counts. Just test on purpose.

## Showing someone else

As for the "can we show someone else?" part of the question: a test that anyone can run, and that gives the same clear result for everyone, is evidence. "It works on my machine" is an opinion. A passing run in a shared build is a fact that someone else can check without taking your word for it.

But as this chapter has tried to show, it's only a fact about what the tests check. Showing someone a green build is only as convincing as the tests behind it. That's why tests deserve the same review as the code they test, and why "what does this test actually prove?" is one of the most useful questions you can ask in a code review.

## Questions to carry

- How would I know if I broke it?
- Does every test assert something? Could any of them pass with a broken implementation?
- Do any tests lock in a behavior that the requestor would call a bug?
- Are the edge cases from the "what if?" questions tested, or only the happy path?
- Do the test names describe behavior, so the test report reads like the requirements?
- If I refactored without changing behavior, which tests would break? Should they?
