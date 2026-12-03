# T.R.U.E. Code

## Introduction

There has been an absolute flood of articles and books written over the past few decades about the art of crafting source code. Each one has a definition of what "good" or even "perfect" code is or looks like. I have read quite a number of them over the years. I agree with many of them, and I have no expectation of coming close to a fraction of their expertise or intellect. I am but a simple engineer who has been in and around software for more years than I would like to admit. I also dabble in many other things such as woodworking, gardening, farming, etc., and I have noticed a correlating pattern emerging across many of these endeavors which may apply to software code and its quality. So, at the risk of adding one more drop to the sea of opinions and instructions on creating "good" code, please indulge me in another attempt to identify it.

Some very respected industry leaders have literally written the book on this. One of the foremost is *Clean Code: A Handbook of Agile Software Craftsmanship* by Robert Martin ("Uncle Bob"), which lays out a set of rules and markers based on his own experience. I am not trying to dispute or undermine anything in that book or others like it. But I do find myself wondering a few things. Has the book aged well as technology and languages have changed? How often are there legitimate reasons to break its rules? And are some rules a higher priority than others, with a few that are not worth the effort at all?

That leads me to a bigger question: what is the definition of *good code*? Is it how the code looks (formatting, naming conventions, the order of items in a file)? Is it how the directories and files are arranged? Is it the number of lines, or the absence of superfluous ones? Is it the amount and quality of the documentation in and around the code? Is it the level of advanced features used? Is it how much effort it takes an average developer to predict its behavior in X minutes? Is it how the future readers of the code feel when they open it? Is it some mixture of these, and are any of them more important than the others?

The honest answer is that "good" is harder to define than we like to admit. What I am offering here is not a replacement for any of those books, just another way of looking at it, a rubric for spotting code worth calling "good."

## A "True" Piece of Lumber

If you have spent any time around woodworking, you may have heard a board described as "true." It is a semi-nebulous term, but it generally means a board that is better than its peers (often from the very same tree). A true board is straight, and a good woodworker can tell it will *stay* that way by looking at its grain pattern, feeling its weight, and noting that it is evenly dried and free of knots. They are not guessing. They have watched hundreds of boards go onto decks and have seen which ones were still flat ten years later and which ones cupped by the second summer. Their eye is trained by the boards that failed as much as by the ones that held up.

Take a look at an older wooden deck and you will see boards of all different qualities:

- Some are cupped (shaped like a "U," with the edges raised above the middle) because the board had a poor grain pattern or was not installed with its natural tendency in mind.
- Some are crooked, and have even pulled out the nails or screws holding them down. These boards came from a part of the tree that was under tension until it was harvested, and now they refuse to be held unnaturally straight.
- Some have knot holes, because the wrong board was used for a spot that needed a solid surface.
- Some are starting to rot early, because too much of the young, vulnerable sapwood (as opposed to the inner, mature heartwood) was left exposed to the elements.

And then there are the rare "true" boards on that same deck. They are still straight, still flat, and still solid. I like to think the same is true of code, and the four ideas below are my attempt to describe why. Fair warning: the four board defects above do not line up one-to-one with the four ideas, and I am not going to force them to. It is the overall picture I am after.

Here is what interests me. A good woodworker doesn't need to wait ten years to know which board is true. Experience lets them read the signs up front. Developers do the same thing. Most of us have opened a file and felt a small knot in the stomach, because we have been burned by code that looked exactly like that. And most of us have opened another and thought, "oh good, someone knew what they were doing," because we have lived in code like that too. So can we describe the signs that experienced developers are reading, so that code can be judged before it has had a chance to age?

## T.R.U.E. (Thoughtful, Reliable, Understandable, Evaluated)

Before diving in, a quick note: these four overlap, and that is on purpose. Tests help the next reader understand the code. Thoughtful code tends to be easier to read. I am not offering four boxes to tick. I am offering four angles on the same piece of code, and a flaw can show up from more than one of them. Much like a board, straightness, grain, and dryness are not truly independent either.

Think of these four as ways of reading the grain. None of them can tell you for certain how the code will hold up in five years. What they can do is point at the signs that, in my experience, usually predict it. When you are reviewing code that has not aged yet, you are doing what that woodworker does: using what you have seen succeed and fail before to make an educated prediction. The more codebases you have lived in, the better those predictions get. If you don't have those years yet, borrow them from someone who does, and ask what they would be worried about.

