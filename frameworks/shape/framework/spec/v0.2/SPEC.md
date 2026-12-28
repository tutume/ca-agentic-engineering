# SHAPE — Full Technical Specification

---

## 1. Commit grammar

```
commit       ::= header BLANK_LINE body? (BLANK_LINE trailers)?

header       ::= type "(" scope ")" breaking? ": " description

type         ::= "fix" | "feat" | "refactor" | "adapt"

scope        ::= domain "/" module
domain       ::= <defined per project — see Section 3>
module       ::= <defined per project — see Section 3>

breaking     ::= "!"

description  ::= <imperative, no trailing period; whole header at most 72 chars>

body         ::= <explains WHY, not what. Lines of at most 72 chars.>

trailers     ::= trailer+
trailer      ::= trailer-key ": " trailer-value NEWLINE
```

What the `commit-msg` hook requires:

- **Header** in the format above, with the module belonging to the configured domain. Above 72 characters the whole header only raises a warning.
- **`Author-mode`** always; **`Agent`** when the mode is `ai`, `pair` or `autonomous`.
- **Breaking change** (`!` in the header or a `BREAKING CHANGE:` footer): `BREAKING CHANGE:` and `decision: ADR-NNN`.
- **`Risk`**, when present, one of `low|medium|high|critical`; mandatory with `Financial-impact: yes`.
- **Without a scope file**, the domains `core api app infra docs ui data auth` and the modules `api worker db auth ci deploy network storage cli web schema config` apply.
- **Exemptions**: messages that git itself generates and the repository confirms — a merge in progress (or an amend of a merge), `Revert`/`Reapply` with `This reverts commit <sha>`, and `fixup!`/`squash!`/`amend!` of an existing commit. CI must reject `fixup!` and `squash!` before the merge.

---

## 2. Maintenance types

| Type | ISO 14764 | When to use |
|---|---|---|
| `fix` | Corrective | Something is broken and is being repaired |
| `feat` | Perfective | New capability or observable improvement |
| `adapt` | Adaptive | The environment changed; the system has to keep up |
| `refactor` | Preventive | Improves structure without changing behavior |

**Disambiguation rules:**

- Updating a dependency with a third-party breaking change → `adapt`
- Updating a dependency because of a CVE → `fix`
- Updating a dependency to use a new feature → `feat`
- Updating a dependency with no functional reason → `refactor`
- Rewriting a module to ease future maintenance → `refactor`
- Rewriting a module to support a new capability → `feat`

When a change mixes motivations, use the type of the **primary intent**
and describe the secondary one in the body.

---

## 3. Scope hierarchy

The scope is `domain/module`. Both levels are **mandatory**.

### Default scopes for generic projects

```
core/api        — HTTP endpoints and contracts
core/worker     — asynchronous processing, queues
core/db         — schema, migrations, queries
core/auth       — authentication and authorization
infra/ci        — CI/CD pipelines
infra/deploy    — deployment configuration
infra/network   — networks, load balancers, DNS
infra/storage   — storage, buckets, volumes
```

### Scopes for a financial system (example)

```
accounts/payable      — accounts payable
accounts/receivable   — accounts receivable
accounts/ledger       — general ledger, journal entries
reports/income        — income statement
reports/balance       — balance sheet
reports/cashflow      — cash flow
integrations/erp      — ERP integration
integrations/bank     — bank integration (Open Finance)
tax/invoice           — electronic invoicing
tax/filing            — accounting and tax filings
```

### Configuring project scopes

Valid scopes are defined in `.cape/commit-standards.conf` (fallback: `commit-standards.conf` at the repository root):

```ini
[standards]
  domains = accounts reports integrations tax infra core
  modules-accounts = payable receivable ledger
  modules-reports = income balance cashflow
  modules-integrations = erp bank
  modules-tax = invoice filing
  modules-infra = ci deploy network storage
  modules-core = api worker db auth
```

The `commit-msg` hook reads this file for dynamic validation.

---

