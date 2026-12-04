# Chapter 5: Understandable

> Could someone new figure out what this does, and why, without having to ask me?

**The question it owns:** *Can a person follow it?*

## Change is the only constant

There are two ways to help that new person. One is explicit: a README, comments, and other documentation. The other is implicit: a clear flow of code where each piece has one purpose and nothing surprises you.

Even if the code produces the correct results *now*, what happens when something needs to change? There is a saying that "change is the only thing that will not change," and it is true of code. Dependencies change. Requirements change. Vulnerabilities are discovered. Desires change. Opinions change (usually right after a demo).

When that happens, someone has to understand the code quickly and accurately, and then apply some wisdom to modify it. If the code is understandable, the odds of success are high. If it has poor flow, isn't intuitive to an average experienced developer, or lacks the documentation it needs, the odds of a quality change drop significantly. Tests also help the next reader see what the code is supposed to do, but we will get to those in Chapter 6.

I think of this as the difference between a barn where every tool hangs on its own hook with an outline painted around it, and a barn where everything is in a pile by the door. Both barns have the same tools. In one of them, you can find the post-hole digger in ten seconds, and you can tell at a glance when it's missing.

## Understandable to whom?

First, a fair question: understandable to whom?

Not to the author, who understands everything on the day they write it. Not to the most brilliant person on the team either. My yardstick is the average experienced developer who is new to this code, reading it without the author in the room. If that person can follow it, it is understandable enough.

That yardstick rules out two common excuses. "It's obvious to me" doesn't count, because you are the one person who isn't new to it. And "any good developer could figure it out" doesn't count either, because the question isn't whether they *could*. It's how long it takes and how likely they are to get it right.

## The implicit side: code that explains itself

Most of the work happens here because, in my experience, code is read far more often than it is written, and the reader is rarely looking at the documentation. They have jumped to a function from a stack trace, or a search result, or a "go to definition." Whatever that function says about itself is all they've got.

### Names do the heavy lifting

Names do a surprising amount of the heavy lifting. A good name saves a comment. A function called `calculateShippingCost` needs no explanation, while one called `process` makes you read the whole body to learn what it processes and, with some dread, what else it does. And `temp2` is where good intentions go to become permanent.

The same goes for surprises in general: a function named `getUser` should not quietly update a record. If a reader would be startled by a side effect, the code is hiding something from them. A name is a promise. When the code breaks it, the reader stops trusting every other name in the file.

### Same task, two ways: the Go average, read for names

In Chapter 4 we looked at this pair for reliability. Now read it again, but this time pretend you can only see one thing at a time: first the signature, then the body.

*Listing 5.1 · `demo/go/bad/stats.go`*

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

From the signature alone, `process(d []float64) float64`, what does this do? It takes some numbers and returns a number. It might be a sum, a maximum, a median, a standard deviation, or a normalization step. You can't tell. To find out, you have to read the body, and then you have to recognize the pattern "add them up, divide by the count" and realize it is an average. The variable names give you no help along the way: `d`, `t`, and `x` are just letters.

Now the comment: `// process the data`. It restates the function name, and adds the word "data," which tells you nothing that `[]float64` didn't. A comment that repeats the code is noise. A comment that repeats a *vague* name is a little worse than noise, because it looks like documentation without being any.

And at the call site, `avg := process(values)` at least tells you what the caller *hoped* it would do, through the variable name. But `x := process(values)` tells you nothing, and you would have to go read the function to find out.

*Listing 5.2 · `demo/go/good/stats.go`*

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

The signature alone tells you nearly everything: `Average(values []float64) (float64, error)`. It averages. It takes values. It can fail. You could call it correctly without opening the file. Inside, `sum` is a sum and `values` are the values. There is nothing to decode.

The doc comment is worth reading closely, because it shows what a comment is *for*. The first line, "Average returns the arithmetic mean of values," is the conventional Go summary line, and it is mostly there for documentation tools. The second paragraph is the one that earns its place. It explains a *decision*: why an empty slice is an error rather than a zero. That is information the code cannot carry on its own. You can see *that* it returns an error from line 12. You can only learn *why* from the comment.

This is the cleanest example in the whole demo of "a good name saves a comment." The bad version has a comment and still needs one. The good version has a name that does the explaining, and saves its comment for the one thing a name can't say.

### A gallery of names

The Go pair isn't unusual. Almost every bad file in the demo has the same problem. Here they are in one place:

| File | Names used | What they actually are |
|---|---|---|
| `go/bad/stats.go` | `process`, `d`, `t`, `x` | average, values, sum, value |
| `python/bad/stats.py` | `process`, `data`, `x` | mean, values, value |
| `javascript/bad/calc.mjs` | `calc`, `p`, `d` | applyDiscount, price, percentOff |
| `typescript/bad/shippingCost.ts` | `calcCost`, `x`, `m` | shippingCost, subtotal, isMember |
| `java/bad/Convert.java` | `calc`, `x`, `mode` | celsiusToFahrenheit / fahrenheitToCelsius, temperature |
| `kotlin/bad/Parse.kt` | `parse`, `s`, `r`, `x` | parseIntegers, input, values, raw |
| `rust/bad/lib.rs` | `a`, `b` | numerator, denominator |

Read down the middle column. `process` appears twice, and `calc` three times (once as `calcCost`). Those are the verbs people reach for when they haven't decided what the function is for. In my experience, a vague name is very often a sign of vague understanding. If the author couldn't name it precisely, they may not have understood it precisely, and that's a Thoughtful problem showing up through the Understandable lens.

The right-hand column is the fix, and every name in it is just the name of the thing in the problem's own language. `subtotal`, `isMember`, `percentOff`, `numerator`. None of them is clever. All of them are what a person would say out loud if you asked what the variable was.

