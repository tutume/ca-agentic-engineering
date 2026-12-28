# SHAPE — Versions

This directory holds SHAPE as a product: specifications, templates and tools.

---

## Versions

| Version | Status | Main changes |
|---|---|---|
| [v0.2](spec/v0.2/) | **current** | Dual-Plane (`STORY-NNN.md` + `render_projections.py`), Playbook↔Charter integration, `adapt` type, `Author-mode: autonomous`, `/decisions/rfcs/closed/` |

> Previous versions are kept for quick reference. From the 4th version on, the oldest ones remain only as git tags.

---

## Layout per version

Each version contains:

```
spec/vN.N/
  ENGINEERING_PLAYBOOK.md   ← planning system
  DEVELOPMENT_CHARTER.md    ← commit convention
  SPEC.md                   ← formal grammar

templates/vN.N/
  gitmessage                ← commit template (rename to .gitmessage)
  .gitmessage               ← installed version
  pre-commit-config.yaml    ← hooks through the pre-commit framework

tools/vN.N/
  /git/hooks/               ← commit-msg, prepare-commit-msg, post-commit
  /git/scripts/             ← setup.sh, classify-retroactive.sh, report.sh, review-unknown.sh
  /scripts/                 ← render_projections.py
  /claude/commands/         ← /commit-interview, /commit-retroactive, /commit-report, /commit-changelog
  /claude/AGENTS.md         ← config per agent: Claude Code, Cursor, Copilot, OpenCode, Antigravity
  README.md                 ← quick start and usage reference
```

---

## Spec versions vs. tools/templates versions

> _origin: ADR-005_

**spec** and **tools/templates** have independent version cycles:

- A fix in a hook (`tools`) does not create a new `spec` version
- A conceptual change in the Playbook (`spec`) may need no change in the tools
- Each uses its own semver: today `spec/v0.2`, `tools/v1.0` and `templates/v1.0` (a future evolution of the tools would create, e.g., `tools/v1.1` without touching `spec/v0.2`)

---

## How to create a new version

```bash
# New spec version
cp -r framework/spec/v0.2 framework/spec/v0.3
# edit the documents in v0.3

# New tools version
cp -r framework/tools/v1.0 framework/tools/v1.1
# update scripts/hooks in v1.1
```

After creating a new spec version, update the table above and write an ADR documenting the main changes.
