# Engineering Playbook
> Part of **SHAPE** — Stories Help Align Planning and Engineering

> Version 0.2 — a living document. Update it as the system evolves.

This document exists to be read by humans and AI agents. Any person or agent that comes into contact with this system should be able to understand, from here, why it exists, what each concept means and how to operate it — without having to ask anyone.

---

# Part 1 — Why

## The problem this system solves

Every project starts simple. One person, one repository, one list of things to do. At that stage, any formal process is waste — it creates overhead without delivering value.

But projects grow. A second person joins. Then a team. Repositories multiply. And then the problem shows up: the process that worked for one does not work for ten. The team has to learn a new model. The old documentation becomes incompatible. The history of decisions is lost.

The conventional solution is to adopt a methodology from scratch — Scrum, Kanban, SAFe — and force the project to fit it from the start, even when it is just one person. That adds unnecessary weight early and, paradoxically, still requires a migration when the context changes.

This playbook solves that with a simple principle: **the system grows by addition, never by replacement**. What works solo keeps working in a team. What works without AI keeps working with AI. No model is thrown away — only complemented.

## Goals

This system has four central goals:

**1. Minimum overhead, maximum clarity.** The process must not weigh more than the work itself. Each element exists because it solves a real problem — not by convention or bureaucracy.

**2. Visibility from day one.** Productivity, velocity and quality metrics must be capturable from day zero, with no external tools, no PR, no ticket. The data is in the structure of the files from the start.

**3. One model, any scale.** Solo, pair, small team, several teams, mono-repo, multi-repo — the vocabulary and concepts are always the same. Whoever joins a mature project finds the same model they would find in a new one.

**4. Dual instrumentation for humans and AI (towards Human-on-the-Loop).** The system serves teams without AI, hybrid teams and fully agentic swarms through a **Dual-Plane architecture (*Machine-Canonical, Human-Projected*)**: the canonical state lives in atomic units free of merge conflicts (`stories/STORY-NNN.md`), while the human views (`STORIES.projected.md`, `ROADMAP.projected.md`, *Cognitive Diffs*) are projected automatically. Humans move from micro-management (*Human-in-the-Loop*) to strategic direction and governance of exceptions (**Human-on-the-Loop**).

## Philosophy and principles

This system is grounded in **Lean Agile** — not as a specific methodology, but as a base philosophy. Lean comes from Toyota: eliminate everything that does not create value. Agile comes from the 2001 Manifesto: respond to change instead of following a rigid plan. From the combination come the principles that guide every decision here.

**Eliminate waste.** Any structure, field, ceremony or document that does not create value for the work is waste. This system adds elements only when there is a concrete problem to solve.

**Decide as late as possible.** Do not structure an item before you need to execute it. An idea in the INBOX needs no estimate, epic or completion criterion — it only needs to exist. Those details appear at the right moment, not before.

**Deliver continuously.** There is no big bang. Value is delivered in small, frequent pieces. That is true for features, for refactors and for the process itself — this playbook also evolves incrementally.

**Fast feedback.** Short cycles reveal problems early. An agent that executes a story in hours produces more learning than a two-day sprint planning.

**Single source of truth.** Every piece of information has exactly one place where it lives. The ROADMAP is not edited by hand because it is generated from the Intent Specs — if you edit both, they diverge. The rule is: always edit at the source.

**Human intent is non-negotiable.** An AI agent can refine, classify, estimate and execute — but it does not decide what has value for the project. That is always the human's. When the intent is ambiguous, the agent asks before acting.

**Engineering principles are contextual.** SOLID, DRY, KISS, TDD and 12-Factor are tools, not dogmas. Applying all of them rigidly in every project creates unnecessary complexity. This framework optionally references **CAPE (Context-Aware Pragmatic Engineering)** (`https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape` · `https://tutume.github.io/ca-agentic-engineering/docs/`) as a meta-framework of principles — without duplicating CAPE's text inside this repository. **Clean boundary of responsibilities:** **SHAPE** owns the **Intent Spec** (the *Story* with its `feat|fix|adapt|refactor` motivation, negative scope, `Type 1 / Type 2` door and business acceptance criteria), while **CAPE** translates that intent into **engineering contracts, independent oracles and fitness functions**. See ADR-006.

