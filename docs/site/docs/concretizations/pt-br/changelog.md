# Changelog

Datado por design, mesma postura do CAPE — mas revisado de forma independente e com maior frequência, já que a rotatividade de ferramentas e licenças é mais rápida que a dos princípios.

## 2026-12-24

- **[correção]** As stacks passam a listar em `requires` os pacotes e arquivos de configuração que o comando exige, como `@vitest/coverage-v8`, `pytest-cov` ou um ruleset do Spectral, e o protocolo os cria. O `cargo nextest` não pede mais um perfil `ci` que não existe.
- **[correção]** `CAPE-G-05` recomenda os prompts de confirmação do go-task, como entrada report-only. Ela ligava pre-commit e lint-staged, que nunca veem um comando destrutivo nem um deploy.
- **[evolução]** Os pins dos hooks passam para as versões atuais: Biome 2.6.12, golangci-lint 2.16.0, Ruff 0.17.8 (hook `ruff-check`), cargo-deny 0.22.3, gitleaks 8.30.1 e conventional-pre-commit 4.5.0. Configurações do Biome e do golangci-lint escritas para a versão maior anterior precisam ser migradas.
- **[correção]** O `cafe:gate` passa a recusar a release quando um gatilho `C1–C11` está sem resposta ou quando um projeto `citizen` tem `C1`, `C2` ou `C11` verdadeiro. Ele não fazia mais que o `cafe:harden` somado ao seu comando.
- **[correção]** A verificação de commits em Go na CI valida também o título do pull request, que um squash merge grava como cabeçalho do commit na branch principal, e editar o título roda o workflow de novo.
- **[correção]** O gate fluido do CAFE aceita um arquivo SOPS versionado quando todos os valores estão cifrados, então a ferramenta de segredos recomendada deixa de reprovar o gate.
- **[evolução]** O workflow do GitHub usa `actions/checkout@v7`, que roda em Node 24 e exige runner self-hosted na versão 2.327.1 ou mais nova. O do Gitea continua na v4 até ser testado lá.

## 2026-12-23

- **[correção]** A verificação de commits em Go na CI passa a validar cada commit de uma mudança. Ela falhava em todo pull request, porque lia o commit de merge que a forja grava. O workflow do Gitea roda nos mesmos eventos do workflow do GitHub.
- **[evolução]** O workflow gerado agora é `ca-guardrails.yml`, porque também roda checagens do CASE e do SHAPE. Um `cape-guardrails.yml` existente é renomeado, não duplicado.
- **[evolução]** O workflow de Antigravity e o bloco de `AGENTS.md` do concretizer, que não eram empacotados, foram removidos; a skill é a única forma distribuída.
- **[evolução]** A skill `cape-concretizer` agora é `ca-concretizer`: ela conecta CAPE, CASE, SHAPE e CAFE, não só o CAPE. Reinstale com o nome novo e remova a pasta antiga; blocos escritos com os marcadores anteriores são reconhecidos e substituídos.

## 2026-12-22

- **[evolução]** O gate de tokens do CASE (`case_lint.py`) passa a medir a razão de contraste WCAG 2.2, confere cada cor de texto contra cada superfície, lê bordas e acentos e recusa tokens translúcidos ou malformados. Arquivos de tokens que passavam podem falhar agora. A razão substitui a medida APCA-W3 citada em entradas anteriores.

## 2026-12-21

- **[correção]** Auditadas e corrigidas 9 licenças de ferramentas (`Unleash` server AGPL-3.0, `SOPS` MPL-2.0 + `age` BSD-3-Clause, `adr-tools` GPL-3.0-or-later, `log4brains` Apache-2.0, `graphify` Apache-2.0, `cargo-mutants` MIT, `mutmut` BSD-3-Clause, `import-linter` BSD-2-Clause, `Arch-Go` MIT), promovendo `OpenFeature + flagd` (`Apache-2.0`) a `recommended` em `CAPE-T2-10` e movendo `Unleash` para `alternatives`.
- **[correção]** Migrados hooks remotos inválidos (`stoplightio/spectral`, `cocogitto/cocogitto`) para `repo: local`, removido `commitsar` do suporte a `commit-msg` do SHAPE (`commitsar` rejeita `adapt`), corrigidas flags inválidas de CLI (`go-arch-lint`, `gremlins`, `cargo-mutants`, `cyclonedx-gomod`, `cargo-cyclonedx`) e adicionado `{{setup_steps}}` aos templates de CI GitHub/Gitea.
- **[evolução]** Alinhado `cape-concretizer.md` para consumir o campo estruturado `finding.code` (`CAPE-*` / `CASE-*`) do `cape-evaluator.schema.json`.

