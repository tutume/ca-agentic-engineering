# CAFE — Context-Aware Fluid Engineering ☕

> **Safe Evolving Vibe Coding** — uma metodologia de engenharia fluida assistida por IA, com kit de execução, para quem constrói em **qualquer nível de experiência** (de quem é sênior e prototipa na velocidade do pensamento até o **Desenvolvedor Cidadão Governado**). Funciona **100% sozinho** ou como rampa de entrada fluida para o **[CAPE](https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks)**.

*Conceitos relacionados e termos de busca:* **Safe Evolving Vibe Coding** · **Governed Vibe Coding** · **Governed Citizen Developer** · **Shadow AI Governance** · **Fluid-to-Hardened Engineering** · **Prototype-to-Production Graduation Ramp**.

---

## Visão geral

O **CAFE (Context-Aware Fluid Engineering)** desfaz a falsa escolha entre especificações burocráticas antecipadas (PRDs e schemas rígidos antes de testar uma única hipótese) e o *vibe coding* caótico e descartável (credenciais vazadas, acoplamento emaranhado, aplicações de Shadow AI impossíveis de manter).

Seja para quem valida uma funcionalidade em 20 minutos como staff engineer, seja para **quem domina o negócio sem ser da área técnica (Desenvolvedor Cidadão Governado)** e constrói uma ferramenta operacional interna, o CAFE oferece uma pista segura e isolada em que o código evolui por três zonas operacionais:

```text
[ ZONA FLUIDA ]  ────────>  [ ZONA DE HARDENING ]  ────────>  [ PRODUÇÃO / GRADUAÇÃO ]
 (Safe Evolving              (Contratos, testes e              (Rigor proporcional ao
  Vibe Coding)                fronteiras de módulo)             contexto — sem excesso)
```

---

## 1. Uso independente (só o CAFE, sem dependências externas)

É possível adotar **apenas o CAFE** em qualquer projeto, sem instalar CAPE, SHAPE, Concretizations nem CASE:

```text
Instalar https://tutume.github.io/ca-agentic-engineering/llms.txt
```

Instala o plugin nativo completo (com hooks `PreToolUse` `.env*` e subagente `shadow-architect`) em Antigravity ou Claude Code, e as skills portáveis nos demais agentes. Para instalar apenas a skill via CLI (sem hooks nativos): `npx skills add tutume/ca-agentic-engineering --skill cafe-orchestrator`.

### Como funciona sozinho
- **Estado padrão (`fluid`):** nenhuma cerimônia inicial. Construa contra mocks sintéticos e armazenamento local, mantendo o código legível e falhando cedo.
- **Trilha de contexto fluido (`.cape/fluid-context.md`):** para não perder o contexto entre sessões durante a iteração rápida, sem criar mais pastas ocultas na raiz, o agente mantém de forma assíncrona um único arquivo leve de memória em `.cape/fluid-context.md` (com leitura do legado `.cafe/context.md` como alternativa, menos de 100 linhas), que registra a hipótese atual, os pivôs descartados, os mocks ativos e ideias soltas de `Inbox`, sem nunca bloquear quem usa antes de programar. No `harden` / `graduate`, essa trilha alimenta automaticamente o **SHAPE** (`STORY-NNN`, ADRs) e as checklists de hardening do **CAPE**.
- **Comandos explícitos de zona:** diga ao agente `"harden"`, `"promote"`, `"graduate"`, `"relax"` ou `"demote"`. O CAFE grava `lifecycle_stage` em `.cape/manifest.yaml` (o legado `.cafe/state.json` é migrado) e nunca muda de zona implicitamente.
- **Proteções de execução e consultor (incluídos nos plugins `caae` do Antigravity e do Claude Code):**
  - Hooks `PreToolUse` `cafe-guard` (**Antigravity** e **Claude Code**): bloqueiam chamadas de ferramenta que escrevem direto em `.env*`, `.envrc`, `*.env` e caminhos `secrets` (modelos `*.example`/`*.sample`/`*.template`/`*.dist` são permitidos); o **Antigravity** inclui ainda um hook `PreInvocation` que injeta o estado da zona no início da sessão. *(Limite de confiança: hooks `PreToolUse` de escrita não interceptam redirecionamentos de shell, como `echo A=1 > .env` em `Bash`/`run_command`; o `cafe_gate.py` confere os nomes dos arquivos versionados; varredura de segredos (ex.: `gitleaks`) e sandbox do sistema operacional ficam por sua conta.)*
  - `shadow-architect`: consultor estrutural somente leitura (aponta notas sobre fronteiras de módulo e graduação sem alterar em paralelo os arquivos em edição).
  - Gate de ciclo de vida independente (`scripts/cafe_gate.py`): verificador em Python 3 sem dependências, incluído no `cafe-orchestrator` (cria um `.cape/manifest.yaml` mínimo, confere que o git não versiona nenhum arquivo de segredo em texto puro — um arquivo SOPS só passa quando todos os valores estão cifrados — e executa o comando que você passar; não avalia os tiers do CAPE nem lê o conteúdo dos arquivos).

