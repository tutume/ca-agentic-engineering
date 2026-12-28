# CAPE — Decision Model (audit distillation)

Self-sufficient checklist to run the audit without opening `CAPE.md`. For the full definition, rationale, and references for each item, consult `CAPE.md` (Progressive Disclosure — load only the needed section).

Format: **trigger → principle → what to check**.

---

## Tier 1 — Mandatory (always check)

Universal within the principle's design scope. Violation without justification = technical debt.

| Code | Principle | What to check |
|---|---|---|
| `CAPE-T1-01` | **Simplicity** (KISS) | Fewest moving parts. Is there "cleverness" where the obvious would do? Abstraction with no real use? |
| `CAPE-T1-02` | **Readability** | Self-documenting code. Names explain behavior. A comment explaining *what* (not *why*) = a sign to refactor. |
| `CAPE-T1-03` | **Single Source of Truth** (DRY/GitOps) | Each piece of knowledge (logic, config, state) in one versioned place. **Derived artifacts** (generated code, projected docs, transpiled agent rules) never hand-edited — non-divergence verified via regeneration diff or content checksums. |
| `CAPE-T1-04` | **Low Coupling and High Cohesion** (SOLID) | Each module has one responsibility; depends on abstractions, not implementations. God modules, cross dependencies? |
| `CAPE-T1-05` | **Encapsulation / Information Hiding** | Stable contract exposed; implementation hidden. Does an internal change leak to consumers? |
| `CAPE-T1-06` | **Fail Fast** | Errors via exception, not an ignorable return code; no `null` as a valid result. **Universal security core:** untrusted input is validated/rejected, not propagated. |
| `CAPE-T1-07` | **Verifiability by Design** | Code testable by construction. If a module isn't testable, the design is wrong (not the tests). |

## Tier 2 — Conditional (check only if the trigger is present)

Powerful, destructive out of context. Applying without a trigger is, in itself, a finding.

| Code | Principle | Trigger (when it applies) | What to check |
|---|---|---|---|
| `CAPE-T2-01` | **Extensibility without Modification** (OCP/LSP; composition) | Designing hierarchies/reusable components | Extends without altering existing code? Composition preferred over deep inheritance? |
| `CAPE-T2-02` | **Domain Alignment** (DDD) | Complex business workflows | Boundaries/language mirror the domain? **Caution:** without clear boundaries it becomes a distributed monolith — prefer a modular monolith. |
| `CAPE-T2-03` | **Environment Independence** (12-Factor) | Web app / cloud-native API | Config in the environment; declared/isolated deps; stateless processes; dev/prod parity. |
| `CAPE-T2-04` | **Observability** | Runs without direct supervision | Internal state inferable from external outputs without altering code. High-cardinality structured events (OTel). |
| `CAPE-T2-05` | **Resilience by Design** | Distributed / external dependencies | Tolerates partial failure. Explicit timeouts, retry with backoff, circuit breaker, graceful degradation. |
| `CAPE-T2-06` | **Idempotency** | Queues, retries, APIs, distributed | Re-running doesn't duplicate effects or corrupt state. Idempotency keys? |
| `CAPE-T2-07` | **Reversibility of Decisions** | Before a high rollback-cost decision | Two-way door preferred when there's uncertainty. Anti-pattern: treating a Type 2 decision as Type 1. |
| `CAPE-T2-08` | **Explicit, Versioned Contracts** | Exposes APIs; multiple services/teams share data | Schema-first; breaking change signaled (SemVer); least astonishment (POLA). |
| `CAPE-T2-09` | **Security by Design (Zero Trust)** | Network surface / production / third-party data | Deny by default; authenticate/authorize/least privilege at every boundary; shift-left threat modeling. |
| `CAPE-T2-10` | **Decoupling Deploy from Release** | Versions coexist / release risk needs control | Deploy ≠ release. Short-lived feature flags; instant rollback. |
| `CAPE-T2-11` | **Supply-Chain Transparency** | Ships to third parties / regulated / composes components not defined by their source (trained models, third-party services, external agent skills/MCP servers) | Machine-readable, versioned inventory of what the system is built from, with provenance + integrity hashes + licensing, regenerated on build. SBOM (CycloneDX/SPDX) for code; AI-BOM / ML-BOM for model/dataset/prompt/skill/MCP components. |

## Tier 3 — Optional (recommend, never mandate — except when promoted by C12)

