# Contributing to Context-Aware Agentic Engineering (`CAAE`)

CAAE is an **Experimental**, solo-maintained open-source suite built in the open by [@tutume](https://github.com/tutume). Critical feedback, real-world failure reports, and focused pull requests are very welcome.

## Where Feedback Helps Most

- **Field reports & counter-examples:** Where did a `CAPE` trigger (`C1–C13`), `CAFE` zone rule, `SHAPE` commit hook, or `CASE` contrast rule create friction or miss a real failure mode? Open a [GitHub Discussion](https://github.com/tutume/ca-agentic-engineering/discussions) or [Issue](https://github.com/tutume/ca-agentic-engineering/issues).
- **FOSS catalog updates (`frameworks/concretizations/catalog/*.yml`):** Flag relicensed tools, deprecated CLIs, or stronger genuinely OSI-licensed alternatives.
- **Agent host adapters:** Native hook and subagent parity for additional coding agents beyond Antigravity and Claude Code.

## Repository Rules for Contributors

1. **Edit canonical sources under `frameworks/<module>/`, `README.md`, and `ECOSYSTEM.md` (`CAPE-T1-03`):**
   - `skills/`, `dist/plugins/`, and `docs/site/` are release distributions regenerated before each tagged sync.
2. **Respect module isolation:**
   - Each capability under `frameworks/{cape,concretizations,cafe,shape,case}/` is 100% standalone. Never introduce cross-module relative paths (`../<sibling>`).
3. **Standalone checks you can run locally:**
   ```bash
   python3 frameworks/case/capability/case_lint.py frameworks/case/tokens/case.tokens.json
   npx skills add . --list --no-telemetry
   ```
4. **Commit provenance (`SHAPE` / ISO/IEC 14764):**
   - Prefer motivation-based commit types (`feat`, `fix`, `adapt`, `refactor`) and declare AI assistance transparently (`Author-mode: human | ai | pair | review | autonomous`).

## Licensing of Contributions

By submitting a pull request, you agree that your code/tooling contributions are licensed under **Apache-2.0** (`LICENSE`) and your documentation/specification contributions are licensed under **CC-BY-4.0** (`LICENSE-DOCS`), preserving attribution in `NOTICE`.