If it helps to keep them apart, here is the one question I think each principle owns:

| Principle | The question it owns |
|---|---|
| **Thoughtful** | Was this the right thing to build, and the right way to build it? (Intent and fit) |
| **Reliable** | Does it behave correctly, every time? (Behavior) |
| **Understandable** | Can a person follow it? (Readability) |
| **Evaluated** | Can we prove it? (Evidence) |

One more thing before we start: how much of each of these you need depends on what is at stake. A weekend script that renames your photos does not need the same rigor as a system that moves people's money. A deck board that holds a flower pot is not held to the standard of one that carries a hot tub. Use your judgment about how true the code needs to be, and be honest with yourself when that answer is "very."

### Thoughtful

> Does this code show that someone stopped to understand what we're really trying to do, or did we just grab the first thing that worked?

We have all been there. The request needs to be done "yesterday," the pressure is on, and the temptation is to go with the first option that comes to mind (or the first search result on Google or StackOverflow, written, naturally, by someone who was also in a hurry). To be fair, the first option is sometimes the best one. But I always wonder whether the author and the team took the time to "move slow in order to move fast."

I have seen this play out many times. Someone pastes in a snippet to hedge against an edge case, or to satisfy the single sample input given in a sparse requirements document. The code works. It ships, and everyone moves on. Six months later it may still handle that one case, but it falls over on an input nobody thought about. The original author has long since moved on to "bigger and brighter things," and the poor person stuck debugging it has no idea why it was written that way. Nobody ever asked what realistic problems it was supposed to handle. It only had to meet a narrow set of requirements that have long since been forgotten.

Being thoughtful starts well before the first line is written. The best code I have worked with began with someone asking a few plain questions. What problem are we actually solving, and for whom? The request as written is often a proposed solution wearing the costume of a problem, and asking "what are you trying to accomplish?" is not being difficult. It is some of the cheapest debugging you will ever do. Do we need to build this at all? Sometimes the most thoughtful code is none, because an existing library, a feature already in the system, or a small change to a process does the job with far less to maintain.

The rest are more practical:

- What is the simplest thing that could work, and what would make it stop working?
- What does this need to fit into? A technically better approach that ignores the conventions, tools, and skills of the team around it is often the worse choice. A board can be perfect and still be wrong for the spot.
- What are we trading away?

Every choice costs something: speed for clarity, flexibility for simplicity, time now for time later. That is fine, as long as it is chosen with eyes open, even when the choice is "the quick way, for now."

You usually can't check this off a list, but it leaves marks in the code itself. Maybe it is a comment explaining a tradeoff, a name that reflects the real problem, or a note on an alternative that was considered and rejected. The marks are not always in the source file either. A commit message that says why, a pull request description with the context, or a short design note in the README all count. Those marks tell you not just the "what" but the "why." The code feels artisanal and bespoke, not cheap and copy/pasted. When I see a decision with no "why," I have learned to expect that the next person will either preserve it out of fear or rip it out and rediscover the reason the hard way.

A few disclaimers, because "be thoughtful" can be bent into some unhelpful shapes. It does not mean never borrowing: a snippet from StackOverflow, a library, or a suggestion from an AI assistant can be perfectly good, as long as someone understood it, checked that it fits, and could explain why it is there. Where the code came from matters less than whether anyone thought about it on the way in. Nor does it mean endless deliberation. A team that spends, say, three weeks debating a decision that takes ten minutes to reverse is just slow (and the meeting invites are multiplying). Save the careful thought for what would be expensive or hard to undo. And please don't build for every future you can imagine. Overbuilding usually comes from never deciding what the problem really is, so you cover every possibility instead. More on that under Reliable.

### Reliable

> Does it do the job correctly, every time, and fast enough to be useful?

By reliable, I mean it gets the right answer, and keeps getting it. Getting the answer right once, for one scenario and one set of inputs, is the easy part. The harder part is building something that holds up over the long haul, at a reasonable speed, and that handles more than the "happy path." It takes time and discipline to plan for when things go wrong.

Take a piece of code whose job is to put a list of data in a certain order. I would want to know:

- Does it produce the correct results, and does it do so predictably every time it is given the same input?
- What happens when the input is invalid? Does the code handle it, or at least clearly tell the caller something went wrong?
- Does it still behave reasonably with a tiny list and with a huge one, or is it just a "works on my machine" solution?

