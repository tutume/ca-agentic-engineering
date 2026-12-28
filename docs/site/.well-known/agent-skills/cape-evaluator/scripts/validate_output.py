#!/usr/bin/env python3
"""
Validate a CAPE evaluator JSON handoff against cape-evaluator.schema.json.

Usage:
    python3 validate_output.py <handoff.json> [<handoff2.json> ...]

Uses the `jsonschema` package when installed; otherwise falls back to a
complete built-in validator of cape-evaluator.schema.json plus semantic
invariants (principle name matching its code + monotonic severity ordering).
"""

from __future__ import annotations

import datetime
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_CANDIDATE_CORES = [HERE.parent / "core", HERE.parent / "references"]
CORE = next((c for c in _CANDIDATE_CORES if (c / "cape-evaluator.schema.json").exists()), _CANDIDATE_CORES[0])
SCHEMA_PATH = CORE / "cape-evaluator.schema.json"

SEVERITY_ORDER = ["blocking", "high", "medium", "suggestion"]
EFFORT = {"low", "medium", "high"}
SCENARIO = {"greenfield", "brownfield", "throwaway"}
FINDING_KEYS = {"severity", "code", "principle", "evidence", "correction", "effort"}
TOP_REQUIRED = {"cape_version", "scenario", "context", "scope", "findings", "next_step"}
TOP_ALLOWED = TOP_REQUIRED | {"drift"}

CALVER_RE = re.compile(r"^[0-9]{4}\.[0-9]+$")
DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
FLIPPED_RE = re.compile(r"^C(1[0-3]|[1-9])$")
# Names each code may be cited with, as CAPE.md declares them (tests keep the two in step).
CAPE_NAMES: dict[str, tuple[str, ...]] = {
    "CAPE-T1-01": ("Simplicity",),
    "CAPE-T1-02": ("Readability",),
    "CAPE-T1-03": ("Single Source of Truth",),
    "CAPE-T1-04": ("Low Coupling and High Cohesion",),
    "CAPE-T1-05": ("Encapsulation and Information Hiding", "Encapsulation / Information Hiding"),
    "CAPE-T1-06": ("Fail Fast",),
    "CAPE-T1-07": ("Verifiability by Design",),
    "CAPE-T2-01": ("Extensibility without Modification",),
    "CAPE-T2-02": ("Domain Alignment",),
    "CAPE-T2-03": ("Environment Independence",),
    "CAPE-T2-04": ("Observability",),
    "CAPE-T2-05": ("Resilience by Design",),
    "CAPE-T2-06": ("Idempotency",),
    "CAPE-T2-07": ("Reversibility of Decisions",),
    "CAPE-T2-08": ("Explicit, Versioned Contracts",),
    "CAPE-T2-09": (
        "Security by Design (incorporates Zero Trust)",
        "Security by Design (Zero Trust)",
        "Security by Design",
    ),
    "CAPE-T2-10": ("Decoupling Deploy from Release",),
    "CAPE-T2-11": ("Supply-Chain Transparency",),
    "CAPE-T3-01": ("YAGNI",),
    "CAPE-T3-02": ("Late Optimization",),
    "CAPE-T3-03": ("Continuous Integration",),
    "CAPE-T3-04": ("ADRs",),
    "CAPE-T3-05": ("Boy Scout Rule",),
    "CAPE-T3-06": ("Machine-Readable Repository Map",),
    "CAPE-G-01": ("Verification Before Generation",),
    "CAPE-G-02": ("Scope Determinism",),
    "CAPE-G-03": ("Contracts Over Conventions",),
    "CAPE-G-04": ("Progressive Disclosure",),
    "CAPE-G-05": ("Explicit Authorization",),
    "CAPE-G-06": ("Action Auditability",),
    "CAPE-G-07": ("Idempotency by Default",),
    "CAPE-G-08": ("Bill-of-Materials Integrity",),
    "CAPE-E-01": ("Imitation Over Abstraction",),
    "CAPE-E-02": ("Raw Code vs. Libraries",),
    "CAPE-E-03": ("Rigid Output Handoffs",),
    "CAPE-X-01": ('DO NOT use the "Boy Scout Rule"', "Don't use the Boy Scout Rule"),
    "CAPE-X-02": ("DO NOT do premature DRY", "Don't do premature DRY"),
    "CAPE-X-03": ("DO NOT swallow errors", "Don't swallow errors"),
}
TIER_LABELS = {"T1": "Tier 1", "T2": "Tier 2", "T3": "Tier 3", "G": "CAPE4AI", "E": "CAPE4AI", "X": "CAPE4AI"}


