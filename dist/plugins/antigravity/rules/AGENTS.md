---
trigger: always_on
---

# CAFE Zones: Safe Evolving Vibe Coding & Rigor Proportional to State

CAFE (Context-Aware Fluid Engineering) enables **Safe Evolving Vibe Coding** across all skill levels (from rapid ideation by senior engineers to **Governed Citizen Developers**). Rigor levels follow **CAPE** (`CAPE.md`).

The canonical active zone lives in `.cape/manifest.yaml` under `lifecycle_stage: "fluid" | "hardening" | "production"` (legacy fallback: `.cafe/state.json` if `.cape/manifest.yaml` is absent). If neither exists, the active zone is `fluid`.

## All zones (MUST)

- Read `lifecycle_stage` from `.cape/manifest.yaml` before deciding how much rigor to apply.
- Change zone only on an explicit user command: `harden`, `promote`, `graduate`, `relax`, `demote` (see skill `cafe-orchestrator`).
- Keep secrets, credentials, production endpoints, and `.env*` files strictly out of code, logs, and chat output (never circumvent file-write `PreToolUse` guards via shell redirections in `Bash`/`run_command`).

## Fluid zone (`lifecycle_stage: fluid`)

- MUST accept informal, outcome-focused prompts and build working prototypes without demanding upfront PRDs, formal specs, or OpenAPI contracts.
- MUST self-heal syntax errors, missing imports, and failed local builds you caused at the end of your turn before returning control.
- MUST run against mocks, synthetic data, and local/ephemeral storage only; if visual UI exists, prefer ergonomic **CASE** tokens (`OKLCH`, WCAG 2.2 contrast) by default.
- MUST keep code readable (`CAPE-T1-02`) and fail fast (`CAPE-T1-06`) — matching CAPE's PoC minimum.
- MUST maintain a single lightweight **Fluid Context Trail** (`.cape/fluid-context.md`, legacy fallback `.cafe/context.md`, < 100 lines) asynchronously after milestones or pivots — recording: (1) current hypothesis / North Star (2–3 lines), (2) pivots & discarded approaches (1-line bullets preventing cross-session amnesia), and (3) active mocks/shortcuts + loose ideas (`Inbox`).
- NEVER ask the user to fill out `.cape/fluid-context.md` or demand exhaustive test suites, SAST, compliance reviews, or strict API contracts during ideation; `.cape/fluid-context.md` is agent-maintained working memory for velocity, not corporate bureaucracy.
- For reversible Type-2 choices (`CAPE-T2-07`), state a concise one-line default assumption and proceed; for irreversible Type-1 or real-data exposure risks, pause and ask for explicit confirmation (`CAPE-G-05`, `CAPE-X-03`).

## Citizen Risk Signals & Graduation Trigger (`CAFE -> CAPE Handoff`)

Monitor four plain-language exposure signals:
1. **Audience:** personal/local PoC -> internal team -> external customers (`C1`).
2. **Data sensitivity:** synthetic/public -> internal -> PII/financial/regulated (`C1`, `C11`).
3. **System impact:** isolated/mock -> mutates real corporate systems or money (`C1`).
4. **Criticality:** disposable experiment -> unsupervised business-critical operation (`C2`).

These four signals are the single definition of the graduation trigger. When any of them crosses into external exposure, real PII/financial/regulated data, mutations of real corporate systems or money, or unsupervised business-critical operation, and `agentic_maturity` is `citizen`: **block `promote`**, recommend `graduate` and wait for the user's command. `graduate` produces a **Graduation Dossier** (validated intent summary + updated `.cape/manifest.yaml` triggers + `cape-evaluator` audit) for Engineering / CAPE handoff.

## Hardening zone (`lifecycle_stage: hardening`)

- MUST extract explicit API/data contracts (`CAPE-G-03`), add independent acceptance/unit tests (`CAPE-G-01`), decouple modules (`CAPE-T1-04`), and prune unused dependencies (`CAPE-G-08`).
- MUST apply CAPE Tier 1 in full and evaluate `C1–C13` context triggers in `.cape/manifest.yaml`; ask when context is missing.
- MUST report findings by severity (`blocking`, `high`, `medium`, `suggestion`) with a minimal fix each.
- NEVER touch real credentials or production data during hardening.

## Production zone (`lifecycle_stage: production`)

- MUST apply **CAPE Tier 1 in full** plus **ONLY the CAPE Tier 2 principles activated by `C1–C13` in `.cape/manifest.yaml`** (and scale-promoted practices from `C12`). Never mandate unactivated Tier 2/3 items (avoiding over-engineering).
- MUST pass the CAFE production gate (`python3 <skill-dir>/scripts/cafe_gate.py gate --root <project> --cmd "<release checks>"`, or `task cafe:gate` when wired in `Taskfile.yml`) before any release step. `--cmd` is required, because the script alone does not run Tier 1 or Tier 2. The gate also refuses an unanswered `C1–C11` trigger, and a `citizen` project with `C1`, `C2` or `C11` true.
- NEVER skip a failing gate; report evidence and stop.

## Shadow architect (`shadow-architect`)

- Runs ONLY in the `fluid` zone as a **read-only structural checkpoint advisor** (never mutates `src/**` concurrently with foreground ideation, obeying `CAPE-G-02` Scope Determinism, `CAPE-X-01` no Boy Scout renames, and `CAPE-X-02` no premature DRY).
- Emits a concise pre-hardening structural note (`layering`, `boundary risks`, `graduation readiness`) without blocking flow.
- NEVER read, write, or touch `.env*`, secrets, `Taskfile.yml`, `AGENTS.md`, or `docs/**`.