Now picture the same code reading that list from a service over the network. What happens when the service is slow, or returns half the data, or is simply down? Does the code retry, fail loudly, or quietly return a wrong answer? That last one worries me most, because it looks like success. Code that only handles the happy path tends to look fine until the first bad Friday night, and I have been paged for enough of those to spot the pattern now.

A word of caution, though, because this principle is easy to take too far. Reliable does not mean "defend against everything." I have seen code with retries wrapped in fallbacks wrapped in circuit breakers, with layers of abstraction and configuration built to survive failures that were never likely to happen. All that scaffolding is code too, and it has bugs of its own. Every extra layer is something else that can break, something else a reader has to understand, and something else that has to be tested. Sometimes the safety net is what ends up failing, and in ways that are much harder to diagnose than the original problem. A fence tall enough to keep out every conceivable animal also keeps you from getting your tractor through the gate.

The goal is to match the protection to the risk. Ask how likely a failure is, how bad it would be, and what the safeguard itself costs in complexity. If the mitigation is more fragile or harder to understand than the problem it guards against, congratulations, you have a more elaborate system. More reliable, maybe not. Handle the failures that are realistic and costly, fail loudly on the rest, and resist building for problems you only imagine. The simplest code that handles the risks you actually face is usually the most reliable code, because there is less in it to go wrong.

If I had to rank the four principles, this is the one I would put first. If the code doesn't work, there is really no point in asking whether it looks clean or is easy to understand. That said, the other three are what keep it working after the first release.

### Understandable

> Could someone new figure out what this does, and why, without having to ask me?

There are two ways to help them. One is explicit: a README, comments, and other documentation. The other is implicit: a clear flow of code where each piece has one purpose and nothing surprises you.

Even if the code produces the correct results *now*, what happens when something needs to change? There is a saying that "change is the only thing that will not change," and it is true of code. Dependencies change. Requirements change. Vulnerabilities are discovered. Desires change. Opinions change (usually right after a demo).

When that happens, someone has to understand the code quickly and accurately, and then apply some wisdom to modify it. If the code is understandable, the odds of success are high. If it has poor flow, isn't intuitive to an average experienced developer, or lacks the documentation it needs, the odds of a quality change drop significantly. (Tests also help the next reader see what the code is supposed to do, but we will get to those under Evaluated.)

First, a fair question: understandable to whom? Not to the author, who understands everything on the day they write it. Not to the most brilliant person on the team either. My yardstick is the average experienced developer who is new to this code, reading it without the author in the room. If that person can follow it, it is understandable enough.

The implicit side is the code explaining itself. Most of the work happens here because, in my experience, code is read far more often than it is written, and the reader is rarely looking at the documentation.

Names do a surprising amount of the heavy lifting. A good name saves a comment. A function called `calculateShippingCost` needs no explanation, while one called `process` makes you read the whole body to learn what it processes and, with some dread, what else it does. And `temp2` is where good intentions go to become permanent. The same goes for surprises in general: a function named `getUser` should not quietly update a record. If a reader would be startled by a side effect, the code is hiding something from them.

Past names, a few things make the biggest difference:

- One purpose per function or file, so you can hold it in your head instead of five things at once
- Doing the same thing the same way everywhere, so a pattern only has to be learned once
- A clear path from where something starts to where it ends, without ten layers of indirection
- Plain over clever

Abstraction can clarify, but past a point it just moves the logic somewhere harder to find. That is a close cousin of the over-building I warned about under Reliable. Cleverness is the same story. A clever one-liner feels great to write and impresses everyone for about a day, but if it takes the next reader five minutes to decode, it was not a bargain. If it buys something real, like measurable speed, fine, but then it deserves a comment saying so.

The explicit side is the documentation, which fills in what the code cannot. Code can tell you *what* is happening. It struggles to tell you *why*, what was ruled out, or how the pieces fit together. A README that says what the project is for, how to run it, and where to start reading goes a long way. A new person should not need a guide to find the front door. Comments should explain why, not what: `// add one to the counter` above `counter++` is noise, while `// the vendor API is off by one for dates before 2000` is gold. And keep it all current. I would argue a stale comment or an outdated README is worse than none, because it is confidently wrong. If the docs cannot be kept up, keep fewer of them and keep them close to the code, where they are more likely to be updated alongside it.

If it takes me an afternoon to figure out what a function is for, I can predict with some confidence what the next change to it will cost.

Be kind to the future readers of your code. That future reader may be you, and you may have slept since then.

