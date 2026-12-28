# CAPE — Context-Aware Pragmatic Engineering

- **revision**: 2026.7
- **status**: experimental
- **author**: @tutume
- **created**: 2026-06-28
- **revised**: 2026-12-24

> *Once may be chance; twice is a pattern. Principles record the patterns worth keeping.*

> CAPE is a framework of software engineering **principles**. Its central thesis: **context is the deciding factor**. Rigorously applying every principle to every project creates unnecessary complexity. CAPE organizes principles into tiers with explicit application criteria — and extends this logic to autonomous AI agents in its CAPE4AI extension.

> **Modeling note.** The industry talks about "principles," but conflates distinct categories: *principles* (stable design values), *methodologies* (SOLID, DDD, 12-Factor — bundles of principles), *practices* (CI, ADRs, TDD — activities), *properties* (observability, resilience — system qualities), and *patterns* (circuit breaker, feature flags — reusable solutions). CAPE treats the **principle as the stable layer** and explicitly names the bundle/practice/pattern that **concretizes** it. Each entry has three fields: the principle, *concretized by* (the industry-recognized concept), and *when* to apply it. **Principles don't change with technology fashion; their concretizations do — which is why they're datable by design.** The validity of a principle never depends on the concretization that names it today. **The definitions in this document are self-sufficient** — applying CAPE requires no external source. The *Concretized by* column and the References section only give the established name and a pointer for those who want to dig deeper.

---

## Revision posture

CAPE is **dated by design**. It versions by calendar (CalVer, revision `YYYY.N`) precisely to avoid pretending eternity: the validity of a principle is *within the scope it was conceived for*, and scopes change. Seeking universality is not the same as assuming permanence.

Revisions are of two types, and CAPE **names which is which**:

- **[evolution]** — the context changed; the claim was right for its time. E.g.: "three pillars" → observability 2.0 (data volume and tooling changed; no one was wrong in 2017).
- **[correction]** — the claim was too broad or wrong. E.g.: classifying Observability and Zero Trust as universal "without exception" — that was too broad.

Distinguishing the two is what makes flexibility **rigorous** instead of evasive: not everything that changes was a mistake, and not every mistake is "just a context shift." The changelog at the end tags each change with its label.

### Reference codes

Every entry has a **stable code** (`CAPE-<section>-<number>`) so it can be cited in ADRs, AGENTS.md, PRs, and other cross-references unambiguously. Sections: `T1`/`T2`/`T3` (Part I tiers), `G` (Guardrails), `E` (Conditional Strategies), `X` (Prohibited Behaviors) — the last three from Part III.

**Allocation rule:** numbers are assigned once, in order of inclusion, and are **never recycled or renumbered** by table reordering. If a principle changes tier, it receives a new code in the destination section; the old code is retired and pointed to in the changelog — never reassigned to another entry. A removed principle retires its code permanently.

---

## Part I — CAPE (Human Developers)

The industry has accumulated decades of valuable principles. CAPE doesn't discard them: it extracts the principle behind each known bundle, deduplicates overlaps, and organizes them with explicit criteria for *when* each one applies.

### Tier 1 — Mandatory (Universal)

These apply to every system **within the scope the principle was conceived for** — not to every conceivable snippet of code (a throwaway script is the degenerate exception, not the rule that defines the taxonomy). Universality belongs to the principle within its domain, not to a promise that the domain never changes. Violating them without explicit justification generates technical debt.

| Code | Principle | Definition | Concretized by |
|---|---|---|---|
| `CAPE-T1-01` | **Simplicity** | Systems with the fewest possible moving parts. Reject "cleverness" in favor of the obvious. | KISS |
| `CAPE-T1-02` | **Readability** | Code is communication. Names and structure explain exactly the behavior to the next maintainer. Code must be **self-documenting**: a comment that explains *what* the code does is a sign of failed expressiveness — refactor the code before commenting. Comments are reserved for the *why* (intent, trade-off, context), not the *what*. | Self-documenting code; intentional naming (see *Clean Code* in References) |
| `CAPE-T1-03` | **Single Source of Truth** | Every piece of knowledge — logic, configuration, state — exists in exactly one place, with a definitive version. **Derived artifacts** (generated code, projected views, transpiled agent rules/packages) are never hand-edited; non-divergence from the canonical source must be deterministically verifiable via regeneration diff or content checksums. | DRY (code); GitOps (infrastructure state); deterministic codegen / content-hash lockfiles |
| `CAPE-T1-04` | **Low Coupling and High Cohesion** | Each module concentrates one responsibility (cohesion) and minimally depends on others, via abstractions rather than implementations (coupling). It's the most fundamental design principle — almost all others derive from it. | SOLID (SRP → cohesion; ISP, DIP → coupling); Separation of Concerns (SoC); Law of Demeter; Orthogonality |
| `CAPE-T1-05` | **Encapsulation and Information Hiding** | Each module exposes a stable contract and hides its implementation decisions, so internal changes don't leak to consumers. | Information Hiding (Parnas); module boundaries; APIs |
| `CAPE-T1-06` | **Fail Fast** | Don't swallow errors. Fail loudly at the exact point of invalid data or missing configuration. Errors are signaled via **exceptions, not return codes** that the caller can ignore; don't return or propagate `null` as if it were a valid result. This is also where the **universal security core** lives, remaining mandatory even in systems without a network: validate and reject untrusted input rather than propagating it (the full security strategy is conditional — see Tier 2 · Security by Design). | Fail Fast |
| `CAPE-T1-07` | **Verifiability by Design** | Code must be structured so its behavior can be verified independently. If a module isn't testable by construction, the design is wrong — not the tests. (The *principle* — testability by construction — is universal; the *practice* that realizes it, such as TDD, is optional.) | TDD (practice implementing the principle) |

