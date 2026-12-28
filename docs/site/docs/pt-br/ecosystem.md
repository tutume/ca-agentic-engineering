# Context-Aware Agentic Engineering — Visão geral e guia de transformação

> **Um modelo de operação, cinco capacidades modulares, nenhuma cerimônia sem contexto.**
> Feito para guiar equipes, pessoas de engenharia de todos os níveis e quem constrói sem ser da área, desde os fluxos legados centrados em pessoas (`M0`) e a ideação fluida segura (`CAFE`) até um destino **100% agêntico, com o humano sobre o loop (`M3`)**.

---

## 1. Independente primeiro, composável por escolha

Todo módulo desta suíte é **100% independente**: nenhuma dependência de execução obrigatória entre módulos irmãos.

- Quer **apenas** rigor de engenharia e detecção de drift no `AGENTS.md`? Instale `tutume/ca-agentic-engineering` (`frameworks/cape`) (`cape-evaluator`).
- Quer **apenas** uma skill que configure ferramentas FOSS sem aprisionamento (ex.: varredura de segredos, linters de fronteira, SBOM)? Instale `tutume/ca-agentic-engineering` (`frameworks/concretizations`) (`ca-concretizer`).
- Quer **apenas** as zonas de ciclo de vida do *Safe Evolving Vibe Coding* (`fluid → hardening → production`)? Instale `tutume/ca-agentic-engineering` (`frameworks/cafe`) (`cafe-orchestrator`).
- Quer **apenas** a proveniência de commits ISO/IEC 14764 (`feat|fix|adapt|refactor`) ou projeções de stories sem conflito? Instale `tutume/ca-agentic-engineering` (`frameworks/shape`) (`shape-ops`).
- Quer **apenas** tokens OKLCH W3C DTCG 2025.10 e verificação determinística de contraste? Instale `tutume/ca-agentic-engineering` (`frameworks/case`) (`case-surface`).

Instalados juntos (ou ativados pelo `ca-bootstrap`), eles se encaixam em um **único contrato compartilhado** (`.cape/manifest.yaml`), sem se sobrepor nem se contradizer:

| Capacidade | Caminho do módulo | Pergunta central | Fronteira de responsabilidade |
| :--- | :--- | :--- | :--- |
| **CAFE** (*Context-Aware Fluid Engineering*) | `tutume/ca-agentic-engineering` (`frameworks/cafe`) | *"Como prototipar na velocidade do pensamento com segurança e evoluir até a produção?"* | **Safe Evolving Vibe Coding** (para todos os níveis de desenvolvimento e para *Desenvolvedores Cidadãos Governados*). Contenção em sandbox, progressão da zona fluida ao hardening e passagem assistida de graduação para o CAPE. |
| **SHAPE** (*Stories Help Align Planning and Engineering*) | `tutume/ca-agentic-engineering` (`frameworks/shape`) | *"Que valor estamos construindo, por que mudou e quem ou o que escreveu?"* | **Processo, Intent Specs e proveniência no Git.** *Intent Specs* atômicas (stories), taxonomia de motivação ISO/IEC 14764 (`feat \| fix \| adapt \| refactor`), ADRs Tipo 1 e proveniência de commits autônomos. |
| **CAPE** (*Context-Aware Pragmatic Engineering*) | `tutume/ca-agentic-engineering` (`frameworks/cape`) | *"Que nível exato de rigor de engenharia e de guardrails de IA este contexto pede?"* | **Núcleo constitucional.** Princípios em tiers (`T1–T3`), guardrails `CAPE4AI` (`G/E/X`), gatilhos de contexto e escala (`C1–C13`), detecção de drift e o único `.cape/manifest.yaml` canônico. |
| **CA Concretizations** | `tutume/ca-agentic-engineering` (`frameworks/concretizations`) | *"Que ferramentas concretas fazem valer esses princípios sem aprisionamento?"* | **Catálogo de ferramentas e concretizer.** Padrões OSI-FOSS opinativos por código `CAPE-*`, mais substituições comerciais ou corporativas plugáveis (`.cape/providers.yaml`) ancoradas em padrões abertos. |
| **CASE** (*Context-Aware Surface Engineering*) | `tutume/ca-agentic-engineering` (`frameworks/case`) | *"Como as superfícies visuais devem se comportar para a ergonomia ocular humana e os cockpits agênticos?"* | **Sistema de superfície perceptual.** Tokens W3C DTCG 2025.10 em OKLCH, verificação de contraste WCAG 2.2 (`case_lint.py`), simetria Selenized e perfis operacionais por ambiente e densidade. |

---

## 2. Fonte única de estado e diretório de controle limpo (`.cape/`)

Sem arquivos de estado divergentes e sem proliferação de pastas ocultas na raiz do repositório. Cada capacidade lê e grava a sua fatia do plano de controle dentro de um único diretório oculto, `.cape/`:

- `.cape/manifest.yaml`: estado canônico de contexto, ciclo de vida e maturidade:
  - `lifecycle_stage`: `fluid | hardening | production`, compartilhado entre **CAFE** e **CAPE**.
    - `fluid`: mínimo de PoC (Legibilidade `CAPE-T1-02` + Fail Fast `CAPE-T1-06` + isolamento de segredos e sandbox).
    - `hardening`: Tier 1 completo + contratos explícitos + oráculos de aceitação (`CAPE-G-01`).
    - `production`: Tier 1 completo + **apenas** os itens de Tier 2 ativados por `C1–C13` (nunca exigindo itens de Tier 2/3 não ativados).
  - `agentic_maturity`: `citizen | M0 | M1 | M2 | M3`, que acompanha o estágio de transformação da equipe.
  - `state.C12_scale_tier`: `S0 | S1 | S2`, que escala práticas situacionais de Tier 3 (Repo Map/Graph `CAPE-T3-06`, CI `CAPE-T3-03`, ADRs Tipo 1 `CAPE-T3-04`) de opcionais em `S0` a requisitos condicionais em `S1`/`S2`.
  - `state.C13_ui_surface`: `none | analytical | glanceable`, que ativa os tokens e as verificações de contraste do **CASE** quando existem superfícies para pessoas.
- `.cape/providers.yaml` *(opcional)*: substituições de ferramentas corporativas ou comerciais para o **CA Concretizations**.
- `.cape/fluid-context.md` *(opcional, com o legado `.cafe/context.md` como alternativa)*: trilha de contexto fluido mantida pelo agente do **CAFE**.
- `.cape/commit-standards.conf` *(opcional, com o legado `./commit-standards.conf` como alternativa)*: escopos de domínio e módulo do projeto para o **SHAPE**.
- `.cape/tokens/case.tokens.json` *(alternativa opcional quando o projeto não tem pasta de estilos ou tokens)*: tokens base DTCG OKLCH do **CASE**.

---

## 3. Instrumentação em dois planos (para pessoas e para agentes de IA)

Para chegar a um destino **100% agêntico** sem criar uma caixa-preta opaca nem afogar as pessoas no *imposto de verificação da IA* (revisar à mão milhares de linhas geradas), todo artefato segue o desenho **canônico para a máquina, projetado para o humano**:

1. **Estado canônico atômico (máquina primeiro):** itens de trabalho (`docs/stories/STORY-NNN.md` ou `stories/STORY-NNN.md`), ADRs (`docs/decisions/ADR-NNN.md` ou `decisions/ADR-NNN.md`), manifests (`.cape/manifest.yaml`) e design tokens (`*.tokens.json`) são arquivos atômicos e validados por schema, para que agentes paralelos em workspaces ou worktrees isolados nunca colidam em tabelas Markdown monolíticas.
2. **Projeções humanas geradas e integridade dos derivados (`CAPE-T1-03`):** visões consolidadas (`STORIES.projected.md`, `ROADMAP.projected.md`, resumos de release) e pacotes de agente transpilados são renderizados de forma determinística a partir dos arquivos canônicos, nunca editados à mão, com a não divergência verificável por regeneração ou checksum de conteúdo. Capacidades instaladas no agente (skills, regras, servidores MCP) seguem a mesma disciplina de BOM e proveniência das dependências de código (`CAPE-T2-11` / `CAPE-G-08`).
3. **Intent Spec (`SHAPE`) → Oráculo de engenharia (`CAPE`):** as pessoas são donas das **Intent Specs** (resultados, escopo negativo, fronteiras Tipo 1) e dos **oráculos de aceitação** (testes e contratos sob `CODEOWNERS`); os agentes executam dentro de funções de fitness automatizadas.
4. **Diffs cognitivos e gestão por exceção (humano sobre o loop):** mudanças reversíveis de rotina (**Tipo 2**) com `Risk: low | medium` seguem de forma autônoma quando contratos, funções de fitness e gates de mutação e aceitação passam. A interrupção humana fica para intenção ambígua, decisões **Tipo 1 (irreversíveis)** / `BREAKING CHANGE (!)`, `Risk: high | critical`, operações destrutivas (`CAPE-G-05`) e os limiares de graduação **CAFE → CAPE**.

---

## 4. Escada de transformação em fases (`Citizen` e `M0 → M3`)

| Estágio | Perfil | Capacidades ativas | Papel humano |
| :--- | :--- | :--- | :--- |
| **`citizen`** | Quem constrói sem ser da área técnica e quem idealiza rápido (*Safe Evolving Vibe Coding*) | `CAFE` (sandbox `fluid`, 4 sinais de risco em linguagem simples, tokens padrão do `CASE`). Cruzado o limiar de risco, um dossiê assistido de graduação vai para o `CAPE`. | Intenção de negócio e de produto em conversa. |
| **`M0`** | Brownfield legado ou arcaico | Auditoria diagnóstica do `CAPE`, guardrails estáveis no `AGENTS.md`, commits `SHAPE` daqui para a frente (`Author-mode: pair \| ai`). | Pareamento com humano no loop e revisão tática. |
| **`M1`** | Engenharia assistida por IA padronizada | Hooks locais e de CI do `CA Concretizations` (lint, segredos, funções de fitness de fronteira, commitlint do `SHAPE`; FOSS ou camada corporativa). | Aprovação de stories + revisão filtrada de PR. |
| **`M2`** | Supervisão ancorada em especificação | Workspaces de agentes em paralelo; Intent Specs atômicas do `SHAPE` + oráculos sob `CODEOWNERS`; Repo Map/Graph de `C12` (`S1/S2`); lint de contraste do `CASE` (`C13`). | **Humano sobre o loop**: aprova Specs, ADRs Tipo 1 e *diffs cognitivos*. |
| **`M3`** | **100% agêntico ("Dark Factory")** | Enxames autônomos de ponta a ponta por `fluid -> hardening -> production`, testes de mutação, diff de SBOM/AI-BOM, release com feature flags, telemetria `Author-mode: autonomous`. | Direção estratégica, orçamentos de política e governança de exceções e decisões Tipo 1. |
