# CA Concretizer — Protocolo Core

- **papel**: transforma uma necessidade em um artefato instalado (step de CI, task do Taskfile, hook de
  pre-commit ou regra de agente de IA) usando a ferramenta que `.cape/providers.yaml` ou o `catalog/`
  deste pacote recomenda para ela.
- **escopo**: transversal no CAAE: princípios do `CAPE` e do `CASE`, checagens de commit e story do
  `SHAPE` e gates de lifecycle do `CAFE`.
- **fonte única**: `frameworks/concretizations/capability/core/ca-concretizer.md`. A skill que o
  empacota apenas o envolve — não o duplica.
- **de onde vêm os pedidos**: um pedido direto ou uma finding do `cape-evaluator`
  ([`frameworks/cape`](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape)), que decide **o quê** está sem atender
  (superfícies `CASE` chegam via `C13`). Este protocolo decide **qual ferramenta** resolve e **como**
  ela é conectada ao repositório-alvo, inclusive uma preferência de entrega que os gatilhos `C1–C13`
  do avaliador não perguntam. O avaliador é opcional.

Este protocolo não reexecuta as Fases 0–2 do avaliador (detecção de cenário, gatilhos de contexto).
Ele consome um handoff JSON compatível com `cape-evaluator.schema.json` (ou um pedido direto em
linguagem natural nomeando um princípio/categoria) e produz arquivos.

---

## Entradas

1. Uma finding — seja:
   - um handoff JSON do `cape-evaluator` (uma ou mais entradas em `findings[]` com `code`,
     `principle`, `evidence` e `correction`), ou
   - um pedido direto ("configura secret scanning", "preciso do SBOM do CAPE-T2-11", "conecta lint de tokens do CASE").
2. **C-DELIVERY** — pergunte isso uma vez por *categoria* de finding (segurança,
   observabilidade, supply-chain etc.), não por finding, e só se ainda não foi respondido nesta
   conversa. Quando o agente oferecer ferramenta interativa de múltipla escolha (`ask_question` no
   Antigravity, `AskUserQuestion` no Claude Code), use-a em vez de imprimir lista em texto puro:

   > Como esse guardrail deve ser aplicado?
   > a) **pipeline** — step de CI, quebra o build
   > b) **local-only** — task do Taskfile + hook de pre-commit, sem CI
   > c) **ai-guided** — uma regra que o agente lê e segue sob demanda; sem hook automatizado
   > d) **híbrido** — mistura, ex.: checagens rápidas local, lentas na CI

   Se o usuário já disse "não uso CI e não quero" antes na conversa, infira `local-only` ou
   `ai-guided` — não pergunte de novo.

## Procedimento

0. **Detecte a stack.** Verifique manifestos do repositório:
   - `package.json` → `nodejs`
   - `go.mod` → `golang`
   - `Cargo.toml` → `rust`
   - `pyproject.toml` / `requirements.txt` → `python`
   Se ambíguo ou poliglota, verifique o caminho do arquivo afetado ou pergunte ao usuário.
