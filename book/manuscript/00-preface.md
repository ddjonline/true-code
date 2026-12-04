# Preface

This book started life as a short essay. I wrote it to get a nagging idea out of my head: that the way an experienced woodworker sizes up a board has a lot in common with the way an experienced developer sizes up a piece of code. The essay was meant to be a few pages. It kept growing, mostly because every time I made a claim, someone (often me) asked, "Show me." This is my attempt to show you.

The essay put forward four ideas, which I call T.R.U.E.: code that is **Thoughtful**, **Reliable**, **Understandable**, and **Evaluated**. The ideas have not changed much in the move from essay to book. What has changed is that each one now comes with real code next to it, so you can see the difference instead of taking my word for it.

## Who this is for

I had two readers in mind.

The first is the developer with a few years behind them who has a growing sense that some code is "better" than other code but has trouble saying why. You have probably felt that small knot in the stomach when opening certain files. I want to help you put words to that feeling, and then turn the feeling into questions you can ask on purpose.

The second is the experienced developer, team lead, or reviewer who already reads the grain without thinking about it and wants a way to hand that skill to someone else. If you have ever left a code review comment that said "this feels off" and struggled to explain it, this book is partly for you, too.

You do not need to be an expert in any particular language. The examples are deliberately small, and I explain what matters in each one.

## What this book is not

It is not a style guide, and it is not a replacement for the many fine books on writing good software. I mention *Clean Code* by name in the first chapter because it is the one most people have read, but there are many others, and I owe a lot to all of them. I am not trying to settle any arguments about tabs and spaces, or about how long a function should be.

It is also not a checklist. I will say this several times, because it is the easiest thing to get wrong about T.R.U.E. The four principles are four angles on the same piece of code. They overlap on purpose. A single flaw can show up from more than one of them, and that is fine.

## About the examples

Every code listing in this book comes from a small set of sample files that live alongside it in the `demo/` directory. There are seven languages: Go, Java, JavaScript, Kotlin, Python, Rust, and TypeScript. Each language solves one tiny problem (averaging some numbers, converting a temperature, working out a shipping cost) and solves it twice: once in a `good` version and once in a `bad` version.

That pairing is the heart of the book. The most useful thing I can show you is not a perfect piece of code by itself, or a broken one by itself, but the *same task done two ways*, side by side. That is how a woodworker learns, too. You don't learn much from a single good board. You learn by setting it next to a cupped one from the same tree and asking what is different.

A few notes on the samples:

- **They are small on purpose.** Real code that has these problems is usually buried in a few thousand lines of other code. Here, each problem is isolated so you can see it clearly. The trade-off is that a few of them look obvious. In my experience, they are much less obvious at four in the afternoon on a Thursday, in a file you didn't write, with a deadline on top of you.
- **The bad ones are realistic.** None of them is nonsense. They compile, they run, and most of them have tests that pass. That last part matters, and Chapter 6 spends some time on it.
- **The good ones were not perfect the first time.** Two of the "good" examples had real flaws that a careful review missed, and they were only caught while this book was being written. They have been fixed, and Appendix A tells the story, because that is the honest state of most real code.
- **You do not need to run them.** But you can. Appendix B explains how the samples are organized, how they were reviewed, and how to check them yourself.

## How to read it

The chapters are meant to be read in order the first time through.

Chapter 1 tells the woodworking story that gives T.R.U.E. its name. Chapter 2 introduces the four principles together and takes a single small file through all four of them at once, so you can see how they overlap before we pull them apart. Chapters 3 through 6 take one principle each. Chapter 7 is the practical one: what to do if you do not have the years of experience that make all of this feel natural. Chapter 8 looks at what changes when much of the code is written by an AI assistant, and introduces a tool for that world. Chapter 9 wraps up.

After that, the book works better as a reference. Each principle chapter ends with a short list of questions, and Chapter 7 collects the habits that I find most useful day to day.

## A note on the skill

Alongside this book, the same repository contains an "agent skill," a set of instructions that lets an AI coding assistant review code using the T.R.U.E. lenses. Chapter 8 introduces it and reproduces it in full, so you can copy it and adjust it to suit your team. The examples in this book were used to test that skill, and the results of that review are summarized in Appendix B. You don't need the skill to use the book, and you don't need the book to use the skill, but they were built from the same ideas and they keep each other honest.

Finally, a confession up front: these are one engineer's observations. They have held up for me, across a lot of years and a lot of codebases, but I would not be surprised if some of them fall apart in places I have never worked. If you find one of those places, I would like to hear about it.
