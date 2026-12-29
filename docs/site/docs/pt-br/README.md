# CAAE — Context-Aware Agentic Engineering

> A versão em inglês é a oficial. Esta tradução pode estar atrasada em relação a ela.

> CAPE rev 2026.7 · status: experimental · [Repositório GitHub](https://github.com/tutume/ca-agentic-engineering)

Um modelo operacional modular para engenharia de software assistida por IA: **cinco capacidades independentes** que funcionam isoladas com zero dependências cruzadas, ou se compõem de forma limpa por meio de um único `.cape/manifest.yaml`.

## Início rápido

### Primário — Suíte completa via agente de IA (recomendado)

Cole este prompt no **Antigravity**, **Claude Code** ou qualquer agente com suporte a skills:

```text
Instalar https://tutume.github.io/ca-agentic-engineering/llms.txt
```

O agente lê [`llms.txt`](../llms.txt ':ignore'), pergunta o escopo **local (projeto)** ou **global (usuário)** e instala os pacotes com verificação SHA-256 e zero telemetria:
- **Antigravity** (plugin global: 6 skills + hooks `PreInvocation`/guarda `.env*` + subagente `shadow-architect` somente-leitura + regras; local: skills + regras)
- **Claude Code** (6 skills + hook `PreToolUse` `cafe_guard.py` + subagente `shadow-architect` + comandos `/commit-*`)
- **Cursor / Codex / OpenCode / Windsurf** (6 skills portáveis)

Repositório fonte: **[`github.com/tutume/ca-agentic-engineering`](https://github.com/tutume/ca-agentic-engineering)** · Guia detalhado: [Instalar e atualizar](/pt-br/install.md)

### Alternativa — CLI (`npx skills`)

```bash
# Instalar as 6 skills direto do GitHub:
npx skills add tutume/ca-agentic-engineering

# Ou instalar apenas uma capacidade isolada (ex.: só CAFE ou só CAPE):
npx skills add tutume/ca-agentic-engineering --skill cafe-orchestrator
npx skills add tutume/ca-agentic-engineering --skill cape-evaluator
```

## Documentação por Capacidade

Cada capacidade é **100% independente** e possui documentação própria:

| Capacidade | Papel | Documentação |
| :--- | :--- | :--- |
| **CAFE** | *Safe Evolving Vibe Coding* (`fluid → hardening → production`) e graduação *Citizen Dev* | [CAFE — Engenharia Fluida](/pt-br/cafe.md) |
| **CAPE** | Núcleo constitucional: princípios em tiers (`T1–T3`), guardrails `CAPE4AI`, gatilhos `C1–C13` e drift | [Especificação completa](/pt-br/cape.md) · [Modelo de decisão](/pt-br/decision-model.md) · [Protocolo do avaliador](/pt-br/evaluator.md) · [Saída de referência](/pt-br/evaluator-example.md) |
| **SHAPE** | *Atomic Intent Specs* Dual-Plane (`docs/stories/STORY-NNN.md`) e proveniência Git ISO/IEC 14764 | [SHAPE — Planejamento & Commits](/pt-br/shape.md) |
| **CA Concretizations** | Catálogo curado OSI-FOSS + overlays corporativos `.cape/providers.yaml` em CI, Taskfile e hooks | [Visão geral e catálogos](/concretizations/pt-br/README.md) · [Protocolo do concretizer](/concretizations/pt-br/concretizer.md) |
| **CASE** | Tokens W3C DTCG 2025.10 em OKLCH e verificação determinística de contraste WCAG 2.2 (`C13_ui_surface`) | [CASE — Ergonomia Visual](/pt-br/case.md) |

## Arquitetura e Encaixe no Ecossistema

- **[Visão geral do CAAE & Escada M0→M3](/pt-br/ecosystem.md)** — fronteiras dos módulos, plano de controle `.cape/` e estágios de maturidade (`citizen`, `M0→M3`).
- **[Como o CAAE se Encaixa](/pt-br/comparison.md)** — como o CAAE complementa projetos grandes e compõe com **GitHub Spec Kit (SDD)**, **OpenSpec**, **BMAD-METHOD**, **HarnessKit** e **Superpowers**.
- **[Instalar e atualizar](/pt-br/install.md)** — pacotes SHA-256, escopos, checagem de drift e atualizações.
