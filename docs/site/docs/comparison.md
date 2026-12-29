# How CAAE Fits in the Agentic Engineering Ecosystem

> Most AI-assisted engineering frameworks solve **one layer** of the lifecycle with a **fixed level of ceremony**.
> **CAAE** is designed as a modular repository operating system — start light in `fluid`, scale rigor strictly with real context (`C1–C13`, `S0–S2`), and compose cleanly with tools your team already uses without duplicating sources of truth.

---

## 1. Different Tools Solve Different Layers

Instead of treating agentic frameworks as mutually exclusive competitors, map them by the layer they actually own:

| Layer | Primary Question | Representative Projects | CAAE Module |
| :--- | :--- | :--- | :--- |
| **Upstream product discovery** | *What product should we build and why?* | **BMAD-METHOD** (virtual `@pm` / `@analyst` / `@architect` personas), **HarnessKit** (`run-upstream`, `business-memory`) | *(out of scope)* |
| **Change & spec tracking** | *What discrete change is being specified and built?* | **GitHub Spec Kit**, **OpenSpec** (delta specs), **HarnessKit** (`pbb-design`, `scope-refinement`, `BACKLOG.md`) | **SHAPE** (`STORY-NNN.md` + ISO/IEC 14764 commits) |
| **Execution micro-discipline** | *How does the agent code and test inside a single task?* | **Superpowers** (brainstorming, strict TDD, review loops), **HarnessKit** (`tdd-orchestrator`, autonomous `hrns run` / `hrns qa`) | *(complementary; CAAE sets the outer contract)* |
| **Repository governance, lifecycle & tooling** | *How much rigor does this repo require right now, and what gates enforce it?* | `AGENTS.md` (format only) | **CAFE**, **CAPE**, **CA Concretizations**, **CASE** |

---

## 2. Comparison & Composition Guide

