# Changelog

Dated by design, same posture as CAPE — but revised independently, and far more often, since tool and license churn moves faster than principles.

## 2026-12-24

- **[fix]** Stacks now list under `requires` the packages and config files their command needs, such as `@vitest/coverage-v8`, `pytest-cov` or a Spectral ruleset, and the protocol creates them. `cargo nextest` no longer asks for a `ci` profile that does not exist.
- **[fix]** `CAPE-G-05` recommends go-task confirmation prompts, as a report-only entry. It wired pre-commit and lint-staged, which never see a destructive command or a deploy.
- **[evolution]** Hook pins moved to current releases: Biome 2.6.12, golangci-lint 2.16.0, Ruff 0.17.8 (hook `ruff-check`), cargo-deny 0.22.3, gitleaks 8.30.1 and conventional-pre-commit 4.5.0. Biome and golangci-lint configs written for the previous major version have to be migrated.
- **[fix]** `cafe:gate` now refuses a release when a `C1–C11` trigger is unanswered, or when a `citizen` project has `C1`, `C2` or `C11` true. It did no more than `cafe:harden` plus your command.
- **[fix]** The Go commit check in CI also validates the pull request title, which a squash merge writes as the commit header on the main branch, and editing the title runs the workflow again.
- **[fix]** The CAFE fluid gate accepts a tracked SOPS file when every value in it is encrypted, so the recommended secrets tool no longer fails the gate.
- **[evolution]** The GitHub workflow uses `actions/checkout@v7`, which runs on Node 24 and needs a self-hosted runner of version 2.327.1 or newer. The Gitea workflow stays on v4 until it is tested there.

## 2026-12-23

- **[fix]** The Go commit check in CI now validates every commit of a change. It failed on every pull request, because it read the merge commit the forge writes. The Gitea workflow now runs on the same events as the GitHub one.
- **[evolution]** The generated workflow is now `ca-guardrails.yml`, because it also runs CASE and SHAPE checks. An existing `cape-guardrails.yml` is renamed, not duplicated.
- **[evolution]** The unpackaged Antigravity workflow and `AGENTS.md` block of the concretizer were removed; the skill is the one distributed form.
- **[evolution]** The skill `cape-concretizer` is now `ca-concretizer`: it wires CAPE, CASE, SHAPE and CAFE, not only CAPE. Reinstall it under the new name and remove the old folder; blocks written with the earlier markers are recognized and replaced.

## 2026-12-22

- **[evolution]** The CASE token gate (`case_lint.py`) now measures the WCAG 2.2 contrast ratio, checks every text color against every surface, reads borders and accents, and rejects translucent or misshaped tokens. Token files that passed before may now fail. The ratio replaces the APCA-W3 measure named in earlier entries.

## 2026-12-21

- **[correction]** Audited and corrected 9 tool licenses (`Unleash` server AGPL-3.0, `SOPS` MPL-2.0 + `age` BSD-3-Clause, `adr-tools` GPL-3.0-or-later, `log4brains` Apache-2.0, `graphify` Apache-2.0, `cargo-mutants` MIT, `mutmut` BSD-3-Clause, `import-linter` BSD-2-Clause, `Arch-Go` MIT), promoting `OpenFeature + flagd` (`Apache-2.0`) to `recommended` for `CAPE-T2-10` and moving `Unleash` to `alternatives`.
- **[correction]** Fixed broken remote `pre_commit` hook repos (`stoplightio/spectral`, `cocogitto/cocogitto`) to `repo: local`, removed `commitsar` from SHAPE `commit-msg` support (`commitsar` rejects `adapt`), fixed invalid CLI flags (`go-arch-lint`, `gremlins`, `cargo-mutants`, `cyclonedx-gomod`, `cargo-cyclonedx`), and added `{{setup_steps}}` to GitHub/Gitea CI workflow templates.
- **[evolution]** Aligned `cape-concretizer.md` to consume structured `finding.code` (`CAPE-*` / `CASE-*`) from `cape-evaluator.schema.json`.

## 2026-12-09

