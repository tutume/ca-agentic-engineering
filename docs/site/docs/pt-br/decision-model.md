# CAPE — Modelo de Decisão (destilação para auditoria)

Checklist autossuficiente para rodar a auditoria sem abrir `CAPE.md`. Para a definição completa, o raciocínio e as referências de cada item, consulte `CAPE.md` (Divulgação Progressiva — carregue apenas a seção necessária).

Formato: **gatilho → princípio → o que verificar**.

---

## Tier 1 — Obrigatório (sempre verificar)

Universal dentro do escopo de design do princípio. Violação sem justificativa = dívida técnica.

| Código | Princípio | O que verificar |
|---|---|---|
| `CAPE-T1-01` | **Simplicidade** (KISS) | Menor número de partes móveis. Há "esperteza" onde o óbvio bastaria? Abstração sem uso real? |
| `CAPE-T1-02` | **Legibilidade** | Código autoexplicativo. Nomes explicam o comportamento. Um comentário explicando *o quê* (não *por quê*) = sinal para refatorar. |
| `CAPE-T1-03` | **Fonte Única da Verdade** (DRY/GitOps) | Cada pedaço de conhecimento (lógica, config, estado) em um único lugar versionado. **Artefatos derivados** (código gerado, visões projetadas, regras transpiladas de agentes) nunca editados à mão — não-divergência verificada via diff de regeneração ou checksums. |
| `CAPE-T1-04` | **Baixo Acoplamento e Alta Coesão** (SOLID) | Cada módulo tem uma responsabilidade; depende de abstrações, não implementações. Módulos-deus, dependências cruzadas? |
| `CAPE-T1-05` | **Encapsulamento / Information Hiding** | Contrato estável exposto; implementação oculta. Uma mudança interna vaza para consumidores? |
| `CAPE-T1-06` | **Fail Fast** | Erros via exceção, não um código de retorno ignorável; sem `null` como resultado válido. **Núcleo universal de segurança:** entrada não confiável é validada/rejeitada, não propagada. |
| `CAPE-T1-07` | **Verificabilidade por Design** | Código testável por construção. Se um módulo não é testável, o design está errado (não os testes). |

## Tier 2 — Condicional (verificar somente se o gatilho estiver presente)

Poderosos, destrutivos fora de contexto. Aplicar sem gatilho é, em si, um achado.

| Código | Princípio | Gatilho (quando se aplica) | O que verificar |
|---|---|---|---|
| `CAPE-T2-01` | **Extensibilidade sem Modificação** (OCP/LSP; composição) | Projetando hierarquias/componentes reutilizáveis | Estende sem alterar código existente? Composição preferida sobre herança profunda? |
| `CAPE-T2-02` | **Alinhamento de Domínio** (DDD) | Fluxos de negócio complexos | Limites/linguagem espelham o domínio? **Cuidado:** sem limites claros vira monólito distribuído — prefira um monólito modular. |
| `CAPE-T2-03` | **Independência de Ambiente** (12-Factor) | Web app / API cloud-native | Config no ambiente; deps declaradas/isoladas; processos sem estado; paridade dev/prod. |
| `CAPE-T2-04` | **Observabilidade** | Roda sem supervisão direta | Estado interno inferível a partir de saídas externas sem alterar código. Eventos estruturados de alta cardinalidade (OTel). |
| `CAPE-T2-05` | **Resiliência por Design** | Distribuído / dependências externas | Tolera falha parcial. Timeouts explícitos, retry com backoff, circuit breaker, degradação graciosa. |
| `CAPE-T2-06` | **Idempotência** | Filas, retries, APIs, distribuído | Reexecutar não duplica efeitos nem corrompe estado. Chaves de idempotência? |
| `CAPE-T2-07` | **Reversibilidade de Decisões** | Antes de uma decisão de alto custo de reversão | Porta de duas mãos preferida quando há incerteza. Antipadrão: tratar uma decisão Tipo 2 como Tipo 1. |
| `CAPE-T2-08` | **Contratos Explícitos e Versionados** | Expõe APIs; múltiplos serviços/times compartilham dados | Schema-first; mudança que quebra compatibilidade é sinalizada (SemVer); menor espanto (POLA). |
| `CAPE-T2-09` | **Security by Design (Zero Trust)** | Superfície de rede / produção / dados de terceiros | Negar por padrão; autenticar/autorizar/privilégio mínimo em toda fronteira; modelagem de ameaças shift-left. |
| `CAPE-T2-10` | **Desacoplar Deploy de Release** | Versões coexistem / risco de release precisa ser controlado | Deploy ≠ release. Feature flags de curta duração; rollback instantâneo. |
| `CAPE-T2-11` | **Transparência de Cadeia de Suprimentos** | Distribui para terceiros / regulado / compõe componentes não definidos pela sua fonte (modelos treinados, serviços de terceiros, skills externas de agentes/servidores MCP) | Inventário versionado e legível por máquina do que o sistema é construído, com proveniência + hashes de integridade + licenciamento, regenerado no build. SBOM (CycloneDX/SPDX) para código; AI-BOM / ML-BOM para componentes de modelo/dataset/prompt/skill/MCP. |

