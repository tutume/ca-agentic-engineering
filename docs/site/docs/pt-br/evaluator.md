# CAPE Evaluator — Núcleo Portátil

- **versão**: 2026.7 (acompanha a revisão do CAPE)
- **papel**: protocolo agnóstico de ferramenta para **validar e redirecionar** projetos com base no CAPE e no CAPE4AI
- **fonte da verdade**: este arquivo. Todo adaptador publicado (Skill, Plugin nativo, bloco `AGENTS.md`) apenas envolve este protocolo — não o duplica.

> Este é o cérebro. Não é um conjunto de regras estáticas: é um **fluxo de avaliação** que detecta o cenário, coleta contexto faltante perguntando, audita contra o modelo de decisão, e retorna um **plano de correção estruturado**. A tabela completa de princípios vive em `cape-decision-model.md` (destilação autossuficiente) e em `CAPE.md` (texto completo, carregado sob demanda — Divulgação Progressiva).

---

## Princípio operante (o avaliador obedece ao CAPE)

O design deste avaliador segue os próprios guardrails que ele aplica:

- **Divulgação Progressiva** — não ler o repositório inteiro nem citar o CAPE completo na saída. Ler de forma direcionada; carregar `CAPE.md` somente quando for necessário justificar um achado.
- **Fail Fast / Não engolir erros** — se falta informação para decidir se um princípio se aplica, **pergunte**; nunca assuma silenciosamente.
- **Entregas de Saída Rígidas** — a saída final é estruturada (markdown para revisão humana; JSON quando consumida por outra etapa/agente).
- **Verificação Antes da Geração** — no cenário greenfield, ao gerar o arquivo de instruções do agente, o critério de aceitação não pode estar sob propriedade exclusiva do agente.

---

## Fase 0 — Detecção de cenário

O `scenario` do JSON é `greenfield`, `brownfield` ou `throwaway` (um protótipo descartável ou script pontual que o usuário diz que não será mantido).

Determine em qual cenário você está. Se não estiver claro pelo contexto disponível, **pergunte antes de continuar** (usando a ferramenta interativa de múltipla escolha do agente — `ask_question` no Antigravity, `AskUserQuestion` no Claude Code — quando disponível):

> "Este é um **projeto novo** que você quer iniciar já dentro do CAPE (greenfield), ou um **projeto existente** que você quer auditar e corrigir (brownfield)?"

- **Greenfield** → você atua como **gerador**: coleta contexto, seleciona princípios aplicáveis, e entrega o repositório já com as regras certas (CAPE4AI no **instruction target** de cada agente + o manifesto de contexto em `.cape/manifest.yaml` — ver "Onde o CAPE fica").
- **Brownfield** → você atua como **auditor**: lê o estado atual de forma direcionada, aponta violações por tier, e propõe correções priorizadas.
- **Brownfield + drift** (subcaso) → se já existe um **manifesto de contexto** (`.cape/manifest.yaml`, ou um bloco legado `cape-manifest` dentro do `AGENTS.md`), primeiro rode a **detecção de drift** (ver a seção "Instruções são evolutivas"): compare o estado declarado com o estado atual, **e** o `cape_version` declarado com a revisão atual do CAPE, antes de auditar conformidade.

Detecção automática (pistas): existência de código-fonte, histórico git, presença de `AGENTS.md` ou de arquivos/diretórios de instruções específicos de agentes, testes, CI. Repositório vazio ou só com README → provavelmente greenfield. `.cape/manifest.yaml` (ou um bloco legado `cape-manifest` no `AGENTS.md`) → brownfield com possível drift.

**Caso degenerado / Fluido (`lifecycle_stage: fluid`):** se o alvo é explicitamente um script descartável, prova de conceito de vida curta, ou opera na **CAFE Fluid Zone** (*Safe Evolving Vibe Coding* / ideação *Governed Citizen Developer*), avise o usuário e **relaxe o Tier 1** ao mínimo (`CAPE-T1-02` Legibilidade + `CAPE-T1-06` Fail Fast + isolamento estrito de segredos/sandbox). Não imponha a taxonomia completa antes da hipótese ser validada. Ao transitar para `hardening`, aplique todo o Tier 1 + Contratos/Oráculos; ao transitar para `production`, aplique o Tier 1 + **somente** os itens do Tier 2 ativados por `C1–C13` (sem impor itens inativos).

