# Context-Aware Agentic Engineering (`ca-agentic-engineering` · CAAE)

> **Status: `Experimental` (`v2026.7.8` · `Apache-2.0` + `CC-BY-4.0`)**
> **One operating model, five 100% standalone capabilities, zero ceremony without context.**
> From *Safe Evolving Vibe Coding* (`CAFE`) and *Governed Citizen Development* to **100% agentic, Human-on-the-Loop software engineering (`M3`)**.

> [!NOTE]
> **An independent side project, built in the open:** The core primitives in this monorepo (JSON Schemas, WCAG 2.2 contrast linter, `.env` guard hooks, ISO/IEC 14764 commit validation, and standalone skill isolation) are covered by automated tests in the source repository and used on real projects. Maintained in spare time by [@tutume](https://github.com/tutume), CAAE evolves incrementally around real-world use — treat it as an opinionated, experimental field kit whose contracts may still refine before `1.0`. Field reports, edge cases, and ideas are welcome in [GitHub Discussions](https://github.com/tutume/ca-agentic-engineering/discussions) and [Issues](https://github.com/tutume/ca-agentic-engineering/issues).

---

## Standalone First, Composable by Choice

Every framework in this monorepo works **100% independently** — install **only the single skill you need** (`--skill <name>` installs only that skill folder, with zero coupling to the rest), or install the full suite:

| Capability | Folder | Install Standalone (`npx skills`) | What It Solves |
| :--- | :--- | :--- | :--- |
| **CAPE** (*Context-Aware Pragmatic Engineering*) | [`frameworks/cape/`](frameworks/cape/) | `npx skills add tutume/ca-agentic-engineering --skill cape-evaluator` | Right-sizes engineering rigor (`T1–T3` + `C1–C13` context/scale triggers), `CAPE4AI` guardrails, and `AGENTS.md` drift detection. |
| **CA Concretizations** | [`frameworks/concretizations/`](frameworks/concretizations/) | `npx skills add tutume/ca-agentic-engineering --skill ca-concretizer` | Wires zero-lock-in OSI-FOSS tools (`CAPE-*` & `CASE-*`) into CI, Taskfile, or hooks — with `.cape/providers.yaml` commercial overlays. |
| **CAFE** (*Context-Aware Fluid Engineering*) | [`frameworks/cafe/`](frameworks/cafe/) | `npx skills add tutume/ca-agentic-engineering --skill cafe-orchestrator` | *Safe Evolving Vibe Coding* (`fluid -> hardening -> production`), `.env*` secret guard, read-only `shadow-architect`, and `.cape/fluid-context.md` memory. |
| **SHAPE** (*Stories Help Align Planning & Engineering*) | [`frameworks/shape/`](frameworks/shape/) | `npx skills add tutume/ca-agentic-engineering --skill shape-ops` | Merge-conflict-free atomic *Intent Specs* (`docs/stories/STORY-NNN.md`), Dual-Plane projections, Type-1 ADRs, and ISO/IEC 14764 Git commits (`feat\|fix\|adapt\|refactor`). |
| **CASE** (*Context-Aware Surface Engineering*) | [`frameworks/case/`](frameworks/case/) | `npx skills add tutume/ca-agentic-engineering --skill case-surface` | Perceptual UI ergonomics: **W3C DTCG 2025.10 OKLCH** design tokens (`case.tokens.json`) and deterministic **WCAG 2.2** contrast linting (`case_lint.py`). |
| **CA Bootstrap** *(Optional CAAE Orchestrator)* | [`skills/ca-bootstrap/`](skills/ca-bootstrap/) | `npx skills add tutume/ca-agentic-engineering --skill ca-bootstrap` | Single entry point that activates or advances a repo along the `Fluid CAFE` or `Governed CAPE (M0 -> M3)` transformation ladder. |

### Two Ways to Install the Full Suite

1. **Full Checksummed Plugin Bundle (Recommended for Antigravity & Claude Code — Zero Telemetry):**
   Includes all 6 skills **plus** the read-only `shadow-architect` subagent and the `cafe-guard` hook that blocks AI writes to `.env*` files (rules on Antigravity, `/commit-*` commands on Claude Code), verified via SHA-256. Ask your agent:
   ```text
   Install https://tutume.github.io/ca-agentic-engineering/llms.txt
   ```
2. **Portable Agent Skills CLI (Optional — Cursor, Codex, Windsurf, OpenCode, Claude Code, Antigravity):**
   Installs all 6 portable skills (or a single `--skill <name>`) via the Agent Skills CLI:
   ```bash
   npx skills add tutume/ca-agentic-engineering
   # or via the .well-known Agent Skills Discovery index (draft 0.1.0) with telemetry disabled:
   npx skills add https://tutume.github.io/ca-agentic-engineering --no-telemetry
   ```

---

## Clean Target-Repo Footprint (Single `.cape/` Control Directory)

CAAE keeps its own state out of the project root (tool wiring you ask for, such as `Taskfile.yml` or `.pre-commit-config.yaml`, goes where those tools expect it):
- **`.cape/`** — single hidden control directory (`manifest.yaml`, optional `providers.yaml`, CAFE `fluid-context.md`, SHAPE `commit-standards.conf`, and fallback `tokens/case.tokens.json` when the app has no existing design/styles folder).
- **`AGENTS.md`** — cross-agent instruction contract at the repository root.
- **`docs/stories/` & `docs/decisions/`** *(or repo-chosen `stories/` & `decisions/`)* — human-navigable SHAPE Intent Specs, ADRs, and Dual-Plane projections (`STORIES.projected.md`, `ROADMAP.projected.md`).

---

## Current Status & Open Roadmap (`Experimental`)

An independent side project maintained in spare time and evolving incrementally. Exercised primarily on **Antigravity** and **Claude Code** (full plugins with hooks & subagent), with portable skills for **Cursor, Codex, Windsurf, and OpenCode**.

| Maturity | Scope | Status & Notes |
| :--- | :--- | :--- |
| **● Working today** | `CAPE` (`T1–T3`, `C1–C13`, JSON Schemas, agent-run `AGENTS.md` drift protocol), `CASE` (W3C DTCG 2025.10 OKLCH + `case_lint.py` WCAG 2.2), `Concretizations` (OSI-FOSS catalogs + CI/Taskfile templates), `SHAPE` (ISO/IEC 14764 `commit-msg` hook + Dual-Plane projections) | Deterministic schemas, scripts, and tests passing in CI. |
| **◐ Taking shape** | `CAFE` (`fluid -> hardening -> production` gates, `shadow-architect`, Citizen Dev graduation), `ca-bootstrap` unified lifecycle & plugin sync | Working end-to-end; thresholds and ergonomics actively refined from real project usage. |
| **◌ On the horizon** | **1. `M3 ("Dark Factory")` runtime kit:** automated *Cognitive Diff* renderers, plug-and-play mutation/oracle gates, and `Author-mode: autonomous` telemetry.<br>**2. Multi-host hook & subagent parity:** native equivalents of `cafe-guard` and `shadow-architect` for Cursor, Codex CLI, Windsurf, and Copilot.<br>**3. `S2` scale & stack breadth:** broader language recipes in `Concretizations` and community field case studies.<br>**4. Contract stabilization (`v1.0`):** freezing manifest/handoff schemas after open community review. | Evolves organically around real-world use — contributions and field feedback welcome in [CONTRIBUTING.md](CONTRIBUTING.md). |

---

## Repository Structure

```text
ca-agentic-engineering/
├── ECOSYSTEM.md                    # ★ Architectural boundaries & Citizen / M0 -> M3 Transformation Guide
├── LICENSE / LICENSE-DOCS / NOTICE # ★ Apache-2.0 (code/skills) + CC-BY-4.0 (specs/docs) + attribution notice
├── CONTRIBUTING.md                 # ★ Contribution & feedback guidelines
├── frameworks/                     # ★ Canonical specifications, schemas, catalogs & tools
│   ├── cape/                       #   CAPE.md (rev 2026.7), evaluator protocol & JSON Schemas
│   ├── concretizations/            #   OSI-FOSS catalogs (tier1–3, cape4ai, case) & concretizer
│   ├── cafe/                       #   Safe Evolving Vibe Coding zones & lifecycle methodology
│   ├── shape/                      #   Playbook, Charter ISO 14764, SPEC, commit-msg & projections
│   └── case/                       #   CASE.md (rev 2026.3), DTCG OKLCH tokens & contrast case_lint.py
├── skills/                         # ★ Ready-to-install self-contained Agent Skills (`npx skills add`)
│   ├── ca-bootstrap/
│   ├── cape-evaluator/
│   ├── ca-concretizer/
│   ├── cafe-orchestrator/
│   ├── shape-ops/
│   └── case-surface/
├── dist/plugins/                   # ★ Native plugin distributions (`antigravity`, `claude-code`)
└── docs/site/                      # ★ Published GitHub Pages site (`/`, `/docs/`, `/skills/`, `/.well-known/`)
```

---

## License & Attribution

- **Code, scripts, JSON Schemas, W3C DTCG tokens, YAML catalogs, templates, hooks, and packaged Agent Skills / plugins:** [Apache License 2.0](LICENSE).
- **Framework specifications, architectural guides, and prose documentation:** [Creative Commons Attribution 4.0 International (`CC-BY-4.0`)](LICENSE-DOCS).
- **Attribution requirement:** Any redistribution, derivative skill/plugin bundle, or adapted specification must preserve the attribution notices in [`NOTICE`](NOTICE) crediting **Context-Aware Agentic Engineering (CAAE)** by [@tutume](https://github.com/tutume).
