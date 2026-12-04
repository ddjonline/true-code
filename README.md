# T.R.U.E. Code

A rubric for spotting code worth calling "good," plus an agent skill that applies it when reviewing or cleaning up code.

- [TRUE_Code.md](TRUE_Code.md): the background behind the rubric
- [skill/true-code/SKILL.md](skill/true-code/SKILL.md): the agent skill

## The idea

A good woodworker can look at a board and tell whether it will stay straight, before it spends ten years on a deck. T.R.U.E. is an attempt to describe the signs experienced developers read in code, so it can be judged before it has had time to age.

The four principles overlap on purpose. They are four angles on the same code, not four boxes to tick.

| Principle | The question it owns |
|---|---|
| **Thoughtful** | Was this the right thing to build, and the right way to build it? |
| **Reliable** | Does it behave correctly, every time? |
| **Understandable** | Can a person follow it? |
| **Evaluated** | Can we prove it? |

A few ideas run through all four:

- **Stakes decide rigor.** A script that renames photos doesn't need the rigor of code that moves money.
- **More isn't better.** Safeguards, abstractions, and tests are code too. Protection that is more fragile or complex than the risk it covers makes things worse.
- **Experience can be borrowed.** Asking "what if?" on purpose, looking for knots, and asking a senior person what worries them all help when you haven't lived through the failures yet.

The essay is a personal take, not a standard. These are one engineer's observations and they may not hold everywhere.

## The skill

`true-code` reviews code through the four lenses. It works in two modes:

- **Review:** reports findings and changes nothing. This is the default for PRs and other people's code.
- **Cleanup:** fixes findings in place, then reports what changed and what was left for a human. This is the default right after code has been generated.

It is meant to run as a final pass next to language, framework, style, and security skills, not replace them. Repo rules (CLAUDE.md, AGENTS.md, linters, formatters) take priority over it, and it only covers the diff or the code just generated.

What it checks, in short:

- **Thoughtful:** purpose, fit with the codebase, needless dependencies and overbuilding, decisions with no "why"
- **Reliable:** boundaries and edge cases, swallowed errors, invented APIs, failure handling, safeguards that cost more than the risk
- **Understandable:** names, surprises, consistency, indirection, comments and docs
- **Evaluated:** tests for behavior that matters, flaky or can't-fail tests, and low-value tests that only slow the build

Findings are grouped by lens and ranked as blocker, should fix, or suggestion. If it finds nothing, it says so and stops.

### Installation

A skill is a folder containing `SKILL.md`. Copy the `skill/true-code` folder from this repo into the location your agent reads. Use a project location to share it with a team through the repo, or a personal one to use it everywhere on your machine.

```sh
git clone <this-repo-url>
cd true-code
```

#### Claude Code

```sh
# Personal (all projects)
mkdir -p ~/.claude/skills
cp -R skill/true-code ~/.claude/skills/

# Or project (this repository only)
mkdir -p .claude/skills
cp -R skill/true-code .claude/skills/
```

Claude Code picks up new skills during a session. Invoke it with `/true-code`, or let Claude load it when a request matches the skill's description.

#### OpenCode

OpenCode searches several locations, including the Claude and shared ones:

```sh
# Personal
mkdir -p ~/.config/opencode/skills
cp -R skill/true-code ~/.config/opencode/skills/

# Or project
mkdir -p .opencode/skills
cp -R skill/true-code .opencode/skills/
```

OpenCode also reads `.claude/skills` and `.agents/skills`, so a copy placed for Claude Code or Codex is found automatically.

#### Codex

```sh
# Personal (all repos)
mkdir -p ~/.agents/skills
cp -R skill/true-code ~/.agents/skills/

# Or repository
mkdir -p .agents/skills
cp -R skill/true-code .agents/skills/
```

Codex normally detects new skills automatically. If it doesn't show up, restart Codex.

#### GitHub Copilot

```sh
# Personal (CLI and VS Code)
mkdir -p ~/.copilot/skills
cp -R skill/true-code ~/.copilot/skills/

# Or project
mkdir -p .github/skills
cp -R skill/true-code .github/skills/
```

Copilot also reads `.claude/skills` and `.agents/skills` in a project, and `~/.agents/skills` for personal skills. Which locations work depends on the Copilot surface (CLI, VS Code, cloud agent) and version. For cloud agent sessions, personal skills must live in a `.copilot/skills` folder in your dotfiles repo, so a project install is simpler there.

#### One copy for several agents

Codex, OpenCode, and Copilot all read `.agents/skills` (project) and `~/.agents/skills` (personal), so a single copy there covers all three. Claude Code reads `.claude/skills` and `~/.claude/skills`, and OpenCode and Copilot read those too.

### Using it

Ask the agent to use the skill, for example:

- "Use the true-code skill to review this diff."
- "Run true-code on the code you just wrote and clean it up."

### Notes on compatibility

The install paths above come from each tool's own documentation. The skill follows the Agent Skills `SKILL.md` format, but it has not been verified in every agent listed, and these tools change quickly. If a path doesn't work, check the current docs for your tool:

- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [OpenCode skills](https://opencode.ai/docs/skills/)
- [Codex skills](https://learn.chatgpt.com/docs/build-skills)
- [GitHub Copilot agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)

## License

Apache License 2.0. See [LICENSE](LICENSE).
