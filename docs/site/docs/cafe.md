# CAFE — Context-Aware Fluid Engineering ☕

> **Safe Evolving Vibe Coding** — an AI-assisted fluid engineering methodology and runtime kit for builders of **all skill levels** (from senior engineers prototyping at thought-speed to **Governed Citizen Developers**). Usable **100% standalone** or as the fluid entry ramp to **[CAPE](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks)**.

*Related concepts & search anchors:* **Safe Evolving Vibe Coding** · **Governed Vibe Coding** · **Governed Citizen Developer** · **Shadow AI Governance** · **Fluid-to-Hardened Engineering** · **Prototype-to-Production Graduation Ramp**.

---

## Overview

**CAFE (Context-Aware Fluid Engineering)** resolves the false choice between bureaucratic upfront specifications (PRDs, rigid schemas before a single hypothesis is tested) and chaotic, throwaway *vibe coding* (leaked credentials, tangled coupling, unmaintainable Shadow AI apps).

Whether you are a **staff engineer** validating a feature in 20 minutes or a **non-technical domain expert (Governed Citizen Developer)** building an internal operational tool, CAFE provides a safe, sandboxed runway where code evolves progressively across three operational zones:

```text
[ FLUID ZONE ]  ─────────>  [ HARDENING ZONE ]  ─────────>  [ PRODUCTION / GRADUATION ]
 (Safe Evolving              (Contracts, Tests &             (Context-Proportioned Rigor
  Vibe Coding)                Module Boundaries)              — Zero Over-Engineering)
```

---

## 1. Standalone Usage (CAFE Only — Zero External Dependencies)

You can adopt **CAFE on its own** in any project without installing CAPE, SHAPE, Concretizations, or CASE:

```text
Install https://tutume.github.io/ca-agentic-engineering/llms.txt
```

Installs the full native plugin (with `PreToolUse` `.env*` hooks and the `shadow-architect` subagent) in Antigravity or Claude Code, and the portable skills in other agents. For standalone CLI-only skill install (without native hooks): `npx skills add tutume/ca-agentic-engineering --skill cafe-orchestrator`.

### How it works standalone
- **Default state (`fluid`):** Zero upfront ceremony. Build against synthetic mocks and local storage while keeping code readable and fail-fast.
- **Fluid Context Trail (`.cape/fluid-context.md`):** To prevent cross-session amnesia during rapid iteration without adding extra dot-folders at the repo root, the agent asynchronously maintains one lightweight working-memory file under `.cape/fluid-context.md` (with read fallback for legacy `.cafe/context.md`, < 100 lines) tracking the current hypothesis, discarded pivots, active mocks, and loose `Inbox` ideas — never blocking the user before coding. On `harden` / `graduate`, this trail seeds **SHAPE** (`STORY-NNN`, ADRs) and **CAPE** hardening checklists automatically.
- **Explicit zone commands:** Tell your agent `"harden"`, `"promote"`, `"graduate"`, `"relax"`, or `"demote"`. CAFE records `lifecycle_stage` in `.cape/manifest.yaml` (a legacy `.cafe/state.json` is migrated) and never jumps zones implicitly.
- **Runtime guardrails & advisor (bundled in the `caae` Antigravity & Claude Code plugins):**
  - `PreToolUse` `cafe-guard` hooks (both **Antigravity** and **Claude Code**) — block direct file-write tool calls to `.env*`, `.envrc`, `*.env`, and `secrets` paths (while allowing `*.example`/`*.sample`/`*.template`/`*.dist` templates); **Antigravity** also bundles a `PreInvocation` hook that injects the active zone state on session start. *(Trust boundary: file-write `PreToolUse` hooks do not intercept shell redirections such as `Bash`/`run_command` `echo A=1 > .env`; `cafe_gate.py` checks the names of tracked files; secret scanning (e.g. `gitleaks`) and OS sandboxing are up to you.)*
  - `shadow-architect` — read-only structural checkpoint advisor (surfaces module-boundary and graduation notes without mutating foreground files concurrently).
  - Standalone lifecycle gate (`scripts/cafe_gate.py`) — zero-dependency Python 3 verifier bundled inside `cafe-orchestrator` (bootstraps a minimal `.cape/manifest.yaml`, checks that git tracks no plain-text secret file — a SOPS file passes only when every value in it is encrypted —, and runs the command you pass; it does not evaluate CAPE tiers or read file contents).

---

## 2. Optional CAAE Integration (`CAPE` · `CASE` · `SHAPE` · `Concretizations`)

CAFE is also the **Fluid Entry & Graduation Ramp** of the modular **Context-Aware Agentic Engineering (CAAE)** suite (`https://github.com/tutume/ca-agentic-engineering`):

| Optional Companion | Repository | What it adds when combined with CAFE |
| :--- | :--- | :--- |
| **CAPE** | `tutume/ca-agentic-engineering` (`frameworks/cape`) | Evaluates `C1–C13` triggers on `harden` / `graduate` so `production` enforces **only** context-activated Tier 2 principles (no blind over-engineering). |
| **CASE** | `tutume/ca-agentic-engineering` (`frameworks/case`) | Supplies pre-verified **OKLCH** design tokens with checked **WCAG 2.2** contrast (`case.tokens.json`) so fluid UI prototypes are ergonomically legible from day zero. |
| **CA Concretizations** | `tutume/ca-agentic-engineering` (`frameworks/concretizations`) | Wires on request FOSS tools (or `.cape/providers.yaml` enterprise overrides) into `Taskfile.yml` / CI during `harden`. |
| **SHAPE** | `tutume/ca-agentic-engineering` (`frameworks/shape`) | Activates atomic *Intent Specs* (`stories/STORY-NNN.md`) and ISO/IEC 14764 Git commit provenance once a prototype matures into team/swarm engineering. |

---

## Target-Repo Lifecycle Gates

Out of the box (100% standalone via the script bundled in the `cafe-orchestrator` skill; `<skill-dir>` is wherever your agent installed it, such as `.claude/skills/cafe-orchestrator`):

```bash
python3 <skill-dir>/scripts/cafe_gate.py fluid-check --init-manifest --root .
python3 <skill-dir>/scripts/cafe_gate.py harden --root . --cmd "<project test cmd>"
python3 <skill-dir>/scripts/cafe_gate.py gate --root . --cmd "<release check cmd>"
```

`gate` asks more than `harden`: `--cmd` is required, `C1`–`C11` must be answered in `.cape/manifest.yaml` (`C12` and `C13` are checked when present), and a `citizen` project with `C1`, `C2` or `C11` true is refused until you `graduate` it. The script runs no tests of its own: your release checks go in `--cmd`.

The write guard needs `python3`. When the hook cannot run, the write is refused: in Antigravity on macOS and Linux, and in Claude Code 2.1.295 or later (older versions let it through). Windows is not tested.

Or in a consumer repository wired via `ca-concretizer` (`cafe-gates.tmpl.yml`):

```bash
task cafe:fluid:check   # Valid manifest zone and no plain-text secret file tracked in git
task cafe:harden        # Fluid checks + AGENTS.md + criterion owner + your test/contract suite
task cafe:gate          # Harden checks + answered triggers + graduation rule + your release checks
```
