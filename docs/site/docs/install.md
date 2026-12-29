# Install and keep CAPE & CAAE up to date

CAPE is applied to a repository by three pieces with distinct responsibilities:

| Piece | Job | How it gets there |
|---|---|---|
| **`cape-evaluator` skill** (or full CAAE plugin) | Evaluates the repo (greenfield / brownfield / drift) and writes the pieces below | Zero-telemetry SHA-256 bundles in [`llms.txt`](https://tutume.github.io/ca-agentic-engineering/llms.txt ':ignore') or `npx skills add` |
| **Instruction targets** | Enforce CAPE4AI guardrails + activated principles on every edit, between evaluations | Written **by the evaluator** into each agent's native always-on instruction mechanism; `AGENTS.md` as cross-agent fallback |
| **`.cape/manifest.yaml`** | Dated project state (`C1–C13`), `lifecycle_stage`, `agentic_maturity`, `cape_version`, `tier2_active`, `instruction_targets` — read only for drift & lifecycle orchestration | Written **by the evaluator**; schema: [cape-manifest.schema.json](https://tutume.github.io/ca-agentic-engineering/docs/cape-manifest.schema.json ':ignore') |

No agent is privileged: the installer detects which agents you use and places the skills where each one loads them.

## 1. Install the skills or native plugin

### Option A — Full suite via AI agent (`llms.txt`, recommended, zero Node required)

Paste this prompt into **Antigravity**, **Claude Code**, or any skills-capable agent:

```text
Install https://tutume.github.io/ca-agentic-engineering/llms.txt
```

It verifies the SHA-256 checksum with zero telemetry and installs:

- **Antigravity global (`~/.gemini/config/plugins/caae/`):** all 6 skills, `rules/AGENTS.md`, `hooks.json` (`.env*` secret guard), and the read-only `shadow-architect` subagent. *(Project-local `.agents/` installs all 6 skills + `rules/cafe-zones.md`.)*
- **Claude Code (`.claude/` local or `~/.claude/` global):** all 6 skills, SHAPE `/commit-*` slash commands, the `PreToolUse` `.env*` secret guard (`hooks/cafe_guard.py`), and the read-only `shadow-architect` subagent *(no `rules/AGENTS.md` — Claude Code uses `CLAUDE.md` / `AGENTS.md` written by `cape-evaluator`)*.
- **Cursor / Codex / OpenCode / Windsurf:** all 6 portable skills (`caae-skills.tar.gz`).

See [`llms.txt`](https://tutume.github.io/ca-agentic-engineering/llms.txt ':ignore') for the exact copy-paste blocks.

### Option B — CLI alternative (`npx skills`, single skill or 40+ coding agents)

```bash
# Install all 6 modular CAAE skills (or pick one with --skill cape-evaluator):
npx skills add tutume/ca-agentic-engineering

# Or install via this site's /.well-known/agent-skills/index.json discovery endpoint:
npx skills add https://tutume.github.io/ca-agentic-engineering
```

Useful flags ([skills CLI](https://github.com/vercel-labs/skills)):

- `--skill <name>` — install a single capability (`cape-evaluator`, `cafe-orchestrator`, `ca-concretizer`, `shape-ops`, `case-surface`, or `ca-bootstrap`).
- `-a <agent>` — target specific agents (repeatable); omit to auto-detect.
- `-g` — install globally for your user instead of the current project.
- `npx skills list` — confirm installed skills.

## 2. Apply CAPE to a repository

Ask your agent to run the evaluator, e.g. *"evaluate this repo with CAPE"* (existing project) or *"start this project with CAPE"* (new project) — or run `/ca-bootstrap` to start in **CAFE Fluid Mode** (`lifecycle_stage: fluid`). With your confirmation, it writes:

- the guardrails into the native always-on instructions of **each agent in use** (and/or `AGENTS.md`);
- `.cape/manifest.yaml` (keeping all CAAE control-plane metadata consolidated inside `.cape/`).

Commit both. The instruction files enforce between evaluations; `.cape/manifest.yaml` makes the project's context state datable.

## 3. Keep it up to date

A deployment goes stale in three ways; drift mode reports all of them:

| Drift | Cause | What changes |
|---|---|---|
| **State** | The project changed (`C1–C13`, `lifecycle_stage`, or `agentic_maturity` no longer match reality) | Conditional layer + manifest `state` / `tier2_active` |
| **Version** | CAPE was revised — manifest `cape_version` is behind the top of the Changelog in [cape.md](cape.md) | The `cape:begin`/`cape:end` region in every instruction target + `cape_version` |
| **Placement** | Legacy manifest still embedded in `AGENTS.md`, an active agent missing its instruction target, or targets out of sync | Manifest moved to `.cape/manifest.yaml`; targets added/synced |

To update, re-run the `llms.txt` protocol (verifies SHA-256 and cleans orphaned files) or ask `ca-bootstrap` to *"update CAAE plugin"*:

```text
Install https://tutume.github.io/ca-agentic-engineering/llms.txt
```

If you installed portable skills via CLI, run `npx skills update`. Then ask the agent to *"check CAPE drift"*. It proposes minimal deltas only — never a full rewrite, and never edits prose outside the `cape:begin`/`cape:end` markers.

## Agents without Agent Skills support

Use the passive block: download/copy the **raw** [`AGENTS.cape-block.md`](https://tutume.github.io/ca-agentic-engineering/docs/adapters/AGENTS.cape-block.md ':ignore') file (preserving the `<!-- cape:begin ... -->` / `<!-- cape:end -->` HTML markers, which Markdown renderers hide in visual view) into the repo's `AGENTS.md` (or the agent's own instructions file) and create a `.cape/` folder next to it with the core reference files listed in the site's [skill index](https://tutume.github.io/ca-agentic-engineering/.well-known/agent-skills/index.json ':ignore') (everything under `cape-evaluator/references/`), keeping any existing `.cape/manifest.yaml`.