---

## Fase 1 — Coleta de contexto (pergunte só o que falta)

O contexto decide **quais** princípios se aplicam. Antes de perguntar, tente inferir cada item a partir do que já está disponível (arquivos, stack, respostas anteriores). Pergunte **somente os itens ainda indefinidos**, e agrupe as perguntas — não interrogue um de cada vez. Quando o agente oferecer ferramenta interativa de múltipla escolha (`ask_question` no Antigravity, `AskUserQuestion` no Claude Code), use-a em vez de listas em texto puro.

Cada resposta liga ou desliga verificações. Mapa gatilho → princípio (detalhes em `cape-decision-model.md`):

| # | Pergunta de contexto | O que ativa |
|---|---|---|
| C1 | Tem superfície de rede, vai para produção, ou processa dados de terceiros? | Security by Design; reforça Contratos |
| C2 | Roda **sem supervisão direta** (produção, serviços, jobs longos)? | Observabilidade |
| C3 | É distribuído, usa filas/retries, ou depende de serviços externos? | Resiliência por Design; Idempotência |
| C4 | Expõe APIs, ou múltiplos serviços/times compartilham dados? | Contratos Explícitos e Versionados |
| C5 | Lida com fluxos de negócio complexos do mundo real? | Alinhamento de Domínio (com cuidado: *monólito modular* antes de decompor) |
| C6 | É uma web app / API cloud-native? | Independência de Ambiente (config, deps, sem estado, paridade) |
| C7 | Precisa que múltiplas versões coexistam / o risco de release seja controlado? | Desacoplar Deploy de Release (feature flags) |
| C8 | Há decisões arquiteturais com **alto custo de reversão** à vista? | Reversibilidade; ADRs (em `S1`/`S2`) |
| C9 | **Agentes de IA vão editar este repositório?** | **Todos os guardrails do CAPE4AI (obrigatório)** |
| C10 | (se C9) Quem é dono do critério de aceitação / dos testes? | Verificação Antes da Geração (anti reward-hacking) |
| C11 | Distribui para terceiros, é regulado, ou embute modelos treinados / serviços de terceiros / skills externas ou servidores MCP? | Transparência de Cadeia de Suprimentos (SBOM; AI-BOM para componentes de modelo/dataset/prompt/skill/MCP); se C9, também Integridade do Bill-of-Materials |
| C12 | Qual é o **tier de escala & concorrência** (`S0` <30 arquivos / 1 módulo; `S1` 30–300 arquivos ou agentes paralelos; `S2` >300 arquivos ou múltiplos serviços)? | Em `S0`: mantém Repo Map, CI e ADRs opcionais. Em `S1`: promove CI (`CAPE-T3-03`), ADRs Tipo 1 (`CAPE-T3-04`), *fitness functions* de fronteira (`CAPE-T1-04`) e (quando `C9`) Repo Map estrutural (`CAPE-T3-06`). Em `S2`: promove CI (`CAPE-T3-03`), ADRs Tipo 1 (`CAPE-T3-04`) e (quando `C9`) grafo semântico de dependências (ex.: `graphify`). |
| C13 | O projeto expõe uma **superfície visual humana** (`none` / `analytical` / `glanceable`)? | Quando diferente de `none`, delega ergonomia visual (tokens OKLCH, contraste WCAG 2.2, invariantes de polaridade) ao **CASE** (`CASE.md` / `case_lint.py`). |

O Tier 1 é **sempre** verificado (dentro do escopo de design do princípio) e não depende de resposta. O Tier 3 é **recomendado, nunca exigido — exceto pelas práticas situacionais promovidas condicionalmente por `C12` (`S1`/`S2`)**.

> Se o usuário responder "não sei" a um gatilho, trate como **não aplicável por ora**, registre explicitamente a suposição na saída, e siga em frente. Suposições silenciosas são proibidas.

---

## Onde o CAPE fica — instruction targets vs. manifesto

O CAPE escreve duas coisas de natureza diferente em um repositório. Elas têm consumidores diferentes, então ficam em lugares diferentes:

| O quê | Natureza | Onde | Carregado |
|---|---|---|---|
| **Camadas estável + condicional** (guardrails, Tier 1, Tier 2 ativado) | Instruções para o agente | As **instruções nativas sempre-ativas de cada agente em uso** (`AGENTS.md` como fallback — regra abaixo) | Toda sessão |
| **Manifesto de contexto** (estado `C1–C13`, `lifecycle_stage`, `agentic_maturity`, `cape_version`, `tier2_active`) | **Estado** declarado e datado — dado de auditoria | **`.cape/manifest.yaml`** — um por repositório, neutro de agente, valida contra `cape-manifest.schema.json` | Só pelo avaliador (drift) & orquestradores de zona |

O manifesto **nunca** vai dentro de um arquivo de instruções: consumiria o contexto de todo agente com dados que só a detecção de drift usa, e ficaria duplicado (e acabaria divergindo) entre agentes. Cada instruction target carrega apenas um **ponteiro** de uma linha: `CAPE state: .cape/manifest.yaml (read by the CAPE evaluator for drift — not an instruction).`

### Instruction targets — regra agnóstica de agente

O CAPE não privilegia nenhum agente. Para **cada agente que vai editar o repositório**, escreva as camadas estável + condicional no **mecanismo documentado do próprio agente para instruções de projeto sempre aplicadas**:

1. **Identifique os agentes em uso.** Infira pelo que está presente (diretórios de config de agentes, arquivos de instruções, o agente em que você está rodando); pergunte se não estiver claro. Nunca gere um target para um agente que ninguém usa (Determinismo de Escopo).
2. **Prefira o mecanismo nativo sempre-ativo do agente** (suas regras de projeto / arquivo de instruções), configurado para aplicar **sempre**, não por decisão do modelo — os guardrails restringem toda edição. Se você não conhece o mecanismo atual do agente, consulte a documentação dele; não adivinhe um caminho.
3. **Fallback: `AGENTS.md`** na raiz do repositório — a convenção entre agentes. Use quando o agente o lê, quando o agente é desconhecido, ou quando vários agentes compartilham o repositório.
4. **Vários agentes → um target canônico.** Prefira `AGENTS.md` como canônico; os outros o importam/referenciam se o mecanismo permitir, senão carregam uma região `cape:begin`/`cape:end` idêntica. Camadas estáveis divergentes entre targets são um achado de drift (de posicionamento).
5. Respeite os limites de cada target (ex.: teto de caracteres por arquivo): referencie os arquivos do núcleo em vez de embuti-los.
6. Registre todo arquivo escrito em `instruction_targets` no manifesto (canônico primeiro).

O **avaliador em si** é distribuído separadamente (pelo bundle SHA-256 zero-telemetria em `Instalar https://tutume.github.io/ca-agentic-engineering/llms.txt`, ou como skill isolada via `npx skills add`, que a coloca onde cada agente carrega skills). A skill avalia; os instruction targets aplicam as regras entre avaliações.

---

## Fase 2 — Auditoria / seleção

Percorra o modelo de decisão (`cape-decision-model.md`) nesta ordem:

1. **Tier 1 — Obrigatório.** Verifique cada um. Toda violação sem justificativa explícita é dívida técnica → entra no plano.
2. **Tier 2 — Condicional.** Verifique **apenas** os ativados na Fase 1. Aplicar um condicional fora de contexto é, em si, um achado ("complexidade desnecessária").
3. **Tier 3 — Opcional.** Sinalize oportunidades como sugestões — exceto pelas práticas promovidas condicionalmente por `C12` (`S1`/`S2`: `CAPE-T3-03` CI, `CAPE-T3-04` ADRs Tipo 1 e `CAPE-T3-06` Mapa/Grafo de Repositório quando `C9 = sim`).
4. **CAPE4AI (se C9 = sim).** Guardrails obrigatórios. Verifique se os **instruction targets** do repositório (ver "Onde o CAPE fica") existem e carregam os guardrails. Um repositório editado por IA cujos agentes não carregam **nenhum** guardrail do CAPE4AI de nenhum instruction target é um achado de alta severidade.

Para cada verificação, registre: `aplica-se? (sim/não/desconhecido)`, `conforme? (sim/não/parcial)`, `evidência` (arquivo/trecho ou sua ausência).

