# Chapter 9: Conclusion

Back to that old deck for a moment.

The woodworker doesn't wait ten years to know which boards will hold. They read the signs, because they have seen how it goes. That is all I am hoping for with T.R.U.E.: four ways of reading the grain of a piece of code, so that you can tell, earlier than the weather will, whether it is going to stay straight.

## What the examples showed

Looking back over the demo code, a few things stand out to me, and none of them are about any one language.

**The bad versions were not careless.** Most of them had some sign that the author was thinking. The JavaScript discount checked its price. The Python mean caught its error. The Java converter had a comment explaining its modes. The bad tests had descriptive names and, in two cases, real assertions. These weren't written by people who didn't care. They were written by people who stopped one question too early.

**The good versions were not elaborate.** Not one of them added a framework, a retry, a configuration file, or a layer of abstraction. The biggest change in any of them was a few lines of validation and a better name. The Java converter got more reliable by getting *simpler*. Being true is mostly about care, not size.

**The four lenses kept pointing at the same knots.** The silent `return 0` in the Java converter was a Reliable problem, caused by a Thoughtful decision, hidden by an Understandable problem, and allowed to ship by an Evaluated one. Most real flaws are like that. You can come at them from any of the four sides, and whichever side you start on, you'll usually find the others.

**A green build proved nothing on its own.** Every bad test in the demo passes. That one fact is, I think, the most useful thing in the whole book to carry into your next code review.

## Four questions

T.R.U.E. is not an all-encompassing, exhaustive checklist or a standard to enforce in code review. It is four questions to ask when you look at a piece of code, whether you wrote it yesterday or inherited it ten years ago.

- Was it **thoughtful**? *Was this the right thing to build, and the right way to build it?*
- Is it **reliable**? *Does it behave correctly, every time?*
- Is it **understandable**? *Can a person follow it?*
- Has it been **evaluated**? *Can we prove it?*

And alongside them, the two warnings that run through every chapter:

- **Stakes decide rigor.** The flower pot and the hot tub need different boards.
- **More isn't better.** Safeguards, abstractions, documentation, and tests are code too. Protection that's more fragile than the risk it covers makes things worse, not better.

## Where to go from here

If you want to keep practicing, the demo code is there for exactly that. Review a file, write down what you see, and compare it with the answer key. Then review some real code, yours or your team's, with the questions from Chapter 7. Keep your own list of the knots that bite you. In a year, that list will be worth more than this book.

If you work with an AI coding assistant, take the skill from Chapter 8, adjust it to your team, and run it as a final review pass. It's not a substitute for your own eye. But it is a useful second reader, and the habit of asking it, "what would you be nervous about here?" is the same habit this book has been trying to build in people.

## An invitation

I am sure there are boards I have missed, and I would not be surprised if you disagree with some of my ordering or my examples. That is fine. Every woodworker I've learned from had opinions about grain that the next one disagreed with, and they were all better for the argument.

I would love to hear where this holds up and where it falls apart.
