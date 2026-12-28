# CAPE — Context-Aware Pragmatic Engineering

A framework of software engineering **principles** and **AI agent guardrails (`CAPE4AI`)**: how to decide the exact level of rigor (security, testing, observability, contracts, repo maps) for a project's actual context and scale — without over-engineering prototypes or under-engineering production.

> **Standalone by default, composable by choice.** CAPE works **100% independently** on any repository with zero external dependencies. It also serves as the constitutional core of modular [Context-Aware Agentic Engineering (CAAE)](../../ECOSYSTEM.md) (`frameworks/cafe`, `frameworks/shape`, `frameworks/cape`, `frameworks/concretizations`, `frameworks/case`), where every capability can be adopted individually or together.

## Structure

```text
frameworks/cape/
├── CAPE.md                  # ★ Single source of truth — CAPE principles (T1–T3) + CAPE4AI guardrails
├── README.md                # Standalone overview & CAAE integration map
└── capability/
    ├── README.md            # Evaluator architecture, manifest placement & drift rules
    └── core/                # Evaluation protocol, decision model & JSON Schemas (handoff + manifest)
```

Pre-built open Agent Skills (`skills/cape-evaluator/`, `skills/ca-bootstrap/`) and native agent plugin bundles (`dist/plugins/`) live at the repository root.

## 1. Standalone Usage (CAPE Only)

Install **only** `cape-evaluator` into your coding agent (Claude Code, Antigravity, Cursor, Codex, Kiro, OpenCode, etc.):

```bash
npx skills add tutume/ca-agentic-engineering --skill cape-evaluator
```

Then ask your agent:
- *"Start this project with CAPE"* (greenfield — generates `AGENTS.md` + `.cape/manifest.yaml`), or
- *"Evaluate this repo with CAPE"* (brownfield — runs targeted audit + prioritized minimal fixes), or
- *"Check CAPE drift"* (reconciles state, version, and placement deltas).

Full installation & update guide: [Portal Install Guide](https://tutume.github.io/ca-agentic-engineering/docs/#/install).

## 2. CAAE Integration (Optional Companions)

Each companion framework is standalone, yet plugs cleanly into `.cape/manifest.yaml` when combined (install `ca-bootstrap` via `npx skills add tutume/ca-agentic-engineering --skill ca-bootstrap` to orchestrate them):

| Companion | Location | Standalone Job | How it Plugs into CAPE |
| :--- | :--- | :--- | :--- |
| **CAFE** | `tutume/ca-agentic-engineering` (`frameworks/cafe`) | *Safe Evolving Vibe Coding* & *Governed Citizen Dev* (`fluid -> hardening -> production`) | Shares `lifecycle_stage` in `.cape/manifest.yaml` and graduates cleanly into CAPE |
| **CA Concretizations** | `tutume/ca-agentic-engineering` (`frameworks/concretizations`) | Opinionated OSI-FOSS tool catalog + `.cape/providers.yaml` commercial overlays | Consumes `cape-evaluator` findings (`CAPE-*` codes) to wire CI, Taskfile & hooks |
| **SHAPE** | `tutume/ca-agentic-engineering` (`frameworks/shape`) | Atomic *Intent Specs* (`docs/stories/` or `stories/`) + ISO/IEC 14764 Git commit provenance | Upstream *Intent Specs* feed CAPE's contracts/oracles (`CAPE-G-01`, `CAPE-G-06`) |
| **CASE** | `tutume/ca-agentic-engineering` (`frameworks/case`) | W3C DTCG 2025.10 **OKLCH** design tokens + deterministic **WCAG 2.2** contrast linter | Activated when `C13_ui_surface` is `analytical` or `glanceable` |

Architecture & `Citizen / M0 → M3` transformation ladder: [ECOSYSTEM.md](../../ECOSYSTEM.md).
