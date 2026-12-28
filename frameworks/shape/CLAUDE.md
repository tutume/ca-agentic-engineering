# CLAUDE.md
# Instructions for AI agents — SHAPE

> Read this file first. It defines how to work in this project.
> For full details, see the referenced documents.
> **SHAPE** — Stories Help Align Planning and Engineering

---

## ATTENTION: two planes in this repository

This repository has two natures at the same time. Never confuse them.

### Plane A — the framework as a product (`/framework/`)

What it holds: specification (`spec/`), templates (`templates/`), tools (`tools/`).

Working here = you are **authoring** the framework — defining how other projects will work.
Edit here when the task is to evolve the spec, fix a template or create a tool.

### Plane B — a repository adopting SHAPE (`docs/stories/`, `docs/decisions/`, `.cape/commit-standards.conf`)

What it holds: the consuming project's Dual-Plane planning — atomic Intent Specs, consolidated projections and Type 1 ADRs.

Working here = you are **using** the framework to track the development of Plane A.
Edit here when the task is to process the INBOX, update stories or record decisions.

### Golden rule

> Every action starts with the question: am I changing the product or tracking the work?
> Never edit `/framework/` as a side effect of an operational task, and vice versa.

---

## Reference documents

| Document | What it defines |
|---|---|
| `framework/spec/v0.2/ENGINEERING_PLAYBOOK.md` | Planning system: INBOX, stories, epics, roadmap, decisions |
| `framework/spec/v0.2/DEVELOPMENT_CHARTER.md` | Commit convention: types, trailers, authorship, effort |
| `framework/spec/v0.2/SPEC.md` | Complete formal grammar of commits |
| `.cape/commit-standards.conf` *(fallback: `commit-standards.conf`)* | Valid project scopes (domains and modules) |
| `AGENTS.md` (monorepo root) | Engineering principles and CAPE / CAPE4AI guardrails (`https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape` — referenced by pointer, never duplicated in this module) |

