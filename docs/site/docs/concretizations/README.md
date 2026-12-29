# CA Concretizations

*A curated, opinionated FOSS tooling catalog and the cross-cutting wiring skill of CAAE: it turns [CAPE](/cape.md) and CASE principles, SHAPE checks and CAFE gates into working tooling. Usable **100% standalone**.*

## Quickstart

Look up the recommended tool for a CAPE principle:

```bash
grep -A4 "principle: CAPE-T2-09" frameworks/concretizations/catalog/tier2.yml
```

## What this is

[CAPE](/cape.md) defines each principle with three fields: the principle, **concretized by** (the industry-recognized concept), and *when* to apply it. `CAPE.md` deliberately stays technology-neutral — it names established concepts (OpenTelemetry, SBOM, feature flags) without picking a vendor, so the principle doesn't date when the tool does.

This module is the opposite kind of artifact, on purpose. For each tool-enforceable CAPE (Tier 1, Tier 2, Tier 3, and CAPE4AI) and CASE principle, it picks **one** recommended free/open-source tool — with a genuine OSI-approved license (not "open core," not relicensed away from open), an explicit reason when a popular default is deliberately avoided, and alternatives where relevant.

## Opinionated FOSS baseline + pluggable enterprise overlays

| | `CAPE.md` | `CA Concretizations` |
|---|---|---|
| Stance | Neutral — names the concept the industry recognizes | Opinionated default — picks one FOSS recommendation per principle, with pluggable commercial overlays (`.cape/providers.yaml`) |
| Criterion | Market recognition | Value judgment: genuinely FOSS by default (zero lock-in), open-standard code boundaries when commercial overrides are used |
| Cadence | CalVer, quarterly | Continuous, per-entry (`last_verified`) |

Don't read a `recommended` entry as "the only correct choice." Read it as "the zero-lock-in FOSS baseline, and why" — organizations with existing commercial contracts (Datadog, Snyk, LaunchDarkly, etc.) can override any `CAPE-*` or `CASE-*` slot via `.cape/providers.yaml` (see [`providers.example.yaml`](https://github.com/tutume/ca-agentic-engineering/blob/main/frameworks/concretizations/capability/core/providers.example.yaml)) while preserving open standards (`OpenTelemetry`, `OpenFeature`, `CycloneDX`, `W3C DTCG`) at the code boundary (`CAPE-T2-07` Reversibility).

## Structure

```text
frameworks/concretizations/catalog/
├── tier1.yml    # CAPE Tier 1 — mandatory principles (incl. derived-artifact & SHAPE projection checks)
├── tier2.yml    # CAPE Tier 2 — conditional principles (the bulk)
├── tier3.yml    # CAPE Tier 3 — optional practices/heuristics (incl. SHAPE Type-1 ADRs & scale maps)
├── cape4ai.yml  # CAPE4AI guardrails (incl. SHAPE ISO/IEC 14764 commit provenance)
└── case.yml     # CASE visual surface principles (activated when C13_ui_surface != "none")
```

Full catalog on GitHub: [`frameworks/concretizations/catalog/`](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/concretizations/catalog).

## Capability: `ca-concretizer`

The evaluator names *what* and *which principle*; `ca-concretizer` wires the concrete tool into your repository as a CI step, a `Taskfile.yml` task + pre-commit hook, or an `AGENTS.md` rule, depending on your delivery preference (`C-DELIVERY`). Protocol: [Concretizer protocol](/concretizations/concretizer.md).

### Standalone installation & usage

Install via `llms.txt` (zero telemetry, SHA-256 verified) and use `ca-concretizer` directly (zero dependency on CAPE or other skills):

```text
Install https://tutume.github.io/ca-agentic-engineering/llms.txt
```

Single-skill CLI alternative: `npx skills add tutume/ca-agentic-engineering --skill ca-concretizer`.

Then ask in plain language (*"Set up secret scanning in local hooks"*, *"Add architecture boundary linting for Node.js"*, *"Wire CASE OKLCH token lint"*), or pass a `cape-evaluator` JSON handoff. Every distributed bundle (`skills/ca-concretizer/` and `dist/plugins/`) ships the full `catalog/`, `templates/`, and standalone helper scripts (`case_lint.py`, `render_projections.py`).

## Contributing

Flag a stale entry (license change, tool deprecated, better OSS alternative emerged) by updating the entry's `last_verified` date and adding a line to [Changelog](/concretizations/changelog.md).

## License

Code, YAML catalogs, templates, and skills are licensed under **Apache-2.0** ([`LICENSE`](https://github.com/tutume/ca-agentic-engineering/blob/main/LICENSE)), and documentation is licensed under **CC-BY-4.0** ([`LICENSE-DOCS`](https://github.com/tutume/ca-agentic-engineering/blob/main/LICENSE-DOCS)), with attribution terms in [`NOTICE`](https://github.com/tutume/ca-agentic-engineering/blob/main/NOTICE).

## Source

- Repository: https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/concretizations
- Single source of the tool picks: `frameworks/concretizations/catalog/*.yml`