## 4. Breaking changes

### Header notation

Add `!` before the colon:

```
feat(accounts/ledger)!: change the journal entry structure
```

### Breaking change trailers

Mandatory (the hook rejects the commit without them):

```
BREAKING CHANGE: <description of the impact and what breaks>
decision: ADR-NNN
```

Recommended (the hook warns when `Migration` and `Rollback` are missing):

```
Migration: <path to the script or migration instructions>
Rollback: <how to undo it if needed>
Affects: <modules impacted indirectly>
```

### Filtering breaking changes

```bash
git log --oneline -E --grep='^[a-z]+\([^)]+\)!:'
git log --oneline --grep="^BREAKING CHANGE" --show-notes
```

---

## 5. Complete trailers

### Authorship

| Trailer | Valid values | Mandatory |
|---|---|---|
| `Author-mode` | `human` `ai` `pair` `review` `autonomous` `unknown` | **Yes (the hook blocks)** |
| `Agent` | model name (e.g. `claude-sonnet-5-6`, `gemini-4`) | **Yes (blocking)** if `ai`, `pair` or `autonomous` |
| `Agent-task` | free description of what the agent did | Recommended if `ai`, `pair` or `autonomous` |
| `Agent-iterations` | integer | Recommended if `ai`, `pair` or `autonomous` |
| `Human-role` | description of the human role | Recommended if `ai` or `pair` (omit in `autonomous`) |

**Meaning of Author-mode:**

- `human` — a human wrote all the code; AI may have been consulted as a reference but generated no code
- `ai` — the agent generated all the code; the human only directed it by prompt and reviewed
- `pair` — real collaboration: human and agent alternated or worked together
- `review` — a human wrote; AI reviewed and suggested; the human decided what to apply
- `autonomous` — fully agentic execution under Human-on-the-Loop governance (no direct human intervention in the commit)
- `unknown` — for retroactive application when it is not known

### Effort

| Trailer | Format | Notes |
|---|---|---|
| `Human-effort` | `2h 30m`, `45m` or `1h` | Total human time on the commit |
| `Agent-effort` | `15m` | Agent generation/execution time |
| `Human-review` | `20m` | Sub-field: how much of Human-effort was review of AI code |

For `human` commits: `Human-effort` is the total time.
For `ai` commits: `Human-effort` is prompting plus review. `Agent-effort` is generation.
For `pair` commits: both are filled, split by responsibility.
For `autonomous` commits: `Human-effort` is omitted (or `0m`); `Agent-effort` records the execution time when available.

**On retroactive effort:** for old commits, use estimates marked
as such. Omitting is more honest than inventing:

```
Human-effort: ~4h
Human-effort-confidence: estimated
```

### Impact and risk

| Trailer | Valid values | When to use |
|---|---|---|
| `Risk` | `low` `medium` `high` `critical` | **Blocking if invalid** or with `Financial-impact: yes`; recommended (hook warning) for `fix` and `feat` |
| `Financial-impact` | `yes` `no` | Changes financial calculations or rules |
| `Audit` | `required` `no` | The change needs an audit trail |
| `Compliance` | `BACEN` `LGPD` `PCI-DSS` `SOX` `HIPAA` (list) | Related regulatory requirement |
| `Affects` | comma-separated list of scopes | Modules impacted indirectly |
| `Perf` | e.g. `query 800ms→40ms` | Changes with a measurable performance impact |

### Traceability

| Trailer | Format | Notes |
|---|---|---|
| `Refs` | `STORY-NNN` or `#123` (or a list) | Related stories or issues |
| `Closes` | `#123` | Issue resolved by this commit |
| `decision` | `ADR-NNN` | Mandatory when the header has `!` (links the Type 1 ADR) |
| `Tested-by` | environments, e.g. `staging uat` | Where it was validated |
| `Reviewed-by` | name or email | Human reviewer |
| `Migration` | script path | Required migration script |
| `Rollback` | instruction | How to undo |
| `Co-authored-by` | `Name <email>` | Git standard for human co-authors |

