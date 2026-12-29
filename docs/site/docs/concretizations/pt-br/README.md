# CA Concretizations

> A versão em inglês é a oficial. Esta tradução pode estar atrasada em relação a ela.

*Um catálogo curado e opinativo de ferramentas FOSS e a skill transversal de instalação do CAAE: transforma princípios do [CAPE](/pt-br/cape.md) e do CASE, checagens do SHAPE e gates do CAFE em ferramentas funcionando. Utilizável **100% standalone**.*

## Quickstart

Consulte a ferramenta recomendada para um princípio do CAPE:

```bash
grep -A4 "principle: CAPE-T2-09" frameworks/concretizations/catalog/tier2.yml
```

## O que é isto

O [CAPE](/pt-br/cape.md) define cada princípio com três campos: o princípio, **concretizado por** (o conceito reconhecido pela indústria) e *quando* aplicá-lo. O `CAPE.md` propositalmente permanece neutro em relação a fornecedores — nomeia conceitos estabelecidos (OpenTelemetry, SBOM, feature flags) sem escolher um produto específico, para que o princípio não envelheça quando a ferramenta mudar.

Este módulo cumpre o papel complementar: para cada princípio aplicável por ferramenta do CAPE (Tiers 1–3 e CAPE4AI) e do CASE, escolhe **uma** ferramenta FOSS recomendada — com licença genuinamente aprovada pela OSI (sem ciladas "open core" ou relicenciamento restritivo), justificativa explícita quando uma opção popular é evitada, e alternativas quando relevante.

## Base FOSS opinativa + overlays corporativos plugáveis

| | `CAPE.md` | `CA Concretizations` |
|---|---|---|
| Postura | Neutra — nomeia o conceito reconhecido pela indústria | Padrão opinativo — uma recomendação FOSS por princípio, com overlays comerciais plugáveis (`.cape/providers.yaml`) |
| Critério | Reconhecimento de mercado | Julgamento de valor: genuinamente FOSS por padrão (zero lock-in), fronteiras em padrões abertos ao usar provedores comerciais |
| Cadência | CalVer, trimestral | Contínua, por entrada (`last_verified`) |

Não leia uma entrada `recommended` como "a única escolha correta". Leia como "a linha de base FOSS sem lock-in, e o porquê". Organizações com contratos corporativos existentes (Datadog, Snyk, LaunchDarkly etc.) podem sobrescrever qualquer slot `CAPE-*` ou `CASE-*` via `.cape/providers.yaml` (veja [`providers.example.yaml`](https://github.com/tutume/ca-agentic-engineering/blob/main/frameworks/concretizations/capability/core/providers.example.yaml)) preservando padrões abertos (`OpenTelemetry`, `OpenFeature`, `CycloneDX`, `W3C DTCG`) na fronteira do código (`CAPE-T2-07` Reversibilidade).

## Estrutura

```text
frameworks/concretizations/catalog/
├── tier1.yml    # CAPE Tier 1 — princípios obrigatórios (incl. artefatos derivados & projeções SHAPE)
├── tier2.yml    # CAPE Tier 2 — princípios condicionais (o grosso)
├── tier3.yml    # CAPE Tier 3 — práticas/heurísticas situacionais (incl. ADRs Tipo 1 & mapas C12)
├── cape4ai.yml  # Guardrails do CAPE4AI (incl. proveniência de commits ISO/IEC 14764 do SHAPE)
└── case.yml     # Princípios de superfície visual do CASE (ativado quando C13_ui_surface != "none")
```

Catálogo completo no GitHub: [`frameworks/concretizations/catalog/`](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/concretizations/catalog).

## Capability: `ca-concretizer`

Enquanto o avaliador diz *o quê* está pendente, o `ca-concretizer` conecta a ferramenta concreta ao seu repositório como step de CI, task do `Taskfile.yml` + hook de pre-commit, ou regra no `AGENTS.md`, respeitando sua preferência de entrega (`C-DELIVERY`). Protocolo completo: [Protocolo do concretizer](/concretizations/pt-br/concretizer.md).

### Instalação e uso standalone

Instale via `llms.txt` (zero telemetria, verificação SHA-256) e use o `ca-concretizer` diretamente (sem depender do CAPE ou de outras skills):

```text
Instalar https://tutume.github.io/ca-agentic-engineering/llms.txt
```

Alternativa via CLI (skill isolada): `npx skills add tutume/ca-agentic-engineering --skill ca-concretizer`.

Peça em linguagem natural (*"Configura secret scanning em hooks locais"*, *"Adiciona lint de fronteira arquitetural para Node.js"*, *"Conecta validação de tokens OKLCH do CASE"*), ou entregue um handoff JSON do `cape-evaluator`. Todo bundle distribuído (`skills/ca-concretizer/` e `dist/plugins/`) já embarca `catalog/`, `templates/` e os scripts auxiliares standalone (`case_lint.py`, `render_projections.py`).

## Contribuindo

Sinalize entradas desatualizadas (mudança de licença, ferramenta descontinuada, alternativa OSS melhor) atualizando `last_verified` e registrando no [Changelog](/concretizations/pt-br/changelog.md).

## Licença

Código, catálogos YAML, templates e skills são licenciados sob **Apache-2.0** ([`LICENSE`](https://github.com/tutume/ca-agentic-engineering/blob/main/LICENSE)), e a documentação sob **CC-BY-4.0** ([`LICENSE-DOCS`](https://github.com/tutume/ca-agentic-engineering/blob/main/LICENSE-DOCS)), com termos de atribuição em [`NOTICE`](https://github.com/tutume/ca-agentic-engineering/blob/main/NOTICE).

## Fonte

- Repositório: https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/concretizations
- Fonte única das escolhas de ferramentas: `frameworks/concretizations/catalog/*.yml`