### Tier 2 — Conditional (Architectural Adapters)

Powerful, but destructive out of context.

| Code | Principle | When to apply | Concretized by |
|---|---|---|---|
| `CAPE-T2-01` | **Extensibility without Modification** | When designing object hierarchies or reusable components. Prefer extending behavior over altering existing code, and composing behaviors over inheriting implementation — deep hierarchies create rigid coupling. | SOLID (OCP → extension; LSP → subtype substitutability); Composition over Inheritance; Design Patterns (GoF) |
| `CAPE-T2-02` | **Domain Alignment** | When the application handles complex real-world business workflows. Code boundaries and language mirror the domain's. **Caution:** applied without clear boundary context, it produces a "distributed monolith" — prefer a *modular monolith* before decomposing. | DDD (bounded contexts, ubiquitous language) |
| `CAPE-T2-03` | **Environment Independence** | When building web apps or cloud-native APIs. Umbrella principle bundling four genuine sub-principles: **(1) configuration in the environment**, not in code; **(2) explicitly declared and isolated dependencies**; **(3) stateless processes**; **(4) dev/prod parity**. Together they allow porting across environments without rewriting. | 12-Factor App (see Bundle decomposition) |
| `CAPE-T2-04` | **Observability** | When the system runs **without direct supervision** (production, long-running jobs, services). Design the system so its internal state is inferable from external outputs, without modifying code. | High-cardinality structured events (OpenTelemetry); the "three pillars" (metrics/logs/traces) as a special case |
| `CAPE-T2-05` | **Resilience by Design** | When building distributed systems or systems with external dependencies. The system tolerates partial failures without total collapse. Complements Fail Fast — which defines behavior *at the point* of failure — with the strategy of *containment around it*. | Circuit breakers, graceful degradation, explicit timeouts, retry with backoff |
| `CAPE-T2-06` | **Idempotency** | When operations can be re-executed (distributed systems, queues, retries, APIs). Re-executing an operation must not produce duplicate effects or inconsistent state. | Idempotent methods (HTTP/REST semantics — RFC 9110); idempotency keys |
| `CAPE-T2-07` | **Reversibility of Decisions** | Before any architectural decision with a high rollback cost. Prefer "two-way doors" (reversible, Type 2) over "one-way doors" (irreversible, Type 1) in proportion to uncertainty. The lower the certainty, the higher the value of preserving options. **Dominant anti-pattern:** treating a Type 2 decision as if it were Type 1 (over-deliberating something that could just be experimented with). | Two-way doors (Bezos); Evolutionary Architecture; fitness functions |
| `CAPE-T2-08` | **Explicit, Versioned Contracts** | When exposing APIs, or when multiple services/teams share data. APIs must behave as the consumer expects; data shape is defined *before* consumers; breaking changes are signaled explicitly. | POLA (Principle of Least Astonishment); SemVer; Schema-First / data contracts (OpenAPI, schema registry); Robustness (Postel) — see note |
| `CAPE-T2-09` | **Security by Design (incorporates Zero Trust)** | When the system has network surface, ships to production, or processes third-party data. Security is a property built into every design decision, not a layer added afterward. Two axes: **(1) posture/model** — zero trust by default: authenticate, authorize, and enforce least privilege at every boundary, denying by default; **(2) process** — threat modeling from the design stage, input validation at every boundary, *shift-left*. (The universal core — rejecting untrusted input — lives in Tier 1 · Fail Fast; the supply-chain inventory itself → Tier 2 · Supply-Chain Transparency.) | Zero Trust (NIST SP 800-207); least privilege; threat modeling; OWASP Secure Design Principles |
| `CAPE-T2-10` | **Decoupling Deploy from Release** | When multiple versions must coexist or release risk needs to be controlled. Separate the act of deploying code from the act of activating features — code in production stays inactive until explicit activation, enabling instant rollback. Release flags are short-lived (days/weeks). | Feature flags / feature toggles |
| `CAPE-T2-11` | **Supply-Chain Transparency** | When the system ships to third parties, is subject to regulation, or composes components whose behavior isn't fully determined by their source (e.g. trained models, third-party services, external agent skills/MCP servers). The system carries a machine-readable, versioned inventory of what it is built from — with provenance, integrity hashes, and licensing — regenerated as the composition changes rather than hand-maintained. | **SBOM** (CycloneDX / SPDX) for code dependencies; **AI-BOM / ML-BOM** (CycloneDX ML-BOM; OWASP AIBOM) for model, dataset, prompt, agent skills, and MCP/tool components; CISA *SBOM for AI: Minimum Elements*; regenerated on every build |