### Evaluated

> How do we know it still works after the next change, and can we show someone else?

How do you know whether a piece of code, or an entire project, actually works? It is rare to find a project that still has the requirements, the meeting notes, and every change request from its early days. Features and modifications get added over time, and the behavior can end up dramatically different from the original intention. So how does a project give an organization confidence that it still "works"? How does a developer know that a dependency update didn't break something? I believe there is really only one sure way: tests. And by tests, I mean anything repeatable that gives a clear pass or fail, not just code.

Tests (unit and/or integration) are how we build confidence that a project still works as intended (or at least as implemented) and that its behavior is predictable. Not everything is worth the time to test. My rule of thumb: if the behavior would be called a "bug" when it doesn't do what the requestor expected (not what the developer interpreted), or if a change in the results would matter, it should be tested somehow.

Tests can take many forms:

- Code "unit tests" (JUnit, Jest, etc.)
- Documented steps for a human to perform
- Lists of requests and the expected responses (e.g., Postman collections and tests)

The less ambiguity and the less room for human error, the better. Code with no tests is code where every change is a small bet. I have watched teams stop touching files like that, and then the file quietly turns into a place nobody dares to go.

So what makes a test worth having? A few things, I think:

- It checks what the code is supposed to *do*, not how it happens to do it
- It passes when the code is right and fails when it is wrong, every time
- It is fast
- It says clearly what broke and what was expected

The first matters more than people think. A test that locks in the internal steps breaks whenever someone improves the implementation, even though nothing the user cares about has changed. The second is about trust: a test that fails randomly teaches the team to shrug at red builds, and then a real failure gets shrugged at too. And fast matters because the quicker the feedback, the more often people run it. A suite that takes, say, an hour to run is, in my experience, a suite people stop running.

Where to spend your tests follows from the rule of thumb above: the core behavior the business depends on, the boundaries where your code meets other systems, the tricky edge cases you found with the "what if?" questions, and every bug you fix. That last one is cheap and valuable. A bug that has been fixed once, with a test to prove it, is much less likely to come back unnoticed.

The other ditch is too many tests. I warned about overbuilding under Reliable, and tests are code too, so the same warning applies. A bigger suite is not a better suite, and tests that do not protect behavior anyone cares about are not free insurance. Every test adds time to every run, for every developer, every day. A few seconds multiplied across a team and a year is a lot of lost hours, and in my experience a slow build changes behavior: people batch up their changes, skip the checks, or wander off and lose their focus. Each test also has to be read, updated, and fixed when it breaks, and tests tied to implementation details turn every refactor into two jobs. When hundreds of low-value tests fail together over a trivial change, the one failure that matters is hard to find, and noise trains people to ignore the results. Worst of all is the false confidence. A high count or coverage number feels like safety, but it measures how much code ran, not whether the right things were checked. A suite can be, say, 95% covered and still miss the one behavior that matters.

Some common signs of tests that are mostly bloat:

- Tests for simple getters, setters, and pass-through code that has no logic of its own.
- Tests that verify the framework or a library works. That is the maintainers' job, not yours.
- Tests that mock out so much that they only confirm the code calls what the test told it to call. The code has been thoroughly tested against itself.
- Many near-duplicate tests that exercise the same behavior with trivially different inputs.
- Tests written only to turn a coverage dashboard green.

Here is how I judge a test: *if this fails, will it tell me something I actually care about?* And the reverse: *if I refactor the code without changing its behavior, does this test break anyway?* If the first answer is "no" or the second is "yes," the test is costing more than it gives, and I would not be afraid to delete it. Gardeners prune. It is not a character flaw.

None of this means testing less where it counts. Just test on purpose.

As for the "can we show someone else?" part of the question: a test that anyone can run, and that gives the same clear result for everyone, is evidence. "It works on my machine" is an opinion. A passing run in a shared build is a fact that someone else can check without taking your word for it.

## Reading the Grain Without the Years

Everything above leans on experience, and that is a fair complaint. "Just have seen enough bad code" is not advice anyone can act on this afternoon. A new woodworker can't instantly look at a board and feel what ten years of decks have taught the old hand. But they can learn a handful of simple checks that catch much of what the veteran would catch. The same goes for code. You do not need the scars to ask the questions that the scars would have taught you.

What follows is a set of things anyone can do, starting today, to foresee problems in code they have not seen fail yet. None of them require intuition. They are habits, and in my experience the intuition tends to arrive later as a side effect of practicing them.

