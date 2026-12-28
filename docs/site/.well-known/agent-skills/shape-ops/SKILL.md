---
name: shape-ops
description: "Process, Atomic Intent Specs, Dual-Plane Projections, and ISO/IEC 14764 Git Commit Provenance (`feat|fix|adapt|refactor` + `Author-mode: autonomous`) from SHAPE. Trigger when setting up project planning/commit standards, turning INBOX ideas into atomic `stories/STORY-NNN.md` Intent Specs, rendering human ROADMAP/STORIES projections, or formatting/validating SHAPE commits and Type-1 ADRs."
---

# SHAPE Ops — Process, Intent Specs & Git Provenance

Implements **SHAPE (Stories Help Align Planning and Engineering)** with **Dual-Plane Instrumentation (*Machine-Canonical, Human-Projected*)** for hybrid and 100% agentic workflows.

## 1. Initialize SHAPE in a Project

When activating SHAPE on a repository (typically at `lifecycle_stage: hardening` or `M1+`):
1. Create `docs/stories/` (or `stories/` if preferred by the repo) for atomic **Intent Specs** (`STORY-NNN.md` — follow `references/intent-spec.template.md`).
2. Create `docs/decisions/` (or `decisions/`) for **Type-1 (irreversible) ADRs** (`ADR-NNN.md`).
3. Create `.cape/commit-standards.conf` (fallback: root `commit-standards.conf` in standalone setups without `.cape/`) defining the project's `domains` and `modules-<domain>` (example in `references/commit-standards.example.conf`).
4. Optionally install `hooks/commit-msg` into `.git/hooks/commit-msg` (`chmod +x`) or configure `commitlint`/`cocogitto` via `ca-concretizer` (`CAPE-G-06`).

## 2. Authoring Atomic Intent Specs (Zero Merge Conflicts)

- **Never** use a single hand-edited `STORIES.md` when parallel agents edit the repository.
- Write one atomic file per work unit: `docs/stories/STORY-NNN.md` (or `stories/STORY-NNN.md`) carrying structured YAML frontmatter (`id`, `title`, `type: feat|fix|adapt|refactor|spike|incident`, `domain`, `horizon: now|next|soon|quarter|long|someday`, `door: type-1|type-2`, `risk: low|medium|high|critical`, `status: open|in_progress|done|dropped`) + concise **Outcome**, **Out of Scope**, and **Observable Acceptance Criteria**.
- **Boundary with CAPE:** SHAPE defines *what* counts as business/domain value and acceptance (*Intent Spec*); **CAPE** translates those criteria into schemas, `CODEOWNERS` acceptance tests (`CAPE-G-01`), and fitness functions.
- Render human-readable views deterministically whenever stories change:
  ```bash
  python3 <this-skill>/scripts/render_projections.py --root <project-root>
  ```

## 3. ISO/IEC 14764 Commit Grammar & Autonomous Mode

Format every consolidated commit by **primary motivation** (never by file type):

```text
<feat|fix|adapt|refactor>(<domain>/<module>)[!]: <imperative description <= 72 chars>

<WHY this change exists, trade-offs, and context — not what changed>

Author-mode: human | ai | pair | review | autonomous
Agent: <model-id>                  # required for ai, pair, autonomous
Agent-effort: <duration>           # optional; fill only with a measured value
Risk: low | medium | high | critical
Refs: STORY-NNN
```

- **`adapt`**: external environment changed (third-party breaking change, regulation like LGPD/BACEN, deprecated external API, OS/runtime upgrade).
- **`Author-mode: autonomous`**: 100% agentic execution under Human-on-the-Loop governance. **Omit `Human-effort` (or set `0m`)** — never leave `<fill-in>` placeholders blocking autonomous pipelines.
- **Breaking changes (`!`)**: MUST carry `BREAKING CHANGE:`, `Migration:`, `Rollback:`, and `decision: ADR-NNN` (pause for human authorization if the Type-1 ADR does not exist yet).

## Verification

- `hooks/commit-msg` accepts the commit message, and the projections render from the stories.

Self-check of this skill's own files, from its folder or the one above (it changes nothing in the skill):

```bash
cd shape-ops 2>/dev/null || true
tmp="$(mktemp -d)" &&
  mkdir -p "$tmp/docs/stories" &&
  cp references/intent-spec.template.md "$tmp/docs/stories/STORY-001.md" &&
  python3 -B scripts/render_projections.py --root "$tmp" &&
  test -s "$tmp/docs/STORIES.projected.md" &&
  printf 'feat(core/api): check the bundled hook\n\nAuthor-mode: human\nRisk: low\n' > "$tmp/msg" &&
  bash hooks/commit-msg "$tmp/msg" &&
  rm -r "$tmp"
```
