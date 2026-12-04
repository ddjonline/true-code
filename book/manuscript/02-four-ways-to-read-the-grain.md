# Chapter 2: Four Ways to Read the Grain

## T.R.U.E.

The four ideas are:

- **Thoughtful**
- **Reliable**
- **Understandable**
- **Evaluated**

Before diving in, a quick note: these four overlap, and that is on purpose. Tests help the next reader understand the code. Thoughtful code tends to be easier to read. Reliable code is easier to evaluate, and evaluated code tends to stay reliable. I am not offering four boxes to tick. I am offering four angles on the same piece of code, and a flaw can show up from more than one of them. Much like a board: straightness, grain, and dryness are not truly independent either. A board that dried unevenly will often warp, and a board with wild grain will often dry unevenly. You check each one anyway, because each one catches things the others miss.

Think of these four as ways of reading the grain. None of them can tell you for certain how the code will hold up in five years. What they can do is point at the signs that, in my experience, usually predict it. When you are reviewing code that has not aged yet, you are doing what that woodworker does: using what you have seen succeed and fail before to make an educated prediction. The more codebases you have lived in, the better those predictions get. If you don't have those years yet, borrow them from someone who does, and ask what they would be worried about. (Chapter 7 is all about how to do that.)

## The question each one owns

Because they overlap, it helps to give each principle one question that belongs to it and nobody else. When you find a problem and aren't sure where it fits, ask which of these questions it fails.

| Principle | The question it owns |
|---|---|
| **Thoughtful** | Was this the right thing to build, and the right way to build it? *(Intent and fit)* |
| **Reliable** | Does it behave correctly, every time? *(Behavior)* |
| **Understandable** | Can a person follow it? *(Readability)* |
| **Evaluated** | Can we prove it? *(Evidence)* |

A handy way to remember the split: **Thoughtful** is about the decision, **Reliable** is about the behavior, **Understandable** is about the reader, and **Evaluated** is about the evidence.

## One small board, four angles

The easiest way to see how the four fit together is to look at one piece of code through all of them. Here is a small Java class. Its job is to convert a temperature between Celsius and Fahrenheit.

*Listing 2.1 · `demo/java/bad/Convert.java`*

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

It is fourteen lines long. It compiles. For the two inputs its author had in mind, it gives the right answer. If you call `Convert.calc(100, 1)`, you get `212.0`, which is correct. On the day it was merged, I suspect it "worked."

Now let's read the grain.

**Thoughtful.** *Was this the right thing to build, and the right way to build it?* The caller wants one of two things: Celsius to Fahrenheit, or Fahrenheit to Celsius. Instead of offering two operations, the author built one and added a dial, an `int` called `mode`, where `1` and `2` mean something only because a comment says so. The numbers `9`, `5`, and `32` are also bare. Every reader has to recognize the conversion formula to know they are correct. None of these are bugs. They are decisions with no "why," and they make the next thing (the bug) possible.

**Reliable.** *Does it behave correctly, every time?* What happens if someone calls `Convert.calc(100, 3)`? Or `Convert.calc(100, 0)`, because they assumed the modes started at zero? The method returns `0`. Not an error. Zero. And zero is a perfectly plausible temperature. It is the freezing point of water in Celsius, and a cold winter day in Fahrenheit. Nothing downstream will notice. A weather display will show it, a thermostat might act on it, and a report will average it in with the real values. This is the one I worry about most, because it *looks like success*. When this file was reviewed for the book, this line was the single **blocker** in the whole set of examples.

**Understandable.** *Can a person follow it?* `Convert.calc(x, mode)` tells a reader almost nothing at the call site. Calc what? Convert what to what? You have to open the file and read the comment to learn what `1` means, and you have to do it again every time, because `calc(temp, 2)` will never look obvious. The only explanation in the whole file is that one comment, and it sits right next to the worst design choice, propping it up.

**Evaluated.** *Can we prove it?* There is no test file for this class at all. So the unknown-mode behavior, the formulas, and the boundaries have never been checked by anything repeatable. If someone "fixes" the formula next year, nothing will tell them whether they broke it.

Four lenses, four different findings, one fourteen-line file. And notice how they lean on each other. The Reliable problem (silent `0`) only exists because of the Thoughtful problem (the `mode` dial). The Understandable problem (`calc(temp, 2)` at every call site) comes from the same root. And the Evaluated problem is what let all of it ship without anyone noticing.

Here is the same task, done another way:

*Listing 2.2 · `demo/java/good/TemperatureConverter.java`*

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

It is a few lines longer, and it does exactly the same math. But look at what is no longer possible. There is no `mode`, so there is no unknown mode, so there is nothing to silently default. The numbers have names. The call site reads `TemperatureConverter.celsiusToFahrenheit(reading)`, which needs no explanation. And there is a test file next to it, which we will look at in Chapter 6.

The fix for the Reliable problem was not to add more checking. It was a better Thoughtful decision that made the bad state impossible to reach. That pattern shows up again and again in the chapters ahead: often the most reliable code isn't the code that defends against the most things, but the code that leaves the fewest things to defend against.

## How much is enough?

One more thing before we take the four apart: how much of each of these you need depends on what is at stake.

A weekend script that renames your photos does not need the same rigor as a system that moves people's money. A deck board that holds a flower pot is not held to the standard of one that carries a hot tub. Use your judgment about how true the code needs to be, and be honest with yourself when that answer is "very."

A few questions help me decide where on that scale a piece of code sits:

- **Who gets hurt if it is wrong, and how badly?** A wrong photo filename is annoying. A wrong bank balance is a very different conversation.
- **Will anyone notice?** Code that fails loudly is less dangerous than code that fails quietly, because loud failures get fixed. The silent `0` in Listing 2.1 matters more than its fourteen lines suggest, because nobody will notice it.
- **How long will it live?** A one-off migration that runs once and is deleted can cut corners that a shared library cannot. Be careful here, though. In my experience, "temporary" code has a remarkable talent for becoming permanent.
- **How many people will touch it?** Code that only you will ever read can lean on what's in your head. Code that a team will share cannot.

Proportionality cuts both ways, and that is a theme you will hear in every chapter. Too little care is a flaw. So is too much. Extra safeguards, extra abstractions, and extra tests are code too, and they have costs of their own. A fence tall enough to keep out every conceivable animal also keeps you from getting your tractor through the gate.

## What's ahead

The next four chapters take one principle each. Every chapter follows roughly the same pattern: what the principle means, why it matters, a "same task, two ways" example from the demo code, a few supporting examples, and the ways the principle can be taken too far. Each ends with a handful of questions you can carry into your next review.

| Chapter | Principle | Lead example |
|---|---|---|
| 3 | Thoughtful | The Java temperature pair you just saw |
| 4 | Reliable | Averaging an empty list in Go |
| 5 | Understandable | The same Go pair, read for names |
| 6 | Evaluated | A Python test that locks in a bug |

If I had to rank the four, I would put Reliable first. If the code doesn't work, there is really no point in asking whether it looks clean. But I am starting with Thoughtful, because in my experience that is where most of the other problems begin.
