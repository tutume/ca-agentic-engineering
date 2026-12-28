---
name: ca-concretizer
description: Wires a CAAE requirement into a repository as a CI step, Taskfile task, pre-commit hook or AI-agent rule, whether it is a CAPE or CASE principle, a SHAPE commit or story check, or a CAFE lifecycle gate. Takes a cape-evaluator finding or a plain ask, picks the tool from this bundle's catalog/ and the delivery shape from the user's stated preference. Use when the user says something like "set up CAPE-T2-09 secret scanning" or "wire CASE-T1-05 token build" and wants it in the repo, not just named.
---

# CA Concretizer

Serves CAPE, CASE, SHAPE and CAFE. A request can be a plain ask or a finding from
[`cape-evaluator`](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape); neither the evaluator nor any other
module is required. Follow the protocol in `references/ca-concretizer.md` literally — this file is just the entry point.
The tool catalog it looks up is bundled at `references/catalog/`, and the delivery templates
it fills are at `references/templates/`.

## Verification

- Every file written parses and the wired command runs; when it could not be run, say so.

Self-check of this skill's own files, from its folder or the one above (it changes nothing in the skill):

```bash
cd ca-concretizer 2>/dev/null || true
msg="$(mktemp)" &&
  printf 'feat(core/api): check the bundled hook\n\nAuthor-mode: human\nRisk: low\n' > "$msg" &&
  bash hooks/commit-msg "$msg" &&
  printf 'not a commit header\n' > "$msg" &&
  ! bash hooks/commit-msg "$msg" 2>/dev/null &&
  python3 -B -c 'import ast, pathlib; [ast.parse(pathlib.Path("scripts", n).read_text(encoding="utf-8")) for n in ("case_lint.py", "render_projections.py")]' &&
  rm -f "$msg"
```
