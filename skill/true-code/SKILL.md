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