### Ask "what if?" on purpose

Experienced developers often do this without thinking. You can do it deliberately, one input at a time. For any piece of code, walk through these:

- **What if it's empty?** An empty list, an empty string, a missing value, zero.
- **What if it's huge?** A thousand times more records than the example you were given.
- **What if it's weird?** Negative numbers, special characters, very long text, dates in another time zone, names with apostrophes.
- **What if it's slow or gone?** The network call, the database, the file, the other team's service.
- **What if it happens twice?** The same request submitted twice, or two users doing it at the same instant.
- **What if it fails halfway?** Step one succeeded, step two blew up. What state is everything left in?

You won't find a problem every time. But when you do, it is often one of these six, in my experience, and it is far cheaper to find it at your desk than on a Friday night.

### Look for knots

You can often sense trouble before you understand a single line. Very long functions or files, for one: if you can't see the whole thing on a screen or two, it is probably doing more than one job. Deep nesting, with `if` inside `if` inside a loop, usually means there are paths nobody has fully thought through. Vague names like `data`, `temp`, `handle`, `process`, and `manager` suggest the author couldn't name it precisely, and may not have understood it precisely. The same block copied in three places means a future fix will land in two of them. An empty `catch`, or a failure that returns a default value as though nothing happened, is the "looks like success" problem from the Reliable section, and it is easy to spot once you know to look. A bare `86400` or `"status_7"` with no explanation is a decision with no "why."

None of these is proof of a bad board. They are knots, and a knot is worth a closer look even if it is sometimes perfectly fine where it sits.

Two more habits help. Before modifying something, ask: *if I touch this, what else do I have to touch?* If the honest answer is "I'm not sure," that uncertainty is itself a finding, and the commit history can back it up. Files that get edited in nearly every commit, or that are edited together every time, often point to where the design is under strain. The other habit is to pick one real piece of data and trace it from where it enters the system to where it ends up, then trace what happens when it is wrong at each step. In my experience, many bugs live at the handoffs: between functions, between services, between a person's expectation and the code's interpretation.

If you still can't tell whether something works, find a way to watch it. Run it with a tiny, ordinary input and then a nasty one. Write a test for the surprising case you just thought of, and if you can't write one, ask why, because hard-to-test code is often code with hidden dependencies or too many jobs. A temporary log line or a trip through the debugger will tell you whether what you *believe* is happening is what *is* happening. Being wrong in a small experiment is a lot cheaper than being wrong in production.

### Ask the questions out loud

A lot of what an experienced reviewer brings is a few questions they ask without thinking. You can ask them too, of the code, the author, or yourself:

- "What problem was this meant to solve?" *(Thoughtful)*
- "What's the worst thing that happens if this goes wrong?" *(Reliable)*
- "Could I explain this to someone in two minutes?" *(Understandable)*
- "How would I know if I broke it?" *(Evaluated)*

If any of those draws a blank, you have found the spot to slow down.

You can also shorten the timeline by getting other people's years instead of waiting for your own. Ask a senior person not "is this good?" but "what would you be nervous about here?" Read the post-mortems, public ones and your own team's, which are a catalog of boards that failed with the cause attached. Read the bug tracker and old commits for the code you're working on, because the bug fixes show where it has already split. And keep your own list: every time something bites you, write down the sign you wish you had noticed. Over time, that list becomes the start of your trained eye.

None of this makes you infallible, and a clean pass doesn't guarantee a true board. For the photo-renaming script, a quick "what if it's empty?" is plenty. For the code that carries the hot tub, do all of it, and ask someone with more years to look as well.

## Conclusion

Back to that old deck for a moment. The woodworker doesn't wait ten years to know which boards will hold. They read the signs, because they have seen how it goes. That is all I am hoping for with T.R.U.E.: four ways of reading the grain of a piece of code, so that you can tell, earlier than the weather will, whether it is going to stay straight.

It is not an all-encompassing, exhaustive checklist or a standard to enforce in code review. It is four questions to ask when you look at a piece of code, whether you wrote it yesterday or inherited it ten years ago. Was it *thoughtful*? Is it *reliable*? Is it *understandable*? Has it been *evaluated*?

I am sure there are boards I have missed, and I would not be surprised if you disagree with some of my ordering or my examples. That is fine. I would love to hear where this holds up and where it falls apart.
