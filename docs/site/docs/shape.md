# SHAPE — Stories Help Align Planning and Engineering

A framework for **intent-driven planning (*Atomic Intent Specs*)**, **decision governance (*Type-1 ADRs*)**, and **semantic Git commit provenance (ISO/IEC 14764)** built for human engineers, hybrid teams, and autonomous agent swarms (*Human-on-the-Loop*).

> **100% Standalone, composable by choice.** You can adopt **SHAPE** on its own — including only the commit convention or only the Dual-Plane story planning workflow — with zero dependency on other repositories, or pair it with **[CAPE](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape)**.

---

## What SHAPE Solves

1. **Commits grounded in real motivation and explicit authorship (Human + AI):** Instead of generic `chore:` messages or file-path types (`docs:`, `ci:`), every change uses the **4 orthogonal ISO/IEC 14764 maintenance types** (`feat | fix | adapt | refactor`) plus structured trailers for authorship (`Author-mode: human | ai | pair | review | autonomous`), `Risk`, `Refs`, and mandatory linkage of `breaking changes (!)` to `decision: ADR-NNN`.
2. **Dual-Plane Instrumentation (*Machine-Canonical, Human-Projected*):** Eliminates merge conflicts when multiple agents work in parallel. Canonical state lives in atomic files (`docs/stories/STORY-NNN.md` or `stories/STORY-NNN.md`), while consolidated human views (`STORIES.projected.md` and `ROADMAP.projected.md`) are rendered deterministically.

---

## 1. Standalone Usage (3 Ways to Adopt)

### Option A — Via Agent Skill (Recommended for any coding agent)
Installs the full plugin with `shape-ops` (shipping the *Intent Spec* template, Dual-Plane projection renderer, generic scope example, and `commit-msg` hook) and the `/commit-*` slash commands in Claude Code:

```text
Install https://tutume.github.io/ca-agentic-engineering/llms.txt
```

Single-skill CLI alternative (without native slash commands): `npx skills add tutume/ca-agentic-engineering --skill shape-ops`.

### Option B — Adopt *only* the Commit Convention & Git Hook
Works in any Git repository even without SHAPE story planning:

```bash
# Copy the validator hook and starter scopes (under .cape/ to keep root clean; fallback: ./commit-standards.conf)
cp skills/shape-ops/hooks/commit-msg /path/to/project/.git/hooks/commit-msg
chmod +x /path/to/project/.git/hooks/commit-msg
mkdir -p /path/to/project/.cape
cp skills/shape-ops/references/commit-standards.example.conf /path/to/project/.cape/commit-standards.conf
```

### Option C — Adopt *only* Dual-Plane Planning (*Atomic Intent Specs*)
1. Create `docs/stories/STORY-001.md` (or `stories/STORY-001.md`) following `skills/shape-ops/references/intent-spec.template.md` ([`capability/intent-spec.template.md`](https://github.com/tutume/ca-agentic-engineering/blob/main/frameworks/shape/capability/intent-spec.template.md)).
2. Render consolidated human views on demand (outputs inside `docs/` when `docs/stories/` is used, keeping the repository root clean):
   ```bash
   python3 skills/shape-ops/scripts/render_projections.py --root /path/to/project
   ```

---

## 2. Optional Integration in the Context-Aware Ecosystem

When combined with sibling modules (`https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape`):

| Optional Module | Location | How it connects to SHAPE |
| :--- | :--- | :--- |
| **CAPE** | `tutume/ca-agentic-engineering` (`frameworks/cape`) | **Clean boundary:** SHAPE owns upstream business *Intent Specs* (`STORY-NNN.md`); CAPE translates them into technical contracts, anti-reward-hacking oracles (`CAPE-G-01`), and architectural fitness functions. |
| **CA Concretizations** | `tutume/ca-agentic-engineering` (`frameworks/concretizations`) | Wires `commitlint`, `cocogitto`, or SHAPE's zero-dependency `commit-msg` hook (`CAPE-G-06`) enforcing the 4 SHAPE types (`feat \| fix \| adapt \| refactor`) and `render_projections.py` freshness (`CAPE-T1-03`). |
| **CAFE** | `tutume/ca-agentic-engineering` (`frameworks/cafe`) | Lets prototypes start with zero upfront bureaucracy in the *Fluid Zone* and activates SHAPE stories/hooks only when transitioning to `hardening` / `graduate`. |

---

## Module Structure (`frameworks/shape/`)

```text
frameworks/shape/
├── capability/                     # shape-ops skill source, Intent Spec template & generic scopes example
├── commit-standards.conf           # SHAPE framework's own domain/module taxonomy
└── framework/
    ├── spec/v0.2/                  # Formal specifications:
    │   ├── ENGINEERING_PLAYBOOK.md #   Dual-Plane planning, Stories, Epics, Horizons, RFCs & ADRs
    │   ├── DEVELOPMENT_CHARTER.md  #   ISO/IEC 14764 philosophy and authorship modes (incl. autonomous)
    │   └── SPEC.md                 #   Formal commit grammar, trailers, and hook contract
    ├── templates/v1.0/             # Copyable templates (gitmessage, pre-commit-config.yaml, CLAUDE.md, EPICS.md, INBOX.md, ROADMAP.md)
    └── tools/v1.0/                 # Git hooks, /commit-* commands, report.sh, and render_projections.py
```

## Standalone Projection Rendering

```bash
python3 skills/shape-ops/scripts/render_projections.py --root .
```
