# Como o CAAE se Encaixa no Ecossistema de Engenharia Agêntica

> A maioria dos frameworks de engenharia assistida por IA resolve **uma camada** do ciclo com um **nível fixo de cerimônia**.
> O **CAAE** foi projetado como um sistema operacional modular do repositório — comece leve em `fluid`, escale o rigor estritamente conforme o contexto real (`C1–C13`, `S0–S2`) e componha de forma limpa com ferramentas que o time já usa, sem duplicar fontes de verdade.

---

## 1. Ferramentas Diferentes Resolvem Camadas Diferentes

Em vez de tratar frameworks agênticos como concorrentes excludentes, mapeie-os pela camada que realmente governam:

| Camada | Pergunta principal | Projetos representativos | Módulo CAAE |
| :--- | :--- | :--- | :--- |
| **Descoberta de produto (upstream)** | *Qual produto devemos construir e por quê?* | **BMAD-METHOD** (personas virtuais `@pm` / `@analyst` / `@architect`), **HarnessKit** (`run-upstream`, `business-memory`) | *(fora de escopo)* |
| **Rastreamento de specs e mudanças** | *Qual mudança discreta está sendo especificada e construída?* | **GitHub Spec Kit**, **OpenSpec** (delta specs), **HarnessKit** (`pbb-design`, `scope-refinement`, `BACKLOG.md`) | **SHAPE** (`STORY-NNN.md` + commits ISO/IEC 14764) |
| **Micro-disciplina de execução** | *Como o agente codifica e testa dentro de uma tarefa?* | **Superpowers** (brainstorming, TDD estrito, loops de revisão), **HarnessKit** (`tdd-orchestrator`, `hrns run` / `hrns qa` autônomos) | *(complementar; o CAAE define o contrato externo)* |
| **Governança do repo, ciclo de vida e ferramental** | *Quanto rigor este repo exige agora e quais gates o garantem?* | `AGENTS.md` (apenas o formato) | **CAFE**, **CAPE**, **CA Concretizations**, **CASE** |

---

## 2. Guia de Comparação e Composição

| Framework | Ponto forte principal | Onde o CAAE complementa (projetos grandes) | Sobreposição a evitar (1 SSOT) |
| :--- | :--- | :--- | :--- |
| **GitHub Spec Kit** *(SDD linear)* | Pipeline CLI estruturado (`constitution → spec → plan → tasks → implement`) com checagens cruzadas entre artefatos. | O `constitution.md` do Spec Kit começa em branco e estático. O **CAPE** gera uma constituição calibrada ao contexto (`C1–C13`) com detecção de drift e oráculos externos (`CAPE-G-01`); **Concretizations** conecta CI, hooks e overlays corporativos; **CASE** verifica ergonomia visual (`CASE-T1-01`). | Intent Specs do `SHAPE` se sobrepõem a `spec.md` / `tasks.md`. Se o time já roda Spec Kit, adote **CAPE + Concretizations + CASE** (e opcionalmente apenas o hook `commit-msg` do SHAPE). |
| **OpenSpec** *(SDD incremental)* | Delta specs leves para *brownfield* (`ADDED / MODIFIED / REMOVED`) mesclados ao arquivar cada mudança. | Alta sinergia: **CAFE** cobre ideação rápida antes de deltas formais; **CAPE**, **Concretizations** e **CASE** adicionam rigor de engenharia no repositório, gates de segredos/SBOM e contraste visual que o OpenSpec não cobre. | Pequena sobreposição apenas se usar Stories do `SHAPE` junto com `openspec/changes/`. Mantenha um único dono para mudanças. |
| **BMAD-METHOD** *(ágil multi-persona)* | Descoberta upstream guiada por personas especialistas (`@pm`, `@analyst`, `@architect`, `@dev`, `@qa`). | BMAD transforma visão vaga em PRDs e épicos. **CAPE**, **Concretizations** e **CASE** trazem o que personas em prompt não garantem: rigor calibrado, gates determinísticos em CI/pre-commit, integridade de BOM (`CAPE-G-08`) e checagem WCAG 2.2. Em experimentos rápidos, **CAFE** evita overhead multi-persona. | Sobreposição de planejamento com `SHAPE` (`EPICS` / `STORIES`). Mantenha uma única fonte de verdade para backlog. |
| **Superpowers** *(disciplina tática de código)* | Impõe execução diária disciplinada: checagem socrática de design, TDD estrito, planos curtos e loops de revisão. | **Melhor sinergia.** Superpowers governa o **micro-loop** (*como* o agente escreve uma feature com disciplina); o **CAAE** governa o **macro-contrato** do repositório (`.cape/manifest.yaml`, guarda de escrita `.env*` em `fluid`, propriedade do oráculo `C10`, ferramental FOSS/enterprise, commits ISO/IEC 14764 e tokens CASE). | Quase nenhuma — os dois funcionam perfeitamente lado a lado. |
| **HarnessKit** *(harness SDLC ponta a ponta + runner autônomo)* | Fluxo SDLC opinativo completo com memória dupla (`business-memory` + `project-memory`), Lean Inception/PBB, DDD em 4 fases (`scope-refinement`), TDD estrito (`tdd-orchestrator`), revisão socrática/QA adversarial e CLI/SDK autônomo (`@romabeckman/hrns`: `hrns run` / `hrns qa`) que executa os testes do projeto-alvo com evidência de runtime. | O HarnessKit impõe cerimônia fixa de SDLC focada no loop de execução/QA do projeto-alvo, sem calibragem de rigor por risco nem wiring determinístico de CI/supply-chain do repositório. O **CAAE** soma rigor proporcional ao contexto (`CAPE` `C1–C13`, `S0–S2`), ideação segura em `fluid` com guarda de escrita `.env*` e graduação citizen (`CAFE`), gates determinísticos de CI/hooks/SCA/SBOM e overlays corporativos (`Concretizations`, `CAPE-G-08`, `CAPE-T2-11`), ergonomia visual WCAG 2.2 (`CASE`, `CASE-T1-01`), propriedade externa de oráculos (`CAPE-G-01` / `C10`) e proveniência Git ISO/IEC 14764 (`SHAPE`). | Sobreposição relevante de planejamento e memória entre `pbb-design` / `scope-refinement` / `docs/product/BACKLOG.md` e Stories do `SHAPE`, e entre regras estáticas em `project-memory` (`docs/adr/TESTS.md`) e guardrails gerados pelo `CAPE`. Se o time já roda HarnessKit para descoberta, DDD/TDD ou `hrns run`/`hrns qa`, adote **CAPE + Concretizations + CASE** (e opcionalmente `CAFE` para experimentos rápidos ou apenas o hook `commit-msg` do `SHAPE`). |

