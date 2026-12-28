---
name: ca-bootstrap
description: Entry-point orchestrator to activate, update, and evolve CAAE — Context-Aware Agentic Engineering (CAFE, SHAPE, CAPE, Concretizations, CASE) in any new or existing project. Trigger when the user wants to bootstrap, adopt, initialize, update/sync CAAE skills or plugins, or advance a project along the Fluid (Safe Evolving Vibe Coding / Citizen Dev) or Agentic Engineering (M0-M3) transformation ladder.
---

# CA Bootstrap — CAAE Activator

Activates the **Context-Aware Agentic Engineering (CAAE)** (`references/ECOSYSTEM.md`) in a target repository without polluting it: writes **only** the minimal artifacts required by the project's current stage into the repo, keeping all heavy protocols inside modular skills.

## 1. Detect or Ask Entry Mode

> **Interactive prompts:** Whenever you need the user to pick from discrete options (entry mode, action on an existing `.cape/manifest.yaml`, or `C13_ui_surface`), **call the host's interactive multiple-choice tool** (`ask_question` in Antigravity, `AskUserQuestion` in Claude Code) with the recommended option first prefixed by `(Recommended)`, instead of printing a plain-text numbered list. Fall back to plain text only if the host provides no interactive question tool.

Inspect the target repository first (`ls`, `.cape/manifest.yaml`, existing code/git history):

- **Existing `.cape/manifest.yaml` present** → report current `lifecycle_stage` (`fluid | hardening | production`) and `agentic_maturity` (`citizen | M0..M3`), then ask via the interactive question tool:
  - *Zone transition* (`harden`, `promote`, `graduate`, `relax`, `demote` → delegate to skill `cafe-orchestrator`),
  - *Drift & maturity check* (`M0 -> M3` → delegate to skill `cape-evaluator`), or
  - *Update installed CAAE skills/plugin* (see Section 3).
- **Explicit update/sync request** → jump directly to **Section 3 (Update / Sync Installed CAAE)**.
- **Empty / greenfield repo or explicit prototype/citizen ask** → recommend **Fluid Mode (`CAFE` — Safe Evolving Vibe Coding)** and confirm via the interactive question tool.
- **Existing codebase without `.cape/manifest.yaml`** → recommend **Governed Engineering (`CAPE` `M0–M3`)** / Brownfield Diagnostic and confirm via the interactive question tool.

If ambiguous, ask **one** focused multiple-choice question via the interactive question tool:
- **Fluid Mode (`CAFE`)** — fast sandboxed prototyping / Citizen Dev (zero upfront ceremony).
- **Governed Engineering (`CAPE` `M0–M3`)** — context audit, guardrails, tooling concretization, and `SHAPE` provenance.

## 2. Activation Procedures

> **Missing companion skill check:** Before delegating to a companion skill (`cafe-orchestrator`, `cape-evaluator`, `ca-concretizer`, `shape-ops`, or `case-surface`), verify that it is installed in the active agent's skill directory. If a needed skill is missing, stop and offer the exact installation command (`npx skills add tutume/ca-agentic-engineering --skill <name>` or the SHA-256 bundle in `https://tutume.github.io/ca-agentic-engineering/llms.txt`) and ask for explicit human confirmation (`CAPE-G-05` / `CAPE-G-08`) before proceeding — never silently skip the step or auto-install without consent.

### Path A — Fluid Mode (`CAFE` · `lifecycle_stage: fluid`)
Write **only** what `fluid` requires:
1. Create `.cape/manifest.yaml`, validating against `references/cape-manifest.schema.json`. Start from this, use today's date, set `agentic_maturity: "M1"` for engineers and `C13_ui_surface` to `"analytical"`, `"glanceable"` or `"none"`:
   ```yaml
   cape_version: "2026.7"
   generated: "YYYY-MM-DD"
   lifecycle_stage: "fluid"
   agentic_maturity: "citizen"
   state:
     C1_network_production_thirdparty: false
     C2_unsupervised: false
     C3_distributed_retries: false
     C4_exposes_api: false
     C5_complex_domain: false
     C6_cloud_native: false
     C7_controlled_release: false
     C8_high_rollback_decision: false
     C9_ai_edits_repo: true
     C10_criterion_owner: null
     C11_supplychain_regulated_or_ai_components: false
     C12_scale_tier: "S0"
     C13_ui_surface: "none"
   tier2_active: []
   guardrails_capeai: [all]
   instruction_targets:
     - AGENTS.md
   ```
