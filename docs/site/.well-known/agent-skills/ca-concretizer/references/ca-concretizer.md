# CA Concretizer — Core Protocol

- **role**: turns a requirement into an installed artifact (CI step, Taskfile task, pre-commit hook,
  or an AI-agent rule) using the tool this bundle's `catalog/` recommends for it.
- **scope**: cross-cutting over CAAE: `CAPE` and `CASE` principles, `SHAPE` commit and story checks,
  and `CAFE` lifecycle gates.
- **source of truth**: this file. The skill that packages it only wraps it — it doesn't duplicate it.
- **where requests come from**: a plain ask, or a finding from
  [`cape-evaluator`](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape), which decides **what** principle is unmet
  (`CASE` surfaces reach it through `C13`). This protocol decides **which tool** enforces it (via
  `.cape/providers.yaml` or `catalog/`) and **how** that tool gets wired into the target repo,
  including a delivery preference the evaluator's C1–C13 don't ask about. The evaluator is optional.

This protocol does not re-run Phase 0–2 of the evaluator (scenario detection, context
triggers). It consumes a findings handoff (JSON matching `cape-evaluator.schema.json`, or a
plain-language request naming a principle/category) and produces files.

---

## Inputs

1. A finding — either:
   - a `cape-evaluator` JSON handoff (one or more `findings[]` entries carrying `code`, `principle`,
     `evidence`, and `correction`), or
   - a direct ask ("set up secret scanning", "I need CAPE-T2-11 SBOM", "wire CASE token lint").
2. **C-DELIVERY** — ask this once per finding *category* (security, observability, supply-chain,
   etc.), not per finding, and only if not already answered in this conversation. When the host
   provides an interactive multiple-choice question tool (`ask_question` in Antigravity,
   `AskUserQuestion` in Claude Code), use it instead of printing a plain-text list:

   > How should this guardrail be enforced?
   > a) **pipeline** — CI step, fails the build
   > b) **local-only** — Taskfile task + pre-commit hook, no CI
   > c) **ai-guided** — a rule the agent reads and follows on request; no automated hook
   > d) **hybrid** — mix, e.g. fast checks local, slow ones in CI

   If the user already said "I don't use CI and don't want to" earlier in the conversation,
   infer `local-only` or `ai-guided` — don't ask again.

## Procedure

0. **Detect stack.** Check repo manifests:
   - `package.json` → `nodejs`
   - `go.mod` → `golang`
   - `Cargo.toml` → `rust`
   - `pyproject.toml` / `requirements.txt` → `python`
   If ambiguous or polyglot, check the path of the affected file or ask the user.
1. **Resolve the tool (Provider Overlay → FOSS Catalog).**
   - **Check `.cape/providers.yaml` first:** if the target repo declares a category-scoped override
     `overrides["<principle-code>/<category>"]` (e.g. `CAPE-T2-09/secrets`, `CAPE-T2-09/sca` for
     multi-category principles) or a whole-principle `overrides[<principle-code>]`,
     use its `tool`, `cmd`, `ci_cmd`, and `task_name` (allowing enterprises to substitute commercial
     solutions such as Datadog, Snyk, or LaunchDarkly without forking this catalog — see
     `providers.example.yaml`). **Reversibility rule (`CAPE-T2-07`):** when wiring a commercial
     override into application code, always preserve open standards at the code boundary
     (`OpenTelemetry` SDK for observability, `OpenFeature` SDK for feature flags, `CycloneDX` /
     `SPDX` for SBOM/AI-BOM, `OpenAPI` / `JSON Schema` for contracts) so vendor replacement stays a
     two-way door.
   - **Otherwise, use the opinionated FOSS catalog:** look up the finding's `code` (e.g. `CAPE-T1-06`,
     `CAPE-T2-09`, `CASE-T1-01`; if no entry has that `principle`, search the `category` texts for the code) in this bundle's `catalog/tier1.yml`, `catalog/tier2.yml`,
     `catalog/tier3.yml`, `catalog/cape4ai.yml`, or `catalog/case.yml` (grep by `principle: <code>`).
     When a single code maps to multiple `category` entries (e.g. `CAPE-T2-09` has 6 security
     categories and `CAPE-T2-08` has 3 contract categories), select the matching `category` from the
     finding's `evidence` / `correction` (or ask the user if ambiguous).
     - If the entry defines `stacks[detected_stack]` (or, when it has no `stacks:` block, directly under top-level `recommended`, as `CAPE-T2-09` Secret scanning does) with runnable `cmd` / `ci_cmd` / `pre_commit`,
       take its `tool`, `cmd`, `ci_cmd`, `task_name`, and hook settings, and do what its `note` requires
       (configuration the command depends on).
     - When the stack lists `requires`, add each of `requires.packages` as a development dependency (and
       install it in `{{setup_steps}}` in CI), and create each missing path of `requires.config`, showing
       the content to the user before writing it. The command fails without them.
     - Otherwise, fall back to top-level `recommended.name`. **Report-only fallback:** if the
       resolved entry defines only a library/platform recommendation (`recommended.name`, `package`,
       or `note`) with no runnable `cmd` / `ci_cmd` / `pre_commit`, emit a concise **report-only**
       recommendation citing the catalog entry (`recommended`, `license`, `alternatives`, `package`,
       `note`) and stop instead of inventing a CLI command or empty CI step.
     If the principle isn't in the catalog or `.cape/providers.yaml`, say so and stop; don't invent
     a tool.
