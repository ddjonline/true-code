# Testing the true-code skill

The skill in `skill/true-code/SKILL.md` is agent instructions, so "testing" it
has two halves:

1. **Deterministic checks** — validate the skill document and the fixtures it
   reviews against. These are `run.sh` (Linux / macOS) and `run.bat` (Windows).
2. **Behavioral review** — actually run the skill over `demo/` and compare its
   report to `expected-findings.md`. This is an agent/LLM step, not a script.

## Deterministic checks

Linux / macOS (`run.sh`):

```sh
./test/run.sh
```

Windows (`run.bat`):

```bat
test\run.bat
```

It verifies:

- `SKILL.md` exists, has `name: true-code`, a `description`, and a section for
  each of the four lenses (Thoughtful, Reliable, Understandable, Evaluated).
- Every `demo/<language>/{good,bad}` folder has 1–3 non-empty files.
- The fixtures that can run locally behave as intended:
  - Python: the "good" helper is correct and rejects empty input; the "bad"
    helper silently returns 0 (flaw present, syntax valid).
  - JavaScript: `node --test` passes on both (the "bad" one passes because its
    test is happy-path-only).
  - Java: the main sources compile.
  - go / rust / kotlin / typescript: skipped when their toolchain isn't
    installed (as in this repo's default environment).

The script exits non-zero on any failure, so it can gate a CI step.

### Windows notes

`run.bat` is the command-prompt equivalent of `run.sh` and checks the same
things; run it from the repo root in `cmd.exe` (not PowerShell — PowerShell
does not execute `.bat` directly):

```bat
test\run.bat
```

Differences from the shell version, because plain `cmd` has no `command -v`,
`grep`, `find`, or heredocs:

- Tool detection uses `where` and the `PATH` environment variable.
- Skill-document checks use `findstr` (`/b` for line starts, `/c:` for a
  literal string).
- Directory-file counting uses `for /r`.
- The Python checks are one-line `python -c` commands. The script looks for
  `python`; if your Python is `py` or `python3`, edit that name in the
  `where python` and the two `python -c` lines.
- File-line endings are CRLF; keep them that way if you edit the file (some
  editors silently convert to LF, which confuses `cmd.exe`).

Both scripts skip the same unavailable toolchains (go, rust, kotlin,
typescript) and exit `0` on success or `1` on any failure.

## Behavioral review

Have an agent load the skill (`skill/true-code`) and review each fixture in
review mode (report only, change nothing), then check the output against
`test/expected-findings.md`:

- For each `bad/` file, the report should flag every lens listed for it.
- For each `good/` file, the report should say "No findings." (or only
  `suggestion`-level notes).

The answer key names the *concerns*, not the wording; judge on whether the
skill surfaced the same lens and the same underlying problem.

If a fixture is wrong — for example a "good" file that genuinely has a flaw,
or a "bad" file whose flaw the answer key missed — fix the fixture and the
answer key together, then re-run `run.sh`.

The results of the latest review pass, and a per-principle map of which file
to cite for what, live in `../book/examples-guide.md`.
