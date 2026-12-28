---
name: cafe-orchestrator
description: Runbook for moving a project between CAFE lifecycle stages (fluid, hardening, production) on explicit command, syncing `.cape/manifest.yaml`, checking citizen graduation thresholds, and running target gates.
type: skill
version: 0.2.0
category: orchestration
tags: [cafe, cape, safe-evolving-vibe-coding, governed-citizen-developer, lifecycle]
targets: [antigravity, claude, cursor, opencode, kiro]
---

# CAFE Orchestrator

Moves the project between CAFE zones defined in `references/cafe-zones.md` and `references/cafe-lifecycle.workflow.json`. Canonical state lives in `.cape/manifest.yaml` (`lifecycle_stage: fluid | hardening | production`, `agentic_maturity: citizen | M0..M3`, schema in `references/cape-manifest.schema.json`). If legacy `.cafe/state.json` or `.cafe/context.md` is present, migrate its contents into `.cape/` (`manifest.yaml` / `fluid-context.md`) and ask user confirmation (`CAPE-G-05`) to delete the obsolete `.cafe/` files so no stale split-brain state remains.

## Read-only advisor

In the `fluid` zone, when the plugin provides the `shadow-architect` subagent, delegate to it after a milestone for boundary notes. It is optional and never edits files.

## When to use

Only when the user issues one of: `harden`, `promote`, `relax`, `demote`, `graduate`, or asks which zone is active. Never change zone on your own initiative.

## Commands

| Command | From | To | Gate to pass first |
| :--- | :--- | :--- | :--- |
| `harden` | `fluid` | `hardening` | `python3 <skill-dir>/scripts/cafe_gate.py harden --init-manifest --root <project> --cmd "<test command>"` (or `task cafe:harden` if defined in `Taskfile.yml`) |
| `promote` | `hardening` | `production` | `python3 <skill-dir>/scripts/cafe_gate.py gate --root <project> --cmd "<release checks>"` (or `task cafe:gate` if defined in `Taskfile.yml`; blocked when a `citizen` crosses a Citizen Risk Signal -> recommend `graduate`) |
| `graduate` | `fluid` / `hardening` | `hardening` (`M1+` CAPE handoff) | Runs `fluid-check --init-manifest` + generates Graduation Dossier + reconciles `.cape/manifest.yaml` `C1–C13`, including `C10` |
| `relax` | `hardening` | `fluid` | none |
| `demote` | `production` | `hardening` | none |

## Procedure

1. Read `lifecycle_stage` from `.cape/manifest.yaml` (fallback: `.cafe/state.json`, default: `fluid`).
2. Reject the command with a one-line reason if the current stage does not match the "From" column.
3. `<skill-dir>` is the folder that holds this `SKILL.md`; `<project>` is the repository being worked on. The script checks the manifest stage, tracked secret files (a SOPS file passes only when every value in it is encrypted) and, for `harden` / `gate`, `AGENTS.md`, `C10_criterion_owner` and the command in `--cmd`. `gate` also requires `--cmd`, every `C1–C11` trigger answered in block style and, for a `citizen`, `C1`, `C2` and `C11` false. It does not run CAPE Tier 1 or Tier 2 by itself: put the project's checks in `--cmd`, and tell the user when there are none.
   - Before `harden`, if `C9_ai_edits_repo` is true and `C10_criterion_owner` is null, ask who owns the acceptance criterion (`human-codeowners`, `judge-agent`, `property-tests`, `external-oracle`) and write `AGENTS.md` if it does not exist.
   - Run the gate **before** mutating `lifecycle_stage`. If any gate fails, stay in the current stage, report findings by severity with a minimal fix each, and stop.