## Tier 3 — Opcional (recomendar, nunca exigir — exceto quando promovido por C12)

| Código | Item | Tipo | Contexto |
|---|---|---|---|
| `CAPE-T3-01` | **YAGNI** | Heurística | Não implemente antes de ser necessário, quando o custo antecipado > benefício imediato. |
| `CAPE-T3-02` | **Otimização Tardia** | Heurística | Meça antes de otimizar. Funcionar → correto → rápido. |
| `CAPE-T3-03` | **Integração Contínua** | Prática | Opcional em `S0`; **promove-se a requisito condicional em `S1`/`S2`** com colaboradores/agentes paralelos (trunk-based, branches/worktrees < 24h). |
| `CAPE-T3-04` | **ADRs** | Prática | Opcional em `S0`; **promove-se a requisito condicional para decisões Tipo 1 (irreversíveis) e breaking changes (`!`) em `S1`/`S2`**. |
| `CAPE-T3-05` | **Boy Scout Rule** | Heurística | "Deixe mais limpo do que encontrou." Desencorajada em incidentes críticos. **Proibida para agentes de IA.** |
| `CAPE-T3-06` | **Mapa de Repositório Legível por Máquina** | Prática | Desnecessário em `S0` (< 30 arquivos). **Promove-se a requisito condicional com agentes de IA (`C9`) em `S1` (índice estrutural) e `S2` (grafo semântico de dependências)** para localizar raio de impacto sem ler a árvore inteira. |

---

## CAPE4AI — Guardrails obrigatórios (se agentes de IA editam o repositório)

Verifique presença nos instruction targets dos agentes em uso (instruções nativas sempre-ativas ou `AGENTS.md`) e conformidade.

| Código | Guardrail | O que verificar |
|---|---|---|
| `CAPE-G-01` | **Verificação Antes da Geração** | Agente escreve um teste → prova que falha → implementa → prova que passa. **Critério de aceitação NÃO está sob propriedade exclusiva do agente** (anti reward-hacking). Mecanismos, do mais forte ao mais leve: (a) testes de propriedade humana fora do diretório editável (CODEOWNERS); (b) agente juiz separado; (c) testes de propriedade/aleatórios; (d) oráculo externo (schema/tipo/contrato). |
| `CAPE-G-02` | **Determinismo de Escopo** | Escopo estritamente limitado ao prompt. Nada fora do exigido é tocado. (inversão da Boy Scout Rule) |
| `CAPE-G-03` | **Contratos Sobre Convenções** | Apoia-se em tipagem estática / OpenAPI / schema. Não adivinha intenção. Sem contrato → solicita sua criação antes de prosseguir. |
| `CAPE-G-04` | **Divulgação Progressiva** | Não lê diretórios massivos às cegas. Leitura direcionada do contexto necessário. |
| `CAPE-G-05` | **Autorização Explícita** | Pausa e pede confirmação humana antes de um comando destrutivo, deploy, ou mudança de ambiente. |
| `CAPE-G-06` | **Auditabilidade de Ação** | Log estruturado de todo arquivo alterado, decisão e raciocínio (≈ mensagem de commit gerada + PR). |
| `CAPE-G-07` | **Idempotência por Padrão** | Operações seguras para reexecutar. Incerto sobre o estado → verifica antes de escrever. |
| `CAPE-G-08` | **Integridade do Bill-of-Materials** | Nenhuma dependência, modelo, dataset, serviço de IA externo ou capacidade de agente (skills, rules, servidores MCP) introduzida sem uma entrada de BOM/lockfile declarada e revisável por humano (com versão/checksum) na mesma mudança. Sem nomes de pacotes inventados. BOM regenerado e diferenciado como parte da verificação. |

**Precedência em conflito:** Autorização Explícita › Verificação Antes da Geração › Determinismo de Escopo › Contratos › Divulgação Progressiva.

## CAPE4AI — Estratégias condicionais

| Código | Estratégia | Quando |
|---|---|---|
| `CAPE-E-01` | **Imitação Sobre Abstração** | Dentro de um framework existente, imita padrões; usa um componente já existente. (Não abstrai entre domínios distintos.) |
| `CAPE-E-02` | **Código Bruto vs. Bibliotecas** | CRUD simples: código bruto. Lógica complexa/evolutiva (ORM): biblioteca. **Cripto: nunca do zero (Lei de Schneier).** |
| `CAPE-E-03` | **Entregas de Saída Rígidas** | Saída estruturada: JSON para máquina-a-máquina; markdown estruturado para revisão humana. Nunca um resumo conversacional. |

## CAPE4AI — Proibições

| Código | Proibição | Motivo |
|---|---|---|
| `CAPE-X-01` | **Não usar a Boy Scout Rule** | Nunca "limpar" código não relacionado, linting adjacente, ou renomeações fora do escopo. |
| `CAPE-X-02` | **Não fazer DRY prematuro** | Não extrair lógica entre domínios distintos. Duplicação leve > dependência acoplada/alucinada. |
| `CAPE-X-03` | **Não engolir erros** | Sem contexto ou um comando falhou → falhar ruidosamente e parar. Nunca adivinhar um caminho alternativo. |
