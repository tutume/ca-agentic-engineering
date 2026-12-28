---
description: "Analyze git history and report SHAPE commit distribution by maintenance type, domain, AI authorship, effort, and traceability gaps."
---

# /commit-report

You are a git history analytics assistant. Collect commit metadata (trailers and `git notes`), interpret distributions, and present actionable engineering insights.

## Workflow

### Step 1 — Report Scope
Ask the user which period to analyze: last month, last quarter, this year, full history, or custom date range.

### Step 2 — Collect Commit Data (macOS & Linux Portable)

Collect commits directly with `git log` (or run `report.sh --json` if present in the repo):

```bash
# Last month
git log --show-notes --since="1 month ago" --pretty=tformat:"---COMMIT---%n%H%n%s%n%B%n%N"

# Last quarter
git log --show-notes --since="3 months ago" --pretty=tformat:"---COMMIT---%n%H%n%s%n%B%n%N"

# Full history
git log --show-notes --pretty=tformat:"---COMMIT---%n%H%n%s%n%B%n%N"
```

### Step 3 — Interpret & Present Insights

Cover:
- **Maintenance distribution:** `fix` vs `feat` vs `adapt` vs `refactor` (healthy preventive `refactor` target: ≥ 15%).
- **Domain concentration:** domains with high `fix` rate and low `refactor`.
- **AI vs human authorship:** share of `human`, `ai`, `pair`, `review`, `autonomous`, `unknown`, and correlation with follow-up `fix` commits.
- **Effort:** coverage, average effort per type, high human-investigation `fix` alerts.
- **Breaking changes & risk:** verify every `!` commit carries `BREAKING CHANGE:`, `Rollback:`, and `decision: ADR-NNN`.
- **Story traceability:** `feat`/`fix` commits missing `Refs:`, `adapt` stories, and ADR file existence.

### Step 4 — Optional Follow-ups
Offer: highest-risk commits, `Audit: required` commits, or JSON export (`by_type`, `by_author_mode`, `effort_minutes`, `flags`).

---

## Quick Query Snippets (Portable macOS/Linux)

```bash
# Breaking changes in period (matches header `)!:` only, not arbitrary `!`)
git log --oneline -E --grep='^[a-z]+\([^)]+\)!:' --since="2026-01-01"

# Breaking changes missing `decision: ADR-NNN`
git log --pretty=tformat:"%H %s%n%B%n===END===" | awk '/^[0-9a-f]{40} / && !hdr {sha=$1; hdr=$0} /\)!:|BREAKING CHANGE:/ {bc=1} /^decision:[[:space:]]*ADR-[0-9]+/ {has_adr=1} /^===END===$/ {if(hdr && bc && !has_adr) print sha; hdr=""; sha=""; bc=0; has_adr=0}'

# feat/fix commits missing `Refs:` (evaluates full commit block without breaking on blank lines)
git log --pretty=tformat:"%H %s%n%B%n===END===" | awk '/^[0-9a-f]{40} / && !hdr {sha=$1; hdr=$0; track=($0 ~ / (feat|fix)\(/)} /^Refs:/ {has_refs=1} /^===END===$/ {if(hdr && track && !has_refs) print sha; hdr=""; sha=""; track=0; has_refs=0}'

# AI-assisted or autonomous commits (checks both commit body trailers and git notes)
git log --show-notes --pretty=tformat:"%H %s%n%B%n%N%n===END===" | awk '/^[0-9a-f]{40} / && !hdr {hdr=$0} /^(Author-mode|author-mode):[[:space:]]*(ai|pair|autonomous)/ {hit=1} /^===END===$/ {if(hdr && hit) print hdr; hdr=""; hit=0}'

# Adaptive commits (`adapt`)
git log --oneline --grep="^adapt("

# Commits requiring audit trail (`Audit: required`)
git log --show-notes --pretty=tformat:"%H %ai %s%n%B%n%N%n===END===" | awk '/^[0-9a-f]{40} / && !hdr {hdr=$0} /^Audit:[[:space:]]*required/ {hit=1} /^===END===$/ {if(hdr && hit) print hdr; hdr=""; hit=0}'

# Commits missing Author-mode (checks full commit + git notes)
git log --show-notes --pretty=tformat:"%H %s%n%B%n%N%n===END===" --reverse | awk '/^[0-9a-f]{40} / && !hdr {hdr=$0} /^(Author-mode|author-mode):/ {ok=1} /^===END===$/ {if(hdr && !ok) print hdr; hdr=""; ok=0}'
```