- **[new]** Added `catalog/case.yml` covering **CASE (Context-Aware Surface Engineering)** principles when `C13_ui_surface != "none"`: APCA-W3 & OKLCH token validation (`CASE-T1-01` via `case_lint.py` / `colorjs.io`), W3C DTCG 2025.10 token compilation (`CASE-T1-05` via `@terrazzo/cli` / `style-dictionary`), CSS anti-polarity/token enforcement (`CASE-X-01` via `stylelint`), and tabular numeric stabilization (`CASE-T3-03`).
- **[evolution]** Expanded `CAPE-T1-03` (`catalog/tier1.yml`) with deterministic derived-artifact & **SHAPE** Dual-Plane projection checks (`render_projections.py` + `git diff --exit-code`), and updated `CAPE-T3-04` (`catalog/tier3.yml`) for **SHAPE** atomic Type-1 ADRs (`decisions/ADR-NNN.md` on `!` breaking changes).

## 2026-12-04

- **[evolution]** Added pluggable **Commercial / Enterprise Provider Overlays** (`.cape/providers.yaml`, documented in `capability/core/providers.example.yaml`): `cape-concretizer` keeps OSI-FOSS as the zero-lock-in baseline while allowing enterprises to override any `CAPE-*` slot (e.g. Datadog, Snyk, LaunchDarkly) anchored on open standards (`OpenTelemetry`, `OpenFeature`, `CycloneDX`) at the code boundary (`CAPE-T2-07` Reversibility).
- **[evolution]** Reconciled `CAPE-G-06` (`catalog/cape4ai.yml`) with **SHAPE** ISO/IEC 14764 semantic commit provenance (`feat | fix | adapt | refactor` + trailers via `commitlint`/`commitsar`/`cocogitto`).
- **[evolution]** Updated `CAPE-T3-06` (`catalog/tier3.yml`) for CAPE 2026.6 scale trigger `C12`: none at `S0`, `Aider repo-map` / `repomix` at `S1`, and `graphify` semantic dependency graph at `S2`.

## 2026-09-18

- **[new]** Stack-aware concretizations tooling for **Node.js/TypeScript**, **Go (Golang)**, and **Rust**:
  - Expanded `catalog/tier1.yml`, `catalog/tier2.yml`, and `catalog/cape4ai.yml` with structured `stacks:` mappings providing deterministic commands, task names, CI commands, and pre-commit hook configs.
  - Node.js/TS: Biome (linter/formatter), dependency-cruiser (architecture fitness), Zod (validation), Vitest + fast-check (testing), Pino + OpenTelemetry Node SDK, cockatiel (resilience), Spectral (contracts), osv-scanner (SCA), cdxgen (SBOM), Stryker (mutation testing), @commitlint/cli (audit).
  - Go: golangci-lint (linter/formatter), go-arch-lint (architecture fitness), go-playground/validator + protovalidate-go (validation), go test + rapid (testing), log/slog + otelslog + OTel SDK, failsafe-go (resilience), buf + oapi-codegen, govulncheck (reachability-based SCA), cyclonedx-gomod (SBOM), gremlins (mutation testing), commitsar (zero-Node commit audit).
  - Rust: rustfmt + clippy (linter/formatter), cargo-deny (`[bans]`) + cargo-modules (architecture fitness), garde + nutype + serde (validation), cargo-nextest + proptest (testing), tracing + tracing-opentelemetry + OTel Rust SDK, tower + backon (resilience), utoipa + prost/tonic/buf, cargo-audit + cargo-deny (SCA), cargo-cyclonedx + cargo-auditable (SBOM & auditable binaries), cargo-mutants (mutation testing), cocogitto + git-cliff (commit audit).
  - Capability protocol updated in `capability/core/cape-concretizer.md` with explicit stack auto-detection (Step 0) and stack-aware tool resolution (Step 1).
- **[new]** `cape-concretizer` capability structured around `tutume/ca-agentic-engineering` (`frameworks/cape`): portable `capability/core/` protocol + delivery templates, self-contained with the full `catalog/` bundled inside `skills/cape-concretizer/`.
- **[new]** Published bilingual documentation site (EN/PT-BR).

## 2026-09-17

- **[new]** Initial catalog: `tier1.yml`, `tier2.yml`, `tier3.yml`, `cape4ai.yml` — first pass, assuming all CAPE evaluator trigger questions (C1–C11) are active.
