# Context-Aware Agentic Engineering (`caae`) — Claude Code Plugin

Bundles all 6 CAAE skills, the read-only `shadow-architect` subagent, SHAPE `/commit-*` commands, and the `PreToolUse` `.env`/secrets guard hook.

> **Security boundary:** `PreToolUse` guards `Write`/`Edit`/`MultiEdit` tools directly; shell commands (`Bash`) are outside file-write hook scope. The guard needs `python3`; when it cannot run, the write is blocked (Claude Code 2.1.295+). `cafe_gate.py` checks tracked file names; secret scanning (e.g. `gitleaks`) and OS sandboxing are up to you.
