#!/usr/bin/env python3
"""
CAFE Standalone Lifecycle Gate (`cafe_gate.py`).

Zero external dependencies (Python 3 stdlib only). Allows `cafe-orchestrator`
to operate 100% standalone without `Taskfile.yml` or `ca-concretizer`.

Subcommands:
  fluid-check [--init-manifest]   Check the manifest stage and that git tracks no secret-looking file names.
  harden [--cmd "<cmd>"]          fluid-check, plus AGENTS.md, C10 criterion owner and your command.
  gate --cmd "<cmd>"              harden, plus every required trigger answered, no citizen with a risk signal
                                  and your release checks: --cmd is required.

The script does not evaluate CAPE Tier 1 or Tier 2 by itself, and it reads file names, not file contents.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

SENSITIVE_PATH_RE = re.compile(
    r"(^|/)\.env([._-][^/]+)?$|(^|/)[^/]+\.env$|(^|/)\.envrc([._-][^/]+)?$"
    r"|(^|/)\.?secrets$|(^|/)\.?secrets\.(ya?ml|json|env|toml|ini|txt)$"
    # Anything under a secrets folder, except source code and documentation.
    r"|(^|/)\.?secrets/(?!.*\.(py|ts|tsx|js|jsx|mjs|go|rs|rb|java|kt|swift|md|mdx|html|css|snap)$|(.*/)?\.git(keep|ignore)$).+$",
    re.IGNORECASE,
)
SAFE_TEMPLATE_RE = re.compile(r"\.(example|sample|template|dist)(\.(ya?ml|json|toml|ini|env|txt))?$|\.d\.ts$", re.IGNORECASE)
VALID_STAGES = ("fluid", "hardening", "production")
STAGE_KEY_RE = re.compile(r"^lifecycle_stage:", re.MULTILINE)
STAGE_LINE_RE = re.compile(
    r'^lifecycle_stage:[ \t]*(["\']?)(fluid|hardening|production)\1[ \t]*(#.*)?$',
    re.MULTILINE,
)
AI_EDITS_RE = re.compile(r"^\s+C9_ai_edits_repo:\s*true\b", re.MULTILINE)
CRITERION_OWNER_RE = re.compile(
    r"^\s+C10_criterion_owner:\s*[\"']?(human-codeowners|judge-agent|property-tests|external-oracle)\b",
    re.MULTILINE,
)

MINIMAL_MANIFEST_TMPL = """\
# .cape/manifest.yaml — minimal CAFE context manifest (CAPE 2026.7 schema)
cape_version: "2026.7"
generated: "{today}"
lifecycle_stage: "{stage}"
agentic_maturity: "citizen"
state:
  C1_network_production_thirdparty: false
  C2_unsupervised: false
  C3_distributed_retries: false
  C4_exposes_api: false
  C5_complex_domain: false
  C6_cloud_native: false
  C7_controlled_release: false
  C8_high_rollback_decision: false
  C9_ai_edits_repo: true
  C10_criterion_owner: null
  C11_supplychain_regulated_or_ai_components: false
  C12_scale_tier: "S0"
  C13_ui_surface: "none"
tier2_active: []
guardrails_capeai: [all]
instruction_targets:
  - AGENTS.md