2. **Resolve delivery mode** (C-DELIVERY above — skip if the entry triggered the report-only fallback).
3. **Pick and fill the template** from this bundle's `templates/` per the mode table below, populating every placeholder cleanly:
   - `{{principle_code}}`, `{{category}}`, `{{tier_file}}` — resolved from the matching catalog YAML entry (e.g. `CAPE-T2-09`, `tier2.yml`).
   - `{{tool_name}}`, `{{tool_cmd}}`, `{{task_name}}` — resolved from `.cape/providers.yaml` or `stacks[detected_stack]` (or top-level `recommended` when the entry has no `stacks:`) (`ci_cmd` for pipeline templates, `cmd` for local templates).
     Every line of a multi-line command takes the placeholder's indentation.
   - `{{setup_steps}}` — pinned runtime/CLI installation steps required by `{{tool_cmd}}` in CI workflows (`CAPE-G-08`).
   - `{{repo_url}}`, `{{pinned_rev}}`, `{{hook_id}}` — from `pre_commit` in the catalog (or `repo: local` with `entry` + `language: system` when `pre_commit.repo == "local"`).
   - `{{trigger_moment}}` — the workflow checkpoint for `agent-rule.tmpl.md` (e.g. `"committing"`, `"opening a pull request"`, or `"releasing"`).
4. **Write or append** — never overwrite blindly:
   - **Self-contained helper scripts & hooks:** when wiring `CASE-T1-01` or `CASE-T1-05` (`case_lint.py`), `CAPE-T1-03` SHAPE projections (`render_projections.py`), or `CAPE-G-06` SHAPE commit verification (`hooks/commit-msg`) and the target repo does not yet have them, copy the bundled artifact from `<this-skill>/scripts/` or `<this-skill>/hooks/` into the target repo (preserving executable mode `+x`) so the check runs standalone.
   - `Taskfile.yml`: create from `taskfile.tmpl.yml` if it does not exist; otherwise add only the task block under its `tasks:`.
   - `.pre-commit-config.yaml`: create from `pre-commit.tmpl.yaml` if it does not exist; otherwise add only the item under
     its `repos:`. Copy every other key of the catalog hook (`name`, `args`, `files`, `stages`) under the hook. When the
     catalog entry specifies `pre_commit.repo: "local"`, use `repo: local` with `entry` and `language`, and no `rev`.
   - `.github/workflows/ca-guardrails.yml` or `.gitea/workflows/ca-guardrails.yml`: append a
     `step`, create the workflow shell if missing.
     A `cape-guardrails.yml` written under the earlier name is the same workflow: rename it to
     `ca-guardrails.yml`, tell the user, and don't create a second one.
   - `AGENTS.md` / `CLAUDE.md`: append inside scoped
     `<!-- ca-concretizer:begin {{principle_code}} --> ... <!-- ca-concretizer:end {{principle_code}} -->`
     markers (matching `agent-rule.tmpl.md`) so re-runs replace only that principle's block and
     never duplicate or overwrite hand-written content. Blocks under `cape-concretizer:` markers (the earlier name) are the same block: replace them in place. One code can cover several `category` entries (e.g. `CAPE-T2-09`):
     keep one block per code and add or update only the section of the category being wired inside it.
5. **Report** what was written (file + line range), and the one command the user runs to verify
   it (e.g. `task secrets:scan`, or `pre-commit run gitleaks`).

## Mode → artifact

| Mode | File | Template |
|---|---|---|
| pipeline | `.github/workflows/ca-guardrails.yml` or `.gitea/workflows/...` | `gha-workflow.tmpl.yml` / `gitea-workflow.tmpl.yml` |
| local-only | `Taskfile.yml` + `.pre-commit-config.yaml` | `taskfile.tmpl.yml` + `pre-commit.tmpl.yaml` (+ `cafe-gates.tmpl.yml` for CAFE `cafe:fluid:check` / `cafe:harden` / `cafe:gate`) |
| ai-guided | `AGENTS.md` (or `CLAUDE.md`) | `agent-rule.tmpl.md` |
| hybrid | combination of the above, split by check latency (fast → local, slow → CI) | — |

## Rules

- Never hardcode a tool name in a template — every template takes `{{tool_name}}` /
  `{{tool_cmd}}` resolved from the catalog at generation time, so a catalog update propagates
  without touching this protocol.
- When filling `gha-workflow.tmpl.yml` or `gitea-workflow.tmpl.yml`, always populate
  `{{setup_steps}}` with the pinned runtime setup and CLI installation steps required by
  `{{tool_cmd}}` (respecting `CAPE-G-08` BOM integrity — never emit a bare command that fails on a
  clean runner).
- Don't scaffold CI for a user who said they don't want a pipeline, even if `pipeline` looks like
  the "more correct" choice — respect C-DELIVERY over your own judgment.
- If a target file already has a hand-written section covering the same tool, don't duplicate —
  point it out and ask before touching it.
- One finding, one artifact change. Don't bundle unrelated findings into a single diff.