## 2026-12-09

- **[novo]** Adicionado `catalog/case.yml` cobrindo os princípios do **CASE (Context-Aware Surface Engineering)** quando `C13_ui_surface != "none"`: validação de tokens APCA-W3 & OKLCH (`CASE-T1-01` via `case_lint.py` / `colorjs.io`), compilação W3C DTCG 2025.10 (`CASE-T1-05` via `@terrazzo/cli` / `style-dictionary`), lint CSS anti-polaridade (`CASE-X-01` via `stylelint`) e estabilização numérica tabular (`CASE-T3-03`).
- **[evolução]** Expandido `CAPE-T1-03` (`catalog/tier1.yml`) com verificação determinística de artefatos derivados e projeções Dual-Plane do **SHAPE** (`render_projections.py` + `git diff --exit-code`), e atualizado `CAPE-T3-04` (`catalog/tier3.yml`) para ADRs atômicos Tipo 1 (`decisions/ADR-NNN.md` em breaking changes `!`).

## 2026-12-04

- **[evolução]** Adicionados **Overlays Corporativos Plugáveis** (`.cape/providers.yaml`, documentado em `capability/core/providers.example.yaml`): o `cape-concretizer` mantém OSI-FOSS como linha de base sem lock-in enquanto permite substituir qualquer slot `CAPE-*` (ex.: Datadog, Snyk, LaunchDarkly) ancorado em padrões abertos (`OpenTelemetry`, `OpenFeature`, `CycloneDX`) na fronteira do código (`CAPE-T2-07` Reversibilidade).
- **[evolução]** Reconciliado `CAPE-G-06` (`catalog/cape4ai.yml`) com a gramática semântica de commits ISO/IEC 14764 do **SHAPE** (`feat | fix | adapt | refactor` + trailers via `commitlint`/`commitsar`/`cocogitto`).
- **[evolução]** Atualizado `CAPE-T3-06` (`catalog/tier3.yml`) para o gatilho de escala `C12` do CAPE 2026.6: nenhum em `S0`, `Aider repo-map` / `repomix` em `S1`, e grafo semântico `graphify` em `S2`.

## 2026-09-18

- **[novo]** Concretizações sensíveis à stack para **Node.js/TypeScript**, **Go (Golang)** e **Rust**:
  - `catalog/tier1.yml`, `catalog/tier2.yml` e `catalog/cape4ai.yml` expandidos com mapeamentos `stacks:` determinísticos (comandos locais, `Taskfile`, CI e hooks de `pre-commit`).
  - Node.js/TS: Biome (linter/formatador), dependency-cruiser (fitness de arquitetura), Zod (validação), Vitest + fast-check (testes), Pino + OpenTelemetry Node SDK, cockatiel (resiliência), Spectral (contratos), osv-scanner (SCA), cdxgen (SBOM), Stryker (testes de mutação), @commitlint/cli (auditoria).
  - Go: golangci-lint (linter/formatador), go-arch-lint (fitness de arquitetura), go-playground/validator + protovalidate-go (validação), go test + rapid (testes), log/slog + otelslog + OTel SDK, failsafe-go (resiliência), buf + oapi-codegen, govulncheck (SCA por alcançabilidade), cyclonedx-gomod (SBOM), gremlins (testes de mutação), commitsar (auditoria de commits sem Node).
  - Rust: rustfmt + clippy (linter/formatador), cargo-deny (`[bans]`) + cargo-modules (fitness de arquitetura), garde + nutype + serde (validação), cargo-nextest + proptest (testes), tracing + tracing-opentelemetry + OTel Rust SDK, tower + backon (resiliência), utoipa + prost/tonic/buf, cargo-audit + cargo-deny (SCA), cargo-cyclonedx + cargo-auditable (SBOM e binários auditáveis), cargo-mutants (testes de mutação), cocogitto + git-cliff (auditoria de commits).
  - Protocolo atualizado em `capability/core/cape-concretizer.md` com autodetecção de stack (Passo 0) e resolução por stack (Passo 1).
- **[novo]** Capability `cape-concretizer` estruturada ao redor de `tutume/ca-agentic-engineering` (`frameworks/cape`): protocolo portátil em `capability/core/` + templates de entrega autocontidos com todo o `catalog/` empacotado em `skills/cape-concretizer/`.
- **[novo]** Portal de documentação bilíngue publicado (EN/PT-BR).

## 2026-09-17

- **[novo]** Catálogo inicial: `tier1.yml`, `tier2.yml`, `tier3.yml`, `cape4ai.yml`: primeira versão, assumindo ativas todas as perguntas-gatilho do avaliador CAPE (C1–C11).