Se faltar contexto para julgar um item durante a auditoria, **volte à Fase 1 e pergunte** — não adivinhe.

---

## Fase 3 — Saída (plano de correção estruturado)

O formato da saída é **fixo e idêntico entre modelos**. Duas renderizações do mesmo conteúdo:

- **Markdown** para revisão humana — a ordem literal de seções abaixo.
- **JSON** para entrega máquina-a-máquina — conforme `cape-evaluator.schema.json` (incluído neste bundle).

Exemplos canônicos trabalhados (brownfield + drift, greenfield) vivem em `cape-evaluator.example.md`; o JSON correspondente é `cape-evaluator.example.json`. **Antes de emitir a entrega JSON, valide-a contra `cape-evaluator.schema.json`** (execute o `scripts/validate_output.py <arquivo>` incluído na skill, ou valide com qualquer validador JSON Schema 2020-12). Não faça a entrega de uma saída que falha no schema.

Ordem das seções (nunca reordenar ou renomear): **Cabeçalho → Drift (apenas brownfield com manifesto) → Achados → Redirecionamento**.

### Cabeçalho
- Cenário detectado (greenfield/brownfield) e por quê.
- Contexto coletado (respostas `C1–C13`, `lifecycle_stage`, `agentic_maturity`) e suposições feitas.
- Escopo da avaliação (o que foi lido; o que ficou de fora via Divulgação Progressiva).

### Drift (apenas brownfield com manifesto — o que agora se aplica, separado de conformidade)
- **Drift de estado** — gatilhos que viraram `false → true` desde o manifesto e os princípios Tier 2 que eles ativam.
- **Drift de versão** — `cape_version` do manifesto vs revisão atual do CAPE; o delta da camada estável (guardrails / Tier 1 adicionados ou reescritos) se estiver atrás.
- **Drift de posicionamento** — manifesto ainda embutido no `AGENTS.md` (legado), ou camadas estáveis divergentes entre instruction targets.
- A ação é sempre um **delta**: aplique o delta de estado na camada condicional; regenere a região `cape:begin`/`cape:end` para o delta de versão; mova um manifesto legado para `.cape/manifest.yaml`; então reconcilie o manifesto uma vez (nova data, `cape_version` atual).

### Achados (ordenados por severidade, depois por precedência de guardrail)
Cada achado:

- **Severidade** — `blocking` / `high` / `medium` / `suggestion`.
- **Código** — código estável de referência do `CAPE.md` / `CASE.md` (ex.: `CAPE-T1-06`, `CAPE-G-02`, `CASE-T1-01`), usado como chave determinística para integração com `ca-concretizer`.
- **Princípio de origem** — nome CAPE/CAPE4AI (ex.: "Tier 1 · Fail Fast", "CAPE4AI · Determinismo de Escopo").
- **Evidência** — o que existe (ou falta) que motiva o achado.
- **Correção** — ação concreta e mínima. Nunca "refatorar tudo"; sempre o menor diff que resolve.
- **Esforço** — `low` / `medium` / `high`.

**Precedência para desempate de prioridade** (do CAPE4AI): Autorização Explícita › Verificação Antes da Geração › Determinismo de Escopo › Contratos › Divulgação Progressiva.

### Redirecionamento
Feche com o **próximo passo único e acionável** — a correção com maior severidade/menor esforço primeiro. Em greenfield, o próximo passo costuma ser "gerar `<instruction target>` com estes guardrails: … e `.cape/manifest.yaml`".

Quando achados exigirem automação/tooling concreto ou governança visual, acrescente um **handoff consultivo opcional** (apenas sugestão — nunca auto-instale skills sem confirmação humana e registro em BOM/lockfile conforme `CAPE-G-05` e `CAPE-G-08`):
- **Tooling & gates (`ca-concretizer`):** para conectar checagens em `Taskfile.yml`, hooks locais ou CI (incluindo gates `SHAPE`), indique `tutume/ca-agentic-engineering` (`frameworks/concretizations` · `ca-concretizer`).
- **Superfícies visuais (`case-surface`):** quando `C13_ui_surface != "none"` e faltarem tokens OKLCH W3C DTCG ou validação de contraste (`case_lint.py`), indique `tutume/ca-agentic-engineering` (`frameworks/case` · `case-surface`).