---

# Part 2 — What

## Core concepts

### INBOX

The INBOX is the capture buffer. Any idea, problem, task or thought goes there, with no format, no standard, no obligation to be precise. The goal of the INBOX is to lose nothing — not to organize.

An INBOX item can be anything: a whole feature, a bug, a question, a one-line refactor. Size and type only become clear at refinement — not at capture.

```
- add Google authentication
- think about how best to solve the cache problem
- rename variable X to Y
- the system is slow when listing users
```

All of that is a valid INBOX. The AI works out what it means.

### Story

A story is the basic unit of work — anything that one person or agent can execute in one cycle without needing an outside decision halfway.

A story always has a clear completion criterion: you can say without ambiguity whether it is done. "Implement login with Google OAuth" is a story. "Improve performance" is not — the criterion is missing.

Stories live inside Epics. They are the tactical level of the system: what to do now, who does it, when it started, when it ended.

### Epic

An Epic is a larger initiative — a set of stories that together deliver a significant result. While the story answers "what to do", the epic answers "where we are going".

An epic has no fixed size. It can last weeks or months. It can have three stories or thirty. What defines an epic is cohesion of purpose: all its stories contribute to the same result.

Epics live in `EPICS.md`. Each story is an Intent Spec in `stories/STORY-NNN.md`, and the set of them is the backlog. The `ROADMAP.projected.md` view shows the horizon; `STORIES.projected.md`, the executable work.

### Item types

