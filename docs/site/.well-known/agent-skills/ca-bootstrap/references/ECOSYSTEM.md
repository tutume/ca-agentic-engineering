# Context-Aware Agentic Engineering — Overview & Transformation Guide

> **One operating model, five modular capabilities, zero ceremony without context.**
> Designed to guide teams, engineers of every level, and citizen builders from legacy human-centric workflows (`M0`) and safe fluid ideation (`CAFE`) to a **100% agentic, Human-on-the-Loop destination (`M3`)**.

---

## 1. Standalone First, Composable by Choice

Every module in this suite is **100% standalone** — zero hard runtime dependencies on sibling modules:

- Want **only** engineering rigor & `AGENTS.md` drift detection? Install `tutume/ca-agentic-engineering` (`frameworks/cape`) (`cape-evaluator`).
- Want **only** a zero-lock-in FOSS tool setup skill (e.g. secret scanning, boundary linters, SBOM)? Install `tutume/ca-agentic-engineering` (`frameworks/concretizations`) (`ca-concretizer`).
- Want **only** *Safe Evolving Vibe Coding* lifecycle zones (`fluid → hardening → production`)? Install `tutume/ca-agentic-engineering` (`frameworks/cafe`) (`cafe-orchestrator`).
- Want **only** ISO/IEC 14764 Git commit provenance (`feat|fix|adapt|refactor`) or conflict-free story projections? Install `tutume/ca-agentic-engineering` (`frameworks/shape`) (`shape-ops`).
- Want **only** W3C DTCG 2025.10 OKLCH tokens and deterministic contrast checks? Install `tutume/ca-agentic-engineering` (`frameworks/case`) (`case-surface`).

When installed together (or activated via `ca-bootstrap`), they snap onto a **single shared contract** (`.cape/manifest.yaml`) without overlapping or contradicting one another:

| Capability | Module Path | Core Question | Responsibility Boundary |
| :--- | :--- | :--- | :--- |
| **CAFE** (*Context-Aware Fluid Engineering*) | `tutume/ca-agentic-engineering` (`frameworks/cafe`) | *"How do we prototype at thought-speed safely and evolve toward production?"* | **Safe Evolving Vibe Coding** (for all developer levels & *Governed Citizen Developers*). Sandbox containment, fluid-to-hardening zone progression, and assisted graduation handoff into CAPE. |
| **SHAPE** (*Stories Help Align Planning and Engineering*) | `tutume/ca-agentic-engineering` (`frameworks/shape`) | *"What value are we building, why did it change, and who/what authored it?"* | **Process, Intent Specs & Git Provenance.** Atomic *Intent Specs* (Stories), ISO/IEC 14764 motivation taxonomy (`feat \| fix \| adapt \| refactor`), Type-1 ADRs, and autonomous commit provenance. |
| **CAPE** (*Context-Aware Pragmatic Engineering*) | `tutume/ca-agentic-engineering` (`frameworks/cape`) | *"What exact level of engineering rigor and AI guardrails does this context require?"* | **Constitutional Core.** Tiered principles (`T1–T3`), `CAPE4AI` guardrails (`G/E/X`), context & scale triggers (`C1–C13`), drift detection, and the single canonical `.cape/manifest.yaml`. |
| **CA Concretizations** | `tutume/ca-agentic-engineering` (`frameworks/concretizations`) | *"Which concrete tools enforce those principles without lock-in?"* | **Tooling Catalog & Concretizer.** Opinionated OSI-FOSS defaults per `CAPE-*` code + pluggable commercial/enterprise provider overlays (`.cape/providers.yaml`) anchored on open standards. |
| **CASE** (*Context-Aware Surface Engineering*) | `tutume/ca-agentic-engineering` (`frameworks/case`) | *"How should visual surfaces behave for human ocular ergonomics and agentic cockpits?"* | **Perceptual Surface System.** W3C DTCG 2025.10 tokens in OKLCH, WCAG 2.2 contrast verification (`case_lint.py`), Selenized symmetry, and ambient/density operational profiles. |

---

## 2. Single Source of State & Clean Control Directory (`.cape/`)

No split-brain files and no dot-folder sprawl at the repository root. Every capability reads and writes its control-plane slice inside a single hidden `.cape/` directory:

- `.cape/manifest.yaml` — canonical context, lifecycle, and maturity state:
  - `lifecycle_stage`: `fluid | hardening | production` — shared between **CAFE** and **CAPE**.
    - `fluid`: PoC minimum (`CAPE-T1-02` Readability + `CAPE-T1-06` Fail Fast + secret/sandbox isolation).
    - `hardening`: Full Tier 1 + Explicit Contracts + Acceptance Oracles (`CAPE-G-01`).
    - `production`: Full Tier 1 + **only** the Tier 2 items activated by `C1–C13` (never mandating unactivated Tier 2/3 items).
  - `agentic_maturity`: `citizen | M0 | M1 | M2 | M3` — tracks the team's transformation stage.
  - `state.C12_scale_tier`: `S0 | S1 | S2` — scales situational Tier 3 practices (`CAPE-T3-06` Repo Map/Graph, `CAPE-T3-03` CI, `CAPE-T3-04` Type-1 ADRs) from optional at `S0` to conditional requirements at `S1`/`S2`.
  - `state.C13_ui_surface`: `none | analytical | glanceable` — activates **CASE** tokens and contrast checks when human surfaces exist.
