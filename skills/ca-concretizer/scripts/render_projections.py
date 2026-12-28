#!/usr/bin/env python3
"""
Dual-Plane Projection Renderer (Machine-Canonical -> Human-Projected).

Reads atomic Intent Spec files (`docs/stories/STORY-*.md` or `stories/STORY-*.md` with YAML frontmatter)
so parallel agents never collide on a single Markdown file, and deterministically generates human-readable
summary views (`STORIES.projected.md` and `ROADMAP.projected.md`).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

VALID_HORIZONS = ("now", "next", "soon", "quarter", "long", "someday")
# Documented values of the optional fields; an empty or absent field takes the default.
VALID_VALUES = {
    "type": ("feat", "fix", "adapt", "refactor", "spike", "incident"),
    "door": ("type-1", "type-2"),
    "risk": ("low", "medium", "high", "critical"),
    "status": ("open", "in_progress", "done", "dropped"),
}
BLOCK_SCALAR = re.compile(r"[|>][0-9+-]*(\s+#.*)?")


def _parse_yaml_scalar(raw_val: str, context: str) -> str:
    val = raw_val.strip()
    if not val or val.startswith("#"):
        return ""
    if BLOCK_SCALAR.fullmatch(val):
        raise ValueError(f"{context}: block scalar ({val[0]}) is not supported; write the value on one line")

    if val.startswith('"'):
        out: list[str] = []
        i = 1
        escaped = False
        while i < len(val):
            ch = val[i]
            if escaped:
                escape_map = {"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\"}
                out.append(escape_map.get(ch, ch))
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                rest = val[i + 1 :].strip()
                if rest and not rest.startswith("#"):
                    raise ValueError(f"{context}: unexpected trailing text after quoted string: {rest!r}")
                return "".join(out).strip()
            else:
                out.append(ch)
            i += 1
        raise ValueError(f"{context}: unclosed double-quoted YAML scalar")

    if val.startswith("'"):
        out = []
        i = 1
        while i < len(val):
            ch = val[i]
            if ch == "'":
                if i + 1 < len(val) and val[i + 1] == "'":
                    out.append("'")
                    i += 2
                    continue
                rest = val[i + 1 :].strip()
                if rest and not rest.startswith("#"):
                    raise ValueError(f"{context}: unexpected trailing text after quoted string: {rest!r}")
                return "".join(out).strip()
            out.append(ch)
            i += 1
        raise ValueError(f"{context}: unclosed single-quoted YAML scalar")

    # Unquoted YAML scalar: strip `# ...` preceded by whitespace
    idx = val.find(" #")
    if idx == -1:
        idx = val.find("\t#")
    if idx != -1:
        val = val[:idx]
    return val.strip()


def _md_cell(val: str) -> str:
    return " ".join(val.splitlines()).replace("|", "\\|").strip()


def parse_frontmatter(text: str, source_name: str = "<story>") -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{source_name}: missing opening YAML frontmatter delimiter '---'")

    meta: dict[str, str] = {}
    closed = False
    key_has_value = False  # a key with no value may be followed by nested or "- item" lines
    for lineno, line in enumerate(lines[1:], start=2):
        stripped = line.strip()
        if stripped == "---":
            closed = True
            break
        if not stripped or stripped.startswith("#"):
            continue
        # Ignore indented nested keys so they never clobber top-level frontmatter fields.
        # Under a key that already has a value, an indented line is the rest of that value.
        if line[0].isspace():
            if key_has_value:
                raise ValueError(f"{source_name}:{lineno}: write each frontmatter value on one line")
            continue
        if meta and not key_has_value and (stripped == "-" or stripped.startswith("- ")):
            continue
        if ":" not in line:
            raise ValueError(f"{source_name}:{lineno}: malformed frontmatter line (missing ':'): {line!r}")
        k, v = line.split(":", 1)
        key = k.strip()
        if not key:
            raise ValueError(f"{source_name}:{lineno}: empty frontmatter key")
        meta[key] = _parse_yaml_scalar(v, f"{source_name}:{lineno} ({key})")
        key_has_value = bool(meta[key])

    if not closed:
        raise ValueError(f"{source_name}: unclosed YAML frontmatter (missing closing '---')")
    return meta


def render(root: Path) -> None:
    candidates = [(root / "docs" / "stories", root / "docs"), (root / "stories", root)]
    existing = [c for c in candidates if c[0].is_dir()]
    if not existing:
        raise ValueError(f"no Intent Spec folder under {root} (expected docs/stories/ or stories/)")
    with_specs = [c for c in existing if any(c[0].glob("STORY-*.md"))]
    if len(with_specs) > 1:
        print("WARN: both docs/stories/ and stories/ have Intent Specs; rendering docs/stories/", file=sys.stderr)
    stories_dir, out_dir = (with_specs or existing)[0]

    items: list[dict[str, str]] = []
    seen_ids: dict[str, str] = {}
    errors: list[str] = []

    if stories_dir.exists():
        for f in sorted(stories_dir.glob("STORY-*.md")):
            try:
                meta = parse_frontmatter(f.read_text(encoding="utf-8-sig"), f.name)
            except UnicodeDecodeError as exc:
                errors.append(f"{f.name}: not valid UTF-8 ({exc.reason} at byte {exc.start})")
                continue
            except ValueError as exc:
                errors.append(str(exc))
                continue

            story_id = meta.get("id", "").strip()
            if not story_id:
                errors.append(f"{f.name}: missing required frontmatter field 'id'")
                continue

            if story_id in seen_ids:
                errors.append(f"{f.name}: duplicate story id {story_id!r} (already defined in {seen_ids[story_id]})")
                continue
            seen_ids[story_id] = f.name

            hz = (meta.get("horizon") or "next").strip()
            if hz not in VALID_HORIZONS:
                errors.append(
                    f"{f.name}: unknown horizon {hz!r} (expected one of: {', '.join(VALID_HORIZONS)})"
                )
                continue

            invalid = [
                f"{f.name}: unknown {field} {meta[field]!r} (expected one of: {', '.join(allowed)})"
                for field, allowed in VALID_VALUES.items()
                if meta.get(field) and meta[field] not in allowed
            ]
            if invalid:
                errors.extend(invalid)
                continue

            meta["horizon"] = hz
            meta["_file"] = f"stories/{f.name}"
            items.append(meta)

    if errors:
        raise ValueError("\n".join(errors))

    rel_source = stories_dir.relative_to(root).as_posix()
    stories_lines = [
        "# STORIES (Human-Projected View — Do Not Edit Manually)",
        "",
        f"> Generated deterministically from atomic Intent Specs in `{rel_source}/STORY-*.md`.",
        "",
        "| ID | Title | Type | Domain | Horizon | Door | Risk | Status | Source |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    by_horizon: dict[str, list[dict[str, str]]] = {}
    for it in items:
        hz = _md_cell(it.get("horizon", "next") or "next")
        by_horizon.setdefault(hz, []).append(it)
        stories_lines.append(
            f"| `{_md_cell(it.get('id', ''))}` | {_md_cell(it.get('title', ''))} | `{_md_cell(it.get('type', 'feat') or 'feat')}` | "
            f"`{_md_cell(it.get('domain', '-') or '-')}` | `{hz}` | `{_md_cell(it.get('door', 'type-2') or 'type-2')}` | "
            f"`{_md_cell(it.get('risk', 'low') or 'low')}` | `{_md_cell(it.get('status', 'open') or 'open')}` | [{it['_file']}]({it['_file']}) |"
        )

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "STORIES.projected.md").write_text("\n".join(stories_lines) + "\n", encoding="utf-8")

    roadmap_lines = [
        "# ROADMAP (Human-Projected View — Do Not Edit Manually)",
        "",
        f"> Generated deterministically from atomic Intent Specs in `{rel_source}/STORY-*.md`.",
        "",
    ]
    for hz in VALID_HORIZONS:
        bucket = by_horizon.get(hz, [])
        if not bucket:
            continue
        roadmap_lines.append(f"## Horizon: `{hz}`")
        for it in bucket:
            roadmap_lines.append(
                f"- **{_md_cell(it['id'])}** — {_md_cell(it.get('title', ''))} (`{it.get('status') or 'open'}`)"
            )
        roadmap_lines.append("")

    (out_dir / "ROADMAP.projected.md").write_text("\n".join(roadmap_lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Render human projections from atomic SHAPE Intent Specs.")
    parser.add_argument("--root", default=".", help="Repository root containing docs/stories/ or stories/")
    args = parser.parse_args()
    try:
        render(Path(args.root).resolve())
    except ValueError as exc:
        print(f"ERROR: projection rendering failed:\n{exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