"""


def _read_legacy_stage(root: Path) -> str:
    legacy = root / ".cafe" / "state.json"
    if not legacy.is_file():
        return "fluid"
    try:
        doc = json.loads(legacy.read_text(encoding="utf-8"))
        cand = str(doc.get("lifecycle_stage") or doc.get("zone") or "fluid").strip().lower()
        return cand if cand in VALID_STAGES else "fluid"
    except (OSError, json.JSONDecodeError, AttributeError):
        return "fluid"


def ensure_minimal_manifest(root: Path) -> Path:
    manifest = root / ".cape" / "manifest.yaml"
    if manifest.is_file():
        return manifest
    stage = _read_legacy_stage(root)
    manifest.parent.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()
    manifest.write_text(MINIMAL_MANIFEST_TMPL.format(today=today, stage=stage), encoding="utf-8")
    print(f"INFO: created minimal {manifest.relative_to(root)} (lifecycle_stage: {stage}, agentic_maturity: citizen)")
    return manifest


def is_sensitive(path: str) -> bool:
    norm = path.replace("\\", "/")
    return bool(SENSITIVE_PATH_RE.search(norm)) and not SAFE_TEMPLATE_RE.search(norm)


def is_sops_encrypted(text: str) -> bool:
    """True only when SOPS metadata is present and every value outside it is encrypted."""
    # A value as SOPS writes it (getsops/sops, aes/cipher.go).
    v = r"ENC\[AES256_GCM,data:[A-Za-z0-9+/=]*,iv:[A-Za-z0-9+/=]+,tag:[A-Za-z0-9+/=]+,type:[a-z]+\]"
    if text.lstrip().startswith("{"):
        try:
            doc = json.loads(text)
        except ValueError:
            return False
        meta = doc.get("sops") if isinstance(doc, dict) else None
        if not isinstance(meta, dict) or not re.fullmatch(v, str(meta.get("mac"))):
            return False
        pending = [value for key, value in doc.items() if key != "sops"]
        while pending:
            value = pending.pop()
            if isinstance(value, (dict, list)):
                pending.extend(value.values() if isinstance(value, dict) else value)
            elif value not in (None, "") and not (isinstance(value, str) and re.fullmatch(v, value)):
                return False
        return True
    lines = text.splitlines()
    if any(line.startswith("sops_mac=ENC[") for line in lines):  # dotenv
        allowed = r"(#" + v + r")?|sops_\w+=.*|[A-Za-z_][\w.-]*=(" + v + r")?"
        return all(re.fullmatch(allowed, line) for line in lines)
    in_meta = mac = False
    if "[sops]" in lines:  # ini
        allowed = r"\s*([;#]\s*" + v + r")?|[^=\[\];#]+=\s*(" + v + r")?\s*"
        for line in lines:
            if re.fullmatch(r"\[.*\]\s*", line):
                in_meta = line.strip() == "[sops]"
            elif in_meta:
                mac = mac or bool(re.fullmatch(r"mac\s*=\s*" + v, line))
            elif not re.fullmatch(allowed, line):
                return False
        return mac
    key = r"(?:\x22[^\x22]*\x22|\x27[^\x27]*\x27|[^\s#\x22\x27\[\]{}:-][^#\x22\x27\[\]{}:]*)"
    leaf = r"(?: +(?:" + v + r"|\x22\x22|\x27\x27|\[\]|\{\}|null|~))?"
    allowed = r"\s*|---|\s*#" + v + r"|\s*(?:- )*(?:" + key + r":" + leaf + r"|" + v + r"|-)\s*"
    for line in lines:  # yaml
        if in_meta and (not line.strip() or line[0] in " \t"):
            mac = mac or bool(re.fullmatch(r"\s+mac:\s*" + v, line))
            continue
        in_meta = line.rstrip() == "sops:"
        if not in_meta and not re.fullmatch(allowed, line):
            return False
    return mac


def is_tracked_encrypted(top: str, path: str) -> bool:
    """Reads what git holds, not the working copy, which may differ from what gets pushed."""
    res = subprocess.run(["git", "-C", top, "cat-file", "blob", f":{path}"], capture_output=True, check=False)
    return res.returncode == 0 and is_sops_encrypted(res.stdout.decode("utf-8", "replace"))


def check_tracked_secrets(root: Path, require_git: bool) -> list[str]:
    """Checks the names of every file git tracks in the whole repository that contains `root`."""
    top = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=False
    )
    if top.returncode != 0:
        if require_git:
            return ["not a git repository: the tracked-secrets check cannot run"]
        print("WARN: not a git repository; tracked-secrets check skipped")
        return []
    res = subprocess.run(["git", "-C", top.stdout.strip(), "ls-files", "-z"], capture_output=True, check=False)
    if res.returncode != 0:
        return [f"git ls-files failed: {res.stderr.decode(errors='replace').strip()}"]
    tracked = res.stdout.decode("utf-8", "surrogateescape").split("\0")
    named = [p for p in tracked if p and is_sensitive(p)]
    leaked = [p for p in named if not is_tracked_encrypted(top.stdout.strip(), p)]
    if len(named) > len(leaked):
        print(f"SOPS-encrypted, accepted: {[p for p in named if p not in leaked]}")
    return [f"sensitive files tracked in git: {leaked}"] if leaked else []


def run_fluid_check(root: Path, init_manifest: bool, leaving_fluid: bool = False) -> list[str]:
    errors: list[str] = []
    manifest = root / ".cape" / "manifest.yaml"
    if not manifest.is_file():
        if init_manifest:
            manifest = ensure_minimal_manifest(root)
        else:
            errors.append(
                "missing .cape/manifest.yaml (re-run with --init-manifest to bootstrap a minimal fluid manifest)"
            )
            return errors

    text = manifest.read_text(encoding="utf-8")
    declared = STAGE_LINE_RE.search(text)
    if STAGE_KEY_RE.search(text) and not declared:
        errors.append(".cape/manifest.yaml has an invalid lifecycle_stage (fluid|hardening|production)")
    stage = declared.group(2) if declared else "fluid"
    if (leaving_fluid or stage != "fluid") and AI_EDITS_RE.search(text) and not CRITERION_OWNER_RE.search(text):
        errors.append(
            "C10_criterion_owner must be set outside the fluid zone when C9_ai_edits_repo is true "
            "(human-codeowners | judge-agent | property-tests | external-oracle)"
        )

    errors.extend(check_tracked_secrets(root, require_git=leaving_fluid))
    return errors


# What the CAPE manifest schema requires (tests/test_cafe.py keeps these equal to it).
REQUIRED_KEYS = ("cape_version", "generated", "state", "tier2_active", "guardrails_capeai", "instruction_targets")
REQUIRED_TRIGGERS = (
    "C1_network_production_thirdparty",
    "C2_unsupervised",
    "C3_distributed_retries",
    "C4_exposes_api",
    "C5_complex_domain",
    "C6_cloud_native",
    "C7_controlled_release",
    "C8_high_rollback_decision",
    "C9_ai_edits_repo",
    "C10_criterion_owner",
    "C11_supplychain_regulated_or_ai_components",
)
# Triggers that are not true/false. C12 and C13 are optional, but checked when present.
TRIGGER_VALUES = {
    "C10_criterion_owner": r"human-codeowners|judge-agent|property-tests|external-oracle|null|~|",
    "C12_scale_tier": r"S0|S1|S2",
    "C13_ui_surface": r"none|analytical|glanceable",
}
CITIZEN_SIGNALS = ("C1_network_production_thirdparty", "C2_unsupervised", "C11_supplychain_regulated_or_ai_components")


def check_release_manifest(text: str) -> list[str]:
    """What production depends on: the schema's keys, every trigger answered, and graduation."""
    errors = [f".cape/manifest.yaml is missing `{key}:`" for key in REQUIRED_KEYS if not re.search(rf"^{key}:", text, re.M)]
    block = re.search(r"^state:[ \t]*(?:#.*)?\n((?:(?:[ \t]+.*|[ \t]*(?:#.*)?)(?:\n|$))*)", text, re.M)
    answers = dict(re.findall(r"^[ \t]+(C\d+_\w+):[ \t]*([^#\n]*)", block[1] if block else "", re.M))
    for key in dict.fromkeys((*REQUIRED_TRIGGERS, *TRIGGER_VALUES)):
        if key not in answers:
            if key in REQUIRED_TRIGGERS:
                errors.append(f".cape/manifest.yaml does not answer `{key}` under `state:`")
            continue
        value = answers[key].strip()
        allowed = TRIGGER_VALUES.get(key)
        if allowed and len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if not re.fullmatch(allowed or "true|false", value):
            errors.append(f".cape/manifest.yaml has an invalid `{key}`: {answers[key].strip() or '(empty)'}")

    if re.search(r"^agentic_maturity:[ \t]*([\"']?)citizen\1[ \t]*(#.*)?$", text, re.M):
        crossed = [key for key in CITIZEN_SIGNALS if answers.get(key, "").strip() == "true"]
        if crossed:
            errors.append(
                f"a citizen project with {', '.join(crossed)} true cannot go to production: "
                "run `graduate` to hand it to Engineering"
            )
    return errors


