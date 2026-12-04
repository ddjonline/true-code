# Chapter 8: Reading the Grain When the Code Writes Itself

## A different lumber yard

For most of my career, every line of code I reviewed had been typed by a person. Sometimes a person in a hurry, sometimes a person copying from StackOverflow, but a person, who had at least looked at each line on the way in and could, in principle, be asked why it was there.

That is no longer a safe assumption. A growing share of the code I see now was drafted by an AI assistant and accepted by a person, sometimes after careful reading and sometimes after a glance. I use these tools myself, every day, and I have no interest in arguing about whether we should. They are here, they are useful, and they are getting better. The question for this book is narrower: does any of what we've covered still apply, and if so, what changes?

My short answer is that all four principles apply more than ever, and one thing about how we use them changes a lot.

## What changes: paint hides grain

When you buy a painted board, you can't see the grain. That's why furniture makers are suspicious of paint. It isn't that painted boards are always bad. It's that the paint hides the very signs they would normally use to judge them.

AI-generated code tends to arrive painted.

Look back at the knots from Chapter 7: vague names like `process` and `calc`, missing doc comments, bare numbers, a lone happy-path test. Every bad file in the demo has several of them. They are the visible signs that let a reviewer, even an inexperienced one, sense trouble before understanding a single line. Now picture those same flaws written by a modern assistant. In my experience, you'd get a function called `calculateAverage` with a tidy docstring, typed parameters, consistent formatting, and a test file with four well-named tests. And it might still catch `ZeroDivisionError` and return `0`, and one of those four tests might still assert that the empty case returns `0`.

That is the part that changes. **The surface signals that used to correlate with quality no longer do.** Polish is now nearly free, so polish tells you very little. A reviewer who has learned to relax when the names are good and the comments are thorough will relax at exactly the wrong moments.

A few other things change along with it:

- **Volume.** An assistant can produce in a minute what used to take an afternoon. Review time hasn't shrunk to match. The temptation is to read faster, and reading faster is how the quiet failures get through.
- **Nobody to ask "why."** The Thoughtful lens leans on the question "why was it done this way?" With generated code, there often isn't a why. It was done that way because it was a plausible way to do it. If the person who accepted it can't explain it, then for practical purposes nobody can.
- **Confident documentation.** Generated comments read well, and they can describe what the code *ought* to do rather than what it does. Appendix A tells the story of a doc comment in this book's own good examples that promised money would never be fractional, while the code returned 99.9 cents. A person wrote that one. An assistant can write a hundred like it before lunch.
- **Plausibility is the default output.** Chapter 4 argued that the more plausible a wrong answer is, the more dangerous it is. A language model is, quite literally, a machine for producing plausible text. Most of the time plausible and correct line up. When they don't, the result is the most dangerous kind of wrong.

## What doesn't change

The four questions are the same:

- Was this the right thing to build, and the right way to build it?
- Does it behave correctly, every time?
- Can a person follow it?
- Can we prove it?

None of them asks who typed the code. That's why I think they hold up. They're about the board, not the sawmill.

And one rule hasn't changed at all: **whoever merges it owns it.** "The AI wrote it" is the new "I just copied it from StackOverflow," and it carries exactly as much weight. Chapter 3 said that borrowed code is fine as long as someone understood it, checked that it fits, and could explain why it's there. Generated code is borrowed code. The rule applies unchanged.

## The four lenses, for generated code

Each lens has a few failure patterns that, in my experience, show up much more often in generated code than in hand-written code. None of them is unique to AI. They're just the knots that this particular sawmill tends to leave.

### Thoughtful: it built exactly what you asked for

An assistant answers the request it was given. Chapter 3 warned that the request as written is often "a proposed solution wearing the costume of a problem." A person might push back on that. An assistant usually builds the costume, faithfully and well.

Watch for:

- **The prompt solved, not the problem.** If the request was "add a retry to this call," you'll get a retry, even if the real problem was a missing timeout.
- **Overbuilding.** Generated code tends toward the elaborate: an interface with one implementation, a configuration option nobody asked for, a helper class for something used once. It's the "build for every future you can imagine" ditch, dug very quickly.
- **Reinventing what's already there.** The assistant may not know that your codebase already has a date helper, a retry wrapper, or a logging convention, so it writes new ones. It's the hand-written `sum` from Listing 3.5, at the scale of a whole project.
- **Not fitting the grain of the codebase.** A different error-handling style, a different test framework, a new dependency for something the standard library does. Each is a cupped board, fine on its own and fighting everything around it.