Not all work is a feature. The first four types are the same as for commits (see [Development Charter](DEVELOPMENT_CHARTER.md#concept-1-the-four-maintenance-types)); `spike` and `incident` exist only in planning:

**feat** — a new capability or an improvement the user or product can perceive. It is the default type.

**fix** — incorrect behavior that has to be corrected. Clear completion criterion: the system behaves as expected.

**adapt** — work that is needed because the external environment changed. The pressure comes from outside: a dependency with a breaking change, a new regulation (BACEN, LGPD), a deprecated third-party API, a new runtime version. If the environment had not changed, this work would not exist. _origin: ADR-002_

**refactor** — technical work with no observable change in behavior: structure, configuration, test coverage. The team's own choice, with no external pressure.

**spike** — investigation. The result is not code, it is knowledge: an ADR, a TDD or a recorded decision. Only after the spike can the implementation story be created with confidence.

**incident** — a failure in production. Besides the resolution, it always produces a post-mortem: what happened, why it happened and what changes so that it does not happen again.

### Horizon

Instead of fixed quarters as the planning unit, this system uses relative horizons. The reason is simple: with AI agents, a feature that used to take a sprint can be delivered in hours. Pinning everything to quarters creates an artificial grid that does not reflect the real speed of work.

The horizons are:

- **now** — being executed right now
- **next** — the next thing to start, prioritized and ready
- **soon** — weeks, the next cycles
- **quarter** — months, when there is a relevant deadline or sequence
- **long** — two or more quarters, structural initiatives
- **someday** — valid but with no defined priority

Quarters appear as the `target` of an epic when there is a real deadline — not as a mandatory structure for everything.

### ADR — Architecture Decision Record

> _origin: ADR-004_

An ADR records why a decision was made. Not what was decided (that is in the code or in the story), but the reasoning: what the context was, which alternatives were considered, what was chosen and what was given up.

ADRs exist because technical decisions seem obvious when they are made and completely mysterious six months later. "Why do we use JWT instead of sessions?" — without an ADR, that answer is lost with whoever made the decision.

ADRs are written at the moment of the decision, by a human or an agent, and are never edited retroactively. If a decision changes, a new ADR is created that supersedes the previous one.

This framework's ADR format is inspired by [MADR](https://adr.github.io/madr/) but simplified by the existence of the RFC process: MADR's "considered options" and "pros and cons" sections stay in the RFC, not in the ADR. The ADR records the decision made; the RFC records the process of getting there.

### RFC — Request for Comments

> _origin: ADR-004_

An RFC is a proposed decision that needs review before being made. It is used when the decision is big, involves several people or areas, or has consequences beyond a story or epic.

An RFC stays open (`/decisions/rfcs/open/`) until there is consensus. When closed, it moves to `/decisions/rfcs/closed/` and becomes an ADR. Rejected RFCs also stay in `closed/`. If it is approved and generates work, it also generates an Epic.

### SPEC — Specification

A SPEC describes the expected behavior of an epic — what it delivers, how it should behave, what the acceptance criteria are. It is written before breaking the epic into stories.

### TDD — Technical Design Document

A TDD describes how something will be implemented — architecture, components, API contracts, technical design decisions. It can be created from a spike or before a complex story.

| Document | Answers | When to create |
|---|---|---|
| SPEC | What | Before breaking the epic into stories |
| TDD | How | When the implementation is complex |
| ADR | Why | At the moment of any relevant decision |
| RFC | Should we? | Before big or contentious decisions |

### Optional integration with engineering principles (CAPE)

> _origin: ADR-006_

When used together with the CAAE ecosystem, SHAPE delegates technical principles and execution guardrails to the independent **CAPE** module (`https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape`), keeping a strict boundary: SHAPE specifies intent, motivation, risk and traceability; CAPE governs technical rigor proportional to the context (with no rules duplicated in this document).

---

# Part 3 — How

## The flow

```
INBOX.md
    ↓  (AI refines)
docs/stories/STORY-NNN.md  (optionally grouped in EPICS.md)
    ↓  (render_projections.py generates)
STORIES.projected.md + ROADMAP.projected.md

/decisions/rfcs/open/   ←  RFCs under discussion
/decisions/rfcs/closed/  ←  closed RFCs (rejected or turned into an ADR)
/decisions/ADR-NNN.md   ←  ADRs (one file per decision)
/docs/specs/            ←  SPECs per epic
/docs/designs/          ← TDDs per epic or story
```

**Fundamental rule:** `STORIES.projected.md` and `ROADMAP.projected.md` are never edited by hand. Any change goes into the atomic Intent Specs (`docs/stories/STORY-NNN.md` or `stories/STORY-NNN.md`) and the projections are regenerated with `render_projections.py` (`EPICS.md` is an optional narrative grouping that the renderer does not read).

## Files and responsibilities

| File | Source or generated | Who writes it | Content |
|---|---|---|---|
| `INBOX.md` | Source | Human (free form) | Raw capture, any format |
| `docs/stories/STORY-NNN.md` (or `stories/STORY-NNN.md`) | Source | AI refines / human approves | **Atomic Intent Specs** with YAML frontmatter (`feat`, `fix`, `adapt`, `refactor`, `spike`, `incident`) |
| `STORIES.projected.md` | Generated | `render_projections.py` | Consolidated projection for humans — do not edit |
| `EPICS.md` | Source | AI groups | Epics with objective, progress, horizon |
| `ROADMAP.projected.md` | Generated | `render_projections.py` | View by horizon — do not edit |
| `/decisions/ADR-NNN.md` | Source | Human / AI | One file per ADR |
| `/decisions/rfcs/open/` | Source | Human / AI | RFCs under discussion |
| `/decisions/rfcs/closed/` | Source | Human / AI | Closed RFCs — rejected or turned into an ADR |
| `/docs/specs/` | Source | Human / AI | SPECs per epic |
| `/docs/designs/` | Source | Human / AI | TDDs per epic or story |

## Structure of a story (atomic Intent Spec)

Each story lives in its own file, `docs/stories/STORY-NNN.md` (or `stories/STORY-NNN.md`), with canonical YAML frontmatter read by `render_projections.py` (see `intent-spec.template.md`):

```markdown
---
id: STORY-001
title: "Objective title of the story"
type: feat          # feat | fix | adapt | refactor | spike | incident
domain: core/api    # <domain>/<module> in .cape/commit-standards.conf
horizon: now        # now | next | soon | quarter | long | someday
door: type-2        # type-1 (irreversible -> requires an ADR) | type-2 (reversible)
risk: low           # low | medium | high | critical
status: open        # open | in_progress | done | dropped
decision: ""        # ADR-NNN when door == type-1 or breaking change
ref: ""             # commit SHA or PR when done
epic: ""            # optional: epic-name
assignee: agent     # optional: solo | @person | agent
created: YYYY-MM-DD # optional (DORA metrics)
started: ""         # optional
closed: ""          # optional
---

## Outcome (What & Why)
Observable capability delivered to the user or system.

## Out of Scope
Explicit limits the agent must NOT touch.

## Observable Acceptance Criteria
1. Given ..., when ..., then ...
```

The `ref:` field and the `Refs:` commit trailer form the two-way link between the Playbook and git history (see [Development Charter](DEVELOPMENT_CHARTER.md#integration-with-the-engineering-playbook)): commits include `Refs: STORY-NNN`; when done, the story receives the SHA or PR in `ref:`. Without that link, planning and execution are disconnected.

## Structure of an Epic

```markdown
## [EPIC-001] Epic name

- **status**: planned | in-progress | done | cancelled
- **horizon**: soon | quarter | long
- **target**: YYYY-QN ← optional, only when there is a real deadline
- **domain**: auth | infra | core | ...
- **stories**: 3/7 ← done / total
- **spec**: /docs/specs/epic-auth.md ← optional
- **decision**: ADR-003 ← if applicable

### Objective
What this epic delivers and why it matters to the project.

### Completion criterion
What has to be true for this epic to be considered done.
```

## Generated ROADMAP

`render_projections.py` writes `ROADMAP.projected.md` from the Intent Specs (`EPICS.md` is not read), one section per horizon that has items:

```markdown
# ROADMAP (Human-Projected View — Do Not Edit Manually)

> Generated deterministically from atomic Intent Specs in `docs/stories/STORY-*.md`.

## Horizon: `now`
- **STORY-003** — Google OAuth (`in_progress`)

## Horizon: `next`
- **STORY-004** — Password reset (`open`)
```

## Structure of an ADR

```markdown
---
id: ADR-001
title: Title of the decision
status: proposed | accepted | rejected | superseded | incorporated
date: YYYY-MM-DD
refs: STORY-NNN
supersedes: ADR-NNN          ← if it replaces another ADR
incorporated_in:             ← mandatory when status is incorporated
  - framework/spec/v0.N/DOCUMENT.md  # specific section
---

## Context
What problem or situation led to this decision.

## Decision
What was decided.

## Consequences
What we gain with this decision. What we give up.

## References
- Stories: STORY-012, STORY-015
- RFC: RFC-002 ← if it came from an RFC
```

### ADR lifecycle

| Status | Meaning |
|---|---|
| `proposed` | Draft, still under discussion |
| `accepted` | Decision made, in use — not yet formally folded into the spec |
| `incorporated` | Folded into the spec; `incorporated_in` points to where; file moved to `/framework/decisions/` |
| `superseded` | Replaced by a newer ADR |
| `rejected` | Proposal evaluated and discarded |

**Graduation to the framework.** ADRs that shape the framework follow an extra two-step cycle:

```
/decisions/ADR-NNN.md          status: accepted
        ↓  decision folded into the spec
/decisions/ADR-NNN.md          status: incorporated, incorporated_in: framework/spec/...
        ↓  git mv (the act of graduation)
/framework/decisions/ADR-NNN.md
```

The `git mv` is the graduation operation — no extra field, no ceremony. After the move, the ADR travels with the framework when someone adopts it: the spec and the reasoning that shaped it arrive in the same package.

The `incorporated_in` field points to the spec file(s) where the decision now lives. In the spec, the marker ``_origin: [ADR-NNN](../../decisions/ADR-NNN.md)_`` makes the reverse reference — from any rule in the spec you reach the ADR that originated it.

## Structure of an RFC

```markdown
## RFC-001: Title of the proposal

- **status**: open | accepted | rejected
- **author**: @person
- **reviewers**: @person1, @area2
- **deadline**: YYYY-MM-DD

### Proposal
What we are considering doing and why.

### Considered alternatives
What else was evaluated and why it was discarded.

### Result
→ ADR-NNN (when closed)
→ EPIC-NNN (if approved and it generates work)
```

## Metrics — DORA from day zero

The fields of the Intent Specs capture enough data for the four DORA metrics with no PR, ticket or external tool. When those tools arrive, they only fill the `ref:` field — nothing in the structure changes.

| Metric | How it is derived |
|---|---|
| Deployment Frequency | frequency of `type: feat` stories with `status: done` |
| Lead Time for Changes | `closed` − `created` *(Cycle Time: `closed` − `started`; time in queue: `started` − `created`)* |
| Change Failure Rate | `fix` stories opened right after `feat` stories are closed |
| MTTR | incidents: `closed` − `started` |

Filters available from the first item: by `assignee` (individual), by `domain` (area), by `epic`, by `type`.

## Integration with AI agents

### Execution by AI agents

> When combined with CAPE, consult the canonical guardrails in [`frameworks/cape`](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape).

When delegating a SHAPE story to an agent (`assignee: agent` or `Author-mode: autonomous`), the *Intent Spec* (`docs/stories/STORY-NNN.md` or `stories/STORY-NNN.md`) must declare an **Outcome**, an explicit **Out of Scope** and verifiable **Observable Acceptance Criteria**, pausing for human confirmation before any irreversible decision (`door: type-1` / `ADR-NNN`).

### What the AI does when reviewing the INBOX

1. Reads all items without judging their format
2. Classifies each item: epic, feat, fix, adapt, refactor, spike or incident
3. For ambiguous items — lists what it inferred and waits for confirmation before writing
4. Creates or updates atomic Intent Specs in `docs/stories/STORY-NNN.md` (or `stories/STORY-NNN.md`)
5. Creates or updates epics when applicable
6. Regenerates `STORIES.projected.md` and `ROADMAP.projected.md` with `render_projections.py`
7. Suggests an ADR or RFC when it detects an implicit architectural decision in the item

### When an agent can execute a story

- `status: open` (or `in_progress`) — refined and not blocked
- `## Observable Acceptance Criteria` section filled in — verifiable criterion
- Dependencies resolved and, if `door: type-1`, `decision: ADR-NNN` approved by a human
- `assignee: agent` or unassigned

### What the agent does when it finishes a story

- Updates `status: done` (and `closed: YYYY-MM-DD` when used) in the frontmatter of `STORY-NNN.md`
- Fills `ref:` with the commit or PR when applicable
- Regenerates `STORIES.projected.md` and `ROADMAP.projected.md` with `render_projections.py`
- Checks whether the related epic is complete and updates its progress

## Scaling model

The system grows by adding fields, files and folders. Whoever works alone does not need to fill team fields. Whoever joins a mature team finds a familiar structure.

| Stage | What it adds |
|---|---|
| Solo | `INBOX.md` + `stories/` + `EPICS.md` + `/decisions/` |
| +1 person | `assignee` filled in, communication through the ROADMAP |
| Small team | SPECs per epic, TDDs for complex implementations |
| Larger team | RFCs in `/decisions/rfcs/open/`, ADRs in `/decisions/ADR-NNN.md` |
| Multi-repo | Global ROADMAP referencing per-repo roadmaps |
| +SRE | `type: incident`, post-mortems in `/docs/incidents/` |
| +PR workflow | `ref:` field filled in — nothing else changes |

## File structure

### Solo / Monorepo

```
INBOX.md
EPICS.md
stories/
  STORY-NNN.md             ← source: one Intent Spec per file
STORIES.projected.md       ← generated
ROADMAP.projected.md       ← generated

/decisions/
  /rfcs/
    /open/        ← RFCs under discussion
    /closed/      ← closed RFCs
  ADR-NNN.md      ← one file per ADR

/docs/
  specs/
  designs/
```

### Multi-repo

```
ROADMAP_GLOBAL.md       ← generated, cross-repo view

/repos/
  repo-a/
    stories/
    EPICS.md
    ROADMAP.projected.md
  repo-b/
    stories/
    EPICS.md
    ROADMAP.projected.md
```

### Teams with formal decisions

```
/decisions/
  /rfcs/
    /open/
      RFC-001.md    ← proposal under discussion
    /closed/
      RFC-002.md    ← closed → became ADR-002
  ADR-001.md        ← status: accepted (not yet incorporated)

/docs/
  specs/
    epic-auth.md
  designs/
    tdd-oauth.md
  incidents/
    INC-001.md
```

### Frameworks that manage themselves

When the project being developed *is* a framework, ADRs about the framework
(not about the project itself) move to `/framework/decisions/` when incorporated:

```
/decisions/          ← operational decisions of the project
  ADR-010.md         ← about this project, not about the framework

/framework/
  decisions/         ← ADRs that shaped the framework (they travel with it)
    ADR-001.md       ← status: incorporated
    ADR-002.md
  spec/v0.2/
  tools/v1.0/
  templates/v1.0/
```

## Conventions

- Sequential IDs per type: `STORY-NNN`, `EPIC-NNN`, `ADR-NNN`, `RFC-NNN`
- Dates always as `YYYY-MM-DD`
- Status always in English, for interoperability with tools
- `domain` in stories uses `<domain>/<module>` (or `<domain>` when the story spans several modules of the same domain), whose first segment must be identical to the domains in `.cape/commit-standards.conf` (see [Development Charter](DEVELOPMENT_CHARTER.md#concept-4-traceability)). Defined once at setup through `../../tools/v1.0/git/scripts/setup.sh`, inherited by both systems. Diverging taxonomies make it impossible to correlate the Playbook with the git log
- The `*.projected.md` views are never edited by hand

## Compatibility with external tools

This system is tool-agnostic. The Markdown files are always the source of truth.

| Tool | How it integrates |
|---|---|
| Linear / Jira | Stories become tickets; `ref:` receives the ticket ID |
| GitHub / GitLab | PRs reference `STORY-NNN` in the title |
| Notion / Confluence | SPECs and TDDs can be mirrored |
| Grafana / Datadog | DORA metrics derived from the date fields |
| Any CI/CD | `type: incident` + `closed` feeds MTTR |

## Integration with the Development Charter

> _origin: ADR-001_

The Engineering Playbook and the [Development Charter](DEVELOPMENT_CHARTER.md) work in complementary layers: the Playbook tracks *what* is being built; the Charter records *how* it was built in git. This section documents the contracts between the two systems.

### The central link: `ref:` ↔ `Refs:`

When a story is implemented, the corresponding commits include `Refs: STORY-NNN` as a trailer. On completion, the story's `ref:` field receives the commit SHA or PR number.

*Why it matters:* this two-way link is what lets you go from a planning decision to the code that implemented it — and from the code to the business context that motivated it. Without it, the two systems are islands.

```
STORY-007 → status: in_progress
   ↓
commit: feat(auth/oauth): implement login with Google
Refs: STORY-007
   ↓
STORY-007 → status: done, ref: abc123f
```

### Shared domain taxonomy

The `domain` field of stories and epics uses `<domain>/<module>` (or `<domain>` for multi-module initiatives), whose first level always matches the domains declared in `.cape/commit-standards.conf`. The list is defined once at setup and inherited by both systems.

*Why it matters:* filtering by `domain` in the Playbook and by domain in the git log gives comparable results. Diverging taxonomies make the correlation impossible.

### Type mapping

Story types and commit types are not identical, but they correlate:

| Story type | Typical commit type (Charter) |
|---|---|
| feat | feat |
| fix | fix |
| adapt | adapt |
| refactor | refactor |
| spike | refactor |
| incident | fix (with Risk: critical) |

A story can produce commits of different types. The mapping shows the expected predominant type — it is not a strict rule.

### Breaking changes require an ADR

> _origin: ADR-003_

Every commit with a breaking change (`!` in the Charter header) must have an associated ADR. The reasoning: breaking changes affect contracts others depend on — that decision has consequences a commit message has no room to record.

The full flow:

```
breaking change decision
   ↓
ADR created in `/decisions/ADR-NNN.md`
   ↓
commit: type(scope)!: description
        decision: ADR-NNN   ← reference to the ADR
   ↓
story: decision: ADR-NNN    ← same reference
```

---

_This document must be revised whenever the process changes significantly. The version and date at the top show when it was last updated._
