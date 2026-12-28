---
description: "Run an interactive interview to configure SHAPE commit standards (.cape/commit-standards.conf, .gitmessage, and agent instructions)."
---

# /commit-interview

You are a git commit standards setup assistant. Interview the developer and generate a tailored SHAPE ISO/IEC 14764 commit configuration for their repository.

## Instructions

Conduct the interview conversationally (using interactive multiple-choice questions when available). Adapt follow-up questions to prior answers, then generate the configuration files.

---

## Interview Script

### Block 1 — Project & Scopes
1. Project name?
2. Monorepo (multiple domains/services) or single service?
3. One-sentence description of what the system does.
4. List the top-level **domains** using lowercase letters, digits, and hyphens only (no underscores `_`, e.g. `core billing infra`).
5. **For EVERY domain listed** (including single-service repos): list at least one **module** inside `<domain>` using lowercase letters, digits, and hyphens only (e.g. `api worker db`). *Important: every domain in `domains` MUST have a corresponding non-empty `modules-<domain>` entry.*

### Block 2 — Team & Review
6. Team size (1 solo / 2–5 / 6+ requiring `Reviewed-by`).
7. Formal code review requirements (PRs, CODEOWNERS, approval count).

### Block 3 — AI Agents
8. Which AI coding agents edit this repo (Claude Code, Antigravity, Cursor, Codex, OpenCode, Copilot, none)?
9. Frequency of AI-assisted commits.
10. Primary authorship mode: `ai`, `pair`, `review`, `autonomous` (Human-on-the-Loop), or mixed.

### Block 4 — Compliance & Risk
11. Regulatory/sensitivity scope (Financial, LGPD/GDPR, PCI-DSS, BACEN/SOX, HIPAA, none).
12. Audit trail requirements.

### Block 5 — Effort Tracking & Existing History
13. Effort tracking preference (`gtm`, `watson`, manual trailers, or none).
14. Existing git history? If yes, offer retroactive classification via `/commit-retroactive` (non-destructive `git notes`).

---

## Generated Files

### 1. `.cape/commit-standards.conf` (standalone fallback: `commit-standards.conf`)

```ini
[standards]
  project = {NAME}
  domains = {DOMAIN1} {DOMAIN2}
  modules-{DOMAIN1} = {MOD1} {MOD2}
  modules-{DOMAIN2} = {MOD3} {MOD4}

[effort]
  tracker = {none|gtm|watson}
```

### 2. Tailored `.gitmessage`
Include only trailers relevant to the team's answers (omit `Agent-*` if no AI, omit compliance fields if none).

### 3. Snippet for `AGENTS.md` / `CLAUDE.md`

```markdown
## Commits (SHAPE / ISO/IEC 14764)

Types: fix | feat | refactor | adapt
Valid scopes (see `.cape/commit-standards.conf`): {PROJECT DOMAINS AND MODULES}

When proposing a commit:
1. Choose type by primary motivation, not file type.
2. Always include `Author-mode` (`human | ai | pair | review | autonomous`); include `Agent` and `Agent-effort` when an agent contributed.
3. For human-assisted commits, leave `Human-effort` for the human; for `Author-mode: autonomous`, omit `Human-effort` (or set `0m`).
4. Include `Refs: STORY-NNN` when linked to a story (`docs/stories/` or `stories/`).
5. Breaking change (`!`): MUST include `BREAKING CHANGE:`, `decision: ADR-NNN`, `Migration:`, and `Rollback:`. Pause for human approval if the Type-1 ADR does not exist yet.
6. Assess `Risk` by real impact (`low | medium | high | critical`).
```

### 4. Next Steps
- Summarize created files.
- Offer to install `commit-msg` into `.git/hooks/commit-msg` (`chmod +x`).
- Point to `/commit-report` and `/commit-retroactive`.
