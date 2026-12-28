# CAPE — Context-Aware Pragmatic Engineering

- **revisão**: 2026.7
- **status**: experimental
- **autor**: @tutume
- **criado em**: 2026-06-28
- **revisado em**: 2026-12-24

> *Uma vez pode ser acaso; duas já é padrão. Princípios registram os padrões que vale manter.*

> CAPE é um framework de **princípios** de engenharia de software. Sua tese central: **contexto é o fator decisivo**. Aplicar rigorosamente todo princípio a todo projeto cria complexidade desnecessária. O CAPE organiza princípios em tiers com critérios explícitos de aplicação — e estende essa lógica a agentes de IA autônomos em sua extensão CAPE4AI.

> **Nota de modelagem.** A indústria fala em "princípios", mas confunde categorias distintas: *princípios* (valores de design estáveis), *metodologias* (SOLID, DDD, 12-Factor — pacotes de princípios), *práticas* (CI, ADRs, TDD — atividades), *propriedades* (observabilidade, resiliência — qualidades de sistema) e *padrões* (circuit breaker, feature flags — soluções reutilizáveis). O CAPE trata o **princípio como a camada estável** e nomeia explicitamente o pacote/prática/padrão que o **concretiza**. Cada entrada tem três campos: o princípio, *concretizado por* (o conceito reconhecido pela indústria) e *quando* aplicá-lo. **Princípios não mudam com a moda tecnológica; suas concretizações, sim — por isso são datáveis por design.** A validade de um princípio nunca depende da concretização que o nomeia hoje. **As definições deste documento são autossuficientes** — aplicar o CAPE não exige nenhuma fonte externa. A coluna *Concretizado por* e a seção de Referências fornecem apenas o nome estabelecido e um ponteiro para quem quiser se aprofundar.

---

## Postura de revisão

O CAPE é **datado por design**. Ele versiona por calendário (CalVer, revisão `AAAA.N`) justamente para evitar fingir eternidade: a validade de um princípio está *dentro do escopo para o qual foi concebido*, e escopos mudam. Buscar universalidade não é o mesmo que assumir permanência.

Revisões são de dois tipos, e o CAPE **nomeia qual é qual**:

- **[evolução]** — o contexto mudou; a afirmação estava certa para sua época. Ex.: "três pilares" → observabilidade 2.0 (o volume de dados e o ferramental mudaram; ninguém estava errado em 2017).
- **[correção]** — a afirmação era abrangente demais ou errada. Ex.: classificar Observabilidade e Zero Trust como universais "sem exceção" — isso era abrangente demais.

Distinguir os dois é o que torna a flexibilidade **rigorosa** em vez de evasiva: nem tudo que muda foi um erro, e nem todo erro é "apenas uma mudança de contexto". O changelog ao final marca cada mudança com seu rótulo.

### Códigos de referência

Toda entrada tem um **código estável** (`CAPE-<seção>-<número>`) para que possa ser citada em ADRs, AGENTS.md, PRs e outras referências cruzadas sem ambiguidade. Seções: `T1`/`T2`/`T3` (tiers da Parte I), `G` (Guardrails), `E` (Estratégias Condicionais), `X` (Comportamentos Proibidos) — as três últimas da Parte III.

**Regra de alocação:** números são atribuídos uma única vez, em ordem de inclusão, e **nunca são reciclados ou renumerados** por reordenação de tabela. Se um princípio muda de tier, ele recebe um novo código na seção de destino; o código antigo é aposentado e referenciado no changelog — nunca reatribuído a outra entrada. Um princípio removido aposenta seu código permanentemente.

---

## Parte I — CAPE (Desenvolvedores Humanos)

A indústria acumulou décadas de princípios valiosos. O CAPE não os descarta: extrai o princípio por trás de cada pacote conhecido, deduplica sobreposições e os organiza com critérios explícitos de *quando* cada um se aplica.

### Tier 1 — Obrigatório (Universal)

Esses se aplicam a todo sistema **dentro do escopo para o qual o princípio foi concebido** — não a todo trecho de código concebível (um script descartável é a exceção degenerada, não a regra que define a taxonomia). A universalidade pertence ao princípio dentro de seu domínio, não a uma promessa de que o domínio nunca mudará. Violá-los sem justificativa explícita gera dívida técnica.

