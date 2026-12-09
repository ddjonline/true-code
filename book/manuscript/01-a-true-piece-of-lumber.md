# Chapter 1: A True Piece of Lumber

## One more drop in the sea

There has been an absolute flood of articles and books written over the past few decades about the art of crafting source code. Each one has a definition of what "good" or even "perfect" code is or looks like. I have read quite a number of them over the years. I agree with many of them, and I have no expectation of coming close to a fraction of their expertise or intellect. I am but a simple engineer who has been in and around software for more years than I would like to admit. I also dabble in many other things such as woodworking, gardening, farming, and so on, and I have noticed a pattern emerging across many of these endeavors which may apply to software code and its quality. So, at the risk of adding one more drop to the sea of opinions and instructions on creating "good" code, please indulge me in another attempt to identify it.

Some very respected industry leaders have literally written the book on this. One of the foremost is *Clean Code: A Handbook of Agile Software Craftsmanship* by Robert Martin ("Uncle Bob"), which lays out a set of rules and markers based on his own experience. I am not trying to dispute or undermine anything in that book or others like it. But I do find myself wondering a few things.

Has the book aged well as technology and languages have changed? Many of the rules were written in a world of large, long-lived, object-oriented codebases. Plenty of code still looks like that. Plenty does not. A forty-line Python script that glues two services together, a React component, a Terraform module, and a Rust library that has to be fast and correct all have different shapes, and it is fair to ask whether one set of rules can fit them all equally well.

How often are there legitimate reasons to break the rules? Anyone who has worked on a team for a while has seen a rule followed so faithfully that the code got worse. A function split into six smaller functions to satisfy a line limit, each one named something like `handleStep3`, is not easier to read. It has just moved the confusion around.

And are some rules a higher priority than others, with a few that are not worth the effort at all? If you only had an hour to improve a file, which rule would you reach for first? Most rule books do not say, and in my experience that is where a lot of the disagreement in code review comes from. Two reviewers can agree on every rule and still argue for an afternoon because they weigh them differently.

## What is "good," anyway?

That leads me to a bigger question: what is the definition of *good code*?

Is it how the code looks: the formatting, the naming conventions, the order of items in a file? Is it how the directories and files are arranged? Is it the number of lines, or the absence of superfluous ones? Is it the amount and quality of the documentation in and around the code? Is it the level of advanced features used? Is it how much effort it takes an average developer to predict its behavior in a few minutes? Is it how the future readers of the code feel when they open it? Is it some mixture of these, and are any of them more important than the others?

Each of those has its champions, and each of them, taken alone, can be gamed. Formatting can be perfect on code that gives the wrong answer. A test suite can show 95% coverage on code that nobody can change. Documentation can be thorough and also confidently wrong. Short code can be short because it skipped every case that matters.

The honest answer is that "good" is harder to define than we like to admit. What I am offering here is not a replacement for any of those books, just another way of looking at it: a rubric for spotting code worth calling "good," and, I hope, for spotting it early.

## Reading a board

Go into any home improvement store on a busy weekend and you will see people picking through the stacks of lumber. Most of the boards in a bundle are straight, with only a few obviously crooked ones, and those crooked ones are easy to set aside. Some shoppers grab boards without a second look. Others take their time, inspecting each one from several angles before choosing. Those careful woodworkers are looking for "true" boards.

If you have spent any time around woodworking, you may have heard a board described as "true." It is a semi-nebulous term, but it generally means a board that is better than its peers, often from the very same tree.

A true board is straight, and a good woodworker can tell it will *stay* that way by looking at its grain pattern, feeling its weight, and noting that it is evenly dried and free of knots. They are not guessing. They have watched hundreds of boards go onto decks and have seen which ones were still flat ten years later and which ones cupped by the second summer. Their eye is trained by the boards that failed as much as by the ones that held up.

I want to dwell on that for a moment, because it is the whole idea of this book. In the lumber yard, every board in the stack is straight. They were all milled flat. They all passed inspection. If you judged them only by whether they were straight *today*, you would buy them all, and some of them would let you down. The woodworker is judging something else. They are reading signs that predict how the board will behave once it is out in the weather, under load, for years.

Code is exactly like this. On the day it is merged, almost all code "works." It passed review, the tests went green, and the feature shipped. What we actually care about is how it behaves six months later, when the requirements have shifted, the original author has moved on, a dependency has been updated, and someone has to change it in a hurry.

## An old deck

Take a look at an older wooden deck and you will see boards of all different qualities:

- **Some are cupped**, shaped like a "U," with the edges raised above the middle. The board had a poor grain pattern or was not installed with its natural tendency in mind.
- **Some are crooked**, and have even pulled out the nails or screws holding them down. These boards came from a part of the tree that was under tension until it was harvested, and now they refuse to be held unnaturally straight.
- **Some have knot holes**, because the wrong board was used for a spot that needed a solid surface.
- **Some are starting to rot early**, because too much of the young, vulnerable sapwood (as opposed to the inner, mature heartwood) was left exposed to the elements.

And then there are the rare "true" boards on that same deck. They are still straight, still flat, and still solid.

I like to think the same is true of code, and the four ideas in this book are my attempt to describe why. Fair warning: the four board defects above do not line up one-to-one with the four ideas, and I am not going to force them to. It is the overall picture I am after.

That said, I suspect you have seen each of those boards in code:

- The **cupped** board is code that fought its surroundings. It may have been fine in isolation, but it was installed against the grain of the system around it: a new pattern where an old one already existed, a library nobody else on the team knew, a structure that fit the example and not the real problem.
- The **crooked** board is code that was held straight by force. It worked only because the inputs in testing happened to be friendly, and the first time real data showed up, it pulled its own nails out.
- The **knot hole** is a weak spot nobody noticed until someone stepped on it: an empty input, a missing field, a network call that never came back.
- The **early rot** is code that was fine for a while, but nothing protected it, so every small change let a little more water in. No tests, no documentation, no record of why it was built that way. It didn't fail all at once. It softened, change by change, until nobody trusted it.

## The interesting part

Here is what interests me most. A good woodworker doesn't need to wait ten years to know which board is true. Experience lets them read the signs up front.

Developers do the same thing. Most of us have opened a file and felt a small knot in the stomach, because we have been burned by code that looked exactly like that. And most of us have opened another and thought, "oh good, someone knew what they were doing," because we have lived in code like that too.

That reaction is not magic, and it is not taste. It is pattern recognition built from consequences. You have seen what happens to code with names like `process` and `temp2`. You have seen what happens when an error is caught and quietly thrown away. You have been the person paged on a Friday night because a function returned zero instead of failing. Your stomach remembers, even if you couldn't list the reasons on the spot.

So can we describe the signs that experienced developers are reading, so that code can be judged before it has had a chance to age? And, just as important, can we describe them well enough that someone *without* all those scars can learn to read them too?

That is what the rest of this book tries to do. The next chapter introduces the four signs, which I call T.R.U.E., and walks a single small file through all four of them, so you can see how they work together before we take them one at a time.