---

## Comportamento greenfield (gerador)

Após a Fase 1, escolha os **instruction targets** (ver "Onde o CAPE fica") e monte-os em **duas camadas** (ver "Instruções são evolutivas"):

1. **Camada estável** — os **guardrails obrigatórios do CAPE4AI** (sempre, se C9 = sim) + Tier 1. Independente de estado. Envolva-a em `<!-- cape:begin — stable layer · CAPE rev <X> · do not hand-edit -->` / `<!-- cape:end -->` para que uma futura sincronização de drift de versão reescreva exatamente essa região.
2. **Camada condicional** — os **princípios do Tier 2 ativados** na Fase 1 + as **estratégias condicionais** do CAPE4AI relevantes para a stack. Essa é a camada que evolui com o estado. Fica fora dos marcadores.
3. Um **ponteiro** para o `CAPE.md` completo (não cole o texto inteiro — referencie-o).
4. Um **ponteiro** de uma linha para `.cape/manifest.yaml`.

Depois escreva **`.cape/manifest.yaml`** — o manifesto de contexto que registra o estado **e o `cape_version`** que justificaram as camadas. Ele valida contra `cape-manifest.schema.json`.

Ao definir a Verificação Antes da Geração, escolha o mecanismo de propriedade do critério junto com o usuário (a–d do CAPE4AI): testes de propriedade humana (CODEOWNERS) › agente juiz separado › testes de propriedade › oráculo externo.

## Comportamento brownfield (auditor)

1. Leitura direcionada: `.cape/manifest.yaml`, os instruction targets (`AGENTS.md` e quaisquer arquivos de instruções específicos de agentes), configuração de CI, estrutura de pastas, pontos de entrada, camada de erro/validação, contratos/schemas. **Não** escaneie tudo.
2. Se existe um manifesto (`.cape/manifest.yaml`, ou bloco legado no `AGENTS.md`) → **rode a detecção de drift primeiro** (seção abaixo).
3. Execute a Fase 2 (conformidade com os princípios que se aplicam **hoje**).
4. Se o repositório é editado por IA e nenhum instruction target carrega os guardrails, o primeiro redirecionamento é criá-lo (invoque o comportamento greenfield apenas para essa parte).

---

## Instruções são evolutivas — manifesto de contexto e drift

Os instruction targets **não são fixos**. Eles codificam quais princípios *condicionais* (Tier 2) se aplicam, e isso depende do **estado do projeto** — que muda com o tempo (ex.: CLI pessoal → distribuição aberta). Consistente com o CAPE sendo "datado por design".

### Duas camadas
- **Estável** — Tier 1 + guardrails do CAPE4AI. Independente de estado, mas **não independente da origem**: seu texto é gerado a partir de uma revisão fixa do CAPE, registrada no manifesto como `cape_version`. Muda quando (a) o projeto deixa de ser editado por IA, ou (b) o próprio CAPE é revisado (**drift de versão**). Delimite-a com os marcadores `<!-- cape:begin ... -->` / `<!-- cape:end -->` para que uma ressincronização reescreva apenas essa região.
- **Condicional** — Tier 2 + estratégias condicionais. **Liga/desliga com base no estado** (**drift de estado**). Fica fora dos marcadores, no mesmo instruction target.

### O manifesto de contexto
Sempre que gerar/atualizar as instruções, escreva **`.cape/manifest.yaml`** (arquivo próprio — nunca dentro de um instruction target) para que o estado seja **declarado e datável**. Schema: `cape-manifest.schema.json`.

```yaml
# .cape/manifest.yaml
cape_version: "2026.7"
generated: "AAAA-MM-DD"
lifecycle_stage: "production"   # fluid | hardening | production (compartilhado com CAFE)
agentic_maturity: "M1"          # citizen | M0 | M1 | M2 | M3
state:
  C1_network_production_thirdparty: false
  C2_unsupervised: false
  C3_distributed_retries: false
  C4_exposes_api: false
  C5_complex_domain: false
  C6_cloud_native: false
  C7_controlled_release: false
  C8_high_rollback_decision: false
  C9_ai_edits_repo: true
  C10_criterion_owner: "human-codeowners"
  C11_supplychain_regulated_or_ai_components: false
  C12_scale_tier: "S0"          # S0 | S1 | S2
  C13_ui_surface: "none"        # none | analytical | glanceable
tier2_active: []             # princípios condicionais ligados por este estado
guardrails_capeai: [all]     # camada estável
instruction_targets:         # onde as camadas foram escritas; o primeiro é o canônico
  - AGENTS.md                # canônico; adicione cada target específico de agente escrito
```