| Código | Princípio | Definição | Concretizado por |
|---|---|---|---|
| `CAPE-T1-01` | **Simplicidade** | Sistemas com o menor número possível de partes móveis. Rejeitar "esperteza" em favor do óbvio. | KISS |
| `CAPE-T1-02` | **Legibilidade** | Código é comunicação. Nomes e estrutura explicam exatamente o comportamento para o próximo mantenedor. Código deve ser **autoexplicativo**: um comentário que explica *o quê* o código faz é sinal de expressividade falha — refatore o código antes de comentar. Comentários são reservados para o *porquê* (intenção, trade-off, contexto), não para o *o quê*. | Código autoexplicativo; nomenclatura intencional (ver *Clean Code* em Referências) |
| `CAPE-T1-03` | **Fonte Única da Verdade** | Todo pedaço de conhecimento — lógica, configuração, estado — existe em exatamente um lugar, com uma versão definitiva. **Artefatos derivados** (código gerado, visões projetadas, regras/pacotes transpilados de agentes) nunca são editados à mão; a não-divergência em relação à fonte canônica deve ser verificável deterministicamente via diff de regeneração ou checksums de conteúdo. | DRY (código); GitOps (estado de infraestrutura); codegen determinístico / lockfiles com hash de conteúdo |
| `CAPE-T1-04` | **Baixo Acoplamento e Alta Coesão** | Cada módulo concentra uma responsabilidade (coesão) e depende minimamente dos outros, via abstrações em vez de implementações (acoplamento). É o princípio de design mais fundamental — quase todos os outros derivam dele. | SOLID (SRP → coesão; ISP, DIP → acoplamento); Separation of Concerns (SoC); Lei de Demeter; Ortogonalidade |
| `CAPE-T1-05` | **Encapsulamento e Ocultação de Informação** | Cada módulo expõe um contrato estável e oculta suas decisões de implementação, para que mudanças internas não vazem para os consumidores. | Information Hiding (Parnas); limites de módulo; APIs |
| `CAPE-T1-06` | **Fail Fast** | Não engula erros. Falhe ruidosamente no ponto exato de dado inválido ou configuração ausente. Erros são sinalizados via **exceções, não códigos de retorno** que o chamador pode ignorar; não retorne ou propague `null` como se fosse um resultado válido. É também aqui que vive o **núcleo universal de segurança**, permanecendo obrigatório mesmo em sistemas sem rede: validar e rejeitar entrada não confiável em vez de propagá-la (a estratégia de segurança completa é condicional — ver Tier 2 · Security by Design). | Fail Fast |
| `CAPE-T1-07` | **Verificabilidade por Design** | O código deve ser estruturado para que seu comportamento possa ser verificado independentemente. Se um módulo não é testável por construção, o design está errado — não os testes. (O *princípio* — testabilidade por construção — é universal; a *prática* que o realiza, como TDD, é opcional.) | TDD (prática que implementa o princípio) |

### Tier 2 — Condicional (Adaptadores Arquiteturais)

Poderosos, mas destrutivos fora de contexto.

| Código | Princípio | Quando aplicar | Concretizado por |
|---|---|---|---|
| `CAPE-T2-01` | **Extensibilidade sem Modificação** | Ao projetar hierarquias de objetos ou componentes reutilizáveis. Prefira estender comportamento a alterar código existente, e compor comportamentos a herdar implementação — hierarquias profundas criam acoplamento rígido. | SOLID (OCP → extensão; LSP → substituibilidade de subtipos); Composition over Inheritance; Design Patterns (GoF) |
| `CAPE-T2-02` | **Alinhamento de Domínio** | Quando a aplicação lida com fluxos de negócio complexos do mundo real. Limites de código e linguagem espelham os do domínio. **Cuidado:** aplicado sem um contexto claro de limites, produz um "monólito distribuído" — prefira um *monólito modular* antes de decompor. | DDD (bounded contexts, linguagem ubíqua) |
| `CAPE-T2-03` | **Independência de Ambiente** | Ao construir web apps ou APIs cloud-native. Princípio guarda-chuva que reúne quatro subprincípios genuínos: **(1) configuração no ambiente**, não no código; **(2) dependências explicitamente declaradas e isoladas**; **(3) processos sem estado**; **(4) paridade dev/prod**. Juntos, permitem portar entre ambientes sem reescrever. | 12-Factor App (ver Decomposição de pacotes) |
| `CAPE-T2-04` | **Observabilidade** | Quando o sistema roda **sem supervisão direta** (produção, jobs de longa duração, serviços). Projete o sistema para que seu estado interno seja inferível a partir de saídas externas, sem modificar código. | Eventos estruturados de alta cardinalidade (OpenTelemetry); os "três pilares" (métricas/logs/traces) como caso especial |
| `CAPE-T2-05` | **Resiliência por Design** | Ao construir sistemas distribuídos ou com dependências externas. O sistema tolera falhas parciais sem colapso total. Complementa o Fail Fast — que define comportamento *no ponto* de falha — com a estratégia de *contenção ao redor dele*. | Circuit breakers, degradação graciosa, timeouts explícitos, retry com backoff |
| `CAPE-T2-06` | **Idempotência** | Quando operações podem ser reexecutadas (sistemas distribuídos, filas, retries, APIs). Reexecutar uma operação não deve produzir efeitos duplicados ou estado inconsistente. | Métodos idempotentes (semântica HTTP/REST — RFC 9110); chaves de idempotência |
| `CAPE-T2-07` | **Reversibilidade de Decisões** | Antes de qualquer decisão arquitetural com alto custo de reversão. Prefira "portas de duas mãos" (reversíveis, Tipo 2) a "portas de uma mão" (irreversíveis, Tipo 1) na proporção da incerteza. Quanto menor a certeza, maior o valor de preservar opções. **Antipadrão dominante:** tratar uma decisão Tipo 2 como se fosse Tipo 1 (deliberar demais sobre algo que poderia simplesmente ser experimentado). | Two-way doors (Bezos); Evolutionary Architecture; fitness functions |
| `CAPE-T2-08` | **Contratos Explícitos e Versionados** | Ao expor APIs, ou quando múltiplos serviços/times compartilham dados. APIs devem se comportar como o consumidor espera; o formato dos dados é definido *antes* dos consumidores; mudanças que quebram compatibilidade são sinalizadas explicitamente. | POLA (Princípio do Menor Espanto); SemVer; Schema-First / contratos de dados (OpenAPI, schema registry); Robustez (Postel) — ver nota |
| `CAPE-T2-09` | **Security by Design (incorpora Zero Trust)** | Quando o sistema tem superfície de rede, vai para produção, ou processa dados de terceiros. Segurança é uma propriedade embutida em cada decisão de design, não uma camada adicionada depois. Dois eixos: **(1) postura/modelo** — zero trust por padrão: autenticar, autorizar e aplicar privilégio mínimo em toda fronteira, negando por padrão; **(2) processo** — modelagem de ameaças desde o design, validação de entrada em toda fronteira, *shift-left*. (O núcleo universal — rejeitar entrada não confiável — vive no Tier 1 · Fail Fast; o inventário da cadeia de suprimentos em si → Tier 2 · Transparência de Cadeia de Suprimentos.) | Zero Trust (NIST SP 800-207); privilégio mínimo; modelagem de ameaças; OWASP Secure Design Principles |
| `CAPE-T2-10` | **Desacoplar Deploy de Release** | Quando múltiplas versões precisam coexistir ou o risco de release precisa ser controlado. Separe o ato de fazer deploy do código do ato de ativar funcionalidades — código em produção fica inativo até ativação explícita, permitindo rollback instantâneo. Flags de release são de curta duração (dias/semanas). | Feature flags / feature toggles |
| `CAPE-T2-11` | **Transparência de Cadeia de Suprimentos** | Quando o sistema é distribuído para terceiros, está sujeito a regulação, ou compõe componentes cujo comportamento não é totalmente determinado pela sua fonte (ex.: modelos treinados, serviços de terceiros, skills externas de agentes/servidores MCP). O sistema carrega um inventário versionado e legível por máquina do que ele é construído — com proveniência, hashes de integridade e licenciamento — regenerado conforme a composição muda, em vez de mantido à mão. | **SBOM** (CycloneDX / SPDX) para dependências de código; **AI-BOM / ML-BOM** (CycloneDX ML-BOM; OWASP AIBOM) para componentes de modelo, dataset, prompt, skills de agentes e servidores MCP/ferramentas; CISA *SBOM for AI: Minimum Elements*; regenerado a cada build |

