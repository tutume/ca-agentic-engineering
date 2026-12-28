# CAPE — Context-Aware Pragmatic Engineering

> A versão em inglês é a oficial. Esta tradução pode estar atrasada em relação a ela.

> rev 2026.7 · status: experimental

Um framework de princípios para engenharia de software assistida por IA: como decidir o nível certo de rigor (segurança, testes, observabilidade, contratos, mapas de repositório) para o contexto e a escala real de um projeto — sem superengenhar protótipos nem subengenhar produção.

- **Especificação principal**: [CAPE.md](/pt-br/cape.md)
- **Protocolo de avaliação**: [evaluator.md](/pt-br/evaluator.md)
- **Saída do avaliador — referência**: [evaluator-example.md](/pt-br/evaluator-example.md)
- **Checklist de tiers e guardrails**: [decision-model.md](/pt-br/decision-model.md)
- **Instalar e atualizar**: [install.md](/pt-br/install.md)
- **Ecossistema CAAE & Escada M0→M3**: [ecosystem.md](/pt-br/ecosystem.md)

## Início rápido

Instale via Agent Skills abertas (a partir deste portal ou direto do GitHub):

```bash
npx skills add https://tutume.github.io/ca-agentic-engineering
# ou apenas o CAPE individualmente:
npx skills add tutume/ca-agentic-engineering --skill cape-evaluator
```

O CAPE é implementado e aplicado via [`cape-evaluator`](/pt-br/evaluator.md): a skill avalia o repositório, escreve os guardrails nas instruções nativas sempre-ativas de cada agente em uso (ou no `AGENTS.md`) e grava o estado datado do projeto (`C1–C13`, `lifecycle_stage`, `agentic_maturity`) em `.cape/manifest.yaml`. Para os plugins nativos completos (com hooks e subagente `shadow-architect` para Antigravity e Claude Code), veja [`llms.txt`](../llms.txt ':ignore') e [install.md](/pt-br/install.md).

## Módulos Companheiros (Opcionais)

O CAPE funciona de forma **100% independente**, e também atua como núcleo constitucional do **Context-Aware Agentic Engineering (CAAE)**:

- **[CAFE](/pt-br/cafe.md)** — *Safe Evolving Vibe Coding* (`fluid → hardening → production`) compartilhando `lifecycle_stage` em `.cape/manifest.yaml`.
- **[CA Concretizations](/concretizations/pt-br/README.md)** — catálogo curado OSI-FOSS + overlays corporativos `.cape/providers.yaml` conectados em CI, Taskfile ou hooks.
- **[SHAPE](/pt-br/shape.md)** — *Atomic Intent Specs* Dual-Plane (`docs/stories/STORY-NNN.md`) + proveniência semântica de commits Git (ISO/IEC 14764).
- **[CASE](/pt-br/case.md)** — tokens W3C DTCG 2025.10 em OKLCH + verificação determinística de contraste WCAG 2.2 (`C13_ui_surface`).