2. Write a concise `AGENTS.md` (< 3 KB): the region between `cape:begin` and `cape:end` of `references/AGENTS.cape-block.md`, unchanged, then the `fluid` zone rules below it (only Readability + Fail Fast are enforced in this zone; no `.env*`/real secrets).
3. If `C13_ui_surface != "none"`, invoke skill `case-surface` to provision `case.tokens.json` (OKLCH defaults with checked WCAG 2.2 contrast) in the project's existing styles/tokens folder or `.cape/tokens/case.tokens.json` (keeping the repo root clean).
4. Keep all CAAE control-plane state consolidated under `.cape/` (`.cape/manifest.yaml`, `.cape/fluid-context.md` for CAFE working memory). If legacy `.cafe/` files (`.cafe/state.json`, `.cafe/context.md`) or root `./commit-standards.conf` exist, ask via the interactive question tool (`CAPE-G-05`) to migrate them into `.cape/` and delete the obsolete root paths. Stop and let the user build freely. Do **not** scaffold `STORIES.md`, CI workflows, or heavy pre-commit hooks yet.

### Path B — Governed Engineering / Graduation (`CAPE` · `M0 → M3`)
Orchestrate the modular skills in order, pausing for confirmation before writing repository files:
1. **Evaluate Context (`cape-evaluator`):** Resolve `C1–C13` (including `C12` scale `S0/S1/S2` and `C13` UI profile), write `.cape/manifest.yaml` + `AGENTS.md` stable & conditional layers.
2. **Wire Enforcement (`ca-concretizer`):** Turn active findings/principles into `Taskfile.yml`, local hooks, or CI steps (checking `.cape/providers.yaml` first for enterprise commercial overrides, otherwise using OSI-FOSS defaults). At `S1`, wire a repo map; at `S2`, wire a semantic dependency graph (`graphify`).
3. **Activate Process & Provenance (`shape-ops`):** Initialize atomic Intent Specs (`docs/stories/` or `stories/`) + `.cape/commit-standards.conf` + the `SHAPE` `commit-msg` hook (`feat | fix | adapt | refactor`, supporting `Author-mode: autonomous` at `M2/M3`).
4. **Activate Surface Ergonomics (`case-surface`, only when `C13 != "none"`):** Provision `case.tokens.json` (in the project's token/styles dir or `.cape/tokens/case.tokens.json`) and wire `case_lint.py` into `Taskfile.yml`.

## 3. Update / Sync Installed CAAE

When the user asks to update CAAE skills or plugins:
1. **Detect install target(s):** check `~/.gemini/config/plugins/caae/` (Antigravity global), `.agents/` (Antigravity project), `~/.claude/` (Claude Code global), `.claude/` (Claude Code project), or `npx skills list`. If multiple targets exist, ask via the interactive question tool which target(s) to update.
2. **Check latest release:** fetch `https://tutume.github.io/ca-agentic-engineering/skills/index.json` (and `https://tutume.github.io/ca-agentic-engineering/llms.txt` if needed) and compare `version` / `.sha256` against the local install. If already up to date, report that and stop.
3. **Confirm & apply (with surgical orphan cleanup):** confirm via the interactive question tool before overwriting:
   - **`npx skills`:** run `npx skills update`.
   - **Tarball plugin (`caae-plugin-antigravity.tar.gz`, `caae-plugin-claude-code.tar.gz`, or `caae-skills.tar.gz`):** follow the exact `llms.txt` **Install & Clean Update** procedure from `https://tutume.github.io/ca-agentic-engineering/llms.txt` — verify `.sha256`, atomically replace `~/.gemini/config/plugins/caae/` on Antigravity global (never extracting into `~/.gemini/config/skills/`), and in shared folders (`.claude/`, `.agents/`) purge every path listed in the previous `.caae-installed-files.txt` plus the 6 CAAE skill directories before copying the new files and writing the updated `.caae-installed-files.txt` (removing retired CAAE files while preserving all third-party user skills/settings).
4. **Post-update:** tell the user to reload/restart the agent session if a global plugin was updated, and offer to run a drift check (`cape-evaluator`) if `.cape/manifest.yaml` (or legacy `.cafe/` / root `commit-standards.conf`) exists.

## Verification

- `.cape/manifest.yaml` matches `references/cape-manifest.schema.json`, and the `AGENTS.md` block keeps its `cape:begin` / `cape:end` markers.

Self-check of this skill's own files, from its folder or the one above (it changes nothing in the skill):

```bash
cd ca-bootstrap 2>/dev/null || true
python3 -B -c 'import json, pathlib; read = lambda n: pathlib.Path("references", n).read_text(encoding="utf-8"); json.loads(read("cape-manifest.schema.json")); block = read("AGENTS.cape-block.md"); assert block.count("cape:begin") == block.count("cape:end") > 0, "unbalanced markers"'
```
