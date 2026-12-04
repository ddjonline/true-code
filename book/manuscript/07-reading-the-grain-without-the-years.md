# Chapter 7: Reading the Grain Without the Years

## A fair complaint

Everything so far leans on experience, and that is a fair complaint. "Just have seen enough bad code" is not advice anyone can act on this afternoon.

A new woodworker can't instantly look at a board and feel what ten years of decks have taught the old hand. But they can learn a handful of simple checks that catch much of what the veteran would catch: sight down the edge for a bow, look at the end grain to see which way it will cup, press a thumbnail into a soft spot. The same goes for code. You do not need the scars to ask the questions that the scars would have taught you.

What follows is a set of things anyone can do, starting today, to foresee problems in code they have not seen fail yet. None of them require intuition. They are habits, and in my experience the intuition tends to arrive later as a side effect of practicing them.

To keep this practical, I'll work through one example from start to finish as we go: the bad TypeScript shipping function. You've seen pieces of it in earlier chapters. Here it is once more, in full, as if you had just opened it for the first time.

*Listing 7.1 · `demo/typescript/bad/shippingCost.ts`*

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

*Listing 7.2 · `demo/typescript/bad/shippingCost.test.ts`*

```typescript
import { calcCost } from "./shippingCost";

describe("calcCost", () => {
  it("returns a number", () => {
    expect(calcCost(1000, false)).toBe(500);
  });
});
```

Nine lines of code and seven lines of test. It compiles, and the test passes. Let's see how much a newcomer can find in it with nothing but habits.

## Ask "what if?" on purpose

Experienced developers often do this without thinking. You can do it deliberately, one input at a time. For any piece of code, walk through these:

- **What if it's empty?** An empty list, an empty string, a missing value, zero.
- **What if it's huge?** A thousand times more records than the example you were given.
- **What if it's weird?** Negative numbers, special characters, very long text, dates in another time zone, names with apostrophes.
- **What if it's slow or gone?** The network call, the database, the file, the other team's service.
- **What if it happens twice?** The same request submitted twice, or two users doing it at the same instant.
- **What if it fails halfway?** Step one succeeded, step two blew up. What state is everything left in?

You won't find a problem every time. But when you do, it is often one of these six, in my experience, and it is far cheaper to find it at your desk than on a Friday night.

### Worked example: six questions, one function

Here is what the six questions turn up in `calcCost`, one at a time. I'm not using any special knowledge, only the questions.

**What if it's empty?** `calcCost(undefined)`: `undefined > 5000` is false, so it returns `500`. `calcCost(0)` also returns `500`. Is a fee on an empty order right? Maybe, maybe not, but nobody decided. *Finding: missing subtotal is charged as if it were real.*

**What if it's huge?** `calcCost(10_000_000)` returns `0`, which seems fine. There's no loop or allocation to worry about here. *No finding, and that's normal. Not every question finds something.*

**What if it's weird?** This is where it opens up.
- `calcCost(-100)` returns `500`. A negative subtotal is a bug somewhere upstream, and it gets an ordinary shipping fee.
- `calcCost(NaN)` returns `500`. Same story.
- `calcCost("6000")` returns `0`, because JavaScript coerces the string for the comparison. That one happens to give the answer you'd want, which is almost worse, because it hides that strings are getting in at all.
- `calcCost(1000, "false")` returns `0`. The non-empty string `"false"` is truthy, so the customer gets free shipping.
- `calcCost(5000)` returns `500`. Exactly at the threshold, the fee is charged. Is that the rule? *Findings: no validation, `any` lets anything in, and the boundary is unrecorded.*

**What if it's slow or gone?** There's no network, file, or database here. *Not applicable. Skip it and move on.*

**What if it happens twice?** It's a pure function with no state: same input, same output. *No finding.*

**What if it fails halfway?** There's only one step. *Not applicable.*

Three of the six questions found something, three didn't, and that took a few minutes. Notice that the questions which found nothing still did useful work: they told you the function is pure and stateless, which is something you now *know* about it rather than assume.

## Look for knots

