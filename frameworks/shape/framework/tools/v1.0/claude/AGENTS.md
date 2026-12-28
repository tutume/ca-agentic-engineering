# SHAPE — Configuration per AI Agent

> A single convention block, pasted into the instruction file each tool reads.
> An instruction is not an enforcement: what validates the message is the `commit-msg` hook
> (installed by `git/scripts/setup.sh`).

---

## Convention block (copy)

````markdown
## Commit convention (SHAPE)

Format: `type(domain/module)[!]: imperative description` (header of at most 72 chars)

Types: `fix` (corrective) · `feat` (perfective) · `refactor` (preventive) · `adapt` (adaptive).
Scopes: only those in `.cape/commit-standards.conf` (or `commit-standards.conf` at the root).

Trailers, in a single block at the end of the message:

```
Author-mode: human|ai|pair|review|autonomous|unknown
Agent: <model identifier>               (mandatory in ai, pair, autonomous)
Agent-task: <what was done>             (recommended)
Risk: low|medium|high|critical          (recommended in fix and feat)
Refs: STORY-NNN                         (when there is a story)
BREAKING CHANGE: <what breaks>          (mandatory with !)
decision: ADR-NNN                       (mandatory with !)
Migration: / Rollback: / Affects:       (recommended with !)
```

Rules for the agent:

1. Declare your own `Author-mode` and `Agent`; without them the hook rejects the commit.
2. Do not fill in `Human-effort` or `Human-review`: only the human knows.
3. `Agent-effort` and `Agent-iterations` are optional; only with a measured value.
4. On a breaking change, confirm that the ADR exists; if it does not, tell the human before committing.
````

---

## Where to paste it

| Tool | Project file |
|---|---|
| Claude Code | `CLAUDE.md` (it can import the rest with `@AGENTS.md`); without a `CLAUDE.md`, recent versions read `AGENTS.md` |
| Codex, OpenCode | `AGENTS.md` |
| GitHub Copilot | `.github/copilot-instructions.md` (it also reads `AGENTS.md`) |
| Antigravity | `.agents/rules/commits.md`, starting with the frontmatter `trigger: always_on` (without a valid `trigger` the rule is ignored) |
| Cursor | `AGENTS.md` (check Cursor's current documentation) |

---

## Slash commands (Claude Code)

`setup.sh` copies the files in `claude/commands/` to the repository's `.claude/commands/`.

- `/commit-interview` — interviews the developer and generates the full configuration
- `/commit-retroactive` — classifies existing history with git notes
- `/commit-report` — generates a report of the commit distribution
- `/commit-changelog` — generates a changelog grouped by ISO/IEC 14764 motivation

---

## Expected behavior per Author-mode

| Author-mode | Who writes the commit message | Human-effort | Agent-effort |
|---|---|---|---|
| `human` | The human writes everything | Total time | N/A |
| `ai` | The agent writes, the human reviews | Prompting + review | Generation time |
| `pair` | Collaboration — the agent writes, the human directs | Total human time | Agent time |
| `review` | The human wrote; AI reviewed | Total time | N/A (AI generated no code) |
| `autonomous` | The agent executed on its own under a contract/spec | N/A (`0m` / omitted) | Agent time |

---

## Value of the Agent trailer

Use the model identifier the tool reports. Without the exact model, use the tool name (`cursor`, `copilot`).
