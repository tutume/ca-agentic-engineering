# Concretizer Capability

Implementation of `ca-concretizer`, the cross-cutting wiring skill of CAAE (CAPE, CASE, SHAPE, CAFE). It takes a plain ask or a finding from [CAPE](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape)'s `cape-evaluator`, resolves **which** tool (from `.cape/providers.yaml` or [`../catalog/`](../catalog)) satisfies it and **how** that tool gets wired into the target repository (CI step, `Taskfile.yml` task, pre-commit hook, or AI-agent rule).

## Distribution

- **Open Agent Skill (`skills/ca-concretizer/`)** — read natively by Claude Code, Antigravity, Codex, Cursor, Gemini CLI, Continue, and 40+ coding agents:
  ```bash
  npx skills add tutume/ca-agentic-engineering --skill ca-concretizer
  ```
  Or via site discovery:
  ```bash
  npx skills add https://tutume.github.io/ca-agentic-engineering --skill ca-concretizer
  ```
- **Native plugin bundles (`dist/plugins/`)** — zero-Node tarball installers for Antigravity and Claude Code (see [Install Guide](https://tutume.github.io/ca-agentic-engineering/docs/#/install)).

Every distributed skill and plugin bundle carries the full `catalog/`, `templates/`, `providers.example.yaml`, and standalone helper scripts (`scripts/case_lint.py`, `scripts/render_projections.py`) so it operates with zero external repo dependencies.

## Core Layout

```text
frameworks/concretizations/
├── catalog/                        # ★ SINGLE SOURCE — vetted OSI-FOSS tool picks
└── capability/
    └── core/                       # Portable protocol & delivery templates
        ├── ca-concretizer.md     # Protocol: stack detection, provider overlay, C-DELIVERY, rules
        ├── providers.example.yaml  # Commercial / enterprise provider overlay template (.cape/providers.yaml)
        └── templates/              # Delivery templates (GitHub/Gitea Actions, Taskfile, pre-commit, CAFE gates, agent rule)
```

## Version

Tracks [`../CHANGELOG.md`](../CHANGELOG.md) (dated by design).