You can often sense trouble before you understand a single line. These are the knots I look for first:

- **Very long functions or files.** If you can't see the whole thing on a screen or two, it is probably doing more than one job.
- **Deep nesting.** `if` inside `if` inside a loop usually means there are paths nobody has fully thought through.
- **Vague names** like `data`, `temp`, `handle`, `process`, and `manager`. They suggest the author couldn't name it precisely, and may not have understood it precisely.
- **The same block copied in three places.** A future fix will land in two of them.
- **An empty `catch`, or a failure that returns a default value as though nothing happened.** That is the "looks like success" problem from Chapter 4, and it is easy to spot once you know to look.
- **A bare `86400` or `"status_7"` with no explanation.** That is a decision with no "why."

None of these is proof of a bad board. They are knots, and a knot is worth a closer look even if it is sometimes perfectly fine where it sits.

### Worked example: knots, without reading the logic

Go back to Listing 7.1 and, this time, don't try to understand it. Just scan for knots:

- `calcCost`, `x`, `m`: vague names. (Knot.)
- `any`, twice: the types have been switched off. (Knot.)
- `5000` and `500`, bare: decisions with no "why." (Knot.)
- `return 0` twice and `return 500` once, with no error path: there's nothing this function can say except a price. (Knot. It can't report a problem, so any problem becomes a price.)

Four knots in nine lines, found in well under a minute, without understanding a single branch. And every one of them pointed at a real finding from the "what if?" pass. That's the value of looking for knots: they tell you where to spend your attention.

### The whole demo, by knots alone

If you want to practice, here is what the same scan finds across every bad file in the demo. Try it yourself before reading the table.

| File | Knots you can see without reading the logic |
|---|---|
| `go/bad/stats.go` | vague names (`process`, `d`, `t`, `x`); comment restates the name; division with no check |
| `java/bad/Convert.java` | vague names (`calc`, `x`); `int mode` flag; bare `1`, `2`, `9`, `5`, `32`; `return 0` fallback; no test file |
| `javascript/bad/calc.mjs` | vague names (`calc`, `p`, `d`); `return 0` fallback; one parameter checked, one not |
| `kotlin/bad/Parse.kt` | vague names (`parse`, `s`, `r`, `x`); `!!`; nullable input type immediately forced non-null |
| `python/bad/stats.py` | vague names (`process`, `data`); `except ... return 0`; hand-written sum |
| `rust/bad/lib.rs` | names `a` and `b`; division with no check; test with no assertion |
| `typescript/bad/shippingCost.ts` | vague names (`calcCost`, `x`, `m`); `any`; bare `5000`, `500` |

And the test files, which have knots of their own:

| File | Knot |
|---|---|
| `go/bad/stats_test.go`, `kotlin/bad/ParseTest.kt`, `rust/bad/lib.rs` | no assertion |
| `python/bad/test_stats.py` | asserts that the error case returns `0` |
| `javascript/bad/calc.test.mjs` | a single test, for the most ordinary case |
| `typescript/bad/shippingCost.test.ts` | a single test, named after the return type |

### Two more habits

Two more habits help.

**Ask what else you'd have to touch.** Before modifying something, ask: *if I touch this, what else do I have to touch?* If the honest answer is "I'm not sure," that uncertainty is itself a finding, and the commit history can back it up. Files that get edited in nearly every commit, or that are edited together every time, often point to where the design is under strain. For `calcCost`: if the free-shipping threshold changes, could you find every place `5000` means "free shipping," and tell them apart from every other `5000`? In the good version, it's one constant.

**Trace one real value.** Pick one real piece of data and trace it from where it enters the system to where it ends up, then trace what happens when it is wrong at each step. In my experience, many bugs live at the handoffs: between functions, between services, between a person's expectation and the code's interpretation. For `calcCost`, picture the membership flag coming from a checkbox on a web form. Browsers send checkbox values as strings. By the time it reaches `m`, it might be `"on"`, `"true"`, `"false"`, or missing. Three of those four mean "free shipping" to this function. That bug doesn't live in `calcCost`, or in the form. It lives in the handoff between them.