---

## 3. Receitas Práticas para Projetos Grandes (`S1` / `S2`)

### Receita A — Já usa GitHub Spec Kit, OpenSpec ou HarnessKit

Mantenha seu pipeline de specs ou runner de SDLC como dono das mudanças e da execução, e adicione o CAAE para regras proporcionais ao contexto, ferramental determinístico de CI/BOM e verificação visual:

```text
Instalar https://tutume.github.io/ca-agentic-engineering/llms.txt
```

Depois use apenas `cape-evaluator`, `ca-concretizer` e opcionalmente `case-surface` (quando `C13_ui_surface != "none"`). Para instalar skills isoladas via CLI sem hooks nativos, use `npx skills add tutume/ca-agentic-engineering --skill <nome>` (ver [Instalar e atualizar](/pt-br/install.md)).

### Receita B — Já usa Superpowers no dia a dia

Mantenha o Superpowers para TDD e disciplina de execução por tarefa, e instale a suíte CAAE completa para governar zonas de ciclo de vida, guardrails do repositório, proveniência Git e gates determinísticos em CI:

```text
Instalar https://tutume.github.io/ca-agentic-engineering/llms.txt
```

### Receita C — Stack enterprise (Datadog, Snyk, LaunchDarkly)

Use `ca-concretizer` com `.cape/providers.yaml` para mapear slots `CAPE-*` para plataformas comerciais licenciadas mantendo padrões abertos (`OpenTelemetry`, `OpenFeature`, `CycloneDX`, `OpenAPI`) na fronteira do código (`CAPE-T2-07`).

---

## 4. Limites Honestos — O que o CAAE Não Tenta Ser

- **Não é um simulador multi-persona de descoberta de produto:** se você precisa de brainstorming guiado de PRD/UX com papéis Scrum simulados, combine com BMAD ou com o fluxo de produto do time.
- **Não é um coach de micro-loop de TDD/código por tarefa:** o CAAE define *qual* oráculo externo deve existir (`CAPE-G-01`), não a cadência minuto a minuto de prompts — combina muito bem com Superpowers.
- **Não é um orquestrador autônomo de SDLC nem runner de agentes:** o CAAE define o contrato do repositório, as zonas de ciclo de vida e os gates determinísticos de CI/BOM sob os quais qualquer runner (como `hrns run` / `hrns qa` do HarnessKit) opera — não substitui o runner de execução.
- **Não é um SaaS proprietário nem um registry fechado de specs:** os princípios permanecem neutros (`CAPE`), as ferramentas padrão são genuinamente OSI-FOSS (`Concretizations`) e plataformas corporativas seguem como overlays reversíveis (`.cape/providers.yaml`).
