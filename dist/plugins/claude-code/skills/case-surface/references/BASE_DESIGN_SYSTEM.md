# Design System — Surface & Token Specification

## 1. Three-Layer Token Architecture

* **Primitive Tokens (optional, not shipped here):** a project may derive its own neutral OKLCH palette (e.g. `slate-50` through `slate-950`); CASE ships only the semantic layer below.
* **Semantic Tokens:** Role-oriented variables decoupled from raw colors, focused on function and luminance elevation:
  * Surfaces: `surface-base`, `surface-raised`, `surface-overlay`.
  * Typography: `text-primary`, `text-secondary`, `text-tertiary`.
  * Borders: `border-subtle`, `border-strong`.
  * Accents: `accent-info`, `accent-warning`, `accent-danger`, `accent-success`.
* **Component Tokens:** Direct mappings to semantic tokens (e.g. `table-row-hover: var(--case-surface-raised)`).

---

## 2. Semantic Token Implementation (OKLCH, WCAG 2.2 Checked)

```css
/* Core Semantic Token Mapping (OKLCH — Profile A: Analytical) */
:root[data-theme="light-warm"] {
  --case-surface-base:       oklch(0.975 0.008 85);  /* Paper parchment (no pure #FFFFFF) */
  --case-surface-raised:     oklch(0.995 0.003 85);  /* Subtle card lift */
  --case-surface-overlay:    oklch(0.950 0.010 85);  /* Recessed wells / overlays */

  --case-border-subtle:      oklch(0.875 0.008 85);  /* Decorative divider (CASE-T1-03) */
  --case-border-strong:      oklch(0.618 0.012 85);  /* Control boundary, >= 3:1 */

  --case-text-primary:       oklch(0.200 0.015 60);  /* Deep charcoal, >= 7:1 */
  --case-text-secondary:     oklch(0.419 0.012 60);  /* Secondary read, >= 7:1 */
  --case-text-tertiary:      oklch(0.520 0.010 60);  /* Scaffolding labels, >= 4.5:1 */

  --case-accent-info:        oklch(0.550 0.120 240);
  --case-accent-warning:     oklch(0.550 0.115 75);
  --case-accent-danger:      oklch(0.550 0.180 25);
  --case-accent-success:     oklch(0.550 0.140 145);
}

:root[data-theme="dark-slate"] {
  --case-surface-base:       oklch(0.210 0.015 250); /* Deep slate charcoal (no pure #000000) */
  --case-surface-raised:     oklch(0.250 0.018 250); /* Elevation step 1 (CASE-T2-04) */
  --case-surface-overlay:    oklch(0.290 0.020 250); /* Elevation step 2 (CASE-T2-04) */

  --case-border-subtle:      oklch(0.460 0.015 250); /* Decorative divider (CASE-T1-03) */
  --case-border-strong:      oklch(0.560 0.018 250); /* Control boundary, >= 3:1 */

  --case-text-primary:       oklch(0.900 0.008 250); /* Soft ivory, >= 7:1 */
  --case-text-secondary:     oklch(0.760 0.010 250); /* Secondary read, >= 4.5:1 */
  --case-text-tertiary:      oklch(0.680 0.010 250); /* Muted captions, >= 4.5:1 */

  /* Attenuated chroma for dark mode to prevent chromostereopsis (CASE-T2-05) */
  --case-accent-info:        oklch(0.720 0.080 240);
  --case-accent-warning:     oklch(0.720 0.090 75);
  --case-accent-danger:      oklch(0.700 0.110 25);
  --case-accent-success:     oklch(0.720 0.090 145);
}
```
