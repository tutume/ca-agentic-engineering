# CAAE — Context-Aware Agentic Engineering

> CAPE rev 2026.7 · status: experimental · [GitHub Repository](https://github.com/tutume/ca-agentic-engineering)

A modular engineering operating model for AI-assisted software development: **five standalone capabilities** that work independently with zero cross-dependencies, or compose cleanly through a single `.cape/manifest.yaml` control file.

## Quickstart

### Primary — Full suite via AI agent (recommended)

Paste this prompt into **Antigravity**, **Claude Code**, or any skills-capable agent:

```text
Install https://tutume.github.io/ca-agentic-engineering/llms.txt
```

The agent reads [`llms.txt`](../llms.txt ':ignore'), asks **local (project)** vs. **global (user)** scope, and installs the verified SHA-256 bundles with zero telemetry:
- **Antigravity** (global plugin: 6 skills + `PreInvocation`/`.env*` guard hooks + read-only `shadow-architect` subagent + rules; local: skills + rules)
- **Claude Code** (6 skills + `PreToolUse` `cafe_guard.py` hook + `shadow-architect` subagent + `/commit-*` commands)
- **Cursor / Codex / OpenCode / Windsurf** (6 portable skills)

Source repository: **[`github.com/tutume/ca-agentic-engineering`](https://github.com/tutume/ca-agentic-engineering)** · Detailed guide: [Install and update](install.md)

### Alternative — CLI (`npx skills`)

```bash
# Install all 6 skills from GitHub:
npx skills add tutume/ca-agentic-engineering

# Or install a single standalone capability (e.g. CAFE or CAPE only):
npx skills add tutume/ca-agentic-engineering --skill cafe-orchestrator
npx skills add tutume/ca-agentic-engineering --skill cape-evaluator
```

## Documentation by Capability

Every capability is **100% standalone** and documented separately:

| Capability | Role | Documentation |
| :--- | :--- | :--- |
| **CAFE** | *Safe Evolving Vibe Coding* (`fluid → hardening → production`) & Citizen Dev graduation | [CAFE — Fluid Engineering](cafe.md) |
| **CAPE** | Constitutional core: tiered principles (`T1–T3`), `CAPE4AI` guardrails, `C1–C13` triggers & drift detection | [Full specification](cape.md) · [Decision model](decision-model.md) · [Evaluator protocol](evaluator.md) · [Reference output](evaluator-example.md) |
| **SHAPE** | Dual-Plane *Atomic Intent Specs* (`docs/stories/STORY-NNN.md`) & ISO/IEC 14764 Git provenance | [SHAPE — Planning & Commits](shape.md) |
| **CA Concretizations** | Curated OSI-FOSS tool catalog + enterprise `.cape/providers.yaml` overlays for CI, Taskfile & hooks | [Overview & catalogs](concretizations/README.md) · [Concretizer protocol](concretizations/concretizer.md) |
| **CASE** | W3C DTCG 2025.10 OKLCH design tokens & deterministic WCAG 2.2 contrast verification (`C13_ui_surface`) | [CASE — Surface Ergonomics](case.md) |

## Architecture & Ecosystem Fit

- **[CAAE Overview & M0→M3 Ladder](ecosystem.md)** — module boundaries, `.cape/` control plane, and transformation stages (`citizen`, `M0→M3`).
- **[How CAAE Fits](comparison.md)** — how CAAE complements large projects and composes with **GitHub Spec Kit (SDD)**, **OpenSpec**, **BMAD-METHOD**, **HarnessKit**, and **Superpowers**.
- **[Install and update](install.md)** — SHA-256 bundles, scope choices, drift checks, and updates.
