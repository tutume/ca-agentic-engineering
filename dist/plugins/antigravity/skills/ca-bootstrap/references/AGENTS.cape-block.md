<!-- ============================================================
     CAPE BLOCK — paste this into the repository's AGENTS.md.
     Cross-tool: read by Codex, OpenCode, Cursor, Antigravity, etc.
     Copy the .cape/ folder (core) alongside AGENTS.md — keep any
     existing .cape/manifest.yaml (project state, not bundle).

     Everything between `cape:begin` and `cape:end` is the STABLE
     LAYER — generated from a fixed CAPE revision. To update it,
     re-copy `.cape/` at the new revision and replace this region,
     then run drift detection to reconcile .cape/manifest.yaml. Don't
     hand-edit between the markers. Repo-specific prose goes
     OUTSIDE the markers.
     ============================================================ -->

<!-- cape:begin — stable layer · CAPE rev 2026.7 · do not hand-edit -->

## Engineering — CAPE / CAPE4AI

This repository follows **CAPE** (tiered engineering principles) and **CAPE4AI** (guardrails for AI agents). Reference: the `cape-evaluator` skill (or `.cape/CAPE.md` · `.cape/cape-decision-model.md` when vendored).

### Mandatory guardrails (AI agents)

- **Scope Determinism** — edit only what the task requires; never "clean up" adjacent code (Boy Scout Rule prohibited for AI).
- **Verification Before Generation** — failing test → implementation → passing test. The acceptance criterion is **not** under the agent's exclusive ownership.
- **Contracts Over Conventions** — rely on types/schema/OpenAPI; no contract, request its creation.
- **Progressive Disclosure** — targeted reading; don't scan the entire repository.
- **Explicit Authorization** — confirm with a human before a destructive command, deploy, or environment change.
- **Auditability** — log changed files, decisions, and rationale.
- **Idempotency by Default** — operations safe to re-run.
- **Bill-of-Materials Integrity** — no dependency, model, dataset, external AI service, or installed agent capability (skills, rules, MCP servers) without a declared, human-reviewable BOM/lockfile entry in the same change; no invented package names; regenerate and diff the BOM as part of verification.
- **Don't swallow errors; don't do premature DRY.**

- **Fluid zone** (`lifecycle_stage: fluid` in `.cape/manifest.yaml`) — of Tier 1 only `CAPE-T1-02` Readability and `CAPE-T1-06` Fail Fast apply; Verification Before Generation and Contracts Over Conventions wait until `hardening`. Explicit Authorization and secret isolation always apply.

Precedence in conflict: Explicit Authorization › Verification Before Generation › Scope Determinism › Contracts › Progressive Disclosure.

### Engineering principles (CAPE Tier 1 · always apply)

- **Simplicity** — fewest moving parts; choose the obvious over the clever.
- **Readability** — names and structure explain the behavior; comments only for the why.
- **Single Source of Truth** — each fact lives in one place; never hand-edit derived files.
- **Low Coupling and High Cohesion** — one responsibility per module; depend on contracts, not internals.
- **Encapsulation and Information Hiding** — stable interface, hidden implementation.
- **Fail Fast** — reject invalid input or missing configuration loudly, where it happens.
- **Verifiability by Design** — structure code so its behavior can be tested on its own.

<!-- cape:end -->

### To evaluate/redirect this project

Run the protocol in `.cape/cape-evaluator.md` (scenario detection → context questions → audit → correction plan). Greenfield: generate/update this AGENTS.md. Brownfield: audit and propose prioritized corrections. If `.cape/manifest.yaml` (or a legacy `cape-manifest` block in this file) exists, check **drift** first. The correction plan follows a fixed shape — see `.cape/cape-evaluator.example.md`; machine handoffs validate against `.cape/cape-evaluator.schema.json`.

### CAPE state (manifest)

CAPE state: `.cape/manifest.yaml` (read by the CAPE evaluator for drift — not an instruction). The section between the `cape:begin`/`cape:end` markers is the **stable layer**; activated Tier 2 principles go below it (the **conditional layer**). The manifest records the dated state (`C1–C13`), `lifecycle_stage`, `agentic_maturity`, `cape_version`, `tier2_active` and `instruction_targets` in its own file — schema: `.cape/cape-manifest.schema.json`. Don't embed it here.
