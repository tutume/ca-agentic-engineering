# SHAPE

A local-first git commit convention that tracks maintenance type, human vs.
AI authorship, real effort and an audit trail — with no dependency on GitHub,
GitLab or any SaaS.

---

## Quick start

```bash
# 1. Copy hooks, scripts, templates and commands to the target repository
cp -r frameworks/shape/framework/tools/v1.0/git /path/to/repo/git-standards
cp frameworks/shape/framework/templates/v1.0/gitmessage /path/to/repo/git-standards/gitmessage
cp frameworks/shape/framework/templates/v1.0/pre-commit-config.yaml /path/to/repo/git-standards/pre-commit-config.yaml
cp -r frameworks/shape/framework/tools/v1.0/claude/commands /path/to/repo/git-standards/claude-commands

# 2. Enter the repository and run setup (installs hooks, .gitmessage, aliases, pre-commit and /commit-*)
cd /path/to/repo/
bash git-standards/scripts/setup.sh

# 3. For existing history
bash git-standards/scripts/classify-retroactive.sh

# 4. Review the ambiguous ones
bash git-standards/scripts/review-unknown.sh

# 5. See the report
bash git-standards/scripts/report.sh
```

---

## File layout

```
git-standards/
├── hooks/
│   ├── commit-msg               # Validates the format on commit
│   ├── prepare-commit-msg       # Injects the trailer template
│   └── post-commit              # Post-commit actions (gtm, watson)
│
├── scripts/
│   ├── setup.sh                 # Full setup of the system
│   ├── classify-retroactive.sh  # Classifies history with git notes
│   ├── review-unknown.sh        # Interactive review of ambiguous commits
│   └── report.sh                # Distribution and effort report
│
├── claude-commands/             # Copied from framework/tools/v1.0/claude/commands/
│   ├── commit-interview.md      # /commit-interview — guided setup
│   ├── commit-retroactive.md    # /commit-retroactive — classifies history
│   ├── commit-report.md         # /commit-report — analysis and insights
│   └── commit-changelog.md      # /commit-changelog — generates a semantic changelog
│
├── gitmessage                   # Copied from framework/templates/v1.0/gitmessage
└── pre-commit-config.yaml       # Copied from framework/templates/v1.0/pre-commit-config.yaml
```

---

## Commit format

```
type(domain/module)[!]: imperative description

Body explaining why (not what).

Author-mode: human | ai | pair | review | autonomous | unknown
Agent: claude-sonnet-4-6          (if ai, pair or autonomous)
Agent-task: what the agent did
Agent-iterations: 3
Human-effort: 2h 30m
Agent-effort: 15m
Risk: low | medium | high | critical
Financial-impact: yes | no         (financial systems)
Audit: required | no               (compliance)
Compliance: BACEN | LGPD | PCI-DSS
Affects: scope1, scope2            (side effects)
BREAKING CHANGE: what breaks       (mandatory with !)
decision: ADR-NNN                  (mandatory with !)
Migration: scripts/migrations/...
Rollback: how to undo
Refs: #123
Tested-by: staging
Reviewed-by: person@example.com
```

---

## Maintenance types

| Type | Maintenance | When |
|---|---|---|
| `fix` | Corrective | Something broke and is being repaired |
| `feat` | Perfective | New capability or improvement |
| `adapt` | Adaptive | The environment changed (dependencies, infra, regulation) |
| `refactor` | Preventive | Improves structure without changing behavior |

---

## Author-mode

| Value | Meaning |
|---|---|
| `human` | The human wrote everything |
| `ai` | The agent generated; the human prompted and reviewed |
| `pair` | Real human + agent collaboration |
| `review` | The human wrote; AI reviewed/suggested |
| `autonomous` | The agent executed on its own under a contract/spec |
| `unknown` | Retroactive — origin not determined |

---

## Per-project configuration

Define the scopes in `.cape/commit-standards.conf` (legacy fallback: `commit-standards.conf` at the repository root):

```ini
[standards]
  project = my-project
  domains = accounts reports infra

  modules-accounts = payable receivable ledger
  modules-reports = income balance cashflow
  modules-infra = ci deploy db

[effort]
  tracker = gtm    # none | gtm | watson
```

The hooks read `[standards]` and `effort.tracker`: only the chosen timer is queried, and with `none` (or without the key) none is.

---

## Installed git aliases

```bash
git log-fix        # corrective commits
git log-feat       # perfective commits
git log-refactor   # preventive commits
git log-adapt      # adaptive commits
git log-breaking   # breaking changes
git log-ai         # commits by an AI agent
git log-effort     # commits with recorded effort
```

---

## Effort tracking

### gtm (automatic)
```bash
brew tap git-time-metric/gtm && brew install gtm && gtm init
# Tracks saves in the editor and attaches them to the next commit
gtm status    # effort in the current session
gtm report    # history per commit
```

### watson (manual)
```bash
brew install watson
watson start fix/my-module +investigation
watson stop && watson start fix/my-module +implementation
watson stop
# Use the reported time in the Human-effort trailers
```

---

## Retroactive application

```bash
# Preview (without applying)
bash git-standards/scripts/classify-retroactive.sh --dry-run

# Apply from a date on
bash git-standards/scripts/classify-retroactive.sh --since 2025-01-01

# Review the ones that were not classified automatically
bash git-standards/scripts/review-unknown.sh

# Sync notes with the remote (quotes are mandatory in zsh)
git push origin 'refs/notes/*'
```

---

## Slash commands (Claude Code)

Copy the files in `claude-commands/` to `.claude/commands/` in your repository:

```bash
mkdir -p .claude/commands
cp frameworks/shape/framework/tools/v1.0/claude/commands/*.md .claude/commands/
```

Then in Claude Code:
- `/commit-interview` — guided interview to configure the project
- `/commit-retroactive` — classifies history with AI assistance
- `/commit-report` — report with analysis and insights
- `/commit-changelog` — generates a semantic changelog grouped by ISO/IEC 14764 type

---

## Full documentation

- [SPEC.md](../../spec/v0.2/SPEC.md) — full technical specification with grammar, all trailers and examples
- [AGENTS.md](claude/AGENTS.md) — instructions per AI agent (Claude Code, Cursor, Copilot, OpenCode, Antigravity)