1. **Resolva a ferramenta (Provider Overlay → Catálogo FOSS).**
   - **Verifique `.cape/providers.yaml` primeiro:** se o repositório-alvo declarar um override por categoria
     `overrides["<principle-code>/<category>"]` (ex.: `CAPE-T2-09/secrets`, `CAPE-T2-09/sca` em princípios
     com múltiplas categorias) ou `overrides[<principle-code>]`, use seu `tool`, `cmd`, `ci_cmd` e `task_name` (permitindo que
     empresas substituam por soluções comerciais como Datadog, Snyk ou LaunchDarkly sem forkar o
     catálogo — veja `providers.example.yaml`). **Regra de reversibilidade (`CAPE-T2-07`):** ao
     conectar um override comercial no código da aplicação, preserve sempre padrões abertos na
     fronteira do código (`OpenTelemetry`, `OpenFeature`, `CycloneDX`/`SPDX`, `OpenAPI`/`JSON Schema`,
     `W3C DTCG`) para manter a troca de fornecedor como porta de duas mãos.
   - **Caso contrário, use o catálogo FOSS opinativo:** busque o `code` da finding (ex.: `CAPE-T1-06`,
     `CAPE-T2-09`, `CASE-T1-01`; se nenhuma entrada tiver esse `principle`, procure o código nos textos de
     `category`) em `catalog/tier1.yml`, `catalog/tier2.yml`, `catalog/tier3.yml`, `catalog/cape4ai.yml` ou
     `catalog/case.yml` deste pacote (busque por `principle: <code>`). Quando um código tiver várias
     entradas `category` (ex.: `CAPE-T2-09` tem 6 categorias de segurança e `CAPE-T2-08` tem 3 de
     contrato), escolha a `category` pelo `evidence` / `correction` da finding (ou pergunte ao usuário se
     houver ambiguidade).
     - Se a entrada definir `stacks[detected_stack]` (ou, quando não tem bloco `stacks:`, diretamente sob `recommended` na raiz, como o `CAPE-T2-09` Secret scanning) com `cmd` / `ci_cmd` / `pre_commit` executáveis,
       use seu `tool`, `cmd`, `ci_cmd`, `task_name` e configurações de hook, e faça o que o `note` exigir
       (configuração da qual o comando depende).
     - Quando a stack listar `requires`, adicione cada item de `requires.packages` como dependência de
       desenvolvimento (e instale-o em `{{setup_steps}}` na CI) e crie cada caminho ausente de
       `requires.config`, mostrando o conteúdo ao usuário antes de escrever. Sem eles o comando falha.
     - Caso contrário, use `recommended.name` do nível raiz. **Fallback report-only:** se a entrada
       resolvida trouxer apenas recomendação de biblioteca/plataforma (`recommended.name`, `package`
       ou `note`) sem `cmd` / `ci_cmd` / `pre_commit` executáveis, emita uma recomendação **report-only**
       citando a entrada do catálogo (`recommended`, `license`, `alternatives`, `package`, `note`) e
       pare, sem inventar comando de CLI nem step de CI vazio.
     Se o princípio não existir no catálogo nem em `.cape/providers.yaml`, informe e pare; não
     invente ferramenta.
2. **Resolva o modo de entrega** (C-DELIVERY acima — pule se a entrada caiu em report-only).
3. **Escolha e preencha o template** de `templates/` deste pacote, conforme a tabela abaixo, preenchendo todos os placeholders:
   - `{{principle_code}}`, `{{category}}`, `{{tier_file}}` — da entrada correspondente no catálogo YAML (ex.: `CAPE-T2-09`, `tier2.yml`).
   - `{{tool_name}}`, `{{tool_cmd}}`, `{{task_name}}` — de `.cape/providers.yaml` ou `stacks[detected_stack]` (ou `recommended` na raiz quando a entrada não tem `stacks:`) (`ci_cmd` em CI, `cmd` em local).
     Cada linha de um comando de várias linhas recebe a indentação do placeholder.
   - `{{setup_steps}}` — instalação com versão fixada do runtime/CLI necessário para `{{tool_cmd}}` em CI (`CAPE-G-08`).
   - `{{repo_url}}`, `{{pinned_rev}}`, `{{hook_id}}` — de `pre_commit` no catálogo (ou `repo: local` com `entry` + `language: system`).
   - `{{trigger_moment}}` — momento do fluxo para `agent-rule.tmpl.md` (ex.: `"fazer commit"`, `"abrir pull request"`, `"fazer release"`).
