# CA Concretizations

*A curated, opinionated FOSS tooling catalog and the cross-cutting wiring skill of CAAE: it turns CAPE and CASE principles, SHAPE checks and CAFE gates into working tooling. Usable **100% standalone**.*

## Quickstart

Look up the recommended tool for a CAPE principle:

```bash
grep -A4 "principle: CAPE-T2-09" frameworks/concretizations/catalog/tier2.yml
```

## What this is

[CAPE](https://github.com/tutume/ca-agentic-engineering/blob/main/frameworks/cape/CAPE.md) defines each principle with three fields: the principle, **concretized by** (the industry-recognized concept), and *when* to apply it. `CAPE.md` deliberately stays technology-neutral — it names established concepts (OpenTelemetry, SBOM, feature flags) without picking a vendor, so the principle doesn't date when the tool does.

This module is the opposite kind of artifact, on purpose. For each tool-enforceable CAPE (Tier 1, Tier 2, Tier 3, and CAPE4AI) and CASE principle, it picks **one** recommended free/open-source tool — with a genuine OSI-approved license (not "open core," not relicensed away from open), an explicit reason when a popular default is deliberately avoided, and alternatives where relevant.

## Opinionated FOSS baseline + pluggable enterprise overlays

| | `CAPE.md` | `frameworks/concretizations` |
|---|---|---|
| Stance | Neutral — names the concept the industry recognizes | Opinionated default — picks one FOSS recommendation per principle, with pluggable commercial overlays (`.cape/providers.yaml`) |
| Criterion | Market recognition | Value judgment: genuinely FOSS by default (zero lock-in), open-standard code boundaries when commercial overrides are used |
| Cadence | CalVer | Continuous, per-entry (`last_verified`) |

Don't read a `recommended` entry as "the only correct choice." Read it as "the zero-lock-in FOSS baseline, and why" — organizations with existing commercial contracts (Datadog, Snyk, LaunchDarkly, etc.) can override any `CAPE-*` or `CASE-*` slot via `.cape/providers.yaml` (see [`capability/core/providers.example.yaml`](capability/core/providers.example.yaml)) while preserving open standards (`OpenTelemetry`, `OpenFeature`, `CycloneDX`, `W3C DTCG`) at the code boundary (`CAPE-T2-07` Reversibility).

## Structure

```text
frameworks/concretizations/
├── catalog/
│   ├── tier1.yml    # CAPE Tier 1 — mandatory principles (incl. derived-artifact & SHAPE projection checks)
│   ├── tier2.yml    # CAPE Tier 2 — conditional principles (the bulk)
│   ├── tier3.yml    # CAPE Tier 3 — optional practices/heuristics (incl. SHAPE Type-1 ADRs & scale maps)
│   ├── cape4ai.yml  # CAPE4AI guardrails (incl. SHAPE ISO/IEC 14764 commit provenance)
│   └── case.yml     # CASE visual surface principles (activated when C13_ui_surface != "none")
└── capability/
    └── core/        # Portable ca-concretizer protocol, provider overlay example & delivery templates
```

Each entry references CAPE's or CASE's **stable reference code** (e.g. `CAPE-T2-04`, `CASE-T1-01`) instead of duplicating the principle's definition — if `CAPE.md` or `CASE.md` evolves, this catalog doesn't silently fork the rule.

## Entry format

```yaml
- principle: CAPE-T2-04
  category: "Metrics / logs / traces"
  recommended:
    name: "..."
    license: "..."
    url: "..."          # optional
  avoid:                 # optional
    name: "..."
    reason: "..."
  alternatives:          # optional
    - name: "..."
      license: "..."
  last_verified: "YYYY-MM-DD"
```

Executable entries also use `stacks` (per language: `tool`, `cmd`, `ci_cmd`, `task_name`, `package`, `pre_commit`, and `requires` with the `packages` and `config` paths the command needs) and `note`.

## Relationship to the CAPE evaluator

CAPE's evaluator (`frameworks/cape/capability/core/cape-evaluator.md`) may suggest handing off findings to `ca-concretizer` — never as a hard dependency. Both capabilities work 100% standalone.

## Capability: `ca-concretizer`

The evaluator names *what* and *which principle*; `ca-concretizer` ([`capability/`](capability)) wires the concrete tool into your repository as a CI step, a `Taskfile.yml` task + pre-commit hook, or an `AGENTS.md` rule, depending on your stated delivery preference (`C-DELIVERY`). Every distributed bundle (`skills/ca-concretizer/` and `dist/plugins/`) carries the full `catalog/`, `templates/`, and standalone helper scripts (`case_lint.py`, `render_projections.py`).

## 1. Standalone Usage (Without CAPE or Other Companions)

You do **not** need CAPE or any other companion framework installed to use this module:

1. **As a pure FOSS reference catalog:** query `catalog/*.yml` directly to find vetted OSI-licensed tools (avoiding open-core bait-and-switch):
   ```bash
   grep -A6 "principle: CAPE-T2-09" frameworks/concretizations/catalog/tier2.yml
   ```
2. **As a standalone setup skill (`ca-concretizer`):** install only this skill into any coding agent and ask in plain language (*"Set up secret scanning in local hooks"*, *"Add architecture boundary linting for Node.js"*, *"Add CycloneDX SBOM generation in CI"*):
   ```bash
   npx skills add tutume/ca-agentic-engineering --skill ca-concretizer
   ```
   See [`capability/README.md`](capability/README.md) and the [Install Guide](https://tutume.github.io/ca-agentic-engineering/docs/#/install).

## 2. Optional CAAE Integration (`CAPE` · `CASE` · `SHAPE` · `CAFE`)

When combined with the rest of **Context-Aware Agentic Engineering (CAAE)** ([`ECOSYSTEM.md`](../../ECOSYSTEM.md)):
- **Evaluator handoff:** consumes `cape-evaluator` JSON findings (`cape-evaluator.schema.json`) directly and wires the exact activated Tier 1/2 and `CASE-*` tools.
- **Enterprise overlays (`.cape/providers.yaml`):** overrides any `CAPE-*` or `CASE-*` slot with commercial platforms (Datadog, Snyk, LaunchDarkly) while enforcing open standards (`OpenTelemetry`, `OpenFeature`, `CycloneDX`, `W3C DTCG`) at the code boundary.
- **CAFE lifecycle gates (`capability/core/templates/cafe-gates.tmpl.yml`):** provisions `cafe:fluid:check`, `cafe:harden` and `cafe:gate` tasks on request.
- **CASE visual surface pipeline (`catalog/case.yml`, via `C13`):** wires deterministic contrast/OKLCH token gates (`case_lint.py` / `colorjs.io`), W3C DTCG 2025.10 compilers (`@terrazzo/cli` / `style-dictionary`), and CSS anti-polarity linting (`stylelint` enforcing `var(--case-*)`).
- **SHAPE provenance, Dual-Plane & ADR gates (`CAPE-G-06`, `CAPE-T1-03`, `CAPE-T3-04`):** configures `commitlint` / `cocogitto` (or SHAPE's zero-dependency `commit-msg` hook) with SHAPE's ISO/IEC 14764 types (`feat | fix | adapt | refactor`), checks Dual-Plane projection freshness (`render_projections.py` + `git diff --exit-code`), and validates `docs/decisions/ADR-NNN.md` or `decisions/ADR-NNN.md` linkage on `!` breaking changes.
- **Scale-tiered repo maps (`CAPE-T3-06`):** provisions `Aider repo-map` / `repomix` at `S1` and `graphify` semantic graphs at `S2`.

## Contributing

Flag a stale entry (license change, tool deprecated, better OSS alternative emerged) by updating the entry's `last_verified` date and adding a line to [`CHANGELOG.md`](CHANGELOG.md).

## License

Code, YAML catalogs, templates, and skills are licensed under **Apache-2.0** ([`LICENSE`](../../LICENSE)), and documentation is licensed under **CC-BY-4.0** ([`LICENSE-DOCS`](../../LICENSE-DOCS)), with attribution terms in [`NOTICE`](../../NOTICE).
