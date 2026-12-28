---
id: STORY-001
title: "<Concise outcome-oriented title>"
type: feat          # feat | fix | adapt | refactor | spike | incident
domain: core/api    # must match <domain>/<module> in .cape/commit-standards.conf (or commit-standards.conf)
horizon: now        # now | next | soon | quarter | long | someday
door: type-2        # type-1 (irreversible -> requires ADR & human gate) | type-2 (reversible)
risk: low           # low | medium | high | critical
status: open        # open | in_progress | done | dropped
decision: ""        # ADR-NNN when door == type-1 or breaking change
ref: ""             # commit SHA or PR when closed
---

## Outcome (What & Why)
Describe the observable user or system capability and why it matters.

## Out of Scope
Explicit boundaries the implementer or agent MUST NOT touch (strict scope determinism).

## Observable Acceptance Criteria
1. Given ..., when ..., then ...
2. (Translated downstream into independent verification tests and schemas when paired with CAPE.)