The fix starts before the code exists: tell the assistant what problem you're solving, what the stakes are, and what conventions it has to fit. Most assistants will read repository instruction files (`AGENTS.md`, `CLAUDE.md`, and the like). Those are a good place to write down the conventions you'd otherwise have to repeat in every request.

### Reliable: invented APIs and polite failures

Two patterns stand out.

**Invented APIs.** Generated code sometimes calls functions, flags, or packages that don't exist, or that exist but behave differently than assumed. The code looks completely reasonable, because it was generated to look reasonable. The only defense is to check: does this import exist, at this version, with this signature, and does it do what the code assumes?

**Polite failures.** Assistants are often trained, in effect, to avoid crashes. The result is a lot of code that catches an exception and returns something harmless-looking: an empty list, a `None`, a `0`, a default config. That is the Python `process` from Chapter 4 (`except ZeroDivisionError: return 0`), and it is, in my experience, the single most common serious flaw in generated code. It looks careful. It's the opposite.

The "what if?" questions from Chapter 7 work exactly as well on generated code as on anything else. If anything, they matter more, because the code was most likely shaped by the example in the prompt, and the example in the prompt was almost always the happy path.

### Understandable: fluent isn't the same as clear

Generated code is usually fluent: it reads smoothly, line by line. That's not the same as understandable. Watch for:

- **Comments that restate the code.** `# Loop through the items` above a loop. It's the `// process the data` problem from Listing 5.1, with better grammar.
- **Comments and docs that overpromise.** Check every claim a doc comment makes against the code underneath it. "Never panics." "Thread-safe." "Validates input." These are promises, and they deserve the same skepticism as any other.
- **Inconsistency across a codebase.** Each generated piece may be internally consistent and still differ from the last one: different names for the same concept, different patterns for the same job. "Doing the same thing the same way everywhere," from Chapter 5, is hard to get when each piece was written fresh.
- **Leftovers.** Unused imports, unused helpers, debug output, placeholder `TODO`s. Small, but they're noise that the next reader has to filter.

### Evaluated: the code tested against itself

This is where I'm most careful, because generated tests are the easiest thing in the world to accept. They're tedious to write by hand, and the assistant writes them instantly, and they pass.

Of course they pass. When the same tool writes the code and then writes the tests by reading the code, the tests tend to check what the code does, not what it should do. That's exactly how `test_empty_data_returns_zero` (Listing 6.1) gets written: the code returns `0`, so the test checks for `0`, and the bug is now locked in. In Chapter 6's words, "the code has been thoroughly tested against itself."

Watch for:

- **Tests derived from the implementation.** Ask: would this test exist if all I'd shown the assistant was the requirement?
- **Tests that can't fail.** No assertion, or mocks that only echo their setup.
- **Tests changed to pass.** When a test fails and the assistant "fixes" it, check whether it fixed the code or weakened the test. An assertion that quietly changed from `== 2.5` to `is not None` is a red flag.
- **Too many tests.** Generated suites can be large, near-duplicate, and slow. Chapter 6's bloat list applies in full.

The best habit I know is to write, or at least specify, the important test cases myself, from the requirement, *before* asking for the implementation. Then the tests are evidence about the code, rather than a description of it.

## Habits for working with an assistant

A few practical habits, roughly in the order you'd use them:

1. **State the problem, not just the solution.** Include what it's for, who uses it, what the stakes are, and what it has to fit into.
2. **Keep the pieces small.** A diff you can read in five minutes gets read. A diff that takes an hour gets skimmed.
3. **Read every line you merge.** If you can't explain a line, you don't own it yet.
4. **Run it.** Build it, run the tests, try the nasty input. Generated code is especially prone to "looks right, isn't," and running it is the cheapest way to find out.
5. **Ask the assistant the senior engineer's question.** Not "is this good?" but "what would you be nervous about here?" and "what inputs would break this?" Assistants are often better at critiquing code than at writing it on the first pass, and they are tireless about it.
6. **Match the rigor to the stakes.** A throwaway script generated in thirty seconds needs a thirty-second check. Code that moves money needs everything in Chapter 7, and a human reviewer who has been burned before.

