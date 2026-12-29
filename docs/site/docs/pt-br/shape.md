# SHAPE — Stories Help Align Planning and Engineering

Framework de **planejamento orientado a intenção (*Atomic Intent Specs*)**, **governança de decisões (*ADRs Tipo 1*)** e **proveniência semântica de commits Git (ISO/IEC 14764)** para projetos operados por humanos, times híbridos e enxames 100% agênticos (*Human-on-the-Loop*).

> **100% Independente (*Standalone*), integrável sob demanda.** Você pode adotar o **SHAPE** isoladamente — inclusive apenas a convenção de commits ou apenas o sistema de planejamento — sem depender de nenhum outro repositório, ou combiná-lo ao ecossistema **[CAPE](/pt-br/cape.md)**.

---

## O Que o SHAPE Resolve

1. **Commits com motivação real e autoria explícita (Humano + IA):** Em vez de `chore:` genéricos ou tipos baseados em arquivo (`docs:`, `ci:`), toda mudança usa os **4 tipos ortogonais da norma ISO/IEC 14764** (`feat | fix | adapt | refactor`) + trailers estruturados de autoria (`Author-mode: human | ai | pair | review | autonomous`), `Risk`, `Refs` e vínculo obrigatório de `breaking changes (!)` com `decision: ADR-NNN`.
2. **Instrumentação Dual-Plane (*Machine-Canonical, Human-Projected*):** Elimina conflitos de merge quando vários agentes trabalham em paralelo. O estado canônico fica em arquivos atômicos (`docs/stories/STORY-NNN.md` ou `stories/STORY-NNN.md`), enquanto as visões consolidadas humanas (`STORIES.projected.md` e `ROADMAP.projected.md`) são renderizadas deterministicamente.

---

## 1. Uso Individual (*Standalone* — 3 Formas de Adotar)

### Opção A — Via Agent Skill (Recomendado para qualquer agente de IA)
Instala o plugin completo com `shape-ops` (template de *Intent Spec*, projetor Dual-Plane, exemplo genérico de escopos e hook `commit-msg`) e os slash commands `/commit-*` no Claude Code:

```text
Instalar https://tutume.github.io/ca-agentic-engineering/llms.txt
```

Alternativa via CLI (apenas a skill, sem slash commands nativos): `npx skills add tutume/ca-agentic-engineering --skill shape-ops`.

### Opção B — Adotar *apenas* a Convenção de Commits & Hook Git
Funciona em qualquer repositório Git, mesmo sem usar o planejamento de stories do SHAPE:

```bash
# Copiar hook validador e escopos base (em .cape/ para manter a raiz limpa; fallback: ./commit-standards.conf)
cp skills/shape-ops/hooks/commit-msg /caminho/do/projeto/.git/hooks/commit-msg
chmod +x /caminho/do/projeto/.git/hooks/commit-msg
mkdir -p /caminho/do/projeto/.cape
cp skills/shape-ops/references/commit-standards.example.conf /caminho/do/projeto/.cape/commit-standards.conf
```

### Opção C — Adotar *apenas* o Planejamento Dual-Plane (*Atomic Intent Specs*)
1. Crie `docs/stories/STORY-001.md` (ou `stories/STORY-001.md`) seguindo o template `skills/shape-ops/references/intent-spec.template.md` ([`capability/intent-spec.template.md`](https://github.com/tutume/ca-agentic-engineering/blob/main/frameworks/shape/capability/intent-spec.template.md)).
2. Renderize as visões humanas sob demanda (gera em `docs/` quando `docs/stories/` é usado, evitando arquivos soltos na raiz):
   ```bash
   python3 skills/shape-ops/scripts/render_projections.py --root /caminho/do/projeto
   ```

---

## 2. Integração Opcional no Ecossistema Context-Aware

Quando usado em conjunto com os demais módulos independentes do ecossistema (`https://github.com/tutume/ca-agentic-engineering/tree/main/frameworks/cape`):

| Módulo Opcional | Localização | Como se conecta ao SHAPE |
| :--- | :--- | :--- |
| **CAPE** | `tutume/ca-agentic-engineering` (`frameworks/cape`) | **Separação limpa:** o SHAPE define a *Intent Spec* de negócio (`STORY-NNN.md`); o CAPE a traduz em contratos técnicos, oráculos anti-reward-hacking (`CAPE-G-01`) e *fitness functions*. |
| **CA Concretizations** | `tutume/ca-agentic-engineering` (`frameworks/concretizations`) | Configura `commitlint`, `cocogitto` ou o hook `commit-msg` zero-dependência do SHAPE (`CAPE-G-06`) com os 4 tipos (`feat \| fix \| adapt \| refactor`) e valida a atualidade das projeções (`CAPE-T1-03`). |
| **CAFE** | `tutume/ca-agentic-engineering` (`frameworks/cafe`) | Permite começar um protótipo sem burocracia na *Fluid Zone* e ativar o SHAPE apenas quando o projeto entra em `hardening` / `graduate`. |

---

## Estrutura do Módulo (`frameworks/shape/`)

```text
frameworks/shape/
├── capability/                     # Fonte da skill shape-ops, template de Intent Spec e escopos exemplo
├── commit-standards.conf           # Taxonomia de domínios e módulos do próprio SHAPE
└── framework/
    ├── spec/v0.2/                  # Especificações formais:
    │   ├── ENGINEERING_PLAYBOOK.md #   Planejamento Dual-Plane, Stories, Epics, Horizontes, RFCs e ADRs
    │   ├── DEVELOPMENT_CHARTER.md  #   Filosofia ISO/IEC 14764 e modos de autoria (incl. autonomous)
    │   └── SPEC.md                 #   Gramática formal dos commits, trailers e contrato do hook
    ├── templates/v1.0/             # Templates copiáveis (gitmessage, pre-commit, stories, roadmap)
    └── tools/v1.0/                 # Hooks Git, comandos /commit-*, report.sh e render_projections.py
```

## Renderização Standalone de Projeções

```bash
python3 skills/shape-ops/scripts/render_projections.py --root .
```
