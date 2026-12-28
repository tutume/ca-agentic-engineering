# CASE — Context-Aware Surface Engineering

A framework for **perceptual visual ergonomics**, **OKLCH design-token architecture (W3C Design Tokens Community Group DTCG 2025.10 specification)**, and **deterministic WCAG 2.2 contrast verification** for software interfaces, dense analytical consoles, and *Human-on-the-Loop* supervision cockpits.

> **100% Standalone, composable by choice.** Any Web, Mobile, or Design System project can adopt **CASE** independently (zero runtime dependency on other frameworks), or activate it automatically as the visual surface layer of **[CAPE](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape)** / **[CAFE](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cafe)**.

---

## Why CASE Exists

LLM-generated interfaces (and design systems built on sRGB/HSL palettes checked by eye) suffer from recurring optical failures:
- **Absolute polarities (`#000000` / `#FFFFFF`):** induce corneal halation and accommodative eye fatigue (`CASE-T1-02` / `CASE-X-01`).
- **Unmeasured contrast:** text that reads well on one display disappears on cards, overlays or in glare; CASE measures every text color against every surface (`CASE-T1-01` / `CASE-X-02`).
- **Perceptual hue non-uniformity:** semantic accents in HSL vary sharply in perceived brightness; CASE mandates **equi-luminant OKLCH** (`CASE-T1-05`) and luminance-stepped elevation without black drop shadows on dark themes (`CASE-T2-04` / `CASE-X-03`).

---

## 1. Standalone Usage (Any UI Project)

### Option A — Via Agent Skill (For UI-generating or reviewing agents)
Install only the `case-surface` skill into your coding agent (Claude Code, Antigravity, Cursor, Codex, Kiro, OpenCode):

```bash
npx skills add tutume/ca-agentic-engineering --skill case-surface
```

### Option B — Use the DTCG Tokens + Contrast Linter Directly (Zero External Dependencies)
1. Copy [`tokens/case.tokens.json`](tokens/case.tokens.json) (`light-warm` and `dark-slate` OKLCH themes in the **W3C DTCG 2025.10** Color Module object format) or the CSS custom properties in [`BASE_DESIGN_SYSTEM.md`](BASE_DESIGN_SYSTEM.md) into your project.
2. Run the deterministic contrast validator (pure Python 3 stdlib, zero external packages) locally or in CI against your token file:
   ```bash
   python3 capability/case_lint.py path/to/your.tokens.json
   # Or enforce Profile B (Glanceable, 7:1 primary and secondary):
   python3 capability/case_lint.py --profile glanceable path/to/your.tokens.json
   ```

---

## 2. Optional Integration in the Context-Aware Ecosystem

When combined with sibling modules (`https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape`):

| Optional Module | Location | How it connects to CASE |
| :--- | :--- | :--- |
| **CAPE** | `tutume/ca-agentic-engineering` (`frameworks/cape`) | When `C13_ui_surface` in `.cape/manifest.yaml` is `analytical` or `glanceable`, CAPE delegates visual auditing to `CASE-*` invariants and `case_lint.py`. |
| **CAFE** | `tutume/ca-agentic-engineering` (`frameworks/cafe`) | Prototypes in the *Fluid Zone* start with pre-calibrated `CASE` tokens so rapid iterations avoid broken contrast from day one. |
| **SHAPE / HotL** | `tutume/ca-agentic-engineering` (`frameworks/shape`) | *Profile A (Dense Analytical Workflows)* governs the ergonomics of dashboards and *Cognitive Diffs* used by humans supervising agent swarms. |

---

## Module Structure

```text
frameworks/case/
├── CASE.md                      # ★ Canonical specification (Tiers 1–3, Profiles A/B, Prohibitions CASE-X-*)
├── tokens/case.tokens.json      # ★ Semantic OKLCH tokens in DTCG 2025.10 object format (W3C Community Group)
├── BASE_DESIGN_SYSTEM.md        # Reference CSS Custom Properties (:root) mapping
└── capability/
    ├── case_lint.py             # Deterministic contrast & OKLCH linter (zero dependencies)
    └── case-surface.SKILL.md    # Source of the Agent Skill (distributed in skills/case-surface/)
```

## Standalone Verification

```bash
python3 frameworks/case/capability/case_lint.py frameworks/case/tokens/case.tokens.json
```
