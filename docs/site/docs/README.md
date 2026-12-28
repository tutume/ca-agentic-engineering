# CAPE — Context-Aware Pragmatic Engineering

> rev 2026.7 · status: experimental

A framework of principles for AI-assisted software engineering: how to decide the right level of rigor (security, testing, observability, contracts, repo maps) for a project's actual context and scale — without over-engineering prototypes or under-engineering production.

- **Main specification**: [CAPE.md](cape.md)
- **Evaluation protocol**: [evaluator.md](evaluator.md)
- **Evaluator output — reference**: [evaluator-example.md](evaluator-example.md)
- **Tiers and guardrails checklist**: [decision-model.md](decision-model.md)
- **Install and update**: [install.md](install.md)
- **CAAE Ecosystem & M0→M3 Ladder**: [ecosystem.md](ecosystem.md)

## Quickstart

Install via open Agent Skills (from this site or directly from GitHub):

```bash
npx skills add https://tutume.github.io/ca-agentic-engineering
# or standalone CAPE only:
npx skills add tutume/ca-agentic-engineering --skill cape-evaluator
```

CAPE is implemented and enforced via [`cape-evaluator`](evaluator.md): the skill evaluates your repository, writes the guardrails into each active agent's native always-on instructions (or `AGENTS.md`), and stores the dated project state (`C1–C13`, `lifecycle_stage`, `agentic_maturity`) in `.cape/manifest.yaml`. For full native plugins (including hooks and the read-only `shadow-architect` subagent for Antigravity and Claude Code), see [`llms.txt`](../llms.txt ':ignore') and [install.md](install.md).

## Modular Companions (Optional)

CAPE works **100% standalone**, and also serves as the constitutional center of **Context-Aware Agentic Engineering (CAAE)**:

- **[CAFE](cafe.md)** — *Safe Evolving Vibe Coding* (`fluid → hardening → production`) sharing `lifecycle_stage` in `.cape/manifest.yaml`.
- **[CA Concretizations](concretizations/README.md)** — curated OSI-FOSS tool picks + `.cape/providers.yaml` enterprise overlays wired into CI, Taskfile, or hooks.
- **[SHAPE](shape.md)** — Dual-Plane *Atomic Intent Specs* (`docs/stories/STORY-NNN.md`) + ISO/IEC 14764 Git commit provenance.
- **[CASE](case.md)** — W3C DTCG 2025.10 OKLCH design tokens + deterministic WCAG 2.2 contrast verification (`C13_ui_surface`).
