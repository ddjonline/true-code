# Demo fixtures

Example code used as input for the `true-code` skill's test passes.

Each language folder pairs two scenarios:

- `good/` — code that should review cleanly, with few or no findings.
- `bad/` — code with deliberate flaws, one or more per T.R.U.E. lens.

Files are small and self-contained so each pair isolates a narrow set of
signals. The bad examples are realistic rather than nonsense: they compile
and run, but they contain the kinds of flaws the skill is meant to catch —
swallowed errors, plausible-but-wrong defaults, vague names, magic numbers
with no recorded "why", untested behavior, and tests that cannot fail.
