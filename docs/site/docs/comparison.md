# How CAAE Fits in the Agentic Engineering Ecosystem

> Most AI-assisted engineering frameworks solve **one layer** of the lifecycle with a **fixed level of ceremony**.
> **CAAE** is designed as a modular repository operating system — start light in `fluid`, scale rigor strictly with real context (`C1–C13`, `S0–S2`), and compose cleanly with tools your team already uses without duplicating sources of truth.

---

## 1. Different Tools Solve Different Layers

Instead of treating agentic frameworks as mutually exclusive competitors, map them by the layer they actually own:

| Layer | Primary Question | Representative Projects | CAAE Module |
| :--- | :--- | :--- | :--- |
| **Upstream product discovery** | *What product should we build and why?* | **BMAD-METHOD** (virtual `@pm` / `@analyst` / `@architect` personas) | *(out of scope)* |
| **Change & spec tracking** | *What discrete change is being specified and built?* | **GitHub Spec Kit**, **OpenSpec** (delta specs) | **SHAPE** (`STORY-NNN.md` + ISO/IEC 14764 commits) |
| **Execution micro-discipline** | *How does the agent code and test inside a single task?* | **Superpowers** (brainstorming, strict TDD, review loops) | *(complementary; CAAE sets the outer contract)* |
| **Repository governance, lifecycle & tooling** | *How much rigor does this repo require right now, and what gates enforce it?* | `AGENTS.md` (format only) | **CAFE**, **CAPE**, **CA Concretizations**, **CASE** |

---

## 2. Comparison & Composition Guide

| Framework | Core Strength | Where CAAE Complements It (Large Projects) | Overlap to Avoid (Keep One SSOT) |
| :--- | :--- | :--- | :--- |
| **GitHub Spec Kit** *(linear SDD)* | Structured CLI pipeline (`constitution → spec → plan → tasks → implement`) with cross-artifact checks. | Spec Kit's `constitution.md` starts blank and static. **CAPE** generates a context-sized constitution (`C1–C13`) with drift detection and external acceptance oracles (`CAPE-G-01`); **Concretizations** wires CI, hooks, and enterprise overlays; **CASE** checks UI ergonomics (`CASE-T1-01`). | `SHAPE` Intent Specs overlap with `spec.md` / `tasks.md`. If your team already runs Spec Kit, adopt **CAPE + Concretizations + CASE** (and optionally only SHAPE's `commit-msg` hook). |
| **OpenSpec** *(incremental SDD)* | Lightweight brownfield delta specs (`ADDED / MODIFIED / REMOVED`) merged when archiving a change. | High synergy: **CAFE** handles rapid ideation before formal deltas; **CAPE**, **Concretizations**, and **CASE** add repository-level engineering rigor, secret/SBOM gates, and visual contrast checks that OpenSpec does not cover. | Minor overlap only if using `SHAPE` Stories alongside `openspec/changes/`. Pick one owner for change tracking. |
| **BMAD-METHOD** *(multi-persona agile)* | Guided upstream discovery via specialist personas (`@pm`, `@analyst`, `@architect`, `@dev`, `@qa`). | BMAD turns vague intent into PRDs and epics. **CAPE**, **Concretizations**, and **CASE** add what prompt-based personas cannot guarantee: calibrated rigor, deterministic CI/pre-commit gates, BOM integrity (`CAPE-G-08`), and WCAG 2.2 checks. For quick experiments, **CAFE** avoids multi-persona overhead. | Planning overlap with `SHAPE` (`EPICS` / `STORIES`). Keep one backlog source of truth. |
| **Superpowers** *(tactical coding discipline)* | Enforces disciplined daily execution: Socratic design check, strict TDD, short plans, and review loops. | **Strongest synergy.** Superpowers governs the **micro-loop** (*how* the agent writes a feature cleanly); **CAAE** governs the **macro-contract** of the repo (`.cape/manifest.yaml`, `.env*` write guard in `fluid`, `C10` criterion ownership, FOSS/enterprise tooling, ISO/IEC 14764 commits, and CASE UI tokens). | Near zero — both run cleanly side by side. |

---

## 3. Practical Recipes for Large Projects (`S1` / `S2`)

### Recipe A — Already using GitHub Spec Kit or OpenSpec

Keep your existing spec pipeline as the change tracker, and plug in CAAE for context-proportioned rules, tooling, and UI checks:

```bash
npx skills add tutume/ca-agentic-engineering --skill cape-evaluator
npx skills add tutume/ca-agentic-engineering --skill ca-concretizer
# Optional if the repository has a UI (C13_ui_surface != "none"):
npx skills add tutume/ca-agentic-engineering --skill case-surface
```

### Recipe B — Already using Superpowers daily

Keep Superpowers for task-level TDD and implementation discipline, and install the full CAAE suite to govern lifecycle zones, repo guardrails, Git provenance, and deterministic CI gates:

```bash
npx skills add tutume/ca-agentic-engineering
```

### Recipe C — Enterprise stack (Datadog, Snyk, LaunchDarkly)

Use `ca-concretizer` with `.cape/providers.yaml` to map `CAPE-*` slots to licensed commercial platforms while keeping open standards (`OpenTelemetry`, `OpenFeature`, `CycloneDX`, `OpenAPI`) at code boundaries (`CAPE-T2-07`).

---

## 4. Honest Boundaries — What CAAE Does Not Try to Be

- **Not a multi-persona product-discovery simulator:** if you need guided PRD/UX brainstorming with simulated Scrum roles, pair with BMAD or your team's existing product workflow.
- **Not a per-task TDD / coding micro-loop coach:** CAAE defines *which* external oracle must exist (`CAPE-G-01`), not the minute-by-minute prompting cadence — pair cleanly with Superpowers.
- **Not a vendor SaaS or locked spec registry:** principles stay neutral (`CAPE`), default tools are genuinely OSI-licensed (`Concretizations`), and enterprise platforms remain reversible overlays (`.cape/providers.yaml`).