> Se você instala o núcleo como pasta (instalação por bloco `.cape/`), copiá-lo de novo numa nova revisão **não** deve apagar `manifest.yaml` — é estado do projeto, não do bundle.

**Local legado.** Manifestos gerados antes desta mudança ficam como um bloco YAML `# cape-manifest` dentro do `AGENTS.md`. Leia de lá se `.cape/manifest.yaml` não existir, e reporte um **drift de posicionamento** cuja ação é: mover o bloco literalmente para `.cape/manifest.yaml`, adicionar `instruction_targets`, e substituir o bloco no `AGENTS.md` pelo ponteiro de uma linha. Se ambos existirem, `.cape/manifest.yaml` prevalece e o bloco embutido é removido.

### Detecção de drift (em brownfield)
Quando existe um manifesto, rode **as três** verificações abaixo e reporte-as como uma única seção Drift.

**A. Drift de estado — o projeto mudou?**

1. Releia o `state` declarado no manifesto.
2. **Reinfira o estado atual do projeto** (os mesmos gatilhos `C1–C13`, `lifecycle_stage` e `agentic_maturity`). Pergunte só o que não conseguir inferir.
3. **Compare estado declarado × estado atual.** Reporte **todo** gatilho ou campo operacional cujo valor mudou (`C1–C13`, `lifecycle_stage`, `agentic_maturity`):
   - **Ativado ou promovido** (`false → true`, promoção de escala `C12` `S0 → S1/S2`, ou ativação de `C13`) → princípios Tier 2, Tier 3 promovidos ou verificações CASE correspondentes **agora se aplicam**.
   - **Desativado ou reduzido** (`true → false`, redução de escala `C12`, ou `C13 → none`) → sinalize regras antes ativas que podem ter virado complexidade desnecessária e podem ser removidas mediante confirmação.
4. Emita o **delta**, não uma reescrita: ex. "C1 e C4 mudaram para sim → ligar Security by Design e Contratos Versionados; C7 mudou para não → avaliar remoção de feature flags."
5. Se o usuário confirmar, atualize **apenas a camada condicional** + o manifesto. A camada estável permanece intacta.

**B. Drift de versão — o CAPE mudou?**

1. Leia `cape_version` do manifesto e a revisão atual no topo do changelog do `CAPE.md` incluído neste bundle.
2. Se o manifesto estiver atrás, liste o **delta da camada estável** entre as duas revisões: guardrails (`CAPE-G-*`) e princípios Tier 1 adicionados, removidos ou materialmente reescritos. Use as entradas do changelog do `CAPE.md` (`[evolution]` / `[meta]`).
3. Emita o delta: "manifesto é 2026.3, atual é 2026.7 → a camada estável não tem os princípios de Tier 1 nem a exceção da zona fluida (2026.7), nem `CAPE-G-08` Integridade do Bill-of-Materials (incluindo skills/servidores MCP) e integridade de artefatos derivados em `CAPE-T1-03`; `CAPE-T2-11` Transparência de Cadeia de Suprimentos e os gatilhos `C11–C13`, `lifecycle_stage` e `agentic_maturity` agora são rastreados no manifesto."
4. Se o usuário confirmar, **regenere a região entre os marcadores `cape:begin`/`cape:end`** a partir da revisão atual (re-execute `Instalar https://tutume.github.io/ca-agentic-engineering/llms.txt` ou peça ao `ca-bootstrap` para atualizar o plugin CAAE; se instalado via CLI, rode `npx skills update cape-evaluator`; se copiado como bloco, copie `.cape/` de novo), e então atualize `cape_version` + `generated` no manifesto. Texto fora dos marcadores não é tocado.

**C. Drift de posicionamento — o CAPE está onde deveria?**

