# Engineering — Context-Aware Agentic Engineering (`ca-agentic-engineering`)

This monorepo houses the five modular capabilities of **Context-Aware Agentic Engineering (CAAE)**: [`frameworks/cape/`](frameworks/cape/), [`frameworks/concretizations/`](frameworks/concretizations/), [`frameworks/cafe/`](frameworks/cafe/), [`frameworks/shape/`](frameworks/shape/), and [`frameworks/case/`](frameworks/case/).

<!-- cape:begin — stable layer · CAPE rev 2026.7 · do not hand-edit -->

## Mandatory guardrails (AI agents)

- **Scope Determinism** — edit only what the task requires; never "clean up" adjacent code (`CAPE-X-01` Boy Scout Rule prohibited for AI).
- **Verification Before Generation** — failing test → implementation → passing test (deterministic tests & schema checks). The acceptance criterion is **not** under the agent's exclusive ownership.
- **Contracts Over Conventions** — rely on JSON Schemas (`frameworks/cape/capability/core/*.schema.json`), W3C DTCG 2025.10 (`frameworks/case/tokens/case.tokens.json`), and SHAPE grammar (`frameworks/shape/framework/spec/v0.2/SPEC.md`).
- **Progressive Disclosure** — targeted reading; target only the specific framework directory under `frameworks/<name>/`.
- **Explicit Authorization** — confirm with a human before a destructive command, deploy, or environment change.
- **Auditability** — log changed files, decisions, and rationale.
- **Idempotency by Default** — projection scripts must be safe to re-run.
- **Bill-of-Materials Integrity** — no dependency, model, dataset, external AI service, or installed agent capability (skills, rules, MCP servers) without a declared, human-reviewable BOM/lockfile entry in the same change; no invented package names; regenerate and diff the BOM as part of verification.
- **Don't swallow errors; don't do premature DRY (`CAPE-X-02`).**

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

## Active Conditional Principles (State-Driven Layer)

- **`CAPE-T2-07` Reversibility of Decisions (`C8: true`):** Treat schema contracts, public URL/path layouts, and module boundaries as explicit Type-1 decisions; keep open standards (`JSON Schema 2020-12`, `DTCG 2025.10`, `ISO/IEC 14764`) at every boundary so implementations remain replaceable.
- **`CAPE-T2-11` Supply-Chain Transparency (`C11: true`):** Publish and keep synchronized a deterministic CycloneDX 1.5 SBOM/AI-BOM (`docs/site/skills/sbom.cdx.json`, regenerated for each release) declaring every packaged skill, plugin tarball, SHA-256 hash, license (`Apache-2.0` / `CC-BY-4.0`), and runtime requirement.

## Module Boundaries (NEVER Cross-Pollute)

Each framework under `frameworks/` is a standalone capability. Never duplicate another module's canonical rules, schemas, catalogs, or scripts, and never add cross-module relative paths (`../<other-module>`) inside a framework or built skill.

| Module | Canonical Path | Owns | NEVER Cross-Pollutes With |
| :--- | :--- | :--- | :--- |
| **CAPE** | `frameworks/cape/` | Tiered engineering principles (`T1–T3`), `CAPE4AI` guardrails (`G/E/X`), context/scale triggers (`C1–C13`), `cape-evaluator`, and `.cape/manifest.yaml` / evaluator JSON schemas. | Concrete vendor/tool catalogs (Concretizations), fluid sandbox hooks (CAFE), story/commit grammars (SHAPE), or OKLCH color and contrast math (CASE). |
| **Concretizations** | `frameworks/concretizations/` | OSI-FOSS tool catalogs (`catalog/*.yml`), `.cape/providers.yaml` commercial overlays, delivery templates, and `ca-concretizer`. | Re-defining CAPE principles/triggers, CAFE lifecycle zones, SHAPE commit hooks, or CASE token definitions. |
| **CAFE** | `frameworks/cafe/` | Fluid-to-hardening-to-production lifecycle zones (`fluid → hardening → production`), `cafe-orchestrator`, `shadow-architect` (read-only), and `cafe-guard` hooks. | Enforcing CAPE Tier 1–3 rules during `fluid` mode, vendor tool catalogs (Concretizations), SHAPE git hooks, or CASE surface linting. |
| **SHAPE** | `frameworks/shape/` | Atomic Intent Specs (`stories/STORY-NNN.md`), ISO/IEC 14764 Git commit provenance (`feat\|fix\|adapt\|refactor`), `commit-msg` hook, dual-plane projections, and Type-1 ADRs. | CAPE engineering contracts/tiers, Concretizations tool wiring, CAFE sandbox lifecycle, or CASE UI tokens. |
| **CASE** | `frameworks/case/` | W3C DTCG 2025.10 OKLCH design tokens (`case.tokens.json`), perceptual visual ergonomics (`CASE.md`), and deterministic WCAG 2.2 contrast linter (`case_lint.py`). | CAPE evaluation schemas, Concretizations CI templates, CAFE lifecycle hooks, or SHAPE story/commit governance. |

**Independence is measured on the installed skill, not on the source folder.** So that a skill runs when installed alone, the builder (`scripts/build_monorepo.py`) may copy another module's canonical file into it. The owner module stays the only place the file is edited, and relative paths between modules remain forbidden. These are the only copies; `tests/test_independence.py` fails on any other:

- `skills/cafe-orchestrator/references/cape-manifest.schema.json` ← `frameworks/cape/capability/core/cape-manifest.schema.json`
- `skills/ca-concretizer/hooks/commit-msg` ← `frameworks/shape/framework/tools/v1.0/git/hooks/commit-msg`
- `skills/ca-concretizer/scripts/case_lint.py` ← `frameworks/case/capability/case_lint.py`
- `skills/ca-concretizer/scripts/render_projections.py` ← `frameworks/shape/framework/tools/v1.0/scripts/render_projections.py`

One hand-written mirror exists: the CAFE secret rule in `cafe-gates.tmpl.yml`, kept equal to CAFE's by `tests/test_cafe.py`.

## Repository notes

- **Canonical specifications, schemas, catalogs, and tools live under `frameworks/<module>/` and `ECOSYSTEM.md`.**
- **Distributed bundles (`skills/`, `dist/plugins/`, `docs/site/`) are pre-built release artifacts (`CAPE-T1-03`).**

CAPE state: `.cape/manifest.yaml` (read by the CAPE evaluator for drift — not an instruction).