| Framework | Core Strength | Where CAAE Complements It (Large Projects) | Overlap to Avoid (Keep One SSOT) |
| :--- | :--- | :--- | :--- |
| **GitHub Spec Kit** *(linear SDD)* | Structured CLI pipeline (`constitution → spec → plan → tasks → implement`) with cross-artifact checks. | Spec Kit's `constitution.md` starts blank and static. **CAPE** generates a context-sized constitution (`C1–C13`) with drift detection and external acceptance oracles (`CAPE-G-01`); **Concretizations** wires CI, hooks, and enterprise overlays; **CASE** checks UI ergonomics (`CASE-T1-01`). | `SHAPE` Intent Specs overlap with `spec.md` / `tasks.md`. If your team already runs Spec Kit, adopt **CAPE + Concretizations + CASE** (and optionally only SHAPE's `commit-msg` hook). |
| **OpenSpec** *(incremental SDD)* | Lightweight brownfield delta specs (`ADDED / MODIFIED / REMOVED`) merged when archiving a change. | High synergy: **CAFE** handles rapid ideation before formal deltas; **CAPE**, **Concretizations**, and **CASE** add repository-level engineering rigor, secret/SBOM gates, and visual contrast checks that OpenSpec does not cover. | Minor overlap only if using `SHAPE` Stories alongside `openspec/changes/`. Pick one owner for change tracking. |
| **BMAD-METHOD** *(multi-persona agile)* | Guided upstream discovery via specialist personas (`@pm`, `@analyst`, `@architect`, `@dev`, `@qa`). | BMAD turns vague intent into PRDs and epics. **CAPE**, **Concretizations**, and **CASE** add what prompt-based personas cannot guarantee: calibrated rigor, deterministic CI/pre-commit gates, BOM integrity (`CAPE-G-08`), and WCAG 2.2 checks. For quick experiments, **CAFE** avoids multi-persona overhead. | Planning overlap with `SHAPE` (`EPICS` / `STORIES`). Keep one backlog source of truth. |
| **Superpowers** *(tactical coding discipline)* | Enforces disciplined daily execution: Socratic design check, strict TDD, short plans, and review loops. | **Strongest synergy.** Superpowers governs the **micro-loop** (*how* the agent writes a feature cleanly); **CAAE** governs the **macro-contract** of the repo (`.cape/manifest.yaml`, `.env*` write guard in `fluid`, `C10` criterion ownership, FOSS/enterprise tooling, ISO/IEC 14764 commits, and CASE UI tokens). | Near zero — both run cleanly side by side. |
| **HarnessKit** *(end-to-end SDLC harness & autonomous runner)* | Opinionated full-SDLC workflow with dual memory (`business-memory` + `project-memory`), Lean Inception/PBB, 4-phase DDD (`scope-refinement`), strict TDD (`tdd-orchestrator`), Socratic/adversarial review, and an autonomous CLI/SDK runner (`@romabeckman/hrns`: `hrns run` / `hrns qa`) that executes target-project tests with runtime evidence. | HarnessKit enforces a fixed SDLC ceremony focused on the execution/QA loop of the target project rather than context-calibrated repo governance or CI/supply-chain wiring. **CAAE** adds risk-proportional rigor (`CAPE` `C1–C13`, `S0–S2`), safe `fluid` ideation with `.env*` write guards and citizen graduation (`CAFE`), deterministic CI/hook/SCA/SBOM gates and enterprise overlays (`Concretizations`, `CAPE-G-08`, `CAPE-T2-11`), WCAG 2.2 visual ergonomics (`CASE`, `CASE-T1-01`), external criterion ownership (`CAPE-G-01` / `C10`), and ISO/IEC 14764 Git provenance (`SHAPE`). | Significant planning and memory overlap between `pbb-design` / `scope-refinement` / `docs/product/BACKLOG.md` and `SHAPE` Stories, and between static rules in `project-memory` (`docs/adr/TESTS.md`) and `CAPE`-generated guardrails. If your team already runs HarnessKit for discovery, DDD/TDD, or `hrns run`/`hrns qa`, adopt **CAPE + Concretizations + CASE** (and optionally `CAFE` for fluid experiments or only `SHAPE`'s `commit-msg` hook). |

---

## 3. Practical Recipes for Large Projects (`S1` / `S2`)

### Recipe A — Already using GitHub Spec Kit, OpenSpec, or HarnessKit

Keep your existing spec or SDLC runner pipeline as the change/execution owner, and plug in CAAE for context-proportioned rules, deterministic CI/BOM tooling, and UI checks:

```text
Install https://tutume.github.io/ca-agentic-engineering/llms.txt
```

Then use only `cape-evaluator`, `ca-concretizer`, and optionally `case-surface` (when `C13_ui_surface != "none"`). For single-skill CLI installs without native hooks, use `npx skills add tutume/ca-agentic-engineering --skill <name>` (see [Install and update](install.md)).

### Recipe B — Already using Superpowers daily

Keep Superpowers for task-level TDD and implementation discipline, and install the full CAAE suite to govern lifecycle zones, repo guardrails, Git provenance, and deterministic CI gates:

```text
Install https://tutume.github.io/ca-agentic-engineering/llms.txt
```

### Recipe C — Enterprise stack (Datadog, Snyk, LaunchDarkly)

Use `ca-concretizer` with `.cape/providers.yaml` to map `CAPE-*` slots to licensed commercial platforms while keeping open standards (`OpenTelemetry`, `OpenFeature`, `CycloneDX`, `OpenAPI`) at code boundaries (`CAPE-T2-07`).

---

## 4. Honest Boundaries — What CAAE Does Not Try to Be

- **Not a multi-persona product-discovery simulator:** if you need guided PRD/UX brainstorming with simulated Scrum roles, pair with BMAD or your team's existing product workflow.
- **Not a per-task TDD / coding micro-loop coach:** CAAE defines *which* external oracle must exist (`CAPE-G-01`), not the minute-by-minute prompting cadence — pair cleanly with Superpowers.
- **Not an autonomous SDLC orchestrator or agent runner:** CAAE defines the repository contract, lifecycle zones, and deterministic CI/BOM gates under which any runner (such as HarnessKit's `hrns run` / `hrns qa`) operates — it does not replace your execution runner.
- **Not a vendor SaaS or locked spec registry:** principles stay neutral (`CAPE`), default tools are genuinely OSI-licensed (`Concretizations`), and enterprise platforms remain reversible overlays (`.cape/providers.yaml`).