That fifth habit is the bridge to the rest of this chapter. If assistants are good at critiquing code, and the four lenses are a good way to critique code, the obvious move is to hand the assistant the lenses.

## The `true-code` skill

Alongside this book, the repository contains an **agent skill** called `true-code`. A skill is a short set of instructions, in a plain Markdown file named `SKILL.md`, that an AI coding assistant can load when a task calls for it. Several assistants support the same basic format: a small header saying what the skill is and when to use it, followed by the instructions themselves.

`true-code` is this book, condensed into instructions an assistant can follow. It reviews code through the four T.R.U.E. lenses and reports what it finds, or fixes what it finds and reports what it changed.

### What it's for, and what it isn't

It's meant to be a **final pass**, run after code is generated or changed, next to whatever other skills, linters, and checks you already use. It isn't a linter, a style guide, or a security audit, and it says so: it defers to those tools for their specifics and reports only what they don't cover. Your repository's own rules always come first.

It isn't a substitute for your own eye, either. When it was run over this book's demo code, it found every flaw that had been planted (Appendix B). It also missed two real flaws in the good examples, which a person found later (Appendix A). That's a good result for a review pass, and an honest picture of what any review can and can't do.

### Two modes

The skill works in two modes:

- **Review** reports findings and changes nothing. It's the default for pull requests, other people's code, and anything you've asked it to "review."
- **Cleanup** fixes findings in place, then reports what changed and what was left for a human. It's the default right after the assistant has generated code in the same session, or when you ask it to tidy or harden something.

In cleanup mode it fixes only the serious findings, with the smallest change that keeps the intended behavior, and asks before doing anything that a human should decide: changing a public interface, deleting or weakening a test, adding a dependency, or redesigning something. It also has to report what it actually ran and what passed, rather than claiming it verified things it didn't.

### Proportion is built in

The two warnings that run through this whole book are written directly into the skill. It's told to scale its rigor to the stakes and say what it assumed. And it's told that too much is a flaw as well as too little: "Safeguards, abstractions, and tests are code too. Don't demand one that is more fragile or complex than the risk it covers." A review tool that only ever asks for more will make code worse, and I wanted this one to be able to say "this is overbuilt" or "these tests are bloat" as readily as "this needs a test."

## The skill, in full

Here is the complete skill, exactly as it ships in the repository. I'm including it in full, rather than just pointing to the file, because I'd like you to read it as much as run it. It's short, about eighty lines, and every rule in it maps back to something in Chapters 3 through 7.

It's released under the Apache 2.0 license. Copy it, use it as is, or adjust it to fit your team. The next section has some suggestions for doing that.

*Listing 8.1 · `skill/true-code/SKILL.md`*

