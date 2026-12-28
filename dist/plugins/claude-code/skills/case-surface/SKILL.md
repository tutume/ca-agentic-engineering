---
name: case-surface
description: Perceptual visual ergonomics, W3C DTCG 2025.10 OKLCH design tokens, and deterministic WCAG 2.2 contrast verification (`case_lint.py`) from CASE (Context-Aware Surface Engineering). Trigger whenever CAPE `C13_ui_surface` is `analytical` or `glanceable`, when building UI prototypes in CAFE, when designing Human-on-the-Loop dashboards/cockpits, or when auditing CSS/design tokens for contrast and polarity strain.
---

# CASE Surface — Perceptual Ergonomics, OKLCH Tokens & Contrast Verification

Applies **CASE (Context-Aware Surface Engineering)** (`references/CASE.md`) so AI-generated interfaces and human supervision cockpits respect ocular physiology instead of aesthetic trends.

## 1. Provision Baseline Tokens in a Target Project

1. Copy `references/case.tokens.json` (W3C Design Tokens Community Group **DTCG 2025.10** Color Module object format, `light-warm` parchment & `dark-slate` themes in **OKLCH**) into the target project's existing design/styles directory (e.g. `src/tokens/case.tokens.json`, `styles/case.tokens.json`), or into `.cape/tokens/case.tokens.json` when no frontend token folder exists yet — avoiding unsolicited root directory clutter (and/or map CSS variables per `references/BASE_DESIGN_SYSTEM.md`).
2. Select the active **Contextual Operational Profile** from `.cape/manifest.yaml` (`state.C13_ui_surface`):
   - **`analytical`** (sustained desktop/IDE/grid work, 2–8h): default `light-warm`, secondary `dark-slate`; use subtle luminance stepping ($\Delta L \le 0.04$) instead of heavy grid lines; enforce tabular numerals (`font-variant-numeric: tabular-nums`) on metrics/tables (`CASE-T3-03`).
   - **`glanceable`** (mobile/field/volatile lux, 10–60s): lux-adaptive polarity, 7:1 for primary and secondary text, pair every color state with shape/icon/label (`CASE-X-04`).

## 2. Mandatory Negative Constraints (`CASE-X-01..X-05`)

- **NEVER** pair pure `#000000` with pure `#FFFFFF` (`CASE-X-01` / `CASE-T1-02` — prevents corneal halation).
- **NEVER** estimate contrast by eye (`CASE-X-02`) — always run `case_lint.py`.
- **NEVER** use black drop shadows for elevation on dark surfaces (`CASE-X-03` — step surface lightness upward: `base < raised < overlay`, `CASE-T2-04`).
- **NEVER** convey semantic state via hue alone (`CASE-X-04`) or pair saturated opposing primaries on dark planes (`CASE-X-05` — chromostereopsis).

## 3. Deterministic Contrast & OKLCH Verification

Never guess contrast math. Run the bundled zero-dependency verifier against a token file that uses the DTCG OKLCH color format (it checks CASE invariants, not full DTCG conformance):

```bash
# Profile A — Dense Analytical Workflows (default: 7:1 primary, 4.5:1 secondary and tertiary)
python3 <this-skill>/scripts/case_lint.py <path-to-case.tokens.json>

# Profile B — Glanceable & Transient Dashboards (7:1 primary and secondary)
python3 <this-skill>/scripts/case_lint.py --profile glanceable <path-to-case.tokens.json>
```

Without a path, the linter checks the project's `.cape/tokens/`, `src/tokens/`, `src/styles/`, `styles/` or `tokens/` file first and falls back to the bundled reference; the report prints which file it read.

Thresholds enforced automatically (WCAG 2.2 contrast ratio):
- **No pure polarities:** no surface may render as `#000000` or `#FFFFFF` (`CASE-T1-02` / `CASE-X-01`).
- **Profile A (`analytical`, default):** text on every surface at 7:1 (`text.primary`) and 4.5:1 (all others) (`CASE-T1-01`).
- **Profile B (`glanceable`):** 7:1 for `text.primary` and `text.secondary` (`CASE-T2-02`). The bundled `light-warm` theme passes; `dark-slate` is calibrated for Profile A.
- **Non-text:** accents and `border.strong` / `border.focus` at 3:1; `border.subtle` is decorative.
- **Opaque, in-gamut colors** only; misshaped themes fail instead of being skipped.
- **Equi-luminant accents:** semantic accents keep uniform lightness ($\Delta L \le 0.03$, `CASE-T1-05`).
- **Dark-surface elevation:** dark surfaces step upward in lightness (`base < raised < overlay`, `CASE-T2-04`).

## Verification

- `scripts/case_lint.py` exits `0` on the project's token file.

Self-check of this skill's own files, from its folder or the one above (it changes nothing in the skill):

```bash
cd case-surface 2>/dev/null || true
python3 -B scripts/case_lint.py references/case.tokens.json
```
