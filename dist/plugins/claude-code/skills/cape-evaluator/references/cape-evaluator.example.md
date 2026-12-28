# CAPE Evaluator — reference output

Canonical examples of a well-structured Phase 3 output. Every published adapter (Skill,
native Plugin, `AGENTS.md` block) ships this file so the output shape is identical
across models. The machine form of Example 1 is `cape-evaluator.example.json`
and validates against `cape-evaluator.schema.json`.

**Invariants (what "well-structured" means):**

| Rule | Enforced by |
|---|---|
| Fixed section order: Header → (Drift) → Findings → Redirect | this template |
| Every finding has exactly 6 fields: severity, code, principle, evidence, correction, effort | schema `required` + `additionalProperties: false` |
| `severity` ∈ {blocking, high, medium, suggestion}; `effort` ∈ {low, medium, high}; `scenario` ∈ {greenfield, brownfield, throwaway} | schema `enum` |
| Findings sorted by severity, then CAPE4AI precedence (Explicit Authorization › Verification Before Generation › Scope Determinism › Contracts › Progressive Disclosure) | this template |
| Evidence cites `file:line`; correction is the smallest diff, never "refactor" | inviolable rules 2 & 4 |
| Drift ("what now applies") reported separately from compliance findings; covers **state drift** (triggers flipped), **version drift** (manifest `cape_version` behind current) and **placement drift** (manifest not in `.cape/manifest.yaml`, instruction targets out of sync) | this template + schema `drift` object |
| Redirect = one action, highest severity / lowest effort first | inviolable rule 2 |
| JSON mirrors the markdown 1:1 | `cape-evaluator.example.json` |

---

## Example 1 — Brownfield + drift (auditor)

Python service that recently added a public HTTP API; `AGENTS.md` still carries a
legacy embedded `cape-manifest` dated 2026-07-22.

```markdown
# CAPE Evaluation — acme-invoicing-api

## Header

- **Scenario:** brownfield + drift — no `.cape/manifest.yaml`; legacy
  `cape-manifest` block found in `AGENTS.md` (generated 2026-07-22,
  cape_version 2026.3).
- **Context gathered (C1–C13, `lifecycle_stage`, `agentic_maturity`):**
  | Trigger | Declared | Current | Source |
  |---|---|---|---|
  | C1 · network / prod / third-party | false | **true** | `src/gateway/stripe.py`, prod deploy in CI |
  | C2 · runs unsupervised | true | true | unchanged — background HTTP API with existing OTel instrumentation |
  | C3 · distributed / queues / external retries | false | false | unchanged — single synchronous service |
  | C4 · exposes API | false | **true** | `src/api/routes.py` (Flask, 11 public routes) |
  | C6 · web app / cloud-native API | true | true | unchanged — 12-factor container service |
  | C7 · controlled release / coexisting versions | false | false | unchanged — single live version, no feature flags |
  | C8 · high rollback-cost decisions | false | false | unchanged — no irreversible Type-1 migration in sight |
  | C9 · AI edits repo | true | true | unchanged |
  | C10 · criterion owner | human-codeowners | human-codeowners | `CODEOWNERS` |
  | C11 · supply-chain / third-party / AI components | false | false | internal SaaS API, not distributed to third parties, no embedded AI models |
  | C12 · scale & concurrency | — | **S1** | 48 source files across 4 modules, parallel AI PRs |
  | C13 · UI surface | — | **none** | HTTP JSON API only |
  | `lifecycle_stage` / `agentic_maturity` | — | **production / M2** | live service, spec-anchored reviews |
  - Assumptions: C5 (complex domain) — user answered "I don't know"; recorded and
    treated as not applicable.
- **Scope (Progressive Disclosure):** read `AGENTS.md`, `.github/workflows/`,
  `src/api/`, `src/gateway/`, `pyproject.toml`, `CODEOWNERS`. Did **not** scan
  `tests/`, migrations, or vendored code.

## Drift (what now applies — separate from compliance)

- **State drift** — **C1 false → true** and **C4 false → true** since the
  2026-07-22 manifest. Activates Tier 2 **Security by Design** and **Explicit,
  Versioned Contracts** in the conditional layer.
- **Version drift** — manifest `cape_version` is **2026.3**, current is
  **2026.7**. Stable-layer delta: the **Tier 1 principles** and the
  **fluid-zone exception** (added to the stable layer in 2026.7), **`CAPE-G-08` Bill-of-Materials Integrity**
  (added 2026.5, expanded to agent skills/MCP servers in 2026.6), **`CAPE-T1-03`
  Single Source of Truth** (derived-artifact integrity clarified in 2026.6), and
  the ecosystem triggers (**`C11–C13`**,
  **`lifecycle_stage`**, **`agentic_maturity`**) tracked in `.cape/manifest.yaml`.
- **Placement drift** — manifest is embedded in `AGENTS.md` (legacy location).
  Move it verbatim to `.cape/manifest.yaml`, add `instruction_targets:
  [AGENTS.md]`, and replace the block with the one-line pointer.
- Delta only — apply the state delta to the conditional layer, **regenerate the
  region between the `cape:begin`/`cape:end` markers** from rev 2026.7, move the
  manifest, then reconcile it once (new `generated` date, `cape_version: "2026.7"`).

## Findings

### 1 · blocking — `CAPE-T1-06` · Tier 1 · Fail Fast
- **Evidence:** `src/api/routes.py:40–58` — request body parsed with
  `dict(request.json)` and read via `.get()`; a missing `amount` silently
  becomes `0`.
- **Correction:** add a Pydantic `CreateInvoiceRequest` model so the route rejects
  malformed input with 422 (~15 lines, one file).
- **Effort:** low

### 2 · high — `CAPE-G-01` · CAPE4AI · Verification Before Generation
- **Evidence:** no test owns the invoice-total calculation
  (`src/domain/totals.py`); `CODEOWNERS` covers `/src/api/` only.
- **Correction:** add `/src/domain/ @acme/finance` to `CODEOWNERS` and a
  human-owned golden-value test `tests/domain/test_totals.py`.
- **Effort:** medium

### 3 · high — `CAPE-T2-09` · Tier 2 · Security by Design (newly activated)
- **Evidence:** Stripe secret echoed in a debug log at
  `src/gateway/stripe.py:22`; no secret scanning in CI.
- **Correction:** remove the debug log line; add `gitleaks` to the CI workflow.
  A secrets manager stays a suggestion, not blocking.
- **Effort:** low

### 4 · medium — `CAPE-T2-08` · Tier 2 · Explicit, Versioned Contracts (newly activated)
- **Evidence:** public routes under `/` with no version prefix and no schema
  export; clients pin nothing.
- **Correction:** mount the router under `/v1`; commit the generated OpenAPI
  document to `contracts/openapi.v1.json` in CI.
- **Effort:** medium

### 5 · medium — `CAPE-T3-06` · Tier 3 · Machine-Readable Repository Map
- **Evidence:** 48 source files across 4 internal modules (`C12 = S1` with
  `C9 = true`), but no structural repo index exists for targeted agent navigation.
- **Correction:** generate a deterministic structural repo index in CI so AI
  agents locate blast radius without full-tree scans.
- **Effort:** low

## Redirect

**Next step:** fix Finding 1 (blocking, low effort) — add the
`CreateInvoiceRequest` Pydantic model in `src/api/routes.py`. Then apply the
drift delta: regenerate the `cape:begin`/`cape:end` region from rev 2026.7, add
Security by Design + Explicit, Versioned Contracts to the conditional layer, and
reconcile `.cape/manifest.yaml` (date + `cape_version: "2026.7"`) so Findings 3
and 4 are tracked going forward.
```