def run_shell_cmd(root: Path, cmd: str) -> list[str]:
    if not cmd.strip():
        return []
    res = subprocess.run(["sh", "-c", cmd], cwd=root, capture_output=False, text=True)
    if res.returncode != 0:
        return [f"gate command failed (exit {res.returncode}): {cmd}"]
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description="CAFE standalone lifecycle gate.")
    parser.add_argument(
        "command",
        choices=("fluid-check", "harden", "gate"),
        help="Gate stage to verify.",
    )
    parser.add_argument("--root", type=Path, default=Path("."), help="Target repository root (default: .)")
    parser.add_argument(
        "--init-manifest",
        action="store_true",
        help="Create a minimal `.cape/manifest.yaml` (preserving `fluid` or legacy `.cafe/state.json`) if absent.",
    )
    parser.add_argument("--cmd", default="", help="Project test/contract/Tier-2 command to execute; required for `gate`.")
    args = parser.parse_args()

    root = args.root.resolve()
    if not root.is_dir():
        print(f"FAIL: --root is not a directory: {root}", file=sys.stderr)
        return 1
    leaving_fluid = args.command in ("harden", "gate")
    errors = run_fluid_check(root, init_manifest=args.init_manifest, leaving_fluid=leaving_fluid)

    if leaving_fluid and not (root / "AGENTS.md").is_file():
        errors.append("missing AGENTS.md (required before leaving fluid zone)")

    if args.command == "gate":
        if not args.cmd.strip():
            errors.append("gate needs --cmd with the project's release checks: this script runs no tests of its own")
        manifest = root / ".cape" / "manifest.yaml"
        if manifest.is_file():
            errors.extend(check_release_manifest(manifest.read_text(encoding="utf-8")))

    if not errors and args.cmd:
        errors.extend(run_shell_cmd(root, args.cmd))

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    print(f"OK: cafe {args.command} passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