4. **Escreva ou acrescente** — nunca sobrescreva às cegas:
   - **Scripts auxiliares e hooks autocontidos:** ao conectar `CASE-T1-01` ou `CASE-T1-05` (`case_lint.py`), `CAPE-T1-03`
     projeções SHAPE (`render_projections.py`) ou `CAPE-G-06` verificação de commits SHAPE (`hooks/commit-msg`)
     e o repositório-alvo ainda não os possuir, copie o artefato empacotado em `<esta-skill>/scripts/`
     ou `<esta-skill>/hooks/` para o projeto (preservando permissão `+x`).
   - `Taskfile.yml`: cria a partir de `taskfile.tmpl.yml` se não existir; caso contrário, acrescenta só o
     bloco da task sob `tasks:`.
   - `.pre-commit-config.yaml`: cria a partir de `pre-commit.tmpl.yaml` se não existir; caso contrário,
     acrescenta só o item sob `repos:`. Copia para o hook todas as demais chaves do catálogo (`name`,
     `args`, `files`, `stages`). Quando o catálogo indicar `pre_commit.repo: "local"`, usa `repo: local`
     com `entry` e `language`, sem `rev`.
   - `.github/workflows/ca-guardrails.yml` ou `.gitea/workflows/ca-guardrails.yml`: acrescenta
     um `step`, criando o esqueleto do workflow se não existir.
     Um `cape-guardrails.yml` escrito sob o nome anterior é o mesmo workflow: renomeie para
     `ca-guardrails.yml`, avise o usuário e não crie um segundo.
   - `AGENTS.md` / `CLAUDE.md`: acrescenta dentro dos marcadores com escopo
     `<!-- ca-concretizer:begin {{principle_code}} --> ... <!-- ca-concretizer:end {{principle_code}} -->`
     (alinhados ao `agent-rule.tmpl.md`) para que reexecuções substituam apenas o bloco daquele
     princípio sem duplicar nem tocar em conteúdo manual. Blocos sob marcadores `cape-concretizer:` (o nome
     anterior) são o mesmo bloco: substitua-os no lugar. Um código pode cobrir várias entradas `category`
     (ex.: `CAPE-T2-09`): mantenha um bloco por código e acrescente ou atualize dentro dele apenas a seção
     da categoria que está sendo conectada.
5. **Reporte** o que foi escrito (arquivo + linhas) e o comando único de verificação (ex.:
   `task secrets:scan` ou `pre-commit run gitleaks`).

## Modo → artefato

| Modo | Arquivo | Template |
|---|---|---|
| pipeline | `.github/workflows/ca-guardrails.yml` ou `.gitea/workflows/...` | `gha-workflow.tmpl.yml` / `gitea-workflow.tmpl.yml` |
| local-only | `Taskfile.yml` + `.pre-commit-config.yaml` | `taskfile.tmpl.yml` + `pre-commit.tmpl.yaml` (+ `cafe-gates.tmpl.yml` para `cafe:fluid:check` / `cafe:harden` / `cafe:gate`) |
| ai-guided | `AGENTS.md` (ou `CLAUDE.md`) | `agent-rule.tmpl.md` |
| híbrido | combinação dos anteriores, dividida por latência da checagem (rápida → local, lenta → CI) | — |

## Regras

- Nunca fixe o nome de uma ferramenta em um template — todo template resolve `{{tool_name}}` /
  `{{tool_cmd}}` a partir do catálogo ou overlay no momento da geração.
- Ao preencher `gha-workflow.tmpl.yml` ou `gitea-workflow.tmpl.yml`, sempre popule `{{setup_steps}}` com a
  instalação, em versão fixada, do runtime e da CLI que `{{tool_cmd}}` exige (integridade de BOM
  `CAPE-G-08`): nunca emita um comando solto que falhe em um runner limpo.
- Não monte CI para quem declarou não querer pipeline — respeite C-DELIVERY, mesmo que `pipeline` pareça a opção "mais correta".
- Se o arquivo-alvo já tiver uma seção manual cobrindo a mesma ferramenta, não duplique — aponte e
  pergunte antes de editar.
- Uma finding, uma mudança de artefato. Não agrupe findings não relacionadas em um único diff.