---

## 2. Integração opcional com o CAAE (`CAPE` · `CASE` · `SHAPE` · `Concretizations`)

O CAFE é também a **rampa de entrada fluida e de graduação** da suíte modular **Context-Aware Agentic Engineering (CAAE)** (`https://github.com/tutume/ca-agentic-engineering`):

| Companheiro opcional | Repositório | O que acrescenta junto com o CAFE |
| :--- | :--- | :--- |
| **CAPE** | `tutume/ca-agentic-engineering` (`frameworks/cape`) | Avalia os gatilhos `C1–C13` no `harden` / `graduate`, para que `production` exija **apenas** os princípios de Tier 2 ativados pelo contexto (sem excesso às cegas). |
| **CASE** | `tutume/ca-agentic-engineering` (`frameworks/case`) | Fornece design tokens **OKLCH** pré-verificados, com contraste **WCAG 2.2** conferido (`case.tokens.json`), para que protótipos de interface fluidos sejam legíveis desde o primeiro dia. |
| **CA Concretizations** | `tutume/ca-agentic-engineering` (`frameworks/concretizations`) | Liga, quando solicitado, ferramentas FOSS (ou substituições corporativas em `.cape/providers.yaml`) ao `Taskfile.yml` / CI durante o `harden`. |
| **SHAPE** | `tutume/ca-agentic-engineering` (`frameworks/shape`) | Ativa *Intent Specs* atômicas (`stories/STORY-NNN.md`) e a proveniência de commits ISO/IEC 14764 quando o protótipo amadurece para engenharia em equipe ou em enxame. |

---

## Gates de ciclo de vida no repositório de destino

Pronto para uso (100% independente, pelo script que vem na skill `cafe-orchestrator`; `<skill-dir>` é onde o seu agente a instalou, como `.claude/skills/cafe-orchestrator`):

```bash
python3 <skill-dir>/scripts/cafe_gate.py fluid-check --init-manifest --root .
python3 <skill-dir>/scripts/cafe_gate.py harden --root . --cmd "<project test cmd>"
python3 <skill-dir>/scripts/cafe_gate.py gate --root . --cmd "<release check cmd>"
```

O `gate` exige mais que o `harden`: `--cmd` é obrigatório, `C1`–`C11` precisam estar respondidos em `.cape/manifest.yaml` (`C12` e `C13` são conferidos quando presentes) e um projeto `citizen` com `C1`, `C2` ou `C11` verdadeiro é recusado até que você faça o `graduate`. O script não roda testes próprios: as verificações de release vão em `--cmd`.

O guard de escrita precisa de `python3`. Quando o hook não consegue rodar, a escrita é recusada: no Antigravity em macOS e Linux, e no Claude Code 2.1.295 ou posterior (versões anteriores deixam passar). Windows não foi testado.

Ou em um repositório consumidor configurado pelo `ca-concretizer` (`cafe-gates.tmpl.yml`):

```bash
task cafe:fluid:check   # Zona válida no manifest e nenhum segredo em texto puro versionado no git
task cafe:harden        # Verificações fluid + AGENTS.md + dono do critério + sua suíte de testes/contratos
task cafe:gate          # Verificações harden + gatilhos respondidos + regra de graduação + checagens de release
```