> **Note — Robustness (Postel) vs. Fail Fast.** The Robustness Principle ("be conservative in what you send, liberal in what you accept") is in deliberate tension with Fail Fast. CAPE resolves it by context: at **external and legacy boundaries** (input you don't control), tolerate variation in a controlled way; at **internal boundaries** (between your own modules), fail immediately. Liberality never means silently swallowing errors. This reassessment, once contrary to Postel's original text, was **formalized by the IETF in RFC 9413 ("Maintaining Robust Protocols," 2023)**.

### Tier 3 — Optional (Situational Heuristics and Practices)

Situational tools — not to be universally mandated. These entries are, by nature, *heuristics* or *practices*, not universal principles.

| Code | Item | Type | Context |
|---|---|---|---|
| `CAPE-T3-01` | **YAGNI** (You Aren't Gonna Need It) | Heuristic | Only when the cost of early implementation clearly outweighs the immediate benefit. Don't implement functionality before it's needed. |
| `CAPE-T3-02` | **Late Optimization** | Heuristic | Don't optimize before measuring. Identify the real bottleneck through profiling before any intervention. Rule: make it work, make it right, make it fast — in that order. |
| `CAPE-T3-03` | **Continuous Integration** | Practice | Situational at `S0` (single author/local hooks suffice). **Promotes to conditional requirement at `S1`/`S2`** when parallel humans or AI agents integrate concurrently. Integrate into trunk frequently (branch/worktree lifetime < 24h) to surface integration conflicts early. |
| `CAPE-T3-04` | **ADRs** (Architecture Decision Records) | Practice | Situational at `S0`. **Promotes to conditional requirement for Type 1 (irreversible) decisions and breaking changes (`!`) at `S1`/`S2`.** Record *why* and which alternatives were discarded — never boilerplate prose for reversible Type 2 choices. |
| `CAPE-T3-05` | **Boy Scout Rule** | Heuristic | "Leave the code cleaner than you found it." Optional — and **discouraged** in critical production incidents, where minimizing the diff is a safety priority. For AI agents, it is **prohibited** (see Part III). |
| `CAPE-T3-06` | **Machine-Readable Repository Map** | Practice | Situational at `S0` (< 30 files, where targeted reads suffice — imposing a graph tool on a tiny repo violates Simplicity `CAPE-T1-01`). **Promotes to conditional requirement when operating AI agents (`C9`) at `S1` (structural repo index) and `S2` (semantic code/dependency graph).** Implements Progressive Disclosure (`CAPE-G-04`) at repository scale so change sites and blast radius are queried deterministically without full-tree reads. |

### Context modulation: Triggers (`C1–C13`), Scale, Lifecycle Zones, and Companion Frameworks

CAPE selects conditional rigor via thirteen explicit context triggers recorded in `.cape/manifest.yaml`:

| Trigger | Question / Axis | Activates |
|---|---|---|
| `C1` | Network surface, production deploy, or third-party data | `CAPE-T2-09` Security by Design; hardens Contracts |
| `C2` | Runs without direct supervision (services, long jobs) | `CAPE-T2-04` Observability |
| `C3` | Distributed, queues/retries, or external dependencies | `CAPE-T2-05` Resilience; `CAPE-T2-06` Idempotency |
| `C4` | Exposes APIs or shares data across services/teams | `CAPE-T2-08` Explicit, Versioned Contracts |
| `C5` | Complex real-world business workflows | `CAPE-T2-02` Domain Alignment (modular monolith first) |
| `C6` | Web app or cloud-native API | `CAPE-T2-03` Environment Independence |
| `C7` | Coexisting versions or controlled release risk | `CAPE-T2-10` Decoupling Deploy from Release |
| `C8` | High rollback-cost architectural decisions in sight | `CAPE-T2-07` Reversibility; `CAPE-T3-04` Type-1 ADRs (at `S1`/`S2`) |
| `C9` | AI agents edit the repository | All `CAPE4AI` guardrails (`CAPE-G-01..08`, `CAPE-X-01..03`) |
| `C10` | Acceptance-criterion ownership when `C9` is active | `CAPE-G-01` external oracle / human-owned verification |
| `C11` | Distributed to third parties, regulated, or embeds AI/skills/MCP | `CAPE-T2-11` Supply-Chain Transparency (SBOM / AI-BOM) |
| `C12` | Codebase scale & concurrency tier (`S0` / `S1` / `S2`) | Promotes `CAPE-T3-03` CI, `CAPE-T3-04` ADRs, `CAPE-T3-06` Repo Map |
| `C13` | Human visual UI surface (`none` / `analytical` / `glanceable`) | Delegates perceptual surface invariants to **CASE** |

CAPE sits at the constitutional center of a broader **Context-Aware Agentic Engineering** operating model (see [`ECOSYSTEM.md`](https://tutume.github.io/ca-agentic-engineering/docs/#/ecosystem)):

- **Scale & Concurrency (`C12`: `S0` micro → `S1` modular → `S2` ecosystem):** Codebase size and parallel agent count change cognitive/navigation constraints. Practices that are optional heuristics at `S0` (`CAPE-T3-03` CI, `CAPE-T3-04` Type-1 ADRs, `CAPE-T3-06` Repository Map/Graph) conditionally escalate at `S1`/`S2` to prevent context rot and duplicate module hallucination.
- **Lifecycle Zones (`fluid` → `hardening` → `production` via CAFE — *Safe Evolving Vibe Coding*):** Early ideation (`fluid` zone, used by engineers prototyping at speed or *Governed Citizen Developers*) relaxes checks to the PoC minimum (`CAPE-T1-02` Readability + `CAPE-T1-06` Fail Fast + secret/sandbox isolation). `hardening` enforces full Tier 1 + Contracts/Oracles; `production` enforces Tier 1 + **only** the Tier 2 items activated by `C1–C13` (never mandating unactivated Tier 2/3 items).
- **Process Intent (`SHAPE`) vs. Engineering Contract (`CAPE`):** `SHAPE` owns upstream *Intent Specs* (Stories), ISO/IEC 14764 change motivation (`feat | fix | adapt | refactor`), and Type-1 ADR linkage; `CAPE` translates that intent into machine-verified schemas, acceptance oracles (`CAPE-G-01`), and architectural fitness functions (`CAPE-T1-04`).
- **Surface Ergonomics (`C13` → `CASE`):** When a system exposes human visual interfaces (`analytical` or `glanceable`), visual invariants are delegated to **CASE** (*Context-Aware Surface Engineering*: OKLCH uniform tokens + WCAG 2.2 contrast).

### Bundle decomposition

Bundles like SOLID and 12-Factor aren't single principles: they're *sets*. CAPE takes them apart, promotes genuine sub-items not yet covered to first-class principles, maps the ones that collapse into existing principles, and keeps out of principle scope the ones that are mere operational convention. The bundle name is preserved as a recognizable umbrella.

**SOLID** — the five map onto two existing CAPE principles:

| Sub-principle | Basis | Maps to |
|---|---|---|
| **S**RP — Single Responsibility | cohesion | Tier 1 · Low Coupling and High Cohesion |
| **O**CP — Open/Closed | extension without altering | Tier 2 · Extensibility without Modification |
| **L**SP — Liskov Substitution | subtype contract conformance | Tier 2 · Extensibility without Modification |
| **I**SP — Interface Segregation | coupling | Tier 1 · Low Coupling and High Cohesion |
| **D**IP — Dependency Inversion | coupling / inversion | Tier 1 · Low Coupling and High Cohesion |

**12-Factor** — three distinct destinations:

| Factor | Destination in CAPE |
|---|---|
| III. Config in the environment | **Promoted principle** → Environment Independence (sub-principle 1) |
| II. Declared/isolated dependencies | **Promoted principle** → Environment Independence (sub-principle 2) |
| VI. Stateless processes | **Promoted principle** → Environment Independence (sub-principle 3) |
| X. Dev/prod parity | **Promoted principle** → Environment Independence (sub-principle 4) |
| I. Single versioned codebase | Maps → Tier 1 · Single Source of Truth |
| IV. Backing services as attached resources | Maps → Tier 1 · Low Coupling |
| IX. Disposability (startup/shutdown) | Maps → Tier 2 · Resilience by Design |
| XI. Logs as event stream | Maps → Tier 2 · Observability (see note) |
| VIII. Concurrency (scale-out) | Property (scalability), not a principle |
| V. Build/release/run | Convention/practice — out of principle scope |
| VII. Port binding | Operational convention — out of principle scope (and inapplicable to serverless) |
| XII. Admin processes one-off | Convention/practice — out of principle scope |

> **Note — Factor XI as an example of the CAPE method.** "Logs as event stream" (send logs to stdout and delegate routing to the platform) has aged: on its own it doesn't cover metrics, traces, or high cardinality. Rather than copy the factor, CAPE **extracts the principle (Observability) and discards the dated implementation**. It's the canonical illustration of why concretizations are datable and principles aren't.

**Clean Code** — a catalog of readability craftsmanship. Unlike SOLID and 12-Factor, **it contains no distinct principles not already covered**: its themes are already absorbed by CAPE's principles. It's preserved as a *bibliographic pointer*, not as a named concretization — some of its examples and its focus (Java/EJB) have aged, but the principles it inspired remain.

| Clean Code theme | Destination in CAPE |
|---|---|
| Meaningful names, formatting, self-documenting code | Tier 1 · Readability |
| Small functions/classes ("do one thing") | Tier 1 · Low Coupling and High Cohesion |
| Law of Demeter | Tier 1 · Low Coupling |
| Boundaries (encapsulate third-party libs) | Tier 1 · Encapsulation |
| Error handling (exceptions, no `null`) | Tier 1 · Fail Fast |
| Clean tests / three laws of TDD | Tier 1 · Verifiability by Design |
| Simple Design Rules (Beck) | Tier 1 · Simplicity + Single Source of Truth |
| Boy Scout Rule | Tier 3 · Boy Scout Rule |

---

## Part II — The Paradigm Shift

Human developers and AI agents operate with inverse cognitive constraints:

| Dimension | Human | AI Agent |
|---|---|---|
| Typing speed | Limited | Practically unlimited |
| Syntactic memory | Fallible | High *within* the active context; no persistence across sessions |
| Specific project context | Excellent | Absent without explicit injection (despite vast general training knowledge) |
| Common sense | Present | Inconsistent |
| Typical failure mode | Imprecision | Confident hallucination |

**Direct consequence:** giving the agent the "Boy Scout Rule" results in it silently cleaning up adjacent code it lacks the business context to understand, breaking downstream systems and generating huge, unreviewable diffs.

The needed shift: from **code writers** to **architecture directors**. Human heuristics need to be inverted to become guardrails for machines.

---

## Part III — CAPE4AI (Autonomous AI Agents)

CAPE4AI is the translation of CAPE explicitly designed for the constraints and behaviors of LLMs and autonomous agents: **the body of principles that fills the repository rules of an agentic flow.**

> **Note (2026).** The de facto standard for *injecting* these rules into a repository is now **AGENTS.md** (originated by OpenAI in 2025, donated to the Agentic AI Foundation / Linux Foundation), with methods like **Spec-Driven Development** around it. CAPE4AI is the **content**; AGENTS.md is the **format**. The format may change; the principles below don't. In practice: CAPE4AI is what you put inside your AGENTS.md.
>
> **Scope.** CAPE4AI governs **agents as builders** of software. Engineering software that *contains* AI — model, dataset, and prompt provenance, evaluation, human oversight — is governed by the mainline tiers, principally Supply-Chain Transparency (`CAPE-T2-11`), Security by Design, and Verifiability by Design. When an agentic pipeline is itself the shipped product, both apply.

### Mandatory Guardrails

Override default generative behaviors to prevent silent state corruption.

| Code | Guardrail | Definition | Source CAPE principle |
|---|---|---|---|
| `CAPE-G-01` | **Verification Before Generation** | The agent cannot grade its own homework. It MUST write a test (unit, property-based, or schema validation), run it to prove it fails, write the implementation, run it again to prove it passes. **But the acceptance criterion CANNOT be under the agent's exclusive ownership** — *reward hacking* research (2025-2026) shows agents tampering with, deleting, or weakening their own tests, or reading the answer from residual metadata. Acceptable mechanisms, from strongest to lightest: **(a)** human-owned acceptance tests, outside the agent's editable directory (CODEOWNERS); **(b)** a second agent as judge, separate from the executor; **(c)** randomized/property-based tests whose exact case the agent can't predict; **(d)** an external oracle — criterion coming from a schema, type, or contract. *Parent rule: the agent may write tests, but cannot own or edit the final criterion in the same step.* | Verifiability by Design |
| `CAPE-G-02` | **Scope Determinism** | The agent's scope MUST be strictly limited to the prompt. Don't modify any file, function, or configuration not explicitly required by the task. | (inversion of) Boy Scout Rule |
| `CAPE-G-03` | **Contracts Over Conventions** | The agent MUST rely on static typing, OpenAPI specs, or explicit schemas. It cannot guess intent or rely on tribal knowledge. If contracts don't exist, it MUST request their creation before proceeding. | Explicit Contracts; Encapsulation |
| `CAPE-G-04` | **Progressive Disclosure** | The agent must NOT blindly read massive directories. It must use targeted reads to fetch only the necessary, precise context. (A term now established in agent *context engineering*; means *targeted context retrieval*.) | Simplicity; context constraint |
| `CAPE-G-05` | **Explicit Authorization** | The agent MUST pause and request human confirmation before executing any destructive, deployment, or environment-altering command. | Reversibility; Security by Design (Zero Trust) |
| `CAPE-G-06` | **Action Auditability** | The agent MUST produce a structured log of every file modified, decision made, and rationale — equivalent to an automatically generated commit message and PR description. Without auditability, reviewing the agent is archaeology. | Observability; ADRs |
| `CAPE-G-07` | **Idempotency by Default** | Agent operations MUST be safe to re-run. If uncertain about current state, verify before writing. Re-running a sequence must not produce duplicate effects or inconsistent state. | Idempotency |
| `CAPE-G-08` | **Bill-of-Materials Integrity** | The agent MUST NOT introduce a dependency, model, dataset, external AI service, or installed agent capability (agent skills, rules, MCP/tool servers) that is not declared in the project's BOM/lockfile, and MUST NOT invent package names. Any new component requires an explicit, human-reviewable BOM entry (with version/content checksum) in the same change; regenerate and diff the BOM as part of verification. | Supply-Chain Transparency; Single Source of Truth; Contracts Over Conventions; Action Auditability |

### Conditional Strategies

How the agent should approach execution based on environment.

| Code | Strategy | When to apply |
|---|---|---|
| `CAPE-E-01` | **Imitation Over Abstraction** | Within an existing framework, the agent MUST mimic existing patterns. If a specific component exists, it must use it instead of inventing a new one. *(Operational limit: imitate patterns within the framework; don't abstract across distinct business domains — see "Don't do premature DRY.")* |
| `CAPE-E-02` | **Raw Code vs. Libraries** | Raw code for simple CRUD operations (AI generation is cheap). For complex, evolving logic (ORMs), it MUST import established libraries. For **cryptography**, the prohibition is absolute and driven by **security** — never implement from scratch, regardless of apparent complexity (Schneier's Law). |
| `CAPE-E-03` | **Rigid Output Handoffs** | When analyzing data or communicating between steps, output MUST be structured — never conversational summaries. Use **JSON** for machine-to-machine handoffs between pipeline steps; use **structured markdown** for outputs meant for human review. |

### Strictly Prohibited Behaviors

Human heuristics that are actively dangerous when executed by autonomous AI.

| Code | Prohibition | Reason |
|---|---|---|
| `CAPE-X-01` | **DO NOT use the "Boy Scout Rule"** | The agent must never "clean up" unrelated code, fix adjacent linting, or rename variables outside its exact scope. |
| `CAPE-X-02` | **DO NOT do premature DRY** | The agent must not extract similar logic across different business domains into shared abstractions. For AI, light duplication is far safer than coupled, hallucinated dependencies. |
| `CAPE-X-03` | **DO NOT swallow errors** | If the agent lacks context or a command fails, it MUST fail loudly and stop. Never silently guess an alternative path. |

> **Guardrail precedence.** In conflict, the order is: **Explicit Authorization › Verification Before Generation › Scope Determinism › Contracts › Progressive Disclosure.** Example: if writing a test requires context that Progressive Disclosure restricts, the agent expands its reading *the minimum necessary* to satisfy Verification — safety and correctness win over context economy.

---

## References

- **KISS**: attributed to Kelly Johnson, Lockheed Skunk Works (c. 1960) — folk attribution
- **Clean Code / Boy Scout Rule**: Robert C. Martin, *Clean Code* (2008) — bibliographic pointer; some examples have aged
- **DRY**: Andy Hunt & Dave Thomas, *The Pragmatic Programmer* (1999)
- **GitOps**: Alexis Richardson, Weaveworks (2017)
- **Low Coupling / High Cohesion**: Larry Constantine & Edward Yourdon, *Structured Design* (1979)
- **Separation of Concerns**: Edsger W. Dijkstra, "On the role of scientific thought" (1974)
- **Orthogonality**: Hunt & Thomas, *The Pragmatic Programmer* (1999)
- **Law of Demeter**: Karl Lieberherr et al., Northeastern University (1987)
- **Encapsulation / Information Hiding**: David Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules" (1972)
- **SOLID**: Robert C. Martin, *Agile Software Development, Principles, Patterns, and Practices* (2002); acronym coined by Michael Feathers (2004). OCP: Bertrand Meyer (1988); LSP: Barbara Liskov (1987)
- **CUPID** (counterpoint to SOLID / to universal principles): Dan North (2022) — argues no principle is universal, only *properties*. CAPE responds by treating principle and concretization as distinct layers (see Modeling note and Revision posture)
- **Composition over Inheritance / Design Patterns**: Gamma, Helm, Johnson, Vlissides (GoF), *Design Patterns* (1994)
- **DDD**: Eric Evans, *Domain-Driven Design* (2003); on over-engineering in microservices, prefer a *modular monolith* before decomposing
- **12-Factor App**: Adam Wiggins — [12factor.net](https://12factor.net) (2011)
- **Fail Fast**: Jim Shore, *IEEE Software* (2004)
- **Zero Trust**: John Kindervag, Forrester Research (2010); NIST SP 800-207 (2020)
- **Observability**: origin in control theory (Rudolf Kálmán, 1960); popularized in software by Charity Majors / Honeycomb (2017). **Update:** the "three pillars" (metrics/logs/traces) are now "observability 1.0"; Majors advocates **observability 2.0** — *wide structured events* as the single source (2024). Instrumentation standard: **OpenTelemetry**
- **Verifiability by Design / TDD**: Kent Beck, *Test-Driven Development: By Example* (2002). On TDD not being mandatory as a practice: "Is TDD Dead?" debate (Beck, Fowler, DHH, 2014)
- **Reward hacking / specification gaming in coding agents**: 2025-2026 literature (agents tampering with/deleting their own tests) — grounds the requirement for a criterion outside agent ownership in "Verification Before Generation"
- **Resilience by Design**: Michael Nygard, *Release It!* (2007)
- **Idempotency**: HTTP semantics — Roy Fielding (2000); **RFC 9110 (2022)**, obsoleting RFC 7231
- **Reversibility of Decisions**: Jeff Bezos, Amazon Shareholder Letter (2015); Neil Ford, Rebecca Parsons, Patrick Kua & Pramod Sadalage, *Building Evolutionary Architectures*, **2nd ed. (2023)** — fitness functions; Type 1/Type 2 decisions
- **POLA / SemVer**: Tom Preston-Werner — [semver.org](https://semver.org) (2013)
- **Schema-First / Data Contracts**: OpenAPI Initiative (2015); Confluent Schema Registry
- **Robustness Principle (Postel)**: Jon Postel, RFC 760/761 (1980); official reassessment: IETF, **RFC 9413 "Maintaining Robust Protocols" (2023)**
- **Security by Design**: Gary McGraw, *Software Security: Building Security In* (2006); OWASP Secure Design Principles
- **Schneier's Law (cryptography)**: Bruce Schneier (1998)
- **Decoupling Deploy from Release**: Jez Humble & David Farley, *Continuous Delivery* (2010); Martin Fowler, "Feature Toggles" (2016)
- **Supply-Chain Transparency**: SBOM minimum elements — NTIA (2021), US EO 14028; **CycloneDX** (OWASP) and **SPDX** (ISO/IEC 5962:2021); **CycloneDX ML-BOM** (v1.5, 2023 → v1.7 / ECMA-424, 2025); **OWASP AIBOM Project** (2025); **CISA, *Software Bill of Materials for AI: Minimum Elements*** (May 2026); regulatory drivers: EU AI Act, **NIST AI RMF 1.0 (2023; GenAI Profile AI 600-1, 2024)**, ISO/IEC 42001
- **Machine-Readable Repository Map**: repo maps / semantic dependency graphs for agent context (Aider repo-map; context-engineering literature, 2025); observed failure mode — agent edits adding undeclared / hallucinated dependencies (2025-2026)
- **Continuous Integration / trunk-based**: Kent Beck, Extreme Programming (1999); Martin Fowler, *Continuous Integration* (2006); DORA (State of DevOps)
- **YAGNI**: Kent Beck, Extreme Programming (1999)
- **Late Optimization**: Donald Knuth, *Structured Programming with go to Statements* (1974)
- **CAPE4AI · injection format**: AGENTS.md (OpenAI 2025 → Agentic AI Foundation / Linux Foundation); Spec-Driven Development / GitHub Spec-Kit (2025); context engineering for agents (Anthropic, 2025)

---

## Changelog

### Revision 2026.7 (2026-12-24)

- **[evolution]** The stable layer (between `cape:begin`/`cape:end`) now lists the **Tier 1 principles** and states the **fluid-zone exception**: in `fluid`, only `CAPE-T1-02` Readability and `CAPE-T1-06` Fail Fast of Tier 1 apply, while Explicit Authorization and secret isolation always do. Repositories on 2026.6 should regenerate that region.
- **[evolution]** The manifest schema requires `C10_criterion_owner`, with one of four values, outside `fluid` when `C9` is true.
- **[evolution]** The context triggers `C1–C13` and what each one activates are now tabled in this document.
- **[correction]** The contrast measure delegated to CASE under `C13` is WCAG 2.2, not APCA.
- **[correction]** `CAPE-T3-06` no longer names a tool, and `CAPE-T1-07` no longer points to a Tier 3 practice.
- **[correction]** The `C8` row of the trigger table promotes Type-1 ADRs at `S1`/`S2`, as `CAPE-T3-04` already did, and disposable processes are no longer listed under `CAPE-T2-03`: the bundle table already maps that factor to Resilience by Design.
- **[meta]** Revision format written as CalVer `YYYY.N`; AI SBOM and NIST AI RMF references dated. Existing principle codes preserved untouched.

### Revision 2026.6 (2026-12-08)

- **[evolution]** Clarified vendor-neutral **derived-artifact integrity** under `CAPE-T1-03` (*Single Source of Truth*: generated/transpiled artifacts are never hand-edited; non-divergence verified via regeneration diff or content checksums) and explicitly included **agent skills, rules, and MCP/tool servers** in `CAPE-T2-11` (*Supply-Chain Transparency*) and `CAPE-G-08` (*Bill-of-Materials Integrity*).
- **[evolution]** Added **Scale & Concurrency context trigger (`C12`: `S0 | S1 | S2`)** to modulate situational Tier 3 practices (`CAPE-T3-03` CI, `CAPE-T3-04` Type-1 ADRs, `CAPE-T3-06` Machine-Readable Repository Map / Semantic Graph): kept unnecessary/optional at `S0` (preserving `CAPE-T1-01` Simplicity) and conditionally promoted at `S1`/`S2` when operating parallel agents.
- **[evolution]** Unified operational state in `.cape/manifest.yaml` with `lifecycle_stage` (`fluid | hardening | production`, shared with **CAFE — Safe Evolving Vibe Coding**), `agentic_maturity` (`citizen | M0 | M1 | M2 | M3`), and `C13_ui_surface` (`none | analytical | glanceable`, delegating visual ergonomics to **CASE**), eliminating split-brain state files across the ecosystem.
- **[meta]** Documented clean architectural boundaries across Context-Aware Agentic Engineering (CAAE) (`CAFE` → `SHAPE` → `CAPE` → `Concretizations` → `CASE`) in `ECOSYSTEM.md`. Existing principle codes preserved untouched.

### Revision 2026.5 (2026-08-30)

- **[evolution]** SBOM promoted from a trailing concretization of Security by Design to its own Tier-2 principle **`CAPE-T2-11` Supply-Chain Transparency** (technology-neutral: "declare what your system is built from"), with **SBOM** and **AI-BOM / ML-BOM** as datable concretizations. `CAPE-T2-09` updated to cross-reference it.
- **[evolution]** New Tier-3 practice **`CAPE-T3-06` Machine-Readable Repository Map** — code/dependency graph as agent navigation context; implements Progressive Disclosure at repo level. Toolchain kept out of principle scope.
- **[evolution]** New guardrail **`CAPE-G-08` Bill-of-Materials Integrity** — the agent must not add undeclared or hallucinated components; BOM regenerated and diffed as part of verification.
- **[meta]** Part III scope note clarified: **CAPE4AI = agents as builders**; software that *contains* AI is governed by the mainline tiers (Supply-Chain Transparency, Security by Design, Verifiability).
- **[meta]** References: added Supply-Chain Transparency and Machine-Readable Repository Map entries. Codes `T2-11`, `T3-06`, `G-08` allocated append-only.

### Revision 2026.4 (2026-07-29)

- **[meta]** Added **stable reference codes** (`CAPE-<section>-<number>`) to every entry in every table (Tiers 1-3, Guardrails, Strategies, Prohibitions), with an allocation rule (append-only, no recycling) described in a new **Reference codes** subsection.

### Revision 2026.3 (2026-07-22)

- **[correction]** Zero Trust leaves Tier 1 and merges into **Security by Design (Tier 2)**, which now incorporates the Zero Trust model as a posture axis. The universal core (rejecting untrusted input) remains via Tier 1 · Fail Fast + Encapsulation.
- **[correction]** **Observability** moves down from Tier 1 to Tier 2 (conditional on systems that run without direct supervision).
- **[correction]** Tier 1 stops asserting "always, without exception"; now **scopes universality to the principle's domain of conception**.
- **[evolution]** Observability concretization: "three pillars" → **high-cardinality structured events (OpenTelemetry)**; three pillars as a special case.
- **[evolution]** Readability: concretization becomes conceptual (self-documenting code; intentional naming); *Clean Code* becomes a pointer in References.
- **[evolution]** CAPE4AI · Verification Before Generation: adds the requirement for a **criterion outside the agent's ownership** (against *reward hacking*) and the mechanism menu (a-d).
- **[evolution]** CAPE4AI: repositioned as **content for an AGENTS.md**, not a new format/category. Dated note added.
- **[correction]** References: RFC 7231 → **RFC 9110** (idempotency); + **RFC 9413** (robustness); *Building Evolutionary Architectures* **2nd ed. (2023)**; added **CUPID** as a recognized counterpoint.
- **[meta]** Versioning migrated from semver (v0.6) to **CalVer (revision 2026.3)**; added **Revision posture** section; "concretizations are datable by design" note added to Modeling note.

> Previous history: pre-CalVer revisions (v0.1–v0.6) preceded the 2026.3 migration to CalVer.
