#!/usr/bin/env python3
"""
CASE Deterministic Surface & Contrast Token Linter (`case-lint`).

Reads W3C Design Tokens Community Group (DTCG) 2025.10 OKLCH color tokens
(object `$value: {colorSpace, components}` and legacy CSS `oklch(...)` strings
during transition) and checks them against CASE invariants. Contrast is the
WCAG 2.2 ratio, computed on the rendered 8-bit sRGB color.

- CASE-X-01 / CASE-T1-02: no surface may render as pure #000000 or #FFFFFF.
- CASE-T1-01 / CASE-T2-02: every text color against every surface.
  - Profile A (`analytical`, default): primary 7:1, secondary and others 4.5:1.
  - Profile B (`glanceable`): primary and secondary 7:1, others 4.5:1.
- Accents and `border.strong` / `border.focus` need 3:1 (non-text contrast).
  `border.subtle` is decorative and has no floor.
- CASE-T1-05: semantic accents share lightness (max delta L <= 0.03).
- CASE-T2-04: dark surfaces step upward in lightness (base < raised < overlay).
- Every color token must be opaque and inside the sRGB gamut.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

OKLCH_RE = re.compile(
    r"^oklch\(\s*([+-]?[0-9]*\.?[0-9]+)(%?)\s+([+-]?[0-9]*\.?[0-9]+)\s+([+-]?[0-9]*\.?[0-9]+)\s*\)$"
)


def parse_oklch(val: Any) -> tuple[float, float, float]:
    # Canonical DTCG 2025.10 Color Module object format
    if isinstance(val, dict):
        space = val.get("colorSpace")
        comps = val.get("components")
        if space != "oklch" or not isinstance(comps, list) or len(comps) != 3:
            raise ValueError(
                f"Expected DTCG 2025.10 oklch object {{colorSpace: 'oklch', components: [L, C, H]}}, got: {val!r}"
            )
        if not all(isinstance(c, (int, float)) and not isinstance(c, bool) for c in comps):
            raise ValueError(f"Expected 3 numeric OKLCH components, got: {comps!r}")
        L, C, H = float(comps[0]), float(comps[1]), float(comps[2])
    elif isinstance(val, str):
        # Legacy CSS oklch(...) string format (transition support)
        m = OKLCH_RE.match(val.strip())
        if not m:
            raise ValueError(f"Expected DTCG oklch object or oklch(L C H) string, got: {val!r}")
        L = float(m.group(1))
        if m.group(2) == "%":
            L /= 100.0
        C, H = float(m.group(3)), float(m.group(4))
    else:
        raise ValueError(f"Expected DTCG oklch object or oklch(L C H) string, got: {val!r}")

    if not (math.isfinite(L) and math.isfinite(C) and math.isfinite(H)):
        raise ValueError(f"OKLCH components must be finite numbers, got: ({L}, {C}, {H})")
    if L < 0.0 or L > 1.0:
        raise ValueError(f"OKLCH lightness L={L} out of valid [0.0, 1.0] range")
    if C < 0.0:
        raise ValueError(f"OKLCH chroma C={C} must be >= 0")
    return L, C, H


def oklch_to_linear_srgb(L: float, C: float, H: float) -> tuple[float, float, float]:
    rad = math.radians(H)
    a = C * math.cos(rad)
    b = C * math.sin(rad)

    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b

    l = l_**3
    m = m_**3
    s = s_**3

    r_lin = +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g_lin = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    b_lin = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return r_lin, g_lin, b_lin


def is_in_srgb_gamut(L: float, C: float, H: float, eps: float = 1e-3) -> bool:
    r_lin, g_lin, b_lin = oklch_to_linear_srgb(L, C, H)
    return min(r_lin, g_lin, b_lin) >= -eps and max(r_lin, g_lin, b_lin) <= 1.0 + eps


def oklch_to_srgb(L: float, C: float, H: float) -> tuple[float, float, float]:
    r_lin, g_lin, b_lin = oklch_to_linear_srgb(L, C, H)

    def to_gamma(c: float) -> float:
        c = max(0.0, min(1.0, c))
        return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1.0 / 2.4)) - 0.055

    return to_gamma(r_lin), to_gamma(g_lin), to_gamma(b_lin)


def relative_luminance(oklch: tuple[float, float, float]) -> float:
    """WCAG 2.2 relative luminance of the color as an 8-bit screen renders it."""
    channels = (round(v * 255) / 255 for v in oklch_to_srgb(*oklch))
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(one: tuple[float, float, float], two: tuple[float, float, float]) -> float:
    light, dark = sorted((relative_luminance(one), relative_luminance(two)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


TEXT_FLOORS = {
    "analytical": {"primary": 7.0},
    "glanceable": {"primary": 7.0, "secondary": 7.0},
}
TEXT_FLOOR_DEFAULT = 4.5
NON_TEXT_FLOOR = 3.0
COLOR_GROUPS = ("surface", "text", "border", "accent")
REQUIRED_TOKENS = {"surface": ("base", "raised", "overlay"), "text": ("primary", "secondary")}


def _has_color(node: Any) -> bool:
    if isinstance(node, dict):
        return "colorSpace" in node or node.get("$type") == "color" or any(_has_color(v) for v in node.values())
    return False


def _parse_group(theme_name: str, group: str, node: Any, errors: list[str]) -> dict[str, tuple[float, float, float]]:
    """Parse every token of a color group; `$root` is a DTCG token name, other `$` keys are metadata."""
    if not isinstance(node, dict):
        errors.append(f"[{theme_name}] Malformed {group} group: expected JSON object, got {type(node).__name__}")
        return {}
    parsed: dict[str, tuple[float, float, float]] = {}
    for key, token in node.items():
        if key.startswith("$") and key != "$root":
            continue
        label = f"{group}.{key}"
        try:
            value = token["$value"]
            color = parse_oklch(value)
        except (KeyError, TypeError, ValueError) as exc:
            errors.append(f"[{theme_name}] Malformed {label} token: {exc}")
            continue
        if isinstance(value, dict) and value.get("alpha", 1) != 1:
            errors.append(
                f"[{theme_name}] {label} has alpha={value.get('alpha')!r}: color tokens must be opaque "
                "so contrast can be verified"
            )
        if not is_in_srgb_gamut(*color):
            errors.append(f"[{theme_name}] Out-of-gamut sRGB color for {label}: OKLCH{color}")
        parsed[key] = color
    return parsed


def _low_contrast(color, surfaces: dict, floor: float) -> str:
    """Describe the surfaces on which `color` misses `floor`, or return ''."""
    misses = [(name, contrast_ratio(color, surface)) for name, surface in surfaces.items()]
    return ", ".join(f"{ratio:.2f}:1 on surface.{name}" for name, ratio in misses if ratio < floor)


def _lint_theme(name: str, theme: dict, profile: str) -> list[str]:
    errors: list[str] = []
    groups: dict[str, dict] = {}
    for key, node in theme.items():
        if key.startswith("$"):
            continue
        if key in COLOR_GROUPS:
            groups[key] = _parse_group(name, key, node, errors)
        elif _has_color(node):
            errors.append(f"[{name}] Unverified color group '{key}' (expected one of: {', '.join(COLOR_GROUPS)})")

    for group, required in REQUIRED_TOKENS.items():
        missing = [k for k in required if k not in groups.get(group, {})]
        if missing:
            errors.append(f"[{name}] Malformed CASE theme tokens: missing or unreadable {group}.{', '.join(missing)}")
    surfaces = groups.get("surface", {})

    for key, color in surfaces.items():
        rendered = {round(v * 255) for v in oklch_to_srgb(*color)}
        if rendered in ({0}, {255}):
            errors.append(
                f"[{name}] CASE-X-01 / CASE-T1-02 violation: surface.{key} renders as pure "
                f"{'#000000' if rendered == {0} else '#FFFFFF'}"
            )

    rule = "CASE-T2-02" if profile == "glanceable" else "CASE-T1-01"
    for key, color in groups.get("text", {}).items():
        if key == "disabled":  # WCAG 2.2 exempts inactive components
            continue
        floor = TEXT_FLOORS[profile].get(key, TEXT_FLOOR_DEFAULT)
        misses = _low_contrast(color, surfaces, floor)
        if misses:
            errors.append(f"[{name}] {rule} violation ({profile}): text.{key} below {floor}:1 ({misses})")

    non_text = [("accent", k, c) for k, c in groups.get("accent", {}).items()]
    non_text += [("border", k, c) for k, c in groups.get("border", {}).items() if k in ("strong", "focus")]
    for group, key, color in non_text:
        misses = _low_contrast(color, surfaces, NON_TEXT_FLOOR)
        if misses:
            errors.append(f"[{name}] {rule} violation: {group}.{key} below {NON_TEXT_FLOOR}:1 ({misses})")

    # CASE-T2-04: dark mode elevation via increasing lightness
    if all(k in surfaces for k in ("base", "raised", "overlay")):
        base, raised, overlay = (surfaces[k][0] for k in ("base", "raised", "overlay"))
        if base < 0.5 and not base < raised < overlay:
            errors.append(
                f"[{name}] CASE-T2-04 violation: dark theme surfaces must step upward in lightness "
                f"(got base={base:.3f}, raised={raised:.3f}, overlay={overlay:.3f})"
            )

    # CASE-T1-05: chromatic luminance uniformity across semantic accents
    lightness = [c[0] for c in groups.get("accent", {}).values()]
    if lightness and max(lightness) - min(lightness) > 0.03 + 1e-9:
        errors.append(
            f"[{name}] CASE-T1-05 violation: semantic accents lightness delta "
            f"{max(lightness) - min(lightness):.3f} > 0.03"
        )
    return errors


def lint_file(path: Path, profile: str = "analytical") -> list[str]:
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Failed to read/parse JSON: {exc}"]

    if not isinstance(doc, dict):
        return ["Token document root must be a JSON object"]

    errors: list[str] = []
    themes_checked = 0

    for theme_name, theme in doc.items():
        if theme_name.startswith("$"):
            continue
        if not isinstance(theme, dict):
            errors.append(
                f"[{theme_name}] Invalid theme entry: expected JSON object, got {type(theme).__name__}"
            )
            continue

        if "surface" not in theme and "text" not in theme:
            # Non-theme DTCG groups (spacing, typography, primitives) are fine; a misshaped theme is not.
            lowered = {k.lower() for k in theme}
            nested = any(isinstance(v, dict) and ("surface" in v or "text" in v) for v in theme.values())
            if lowered & {"surface", "text"}:
                errors.append(f"[{theme_name}] Theme not verified: group names must be lowercase 'surface' and 'text'")
            elif nested:
                errors.append(f"[{theme_name}] Theme not verified: surface/text are nested one level too deep")
            continue

        themes_checked += 1
        errors.extend(_lint_theme(theme_name, theme, profile))

    if themes_checked == 0 and not errors:
        errors.append("No CASE themes found to verify (empty or non-theme token file)")

    return errors


def default_token_path() -> Path | None:
    """The project's own tokens win; the bundled reference file is only a fallback."""
    script_parent = Path(__file__).resolve().parent.parent
    candidates = [
        Path.cwd() / ".cape" / "tokens" / "case.tokens.json",
        Path.cwd() / "src" / "tokens" / "case.tokens.json",
        Path.cwd() / "src" / "styles" / "case.tokens.json",
        Path.cwd() / "styles" / "case.tokens.json",
        Path.cwd() / "tokens" / "case.tokens.json",
        script_parent / "tokens" / "case.tokens.json",
        script_parent / "references" / "case.tokens.json",
    ]
    for cand in candidates:
        if cand.is_file():
            return cand
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="case_lint.py",
        description="Check OKLCH token files (DTCG 2025.10 color format) against CASE contrast & polarity invariants.",
    )
    parser.add_argument(
        "--profile",
        choices=("analytical", "glanceable"),
        default="analytical",
        help="CASE operational profile: 'analytical' (text 7:1 / 4.5:1, default) or 'glanceable' (7:1 / 7:1).",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="Path(s) to *.tokens.json files (defaults to bundled or repo case.tokens.json).",
    )
    args = parser.parse_args(argv)
    targets = [Path(p) for p in args.paths]
    if not targets:
        found = default_token_path()
        if found is None:
            print("✗ no case.tokens.json found in .cape/tokens, src/tokens, src/styles, styles or tokens; pass the file path")
            return 1
        targets = [found]

    failed = False
    for t in targets:
        errs = lint_file(t, profile=args.profile)
        if errs:
            failed = True
            print(f"✗ {t}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"✓ {t} (contrast & OKLCH CASE invariants verified · profile={args.profile})")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