| Code | Item | Type | Context |
|---|---|---|---|
| `CAPE-T3-01` | **YAGNI** | Heuristic | Don't implement before it's needed, when early cost > immediate benefit. |
| `CAPE-T3-02` | **Late Optimization** | Heuristic | Measure before optimizing. Work → correct → fast. |
| `CAPE-T3-03` | **Continuous Integration** | Practice | Optional at `S0`; **promotes to conditional requirement at `S1`/`S2`** with parallel contributors/agents (trunk-based, branches/worktrees < 24h). |
| `CAPE-T3-04` | **ADRs** | Practice | Optional at `S0`; **promotes to conditional requirement for Type 1 (irreversible) decisions & breaking changes (`!`) at `S1`/`S2`**. |
| `CAPE-T3-05` | **Boy Scout Rule** | Heuristic | "Leave it cleaner than you found it." Discouraged in critical incidents. **Prohibited for AI agents.** |
| `CAPE-T3-06` | **Machine-Readable Repository Map** | Practice | Unnecessary at `S0` (< 30 files). **Promotes to conditional requirement with AI agents (`C9`) at `S1` (structural repo index) and `S2` (semantic dependency graph)** to locate change sites and blast radius without full-tree reads. |

---

## CAPE4AI — Mandatory guardrails (if AI agents edit the repo)

Check presence in the instruction targets of the agents in use (native always-on instructions or `AGENTS.md`) and compliance.

| Code | Guardrail | What to check |
|---|---|---|
| `CAPE-G-01` | **Verification Before Generation** | Agent writes a test → proves it fails → implements → proves it passes. **Acceptance criterion is NOT under the agent's exclusive ownership** (anti reward-hacking). Mechanisms, strongest to lightest: (a) human-owned tests outside the editable dir (CODEOWNERS); (b) separate judge agent; (c) property/randomized tests; (d) external oracle (schema/type/contract). |
| `CAPE-G-02` | **Scope Determinism** | Scope strictly limited to the prompt. Nothing outside what's required is touched. (inversion of Boy Scout Rule) |
| `CAPE-G-03` | **Contracts Over Conventions** | Relies on static typing / OpenAPI / schema. Doesn't guess intent. No contract → requests its creation before proceeding. |
| `CAPE-G-04` | **Progressive Disclosure** | Doesn't blindly read massive directories. Targeted reading of the necessary context. |
| `CAPE-G-05` | **Explicit Authorization** | Pauses and asks for human confirmation before a destructive command, deploy, or environment change. |
| `CAPE-G-06` | **Action Auditability** | Structured log of every file changed, decision, and rationale (≈ generated commit message + PR). |
| `CAPE-G-07` | **Idempotency by Default** | Operations safe to re-run. Uncertain about state → verifies before writing. |
| `CAPE-G-08` | **Bill-of-Materials Integrity** | No dependency, model, dataset, external AI service, or agent capability (skills, rules, MCP servers) introduced without a declared, human-reviewable BOM/lockfile entry (with version/checksum) in the same change. No invented package names. BOM regenerated and diffed as part of verification. |

**Precedence in conflict:** Explicit Authorization › Verification Before Generation › Scope Determinism › Contracts › Progressive Disclosure.

## CAPE4AI — Conditional strategies

| Code | Strategy | When |
|---|---|---|
| `CAPE-E-01` | **Imitation Over Abstraction** | Within an existing framework, mimic patterns; use a component that already exists. (Don't abstract across distinct domains.) |
| `CAPE-E-02` | **Raw Code vs. Libraries** | Simple CRUD: raw code. Complex/evolving logic (ORM): library. **Crypto: never from scratch (Schneier's Law).** |
| `CAPE-E-03` | **Rigid Output Handoffs** | Structured output: JSON for machine-to-machine; structured markdown for human review. Never a conversational summary. |

## CAPE4AI — Prohibitions

| Code | Prohibition | Reason |
|---|---|---|
| `CAPE-X-01` | **Don't use the Boy Scout Rule** | Never "clean up" unrelated code, adjacent linting, or renames outside scope. |
| `CAPE-X-02` | **Don't do premature DRY** | Don't extract logic across distinct domains. Light duplication > coupled/hallucinated dependency. |
| `CAPE-X-03` | **Don't swallow errors** | No context or a command failed → fail loudly and stop. Never guess an alternative path. |