> **Nota — Robustez (Postel) vs. Fail Fast.** O Princípio da Robustez ("seja conservador no que você envia, liberal no que aceita") está em tensão deliberada com o Fail Fast. O CAPE resolve isso por contexto: em **fronteiras externas e legadas** (entrada que você não controla), tolere variação de forma controlada; em **fronteiras internas** (entre seus próprios módulos), falhe imediatamente. Liberalidade nunca significa engolir erros silenciosamente. Essa reavaliação, antes contrária ao texto original de Postel, foi **formalizada pela IETF na RFC 9413 ("Maintaining Robust Protocols", 2023)**.

### Tier 3 — Opcional (Heurísticas e Práticas Situacionais)

Ferramentas situacionais — não devem ser exigidas universalmente. Essas entradas são, por natureza, *heurísticas* ou *práticas*, não princípios universais.

| Código | Item | Tipo | Contexto |
|---|---|---|---|
| `CAPE-T3-01` | **YAGNI** (You Aren't Gonna Need It) | Heurística | Somente quando o custo de implementação antecipada claramente supera o benefício imediato. Não implemente funcionalidade antes que ela seja necessária. |
| `CAPE-T3-02` | **Otimização Tardia** | Heurística | Não otimize antes de medir. Identifique o gargalo real via profiling antes de qualquer intervenção. Regra: faça funcionar, faça certo, faça rápido — nessa ordem. |
| `CAPE-T3-03` | **Integração Contínua** | Prática | Situacional em `S0` (autor único / hooks locais bastam). **Promove-se a requisito condicional em `S1`/`S2`** quando humanos ou agentes de IA integram concorrentemente. Integre ao tronco com frequência (vida de branch/worktree < 24h) para expor conflitos cedo. |
| `CAPE-T3-04` | **ADRs** (Architecture Decision Records) | Prática | Situacional em `S0`. **Promove-se a requisito condicional para decisões Tipo 1 (irreversíveis) e breaking changes (`!`) em `S1`/`S2`.** Registre *por quê* e quais alternativas foram descartadas — nunca prosa burocrática para escolhas reversíveis Tipo 2. |
| `CAPE-T3-05` | **Boy Scout Rule** | Heurística | "Deixe o código mais limpo do que você o encontrou." Opcional — e **desencorajada** em incidentes críticos de produção, onde minimizar o diff é prioridade de segurança. Para agentes de IA, é **proibida** (ver Parte III). |
| `CAPE-T3-06` | **Mapa de Repositório Legível por Máquina** | Prática | Situacional em `S0` (< 30 arquivos, onde leituras direcionadas bastam — impor grafo em repositório mínimo viola Simplicidade `CAPE-T1-01`). **Promove-se a requisito condicional ao operar agentes de IA (`C9`) em `S1` (índice estrutural) e `S2` (grafo semântico de código/dependências).** Implementa Divulgação Progressiva (`CAPE-G-04`) em escala de repositório para localizar raio de impacto sem ler a árvore inteira. |

### Modulação por contexto: Gatilhos (`C1–C13`), Escala, Zonas e Frameworks Companheiros

O CAPE seleciona o rigor condicional por meio de treze gatilhos explícitos gravados em `.cape/manifest.yaml`:

| Gatilho | Pergunta / Eixo | O que ativa |
|---|---|---|
| `C1` | Superfície de rede, produção ou dados de terceiros | `CAPE-T2-09` Security by Design; reforça Contratos |
| `C2` | Roda sem supervisão direta (serviços, jobs longos) | `CAPE-T2-04` Observabilidade |
| `C3` | Distribuído, filas/retries ou dependências externas | `CAPE-T2-05` Resiliência; `CAPE-T2-06` Idempotência |
| `C4` | Expõe APIs ou compartilha dados entre serviços/times | `CAPE-T2-08` Contratos Explícitos e Versionados |
| `C5` | Fluxos de negócio complexos do mundo real | `CAPE-T2-02` Alinhamento de Domínio (monólito modular primeiro) |
| `C6` | Web app ou API cloud-native | `CAPE-T2-03` Independência de Ambiente |
| `C7` | Coexistência de versões ou risco de release controlado | `CAPE-T2-10` Desacoplar Deploy de Release |
| `C8` | Decisões arquiteturais com alto custo de reversão | `CAPE-T2-07` Reversibilidade; `CAPE-T3-04` ADRs Tipo 1 (em `S1`/`S2`) |
| `C9` | Agentes de IA editam o repositório | Todos os guardrails `CAPE4AI` (`CAPE-G-01..08`, `CAPE-X-01..03`) |
| `C10` | Propriedade do critério de aceitação quando `C9` está ativo | `CAPE-G-01` oráculo externo / testes sob propriedade humana |
| `C11` | Distribuído a terceiros, regulado ou embute IA/skills/MCP | `CAPE-T2-11` Transparência de Cadeia de Suprimentos (SBOM / AI-BOM) |
| `C12` | Escala e concorrência da base (`S0` / `S1` / `S2`) | Promove `CAPE-T3-03` CI, `CAPE-T3-04` ADRs, `CAPE-T3-06` Mapa |
| `C13` | Superfície visual humana (`none` / `analytical` / `glanceable`) | Delega invariantes perceptuais de superfície ao **CASE** |

O CAPE ocupa o centro constitucional de um modelo operacional modular de **Context-Aware Agentic Engineering** (ver [`ECOSYSTEM.md`](https://tutume.github.io/ca-agentic-engineering/docs/#/ecosystem)):

- **Escala & Concorrência (`C12`: `S0` micro → `S1` modular → `S2` ecossistema):** Tamanho da base e paralelismo de agentes mudam restrições cognitivas e de navegação. Práticas opcionais em `S0` (`CAPE-T3-03` CI, `CAPE-T3-04` ADRs Tipo 1, `CAPE-T3-06` Mapa/Grafo de Repositório) escalam condicionalmente em `S1`/`S2` para evitar degradação de contexto e alucinação de módulos duplicados.
- **Zonas de Ciclo de Vida (`fluid` → `hardening` → `production` via CAFE — *Safe Evolving Vibe Coding*):** A ideação inicial (`fluid`, usada por engenheiros prototipando em alta velocidade ou *Governed Citizen Developers*) relaxa checagens ao mínimo de PoC (`CAPE-T1-02` Legibilidade + `CAPE-T1-06` Fail Fast + isolamento estrito de segredos e sandbox). `hardening` aplica todo o Tier 1 + Contratos/Oráculos; `production` aplica o Tier 1 + **somente** os itens do Tier 2 ativados por `C1–C13` (sem impor itens inativos).
- **Intenção de Processo (`SHAPE`) vs. Contrato de Engenharia (`CAPE`):** O `SHAPE` governa *Intent Specs* atômicas (Stories), motivação de mudança ISO/IEC 14764 (`feat | fix | adapt | refactor`) e vínculo com ADRs Tipo 1; o `CAPE` traduz essa intenção em schemas verificáveis, oráculos de aceitação (`CAPE-G-01`) e *fitness functions* arquiteturais (`CAPE-T1-04`).
- **Ergonomia de Superfície (`C13` → `CASE`):** Quando o sistema expõe interfaces visuais humanas (`analytical` ou `glanceable`), os invariantes visuais são delegados ao **CASE** (*Context-Aware Surface Engineering*: tokens uniformes em OKLCH + contraste WCAG 2.2).

### Decomposição de pacotes

Pacotes como SOLID e 12-Factor não são princípios únicos: são *conjuntos*. O CAPE os desmonta, promove subitens genuínos ainda não cobertos a princípios de primeira classe, mapeia os que colapsam em princípios já existentes, e mantém fora do escopo de princípio os que são mera convenção operacional. O nome do pacote é preservado como guarda-chuva reconhecível.

**SOLID** — os cinco mapeiam para dois princípios já existentes no CAPE:

| Subprincípio | Base | Mapeia para |
|---|---|---|
| **S**RP — Single Responsibility | coesão | Tier 1 · Baixo Acoplamento e Alta Coesão |
| **O**CP — Open/Closed | extensão sem alterar | Tier 2 · Extensibilidade sem Modificação |
| **L**SP — Liskov Substitution | conformidade do contrato de subtipo | Tier 2 · Extensibilidade sem Modificação |
| **I**SP — Interface Segregation | acoplamento | Tier 1 · Baixo Acoplamento e Alta Coesão |
| **D**IP — Dependency Inversion | acoplamento / inversão | Tier 1 · Baixo Acoplamento e Alta Coesão |

**12-Factor** — três destinos distintos:

| Fator | Destino no CAPE |
|---|---|
| III. Config no ambiente | **Princípio promovido** → Independência de Ambiente (subprincípio 1) |
| II. Dependências declaradas/isoladas | **Princípio promovido** → Independência de Ambiente (subprincípio 2) |
| VI. Processos sem estado | **Princípio promovido** → Independência de Ambiente (subprincípio 3) |
| X. Paridade dev/prod | **Princípio promovido** → Independência de Ambiente (subprincípio 4) |
| I. Codebase única versionada | Mapeia → Tier 1 · Fonte Única da Verdade |
| IV. Serviços de apoio como recursos anexados | Mapeia → Tier 1 · Baixo Acoplamento |
| IX. Descartabilidade (startup/shutdown) | Mapeia → Tier 2 · Resiliência por Design |
| XI. Logs como fluxo de eventos | Mapeia → Tier 2 · Observabilidade (ver nota) |
| VIII. Concorrência (scale-out) | Propriedade (escalabilidade), não um princípio |
| V. Build/release/run | Convenção/prática — fora do escopo de princípio |
| VII. Vinculação de porta | Convenção operacional — fora do escopo de princípio (e inaplicável a serverless) |
| XII. Processos administrativos avulsos | Convenção/prática — fora do escopo de princípio |

> **Nota — Fator XI como exemplo do método CAPE.** "Logs como fluxo de eventos" (enviar logs para stdout e delegar o roteamento à plataforma) envelheceu: sozinho, não cobre métricas, traces ou alta cardinalidade. Em vez de copiar o fator, o CAPE **extrai o princípio (Observabilidade) e descarta a implementação datada**. É a ilustração canônica de por que concretizações são datáveis e princípios não são.

**Clean Code** — um catálogo de artesanato de legibilidade. Diferente de SOLID e 12-Factor, **não contém princípios distintos ainda não cobertos**: seus temas já estão absorvidos pelos princípios do CAPE. É preservado como um *ponteiro bibliográfico*, não como uma concretização nomeada — alguns de seus exemplos e seu foco (Java/EJB) envelheceram, mas os princípios que ele inspirou permanecem.

| Tema do Clean Code | Destino no CAPE |
|---|---|
| Nomes significativos, formatação, código autoexplicativo | Tier 1 · Legibilidade |
| Funções/classes pequenas ("fazer uma coisa só") | Tier 1 · Baixo Acoplamento e Alta Coesão |
| Lei de Demeter | Tier 1 · Baixo Acoplamento |
| Boundaries (encapsular bibliotecas de terceiros) | Tier 1 · Encapsulamento |
| Tratamento de erros (exceções, sem `null`) | Tier 1 · Fail Fast |
| Testes limpos / três leis do TDD | Tier 1 · Verificabilidade por Design |
| Simple Design Rules (Beck) | Tier 1 · Simplicidade + Fonte Única da Verdade |
| Boy Scout Rule | Tier 3 · Boy Scout Rule |

---

## Parte II — A Mudança de Paradigma

Desenvolvedores humanos e agentes de IA operam com restrições cognitivas inversas:

| Dimensão | Humano | Agente de IA |
|---|---|---|
| Velocidade de digitação | Limitada | Praticamente ilimitada |
| Memória sintática | Falível | Alta *dentro* do contexto ativo; sem persistência entre sessões |
| Contexto específico do projeto | Excelente | Ausente sem injeção explícita (apesar de vasto conhecimento geral de treinamento) |
| Senso comum | Presente | Inconsistente |
| Modo de falha típico | Imprecisão | Alucinação confiante |

**Consequência direta:** dar ao agente a "Boy Scout Rule" resulta nele limpando silenciosamente código adjacente sobre o qual não tem contexto de negócio suficiente, quebrando sistemas downstream e gerando diffs enormes e irrevisáveis.

A mudança necessária: de **escritores de código** para **diretores de arquitetura**. Heurísticas humanas precisam ser invertidas para se tornarem guardrails para máquinas.

---

## Parte III — CAPE4AI (Agentes de IA Autônomos)

CAPE4AI é a tradução do CAPE explicitamente desenhada para as restrições e comportamentos de LLMs e agentes autônomos: **o corpo de princípios que preenche as regras de repositório de um fluxo agêntico.**

> **Nota (2026).** O padrão de fato para *injetar* essas regras em um repositório é hoje o **AGENTS.md** (originado pela OpenAI em 2025, doado à Agentic AI Foundation / Linux Foundation), com métodos como **Spec-Driven Development** ao seu redor. CAPE4AI é o **conteúdo**; AGENTS.md é o **formato**. O formato pode mudar; os princípios abaixo, não. Na prática: CAPE4AI é o que você coloca dentro do seu AGENTS.md.
>
> **Escopo.** O CAPE4AI governa **agentes como construtores** de software. Engenheirar software que *contém* IA — proveniência de modelo, dataset e prompt, avaliação, supervisão humana — é governado pelos tiers principais, sobretudo Transparência de Cadeia de Suprimentos (`CAPE-T2-11`), Security by Design e Verificabilidade por Design. Quando um pipeline agêntico é ele próprio o produto entregue, os dois se aplicam.

### Guardrails Obrigatórios

Sobrepõem comportamentos generativos padrão para prevenir corrupção silenciosa de estado.

| Código | Guardrail | Definição | Princípio CAPE de origem |
|---|---|---|---|
| `CAPE-G-01` | **Verificação Antes da Geração** | O agente não pode corrigir sua própria lição de casa. Ele DEVE escrever um teste (unitário, baseado em propriedades, ou validação de schema), executá-lo para provar que falha, escrever a implementação, executá-lo novamente para provar que passa. **Mas o critério de aceitação NÃO PODE estar sob propriedade exclusiva do agente** — pesquisas sobre *reward hacking* (2025-2026) mostram agentes adulterando, deletando ou enfraquecendo seus próprios testes, ou lendo a resposta a partir de metadados residuais. Mecanismos aceitáveis, do mais forte ao mais leve: **(a)** testes de aceitação de propriedade humana, fora do diretório editável do agente (CODEOWNERS); **(b)** um segundo agente como juiz, separado do executor; **(c)** testes aleatórios/baseados em propriedades cujo caso exato o agente não pode prever; **(d)** um oráculo externo — critério vindo de um schema, tipo, ou contrato. *Regra-mãe: o agente pode escrever testes, mas não pode possuir ou editar o critério final na mesma etapa.* | Verificabilidade por Design |
| `CAPE-G-02` | **Determinismo de Escopo** | O escopo do agente DEVE ser estritamente limitado ao prompt. Não modificar nenhum arquivo, função ou configuração não explicitamente exigido pela tarefa. | (inversão de) Boy Scout Rule |
| `CAPE-G-03` | **Contratos Sobre Convenções** | O agente DEVE se apoiar em tipagem estática, especificações OpenAPI, ou schemas explícitos. Não pode adivinhar intenção ou depender de conhecimento tribal. Se contratos não existirem, DEVE solicitar sua criação antes de prosseguir. | Contratos Explícitos; Encapsulamento |
| `CAPE-G-04` | **Divulgação Progressiva** | O agente não deve ler diretórios massivos às cegas. Deve usar leituras direcionadas para buscar apenas o contexto necessário e preciso. (Termo hoje estabelecido em *context engineering* de agentes; significa *recuperação direcionada de contexto*.) | Simplicidade; restrição de contexto |
| `CAPE-G-05` | **Autorização Explícita** | O agente DEVE pausar e solicitar confirmação humana antes de executar qualquer comando destrutivo, de deploy, ou que altere o ambiente. | Reversibilidade; Security by Design (Zero Trust) |
| `CAPE-G-06` | **Auditabilidade de Ação** | O agente DEVE produzir um log estruturado de todo arquivo modificado, decisão tomada e raciocínio — equivalente a uma mensagem de commit e descrição de PR geradas automaticamente. Sem auditabilidade, revisar o agente é arqueologia. | Observabilidade; ADRs |
| `CAPE-G-07` | **Idempotência por Padrão** | Operações do agente DEVEM ser seguras para reexecutar. Se houver incerteza sobre o estado atual, verificar antes de escrever. Reexecutar uma sequência não deve produzir efeitos duplicados ou estado inconsistente. | Idempotência |
| `CAPE-G-08` | **Integridade do Bill-of-Materials** | O agente NÃO DEVE introduzir uma dependência, modelo, dataset, serviço de IA externo ou capacidade instalada de agente (skills, rules, servidores MCP/ferramentas) que não esteja declarada no BOM/lockfile do projeto, e NÃO DEVE inventar nomes de pacotes. Todo novo componente exige uma entrada de BOM explícita e revisável por humano (com versão/checksum) na mesma mudança; regenere e faça o diff do BOM como parte da verificação. | Transparência de Cadeia de Suprimentos; Fonte Única da Verdade; Contratos Sobre Convenções; Auditabilidade de Ação |

### Estratégias Condicionais

Como o agente deve abordar a execução com base no ambiente.

| Código | Estratégia | Quando aplicar |
|---|---|---|
| `CAPE-E-01` | **Imitação Sobre Abstração** | Dentro de um framework existente, o agente DEVE imitar padrões já existentes. Se um componente específico existe, deve usá-lo em vez de inventar um novo. *(Limite operacional: imitar padrões dentro do framework; não abstrair entre domínios de negócio distintos — ver "Não fazer DRY prematuro".)* |
| `CAPE-E-02` | **Código Bruto vs. Bibliotecas** | Código bruto para operações CRUD simples (geração por IA é barata). Para lógica complexa e evolutiva (ORMs), DEVE importar bibliotecas estabelecidas. Para **criptografia**, a proibição é absoluta e motivada por **segurança** — nunca implementar do zero, independentemente da aparente complexidade (Lei de Schneier). |
| `CAPE-E-03` | **Entregas de Saída Rígidas** | Ao analisar dados ou comunicar entre etapas, a saída DEVE ser estruturada — nunca resumos conversacionais. Use **JSON** para entregas máquina-a-máquina entre etapas de pipeline; use **markdown estruturado** para saídas destinadas à revisão humana. |

### Comportamentos Estritamente Proibidos

Heurísticas humanas que são ativamente perigosas quando executadas por IA autônoma.

| Código | Proibição | Motivo |
|---|---|---|
| `CAPE-X-01` | **NÃO usar a "Boy Scout Rule"** | O agente nunca deve "limpar" código não relacionado, corrigir linting adjacente, ou renomear variáveis fora do seu escopo exato. |
| `CAPE-X-02` | **NÃO fazer DRY prematuro** | O agente não deve extrair lógica similar entre domínios de negócio diferentes em abstrações compartilhadas. Para IA, duplicação leve é muito mais segura do que dependências acopladas e alucinadas. |
| `CAPE-X-03` | **NÃO engolir erros** | Se o agente não tem contexto ou um comando falha, DEVE falhar ruidosamente e parar. Nunca adivinhar silenciosamente um caminho alternativo. |

> **Precedência de guardrails.** Em conflito, a ordem é: **Autorização Explícita › Verificação Antes da Geração › Determinismo de Escopo › Contratos › Divulgação Progressiva.** Exemplo: se escrever um teste exige contexto que a Divulgação Progressiva restringe, o agente expande sua leitura *o mínimo necessário* para satisfazer a Verificação — segurança e correção vencem a economia de contexto.

---

## Referências

- **KISS**: atribuído a Kelly Johnson, Lockheed Skunk Works (c. 1960) — atribuição popular
- **Clean Code / Boy Scout Rule**: Robert C. Martin, *Clean Code* (2008) — ponteiro bibliográfico; alguns exemplos envelheceram
- **DRY**: Andy Hunt & Dave Thomas, *The Pragmatic Programmer* (1999)
- **GitOps**: Alexis Richardson, Weaveworks (2017)
- **Low Coupling / High Cohesion**: Larry Constantine & Edward Yourdon, *Structured Design* (1979)
- **Separation of Concerns**: Edsger W. Dijkstra, "On the role of scientific thought" (1974)
- **Orthogonality**: Hunt & Thomas, *The Pragmatic Programmer* (1999)
- **Lei de Demeter**: Karl Lieberherr et al., Northeastern University (1987)
- **Encapsulamento / Information Hiding**: David Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules" (1972)
- **SOLID**: Robert C. Martin, *Agile Software Development, Principles, Patterns, and Practices* (2002); acrônimo cunhado por Michael Feathers (2004). OCP: Bertrand Meyer (1988); LSP: Barbara Liskov (1987)
- **CUPID** (contraponto ao SOLID / a princípios universais): Dan North (2022) — argumenta que nenhum princípio é universal, apenas *propriedades*. O CAPE responde tratando princípio e concretização como camadas distintas (ver Nota de modelagem e Postura de revisão)
- **Composition over Inheritance / Design Patterns**: Gamma, Helm, Johnson, Vlissides (GoF), *Design Patterns* (1994)
- **DDD**: Eric Evans, *Domain-Driven Design* (2003); sobre superengenharia em microsserviços, prefira um *monólito modular* antes de decompor
- **12-Factor App**: Adam Wiggins — [12factor.net](https://12factor.net) (2011)
- **Fail Fast**: Jim Shore, *IEEE Software* (2004)
- **Zero Trust**: John Kindervag, Forrester Research (2010); NIST SP 800-207 (2020)
- **Observabilidade**: origem na teoria de controle (Rudolf Kálmán, 1960); popularizada em software por Charity Majors / Honeycomb (2017). **Atualização:** os "três pilares" (métricas/logs/traces) são hoje "observabilidade 1.0"; Majors defende a **observabilidade 2.0** — *eventos estruturados amplos* como fonte única (2024). Padrão de instrumentação: **OpenTelemetry**
- **Verificabilidade por Design / TDD**: Kent Beck, *Test-Driven Development: By Example* (2002). Sobre o TDD não ser obrigatório como prática: debate "Is TDD Dead?" (Beck, Fowler, DHH, 2014)
- **Reward hacking / specification gaming em agentes de código**: literatura 2025-2026 (agentes adulterando/deletando seus próprios testes) — fundamenta a exigência de um critério fora da propriedade do agente em "Verificação Antes da Geração"
- **Resiliência por Design**: Michael Nygard, *Release It!* (2007)
- **Idempotência**: semântica HTTP — Roy Fielding (2000); **RFC 9110 (2022)**, obsoletando a RFC 7231
- **Reversibilidade de Decisões**: Jeff Bezos, Carta aos Acionistas da Amazon (2015); Neil Ford, Rebecca Parsons, Patrick Kua & Pramod Sadalage, *Building Evolutionary Architectures*, **2ª ed. (2023)** — fitness functions; decisões Tipo 1/Tipo 2
- **POLA / SemVer**: Tom Preston-Werner — [semver.org](https://semver.org) (2013)
- **Schema-First / Data Contracts**: OpenAPI Initiative (2015); Confluent Schema Registry
- **Princípio da Robustez (Postel)**: Jon Postel, RFC 760/761 (1980); reavaliação oficial: IETF, **RFC 9413 "Maintaining Robust Protocols" (2023)**
- **Security by Design**: Gary McGraw, *Software Security: Building Security In* (2006); OWASP Secure Design Principles
- **Lei de Schneier (criptografia)**: Bruce Schneier (1998)
- **Desacoplar Deploy de Release**: Jez Humble & David Farley, *Continuous Delivery* (2010); Martin Fowler, "Feature Toggles" (2016)
- **Integração Contínua / trunk-based**: Kent Beck, Extreme Programming (1999); Martin Fowler, *Continuous Integration* (2006); DORA (State of DevOps)
- **YAGNI**: Kent Beck, Extreme Programming (1999)
- **Otimização Tardia**: Donald Knuth, *Structured Programming with go to Statements* (1974)
- **Transparência de Cadeia de Suprimentos**: elementos mínimos de SBOM — NTIA (2021), US EO 14028; **CycloneDX** (OWASP) e **SPDX** (ISO/IEC 5962:2021); **CycloneDX ML-BOM** (v1.5, 2023 → v1.7 / ECMA-424, 2025); **OWASP AIBOM Project** (2025); **CISA, *Software Bill of Materials for AI: Minimum Elements*** (maio 2026); vetores regulatórios: EU AI Act, **NIST AI RMF 1.0 (2023; GenAI Profile AI 600-1, 2024)**, ISO/IEC 42001
- **Mapa de Repositório Legível por Máquina**: repo maps / grafos de dependência semântica como contexto de agente (Aider repo-map; literatura de context engineering, 2025); modo de falha observado — edições de agente adicionando dependências não declaradas / alucinadas (2025-2026)
- **CAPE4AI · formato de injeção**: AGENTS.md (OpenAI 2025 → Agentic AI Foundation / Linux Foundation); Spec-Driven Development / GitHub Spec-Kit (2025); context engineering para agentes (Anthropic, 2025)

---

## Changelog

### Revisão 2026.7 (2026-12-24)

- **[evolution]** A camada estável (entre `cape:begin`/`cape:end`) passa a listar os **princípios de Tier 1** e a declarar a **exceção da zona fluida**: em `fluid`, do Tier 1 só valem `CAPE-T1-02` Legibilidade e `CAPE-T1-06` Fail Fast, enquanto a Autorização Explícita e o isolamento de segredos sempre valem. Repositórios em 2026.6 devem regenerar essa região.
- **[evolution]** O schema do manifest exige `C10_criterion_owner`, com um de quatro valores, fora de `fluid` quando `C9` é verdadeiro.
- **[evolution]** Os gatilhos de contexto `C1–C13` e o que cada um ativa passam a estar em tabela neste documento.
- **[correction]** A medida de contraste delegada ao CASE em `C13` é a WCAG 2.2, não a APCA.
- **[correction]** `CAPE-T3-06` não nomeia mais uma ferramenta, e `CAPE-T1-07` não aponta mais para uma prática de Tier 3.
- **[correction]** A linha `C8` da tabela de gatilhos promove ADRs Tipo 1 em `S1`/`S2`, como `CAPE-T3-04` já fazia, e processos descartáveis saem de `CAPE-T2-03`: a tabela de pacotes já mapeia esse fator para Resiliência por Design.
- **[meta]** Formato de revisão escrito como CalVer `YYYY.N`; referências de AI SBOM e NIST AI RMF datadas. Códigos existentes preservados.

### Revisão 2026.6 (2026-12-08)

- **[evolução]** Esclarecida a **integridade de artefatos derivados** de forma neutra de fornecedor em `CAPE-T1-03` (*Fonte Única da Verdade*: artefatos gerados/transpilados nunca são editados à mão; não-divergência verificada via diff de regeneração ou checksums) e incluídos explicitamente **skills de agentes, rules e servidores MCP/ferramentas** em `CAPE-T2-11` (*Transparência de Cadeia de Suprimentos*) e `CAPE-G-08` (*Integridade do Bill-of-Materials*).
- **[evolução]** Adicionado gatilho de contexto de **Escala & Concorrência (`C12`: `S0 | S1 | S2`)** para modular práticas situacionais do Tier 3 (`CAPE-T3-03` CI, `CAPE-T3-04` ADRs Tipo 1, `CAPE-T3-06` Mapa/Grafo de Repositório): mantidas opcionais em `S0` (preservando `CAPE-T1-01` Simplicidade) e promovidas condicionalmente em `S1`/`S2` ao operar agentes paralelos.
- **[evolução]** Unificado o estado operacional em `.cape/manifest.yaml` com `lifecycle_stage` (`fluid | hardening | production`, compartilhado com o **CAFE — Safe Evolving Vibe Coding**), `agentic_maturity` (`citizen | M0 | M1 | M2 | M3`) e `C13_ui_surface` (`none | analytical | glanceable`, delegando ergonomia visual ao **CASE**), eliminando arquivos de estado divergentes no ecossistema.
- **[meta]** Documentadas as fronteiras arquiteturais limpas do Context-Aware Agentic Engineering (CAAE) (`CAFE` → `SHAPE` → `CAPE` → `Concretizations` → `CASE`) em `ECOSYSTEM.md`. Códigos existentes preservados sem alteração.

### Revisão 2026.5 (2026-08-30)

- **[evolução]** SBOM promovido de concretização final do Security by Design a princípio Tier 2 próprio **`CAPE-T2-11` Transparência de Cadeia de Suprimentos** (neutro em tecnologia: "declare de que seu sistema é construído"), com **SBOM** e **AI-BOM / ML-BOM** como concretizações datáveis. `CAPE-T2-09` atualizado para referenciá-lo.
- **[evolução]** Nova prática Tier 3 **`CAPE-T3-06` Mapa de Repositório Legível por Máquina** — grafo de código/dependências como contexto de navegação do agente; implementa Divulgação Progressiva no nível do repositório. Toolchain mantido fora do escopo de princípio.
- **[evolução]** Novo guardrail **`CAPE-G-08` Integridade do Bill-of-Materials** — o agente não deve adicionar componentes não declarados ou alucinados; BOM regenerado e diferenciado como parte da verificação.
- **[meta]** Nota de escopo da Parte III esclarecida: **CAPE4AI = agentes como construtores**; software que *contém* IA é governado pelos tiers principais (Transparência de Cadeia de Suprimentos, Security by Design, Verificabilidade).
- **[meta]** Referências: adicionadas as entradas de Transparência de Cadeia de Suprimentos e Mapa de Repositório Legível por Máquina. Códigos `T2-11`, `T3-06`, `G-08` alocados append-only.

### Revisão 2026.4 (2026-07-29)

- **[meta]** Adicionados **códigos de referência estáveis** (`CAPE-<seção>-<número>`) a toda entrada em toda tabela (Tiers 1-3, Guardrails, Estratégias, Proibições), com uma regra de alocação (append-only, sem reciclagem) descrita em uma nova subseção **Códigos de referência**.

### Revisão 2026.3 (2026-07-22)

- **[correção]** Zero Trust sai do Tier 1 e se funde em **Security by Design (Tier 2)**, que agora incorpora o modelo Zero Trust como eixo de postura. O núcleo universal (rejeitar entrada não confiável) permanece via Tier 1 · Fail Fast + Encapsulamento.
- **[correção]** **Observabilidade** desce do Tier 1 para o Tier 2 (condicional a sistemas que rodam sem supervisão direta).
- **[correção]** Tier 1 deixa de afirmar "sempre, sem exceção"; agora **restringe a universalidade ao domínio de concepção do princípio**.
- **[evolução]** Concretização de Observabilidade: "três pilares" → **eventos estruturados de alta cardinalidade (OpenTelemetry)**; três pilares como caso especial.
- **[evolução]** Legibilidade: a concretização se torna conceitual (código autoexplicativo; nomenclatura intencional); *Clean Code* vira um ponteiro em Referências.
- **[evolução]** CAPE4AI · Verificação Antes da Geração: adiciona a exigência de um **critério fora da propriedade do agente** (contra *reward hacking*) e o menu de mecanismos (a-d).
- **[evolução]** CAPE4AI: reposicionado como **conteúdo para um AGENTS.md**, não um novo formato/categoria. Nota datada adicionada.
- **[correção]** Referências: RFC 7231 → **RFC 9110** (idempotência); + **RFC 9413** (robustez); *Building Evolutionary Architectures* **2ª ed. (2023)**; adicionado **CUPID** como contraponto reconhecido.
- **[meta]** Versionamento migrado de semver (v0.6) para **CalVer (revisão 2026.3)**; seção **Postura de revisão** adicionada; nota "concretizações são datáveis por design" adicionada à Nota de modelagem.

> Histórico anterior: revisões pré-CalVer (v0.1–v0.6) antecederam a migração para CalVer na revisão 2026.3.