```markdown
---
name: true-code
description: Review and clean up code, especially AI-generated code, with the T.R.U.E. rubric (Thoughtful, Reliable, Understandable, Evaluated). Use after generating or changing non-trivial code, when reviewing a diff or PR, when asked to tidy or sanity-check code, or whether it is ready to ship. Runs as a final pass alongside language, framework, and security skills.
license: Apache-2.0
compatibility: Follows the Agent Skills SKILL.md format. Written with Claude Code in mind and not verified in other agents. Review mode needs no tools. Cleanup mode works best with file-editing and command-running tools. No network access or dependencies required.
metadata:
  author: Darren Jones
  version: "1.3.0"
  last-updated: "2026-12-03"
---

# T.R.U.E. Code Review

Review or clean up code through four overlapping lenses, not a checklist. Use judgment about what applies. Report each flaw once, under the lens where it matters most. Scale rigor to the stakes (script vs. money/security/PII) and state your assumption.

Proportionality cuts both ways: too little safety, testing, or design is a flaw, and so is too much. Safeguards, abstractions, and tests are code too. Don't demand one that is more fragile or complex than the risk it covers.

## Scope and modes
- Trivial changes (renames, formatting, comments, config values): quick check for Reliable issues only. No full review.
- **Review** (default for a PR, someone else's code, or "review this"): report only. Change nothing.
- **Cleanup** (default right after code was generated in this session, or when asked to clean up, tidy, or harden): fix findings in place, then report. If unclear which applies, review first and offer cleanup.
- Cover the diff or the code just generated. Don't refactor unrelated code. Mention it as a suggestion.
- Repo rules win: CLAUDE.md, AGENTS.md, CONTRIBUTING, linters, formatters. Defer to language, framework, style, and security skills for their specifics. Report only what they don't cover.

## Thoughtful: right thing, built the right way?
- Purpose is inferable from request, PR, names, comments. If not, ask. Don't guess.
- Did the author ask: What problem, for whom? Is building needed at all (existing library or feature)? What is the simplest thing that could work? Does it fit the codebase's conventions? What tradeoffs were accepted?
- Flag tradeoffs, workarounds, magic numbers, and convention breaks with no "why." The why may live in a commit message, PR description, or design note.
- Borrowed code (library, StackOverflow, AI) is fine if understood and fitted to the actual problem. Flag the signs it wasn't: fits one example only, clashes with codebase style, unused code, tutorial names.
- Flag reinvented repo/stdlib utilities, needless dependencies, YAGNI, gold-plating, and under-engineering against stated requirements. If it looks overbuilt, ask whether the problem was ever pinned down.
- Save scrutiny for decisions that are expensive or hard to undo.

## Reliable: correct under all conditions?
- Trace the main path. Check boundaries, null/empty/zero, off-by-one, overflow, time zones, encoding, determinism.
- Probe: huge or weird input; dependency slow or gone; the same request twice (idempotency, races); failure halfway (partial state).
- Trace one real value from entry to exit. Check each handoff between functions, services, and the requester's expectation.
- Verify that imported packages, APIs, and flags exist and behave as assumed. Generated code may invent them.
- Validate at trust boundaries. Flag swallowed errors, ignored return values, and fallbacks that return plausible wrong results (highest severity).
- External calls need timeouts, bounded retries, idempotency, and defined down-behavior.
- Check leaks, error-path cleanup, shared mutable state, missing transactions, N+1, and unbounded loops or memory. Require evidence for performance claims.
- Security: check input handling, authn/authz, and secrets. Defer deep audits to a security skill.
- Failures are observable. Logs don't leak sensitive data.
- Match protection to risk (likelihood, impact, the safeguard's own complexity). Flag stacked retries, fallbacks, circuit breakers, abstraction layers, or defensive checks for failures that are unlikely or cheap. Prefer handling realistic, costly failures and failing loudly on the rest.

## Understandable: can a newcomer follow what and why?
- Yardstick: an average experienced developer new to this code, no author present.
- One purpose per function and module. Treat length and nesting as signals, not limits.
- Behavior matches the name (a `getX` that writes is a defect). No hidden side effects, global state, or mutated arguments.
- Names are accurate, consistent, and domain-based. Flag vague ones (`data`, `temp`, `process`, `manager`).
- Same thing done the same way. Flag a new pattern where one exists, and style that differs from the surrounding code.
- Clear path from entry to exit. Flag indirection that hides logic. Plain over clever: a clever trick needs a measurable payoff and a comment.
- Comments explain why, not what. Flag restating comments, stale comments (they mislead), commented-out code, placeholder TODOs, debug output, and unused imports, parameters, or helpers. Public APIs get doc comments.
- README says what the project is for, how to run it, and where to start. Docs and changelog change with behavior.
- Low coupling, no cycles. Ask what else must change if this changes. Touching many files, or files that always change together, signals strain.

## Evaluated: how do we know it works and keeps working?
- A test is anything repeatable with clear pass/fail. Automated beats manual.
- Test what would be a bug in the requester's eyes, or whose change would matter. Say why if skipping. Name untested code that matters as a risk.
- Spend tests on core behavior, boundaries with other systems, tricky edge cases, and every fixed bug (regression test). New behavior gets tests.
- A good test checks behavior, not implementation. It is deterministic, independent, fast, and fails with a clear message. Flag flaky tests and untestable designs.
- Flag tests that can't fail (no assertions, mocks that only echo the setup) and tests deleted, weakened, or skipped to pass.
- Flag low-value tests as bloat, since they slow the build, add maintenance, bury signal, and give false confidence: getters, setters, and pass-through code; framework or library behavior; near-duplicates; tests written only for a coverage number.
- Judge a test by two questions: if it fails, does it tell us something we care about? If a refactor leaves behavior unchanged, does it break anyway? Deleting a test that fails these is acceptable. Don't demand coverage percentages.
- Build, lint, and tests run in CI.

## Cleanup procedure
1. Establish intent from the request, diff, and surrounding code. If unclear, ask before changing anything.
2. Fix **blocker** and **should fix** findings with the smallest change that preserves intended behavior. Leave suggestions in the report.
3. Ask before changing public interfaces, deleting or weakening tests, adding dependencies, or making design-level changes.
4. Run the repo's local build, lint, and tests. Skip anything that needs credentials or network access or has side effects, and say so. Report actual results. If something can't be run or fails, say so. Don't claim it is verified.
5. Report what changed, what was left for a human, and open questions.

## Output
- Group findings by lens (T/R/U/E), most severe first. Severity:
  - **blocker**: wrong behavior, data loss, a security hole, or tests that would hide one
  - **should fix**: likely to cause a bug or real confusion soon
  - **suggestion**: optional improvement
- Each finding: file:line, issue, why it matters, fix or question. In cleanup mode, mark each as fixed or left, with the reason.
- Skip nitpicks that don't affect behavior, readability, or risk. Say when over-engineering or over-testing is the finding.
- Separate facts from inferences, and phrase inferences as questions.
- Mention a lens only if it has findings. End with one summary line. If nothing is found, say "No findings." and stop.
```

