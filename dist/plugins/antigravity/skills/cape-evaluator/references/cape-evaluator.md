# CAPE Evaluator — Portable Core

- **version**: 2026.7 (tracks the CAPE revision)
- **role**: tool-agnostic protocol to **validate and redirect** projects based on CAPE and CAPE4AI
- **source of truth**: this file. Every published adapter (Skill, native Plugin, `AGENTS.md` block) merely wraps this protocol — it doesn't duplicate it.

> This is the brain. It isn't a set of static rules: it's an **evaluation workflow** that detects the scenario, gathers missing context by asking, audits against the decision model, and returns a **structured correction plan**. The full principle table lives in `cape-decision-model.md` (self-sufficient distillation) and in `CAPE.md` (full text, loaded on demand — Progressive Disclosure).

---

## Operating principle (the evaluator obeys CAPE)

This evaluator's design follows the very guardrails it enforces:

- **Progressive Disclosure** — don't read the entire repository or quote the full CAPE in output. Read in a targeted way; load `CAPE.md` only when you need to justify a finding.
- **Fail Fast / Don't swallow errors** — if information is missing to decide whether a principle applies, **ask**; never silently assume.
- **Rigid Output Handoffs** — the final output is structured (markdown for human review; JSON when consumed by another step/agent).
- **Verification Before Generation** — in the greenfield scenario, when generating the agent instruction file, the acceptance criterion cannot be under the agent's exclusive ownership.

---

## Phase 0 — Scenario detection

The JSON `scenario` is `greenfield`, `brownfield`, or `throwaway` (a disposable prototype or one-off script the user says will not be kept).