4. If `agentic_maturity` is `citizen` and any Citizen Risk Signal in `references/cafe-zones.md` has been crossed, block `promote`, recommend `graduate` and wait for the user's command.
5. On gate success, update `lifecycle_stage` and `generated` date in `.cape/manifest.yaml` (validating against `references/cape-manifest.schema.json`).
6. On entering `hardening` (or `graduate`), read `.cape/fluid-context.md` (or legacy `.cafe/context.md` if present) and promote its Fluid Context Trail automatically: validated `Inbox` items seed `SHAPE` Intent Specs (`docs/stories/STORY-NNN.md` or `stories/STORY-NNN.md`), irreversible pivots seed Type-1 ADRs (`docs/decisions/ADR-NNN.md` or `decisions/ADR-NNN.md`), and active mocks/shortcuts seed the minimal `CAPE` alignment plan (core contracts `CAPE-G-03`, independent acceptance tests `CAPE-G-01`, module boundaries `CAPE-T1-04`, activated `C1–C13` checks) and Graduation Dossier. Delegate to installed companion skills when present, or apply the standalone fallback and emit only the context-relevant companion nudges below. Wait for confirmation before applying.
7. Report the transition in 1–3 lines: old stage, new stage, gate result.

## Companion Handoffs & Standalone Fallback

CAFE works 100% standalone. When a companion skill is **already installed**, delegate its slice; when **absent**, write the minimal local Markdown/YAML artifact yourself and emit a 1-line advisory nudge **only** for capabilities activated by the project's context:

- **`cape-evaluator`** (on `harden` / `graduate`): audits `C1–C13` triggers and `AGENTS.md` drift (`npx skills add tutume/ca-agentic-engineering --skill cape-evaluator`).
- **`case-surface`** (when `C13_ui_surface != "none"` and no DTCG token file or `case_lint.py` is wired): provisions W3C DTCG OKLCH tokens into the app's existing token/style path (or `.cape/tokens/case.tokens.json`) and deterministic contrast verification (`npx skills add tutume/ca-agentic-engineering --skill case-surface`).
- **`ca-concretizer`** (when `task cafe:harden` / `task cafe:gate` needs real checks wired into `Taskfile.yml`, local hooks, or CI): concretizes active `CAPE-*` and `CASE-*` items (`npx skills add tutume/ca-agentic-engineering --skill ca-concretizer`).
- **`shape-ops`** (when `.cape/fluid-context.md` seeds `STORY-NNN.md` or at `S1+` / `M1+`): adds Dual-Plane projections and the ISO/IEC 14764 `commit-msg` hook (`npx skills add tutume/ca-agentic-engineering --skill shape-ops`).

Standalone Intent Spec (`stories/STORY-NNN.md`): use this frontmatter so `shape-ops` can render it later.

```markdown
---
id: STORY-001
title: "<outcome in one line>"
type: feat          # feat | fix | adapt | refactor
domain: "<domain>/<module>"
horizon: now        # now | next | soon | quarter | long | someday
door: type-2        # type-1 needs an ADR and a human decision
risk: low           # low | medium | high | critical
status: open
---
Outcome, out of scope and observable acceptance criteria.
```

## Rules

- [MUST] Follow the zone behavior in `references/cafe-zones.md` and CAPE4AI guardrails.
- [MUST] Ask when context needed by `C1–C13` is missing; never silently assume irreversible Type-1 risks. When asking the user to pick among discrete options, use the host's interactive multiple-choice question tool (`ask_question` in Antigravity, `AskUserQuestion` in Claude Code) when available.
- [NEVER] Auto-install companion skills without explicit human confirmation and a BOM/lockfile entry (`CAPE-G-05`, `CAPE-G-08`).
- [NEVER] Skip or bypass a failing gate.
- [NEVER] Update `lifecycle_stage` when a gate failed.

## Verification

- `.cape/manifest.yaml` declares `lifecycle_stage` matching one of `fluid`, `hardening`, `production`.
- For `harden` and `promote`, the gate command (`<skill-dir>/scripts/cafe_gate.py` or wired `task cafe:*`) exited `0` before `lifecycle_stage` was updated.

Self-check of this skill's own files, from its folder or the one above (it changes nothing in the skill):

```bash
cd cafe-orchestrator 2>/dev/null || true
tmp="$(mktemp -d)" &&
  git init -q "$tmp" &&
  python3 -B scripts/cafe_gate.py fluid-check --init-manifest --root "$tmp" &&
  rm -rf "$tmp"
```