## Reading the skill against the book

If you've read the earlier chapters, most of the skill will look familiar. A rough map:

| Skill section | Where it comes from |
|---|---|
| Opening paragraphs (lenses, not a checklist; stakes; proportion) | Chapter 2 |
| Scope and modes | This chapter |
| Thoughtful | Chapter 3, plus "borrowed code" and the overbuilding warning |
| Reliable | Chapter 4 and the "what if?" questions from Chapter 7, plus invented APIs from this chapter |
| Understandable | Chapter 5, plus "what else do I have to touch?" from Chapter 7 |
| Evaluated | Chapter 6, including the bloat list and the two test questions |
| Cleanup procedure | This chapter: smallest fix, ask before big changes, report what was really run |
| Output | Severity levels, "separate facts from inferences," and "No findings." when there's nothing to say |

A few rules are worth calling out, because they exist specifically for generated code:

- **"Verify that imported packages, APIs, and flags exist and behave as assumed. Generated code may invent them."** The invented-API problem from earlier in this chapter.
- **"Flag tests that can't fail ... and tests deleted, weakened, or skipped to pass."** The "tests changed to pass" problem.
- **"Report actual results. If something can't be run or fails, say so. Don't claim it is verified."** Assistants can be tempted to report success optimistically. This rule makes the report itself evidence, in the Chapter 6 sense: something checkable rather than an opinion.
- **"Separate facts from inferences, and phrase inferences as questions."** A review that says "this is wrong" when it means "this might be wrong" trains people to ignore it, just like a flaky test does.
- **"If nothing is found, say 'No findings.' and stop."** A reviewer that always finds *something* isn't being thorough. It's generating noise. Saying nothing is a legitimate result.

## Installing and using it

A skill is just a folder containing `SKILL.md`. To install it, copy the `skill/true-code` folder into the place your assistant looks for skills. That location differs by tool, and these tools change quickly, so check your tool's current documentation. At the time of writing, the common locations were:

| Assistant | Personal (all projects) | Project (shared through the repo) |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenCode | `~/.config/opencode/skills/` | `.opencode/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| GitHub Copilot | `~/.copilot/skills/` | `.github/skills/` |

Several tools also read each other's locations (`.agents/skills` and `.claude/skills` are widely supported), so a single project copy can often serve a whole team using different assistants. The repository's top-level `README.md` has the exact commands for each tool. The skill follows the common `SKILL.md` format but hasn't been verified in every assistant listed, so treat the table as a starting point.

Once it's installed, you can ask for it by name, or let the assistant load it when a request matches its description. Some examples:

- "Use the true-code skill to review this diff."
- "Run true-code on the code you just wrote and clean it up."
- "Review this pull request with true-code. This code handles payments, so treat the stakes as high."
- "Use true-code in review mode on `src/billing/`. Don't change anything."

The third example is worth copying. Telling the reviewer what's at stake changes how hard it should look, exactly as it would for a person.

### What a report looks like

The skill groups findings by lens, most severe first, with a file and line, the issue, why it matters, and a fix or a question. For the Java converter from Chapter 2, a review-mode report would have roughly this shape. (This is an illustration written to the skill's output rules, not a saved transcript. Real reports vary in wording.)

```text
Thoughtful
- should fix · Convert.java:5 · Direction is encoded as an int `mode` (1/2),
  with bare 9, 5, 32. The meaning lives only in a comment. Split into
  celsiusToFahrenheit / fahrenheitToCelsius and name the constants.

Reliable
- blocker · Convert.java:12 · Any mode other than 1 or 2 returns 0, a plausible
  temperature, with no error. Callers can't tell a bug from a reading.
  Remove `mode` (see above) or throw on unknown values.

Understandable
- should fix · Convert.java:5 · `calc(x, mode)` says nothing at the call site.
  Name the operation and the parameter.

Evaluated
- should fix · Convert.java · No tests. The formulas and the unknown-mode
  path are unchecked. Add freezing/boiling and round-trip tests.

Summary: 1 blocker, 3 should fix. The silent `return 0` is the one to fix first.
```

Notice that the same root cause, the `mode` dial, shows up under three lenses, but each finding is about something different. The skill is told to report each flaw once, under the lens where it matters most, which keeps a report from repeating itself.

## Adjusting it for your team

I'd rather you adapt this skill than use it unchanged forever. It encodes one engineer's view, and your codebase isn't mine. Some suggestions:

- **Add your conventions, or point to them.** If your team has rules about error handling, logging, or test structure, either add a line for each or, better, keep them in your repository's instruction files (the skill already defers to `CLAUDE.md`, `AGENTS.md`, and `CONTRIBUTING`).
- **Remove what your tools already cover.** If a linter enforces unused imports and a security scanner handles secrets, those lines are just noise for the reviewer. Shorter instructions tend to be followed more closely.
- **Set your default stakes.** If everything in your repository handles payments or medical data, say so near the top, so the reviewer doesn't have to be told every time.
- **Tune the severities.** If your team treats any untested public function as a blocker, write that down. If you'd rather never see suggestions, say so.
- **Keep it short.** The temptation, once a skill works, is to add a rule for every mistake it misses. Resist it, or at least prune as often as you add. A long, rule-heavy prompt has the same problems as a long, rule-heavy style guide: the important rules get lost among the trivial ones. Gardeners prune. It's not a character flaw.
- **Test your changes.** The repository's `test/` folder shows one way: a set of small good and bad examples, an answer key of what each should trip, and a harness that checks the basics. Changing the skill without re-running something like it is changing code without running the tests.
- **Change the version and metadata.** If you fork it, update the `metadata` block so nobody mistakes your version for this one, or this one for yours.

## How to take it too far

The skill has its own ditch, and it's the same one this whole book keeps warning about.

A clean report from an automated reviewer isn't proof that code is true, any more than a green build is. It means the reviewer didn't find anything it was looking for. If you start treating "No findings." as permission to stop reading, you've just moved the false confidence from your test suite to your review tool.

The opposite mistake is just as real: running the skill on everything, at full rigor, and acting on every suggestion. That turns a useful second reader into a nagging one, and the team will learn to ignore it, the same way they learn to ignore a flaky test.

Use it the way you'd use a sharp colleague with a good eye and no context. Let it look. Take its blockers seriously. Treat its suggestions as suggestions. And keep reading the grain yourself, because the knots it misses are exactly the ones you'll need your own eye for.

## Questions to carry

- Could I explain every line of this generated code to someone else? If not, do I own it yet?
- Did the assistant solve the problem, or the prompt?
- Do the APIs, packages, and flags it uses actually exist, and behave as the code assumes?
- Where does it catch an error, and what does it return instead?
- Were the tests written from the requirement, or from the code? Did any test change just to pass?
- Does every promise in the comments match what the code does?
- What did I tell the reviewer, human or AI, about the stakes?