---

## 6. Complete examples

### Simple fix, human author

```
fix(accounts/receivable): correct rounding in compound interest

The database driver was truncating the value at the 4th decimal place,
which built up a discrepancy on charges with terms over 90 days.
The correct rule is half-even (banker's rounding), not truncation.

Author-mode: human
Human-effort: 6h 30m
Risk: high
Financial-impact: yes
Audit: required
Compliance: BACEN
Tested-by: staging uat
Reviewed-by: maria@example.com
Refs: #891
```

### Feature generated by an AI agent

```
feat(reports/income): add Excel export in IFRS format

Author-mode: ai
Agent: claude-sonnet-5-6
Agent-task: full implementation of the Excel exporter with IFRS styles
Agent-iterations: 4
Human-role: format spec + review + row title adjustments
Human-effort: 45m
Human-review: 30m
Agent-effort: 12m
Risk: low
Financial-impact: no
Tested-by: local
Refs: #934
```

### Breaking change in pair programming

```
feat(accounts/ledger)!: move the chart of accounts to multiple levels

The previous chart of accounts was limited to 3 levels. The new structure
supports up to 8 levels with a hierarchical code. Required by enterprise
customers with complex accounting structures.

Author-mode: pair
Agent: claude-sonnet-5-6
Agent-task: data model and migration implementation
Human-role: hierarchy architecture + validation of accounting rules
Human-effort: 3h
Agent-effort: 25m
Agent-iterations: 6
BREAKING CHANGE: field `code` (int) replaced by `hierarchical_code` (varchar 40).
 Format: "1.2.3.4", with each level separated by a dot.
decision: ADR-012
Migration: scripts/migrations/2026-06-28-multilevel-chart-of-accounts.sql
Rollback: scripts/rollback/2026-06-28-multilevel-chart-of-accounts.sql
Affects: reports/income, reports/balance, integrations/erp
Risk: critical
Financial-impact: yes
Audit: required
Compliance: BACEN
Reviewed-by: reviewer1@example.com reviewer2@example.com
Tested-by: staging
Refs: #756 #892
```

### Pure preventive refactor

```
refactor(core/db): extract a repository layer from the billing module

Data access logic was mixed with business rules, which made it
impossible to test the rules without a database. No observable
behavior change.

Author-mode: pair
Agent: claude-sonnet-5-6
Agent-task: mechanical extraction and interface creation
Human-role: architecture decision and interface names
Human-effort: 1h 30m
Agent-effort: 18m
Risk: medium
Financial-impact: no
Audit: no
Tested-by: unit-tests
```

---

## 7. Git notes — usage and queries

### Adding a note to an existing commit

```bash
git notes add -m "type: fix
scope: accounts/receivable
author-mode: human
classified: manual" <sha>

# force overwrite
git notes add -f -m "..." <sha>
```

### Reading notes

```bash
git log --show-notes
git notes show <sha>
git log --pretty=format:"%H %s%n%N" --show-notes
```

### Syncing notes with the remote

```bash
# push (quotes are mandatory in zsh)
git push origin 'refs/notes/*'

# pull
git fetch origin 'refs/notes/*:refs/notes/*'
```

### Filtering by a note field

```bash
# commits classified as fix
git log --show-notes --pretty=tformat:"%H %s%n%B%n%N%n===END===" \
  | awk '/^[0-9a-f]{40} / && !hdr {hdr=$0} /^type:[[:space:]]*fix/ {hit=1} /^===END===$/ {if(hdr && hit) print hdr; hdr=""; hit=0}'

# commits with financial impact
git log --show-notes --pretty=tformat:"%H %s%n%B%n%N%n===END===" \
  | awk '/^[0-9a-f]{40} / && !hdr {hdr=$0} /^(Financial-impact|financial-impact):[[:space:]]*yes/ {hit=1} /^===END===$/ {if(hdr && hit) print hdr; hdr=""; hit=0}'
```

