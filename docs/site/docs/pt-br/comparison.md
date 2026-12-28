# Como o CAAE se Encaixa no Ecossistema de Engenharia Agêntica

> A maioria dos frameworks de engenharia assistida por IA resolve **uma camada** do ciclo com um **nível fixo de cerimônia**.
> O **CAAE** foi projetado como um sistema operacional modular do repositório — comece leve em `fluid`, escale o rigor estritamente conforme o contexto real (`C1–C13`, `S0–S2`) e componha de forma limpa com ferramentas que o time já usa, sem duplicar fontes de verdade.

---

## 1. Ferramentas Diferentes Resolvem Camadas Diferentes

Em vez de tratar frameworks agênticos como concorrentes excludentes, mapeie-os pela camada que realmente governam:

| Camada | Pergunta principal | Projetos representativos | Módulo CAAE |
| :--- | :--- | :--- | :--- |
| **Descoberta de produto (upstream)** | *Qual produto devemos construir e por quê?* | **BMAD-METHOD** (personas virtuais `@pm` / `@analyst` / `@architect`) | *(fora de escopo)* |
| **Rastreamento de specs e mudanças** | *Qual mudança discreta está sendo especificada e construída?* | **GitHub Spec Kit**, **OpenSpec** (delta specs) | **SHAPE** (`STORY-NNN.md` + commits ISO/IEC 14764) |
| **Micro-disciplina de execução** | *Como o agente codifica e testa dentro de uma tarefa?* | **Superpowers** (brainstorming, TDD estrito, loops de revisão) | *(complementar; o CAAE define o contrato externo)* |
| **Governança do repo, ciclo de vida e ferramental** | *Quanto rigor este repo exige agora e quais gates o garantem?* | `AGENTS.md` (apenas o formato) | **CAFE**, **CAPE**, **CA Concretizations**, **CASE** |

---

## 2. Guia de Comparação e Composição

| Framework | Ponto forte principal | Onde o CAAE complementa (projetos grandes) | Sobreposição a evitar (1 SSOT) |
| :--- | :--- | :--- | :--- |
| **GitHub Spec Kit** *(SDD linear)* | Pipeline CLI estruturado (`constitution → spec → plan → tasks → implement`) com checagens cruzadas entre artefatos. | O `constitution.md` do Spec Kit começa em branco e estático. O **CAPE** gera uma constituição calibrada ao contexto (`C1–C13`) com detecção de drift e oráculos externos (`CAPE-G-01`); **Concretizations** conecta CI, hooks e overlays corporativos; **CASE** verifica ergonomia visual (`CASE-T1-01`). | Intent Specs do `SHAPE` se sobrepõem a `spec.md` / `tasks.md`. Se o time já roda Spec Kit, adote **CAPE + Concretizations + CASE** (e opcionalmente apenas o hook `commit-msg` do SHAPE). |
| **OpenSpec** *(SDD incremental)* | Delta specs leves para *brownfield* (`ADDED / MODIFIED / REMOVED`) mesclados ao arquivar cada mudança. | Alta sinergia: **CAFE** cobre ideação rápida antes de deltas formais; **CAPE**, **Concretizations** e **CASE** adicionam rigor de engenharia no repositório, gates de segredos/SBOM e contraste visual que o OpenSpec não cobre. | Pequena sobreposição apenas se usar Stories do `SHAPE` junto com `openspec/changes/`. Mantenha um único dono para mudanças. |
| **BMAD-METHOD** *(ágil multi-persona)* | Descoberta upstream guiada por personas especialistas (`@pm`, `@analyst`, `@architect`, `@dev`, `@qa`). | BMAD transforma visão vaga em PRDs e épicos. **CAPE**, **Concretizations** e **CASE** trazem o que personas em prompt não garantem: rigor calibrado, gates determinísticos em CI/pre-commit, integridade de BOM (`CAPE-G-08`) e checagem WCAG 2.2. Em experimentos rápidos, **CAFE** evita overhead multi-persona. | Sobreposição de planejamento com `SHAPE` (`EPICS` / `STORIES`). Mantenha uma única fonte de verdade para backlog. |
| **Superpowers** *(disciplina tática de código)* | Impõe execução diária disciplinada: checagem socrática de design, TDD estrito, planos curtos e loops de revisão. | **Melhor sinergia.** Superpowers governa o **micro-loop** (*como* o agente escreve uma feature com disciplina); o **CAAE** governa o **macro-contrato** do repositório (`.cape/manifest.yaml`, guarda de escrita `.env*` em `fluid`, propriedade do oráculo `C10`, ferramental FOSS/enterprise, commits ISO/IEC 14764 e tokens CASE). | Quase nenhuma — os dois funcionam perfeitamente lado a lado. |

---

## 3. Receitas Práticas para Projetos Grandes (`S1` / `S2`)

### Receita A — Já usa GitHub Spec Kit ou OpenSpec

Mantenha seu pipeline de specs como rastreador de mudanças e adicione o CAAE para regras proporcionais ao contexto, ferramental e verificação visual:

```bash
npx skills add tutume/ca-agentic-engineering --skill cape-evaluator
npx skills add tutume/ca-agentic-engineering --skill ca-concretizer
# Opcional se o repositório tiver interface visual (C13_ui_surface != "none"):
npx skills add tutume/ca-agentic-engineering --skill case-surface
```

### Receita B — Já usa Superpowers no dia a dia

Mantenha o Superpowers para TDD e disciplina de execução por tarefa, e instale a suíte CAAE completa para governar zonas de ciclo de vida, guardrails do repositório, proveniência Git e gates determinísticos em CI:

```bash
npx skills add tutume/ca-agentic-engineering
```

### Receita C — Stack enterprise (Datadog, Snyk, LaunchDarkly)

Use `ca-concretizer` com `.cape/providers.yaml` para mapear slots `CAPE-*` para plataformas comerciais licenciadas mantendo padrões abertos (`OpenTelemetry`, `OpenFeature`, `CycloneDX`, `OpenAPI`) na fronteira do código (`CAPE-T2-07`).

---

## 4. Limites Honestos — O que o CAAE Não Tenta Ser

- **Não é um simulador multi-persona de descoberta de produto:** se você precisa de brainstorming guiado de PRD/UX com papéis Scrum simulados, combine com BMAD ou com o fluxo de produto do time.
- **Não é um coach de micro-loop de TDD/código por tarefa:** o CAAE define *qual* oráculo externo deve existir (`CAPE-G-01`), não a cadência minuto a minuto de prompts — combina muito bem com Superpowers.
- **Não é um SaaS proprietário nem um registry fechado de specs:** os princípios permanecem neutros (`CAPE`), as ferramentas padrão são genuinamente OSI-FOSS (`Concretizations`) e plataformas corporativas seguem como overlays reversíveis (`.cape/providers.yaml`).
