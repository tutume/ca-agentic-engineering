# Instalar e manter o CAPE & CAAE atualizados

O CAPE é aplicado a um repositório por três peças com responsabilidades distintas:

| Peça | Função | Como chega lá |
|---|---|---|
| **Skill `cape-evaluator`** (ou plugin completo CAAE) | Avalia o repositório (greenfield / brownfield / drift) e escreve as peças abaixo | Bundles com SHA-256 zero-telemetria em [`llms.txt`](https://tutume.github.io/ca-agentic-engineering/llms.txt ':ignore') ou `npx skills add` |
| **Instruction targets** | Aplicam os guardrails do CAPE4AI + princípios ativos em toda edição, entre avaliações | Escritos **pelo avaliador** no mecanismo nativo de instruções sempre-ativas de cada agente; `AGENTS.md` como fallback entre agentes |
| **`.cape/manifest.yaml`** | Estado datado do projeto (`C1–C13`), `lifecycle_stage`, `agentic_maturity`, `cape_version`, `tier2_active`, `instruction_targets` — lido só para drift e zonas | Escrito **pelo avaliador**; schema: [cape-manifest.schema.json](https://tutume.github.io/ca-agentic-engineering/docs/cape-manifest.schema.json ':ignore') |

Nenhum agente é privilegiado: o instalador detecta quais agentes você usa e posiciona as skills onde cada um as carrega.

## 1. Instalar as skills ou o plugin nativo

### Opção A — Suíte completa via agente de IA (`llms.txt`, recomendado, sem Node.js)

Cole este prompt no **Antigravity**, **Claude Code** ou qualquer agente com suporte a skills:

```text
Instalar https://tutume.github.io/ca-agentic-engineering/llms.txt
```

Ele valida o checksum SHA-256 com zero telemetria e instala:

- **Antigravity global (`~/.gemini/config/plugins/caae/`):** as 6 skills, `rules/AGENTS.md`, `hooks.json` (bloqueio de `.env*`) e o subagente somente-leitura `shadow-architect`. *(No escopo local `.agents/`, instala as 6 skills + `rules/cafe-zones.md`.)*
- **Claude Code (`.claude/` local ou `~/.claude/` global):** as 6 skills, os slash commands `/commit-*` do SHAPE, o hook `PreToolUse` de proteção `.env*` (`hooks/cafe_guard.py`) e o subagente somente-leitura `shadow-architect` *(não instala `rules/AGENTS.md` — o Claude Code usa `CLAUDE.md` / `AGENTS.md` escrito pelo `cape-evaluator`)*.
- **Cursor / Codex / OpenCode / Windsurf:** as 6 skills portáveis (`caae-skills.tar.gz`).

Veja [`llms.txt`](https://tutume.github.io/ca-agentic-engineering/llms.txt ':ignore') para os comandos completos.

### Opção B — Alternativa via CLI (`npx skills`, skill isolada ou 40+ agentes)

```bash
# Instalar todas as 6 skills modulares do CAAE (ou escolha uma com --skill cape-evaluator):
npx skills add tutume/ca-agentic-engineering

# Ou instalar pelo endpoint /.well-known/agent-skills/index.json deste site:
npx skills add https://tutume.github.io/ca-agentic-engineering
```

Flags úteis ([skills CLI](https://github.com/vercel-labs/skills)):

- `--skill <nome>` — instala apenas uma capacidade individual (`cape-evaluator`, `cafe-orchestrator`, `ca-concretizer`, `shape-ops`, `case-surface` ou `ca-bootstrap`).
- `-a <agente>` — agentes específicos (repetível); omita para detecção automática.
- `-g` — instala globalmente para o seu usuário em vez do projeto atual.
- `npx skills list` — confirma a instalação.

## 2. Aplicar o CAPE ao repositório

Peça ao agente para rodar o avaliador, ex.: *"avalie este repo com o CAPE"* (projeto existente) ou *"inicie este projeto com o CAPE"* (projeto novo) — ou rode `/ca-bootstrap` para iniciar no **CAFE Fluid Mode** (`lifecycle_stage: fluid`). Com sua confirmação, ele escreve:

- os guardrails nas instruções nativas sempre-ativas de **cada agente em uso** (e/ou `AGENTS.md`);
- `.cape/manifest.yaml` (mantendo todo o estado de controle consolidado dentro de `.cape/`).

Faça commit dos dois. Os arquivos de instrução aplicam as regras entre avaliações; o `.cape/manifest.yaml` torna o estado datável.

## 3. Manter atualizado

Uma instalação fica desatualizada de três formas; o modo drift reporta todas:

| Drift | Causa | O que muda |
|---|---|---|
| **Estado** | O projeto mudou (`C1–C13`, `lifecycle_stage` ou `agentic_maturity` não batem mais com a realidade) | Camada condicional + `state` / `tier2_active` do manifesto |
| **Versão** | O CAPE foi revisado — o `cape_version` do manifesto está atrás do topo do Changelog em [cape.md](/pt-br/cape.md) | A região `cape:begin`/`cape:end` em cada instruction target + `cape_version` |
| **Posicionamento** | Manifesto legado ainda embutido no `AGENTS.md`, agente ativo sem seu instruction target, ou targets divergentes | Manifesto movido para `.cape/manifest.yaml`; targets adicionados/sincronizados |

Para atualizar, execute novamente o protocolo `llms.txt` (valida SHA-256 e remove arquivos órfãos) ou peça ao `ca-bootstrap` para *"atualizar o plugin CAAE"*:

```text
Instalar https://tutume.github.io/ca-agentic-engineering/llms.txt
```

Se você instalou as skills portáveis via CLI, rode `npx skills update`. Depois peça ao agente para *"verificar drift do CAPE"*. Ele propõe apenas deltas mínimos — nunca reescreve texto fora dos marcadores `cape:begin`/`cape:end`.

## Agentes sem suporte a Agent Skills

Use o bloco passivo: baixe/copie o arquivo **bruto (raw)** [`AGENTS.cape-block.md`](https://tutume.github.io/ca-agentic-engineering/docs/adapters/AGENTS.cape-block.md ':ignore') (preservando os marcadores HTML `<!-- cape:begin ... -->` / `<!-- cape:end -->`, que renderizadores Markdown ocultam na visualização) para o `AGENTS.md` do repositório (ou para o arquivo de instruções do próprio agente) e crie uma pasta `.cape/` ao lado com os arquivos de referência listados no [índice de skills](https://tutume.github.io/ca-agentic-engineering/.well-known/agent-skills/index.json ':ignore') do site (tudo em `cape-evaluator/references/`), preservando um `.cape/manifest.yaml` existente.