### Watch it

If you still can't tell whether something works, find a way to watch it. Run it with a tiny, ordinary input and then a nasty one. Write a test for the surprising case you just thought of, and if you can't write one, ask why, because hard-to-test code is often code with hidden dependencies or too many jobs. A temporary log line or a trip through the debugger will tell you whether what you *believe* is happening is what *is* happening. Being wrong in a small experiment is a lot cheaper than being wrong in production.

For our example, the cheapest experiment is to write the missing test you were most suspicious of:

```typescript
it("waives shipping at exactly the threshold", () => {
  expect(calcCost(5000, false)).toBe(0);
});
```

It fails: `calcCost(5000, false)` is `500`. Now you have a concrete question to take to whoever owns the rule, and a test ready to lock in the answer once they give it. (The good version made exactly this decision, `>=`, and has exactly this test: Listing 6.9.)

## Ask the questions out loud

A lot of what an experienced reviewer brings is a few questions they ask without thinking. You can ask them too, of the code, the author, or yourself:

- "What problem was this meant to solve?" *(Thoughtful)*
- "What's the worst thing that happens if this goes wrong?" *(Reliable)*
- "Could I explain this to someone in two minutes?" *(Understandable)*
- "How would I know if I broke it?" *(Evaluated)*

If any of those draws a blank, you have found the spot to slow down.

### Worked example: the four questions, out loud

For `calcCost`:

- **What problem was this meant to solve?** Work out shipping for an order, with free shipping for members and for large orders. But "large" is undefined, and so is the unit. *Partly blank.*
- **What's the worst thing that happens if this goes wrong?** Customers are overcharged or undercharged on every order, quietly, with plausible amounts, and nobody notices until finance reconciles. *That's an answer, and a serious one. It tells you how much rigor to apply.*
- **Could I explain this to someone in two minutes?** Only after you've told them what `x` and `m` are, what the numbers mean, and that you're not sure about `5000`. *Partly blank.*
- **How would I know if I broke it?** One test, for one case. You probably wouldn't. *Blank.*

Three partial or complete blanks out of four. That's the spot to slow down.

## Borrow other people's years

You can also shorten the timeline by getting other people's years instead of waiting for your own.

- **Ask a senior person the right question.** Not "is this good?" but "what would you be nervous about here?" The first invites a yes or no. The second invites a story, and the story is where the experience is.
- **Read the post-mortems,** public ones and your own team's. They are a catalog of boards that failed, with the cause attached.
- **Read the bug tracker and old commits** for the code you're working on, because the bug fixes show where it has already split.
- **Keep your own list.** Every time something bites you, write down the sign you wish you had noticed. Over time, that list becomes the start of your trained eye.

And practice on code where the answers are known. That's part of why the demo code in this book exists. Every bad file has a known set of problems, recorded in `test/expected-findings.md` (Appendix B). Pick a file, review it with the habits in this chapter, write down what you find, and then check your list against the answer key. Then do the same for the good files, where the answer key says "no findings," and see whether you agree. (Appendix A describes two flaws that were found in good files after they had already been reviewed clean. There may be others.)

## Knowing when to stop

None of this makes you infallible, and a clean pass doesn't guarantee a true board.

It also doesn't mean doing all of it, every time. For the photo-renaming script, a quick "what if it's empty?" is plenty. For the code that carries the hot tub, do all of it, and ask someone with more years to look as well.

Here's a rough guide I use for how far to go:

| Stakes | What I'd do |
|---|---|
| Throwaway script, only you use it | Scan for knots. Ask "what if it's empty?" |
| Internal tool, a few users | Add the other "what if?" questions. Make sure there's at least one real test. |
| Shared code, other teams depend on it | All of the above, plus trace a real value and ask "what else do I touch?" |
| Money, security, personal data, safety | All of it, plus a second reviewer, preferably one who has been burned before. |

The shipping function handles money, so it sits near the bottom of that table. That's why four knots and three findings in nine lines matter here. In a photo-renaming script, the same knots might just be a shrug.