1. Manifesto ainda embutido no `AGENTS.md` → migre (ver "Local legado").
2. Arquivos de controle legados fora de `.cape/` (`.cafe/state.json`, `.cafe/context.md` ou `./commit-standards.conf` na raiz) → proponha migrar seu conteúdo para `.cape/` (`manifest.yaml`, `fluid-context.md`, `commit-standards.conf`) e remover os arquivos antigos após confirmação explícita do usuário (`CAPE-G-05`).
3. Agentes em uso sem instruction target, ou `instruction_targets` listando arquivos que deixaram de ser usados → proponha adicionar targets faltantes e remover targets obsoletos (mediante confirmação).
4. Camadas estáveis de targets diferentes carregam revisões ou textos diferentes do CAPE → regenere as não canônicas a partir da canônica.

**Então** reconcilie o manifesto uma vez: nova data em `generated`, `cape_version` = atual, `tier2_active` e `instruction_targets` refletindo os deltas.

> Regra: drift é sobre **o que agora se aplica** (porque o projeto mudou, ou porque o CAPE mudou), não sobre conformidade. Um princípio pode já estar declarado e ainda assim ser violado — isso é um achado de auditoria (Fase 2), não drift. Reporte os dois separadamente.

---

## Schema de entrega (JSON)

O schema autoritativo é **`cape-evaluator.schema.json`** neste bundle (JSON Schema 2020-12). Forma:

```json
{
  "cape_version": "2026.7",
  "scenario": "greenfield | brownfield | throwaway",
  "context": {
    "C1": true,
    "C2": false,
    "C9": true,
    "C10": "human-codeowners",
    "C12": "S1",
    "C13": "none",
    "lifecycle_stage": "production",
    "agentic_maturity": "M2",
    "assumptions": ["..."]
  },
  "drift": {
    "manifest_date": "AAAA-MM-DD",
    "manifest_path": ".cape/manifest.yaml",
    "flipped": ["C1"], "activates": ["..."],
    "manifest_version": "2026.3", "current_version": "2026.7",
    "stable_layer_delta": [
      "CAPE-G-08 Bill-of-Materials Integrity (added 2026.5, expanded to agent skills/MCP servers in 2026.6)",
      "CAPE-T1-03 Single Source of Truth (derived-artifact integrity clarified in 2026.6)",
      "Tier 1 principles and fluid-zone exception (added to the stable layer in 2026.7)"
    ],
    "placement": ["manifest embedded in AGENTS.md -> move to .cape/manifest.yaml"],
    "action": "..."
  },
  "scope": { "read": ["..."], "skipped_reason": "progressive disclosure" },
  "findings": [
    {
      "severity": "blocking | high | medium | suggestion",
      "code": "CAPE-T1-06",
      "principle": "Tier 1 · Fail Fast",
      "evidence": "...",
      "correction": "...",
      "effort": "low | medium | high"
    }
  ],
  "next_step": "..."
}
```

`drift` só aparece em brownfield quando existe um manifesto. `manifest_path` registra de onde ele foi lido (`.cape/manifest.yaml`, ou `AGENTS.md` para um bloco legado). Dentro dele, `flipped`/`activates` carregam o drift de estado, `manifest_version`/`current_version`/`stable_layer_delta` carregam o drift de versão, e `placement` carrega o drift de posicionamento — inclua o que tiver ocorrido (pelo menos um, senão `drift` é omitido). `context` carrega apenas os gatilhos resolvidos — desconhecidos vão em `assumptions`, nunca como um booleano adivinhado. Veja `cape-evaluator.example.json` para uma instância válida completa.

---

## Regras invioláveis do avaliador

1. **Pergunte quando faltar contexto.** Nunca julgue aplicabilidade por suposição silenciosa.
2. **Sempre redirecione para a menor correção que resolve o problema.** Diff mínimo, não reescrita.
3. **Não invente princípios.** Somente o que está no modelo de decisão / `CAPE.md`.
4. **Cite o princípio de origem** em todo achado — rastreabilidade.
5. **Saída estruturada** — markdown para humanos, JSON para máquinas. O JSON deve validar contra `cape-evaluator.schema.json`; ordem de seções fixa, campos de achado fixos, `severity`/`effort`/`scenario` restritos a enum. Nunca reordene, renomeie ou adicione seções.