---

## 8. Global git configuration

```bash
# commit template
git config --global commit.template ~/.gitmessage

# or per repository
git config commit.template .gitmessage

# show notes in the log by default (quotes are mandatory in zsh)
git config --global notes.displayRef 'refs/notes/*'
```

---

## 9. Useful aliases

Add them to `.gitconfig` or with `git config --global alias.<name> "<cmd>"`:

```ini
[alias]
  # by type (they filter the subject: --grep alone would also match body lines)
  log-fix      = "!f() { git log -E --grep='^fix[(!:]' --pretty=tformat:'%h %s' \"$@\" | grep -E '^[0-9a-f]+ fix[(!:]' || true; }; f"
  log-feat     = "!f() { git log -E --grep='^feat[(!:]' --pretty=tformat:'%h %s' \"$@\" | grep -E '^[0-9a-f]+ feat[(!:]' || true; }; f"
  log-refactor = "!f() { git log -E --grep='^refactor[(!:]' --pretty=tformat:'%h %s' \"$@\" | grep -E '^[0-9a-f]+ refactor[(!:]' || true; }; f"
  log-adapt    = "!f() { git log -E --grep='^adapt[(!:]' --pretty=tformat:'%h %s' \"$@\" | grep -E '^[0-9a-f]+ adapt[(!:]' || true; }; f"

  # breaking changes (only headers with )!:)
  log-breaking = log --oneline -E '--grep=^[a-z]+\\([^)]+\\)!:'

  # by scope (domain)
  log-infra    = log --oneline --grep=(infra
  log-accounts = log --oneline --grep=(accounts
  log-core     = log --oneline --grep=(core

  # AI-authored (trailers + git notes)
  log-ai       = "!f() { git log --show-notes --pretty=tformat:'%H %s%n%B%n%N%n===END===' \"$@\" | awk '/^[0-9a-f]{40} / && !hdr {hdr=$0} /^(Author-mode|author-mode):[[:space:]]*(ai|pair|autonomous)/ {hit=1} /^===END===$/ {if(hdr && hit) print hdr; hdr=\"\"; hit=0}'; }; f"

  # with recorded effort (trailers + git notes)
  log-effort   = "!f() { git log --show-notes --pretty=tformat:'%H %ai %s%n%B%n%N%n===END===' \"$@\" | awk '/^[0-9a-f]{40} / && !hdr {hdr=$0} /^(Human-effort|human-effort):/ {hit=1} /^===END===$/ {if(hdr && hit) print hdr; hdr=\"\"; hit=0}'; }; f"

  # last commit with notes
  last-notes   = log -1 --show-notes

  # quick count by type
  type-count   = "!for t in fix feat refactor adapt; do count=$(git log-$t | wc -l | tr -d ' '); echo \"$t: $count\"; done"
```

---

## 10. Integration with gtm (git-time-metric)

gtm tracks time automatically by watching saves in the editor
and attaches it to the next commit. Good for capturing investigation plus implementation.

```bash
# install (macOS through git-time-metric's official tap)
brew tap git-time-metric/gtm
brew install gtm
# or download the binary: https://github.com/git-time-metric/gtm/releases

# initialize in the repo
gtm init

# current session status
gtm status

# report per commit
gtm report

# report for the last N commits
gtm report -n 10

# summary aggregated by commit / timeline
gtm report -format summary -n 20
```

gtm adds automatic notes in the `gtm-data` format, which coexist
with this system's classification notes.

---

## 11. Integration with watson (manual tracking)

Use watson when you want to separate work phases explicitly:

```bash
# install
brew install watson        # macOS
pip install td-watson      # or with pip

# start tracking
watson start fix/accounts-receivable +investigation

# switch phase
watson stop
watson start fix/accounts-receivable +implementation

# stop and view
watson stop
watson log

# export project time
watson report --project fix/accounts-receivable
```

When committing, use the time reported by watson in the
`Human-effort` trailer and its subdivisions.