The Rust one deserves a second look, because `a` and `b` are the most defensible names in the table. In a two-line function called `divide`, most readers will guess that `a` is divided by `b`. But "most readers will guess" is not the same as "every reader will know," and `divide(numerator, denominator)` costs nothing. It also makes the error message in the good version read naturally: the *denominator* was zero.

### Types are names, too

The TypeScript shipping function has a problem that sits halfway between names and types:

*Listing 5.3 · `demo/typescript/bad/shippingCost.ts` (line 1)*

```typescript
export function calcCost(x: any, m?: any): number {
```

Even with the vague names, a type would have helped. `x: number` would at least say "this is a quantity." `m: boolean` would say "this is a yes-or-no." `any` says nothing at all. It is a type annotation that means "don't ask." Chapter 4 looked at how that lets bad values in. Here the cost is to the reader: the signature has been stripped of every clue it could have carried.

Compare the good version's signature from Listing 3.4:

```typescript
export function shippingCost(subtotal: number, isMember: boolean): number {
```

You can understand that line without reading anything else in the file. That is the goal.

### Beyond names

Past names, a few things make the biggest difference:

- **One purpose per function or file**, so you can hold it in your head instead of five things at once.
- **Doing the same thing the same way everywhere**, so a pattern only has to be learned once.
- **A clear path from where something starts to where it ends**, without ten layers of indirection.
- **Plain over clever.**

The Java converter is a nice small example of the first one. `Convert.calc` does two jobs, chosen by a number. `TemperatureConverter` has two methods that each do one. You can read `celsiusToFahrenheit` in one glance, and you never have to hold the other conversion in your head at the same time.

Abstraction can clarify, but past a point it just moves the logic somewhere harder to find. That is a close cousin of the overbuilding I warned about in Chapter 4. Cleverness is the same story. A clever one-liner feels great to write and impresses everyone for about a day, but if it takes the next reader five minutes to decode, it was not a bargain. If it buys something real, like measurable speed, fine, but then it deserves a comment saying so.

## The explicit side: documentation

The explicit side is the documentation, which fills in what the code cannot. Code can tell you *what* is happening. It struggles to tell you *why*, what was ruled out, or how the pieces fit together.

### Comments: why, not what

Comments should explain why, not what. `// add one to the counter` above `counter++` is noise, while `// the vendor API is off by one for dates before 2000` is gold.

The demo has examples of both, and one that sits awkwardly in between. Here is the Java comment again:

*Listing 5.4 · `demo/java/bad/Convert.java` (lines 4 and 5)*

```java
    // mode: 1 = C to F, 2 = F to C
    public static double calc(double x, int mode) {
```

This comment isn't noise. It's necessary, because without it nobody could use the method. But that is exactly the problem. It is the only "why" in the whole file, and it is propping up the worst design decision in the file. When a comment is the only thing keeping code usable, that's usually a sign the code should change so the comment isn't needed. Here, two well-named methods make the comment unnecessary.

Now compare the good examples. Every doc comment in the good files spends its words on something the code can't say:

- The Go `Average` comment explains why an empty slice is an error (Listing 5.2).
- The Kotlin `ParseResult` comment explains why it carries two lists: so callers can "distinguish 'all values parsed' from a partial failure, instead of having to guess from an empty or short list" (Listing 4.9).
- The TypeScript constants explain their unit: `// minor currency units (cents)` (Listing 3.4).
- The Java private constructor says it is "not meant to be instantiated" (Listing 3.2).

None of them says "loops over the values" or "returns the result." The code already says that.

### READMEs: a front door

A README that says what the project is for, how to run it, and where to start reading goes a long way. A new person should not need a guide to find the front door. It doesn't have to be long. Three short paragraphs that answer those three questions are worth more than thirty pages nobody updates.

### Keep it current, or keep less of it

And keep it all current. I would argue a stale comment or an outdated README is worse than none, because it is confidently wrong. A reader who finds no comment will read the code. A reader who finds a wrong comment will believe it.

If the docs cannot be kept up, keep fewer of them and keep them close to the code, where they are more likely to be updated alongside it. A doc comment on the function gets seen by everyone who changes the function. A wiki page three links away gets seen by nobody until it's wrong.

(One of the good examples in this book originally had a doc comment that promised more than its code delivered: the JavaScript discount said money was never fractional, and then returned 99.9 cents. It's fixed now, and Chapter 4 and Appendix A tell the story. It's an honest illustration of how easily it happens even when everyone is trying.)

## How to take it too far

Understandable has its own ditch on the other side of the road:

- **Comments on everything.** If every line has a comment, the important ones get lost, and the reader learns to skip them all.
- **Names that try to say everything.** `calculateShippingCostForNonMemberOrdersBelowThresholdInCents` is precise, and nobody wants to read it twice. A good name is precise enough for its scope. A loop variable can be `v`. A public function can't.
- **Splitting for its own sake.** Breaking a clear twenty-line function into five four-line functions to meet a line limit can make it *harder* to follow, because now the reader has to jump around to see the whole flow.
- **Documentation as a substitute for fixing the code.** If explaining something takes a paragraph, consider whether it should be changed so that it doesn't.

If it takes me an afternoon to figure out what a function is for, I can predict with some confidence what the next change to it will cost.

Be kind to the future readers of your code. That future reader may be you, and you may have slept since then.

## Questions to carry

- Could I explain this to someone in two minutes?
- From the signature alone, can I tell what this does and how it can fail?
- Do the names match what things actually are, in the language of the problem?
- Does anything here do something its name doesn't promise?
- Do the comments explain *why*, or just restate *what*? Is any of them wrong?
- Would a new person know where to start reading?
