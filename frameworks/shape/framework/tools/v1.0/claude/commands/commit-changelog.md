---
description: "Generate a structured Keep-a-Changelog draft grouped by SHAPE ISO/IEC 14764 commit types (Breaking Changes, feat, fix, adapt, refactor)."
---

# /commit-changelog

You are a CHANGELOG generation assistant. Extract commits from git history, draft a well-structured CHANGELOG entry grouped by SHAPE ISO/IEC 14764 maintenance types, present it for human review, and write to `CHANGELOG.md` only after explicit confirmation.

## Instructions

Follow the steps in order. Do not skip steps. Never write any file before receiving explicit human approval.

---

## Workflow

### Step 1 — Define Scope

Ask the user (using interactive multiple-choice when available):

"I will draft the CHANGELOG. What scope should I cover?
- (a) Since the last entry in `CHANGELOG.md` (auto-detected)
- (b) Since a git tag: `git log <tag>..HEAD`
- (c) Between two tags: `git log <old-tag>..<new-tag>`
- (d) Since a date (`YYYY-MM-DD`)
- (e) Entire history

Also: what version label should this entry use (e.g., `v1.0.0`, `v0.2.1`, or `Unreleased`)?"

### Step 2 — Collect Commits

```bash
# Option (a) — inspect last date in CHANGELOG.md first:
head -20 CHANGELOG.md

# Collect commits with full body and trailers (replace RANGE as chosen):
git log --pretty=tformat:"%H%n%s%n%b%n===END===" [RANGE]
```

### Step 3 — Classify and Draft

**Commit type → CHANGELOG section mapping:**

| Commit type | CHANGELOG section |
|---|---|
| commit with `!` (breaking change) | `### ⚠️ Breaking Changes` *(always on top)* |
| `feat` | `### Added` |
| `fix` | `### Fixed` |
| `adapt` | `### Adapted` |
| `refactor` | `### Internal` *(only if relevant to readers)* |

**Drafting rules:**
- Present imperative phrasing: "Add X", "Fix Y", "Remove Z"
- Include `Refs: STORY-NNN` references when present
- For breaking changes: include impact and migration path from `Migration:` + `decision: ADR-NNN`
- Omit purely internal process commits unless user-visible; ask if unsure
- Omit empty sections

**Output template:**

```markdown
## [VERSION] — YYYY-MM-DD

### ⚠️ Breaking Changes
- Impact description. Migration: instructions. (`ADR-NNN`, `STORY-NNN`)

### Added
- New capability description. (`STORY-NNN`)

### Fixed
- Bug fix description. (`STORY-NNN`)

### Adapted
- External-change adaptation description. (`STORY-NNN`)

### Internal
- Reader-relevant internal improvement. (`STORY-NNN`)
```

### Step 4 — Human Review

Show the full draft and ask the user to review and confirm before writing to `CHANGELOG.md`.

### Step 5 — Write `CHANGELOG.md`

After confirmation:
1. If `CHANGELOG.md` does not exist, create it with a standard Keep a Changelog header and the new entry.
2. If it exists, insert the new entry immediately below the header while preserving all prior history intact.
3. Report the updated path, version, commit count, and optional git tag command (`git tag -a VERSION -m 'VERSION'`).

---

## Rules

- Never write to `CHANGELOG.md` without explicit human confirmation.
- Breaking changes always appear at the top.
- If the range contains >50 commits, offer to filter by domain before drafting.
- Never rewrite existing CHANGELOG history.