def _case_codes() -> frozenset[str]:
    """CASE codes come from the schema, so this script keeps no copy of that catalog."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    codes = schema["properties"]["findings"]["items"]["properties"]["code"]["enum"]
    return frozenset(c for c in codes if c.startswith("CASE-"))

CONTEXT_BOOL_KEYS = {f"C{i}" for i in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11)}
CONTEXT_ENUMS = {
    "C10": {"human-codeowners", "judge-agent", "property-tests", "external-oracle"},
    "C12": {"S0", "S1", "S2"},
    "C13": {"none", "analytical", "glanceable"},
    "lifecycle_stage": {"fluid", "hardening", "production"},
    "agentic_maturity": {"citizen", "M0", "M1", "M2", "M3"},
}
CONTEXT_ALLOWED = CONTEXT_BOOL_KEYS | set(CONTEXT_ENUMS) | {"assumptions"}

DRIFT_ALLOWED = {
    "manifest_date",
    "manifest_path",
    "placement",
    "flipped",
    "activates",
    "manifest_version",
    "current_version",
    "stable_layer_delta",
    "action",
}


def _one_of(value: object, allowed) -> bool:
    return isinstance(value, str) and value in allowed


def _is_date(value: object) -> bool:
    """JSON Schema `format: date` (RFC 3339 full-date): the shape and a real calendar day."""
    if not isinstance(value, str) or not DATE_RE.match(value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _semantic_validate(doc: dict) -> list[str]:
    """Validate invariants JSON Schema does not express (severity ordering + code/principle match)."""
    errs: list[str] = []
    seen_severity = -1
    findings = doc.get("findings")
    if not isinstance(findings, list):
        return errs
    case_codes = _case_codes()
    for i, f in enumerate(findings):
        if not isinstance(f, dict):
            continue
        sev = f.get("severity")
        if _one_of(sev, SEVERITY_ORDER):
            rank = SEVERITY_ORDER.index(sev)
            if rank < seen_severity:
                errs.append(
                    f"finding[{i}] severity {sev!r} out of order (must be blocking>high>medium>suggestion)"
                )
            seen_severity = max(seen_severity, rank)
        code, principle = f.get("code"), f.get("principle")
        is_case = _one_of(code, case_codes)
        if not is_case and not _one_of(code, CAPE_NAMES):
            errs.append(f"finding[{i}].code {code!r} is not a recognized CAPE or CASE principle code")
            continue
        if not isinstance(principle, str):
            continue
        label, _, name = (part.strip() for part in principle.partition("·"))
        if is_case:
            if label != "CASE" or not name:
                errs.append(f"finding[{i}].principle {principle!r} must be 'CASE · <Principle>' for {code}")
            continue
        expected = TIER_LABELS[code.split("-")[1]]
        if label != expected or name not in CAPE_NAMES[code]:
            errs.append(
                f"finding[{i}].principle {principle!r} does not match {code} "
                f"(expected '{expected} · {CAPE_NAMES[code][0]}')"
            )
    return errs


def _fallback_validate(doc: dict) -> list[str]:
    errs: list[str] = []
    if not isinstance(doc, dict):
        return ["document root must be a JSON object"]
    missing = TOP_REQUIRED - doc.keys()
    if missing:
        errs.append(f"missing top-level keys: {sorted(missing)}")
    extra_top = set(doc) - TOP_ALLOWED
    if extra_top:
        errs.append(f"unexpected top-level keys: {sorted(extra_top)}")

    ver = doc.get("cape_version")
    if not isinstance(ver, str) or not CALVER_RE.match(ver):
        errs.append(f"cape_version must match YYYY.N: {ver!r}")
    if not _one_of(doc.get("scenario"), SCENARIO):
        errs.append(f"scenario not in {sorted(SCENARIO)}: {doc.get('scenario')!r}")
    if not isinstance(doc.get("next_step"), str) or not doc.get("next_step"):
        errs.append("next_step must be a non-empty string")

    ctx = doc.get("context")
    if not isinstance(ctx, dict):
        errs.append("context must be an object")
    else:
        extra_ctx = set(ctx) - CONTEXT_ALLOWED
        if extra_ctx:
            errs.append(f"context has unexpected keys: {sorted(extra_ctx)}")
        for k in CONTEXT_BOOL_KEYS & ctx.keys():
            if not isinstance(ctx[k], bool):
                errs.append(f"context.{k} must be boolean: {ctx[k]!r}")
        for k, allowed in CONTEXT_ENUMS.items():
            if k in ctx and not _one_of(ctx[k], allowed):
                errs.append(f"context.{k} not in {sorted(allowed)}: {ctx[k]!r}")
        if "assumptions" in ctx:
            if not isinstance(ctx["assumptions"], list) or not all(
                isinstance(x, str) for x in ctx["assumptions"]
            ):
                errs.append("context.assumptions must be a list of strings")

    if "drift" in doc:
        drift = doc["drift"]
        if not isinstance(drift, dict):
            errs.append("drift must be an object")
        else:
            extra_drift = set(drift) - DRIFT_ALLOWED
            if extra_drift:
                errs.append(f"drift has unexpected keys: {sorted(extra_drift)}")
            for req in ("manifest_date", "action"):
                if req not in drift:
                    errs.append(f"drift missing required key: {req}")
            if "manifest_date" in drift and not _is_date(drift["manifest_date"]):
                errs.append(f"drift.manifest_date must be a YYYY-MM-DD date: {drift.get('manifest_date')!r}")
            for str_key in ("action", "manifest_path"):
                if str_key in drift and not isinstance(drift[str_key], str):
                    errs.append(f"drift.{str_key} must be a string: {drift[str_key]!r}")
            if not any(k in drift for k in ("flipped", "current_version", "placement")):
                errs.append("drift must include at least one of: flipped, current_version, placement")
            if "flipped" in drift:
                if not isinstance(drift["flipped"], list) or not all(
                    isinstance(x, str) and FLIPPED_RE.match(x) for x in drift["flipped"]
                ):
                    errs.append("drift.flipped items must match C1..C13")
            for ver_key in ("manifest_version", "current_version"):
                if ver_key in drift and (
                    not isinstance(drift[ver_key], str) or not CALVER_RE.match(drift[ver_key])
                ):
                    errs.append(f"drift.{ver_key} must match YYYY.N: {drift[ver_key]!r}")
            for list_key in ("placement", "activates", "stable_layer_delta"):
                if list_key in drift and (
                    not isinstance(drift[list_key], list)
                    or not all(isinstance(x, str) for x in drift[list_key])
                ):
                    errs.append(f"drift.{list_key} must be a list of strings")

    scope = doc.get("scope")
    if not isinstance(scope, dict):
        errs.append("scope must be an object")
    else:
        extra_scope = set(scope) - {"read", "skipped_reason"}
        if extra_scope:
            errs.append(f"scope has unexpected keys: {sorted(extra_scope)}")
        read = scope.get("read")
        if not isinstance(read, list) or not read or not all(isinstance(x, str) for x in read):
            errs.append("scope.read must be a non-empty list of strings")
        if "skipped_reason" in scope and not isinstance(scope["skipped_reason"], str):
            errs.append("scope.skipped_reason must be a string")

    findings = doc.get("findings")
    if not isinstance(findings, list):
        errs.append("findings must be a list")
    else:
        for i, f in enumerate(findings):
            if not isinstance(f, dict):
                errs.append(f"finding[{i}] must be an object")
                continue
            extra = set(f) - FINDING_KEYS
            if extra:
                errs.append(f"finding[{i}] has unexpected keys: {sorted(extra)}")
            if FINDING_KEYS - f.keys():
                errs.append(f"finding[{i}] missing: {sorted(FINDING_KEYS - f.keys())}")
            if not _one_of(f.get("effort"), EFFORT):
                errs.append(f"finding[{i}].effort not in {sorted(EFFORT)}: {f.get('effort')!r}")
            if not _one_of(f.get("severity"), SEVERITY_ORDER):
                errs.append(f"finding[{i}].severity invalid: {f.get('severity')!r}")
            for str_key in ("code", "principle", "evidence", "correction"):
                if str_key in f and (not isinstance(f[str_key], str) or not f[str_key]):
                    errs.append(f"finding[{i}].{str_key} must be a non-empty string")

    errs.extend(_semantic_validate(doc))
    return errs


def validate(path: Path) -> list[str]:
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [f"cannot read JSON: {exc}"]
    if not isinstance(doc, dict):
        return ["document root must be a JSON object"]
    try:
        import jsonschema  # type: ignore

        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        validator = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
        errs = [f"{list(e.path)}: {e.message}" for e in validator.iter_errors(doc)]
        errs.extend(_semantic_validate(doc))
        return errs
    except ImportError:
        return _fallback_validate(doc)


def main() -> int:
    files = sys.argv[1:] or [str(CORE / "cape-evaluator.example.json")]
    failed = False
    for f in files:
        p = Path(f)
        errs = validate(p)
        if errs:
            failed = True
            print(f"✗ {p}")
            for e in errs:
                print(f"    {e}")
        else:
            print(f"✓ {p}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