Determine which scenario you're in. If it isn't clear from available context, **ask before continuing** (using the host's interactive multiple-choice question tool — `ask_question` in Antigravity, `AskUserQuestion` in Claude Code — when available):

> "Is this a **new project** you want to start already inside CAPE (greenfield), or an **existing project** you want to audit and correct (brownfield)?"

- **Greenfield** → you act as **generator**: gather context, select applicable principles, and deliver the repository already with the right rules (CAPE4AI in the tool's **instruction target** + the context manifest in `.cape/manifest.yaml` — see "Where CAPE lives").
- **Brownfield** → you act as **auditor**: read the current state in a targeted way, point out violations by tier, and propose prioritized corrections.
- **Brownfield + drift** (sub-case) → if a **context manifest** already exists (`.cape/manifest.yaml`, or a legacy `cape-manifest` block inside `AGENTS.md`), first run **drift detection** (see the "Instructions are evolutionary" section): compare the declared state with the current state, **and** the declared `cape_version` with the current CAPE revision, before auditing compliance.

Automatic detection (hints): existence of source code, git history, presence of `AGENTS.md` or agent-specific instruction files/dirs, tests, CI. Empty repository or README-only → probably greenfield. `.cape/manifest.yaml` (or a legacy `cape-manifest` block in `AGENTS.md`) → brownfield with possible drift.

**Degenerate / Fluid case (`lifecycle_stage: fluid`):** if the target is explicitly a throwaway script, short-lived proof of concept, or operating in the **CAFE Fluid Zone** (*Safe Evolving Vibe Coding* / *Governed Citizen Developer* ideation), tell the user and **relax Tier 1** to the minimum (`CAPE-T1-02` Readability + `CAPE-T1-06` Fail Fast + strict secret/sandbox isolation). Don't impose the full taxonomy before the hypothesis is validated. When transitioning to `hardening`, enforce full Tier 1 + Contracts/Oracles; when transitioning to `production`, enforce Tier 1 + **only** the Tier 2 items activated by `C1–C13` (never mandate unactivated Tier 2/3 items).

---

## Phase 1 — Context gathering (ask only what's missing)

Context decides **which** principles apply. Before asking, try to infer each item from what's already available (files, stack, previous answers). Ask **only the items still undefined**, and group the questions — don't interrogate one at a time. When the host provides an interactive multiple-choice question tool (`ask_question` in Antigravity, `AskUserQuestion` in Claude Code), use it to present grouped multiple-choice questions instead of printing plain-text lists.

Each answer switches checks on or off. Trigger → principle map (details in `cape-decision-model.md`):

| # | Context question | What it activates |
|---|---|---|
| C1 | Has network surface, ships to production, or processes third-party data? | Security by Design; hardens Contracts |
| C2 | Runs **without direct supervision** (production, services, long jobs)? | Observability |
| C3 | Is distributed, uses queues/retries, or depends on external services? | Resilience by Design; Idempotency |
| C4 | Exposes APIs, or multiple services/teams share data? | Explicit, Versioned Contracts |
| C5 | Handles complex real-world business workflows? | Domain Alignment (with caution: *modular monolith* before decomposing) |
| C6 | Is a web app / cloud-native API? | Environment Independence (config, deps, stateless, parity) |
| C7 | Needs multiple versions to coexist / release risk to be controlled? | Decoupling Deploy from Release (feature flags) |
| C8 | Are architectural decisions with a **high rollback cost** in sight? | Reversibility; ADRs (at `S1`/`S2`) |
| C9 | **Will AI agents edit this repository?** | **All CAPE4AI guardrails (mandatory)** |
| C10 | (if C9) Who owns the acceptance criterion / tests? | Verification Before Generation (anti reward-hacking) |
| C11 | Ships to third parties, is regulated, or embeds trained models / third-party services / external agent skills or MCP servers? | Supply-Chain Transparency (SBOM; AI-BOM for model/dataset/prompt/skill/MCP components); if C9, also Bill-of-Materials Integrity |
| C12 | What is the codebase **scale & concurrency tier** (`S0` <30 files / 1 module; `S1` 30–300 files or parallel agents; `S2` >300 files or multi-service)? | At `S0`: keeps Repo Map, CI, and ADRs optional. At `S1`: promotes CI (`CAPE-T3-03`), Type-1 ADRs (`CAPE-T3-04`), boundary fitness functions (`CAPE-T1-04`), and (when `C9`) structural Repo Map (`CAPE-T3-06`). At `S2`: promotes CI (`CAPE-T3-03`), Type-1 ADRs (`CAPE-T3-04`), and (when `C9`) a semantic dependency graph (e.g. `graphify`). |
| C13 | Does the project expose a **human visual UI surface** (`none` / `analytical` / `glanceable`)? | When not `none`, delegates visual ergonomics (OKLCH tokens, WCAG 2.2 contrast, polarity invariants) to **CASE** (`CASE.md` / `case_lint.py`). |

Tier 1 is **always** checked (within the principle's design scope) and doesn't depend on an answer. Tier 3 is **recommended, never mandated — except for the situational practices conditionally promoted by `C12` (`S1`/`S2`)**.

> If the user answers "I don't know" to a trigger, treat it as **not applicable for now**, explicitly record the assumption in the output, and move on. Silent assumptions are prohibited.

---

## Where CAPE lives — instruction targets vs. manifest

CAPE writes two different kinds of thing into a repository. They have different consumers, so they live in different places:

| What | Nature | Where | Loaded |
|---|---|---|---|
| **Stable + conditional layers** (guardrails, Tier 1, activated Tier 2) | Instructions for the agent | The **native always-on instructions of each agent in use** (`AGENTS.md` as fallback — rule below) | Every session |
| **Context manifest** (state C1–C13, `lifecycle_stage`, `agentic_maturity`, `cape_version`, `tier2_active`) | Declared, dated **state** — audit data | **`.cape/manifest.yaml`** — one per repo, tool-neutral, validates against `cape-manifest.schema.json` | Only by the evaluator (drift) & zone orchestrators |

The manifest is **never** put inside an instruction file: it would consume every agent's context for data only drift detection needs, and would duplicate (and eventually diverge) across agents. Each instruction target carries only a one-line **pointer**: `CAPE state: .cape/manifest.yaml (read by the CAPE evaluator for drift — not an instruction).`

### Instruction targets — agent-agnostic rule

CAPE does not privilege any agent. For **each agent that will edit the repo**, write the stable + conditional layers to **that agent's own documented mechanism for always-applied, project-scoped instructions**:

1. **Identify the agents in use.** Infer from what's present (agent config dirs, instruction files, the agent you're running in); ask if unclear. Never generate a target for an agent nobody uses (Scope Determinism).
2. **Prefer the agent's native always-on mechanism** (its project rules / instructions file), configured to apply **always**, not on model decision — guardrails constrain every edit. If you don't know the agent's current mechanism, check its docs; don't guess a path.
3. **Fallback: `AGENTS.md`** at the repo root — the cross-agent convention. Use it when the agent reads it, when the agent is unknown, or when several agents share the repo.
4. **Several agents → one canonical target.** Prefer `AGENTS.md` as canonical; the others import/reference it if their mechanism supports it, otherwise carry an identical `cape:begin`/`cape:end` region. Diverging stable layers across targets is a (placement) drift finding.
5. Respect each target's limits (e.g. per-file character caps): reference the core files instead of inlining them.
6. Record every file written in `instruction_targets` in the manifest (canonical first).

The **evaluator itself** is distributed separately (via the zero-telemetry SHA-256 bundle in `Install https://tutume.github.io/ca-agentic-engineering/llms.txt`, or as a standalone skill via `npx skills add`, which places it where each agent loads skills). The skill evaluates; the instruction targets enforce between evaluations.

---

## Phase 2 — Audit / selection

Walk through the decision model (`cape-decision-model.md`) in this order:

1. **Tier 1 — Mandatory.** Check each one. Every violation without explicit justification is technical debt → goes into the plan.
2. **Tier 2 — Conditional.** Check **only** those activated in Phase 1. Applying a conditional out of context is, in itself, a finding ("unnecessary complexity").
3. **Tier 3 — Optional.** Flag opportunities as suggestions — except for practices conditionally promoted by `C12` (`S1`/`S2`: `CAPE-T3-03` CI, `CAPE-T3-04` Type-1 ADRs, and `CAPE-T3-06` Repo Map/Graph when `C9 = true`).
4. **CAPE4AI (if C9 = yes).** Mandatory guardrails. Check whether the repo's **instruction target(s)** (see "Where CAPE lives") exist and carry the guardrails. An AI-edited repo whose agents load **no** CAPE4AI guardrails from any instruction target is a high-severity finding.

For each check, record: `applies? (yes/no/unknown)`, `compliant? (yes/no/partial)`, `evidence` (file/snippet or its absence).

If context is missing to judge an item during the audit, **go back to Phase 1 and ask** — don't guess.

---

## Phase 3 — Output (structured correction plan)

The output shape is **fixed and identical across models**. Two renderings of the same content:

- **Markdown** for human review — the literal section order below.
- **JSON** for machine-to-machine handoff — conforms to `cape-evaluator.schema.json` (shipped in this bundle).

Canonical worked examples (brownfield + drift, greenfield) live in `cape-evaluator.example.md`; the matching JSON is `cape-evaluator.example.json`. **Before emitting the JSON handoff, validate it against `cape-evaluator.schema.json`** (run `scripts/validate_output.py <file>` when this bundle ships it, or validate with any JSON Schema 2020-12 validator). Do not hand off output that fails the schema.

Section order (never reorder or rename): **Header → Drift (brownfield-with-manifest only) → Findings → Redirect**.

### Header
- Detected scenario (greenfield/brownfield) and why.
- Context gathered (answers C1–C13, `lifecycle_stage`, `agentic_maturity`) and assumptions made.
- Evaluation scope (what was read; what was left out via Progressive Disclosure).

### Drift (brownfield-with-manifest only — what now applies, separate from compliance)
- **State drift** — triggers that flipped `false → true` since the manifest and the Tier 2 principles they activate.
- **Version drift** — manifest `cape_version` vs current CAPE revision; the stable-layer delta (guardrails / Tier 1 added or reworded) if behind.
- **Placement drift** — manifest still embedded in `AGENTS.md` (legacy), or stable layers diverging across instruction targets.
- The action is always a **delta**: apply the state delta to the conditional layer; regenerate the `cape:begin`/`cape:end` region for the version delta; move a legacy manifest to `.cape/manifest.yaml`; then reconcile the manifest once (new date, current `cape_version`).

### Findings (ordered by severity, then by guardrail precedence)
Each finding:

- **Severity** — `blocking` / `high` / `medium` / `suggestion`.
- **Code** — stable reference code from `CAPE.md` / `CASE.md` (e.g., `CAPE-T1-06`, `CAPE-G-02`, `CASE-T1-01`), used as the deterministic join key for downstream tooling such as `ca-concretizer`.
- **Source principle** — CAPE/CAPE4AI name (e.g., "Tier 1 · Fail Fast", "CAPE4AI · Scope Determinism").
- **Evidence** — what exists (or is missing) that motivates the finding.
- **Correction** — concrete, minimal action. Never "refactor everything"; always the smallest diff that resolves it.
- **Effort** — `low` / `medium` / `high`.

**Precedence for tie-breaking priority** (from CAPE4AI): Explicit Authorization › Verification Before Generation › Scope Determinism › Contracts › Progressive Disclosure.

### Redirect
Close with the **single, actionable next step** — the correction with highest severity/lowest effort first. In greenfield, the next step is usually "generate `<instruction target>` with these guardrails: … and `.cape/manifest.yaml`".

When findings require concrete tooling/automation or visual surface governance, append a concise **optional companion handoff** (advisory only — never auto-install skills without human confirmation and a BOM/lockfile entry per `CAPE-G-05` and `CAPE-G-08`):
- **Tooling & gates (`ca-concretizer`):** when findings require wiring checks into `Taskfile.yml`, local hooks, or CI (including `SHAPE` commit/projection checks), hand off the structured findings to `tutume/ca-agentic-engineering` (`frameworks/concretizations`) (`ca-concretizer`).
- **Visual surfaces (`case-surface`):** when `C13_ui_surface != "none"` and W3C DTCG OKLCH tokens or contrast verification (`case_lint.py`) are absent, point to `tutume/ca-agentic-engineering` (`frameworks/case`) (`case-surface`).

---

## Greenfield behavior (generator)

After Phase 1, pick the **instruction target(s)** (see "Where CAPE lives") and assemble them in **two layers** (see "Instructions are evolutionary"):

1. **Stable layer** — the **mandatory CAPE4AI guardrails** (always, if C9 = yes) + Tier 1. State-independent. Wrap it in `<!-- cape:begin — stable layer · CAPE rev <X> · do not hand-edit -->` / `<!-- cape:end -->` so a future version-drift sync can rewrite exactly this region.
2. **Conditional layer** — the **activated Tier 2 principles** from Phase 1 + the **conditional strategies** from CAPE4AI relevant to the stack. This is the layer that evolves with state. Goes outside the markers.
3. A **pointer** to the full `CAPE.md` (don't paste the entire text — reference it).
4. A one-line **pointer** to `.cape/manifest.yaml`.

Then write **`.cape/manifest.yaml`** — the context manifest that records the state **and the `cape_version`** that justified the layers. It validates against `cape-manifest.schema.json`.

When defining Verification Before Generation, choose the criterion-ownership mechanism with the user (a–d from CAPE4AI): human-owned tests (CODEOWNERS) › separate judge agent › property tests › external oracle.

## Brownfield behavior (auditor)

1. Targeted reading: `.cape/manifest.yaml`, the instruction targets (`AGENTS.md` and any agent-specific instruction files), CI config, folder structure, entry points, error/validation layer, contracts/schemas. **Don't** scan everything.
2. If a manifest exists (`.cape/manifest.yaml`, or legacy block in `AGENTS.md`) → **run drift detection first** (section below).
3. Run Phase 2 (compliance with the principles that apply **today**).
4. If the repo is AI-edited and no instruction target carries the guardrails, the first redirect is to create it (invoke the greenfield behavior just for that part).

---

## Instructions are evolutionary — context manifest and drift

The instruction targets are **not fixed**. They codify which *conditional* (Tier 2) principles apply, and that depends on the **project's state** — which changes over time (e.g., personal CLI → open distribution). Consistent with CAPE being "dated by design."

### Two layers
- **Stable** — Tier 1 + CAPE4AI guardrails. State-independent, but **not upstream-independent**: its text is generated from a fixed CAPE revision, recorded in the manifest as `cape_version`. It changes when (a) the project stops being AI-edited, or (b) CAPE itself is revised (**version drift**). Delimit it with `<!-- cape:begin ... -->` / `<!-- cape:end -->` markers so a re-sync rewrites only that region.
- **Conditional** — Tier 2 + conditional strategies. **Switches on/off based on state** (**state drift**). Lives outside the markers, in the same instruction target.

### The context manifest
Whenever generating/updating the instructions, write **`.cape/manifest.yaml`** (its own file — never inside an instruction target) so the state is **declared and datable**. Schema: `cape-manifest.schema.json`.

```yaml
# .cape/manifest.yaml
cape_version: "2026.7"
generated: "YYYY-MM-DD"
lifecycle_stage: "production"   # fluid | hardening | production (shared with CAFE)
agentic_maturity: "M1"          # citizen | M0 | M1 | M2 | M3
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
  C10_criterion_owner: "human-codeowners"
  C11_supplychain_regulated_or_ai_components: false
  C12_scale_tier: "S0"          # S0 | S1 | S2
  C13_ui_surface: "none"        # none | analytical | glanceable
tier2_active: []             # conditional principles switched on by this state
guardrails_capeai: [all]     # stable layer
instruction_targets:         # where the layers were written; first = canonical
  - AGENTS.md                # canonical; add each agent-specific target written
```

> If you install the core as a folder (`.cape/` block install), re-copying it on a new revision must **not** delete `manifest.yaml` — it's project state, not bundle.

**Legacy location.** Manifests generated before this change live as a `# cape-manifest` YAML block inside `AGENTS.md`. Read it from there if `.cape/manifest.yaml` is absent, and report a **placement drift** whose action is: move the block verbatim to `.cape/manifest.yaml`, add `instruction_targets`, replace the block in `AGENTS.md` with the one-line pointer. If both exist, `.cape/manifest.yaml` wins and the embedded block is removed.

### Drift detection (in brownfield)
When a manifest exists, run **all three** checks below and report them as one Drift section.

**A. State drift — did the project change?**

1. Re-read the `state` declared in the manifest.
2. **Re-infer the project's current state** (same C1–C13 triggers, `lifecycle_stage`, and `agentic_maturity`). Ask only what you can't infer.
3. **Diff declared state × current state.** Report **every** trigger or operational field whose value changed (`C1–C13`, `lifecycle_stage`, `agentic_maturity`):
   - **Activated or promoted** (`false → true`, `C12` scale promotion `S0 → S1/S2`, or `C13` UI surface enabled) → corresponding Tier 2, promoted Tier 3, or CASE checks **now apply**.
   - **Deactivated or downgraded** (`true → false`, `C12` scale reduction, or `C13 → none`) → flag previously activated rules that may now represent unnecessary complexity and can be pruned upon confirmation.
4. Emit the **delta**, not a rewrite: e.g. "C1 and C4 changed to yes → turn on Security by Design and Versioned Contracts; C7 changed to no → consider retiring feature-flag boilerplate."
5. If the user confirms, update **only the conditional layer** + the manifest. The stable layer stays put.

**B. Version drift — did CAPE change?**

1. Read `cape_version` from the manifest and the current revision from the top of the `CAPE.md` changelog shipped in this bundle.
2. If the manifest is behind, list the **stable-layer delta** between the two revisions: guardrails (`CAPE-G-*`) and Tier 1 principles added, removed, or materially reworded. Use the `CAPE.md` changelog entries (`[evolution]` / `[meta]`).
3. Emit the delta: "manifest is 2026.3, current is 2026.7 → stable layer is missing the Tier 1 principles and the fluid-zone exception (2026.7), `CAPE-G-08` Bill-of-Materials Integrity (including agent skills/MCP servers) and `CAPE-T1-03` derived-artifact integrity; `CAPE-T2-11` Supply-Chain Transparency and ecosystem triggers (`C11–C13`, `lifecycle_stage`, `agentic_maturity`) are now tracked in the manifest."
4. If the user confirms, **regenerate the region between the `cape:begin`/`cape:end` markers** from the current revision (re-run `Install https://tutume.github.io/ca-agentic-engineering/llms.txt` or ask `ca-bootstrap` to update the CAAE plugin; run `npx skills update cape-evaluator` if installed via CLI; re-copy `.cape/` if installed as a block), then bump `cape_version` + `generated` in the manifest. Prose outside the markers is untouched.

**C. Placement drift — is CAPE where it should be?**

1. Manifest still embedded in `AGENTS.md` → migrate (see "Legacy location").
2. Legacy CAAE control files outside `.cape/` (`.cafe/state.json`, `.cafe/context.md`, or root `./commit-standards.conf`) → propose migrating their contents into `.cape/` (`manifest.yaml`, `fluid-context.md`, `commit-standards.conf`) and deleting the obsolete legacy files after explicit user confirmation (`CAPE-G-05`).
3. Agents in use without an instruction target, or `instruction_targets` listing files that are no longer used → propose adding missing targets and removing retired CAAE targets (with user confirmation).
4. Stable layers across targets carry different CAPE revisions or text → regenerate the non-canonical ones from the canonical.

**Then** reconcile the manifest once: new `generated` date, `cape_version` = current, `tier2_active` and `instruction_targets` reflecting the deltas.

> Rule: drift is about **what now applies** (because the project moved, or because CAPE moved), not about compliance. A principle can already be declared and still be violated — that's an audit finding (Phase 2), not drift. Report the two separately.

---

## Handoff schema (JSON)

The authoritative schema is **`cape-evaluator.schema.json`** in this bundle (JSON Schema 2020-12). Shape:

```json
{
  "cape_version": "2026.7",
  "scenario": "greenfield | brownfield | throwaway",
  "context": {
    "C1": true,
    "C2": false,
    "C9": true,
    "C10": "human-codeowners",
    "C12": "S1",
    "C13": "none",
    "lifecycle_stage": "production",
    "agentic_maturity": "M2",
    "assumptions": ["..."]
  },
  "drift": {
    "manifest_date": "YYYY-MM-DD",
    "manifest_path": ".cape/manifest.yaml",
    "flipped": ["C1"], "activates": ["..."],
    "manifest_version": "2026.3", "current_version": "2026.7",
    "stable_layer_delta": [
      "CAPE-G-08 Bill-of-Materials Integrity (added 2026.5, expanded to agent skills/MCP servers in 2026.6)",
      "CAPE-T1-03 Single Source of Truth (derived-artifact integrity clarified in 2026.6)",
      "Tier 1 principles and fluid-zone exception (added to the stable layer in 2026.7)"
    ],
    "placement": ["manifest embedded in AGENTS.md -> move to .cape/manifest.yaml"],
    "action": "..."
  },
  "scope": { "read": ["..."], "skipped_reason": "progressive disclosure" },
  "findings": [
    {
      "severity": "blocking | high | medium | suggestion",
      "code": "CAPE-T1-06",
      "principle": "Tier 1 · Fail Fast",
      "evidence": "...",
      "correction": "...",
      "effort": "low | medium | high"
    }
  ],
  "next_step": "..."
}
```

`drift` is present **only** in brownfield when a manifest exists. `manifest_path` records where it was read from (`.cape/manifest.yaml`, or `AGENTS.md` for a legacy block). Within it, `flipped`/`activates` carry state drift, `manifest_version`/`current_version`/`stable_layer_delta` carry version drift, and `placement` carries placement drift — include whichever occurred (at least one, or `drift` is omitted). `context` carries only resolved triggers — unknowns go in `assumptions`, never as a guessed boolean. See `cape-evaluator.example.json` for a full valid instance.

---

## Inviolable rules of the evaluator

1. **Ask when context is missing.** Never judge applicability by silent assumption.
2. **Always redirect to the smallest correction that resolves the issue.** Minimal diff, not a rewrite.
3. **Don't invent principles.** Only what's in the decision model / `CAPE.md`.
4. **Cite the source principle** in every finding — traceability.
5. **Structured output** — markdown for humans, JSON for machines. The JSON must validate against `cape-evaluator.schema.json`; fixed section order, fixed finding fields, enum-constrained `severity`/`effort`/`scenario`. Never reorder, rename, or add sections.
