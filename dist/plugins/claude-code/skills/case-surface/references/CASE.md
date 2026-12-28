---
title: CASE — Context-Aware Surface Engineering
revision: 2026.3
status: experimental
author: "@tutume"
created: 2026-09-10
revised: 2026-12-22
---

# CASE — Context-Aware Surface Engineering

- **revision**: 2026.3
- **status**: experimental
- **author**: @tutume
- **created**: 2026-09-10
- **revised**: 2026-12-22

> CASE is a framework of interface surface **principles** grounded in human visual ergonomics, cognitive load theory, and optical physics. Its central thesis: **context dictates the surface**. Ambient illuminance, operational duration, focal distance, and information density take absolute precedence over aesthetic trends. Pure black-and-white polarities fatigue human vision; surfaces must be calibrated perceptually to sustain prolonged analytical workflows.

CASE is **dated by design**. It versions by calendar (CalVer, revision `YYYY.N`) to acknowledge evolving display hardware, color science standards, and visual physiology research.

Every entry has a **stable code** (`CASE-<section>-<number>`) so it can be cited unambiguously in ADRs, design system governance, and UI code reviews. Canonical W3C Design Tokens Community Group (**DTCG 2025.10**) tokens live in [`tokens/case.tokens.json`](https://github.com/tutume/ca-agentic-engineering/blob/main/frameworks/case/tokens/case.tokens.json) and are verified deterministically via [`capability/case_lint.py`](https://github.com/tutume/ca-agentic-engineering/blob/main/frameworks/case/capability/case_lint.py).

---

## Part 0 — Architectural Foundations

* **WCAG 2.2 as the verified floor:** every text and surface pair is measured with the WCAG 2.2 contrast ratio (SC 1.4.3, 1.4.6 and 1.4.11), the reference accessibility law and audits point to. The ratio has known limits, above all on dark surfaces, so CASE adds constraints it does not cover: no pure polarities, luminance-stepped elevation and equi-luminant accents.
* **OKLCH over sRGB / HSL:** Standard color spaces are perceptually non-uniform (e.g., in HSL, pure yellow and pure blue share L = 50%, yet perceived brightness differs dramatically). CASE mandates **OKLCH**, where lightness (L) corresponds directly to human perceived brightness across all hues.
* **Selenized Symmetrical Model:** CASE adopts the structural logic of Jan Warchoł's **Selenized**, ensuring that switching between positive and negative polarities preserves equivalent perceptual contrast floors and role hierarchy across typography, structural scaffolding, and semantic indicators.
* **Rejection of Pure Polarities:** Absolute black (`#000000`) and pure white (`#FFFFFF`) extremes induce photophobia, extreme pupil contraction, or corneal halation (glare around glyphs caused by pupil dilation in astigmatic eyes). CASE mandates moderated surfaces across all modes.

---

## Part I — Tiers

### Tier 1 — Mandatory (Invariants)

Non-negotiable visual invariants across all software surfaces.

| Code | Principle | Definition | Concretized by |
|---|---|---|---|
| `CASE-T1-01` | **Measured Contrast** | Every text, control boundary and accent is measured against every surface it sits on. Text never drops below 4.5:1; primary text holds 7:1. | WCAG 2.2 contrast ratio on the rendered color; 3:1 for non-text. |
| `CASE-T1-02` | **No Absolute Polarities** | Never use `#000000` as a background under bright text, nor `#FFFFFF` under pure black text. Surface luminance must be capped and floored to protect pupil accommodation. | Muted Dark bases (slate/charcoal); Warm Light bases (paper/eggshell). |
| `CASE-T1-03` | **Chromatically Neutral Scaffolding** | Structural layout elements (table borders, cell dividers, tree-view lines) must never visually compete with the primary data payload. | Low-contrast decorative dividers and subtle surface luminance shifting rather than stark lines. A boundary needed to identify a control still needs 3:1. |
| `CASE-T1-04` | **Foveal Acuity Priority** | Information density must never compromise the critical mass required for character identification. As font size decreases, font weight and perceptual contrast must scale upward. | Relaxed 3:1 text contrast only at large sizes (24px regular or 18.66px bold, WCAG 2.2); weight 400 or heavier for small text. |
| `CASE-T1-05` | **Chromatic Luminance Uniformity** | Semantic status accents (success, warning, error, info) sharing the same functional plane must maintain uniform perceptual lightness (L). | Equi-luminant OKLCH token derivation across all semantic hues. |

---

### Tier 2 — Conditional (Context-Driven)

Activated by environmental, hardware, or workload constraints.

| Code | Principle | When to apply | Concretized by |
|---|---|---|---|
| `CASE-T2-01` | **Data Density Optimization** | When designing desktop analytical applications, data grids, or operational consoles (> 1 hour continuous sessions). | Tonal background shifting (ΔL ≤ 0.04) instead of cell outlines; compact vertical cadence; zero decorative elevations. |
| `CASE-T2-02` | **Ambient Lux Resilience** | When interfaces operate on mobile devices, field screens, or environments with uncontrolled outdoor/direct lighting (> 2,000 lux). | Positive polarity (Light Mode); 7:1 for primary and secondary text; high-contrast container edges. |
| `CASE-T2-03` | **Circadian & Surrounding Balance** | When software operates continuously across day/night cycles without human reconfiguration. | Matching display luminance to ambient room illuminance rather than wall-clock time; elimination of ocular ciliary muscle spasms. |
| `CASE-T2-04` | **Elevation via Luminance, Not Shadows** | When rendering z-index layers (modals, dropdowns, flyouts, tooltips) on dark surfaces. | Successive lightness increments in the surface layer stack; total omission of black drop shadows. |
| `CASE-T2-05` | **Chromatic Attenuation on Dark Bases** | When displaying alerts, badges, or syntax highlighting on dark/muted surfaces. | Reducing chroma (C) and elevating lightness (L) on dark surfaces to prevent optical vibration (chromostereopsis). |
| `CASE-T2-06` | **Configurable Contrast Stepping** | In mission-critical data monitoring where operators have variable visual acuity or severe astigmatism. | User-selectable contrast presets (`Soft`, `Standard`, `High-Contrast`) governing structural and typographic tokens. |

---

### Tier 3 — Optional & Heuristics

Specialized practices and rules of thumb.

| Code | Item | Type | Context |
|---|---|---|---|
| `CASE-T3-01` | **Paper-First Base** | Heuristic | When building interfaces dedicated to sustained long-form reading or markdown documentation (> 2 hours). Warm, low-reflectance parchment bases. |
| `CASE-T3-02` | **Render Engine Weight Compensation** | Practice | When font-smoothing discrepancies between OS text engines (e.g., macOS CoreText vs. Linux FreeType) alter perceived font weights on dark backgrounds. |
| `CASE-T3-03` | **Tabular Numeric Stabilization** | Practice | In interfaces displaying real-time data, financial ledgers, or metric comparison tables. Mandating tabular (monospaced) figures to avoid visual jitter. |

---

## Part II — Contextual Operational Profiles

### Profile A: Dense Analytical Workflows (Desktop Enterprise / IDEs / Grids)
* **Operational Scope:** Sustained analytical work (2 to 8 hours); fixed viewing distance (50–70 cm); controlled illuminance (300–500 lux).
* **Surface Invariant:** **Warm Light** by default; **Slate Dark** as secondary. Both modes must meet the same Profile A contrast floors: 7:1 primary text, 4.5:1 secondary and tertiary, 3:1 strong borders and accents.
* **Ergonomic Constraint:** Delimitation between records and columns must rely primarily on background luminance stepping (ΔL ≤ 0.04) rather than spatial padding or dark grid lines, minimizing ocular scanning fatigue.

### Profile B: Glanceable & Transient Dashboards (Mobile / Field Interfaces)
* **Operational Scope:** Episodic check-ins (10 to 60 seconds); variable viewing distances (25–40 cm); high ambient volatility (50 to  50,000+ lux).
* **Surface Invariant:** **Lux-Adaptive Polarity**, switching to positive polarity above 2,000 lux (`CASE-T2-02`).
* **Ergonomic Constraint:** Prioritizes optical resilience against glare over long-term ocular comfort. Requires 7:1 for primary and secondary text and saturated semantic markers to ensure instant recognition at a glance.

---

## Part III — Prohibitions (Anti-Patterns)

Mandatory negative constraints. Infringements must fail interface reviews and accessibility audits.

| Code | Prohibition | Engineering Rationale |
|---|---|---|
| `CASE-X-01` | **DO NOT pair pure `#000000` with pure `#FFFFFF`** | Induces extreme corneal halation and retinal after-images, creating ocular strain in users with astigmatism. |
| `CASE-X-02` | **DO NOT approve contrast by eye** | A palette that looks fine on one calibrated display fails on another. Contrast must be measured by the linter. |
| `CASE-X-03` | **DO NOT use black drop shadows on dark surfaces** | Drop shadows are optically invisible on dark backgrounds. Z-index elevation on dark themes must be expressed strictly via surface luminance stepping (`CASE-T2-04`). |
| `CASE-X-04` | **DO NOT convey state exclusively via Hue** | Color vision deficiencies and ambient glare wash out hue discrimination. Every semantic state must pair color with shape, icon, or explicit typography. |
| `CASE-X-05` | **DO NOT use saturated opposing primaries on dark surfaces** | Saturated red-blue or green-red pairings on dark planes cause chromostereopsis (inability of the lens to focus both wavelengths simultaneously), causing headaches and visual blur. |
