# CAPE Capability

Implementation and enforcement protocol of [CAPE](../CAPE.md). This directory defines how AI agents **validate and redirect projects** based on CAPE and CAPE4AI across three modes:

- **Greenfield** — gathers context (`C1–C13`, `lifecycle_stage`, `agentic_maturity`), writes the stable and conditional guardrail layers to each agent's native always-on instruction target (or `AGENTS.md`), and writes `.cape/manifest.yaml`.
- **Brownfield** — performs targeted repository reads (`CAPE-G-04` Progressive Disclosure) and returns a prioritized, minimal-diff correction plan.
- **Drift** — compares declared `.cape/manifest.yaml` state, `cape_version`, and instruction-target placement against current reality before auditing compliance.

## Distribution

- **Skill (`skills/cape-evaluator/`)** — recommended path for every agent supporting open Agent Skills:
  ```bash
  npx skills add tutume/ca-agentic-engineering --skill cape-evaluator
  ```
  Or directly from the published site discovery index (`/.well-known/agent-skills/index.json`):
  ```bash
  npx skills add https://tutume.github.io/ca-agentic-engineering --skill cape-evaluator
  ```
- **Native plugin bundles (`dist/plugins/`)** — zero-Node tarball installers for Antigravity and Claude Code (see [Install Guide](https://tutume.github.io/ca-agentic-engineering/docs/#/install)).

The skill **evaluates**; what it writes into each agent's native always-on instructions (or `AGENTS.md`) **enforces** between evaluations.

## Core Layout

```text
frameworks/cape/
├── CAPE.md                          # ★ SINGLE SOURCE — CAPE principles + CAPE4AI guardrails
└── capability/
    └── core/                        # Portable enforcement protocol & contracts
        ├── cape-evaluator.md        # Evaluation workflow (phases, questions, manifest, drift)
        ├── cape-decision-model.md   # Self-sufficient checklist of tiers + guardrails
        ├── cape-evaluator.schema.json # ★ Phase 3 JSON handoff schema (2020-12)
        ├── cape-evaluator.example.md  # Canonical worked outputs (brownfield+drift, greenfield)
        ├── cape-evaluator.example.json # Sample handoff, valid against cape-evaluator.schema.json
        └── cape-manifest.schema.json  # Schema of .cape/manifest.yaml (project state for drift)
```

## Where CAPE lives in a target repo — instructions vs. manifest

CAPE writes two different artifacts with distinct consumers:

| What | Where | Why there |
|---|---|---|
| **Guardrails + activated principles** (instructions) | The **native always-on instruction mechanism of each agent in use**, with `AGENTS.md` as cross-agent fallback/canonical | Loaded every session; only targets for agents actually in use are written |
| **Context manifest** (dated state `C1–C13`, `lifecycle_stage`, `agentic_maturity`, `cape_version`, `tier2_active`, `instruction_targets`) | **`.cape/manifest.yaml`** — one per repo, schema `cape-manifest.schema.json` | Audit data, not an instruction: keeping it out of instruction files saves context tokens and prevents split-brain state across tools |

Each instruction target carries a one-line pointer to `.cape/manifest.yaml`. Legacy `# cape-manifest` blocks embedded inside `AGENTS.md` are still detected and migrated via **placement drift**.

## Evolutionary instructions — manifest and drift

Each generated instruction target has **two layers**:

- **Stable** — Tier 1 + CAPE4AI guardrails. State-independent, versioned from a fixed CAPE revision, and delimited by `<!-- cape:begin … -->` / `<!-- cape:end -->` markers so version-drift updates rewrite only that region.
- **Conditional** — Tier 2 principles activated by `C1–C13`. Lives outside the markers in the same instruction target.

### Three drift dimensions

| Drift | Cause | What updates |
|---|---|---|
| **State drift** | The project changed — gained a network surface, started shipping to third parties, crossed scale tier `S0 → S1`. The `C1–C13` answers no longer match reality. | The **conditional layer** (`tier2_active`) + manifest `state`. |
| **Version drift** | CAPE itself was revised (e.g. `2026.6 → 2026.7`). | The region **between `cape:begin`/`cape:end`** + manifest `cape_version`. |
| **Placement drift** | Legacy manifest embedded in `AGENTS.md`, an active agent missing its instruction target, or diverging stable layers across targets. | Moves manifest to `.cape/manifest.yaml`; syncs `instruction_targets`. |

### Updating an existing deployment

1. **Refresh the skill/plugin** (`npx skills update cape-evaluator` or re-run `ca-bootstrap` update).
2. **Run drift mode** — proposes a minimal **delta**, never a full rewrite of surrounding prose.
3. **Confirm** — reconciles `.cape/manifest.yaml` (`generated`, `cape_version`, `tier2_active`, `instruction_targets`).

## Version

Tracks the CAPE revision (current: **2026.7**).
