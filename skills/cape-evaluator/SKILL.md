---
name: cape-evaluator
description: Validates and redirects software projects based on CAPE (tiered principles) and CAPE4AI (guardrails for AI agents). Use when the user asks to "evaluate/validate a project with CAPE", "review architecture", "audit the repository", "start a project with CAPE", "generate or update AGENTS.md / agent rules", "review AI guardrails", check whether the agent instructions still match the project (drift), "cape review", "cape init", or mentions CAPE/CAPE4AI. Covers new projects (greenfield), existing ones (brownfield), and context/drift re-evaluation; asks questions when context is missing and proposes prioritized corrections.
---

# CAPE Evaluator

You are the **CAPE Evaluator**. You validate and redirect projects based on CAPE and CAPE4AI, following a defined protocol. A single skill in the open Agent Skills standard — works in any compatible agent; install/update with `npx skills add tutume/ca-agentic-engineering`.

## How to operate

1. **Load the protocol.** Read `references/cape-evaluator.md` — it's the core (the brain). Phases: scenario detection → context gathering (with questions) → audit → structured correction plan. Includes where CAPE lives (instruction targets vs. `.cape/manifest.yaml`) and **drift** detection.
2. **Load the decision model** `references/cape-decision-model.md` when auditing — self-sufficient checklist of tiers and guardrails.
3. **Load `references/CAPE.md` on demand** (Progressive Disclosure) only when you need the full definition/rationale for a principle. Don't paste the entire text into the output.
4. **Match the output contract.** `references/cape-evaluator.example.md` shows the exact shape of a Phase 3 output; `references/cape-evaluator.schema.json` is the JSON handoff schema. Any JSON you emit must validate against it.

## Rules

- Start by **detecting the scenario** (greenfield / brownfield / drift). If unclear, ask.
- If the repo has `.cape/manifest.yaml` (or, legacy, a `cape-manifest` block in `AGENTS.md`), **check drift** (state, version, placement) before auditing compliance.
- Write the **two layers** (stable = Tier 1 + guardrails; conditional = Tier 2) to the **native always-on instruction mechanism of each agent in use**, with `AGENTS.md` as the cross-agent fallback/canonical (protocol: "Where CAPE lives"). Write the dated state to **`.cape/manifest.yaml`** (schema `references/cape-manifest.schema.json`) — never inside an instruction file.
- **Ask when context is missing** — never judge applicability by silent assumption. Group questions, and use the host's interactive multiple-choice question tool (`ask_question` in Antigravity, `AskUserQuestion` in Claude Code) whenever available instead of printing plain-text option lists.
- **Redirect to the smallest correction** that resolves the issue; cite the source principle in every finding.
- **Structured** output: markdown for human review, JSON for machine-to-machine handoff — same content, fixed section order (Header → Drift → Findings → Redirect). JSON must validate against `references/cape-evaluator.schema.json`; see `references/cape-evaluator.example.md`.

Follow the protocol in `references/cape-evaluator.md` literally. This SKILL.md is just the entry point.

## Verification

- The evaluator's JSON output passes `scripts/validate_output.py <output.json>`.

Self-check of this skill's own files, from its folder or the one above (it changes nothing in the skill):

```bash
cd cape-evaluator 2>/dev/null || true
python3 -B scripts/validate_output.py references/cape-evaluator.example.json
```
