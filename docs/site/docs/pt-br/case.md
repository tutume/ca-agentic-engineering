# CASE — Context-Aware Surface Engineering

- **revisão**: 2026.3
- **status**: experimental
- **autor**: @tutume
- **criado**: 2026-09-10
- **revisado**: 2026-12-22

> CASE é um framework de **princípios** de superfície de interface, fundamentado em ergonomia visual humana, teoria da carga cognitiva e física óptica. A tese central: **o contexto dita a superfície**. Iluminância do ambiente, duração da operação, distância focal e densidade de informação têm precedência absoluta sobre tendências estéticas. Polaridades puras de preto e branco cansam a visão; as superfícies precisam ser calibradas perceptualmente para sustentar fluxos analíticos prolongados.

O CASE é **datado por design**. Ele é versionado por calendário (CalVer, revisão `YYYY.N`) para reconhecer que telas, padrões de ciência das cores e a pesquisa em fisiologia visual continuam evoluindo.

Cada entrada tem um **código estável** (`CASE-<seção>-<número>`), para ser citada sem ambiguidade em ADRs, governança de design system e revisões de código de interface. Os tokens canônicos do W3C Design Tokens Community Group (**DTCG 2025.10**) ficam em [`tokens/case.tokens.json`](https://github.com/tutume/ca-agentic-engineering/blob/main/frameworks/case/tokens/case.tokens.json) e são verificados de forma determinística por [`capability/case_lint.py`](https://github.com/tutume/ca-agentic-engineering/blob/main/frameworks/case/capability/case_lint.py).

---

## Parte 0 — Fundamentos de arquitetura

* **WCAG 2.2 como piso verificado:** todo par de texto e superfície é medido pela razão de contraste da WCAG 2.2 (SC 1.4.3, 1.4.6 e 1.4.11), a referência para a qual apontam as leis e auditorias de acessibilidade. A razão tem limites conhecidos, sobretudo em superfícies escuras, por isso o CASE acrescenta restrições que ela não cobre: sem polaridades puras, elevação por degraus de luminância e acentos equiluminantes.
* **OKLCH em vez de sRGB / HSL:** os espaços de cor usuais não são perceptualmente uniformes (em HSL, por exemplo, amarelo puro e azul puro têm L = 50%, mas o brilho percebido difere muito). O CASE exige **OKLCH**, em que a luminosidade (L) corresponde diretamente ao brilho percebido em todos os matizes.
* **Modelo simétrico Selenized:** o CASE adota a lógica estrutural do **Selenized**, de Jan Warchoł, garantindo que a troca entre polaridade positiva e negativa preserve pisos equivalentes de contraste perceptual e a mesma hierarquia de papéis na tipografia, na estrutura e nos indicadores semânticos.
* **Rejeição de polaridades puras:** os extremos preto absoluto (`#000000`) e branco puro (`#FFFFFF`) provocam fotofobia, contração pupilar extrema ou halação (brilho em volta dos glifos causado pela dilatação da pupila em olhos astigmáticos). O CASE exige superfícies moderadas em todos os modos.

---

## Parte I — Tiers

### Tier 1 — Obrigatório (invariantes)

Invariantes visuais inegociáveis em qualquer superfície de software.

| Código | Princípio | Definição | Concretizado por |
|---|---|---|---|
| `CASE-T1-01` | **Contraste medido** | Todo texto, borda de controle e acento é medido contra cada superfície em que aparece. O texto nunca fica abaixo de 4.5:1; o texto primário mantém 7:1. | Razão de contraste WCAG 2.2 sobre a cor renderizada; 3:1 para o que não é texto. |
| `CASE-T1-02` | **Sem polaridades absolutas** | Nunca usar `#000000` como fundo sob texto claro, nem `#FFFFFF` sob texto preto puro. A luminância da superfície deve ter teto e piso para proteger a acomodação pupilar. | Bases escuras suaves (ardósia/carvão); bases claras quentes (papel/casca de ovo). |
| `CASE-T1-03` | **Estrutura cromaticamente neutra** | Elementos estruturais (bordas de tabela, divisores de célula, linhas de árvore) nunca devem competir visualmente com o dado principal. | Divisores decorativos de baixo contraste e variação sutil de luminância no lugar de linhas fortes. Uma borda necessária para identificar um controle continua exigindo 3:1. |
| `CASE-T1-04` | **Prioridade da acuidade foveal** | A densidade de informação nunca deve comprometer a massa crítica para identificar caracteres. Quanto menor a fonte, maiores devem ser o peso e o contraste perceptual. | Contraste relaxado de 3:1 só em tamanhos grandes (24px regular ou 18.66px negrito, WCAG 2.2); peso 400 ou maior em texto pequeno. |
| `CASE-T1-05` | **Uniformidade de luminância cromática** | Acentos semânticos de estado (sucesso, alerta, erro, informação) no mesmo plano funcional devem manter luminosidade perceptual (L) uniforme. | Derivação de tokens OKLCH equiluminantes em todos os matizes semânticos. |

---

### Tier 2 — Condicional (guiado pelo contexto)

Ativado por restrições de ambiente, hardware ou carga de trabalho.

| Código | Princípio | Quando aplicar | Concretizado por |
|---|---|---|---|
| `CASE-T2-01` | **Otimização de densidade de dados** | No desenho de aplicações analíticas de desktop, grades de dados ou consoles operacionais (sessões contínuas de mais de 1 hora). | Variação tonal de fundo (ΔL ≤ 0.04) no lugar de contornos de célula; cadência vertical compacta; zero elevação decorativa. |
| `CASE-T2-02` | **Resiliência à luz ambiente** | Quando a interface roda em dispositivo móvel, tela de campo ou ambiente com iluminação externa ou direta não controlada (> 2.000 lux). | Polaridade positiva (modo claro); 7:1 para texto primário e secundário; bordas de contêiner de alto contraste. |
| `CASE-T2-03` | **Equilíbrio circadiano e do entorno** | Quando o software opera continuamente entre dia e noite sem reconfiguração humana. | Ajuste da luminância da tela à iluminância do ambiente, e não ao relógio; eliminação dos espasmos do músculo ciliar. |
| `CASE-T2-04` | **Elevação por luminância, não por sombra** | Ao renderizar camadas de z-index (modais, menus, painéis flutuantes, tooltips) em superfícies escuras. | Incrementos sucessivos de luminosidade na pilha de superfícies; nenhuma sombra preta. |
| `CASE-T2-05` | **Atenuação cromática em bases escuras** | Ao exibir alertas, selos ou realce de sintaxe em superfícies escuras ou suaves. | Redução de croma (C) e aumento de luminosidade (L) em superfícies escuras, para evitar vibração óptica (cromoestereopsia). |
| `CASE-T2-06` | **Degraus de contraste configuráveis** | No monitoramento crítico de dados em que a acuidade visual de quem opera varia ou há astigmatismo severo. | Predefinições de contraste selecionáveis (`Soft`, `Standard`, `High-Contrast`) que governam os tokens estruturais e tipográficos. |

---

### Tier 3 — Opcional e heurísticas

Práticas especializadas e regras de bolso.

| Código | Item | Tipo | Contexto |
|---|---|---|---|
| `CASE-T3-01` | **Base de papel em primeiro lugar** | Heurística | Em interfaces dedicadas à leitura longa e contínua ou a documentação em markdown (> 2 horas). Bases quentes, de baixa refletância, como pergaminho. |
| `CASE-T3-02` | **Compensação de peso do motor de renderização** | Prática | Quando diferenças de suavização de fontes entre motores de texto (ex.: CoreText no macOS e FreeType no Linux) alteram o peso percebido em fundos escuros. |
| `CASE-T3-03` | **Estabilização de números tabulares** | Prática | Em interfaces com dados em tempo real, livros financeiros ou tabelas comparativas de métricas. Exige algarismos tabulares (monoespaçados) para evitar tremulação visual. |

---

## Parte II — Perfis operacionais por contexto

### Perfil A: fluxos analíticos densos (desktop corporativo / IDEs / grades)
* **Escopo operacional:** trabalho analítico contínuo (2 a 8 horas); distância de visualização fixa (50–70 cm); iluminância controlada (300–500 lux).
* **Invariante de superfície:** **Warm Light** como padrão; **Slate Dark** como secundário. Os dois modos precisam atender aos mesmos pisos de contraste do Perfil A: 7:1 para texto primário, 4.5:1 para secundário e terciário, 3:1 para bordas fortes e acentos.
* **Restrição ergonômica:** a delimitação entre registros e colunas deve se apoiar principalmente em degraus de luminância do fundo (ΔL ≤ 0.04), e não em espaçamento ou linhas escuras, reduzindo a fadiga de varredura ocular.

### Perfil B: painéis de consulta rápida e transitória (móvel / campo)
* **Escopo operacional:** consultas episódicas (10 a 60 segundos); distâncias de visualização variáveis (25–40 cm); ambiente muito instável (50 a mais de 50.000 lux).
* **Invariante de superfície:** **polaridade adaptativa à luz**, passando para polaridade positiva acima de 2.000 lux (`CASE-T2-02`).
* **Restrição ergonômica:** prioriza a resistência óptica ao ofuscamento em vez do conforto ocular de longo prazo. Exige 7:1 para texto primário e secundário e marcadores semânticos saturados, para reconhecimento imediato num relance.

---

## Parte III — Proibições (antipadrões)

Restrições negativas obrigatórias. Infrações devem reprovar revisões de interface e auditorias de acessibilidade.

| Código | Proibição | Justificativa de engenharia |
|---|---|---|
| `CASE-X-01` | **NÃO combinar `#000000` puro com `#FFFFFF` puro** | Provoca halação extrema e pós-imagens na retina, cansando a vista de quem tem astigmatismo. |
| `CASE-X-02` | **NÃO aprovar contraste no olho** | Uma paleta que parece boa em uma tela calibrada falha em outra. O contraste precisa ser medido pelo linter. |
| `CASE-X-03` | **NÃO usar sombra preta em superfícies escuras** | Sombras são opticamente invisíveis em fundos escuros. A elevação em temas escuros deve ser expressa somente por degraus de luminância da superfície (`CASE-T2-04`). |
| `CASE-X-04` | **NÃO transmitir estado apenas pelo matiz** | Deficiências de visão de cores e o ofuscamento do ambiente apagam a distinção de matiz. Todo estado semântico deve combinar cor com forma, ícone ou tipografia explícita. |
| `CASE-X-05` | **NÃO usar primárias opostas saturadas em superfícies escuras** | Pares saturados vermelho-azul ou verde-vermelho em planos escuros causam cromoestereopsia (o cristalino não consegue focar os dois comprimentos de onda ao mesmo tempo), com dor de cabeça e visão borrada. |
