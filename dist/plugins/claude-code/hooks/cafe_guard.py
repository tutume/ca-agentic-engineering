#!/usr/bin/env python3
"""Claude Code PreToolUse guard for CAFE: denies direct writes to .env* and secrets paths."""

from __future__ import annotations

import json
import os
import re
import sys

# Keep identical to cafe_gate.py (tests/test_cafe.py enforces it).
SENSITIVE_PATH_RE = re.compile(
    r"(^|/)\.env([._-][^/]+)?$|(^|/)[^/]+\.env$|(^|/)\.envrc([._-][^/]+)?$"
    r"|(^|/)\.?secrets$|(^|/)\.?secrets\.(ya?ml|json|env|toml|ini|txt)$"
    # Anything under a secrets folder, except source code and documentation.
    r"|(^|/)\.?secrets/(?!.*\.(py|ts|tsx|js|jsx|mjs|go|rs|rb|java|kt|swift|md|mdx|html|css|snap)$|(.*/)?\.git(keep|ignore)$).+$",
    re.IGNORECASE,
)
SAFE_TEMPLATE_RE = re.compile(r"\.(example|sample|template|dist)(\.(ya?ml|json|toml|ini|env|txt))?$|\.d\.ts$", re.IGNORECASE)


def _deny(reason: str) -> int:
    out = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }
    print(json.dumps(out))
    return 0


def main() -> int:
    raw = sys.stdin.read().strip()
    if not raw:
        return 0
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return _deny("[CAFE Guard] Malformed JSON hook payload — failing closed.")
    if not isinstance(payload, dict):
        return _deny("[CAFE Guard] Non-object hook payload — failing closed.")

    tool_input = payload.get("tool_input")
    if not isinstance(tool_input, dict):
        tool_input = {}
    target = str(tool_input.get("file_path") or tool_input.get("path") or "").replace("\\", "/")
    # Judge the path inside the project, so a parent folder named `secrets` does not block every write.
    root = str(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or "").replace("\\", "/").rstrip("/")
    if root and target.startswith(root + "/"):
        target = target[len(root) + 1 :]
    if target and SENSITIVE_PATH_RE.search(target) and not SAFE_TEMPLATE_RE.search(target):
        return _deny("[CAFE Guard] Direct writes to secrets or .env files are prohibited.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