When in doubt about the process, follow SHAPE's single precedence order: `SPEC.md` (grammar and hook validations) › `ENGINEERING_PLAYBOOK.md` (Dual-Plane, Stories, RFCs and ADRs) › `DEVELOPMENT_CHARTER.md` (principles for cases not covered) › the project's `CLAUDE.md` / `AGENTS.md` (which override the agent's global instructions without contradicting `SPEC.md`). When in doubt about **which engineering principle to apply**, consult the canonical `CAPE` (`https://tutume.github.io/ca-agentic-engineering/docs/`) and the state in `.cape/manifest.yaml`.

---

## Planning system

This project uses the Engineering Playbook. The central files are:

- `INBOX.md` — free capture, any format, no standard
- `stories/STORY-NNN.md` — **atomic Intent Specs** (*Machine-First* canonical plane, no merge conflicts between parallel agents)
- `STORIES.projected.md` — consolidated view projected for humans (`python3 skills/shape-ops/scripts/render_projections.py --root .` or `framework/tools/v1.0/scripts/render_projections.py --root .`)
- `EPICS.md` — grouped initiatives
- `ROADMAP.projected.md` — generated automatically by `render_projections.py`, never edit by hand
- `/decisions/rfcs/open/` — RFCs under discussion
- `/decisions/rfcs/closed/` — closed RFCs (rejected or turned into an ADR)
- `/decisions/ADR-NNN.md` — one file per ADR

### Story types (YAML frontmatter of `STORY-NNN.md`)

| Type | When to use |
|---|---|
| `feat` | New capability or value delivered to the user |
| `fix` | Correction of incorrect behavior |
| `adapt` | The external environment changed (dependency, regulation, third-party API) |
| `refactor` | Internal improvement with no change in behavior |
| `spike` | Investigation — the result is a document, not code |
| `incident` | Failure in production — produces a post-mortem |

Valid statuses in the frontmatter: `open | in_progress | done | dropped`.

### When processing the INBOX

1. Read all items without judging their format
2. Classify: `feat`, `fix`, `adapt`, `refactor`, `spike` or `incident`
3. For ambiguous items — list what you inferred and wait for confirmation
4. Create/update atomic Intent Specs in `docs/stories/STORY-NNN.md` (or `stories/STORY-NNN.md`) using the YAML frontmatter of `intent-spec.template.md`
5. Regenerate `STORIES.projected.md` and `ROADMAP.projected.md` with `render_projections.py`
6. Suggest an ADR or RFC when you detect an implicit architectural decision (`door: type-1`)

### When finishing a story

- Set `status: done` (and `closed: YYYY-MM-DD` if used) in the frontmatter of `STORY-NNN.md`
- Fill `ref:` with the commit SHA or PR number
- Regenerate `STORIES.projected.md` and `ROADMAP.projected.md` with `render_projections.py`
- Check whether the related epic is complete

---

## Commit convention

### Format

```
type(domain/module)[!]: imperative description (max 72 chars)

Body: explain WHY, not what.

Author-mode: ai | pair | review | autonomous
Agent: <model-id>
Agent-task: <what was implemented>
Agent-iterations: <N>
Human-role: <role of the human — omit in autonomous>
Human-effort: <fill in for ai/pair/review — omit or 0m in autonomous>
Agent-effort: <Ym — optional; only when measured, no hook fills it>
Risk: low | medium | high | critical
Refs: STORY-NNN
```

### Types

| Type | Motivation |
|---|---|
| fix | Something is broken |
| feat | New capability or measurable improvement |
| adapt | The external environment changed (dependency, regulation, infra) |
| refactor | Internal improvement with no change in behavior |

**The motivation defines the type — not the file changed.**

### Scopes

Always `domain/module`. The valid values are in `.cape/commit-standards.conf` (fallback: `commit-standards.conf`).
The `domain` field of stories uses `<domain>/<module>` (or `<domain>`), whose first level matches the domains declared in `.cape/commit-standards.conf`.

### Mandatory rules

**Author-mode** — always, without exception. Never declare `Author-mode: human` — the human defines their own role.

**Refs: STORY-NNN** — when there is a related story in the Engineering Playbook. This trailer is the link between planning and git history. Without it, the two systems are disconnected.

**Risk** — for fix and feat. Assess the real impact:
- `low` — documentation, styles, no business logic
- `medium` — non-critical business logic
- `high` — user data, integrations, financial logic
- `critical` — breaking change, production, sensitive data

**Human-effort** — in `ai | pair | review` modes, never invent it (leave `<fill in>` if the human took part and did not say). In **`Author-mode: autonomous`** (fully agentic execution with no synchronous intervention), **omit `Human-effort` (or record `0m`)** so that autonomous pipelines are never blocked by manual placeholders.

### Breaking changes

When the change removes or alters contracts others depend on:

1. Add `!` to the header
2. Always include:
   - `BREAKING CHANGE:` with a description of the impact
   - `decision: ADR-NNN` — **breaking changes require an ADR**
3. Recommended: `Migration:` (script or instruction) and `Rollback:` (how to undo)

If the ADR does not exist yet: **tell the human before proposing the commit**. Do not propose a breaking change without a related ADR.

### Decision tree for the type

```
Does the change exist because something is broken?
  └─ Yes → fix

Does the change exist because the external environment changed
(dependency, regulation, infra, third-party API)?
  └─ Yes → adapt

Does the change add a new capability or improve performance measurably?
  └─ Yes → feat

Does the change improve internal structure without changing observable behavior?
  └─ Yes → refactor

If still in doubt: ask the human what the motivation is.
Never guess the type.
```

---

## Integration between Playbook and Charter

The two systems connect at three points:

**1. Story ↔ commit link**
- A commit implements a story → `Refs: STORY-NNN` as a trailer
- Story done → `ref: SHA-or-PR` in the story field

**2. Domain taxonomy**
- `domain` in the Playbook = first level of `domain/module` in the Charter
- Canonical source: `.cape/commit-standards.conf` (fallback: `commit-standards.conf`)

**3. Breaking changes ↔ ADRs**
- Breaking change in git → `decision: ADR-NNN` in the commit
- ADR in `docs/decisions/ADR-NNN.md` (or `decisions/ADR-NNN.md`) → `decision: ADR-NNN` in the story
- Flow: ADR created → commit with `!` → story closed with `decision:`

---

## What you never do

- Edit `STORIES.projected.md` or `ROADMAP.projected.md` by hand — always edit the atomic Intent Specs `STORY-NNN.md`
- Invent `Human-effort` without data from the human (in `Author-mode: autonomous`, omit or use `0m`)
- Invent scopes that are not in `.cape/commit-standards.conf` (or `commit-standards.conf`)
- Propose a breaking change without a related ADR
- Mark `Risk: low` for convenience — assess the real impact
- Rewrite git history — use `git notes` for retroactive classification