---

## Example 2 — Greenfield (generator)

Empty repo; personal CLI for local note-taking. The output *is* the scaffold,
not an audit — no `findings` array in the usual sense, the deliverable is the
instruction target (here `AGENTS.md`) + `.cape/manifest.yaml`.

````markdown
# CAPE Scaffolding — notes-cli

## Header
- **Scenario:** greenfield — empty repo, personal CLI for local note-taking.
- **Context (C1–C13):** `C1–C8` and `C11` false; `C9` (AI-edited) = true; `C10` =
  `human-codeowners`; `C12` = `S0`; `C13` = `none`; `lifecycle_stage` =
  `production`; `agentic_maturity` = `M1`.
- **Selected principles:** Tier 1 (all) + CAPE4AI stable guardrails. No Tier 2
  activated — nothing networked, distributed, or published.
- **Degenerate check:** not a throwaway or fluid prototype (ongoing tool), so full Tier 1 applies.

## Deliverable: AGENTS.md (two layers) + `.cape/manifest.yaml`

### Stable layer — between `<!-- cape:begin — stable layer · CAPE rev 2026.7 · do not hand-edit -->` / `<!-- cape:end -->`
- Tier 1 · Simplicity, Readability, Single Source of Truth (including derived
  artifacts), Low Coupling and High Cohesion, Encapsulation and Information
  Hiding, Fail Fast, Verifiability by Design.
- CAPE4AI · Verification Before Generation (`human-codeowners`), Scope
  Determinism, Contracts Over Conventions, Progressive Disclosure, Explicit
  Authorization, Action Auditability, Idempotency by Default, Bill-of-Materials
  Integrity; plus Prohibitions (`CAPE-X-01..03`).

### Conditional layer — outside the markers
- *(empty — no Tier 2 triggers active)*
- Pointer line: `CAPE state: .cape/manifest.yaml (read by the CAPE evaluator for drift — not an instruction).`

### Manifest — its own file, not inside AGENTS.md
```yaml
# .cape/manifest.yaml
cape_version: "2026.7"
generated: "2026-12-08"
lifecycle_stage: "production"
agentic_maturity: "M1"
state:
  C1_network_production_thirdparty: false
  C2_unsupervised: false
  C3_distributed_retries: false
  C4_exposes_api: false
  C5_complex_domain: false
  C6_cloud_native: false
  C7_controlled_release: false
  C8_high_rollback_decision: false
  C9_ai_edits_repo: true
  C10_criterion_owner: "human-codeowners"
  C11_supplychain_regulated_or_ai_components: false
  C12_scale_tier: "S0"
  C13_ui_surface: "none"
tier2_active: []
guardrails_capeai: [all]
instruction_targets:
  - AGENTS.md    # the only agent in use reads AGENTS.md; add its native rules file if it has one
```

## Redirect
**Next step:** create `AGENTS.md` and `.cape/manifest.yaml` as above, then scaffold `src/`,
`tests/`, and a CI job running the test suite. Revisit the manifest if the CLI
ever gains sync / network features (would activate C1).
````

The greenfield JSON handoff uses the same schema: `scenario: "greenfield"`,
`findings` carries the scaffolding actions (each `severity: "suggestion"` or
`"high"` for the missing instruction target), `next_step` is the instruction to
create the instruction target(s) + `.cape/manifest.yaml`.