- `.cape/providers.yaml` *(optional)* — enterprise/commercial tool overrides for **CA Concretizations**.
- `.cape/fluid-context.md` *(optional, legacy fallback `.cafe/context.md`)* — **CAFE** agent-maintained Fluid Context Trail.
- `.cape/commit-standards.conf` *(optional, legacy fallback `./commit-standards.conf`)* — **SHAPE** project domain/module scopes.
- `.cape/tokens/case.tokens.json` *(optional fallback when the project has no existing styles/tokens folder)* — **CASE** DTCG OKLCH baseline tokens.

---

## 3. Dual-Plane Instrumentation (Serving Both Humans and AI Agents)

To reach a **100% agentic destination** without creating an opaque black box or drowning humans in the *AI Verification Tax* (reviewing thousands of generated lines by hand), every artifact follows **Machine-Canonical, Human-Projected** design:

1. **Atomic Canonical State (Machine-First):** Work items (`docs/stories/STORY-NNN.md` or `stories/STORY-NNN.md`), ADRs (`docs/decisions/ADR-NNN.md` or `decisions/ADR-NNN.md`), manifests (`.cape/manifest.yaml`), and design tokens (`*.tokens.json`) are atomic, schema-validated files so parallel agents in isolated workspaces/worktrees never collide on monolithic Markdown tables.
2. **Generated Human Projections & Derived-Artifact Integrity (`CAPE-T1-03`):** Consolidated views (`STORIES.projected.md`, `ROADMAP.projected.md`, release digests) and transpiled agent bundles are deterministically rendered from canonical files — never hand-edited, with non-divergence verifiable via regeneration check or content checksums. Installed agent capabilities (skills, rules, MCP servers) follow the same BOM/provenance discipline as code dependencies (`CAPE-T2-11` / `CAPE-G-08`).
3. **Intent Spec (`SHAPE`) → Engineering Oracle (`CAPE`):** Humans own **Intent Specs** (outcomes, negative scope, Type-1 boundaries) and **Acceptance Oracles** (`CODEOWNERS` tests/contracts); agents execute inside Automated Fitness Functions.
4. **Cognitive Diffs & Management by Exception (Human-on-the-Loop):** Routine reversible (**Type 2**) changes with `Risk: low | medium` flow autonomously once contracts, fitness functions, and mutation/acceptance gates pass. Human interruption is reserved for ambiguous intent, **Type 1 (irreversible)** decisions / `BREAKING CHANGE (!)`, `Risk: high | critical`, destructive ops (`CAPE-G-05`), and **CAFE → CAPE** graduation thresholds.

---

## 4. Phased Transformation Ladder (`Citizen` & `M0 → M3`)

| Stage | Profile | Active Capabilities | Human Role |
| :--- | :--- | :--- | :--- |
| **`citizen`** | Non-technical builders & rapid fluid ideators (*Safe Evolving Vibe Coding*) | `CAFE` (`fluid` sandbox, 4 plain-language risk signals, `CASE` default tokens). Crossed risk threshold triggers assisted graduation dossier to `CAPE`. | Conversational business/product intent. |
| **`M0`** | Legacy / Archaic brownfield | `CAPE` diagnostic audit, `AGENTS.md` stable guardrails, forward-only `SHAPE` commits (`Author-mode: pair \| ai`). | Human-in-the-loop pairing & tactical review. |
| **`M1`** | Standardized AI-Assisted Engineering | `CA Concretizations` local/CI hooks (lint, secrets, boundary fitness functions, `SHAPE` commitlint; FOSS or enterprise overlay). | Story approval + filtered PR review. |
| **`M2`** | Spec-Anchored Supervision | Parallel agent workspaces; atomic `SHAPE` Intent Specs + `CODEOWNERS` oracles; `C12` Repo Map/Graph (`S1/S2`); `CASE` contrast lint (`C13`). | **Human-on-the-Loop**: approves Specs, Type-1 ADRs, and *Cognitive Diffs*. |
| **`M3`** | **100% Agentic ("Dark Factory")** | Autonomous end-to-end swarms across `fluid -> hardening -> production`, mutation testing, SBOM/AI-BOM diffing, feature-flagged release, `Author-mode: autonomous` telemetry. | Strategic direction, policy budgets, and exception/Type-1 governance. |
