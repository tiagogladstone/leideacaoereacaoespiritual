# 02 - Plano Mestre: o Interfone Primeiro, com enxertos

> **Data:** 11/12/2026.
> **Base:** o plano vencedor do torneio de cinco planos estratégicos ("Interfone Primeiro", média 7,67), com enxertos dos outros quatro. Cada enxerto traz a etiqueta **[enxerto: plano]**; as correções que os juízes pediram trazem **[correção: juiz]**.
> **Insumos lidos:** `historico/diagnostico-2026-12/00 - Mapa do Projeto.md`, `pesquisa/pensadores/00 - Pensadores x Perguntas do Projeto.md`, `pesquisa/intersecoes/00 - Interseções - respostas que já existem.md`, `pesquisa/ideias-ia/00 - Top ideias com IA.md`, `pesquisa/pesquisa-tci.md` §4, as três avaliações `1b` (`historico/diagnostico-2026-12/`), `historico/diagnostico-2026-12/1c - desenho-time-saberes.md`, `memory/decisoes.md`, `memory/pendentes.md` e a skill `.claude/skills/time-saberes/` (em criação).
> **Contas:** as contas novas deste documento (poder, limites de ε, fronteira final, injeção) foram refeitas em Python nesta sessão e estão marcadas como **conta própria**. O ε de referência é ~1e-4 por bit (PEAR) e ~1e-5 (ordem do consórcio PortREG).
> **Nada aqui é resultado.** É plano. Nenhum dado foi coletado ainda.

---

## Sumário

1. [Tese](#1-tese)
2. [Por que este caminho](#2-por-que-este-caminho)
3. [O primeiro experimento, pronto para pré-registrar](#3-o-primeiro-experimento-pronto-para-pré-registrar)
4. [Fases e pontos de decisão](#4-fases-e-pontos-de-decisão)
5. [Manter, mudar, cortar](#5-manter-mudar-cortar)
6. [A interseção no método](#6-a-interseção-no-método)
7. [Riscos de autoengano e neutralização](#7-riscos-de-autoengano-e-neutralização)
8. [Agentes e skills](#8-agentes-e-skills)
9. [Decisões que só o dono pode tomar](#9-decisões-que-só-o-dono-pode-tomar)
- [Anexo: ranking dos 5 planos](#anexo-ranking-dos-5-planos)

---

## 1. Tese

1. **O interfone é um canal binário com ruído.** O melhor jeito de testá-lo é fazer uma pergunta cuja resposta ninguém conhece ainda, nem o dono: o valor da rodada futura do beacon drand. Assim, o nulo é exato (50%), nenhum defeito da fonte de bits consegue fabricar acerto e não é preciso nenhum humano na sala.
2. **Começar com o que já existe na mesa.** Como o gabarito é externo e futuro, qualquer fonte física barata serve para a primeira resposta, inclusive o **microfone do Mac** **[enxerto: mínimo]**. A primeira leitura sai em cerca de 1 semana, com R$ 0 de compra. O RNG comercial chega depois e dá poder para a escala menor do efeito. O REG-Schumann só volta se um resultado pedir uma propriedade que só ele tem.
3. **Perguntar primeiro "de que tipo é o efeito".** Os modelos em disputa são: por bit, por meta ou sentido, por decisão (DAT), por correlação (Lucadou) e artefato. Cada um deixa uma marca diferente, e cada fase troca uma única alavanca (fonte, operador, sentido) segundo uma árvore de decisão escrita antes **[enxerto: sinal]**.
4. **A codificação só entra quando houver o que codificar.** Codebook fixo, pilotos, Hadamard, SPRT e redundância entre fontes ficam para depois de existir um ε maior que zero.
5. **A IA é o porteiro, o redator, o condutor e o auditor. Nunca é o juiz.** Quem decide se houve sinal é sempre uma conta com nulo exato, congelada antes e aberta uma única vez.

---

## 2. Por que este caminho

### 2.1 Placar dos juízes

Três juízes avaliaram cada plano: **velocidade** (tempo e custo até a primeira resposta), **informação** (quanto o resultado decide, rigor estatístico) e **visão** (fidelidade ao interfone e à tese da interseção).

| # | Plano | Velocidade | Informação | Visão | Média |
|---|---|---|---|---|---|
| 1 | **Interfone Primeiro** (`interfone`) | 7,5 | 7,0 | 8,5 | **7,67** |
| 2 | O mínimo e o mais rápido (`minimo`) | **9,0** | 6,5 | 7,0 | 7,50 |
| 3 | Engenharia de sinal (`sinal`) | 7,0 | **8,5** | 6,5 | 7,33 |
| 4 | IA em escala (`ia-escala`) | 6,0 | 7,5 | 8,0 | 7,17 |
| 5 | As tradições ditam o método (`tradicoes`) | 4,5 | 5,0 | **9,0** | 6,17 |

### 2.2 Por que o vencedor é a base

- **É o único que caminha de verdade até o interfone.** Ele vai do bit à mensagem: Caixa Postal, código Hadamard, pilotos, SPRT com saída "não sei" e taxa de informação em bit/h como critério.
- **Tem um primário único, com n fixo e controles que custam pouco.** O RNG testemunha e os *time slides* dão o nulo empírico com os defeitos reais do hardware. A troca oculta das fontes (teste de Wood) entra na replicação.
- **A árvore de decisão já vem escrita**, e os braços humanos estão pré-registrados desde já, para que nenhum deles vire resgate *ad hoc* depois de um nulo.

### 2.3 O que os juízes apontaram no vencedor e como este plano corrige

| Falha apontada | Juiz | Correção neste plano |
|---|---|---|
| O tempo até a resposta depende de importar 2 TrueRNG | velocidade | Começa com o microfone do Mac **[enxerto: mínimo]**. O TrueRNG vira a fonte da F2, e o microfone vira a testemunha. Basta 1 TrueRNG. |
| "A rodada R+10 terá **número** par?" é ambíguo: o número da rodada é conhecido | informação, visão | O alvo é o **bit menos significativo do campo `randomness`** da rodada, com a assinatura verificada. |
| Buraco entre fracasso (Z < 1,0) e sucesso (Z ≥ 2,576) | informação | Três zonas definidas pelo **limite superior de ε**, e a zona cinzenta tem uma ação já escrita (seção 3.9). |
| O teto de ε (~2,6e-5) não alcança a escala do PortREG (~1e-5) | informação | A F1 com microfone fecha a escala do PEAR. A F2 com TrueRNG, a 10⁷ bits por ciclo, tem 99% de poder para ε = 1e-5 em 7 dias (conta própria). |
| A célula de 10³ bits é decorativa | informação | Sai. Entram os **prefixos aninhados** e o **N oficial sorteado** **[enxerto: sinal]**. |
| Não há braço de PK com direção conhecida | informação | Entra o braço **PEDIDO** **[enxerto: mínimo]**. |
| As tradições quase não entram no primeiro experimento; a chamada é genérica | visão | Banco congelado de chamadas, com citação conferida, em rodízio entre tradições **[enxerto: sinal, ia-escala]**, escrito pelo time de saberes. |
| A Lei de Ação e Reação moral está ausente (falha comum a 4 dos 5 planos) | visão | **Trilha M** paralela **[enxerto: tradições]** (seção 4.7). |

---

## 3. O primeiro experimento, pronto para pré-registrar

**Nome:** *Interfone v0: o Porteiro com microfone.*
**Estado:** especificação para o pré-registro no OSF. O texto final do OSF é do `metodologo-reg` e passa pelo `auditor-de-sinal` antes da publicação.

### 3.1 Pergunta

Um canal aberto, sem nenhum humano presente, em que se publica uma chamada ao "outro lado", produz bits físicos que se desviam na direção do alvo do ciclo? O alvo é desconhecido de todos no momento da geração.

### 3.2 O ciclo (1 por minuto, 24 h por dia, sem humano)

1. **Lacre de abertura.** O daemon lê a última rodada drand já publicada (R0) e grava no log: número do ciclo, R0 e hora. A rodada-alvo é **R\* = R0 + 20**, ou seja, ~60 s no futuro (a quicknet sai a cada 3 s). Parâmetros: `config/parametros-porteiro.json`, blocos `ciclo` e `rodada_alvo` (inclui a idade máxima de R0, proposta) e, para a correspondência entre o ciclo do daemon e o ciclo do calendário, `calendario_datas`.
2. **Condição.** O daemon sorteia a condição, a direção ou a polaridade, o texto e a marca de injeção com o gerador criptográfico do sistema e grava no log só o **registro trancado com a trava de tempo do drand** (tlock), cifrado para uma rodada de liberação futura fixada no pré-registro, e o compromisso (hash com nonce) desse registro. Ninguém tem a chave: o registro só decifra depois que a rede drand publica a assinatura daquela rodada. Mecanismo em §7.1 **[enxerto: ia-escala; corrigido em 11/dez/2026, auditoria do S3: o HMAC com semente sai, porque a semente teria de ficar legível na máquina; rodada 4: a trava de tempo substitui a chave do guardião, porque quem tivesse a chave saberia o s de cada ciclo durante a coleta]**.
3. **Chamada.** Nos braços com chamada, um texto do **banco congelado** (seção 3.4) fica aberto durante a geração, só na memória do processo do daemon. O texto traz a direção (PEDIDO) ou a pergunta (PERGUNTA). No log entra só o registro cifrado, antes de qualquer bit (§7.1).
4. **Geração.** 10⁶ bits do bit menos significativo de cada amostra do microfone, a 48 kHz (~21 s), só na memória do daemon. Só o **bloco bruto** é gravado, e gravado **cifrado com uma chave efêmera do ciclo**, sorteada pelo daemon e mantida só na memória **[rodada 3 da auditoria do S3]**. A saída XOR não é gravada: ela é função fixa do bruto, xᵢ = bᵢ ⊕ mᵢ, com mᵢ = 1 nas posições pares (contando de 0), ou seja, máscara 1010…, e quem a calcula é o analisador a partir do bruto selado (3.6).
5. **Selo.** Entram no log com hash encadeado, num único registro: o SHA-256 do bloco bruto, o resultado dos health tests do ciclo, o registro cifrado de fim de ciclo (§7.1 item 3) e a chave efêmera do bloco, em claro. A cabeça da cadeia vai ao calendário do OpenTimestamps. Tudo isso tem de acontecer **antes** do horário de R\*, que é determinístico: horário(R) = gênese + período × (R − 1), com período de 3 s, a mesma fórmula do drand e de `config/parametros-porteiro.json` (`rodada_alvo.horario_rodada`; a rodada 1 cai na gênese). **Nenhum dado derivado dos bits do ciclo (bloco, contagens, health tests, taxa) fica legível fora da memória do daemon antes do selo** **[rodada 3 da auditoria do S3]**. Motivo: se os bits ficassem legíveis antes do selo, quem soubesse o s de um PEDIDO poderia interromper o ciclo quando s·d < 0 e tirá-lo do primário; com 86 descartes assim, o nulo cruza 2,576 em ~34% das vezes (3.6, regra das lacunas; conta própria, saída do script, seção 12).
6. **Placar (script fixo, só na abertura).** O script baixa R\*, verifica a assinatura BLS e calcula o alvo.

**Regra automática de rejeição:** o placar descarta qualquer ciclo cujo selo não seja anterior ao horário de R\* **[enxerto: mínimo]**.

### 3.3 Braços

| Braço | Fração | O que acontece | Alvo do ciclo (s = +1 ou −1) | Pergunta que responde |
|---|---|---|---|---|
| **PEDIDO** **[enxerto: mínimo]** | 30% | A chamada pede que os bits pendam para 1 ou para 0. A direção é sorteada pelo daemon e gravada cifrada (§7.1). | A direção pedida | Alguém atende? É o PK na forma em que o PEAR mediu. |
| **PERGUNTA** (base do vencedor) | 30% | A chamada pergunta: "o bit final do valor da rodada R\* será 1?". A polaridade é sorteada: em metade dos ciclos, "sim" é a maioria de 1; na outra, a maioria de 0. | O bit de R\* | Lá se sabe algo que cá não se sabe? |
| **SILÊNCIO** | 25% | Nenhuma chamada. Mesmo processamento e mesmo alvo calculado. | Uma direção sorteada e oculta | O convite importa? |
| **PRNG** | 15% | Chamada, mas os bits vêm de um PRNG com semente comprometida | Como em PEDIDO e PERGUNTA | É uma condição com hipótese própria, não um zero garantido (lição de Barušs 2007). |

Em todos os braços, a fonte imperfeita só aumenta a variância: como o alvo é independente dela, o viés não vira acerto. Frações e sorteio: `config/parametros-porteiro.json`, blocos `bracos` e `alvo`.

### 3.4 O banco de chamadas **[enxerto: ia-escala, sinal, tradições]**

- São ~40 textos, escritos **antes** pelo time de saberes (`curador-da-tese` com `espiritismo`, `abraamico`, `oriente` e `pesquisa-psiquica`), com citação conferida no acervo de `fontes/`.
- Tradições em rodízio balanceado:
  - evocação no molde kardecista, como **convite aberto, sem chamar mortos pelo nome** (P10, recepção cristã);
  - salmo e oração cristã sem evocação (Dt 18; Catecismo §§ 2116-2117);
  - mantra ou fórmula budista ou vedanta;
  - chamada laica ("quem puder ouvir").
- **Pontos de Umbanda só entram se forem escritos ou autorizados por praticantes**, nunca simulados (`religiao.md` §11).
- O banco recebe hash e entra no pré-registro. Nenhum texto é gerado ao vivo na fase confirmatória: a geração ao vivo e a mutação ficam para a Evocação Evolutiva (F4).
- O modelo usado para redigir o banco é o Claude Sonnet 5.5. O custo é de poucos dólares, uma única vez.
- **Na fase do microfone não há TTS nem nenhum som de saída**, porque o microfone é a fonte de bits.

### 3.5 Kit

| Item | Custo | Observação |
|---|---|---|
| O Mac que já existe, ligado 24/7 (`caffeinate`, sem repouso) | R$ 0 | Raspberry Pi opcional, mais tarde |
| Microfone embutido como fonte de ruído | R$ 0 | Plano B: sensor da webcam no escuro. **A ANU não serve como fonte de bits**: com 10⁶ bits por ciclo seriam ~US$ 440/dia **[correção: velocidade]**. Ela fica só para sorteios. |
| TrueRNG v3 (1 unidade), para a F2 | ~US$ 40-99 + frete e importação **[preço e prazo não confirmados]** | Encomendar já é decisão do dono (seção 9) |
| drand quicknet, OpenTimestamps, OSF | grátis | |
| API do Claude | ~US$ 5, uma vez (banco) | No Porteiro, US$ 0 por ciclo, porque o banco é congelado |

**Software:** Python (`sounddevice`, `requests`, `opentimestamps-client`, `cryptography`), um cliente drand com verificação de assinatura e log em JSONL com hash encadeado. São cerca de 300 linhas, mais o analisador validado.

### 3.6 Estatística primária (uma só)

> **Corrigido em 11/dez/2026 (contradição achada no teste S3).** A versão anterior mandava usar como p oficial "o maior entre o p normal e o p por 1.000 time slides" e decidia as zonas pelo Z. As duas regras não cabiam juntas: com B time slides, o menor p empírico possível é 1/(B+1) ≈ 1 × 10⁻³, e a olhada pede p ≤ 3,2 × 10⁻⁵, então a olhada nunca cruzaria, nem com o efeito do PEAR. A correção decide por um Z só, calculado com a **maior** de quatro estimativas de variância (proposta P1 do `metodologo-reg`, caso M2). Contas: `analises/poder/regra_decisao_f1.py`, semente 20261211, saída em `analises/poder/regra_decisao_f1.saida.txt` (conta própria).

- **Por ciclo:** d = (uns − n/2) na saída XOR, com n = 10⁶ bits, e s = +1 ou −1 conforme o alvo do ciclo (seção 3.3: em PEDIDO, a direção pedida, sorteada pelo daemon e cifrada, §7.1; em PERGUNTA, o bit de R\* combinado com a polaridade sorteada).
- **A hipótese e o alvo se referem à saída XOR** **[corrigido em 11/dez/2026, auditoria do S3]**, como no REG do PEAR (máscara alternada contra deriva; `docs/4-referencias/Artigos/01 - Construction and Use of REGs.md`). **O analisador deriva a saída XOR do bloco bruto selado, xᵢ = bᵢ ⊕ mᵢ com mᵢ = 1 nas posições pares (3.2 passo 4), e não lê nenhum arquivo XOR** **[rodada 3 da auditoria do S3]**: assim, um defeito num caminho XOR separado (inversão em todo PEDIDO, fase da máscara tirada de s) não chega ao primário, e o controle do injetor sobre o bruto (3.9) cobre o único caminho que existe. Um viés uniforme no bit bruto, na direção de s, se cancela no XOR, porque metade das posições inverte o bit. Esse efeito **não é testado pelo primário, por construção**. Quem olha o bloco bruto é a secundária S8 (3.7), que não muda a zona.
- **Ciclos que entram:** todos os ciclos PEDIDO e PERGUNTA com fonte física que passam nas regras prévias (selo anterior a R\*, assinatura drand verificada, health tests aprovados) e **não** são injetados (3.8). M é o número desses ciclos. A validade de cada ciclo (health tests e horário do selo) fica fixada no próprio selo; **depois do selo, nenhuma causa tira um ciclo do primário** **[rodada 3 da auditoria do S3]**. Um ciclo selado cujo bloco falte ou não confira na abertura torna o resultado Inválido (artefato) (3.9).
- **Primário:** S = Σ sᵢdᵢ e **Z_dec = S / √V_dec**. A hipótese é única: o desvio acompanha o alvo do ciclo.
- **Variância de decisão [correção: informação; corrigido em 11/dez/2026 (contradição achada no teste S3)].** V_dec = **max(V_bin, V_SIL, V_rand, V_TS)**:
  - V_bin = M·n/4, a variância de uma fonte ideal. É o piso: impede que um ε_sup saia mais estreito do que uma fonte perfeita permitiria;
  - V_SIL = M × (média de d² nos ciclos SILÊNCIO), a variância da fonte sem chamada;
  - V_rand = Σ dᵢ² nos próprios ciclos primários. Com alvos que são moedas justas e independentes da fonte, é a variância exata de S dados os d. Cobre o caso em que os ciclos com chamada têm variância maior que os de SILÊNCIO (por exemplo, atividade do daemon que só acontece quando há chamada), que V_SIL não vê;
  - V_TS = média de S_k² sobre **todos os deslocamentos circulares** k = 1, …, M − 1 da sequência de alvos em relação aos blocos (time slides). São ~8.466 deslocamentos no fim. Cobre estrutura serial na sequência de alvos (por exemplo, um bug de derivação que repete alvos) somada à deriva lenta da fonte, que V_rand não vê.
  - conjuntos de ciclos de cada variância e ordem da sequência na V_TS: `config/parametros-porteiro.json`, bloco `regra_decisao` (proposta do `metodologo-reg`, rodada 1 da revisão do arquivo de parâmetros).
- **Por que isso controla o falso positivo.** Sob H0, com os alvos independentes da fonte, S/√V_rand segue N(0,1) dados os d, qualquer que seja a autocorrelação do microfone. Como V_dec ≥ V_rand, Z_dec ≤ S/√V_rand sempre que S > 0, então P(Z_dec ≥ c) ≤ P(S/√V_rand ≥ c) ≈ 1 − Φ(c). No Monte Carlo do nulo, a taxa de Z_dec ≥ 2,576 ficou entre 0,0030 e 0,0058 em todos os cenários, contra 0,00500 nominal **[rodada 5: fronteira 2,576]**. O erro padrão do Monte Carlo muda por escala **[corrigido em 11/dez/2026, auditoria do S3]**: ≈ 0,0005 na escala final (20.000 experimentos por cenário), ≈ 0,0002 na escala reduzida de 1 dia (100.000; M ≈ 847, só teste da estatística, sem papel na decisão) e ≈ 0,0013 no cenário de alvos repetidos em pares, o único em que a V_TS pesa, que rodou **só na escala de 1 dia** e com 3.000 experimentos (a V_TS no fim custa O(M²) por experimento; o exame da T-157 roda esse cenário na escala final, com FFT). O valor mais alto (0,0058, escala final) está a ~1,6 EP; o cenário ideal e o de variância 4× diferem só pela escala, à qual S/√V_rand é invariante, e mesmo assim deram 0,0050 e 0,0060 nessa estatística, o que mostra o tamanho do ruído. Já o Z com V_SIL sozinho chegou a ~3,5% quando os ciclos com chamada têm o dobro da variância, o Z com M·n/4 chegou a ~10% com variância 4× maior, e o Z com V_rand sozinho chegou a ~3% com alvos repetidos em pares, caso que só a V_TS pegou (conta própria; saída do script, seção 4).
- **O que não decide:** o p empírico dos time slides é reportado como diagnóstico e nunca decide. Um erro padrão relativo de 10% no p da fronteira final (p ≈ 0,005) pede ~19.910 slides, e o fim tem só ~8.466 deslocamentos circulares distintos (conta própria, saída do script, seção 3). Por isso **nenhum p empírico entra na decisão**, e o número de time slides é fixado como "todos os deslocamentos". O p reportado é 1 − Φ(Z_dec).
- **O que V_dec não cobre:** um artefato que faça d depender de s (por exemplo, processamento do computador que muda conforme o texto da chamada). A variância não protege contra isso. **[corrigido em 11/dez/2026, auditoria do S3]** O braço PRNG cobre só artefatos de software e de análise, porque os bits dele não passam pelo microfone. Um acoplamento máquina → microfone que dependa de s (CPU, disco, escrita do texto) só é possível em PEDIDO, onde s está na máquina durante a geração; em PERGUNTA, s depende de R\*, que ainda não existe, e esse caminho não existe. A F1 não distingue esse acoplamento de um efeito em PEDIDO (leitura em 3.9). Quem distingue são a testemunha, a troca de Wood e a segunda máquina da F2 (4.3, §7 risco 6).
- **Teste:** unilateral, α = 0,005 (`config/parametros-porteiro.json`, bloco `regra_decisao`).
- **Tamanho e fim da coleta:** a coleta tem **calendário fixo de 10 dias** e termina no fim do dia 14, qualquer que seja o N. O N planejado é 864 ciclos/dia × 10⁶ bits × 10 dias = 8,64 × 10⁹ bits; tirando os ~173 ciclos injetados, ficam ~8,47 × 10⁹ bits primários (conta própria). Lacunas e blocos reprovados reduzem o N, mas não mudam as fronteiras.
- **Regra das lacunas** **[corrigido em 11/dez/2026, auditoria do S3; rodada 2: porta lateral das causas automáticas fechada; rodada 3: tetos em contagem absoluta e limite do argumento]**:
  - **unidade:** o **ciclo do calendário**, um por minuto, de qualquer braço: 14.400 no plano (10 dias × 1.440). Os tetos são contagens fixas, contadas no log sem decifrar nada; não há porcentagem nem arredondamento a escolher depois;
  - **perda** é todo ciclo do calendário que não vira ciclo válido, por qualquer causa (parada, bloco reprovado, selo tarde). A única perda que não conta em teto nenhum é a falta de rodadas **no registro público do drand** (rodadas não emitidas pela rede), porque ninguém na casa consegue provocá-la;
  - **lacuna** é a perda com causa automática registrada: health test reprovado, queda de energia ou pane do sistema (no log do sistema), drand fora do ar **só se a falta aparecer no registro público do drand**. Falha da rede local (Wi-Fi, roteador) não é lacuna, porque o daemon a registra igual a um Wi-Fi desligado de propósito: é desvio;
  - **desvio** é qualquer outra perda (processo encerrado à mão, máquina desligada ou posta em repouso por alguém, rede local fora). Fica registrado e sai no relatório, e a coleta é retomada e termina no fim do dia 14 do mesmo jeito;
  - **dois tetos, ambos no portão de validade (3.9):** mais de **144 desvios** (1% de 14.400; 2,4 h) ou mais de **720 perdas**, lacunas e desvios somados (5% de 14.400; 12 h), tornam o resultado **Inválido (desvio)**. O teto total vale qualquer que seja a causa registrada, então uma parada disfarçada de causa automática (desligar segurando o botão, tirar a tomada, mic travado) não escapa dele. Os números ficam no arquivo de parâmetros (T-054; `config/parametros-porteiro.json`, bloco `tetos_perdas`) como inteiros;
  - **motivo e limite [reescrito na rodada 4 da auditoria do S3]:** espiar o Z e depois parar a coleta é parada opcional. Com 10 espiadas diárias e parada em Z ≥ 2,576, o α iria de 0,005 a ~0,024 (conta própria, saída do script, seção 9). **Com a trava de tempo (§7.1) e sem olhada, ninguém conhece o s de um ciclo durante a coleta**: ninguém calcula o Z corrente, e a decisão de perder o ciclo c não pode depender de s_c·d_c **[rodada 5: saiu a exceção do Z do dia 1]**. Para o conluio da League of Entropy (§7.1), que decifraria os registros cedo mas não vê os bits de um ciclo antes do selo, os tetos só limitam o ganho se d for independente entre ciclos **[arremate da rodada 5: antes a frase incluía a instrumentação do daemon]**: aí, espiando a cada ciclo, o pior caso é α ≈ 0,0066 com paradas que aparecem como desvio e α ≈ 0,0091 com paradas disfarçadas de causa automática até o teto total, as duas com as perdas concentradas nos braços primários; com as perdas espalhadas por todos os braços, ≈ 0,0061 e ≈ 0,0079 (conta própria, saída do script, seção 9). Com deriva entre ciclos, esses limites não valem (item seguinte). Os tetos são proposta do `metodologo-reg`: com teto total de 2% (288 ciclos), o pior caso cairia para ~0,0073, ao custo de invalidar a F1 com ~4,8 h de queda real somadas em 10 dias. A escolha final é do dono, antes do selo (T-054). Para um processo com acesso à memória do daemon, que vê o s e os bits do ciclo antes do selo, nada disso vale: ele faz o descarte seletivo (seção 12, linha "seletivo"), e os tetos não o limitam (§7.1, "O que o cegamento não cobre");
  - **o que o teto não limita [reescrito na rodada 4 da auditoria do S3]:**
    - **o descarte decidido depois de ver os bits do ciclo**, ou feito apagando ciclos já selados. No nulo, com κ = 1, 86 descartes assim dão P(Z_dec ≥ 2,576) ≈ 0,34, 200 dão ≈ 0,97 e 432 dão ≈ 1,00, todos dentro dos tetos (conta própria, saída do script, seção 12). A ordem do ciclo (bloco legível só depois do selo, 3.2) fecha a interrupção; a cobertura de carimbo do OpenTimestamps (3.9, §7.1 item 8) fecha a edição do log depois da liberação. As duas não valem contra um processo com acesso à memória do daemon, que vê os bits antes do selo e edita a cauda do log antes da âncora (§7.1, "O que o cegamento não cobre");
    - **o descarte preditivo**: quem conhece s_c no início do ciclo (PEDIDO ou PERGUNTA) e o d do último ciclo selado (em claro depois do selo) interrompe o ciclo c antes do selo quando s_c·d_prev < −t, sem ver os bits de c. Com deriva entre ciclos (AR(1) por minuto com ρ = 0,05, 0,1, 0,2 e 0,9, simulada no calendário inteiro **[rodada 5]**), o nulo cruza 2,576 em ≈ 0,012, 0,004, 0,020 e 0,73 das vezes com 144 perdas e em ≈ 0,015, 0,041, 0,22 e 1,00 com 720 (conta própria, saída do script, seção 12, 1.000 experimentos por linha). Feito só em PERGUNTA, o ataque escapava do T da rodada 4, que somava só PEDIDO (achado da auditoria da rodada 4); o T atual soma os dois braços e o pega. **A barreira é a trava de tempo: ninguém conhece s_c durante a coleta.** Contra o conluio da League, a rede de segurança é a estatística T do portão (3.9), que reprovou todos esses ataques; contra quem lê a memória do daemon, não é, porque ele pode escolher pelo d do próprio ciclo, que o T não usa (§7.1, "O que o cegamento não cobre"); um atacante que conhece o portão ainda ganha, até ≈ 0,079 com ρ = 0,9 e 720 perdas numa heurística (teto aproximado ≈ 0,19), e ≤ 0,010 com ρ ≤ 0,2 (§7.1, "O que o cegamento não cobre"). Por isso a T-060 mede a autocorrelação de d entre ciclos consecutivos. Os critérios de aceite fixados antes da medida (lag 1, lags 2 a 10 e R² de previsão com os lags 1 a 10) estão em `config/parametros-porteiro.json`, bloco `calibracao` (proposta); a nota desse bloco registra o limite que fica: uma deriva de memória longa explorada por média móvel escapa do T, que só usa d_prev.
- **Sem olhada intermediária na F1** **[rodada 5 da auditoria do S3; T-150 resolvida assim por decisão do lead em 11/dez/2026]**. A versão anterior tinha uma olhada no fim do dia 6, com Z_dec ≥ 4,0 (Haybittle-Peto) e os registros da janela trancados para uma rodada própria, R_olh. Saiu por dois motivos: a janela não estava definida de forma única (1 ou 2 dias de coleta, conforme a seção; auditoria da rodada 4), e, depois de R_olh, qualquer um com o log calcularia o Z da janela, o que permitia escolher um Inválido conhecendo esse Z. Agora **todo registro é trancado para R_fim** (§7.1 itens 1 e 7), e ninguém conhece o Z de nenhum ciclo antes da abertura. O custo: com o efeito do PEAR, a F1 não pode terminar cedo; o poder no fim continua ~100%. Uma olhada pode voltar na F2, com desenho e gasto de α próprios (4.3).
- **Fronteira final: Z_dec ≥ 2,576** **[rodada 5]**. Sem olhada, o α inteiro vai para o teste final: P(Z ≥ 2,576) = 4,998 × 10⁻³ ≤ 0,005. O valor exato de z₀,₉₉₅ é 2,5758; 2,576 é o menor valor com três casas que respeita o α (2,575 daria 5,01 × 10⁻³). O Monte Carlo do teste único dá 0,00493 (EP 0,00005) (conta própria, saída do script, seção 2). A fronteira anterior era 2,58, com 3,17 × 10⁻⁵ gastos na olhada.
- **Previsões e poder no fim** (κ = inflação da variância do microfone em relação a uma fonte ideal; κ sai da calibração, T-060; conta própria, saída do script, seção 5):
  - Modelo PEAR por bit (ε = 1e-4): Z ≈ 18,4 com κ = 1, 13,0 com κ = 2 e 9,2 com κ = 4; poder de ~100% nos três.
  - Modelo PortREG (ε = 1e-5): Z ≈ 1,8 no fim com κ = 1, poder de 23% (10% com κ = 2 e 5% com κ = 4). A F1 não tem poder para essa escala; quem tem é a F2.
  - Na fronteira do Fracasso (ε = 1,5 × 10⁻⁵): poder de 57% com κ = 1, 27% com κ = 2 e 12% com κ = 4.

### 3.7 Secundárias (rotuladas como tal, sem correção nenhuma que as promova a primária)

| # | Análise | Origem |
|---|---|---|
| S1 | PEDIDO e PERGUNTA separados (PK contra informação) | **[enxerto: mínimo]** |
| S2 | Contraste CHAMADA − SILÊNCIO, como leitura própria do "convite". Um positivo também no SILÊNCIO **não** anula o primário: é lido como "efeito sem convite" (orientado à meta do experimentador, Bancel). | **[correção: informação, sobre o plano sinal]** |
| S3 | A condição PRNG com hipótese própria | Barušs 2007 |
| S4 | **Modelo de meta:** em cada ciclo com chamada, o "N oficial" que decide a resposta é sorteado entre 10³ e 10⁶ (prefixo do mesmo bloco). O modelo por bit prevê acerto de ~50,3% contra ~57,9%; o modelo de meta prevê acerto igual. A curva em √N usa os prefixos de todos os ciclos. | **[enxerto: sinal]** |
| S5 | Declínio (1ª metade > 2ª: LM 318, Lucadou) contra aumento (Sheldrake) | **[enxerto: mínimo]** + `pensadores` P9 |
| S6 | Variância: χ² de Z² por segmentos definidos antes (anomalia estrutural) | FieldREG II, PortREG |
| S7 | Por tradição da chamada (exploratória, prepara a Evocação Evolutiva) | **[enxerto: sinal]** |
| S8 | **Bloco bruto:** a mesma soma assinada sobre o bloco bruto, com d centrado pela média dos ciclos SILÊNCIO, para um efeito que agisse no bit bruto e que o XOR cancela (3.6). Com o alvo independente da fonte, a V_dec mantém o teste válido; o poder depende do viés bruto do microfone medido na T-060 | [corrigido em 11/dez/2026, auditoria do S3] |

### 3.8 Controles e integridade

- **Exame de admissão (F0), antes de qualquer dado real** **[corrigido em 11/dez/2026 (contradição achada no teste S3); critério da T-157]**. Todos os testes rodam o procedimento inteiro (o teste final, com Z_dec e V_dec de 3.6; a F1 não tem olhada) sobre experimentos simulados completos, com o modelo de ruído medido na calibração (T-060; `config/parametros-porteiro.json`, bloco `exame_de_admissao`, campo `modelo_ruido_calibrado`):
  - **falso positivo, em experimentos e não em ciclos:** 5.000 experimentos nulos. Passa com 13 a 39 rejeições (intervalo binomial exato de 99% em α = 0,005). A chance de reprovar um analisador com o dobro do falso positivo é de 94% (conta própria, saída do script, seção 8);
  - **cenários de estresse da variância:** os mesmos 5.000 experimentos nulos com variância 4× maior, com os ciclos com chamada a 2× a variância do SILÊNCIO, com estalos (1% dos ciclos a 25× a variância), com deriva lenta (AR(1), ρ = 0,9) e com o bug de alvos repetidos em pares somado a essa deriva. Aqui só vale o teto: ≤ 39 rejeições em cada cenário. Um procedimento mais conservador que α não reprova nesses cenários;
  - **poder:** 100 arquivos com ε = 2,7 × 10⁻⁵ × √max(1, κ̂) injetado às cegas por um script de chave separada, com o N cheio (M = 8.467 ciclos). Passa se ≥ 95 cruzarem a fronteira final. O poder esperado é de 99%, e um pipeline que perdesse metade do efeito passaria com chance ~2 × 10⁻¹⁴ (conta própria, κ̂ = 1);
  - **cobertura do ε_sup:** 100 arquivos com ε = 1,5 × 10⁻⁵ (a escala do critério de fracasso). Passa se no máximo 11 caírem na zona Fracasso: o esperado é 5%, e um pipeline que jogasse 20% dos casos em Fracasso reprovaria com chance de 99% (conta própria). É o teste que impede o Fracasso de descartar um ε que existe;
  - **teste de referência do alvo de PERGUNTA** **[rodada 2 da auditoria do S3]:** os testes acima usam alvos do simulador e não pegam um erro na derivação do alvo (polaridade invertida, bit errado, rodada errada) que o simulador e o analisador compartilhem: o simulador injetaria ε contra o s errado e o analisador o recuperaria. Por isso o exame inclui uma lista fixa de rodadas **públicas reais** do quicknet (número, `randomness`, assinatura), com o alvo esperado de cada uma nas duas polaridades, LSB(`randomness` de R\*) ⊕ polaridade, calculado por uma implementação separada, que não importa código do analisador nem do simulador, ou conferido à mão. Passa só se o analisador reproduzir 100% dos alvos, e a rodada R\* = R0 + 20 de cada caso;
  - é o teste que faltou ao `analise_dados.py`. Números do exame: `config/parametros-porteiro.json`, bloco `exame_de_admissao`.
- **Injeção cega em produção [enxerto: ia-escala, correção: informação; onde e como: §7.1 item 5].** Na coleta, o injetor do daemon soma ε_inj = 2 × 10⁻⁴ × √max(1, κ̂) em ~4% dos ciclos PEDIDO, invertendo em cada ciclo marcado exatamente **k_inj = round(200 × √max(1, κ̂))** bits brutos, um inteiro fixado no pré-registro e no arquivo de parâmetros (T-054; `config/parametros-porteiro.json`, blocos `injecao` e `injecao_valores`) antes do selo **[rodada 3 da auditoria do S3]**; com κ̂ = 1,3, por exemplo, k_inj = 228, ~173 ciclos em 10 dias (2% dos ciclos primários planejados). Só PEDIDO, porque é o único braço em que o alvo é conhecido na geração. **[corrigido em 11/dez/2026, auditoria do S3]** Nesses ciclos, a V_rand e a V_TS incluem o próprio efeito injetado (fator √(1 + 4ε_inj²n/κ̂) = 1,077), então o z esperado com a V_dec é ≈ 4,9 (4,8 no Monte Carlo com a V_dec completa), para qualquer κ̂ (conta própria, saída do script, seção 7). Sem a V_dec, seria 5,3. O fator √κ̂ **[corrigido em 11/dez/2026 (contradição achada no teste S3)]** mantém o z quando o microfone infla a variância: sem ele, com κ = 4, o portão de validade (3.9) reprovaria um pipeline correto em ~48% das vezes (conta própria). κ̂, ε_inj e k_inj são fixados no pré-registro, antes de selar. O plano original injetava 1e-5 em 3%, o que dava z ≈ 1,5: o pipeline não acharia as injeções e o nulo nunca valeria. Os ciclos injetados saem do primário na abertura, pela marca no registro cifrado (3.6, §7.1).
  - **Integridade do injetor [rodada 2 da auditoria do S3]:** o injetor fica no caminho dos bits e conhece s, então um erro de flag fabricaria sinal no primário. Se ele injetasse em todo PEDIDO e marcasse só os ~4% sorteados, os 4.147 PEDIDO não marcados levariam +200 em d na direção de s: Z_dec ≈ 17 no fim. Bastam 596 ciclos assim (14% dos PEDIDO não marcados) para Z_dec ≥ 2,576 (conta própria, saída do script, seção 11). O portão das injeções não vê isso, porque olha só os marcados, e o exame de admissão roda sobre dados simulados, não sobre o daemon. Dois controles cobrem esse caso: o teste de aceite do daemon de ponta a ponta (§7.1 item 9) e a contagem medida de bits alterados em cada ciclo, conferida na abertura antes do portão (§7.1 itens 3, 5 e 8). Isso vale para toda fase que reusar o daemon (F2).
- **Health tests contínuos** da fonte (NIST SP 800-90B: repetição e proporção). Um bloco reprovado é marcado inválido automaticamente, antes da abertura. As lacunas com causa automática são excluídas por regra prévia, nunca pelo resultado; paradas sem causa automática são desvios, com teto de 144 ciclos do calendário, e as perdas de qualquer causa têm teto total de 720 (regra das lacunas, 3.6). O resultado dos health tests entra no selo do ciclo e não muda depois. Cortes: `config/parametros-porteiro.json`, bloco `health_tests`.
- **Painel só de saúde** (`/status-cego`): ciclos, selos, assinaturas e taxa de bits. Nunca mostra o Z.
- **Cegamento do log (T-156, condição para selar) [rodada 4]:** condição, direção, polaridade, texto e marca de injeção só existem no log como registro trancado com a trava de tempo do drand (tlock), para uma única rodada de liberação, R_fim **[rodada 5: sem olhada]**. Ninguém tem a chave: nem o dono nem o experimentador decifram antes da rodada. Cadeia, chave pública da quicknet e R_fim vão no pré-registro (§7.1).

### 3.9 Critérios de decisão (três zonas, sem buraco)

**[Corrigido em 11/dez/2026 (contradição achada no teste S3).]** Tudo é decidido por Z_dec e V_dec (3.6). Não há segunda regra.

- **Estimativa:** ε̂ = S / (M·n), com erro padrão EP = √V_dec / (M·n).
- **ε_sup** = ε̂ + 1,645 × EP, o limite superior unilateral de 95% de ε. Usa a mesma V_dec da decisão; por isso nunca é mais estreito do que uma fonte ideal permitiria (piso V_bin).
- **Portão de validade, conferido antes das zonas.** O script congelado calcula o portão e grava o resultado, com hash, **antes** de calcular o Z_dec do primário:
  - exame de admissão (3.8) aprovado antes do selo, com o hash do analisador conferido;
  - **injetor só nos marcados [rodada 2 da auditoria do S3]:** em todo ciclo não marcado, a contagem de bits alterados é 0 e o hash do bruto antes do injetor é igual ao hash do bloco bruto gravado; em todo ciclo marcado, a contagem é exatamente k_inj (o inteiro fixado em 3.8) e os dois hashes diferem (§7.1 itens 3, 5 e 8). Um único ciclo fora disso basta para reprovar. Como o analisador deriva a saída XOR do bruto (3.6), esse controle cobre o único caminho dos bits até o primário **[rodada 3 da auditoria do S3]**;
  - **todo ciclo selado tem o seu bloco [rodada 3 da auditoria do S3; persistência na rodada 4]:** para cada selo no log, pelo menos uma das duas cópias do bloco bruto existe, decifra com a chave efêmera do selo e tem o SHA-256 selado. Um selo sem nenhuma cópia que confira reprova. Como o bloco e a cópia redundante são gravados (cifrados) e confirmados no disco, com fsync do arquivo e do diretório, antes do selo, uma queda de energia honesta não deveria deixar selo sem bloco; o teste de aceite limita essa chance com cortes de energia reais (§7.1 itens 3 e 9). **[rodada 5]** A cadeia do log verifica de ponta a ponta; um registro final incompleto, truncado pela regra de recuperação e anotado no log, não reprova (§7.1 item 3, passo c);
  - **alvos conferidos por implementação independente [rodada 2 da auditoria do S3]:** um script separado, que não importa código do analisador, recalcula a partir dos registros decifrados e das rodadas drand a rodada R\* e o alvo s de cada ciclo primário (em PERGUNTA, LSB(`randomness` de R\*) ⊕ polaridade; em PEDIDO, a direção do registro) e compara com os alvos que o analisador vai usar. Qualquer divergência reprova;
  - injeções recuperadas: o intervalo de 99% (bilateral) do ε estimado só nos ciclos injetados, com a V_dec desses ciclos, contém ε_inj e exclui 0 (como essa V_dec se calcula: `config/parametros-porteiro.json`, bloco `portao_validade`, campo `V_dec_injetados`, proposta). Com a V_dec, z ≈ 4,9, e um pipeline correto reprova com chance ≤ 1,2% pela aproximação normal (0,5% a 0,7% no Monte Carlo com κ = 1 e 4) (conta própria, saída do script, seção 7) **[corrigido em 11/dez/2026, auditoria do S3]**;
  - perdas dentro dos tetos: desvios ≤ 144 e perdas totais, de qualquer causa salvo falta no registro público do drand, ≤ 720, em ciclos do calendário (regra das lacunas, 3.6) **[corrigido em 11/dez/2026, auditoria do S3; teto total na rodada 2; contagens absolutas na rodada 3]**; e **[rodada 5]** ciclos do calendário com lacre (3.2 passo 1), sem registro de sorteio (passo 2) e sem registro de falha da cifragem (§7.1 item 3, passo d) ≤ 5 **[arremate da rodada 5: a falha da cifragem registrada não conta aqui, conta como desvio]**. Essa janela dura milissegundos num daemon honesto, e, das perdas sem causa registrada, uma interrupção nela é a única que o T (item seguinte) não vê: quem instrumentasse o daemon leria o s logo depois do sorteio e mataria o ciclo antes do registro. Com 5 perdas assim escolhidas por s·d_prev, o ganho esperado em Z é ~0,17 com ρ = 0,9, e o nulo cruza 2,576 em ≈ 0,010 das vezes (Monte Carlo); num daemon honesto, com 100 interrupções na coleta e uma janela de 1 s, passar de 5 tem chance de ~0,007 (conta própria, saída do script, seção 14). O teto é proposta do `metodologo-reg`; o dono decide na T-054 (`config/parametros-porteiro.json`, bloco `tetos_perdas`), e a duração real da janela é medida no teste de aceite (T-058, T-059);
  - **sem descarte preditivo [rodada 4 da auditoria do S3; rodada 5: PERGUNTA no T e d_prev só da fonte física]:** T = Σ s_c·d_prev(c) / √(Σ d_prev(c)²), somado sobre os ciclos primários perdidos que têm registro de sorteio, PEDIDO não marcados e PERGUNTA (sem selo, selo tarde ou health test reprovado). Em PERGUNTA, s_c = LSB(`randomness` de R\*) ⊕ polaridade, calculável na abertura, porque R0 está no lacre (3.2 passo 1) e a polaridade no registro. d_prev(c) é o d da saída XOR do último ciclo selado **da fonte física** (PEDIDO, PERGUNTA ou SILÊNCIO) antes de c; o PRNG fica fora, porque o d dele não carrega a deriva do microfone. **|T| ≥ 3 reprova.** Com perdas independentes de s, T segue ~N(0,1) dados os d: P(|T| ≥ 3) = 0,0027, e ≤ 0,022 pelo limite de Hoeffding para qualquer número de perdas; no Monte Carlo, ≤ 0,002 com 10, 144 e 720 perdas e ρ = 0 ou 0,9. O ataque preditivo que ignora o portão foi reprovado em 100% dos casos, nos dois braços e só em PERGUNTA (conta própria, saída do script, seção 12). O limiar é proposta do `auditor-de-sinal`, adotada pelo lead, e vai para o arquivo de parâmetros (T-054; `config/parametros-porteiro.json`, bloco `portao_validade`). O T usa só os ciclos perdidos, não calcula S nem Z do primário, e passa se não houver primário perdido com registro de sorteio. **O T só vê perdas posteriores à gravação do registro de sorteio**; uma interrupção entre o lacre e essa gravação fica com o teto do item anterior;
  - **rodada de liberação certa [rodada 4; rodada 5: só R_fim]:** todo registro (de sorteio e de fim de ciclo) está trancado para R_fim. Um registro trancado para outra rodada reprova;
  - **cobertura de carimbo [rodada 4]:** todo ciclo selado está coberto por uma cabeça da cadeia com atestação do OpenTimestamps num bloco do Bitcoin anterior a R_fim, com a folga fixada na T-054 (§7.1 item 8; `config/parametros-porteiro.json`, bloco `ots`, com os pisos que o validador confere). Um ciclo sem cobertura reprova. Motivo: depois da liberação o s fica público, e a reescrita do log escolhendo os PEDIDO com s·d < 0 fabricaria um positivo dentro dos tetos (seção 12, linha "seletivo");
  - se o portão falhar, o resultado é **Inválido (artefato)** (exame, injetor, blocos selados, alvos, injeções, descarte preditivo, rodada de liberação ou cobertura de carimbo) ou **Inválido (desvio)** (tetos de perda): nenhuma zona se aplica, o relatório do portão é publicado no OSF, o defeito é consertado e a F1 é repetida com dados novos, sob novo pré-registro (ramo "artefato" da árvore em 4). O portão não calcula S nem Z do primário, e, com a trava de tempo e sem olhada, ninguém conhece o Z de nenhum ciclo antes da abertura, então ninguém escolhe o Inválido depois de ver o Z **[rodada 4; rodada 5: sem olhada]**. Quem quebrasse a trava (conluio da League of Entropy, instrumentação do daemon, §7.1) poderia provocar um Inválido (passar do teto de desvios, apagar um bloco) e repetir a F1 até dar positivo, ou para evitar um positivo. Por isso **toda F1 repetida depois de um Inválido é relatada com a contagem das tentativas anteriores** (cada uma com o motivo do Inválido), e essa contagem entra no rótulo "não replicado" de um positivo **[rodada 4]**.
- **Zonas, avaliadas nesta ordem** (a primeira que valer decide; por isso não há buraco nem sobreposição):

| Zona | Condição | Leitura | Ação |
|---|---|---|---|
| **Sucesso** | Portão aprovado e Z_dec ≥ 2,576 no fim (sem olhada; rodada 5) | O canal sem humano desvia na direção do alvo, na saída XOR. **Não identifica o agente**: pode ser o "outro lado", o dono ou o experimentador no momento de ler (Schmidt, Bancel). **Um positivo que venha só de PEDIDO (S1), com PERGUNTA nula, é compatível com um artefato da máquina que dependa de s, e a F1 não distingue esse caso** (3.6). Isso fica escrito antes. | Publicar no OSF, rotulado **"não replicado"**. Nenhum anúncio de efeito (README, divulgação) antes da replicação, que é obrigatória na F2 |
| **Fracasso (nulo informativo)** | Portão aprovado, não é Sucesso, e ε_sup < 1,5 × 10⁻⁵ no fim (com o N planejado de 8,47 × 10⁹ bits, equivale a Z_dec < 1,12 com κ = 1, < 0,31 com κ = 2 e < −0,27 com κ = 4; conta própria) | O modelo "por bit, sem humano" fica **descartado na escala do PEAR, na saída XOR**, com folga de ~7×, nesta forma. Um efeito uniforme no bit bruto não foi testado (3.6). "Ninguém quis atender" **não** é saída admitida. | Publicar no OSF o limite de ε e seguir para a F2 (escala PortREG) |
| **Inconclusivo** | Portão aprovado, e nem Sucesso nem Fracasso | Não decide | Publicar no OSF. Não estende o F1. A F2, já planejada, é o teste seguinte, com outro pré-registro e dados novos |

**Todo resultado se publica no OSF**, inclusive o nulo e o Inválido (regra 6 do `CLAUDE.md`) **[decisão do lead, 11/dez/2026, P5]**.

**Chance de cada zona antes da coleta** **[corrigido em 11/dez/2026, auditoria do S3]** (aproximação normal com o EP da V_dec, portão aprovado; conta própria, saída do script, seção 10). Cada célula traz Sucesso / Fracasso / Inconclusivo:

| Modelo | κ = 1 | κ = 2 | κ = 4 |
|---|---|---|---|
| Nulo (ε = 0) | 0,5% / 87% / 13% | 0,5% / 62% / 37% | 0,5% / 40% / 60% |
| PortREG (ε = 1 × 10⁻⁵) | 23% / 23% / 54% | 10% / 16% / 74% | 5% / 12% / 83% |
| Na fronteira do Fracasso (ε = 1,5 × 10⁻⁵) | 57% / 5% / 38% | 27% / 5% / 68% | 12% / 5% / 83% |
| PEAR (ε = 1 × 10⁻⁴) | ~100% / 0 / 0 | ~100% / 0 / 0 | ~100% / 0 / 0 |

Leitura para o aceite do critério de fracasso (T-035): com κ = 1, um nulo verdadeiro cai em Fracasso em 87% das vezes; com κ = 4, só em 40%, e os outros 60% ficam Inconclusivos. Um ε real na escala do PortREG cai em Fracasso em 12% a 23% das vezes, e isso está certo: o Fracasso só descarta ε ≥ 1,5 × 10⁻⁵, nunca a escala do PortREG.

### 3.10 Cronograma da F0 e da F1

| Dias | O que acontece |
|---|---|
| 1-2 | Pipeline com `os.urandom`, cliente drand, log e OpenTimestamps |
| 2-3 | Exame de admissão (simulações e injeções). Calibração do microfone: autocorrelação, health tests e verificação de que o macOS entrega o LSB sem processamento (AGC, redução de ruído). Se reprovar pelos critérios fixados antes (`config/parametros-porteiro.json`, bloco `calibracao`), passar para a webcam. |
| 3-4 | Banco de chamadas congelado. Cegamento do log ensaiado (T-156, condição para selar, §7.1). Pré-registro revisado pelo `auditor-de-sinal`, selado e publicado. |
| 5-14 | Coleta, sem olhada intermediária (3.6, T-150). Abertura única depois da rodada R_fim (fim do dia 14 + F_ots) (§7.1). |

---

## 4. Fases e pontos de decisão

```
F0 instrumento ─► F1 microfone (escala PEAR) ─► F2 TrueRNG (escala PortREG + mecanismo)
                                                   │
                     ┌─────────────────────────────┼──────────────────────────────┐
                 positivo replicado           nulo com poder                  artefato
                     │                             │                              │
              F4 codificação             F3 quem chama e sentido         consertar e repetir
                     │                             │
              F5 conteúdo e hardware   positivo replicado ─► F4 · tudo nulo ─► encerramento
Trilha M (ação e reação moral) corre em paralelo desde a F0
```

### 4.1 F0. Instrumento (dias 1 a 4; R$ 0)

Ver 3.10. **Decisão:**
- falso positivo ≈ α e injeções recuperadas → F1;
- se não → consertar, sem dado real;
- se a fonte reprovar → webcam;
- **nunca** montar o REG para resolver problema de fonte.

### 4.2 F1. Interfone v0 com microfone (dias 5 a 14)

Seção 3. **Decisão:**
- sucesso → publicar no OSF rotulado "não replicado", sem anúncio de efeito, e F2 como replicação;
- fracasso → publicar o limite de ε e seguir para a F2;
- inconclusivo → F2.

### 4.3 F2. Fonte trocada e mecanismo (TrueRNG; ~3 semanas depois de ele chegar)

- **Fontes.** O TrueRNG passa a decidir, a 10⁷ bits por ciclo, e o microfone vira **testemunha**: é lido em paralelo, pontuado contra os mesmos alvos e nunca decide. Um sorteio selado semanal troca às ocultas qual aparelho é o "A" (teste de Wood). Com isso, um único TrueRNG basta **[enxerto: interfone, ia-escala]**.
- **Poder (conta própria).** Com 8,6 × 10⁹ bits primários por dia, 7 dias dão Z ≈ 4,9 se ε = 1e-5 (99% de poder) e ε_sup ≈ 3,3 × 10⁻⁶ se nada aparecer.
- **Primário:** o mesmo de 3.6. Fracasso pré-registrado: ε_sup < 5 × 10⁻⁶ (metade da escala do PortREG).
- **Testes de mecanismo [enxerto: sinal]:**
  - **fluxo XOR contra fluxo SHA-256.** A resposta oficial de metade dos ciclos vem do hash do bloco. O modelo por bit prevê acerto zero no hash; o de meta, acerto igual. Não se localizou precedente desse teste (`intersecoes` §5.2);
  - curva dos prefixos aninhados (10³, 10⁵, 10⁷) e N oficial sorteado;
  - segunda máquina numa das semanas.
- **Olhada intermediária [rodada 5 da auditoria do S3].** A F1 não tem (3.6). Uma olhada pode entrar na F2, com a fronteira, o gasto de α e o mecanismo de liberação (uma segunda rodada do tlock e o que fica legível depois dela) declarados no pré-registro da F2.
- **A taxa de 400 kbit/s do TrueRNG precisa ser medida** antes do pré-registro da F2. Se não chegar a 10⁷ bits em ~25 s, o N por ciclo é reduzido e o poder é recalculado.
- **Decisão:**
  - marca "por bit" → F4, e o hardware de taxa passa a valer;
  - marca "meta" → a taxa é irrelevante, e o investimento vai para quem pergunta e como (F3);
  - marca "artefato" → corrigir e repetir;
  - nulo com poder → o canal sem humano fica descartado até a escala do PortREG → F3.

### 4.4 F3. Pôr quem chama no circuito (meses 2 a 4; braços pré-registrados já, cada um com o próprio pré-registro antes de começar) **[base: interfone; enxertos: tradições, mínimo, ia-escala]**

| Braço | Desenho | Previsão rival que testa |
|---|---|---|
| **(a) Corrente: tiptologia eletrônica com envelope lacrado** **[enxerto: tradições]** | Casa espírita parceira, médium e grupo. Dia e hora fixos, prece canônica (ESE cap. XXVIII), código de sinais combinado antes. O alvo é sorteado por máquina antes da sessão e cifrado num **envelope criptográfico** com hash publicado. O **portão de prontidão** é decidido antes de gerar bits, e as sessões abortadas ficam registradas. Há um braço de **oração sem evocação**. Feedback: o trecho do Evangelho ligado à resposta verdadeira, lido só depois do selo. **[correção: informação]** Blocos fixos de 10⁶ bits e estatística suave, para não misturar blocos de tamanho diferente. Extensão com gasto de α declarado, não uma "olhada em 200" livre. Modelo com efeito de sessão. | LM 74 (o fluido do médium é necessário) contra A Gênese XIV-14 (a vontade basta) |
| **(b) Moinho de Orações** | O Claude mantém a intenção HI/LO em streaming, contra um DISTRATOR com o mesmo volume de tokens e um braço SEM AGENTE. O RNG fica numa segunda máquina, a bateria. Custo de ~US$ 25/mês. | A roda de orações tibetana (a máquina reza) contra LM 74 |
| **(c) Oráculo do Livro** | Abrir o livro ao acaso, medido sem juiz: o percentil semântico tem nulo uniforme por construção. ~5.000 consultas. Pode começar a recrutar já na F1, porque é a resposta lenta. | Modelo de sentido (Jung, Pauli, Bancel) |
| **(d) Operador humano: o dono** **[enxerto: mínimo]** | 30-45 min/dia, ~60 respostas por sessão. Modo A: o dono conhece a direção (como no PEAR). Modo B: ele está cego para o gabarito. | Operador vivo contra canal aberto |
| **(e) Dias raros** **[enxerto: ia-escala]** | Dias sorteados de "consulta única": uma pergunta sincera por dia, decidida por um bloco grande, contra os dias de cadência normal. | I Ching (Hex. 4), Delfos e LM 318 (a importunação dá nulo) contra o modelo físico (a frequência não importa). **Aqui a religião faz uma previsão falseável e pode vencer.** |

**Decisão:**
- um braço com p < 0,005 e replicação → F4 com esse braço;
- todos nulos com poder → vale o **encerramento** (4.8);
- a triagem de operadores (médiuns e meditadores, 20 a 30 pessoas, com o mesmo critério para todos) e o decodificador congelado por operador entram se o braço (d) ou o (a) mostrarem sinal.

### 4.5 F4. Codificação e redundância (1 a 2 meses, só com ε > 0 replicado) **[base: interfone]**

- Símbolos de 32 opções em código Hadamard (~1,9× menos bits que 5 perguntas sim/não).
- 25% de **pilotos** de resposta conhecida pelo sistema, para estimar o ε e o sinal da sessão (inclusive *psi-missing*), com ponderação pré-registrada.
- Entrelaçamento entre dias.
- SPRT com teto e saída "não sei".
- **Caixa Postal:** um codebook público de 32 mensagens que o "outro lado" pode escolher livremente, com χ² contra a uniformidade e contra a testemunha e máscara XOR secreta por ciclo.
- Mensagem dividida entre fontes ou entre casas (cross-correspondences de Myers).
- **Evocação Evolutiva:** exploração com bandit, depois confirmação com as chamadas campeãs congeladas contra chamadas sorteadas.
- Teste **uso × exploração** (axioma de Lucadou, LM 318) como experimento próprio.

**Decisão:** taxa de informação > 0 bit/h (IC de 95%) → F5.

### 4.6 F5. Conteúdo e, só então, hardware

- **Cofre do Tempo:** os bits de hoje são chamados daqui a uma semana.
- **Cofre de Thouless 2.0:** remetentes vivos primeiro, com frase diceware e hash argon2.
- **TCI Nível 2 (Ouvido Honesto):** medir antes quanto a IA alucina em ruído puro.
- **Kit aberto** para replicação por terceiros: o kit é só software e um RNG USB.
- **O REG BC547 volta só se** a F2 mostrar "por bit" e a taxa virar gargalo. Nesse caso volta com comparador, várias fontes, gravação bruto/XOR/hash e teste multilimiar.

### 4.7 Trilha M. A ação e reação moral (paralela, desde a F0) **[enxerto: tradições; base: `intersecoes` I11]**

- **Lei em duas camadas:**
  - via mediada (estabelecida): dar apoio e gastar com os outros se associam a humor e saúde;
  - via direta (hipótese): é o que o REG testa.
- **Autoexperimento do dono, por 8 semanas:**
  - dias sorteados por HMAC entre ato pró-social e neutro;
  - desfechos: humor (escala curta) e, se houver wearable, variabilidade cardíaca;
  - o Claude conduz o diário e não pontua nada.
- **Cuidado:** fazer o bem **para** o REG dar certo é motivação, não prova (Converse et al. 2012). O cruzamento com o Porteiro ("dias pró-sociais" como covariável) fica rotulado como **exploratório**.

### 4.8 Encerramento pré-registrado

Se, depois de F1, F2 e F3, o ε_sup ficar abaixo de 5 × 10⁻⁶ sem humano, abaixo de 3 × 10⁻⁵ com operadores, e o Oráculo do Livro der nulo com o N planejado, **o "interfone por aleatoriedade, nesta forma" é declarado inviável e publicado**. Esse resultado encerra uma pergunta de 50 anos com mais clareza do que a área conseguiu até hoje (`intersecoes` §4).

### 4.9 Calendário realista

| Fase | Quando |
|---|---|
| F0 + F1 | semanas 1-2 |
| F2 | semanas 3-6, conforme a chegada do TrueRNG |
| F3 | meses 2-4 |
| F4 | meses 4-6, só se houver ε > 0 |
| Trilha M | semanas 1-8 |

---

## 5. Manter, mudar, cortar

Os cinco planos concordam em quase tudo nesta seção. Onde diferem, a escolha está indicada.

| Item | Manter | Mudar | Cortar ou congelar |
|---|---|---|---|
| **Teoria** | A pergunta central. `I = V×F` como analogia. A voluntariedade da contraparte vira **condição** (CHAMADA × SILÊNCIO). | A T.R.I. vira uma tabela de **modelos rivais com assinatura e critério de refutação** (por bit, meta, DAT, correlação, artefato) **[enxerto: sinal]**. O doc 3 §4 ("não falha se nada acontecer") é substituído pelo critério de fracasso. F passa a ser uma lista de fatores sorteados: chamada, preceito, raridade, vínculo, médium **[enxerto: tradições, ia-escala]**. | Acoplamento spin-elétrico, `E = V²·k` e Schumann como "sintonia". "Provado", "validado", "fato". |
| **Docs** | 2.1 (Proof of Intent), as expectativas realistas do doc 4 e o doc 8 | Docs 1 a 3 marcados como registro histórico. README reposicionado como "interfone em teste aberto". REG separado publicamente da TCI (P10). Contas do artigo 00 de `docs/4-referencias/` corrigidas. **Criar o pré-registro**, o elo que falta (Mapa §3). | "Padrão Binário" do doc 9. A "Chamada Aberta" do doc 9 é absorvida pelo braço SILÊNCIO/CHAMADA. |
| **Hardware REG-Schumann** | O projeto, arquivado como opção da F5 | Se voltar: comparador, várias fontes, sentinelas, gaiola só contra artefato, bobina bifilar campo/sham/off testada sem operador | **Congelar a compra dos 31 itens** (economia de ~R$ 500). Bobina de 7,83 Hz fora de qualquer desenho confirmatório. |
| **Firmware** | Como referência | Reescrever só se a F5 pedir | Qualquer trabalho nele antes da F2. Sem compilação agora. |
| **Scripts** | `gerar_prova.py` (com nonce, cobrindo também o plano de análise) e `validar_aleatoriedade.py` (com correção para múltiplos testes; passa a auditar o microfone) | O analisador novo nasce com o exame de admissão | `analise_dados.py` aposentado (fabrica Z). `reg_server.py` substituído pelo daemon do Porteiro. |
| **Campanha de e-mail** | A lista fora do repositório (já feito em 11/dez) | Vira convite à replicação do kit e à colaboração adversarial (2 céticos + 2 simpatizantes), **depois** da F1 publicada, qualquer que seja o resultado | Envio agora e promessas de entrega |
| **Organização** | O que a etapa 2 já fez: `.claude/settings.json`, hooks, `memory/` | `memory/pendentes.md` passa a ter a F0 no topo | — |

---

## 6. A interseção no método

A tese do dono entra no protocolo como **parâmetro**, e não como epígrafe. Mais que isso: em cinco pontos, **a tradição faz uma previsão que o experimento pode confirmar ou derrubar**.

### 6.1 Regra da tradição → parâmetro → medida **[formato: tradições]**

| Regra da tradição | Parâmetro do protocolo | Medida científica |
|---|---|---|
| I Ching (Hex. 4) e LM 318: não repetir, não forçar | Uma pergunta por ciclo, sem repetição; teto de consultas nos braços humanos | Elimina a parada opcional |
| Delfos: prontidão antes da consulta | Portão de prontidão antes de gerar bits; sessões abortadas registradas (F3a) | Impede selecionar sessões depois |
| Ifá (256 odus fixos), tiptologia, Leibniz e Shannon | Codebook e banco de chamadas com hash, publicados antes | Nulo exato |
| Kardec, LM 143: o "imprevisto das respostas" | O alvo é o drand futuro, desconhecido até do dono | Afasta a expectativa e a fraude |
| 1 Jo 4:1 ("provai os espíritos"), Sidgwick, Hyman | Injeção cega, time slides, testemunha, PRNG, abertura única | Validação cega |
| Homogeneidade (Kardec) e corrente (Umbanda) | Grupo × individual, sorteado (F3a) | Primeira medida operacional de F |
| Dt 18 e Catecismo §2116 | Braço de oração sem evocação; convite sem nomear mortos | Separa o que os cristãos aceitam do que rejeitam |
| Myers (cross-correspondences) | Mensagem dividida entre fontes ou casas (F4) | Informação que nenhum canal sozinho carrega |

### 6.2 As tradições como previsões rivais

1. **A Gênese XIV-14 contra LM 74.** "A vontade é a mão do Espírito" prevê acerto **sem humano** (F1, F2). "O fluido do médium é necessário" prevê nulo sem humano e positivo com médium (F3a). As duas leituras espíritas se excluem, e o desenho decide entre elas.
2. **A roda de orações tibetana contra LM 74.** A máquina que reza (o Moinho, F3b).
3. **I Ching e Delfos contra o modelo físico.** Cadência alta contra consulta única (F3e) **[enxerto: ia-escala]**.
4. **LM 318 e Lucadou (declínio) contra Sheldrake (aumento).** Secundária S5, com previsão escrita. Sidgwick fica como árbitro: a ausência repetida de evidência pesa contra a hipótese.
5. **Jung e Pauli (sentido) contra a física (por bit).** O fluxo com hash e o N oficial (F2) e o Oráculo do Livro (F3c).

### 6.3 O papel do time de saberes

O `curador-da-tese` aplica as regras de `fontes/REGRAS.md`:
- fontes independentes (Umbanda ← Kardec conta como uma voz);
- mesma palavra não é o mesmo mecanismo ("ação e reação" moral não é física);
- só a "previsão compartilhada testável" vira insumo do experimento.

Toda convergência termina em proposição testável, encaminhada ao `metodologo-reg`, ou em proposição metafísica, declarada como tal.

---

## 7. Riscos de autoengano e neutralização

| # | Risco | Neutralização |
|---|---|---|
| 1 | **Bug que fabrica significância** (o precedente é o `analise_dados.py`) | Exame de admissão na F0 (com teste de referência do alvo de PERGUNTA em rodadas reais), injeção cega em produção, dimensionada para ser achada, e conferência na abertura de que o injetor só mexeu nos ciclos marcados e de que os alvos batem com uma implementação independente (3.8, 3.9, 7.1) |
| 2 | **Variância mal especificada** (autocorrelação do microfone) | Decisão com a maior de quatro variâncias, V_dec = max(V_bin, V_SIL, V_rand, V_TS), e cenários de estresse no exame de admissão (3.6, 3.8; corrigido em 11/dez/2026, contradição achada no teste S3) |
| 3 | **Vazamento temporal** (lacre depois do alvo) | R0 no registro, horário determinístico de R\*, rejeição automática, OpenTimestamps |
| 4 | **Parada opcional e espiar o Z** | Calendário fixo, sem olhada intermediária, painel sem Z, abertura única (`/abrir-lacre`), registros trancados com a trava de tempo do drand, sem chave na casa (7.1), bloco legível só depois do selo (3.2), estatística T do descarte preditivo e cobertura de carimbo no portão (3.9) e regra das lacunas com teto de 144 desvios e de 720 perdas de qualquer causa, em ciclos do calendário (3.6) |
| 5 | **Jardim de bifurcações** (braços, prefixos, tradições) | Um primário. O resto é rotulado como secundário ou exploratório. Exploração nunca é evidência. |
| 6 | **Artefato físico ou de CPU** | Alvo independente e futuro, polaridade sorteada, testemunha, Wood, segunda máquina. Sem som de saída na fase do microfone. |
| 7 | **O processamento do macOS sobre o microfone** | Calibração na F0. Plano B: webcam. A F2 troca a fonte de qualquer jeito. |
| 8 | **Ler um nulo como "ninguém atendeu"** | Três zonas, encerramento pré-registrado, F2 e F3 já planejadas |
| 9 | **Ler um positivo como prova de espírito** | Escrito antes: um positivo não identifica o agente (Schmidt, Bancel). Positivo da F1 publicado como "não replicado"; nenhum anúncio antes da replicação obrigatória com fonte trocada. |
| 10 | **Apofenia do LLM** | O LLM nunca pontua sinal. O juiz LLM, quando entra (Oráculo), só ordena opções com iscas e é calibrado em casos sintéticos. |
| 11 | **Declínio ou regressão à média** | S5 pré-registrada. Tabela "efeito × rigor" por versão (fusão a frio, Langmuir). |
| 12 | **Expectativa de quem conduz o experimento** | Abertura cega, registros trancados com a trava de tempo do drand, que ninguém decifra antes da rodada de liberação (7.1), `auditor-de-sinal` antes de cada abertura, nulo publicado |
| 13 | **Efeito concentrado num médium ou numa casa** | Relatar com e sem; modelo com efeito de sessão (F3a) |
| 14 | **Falhas 24/7** (repouso, USB, drand fora do ar) | Health tests; lacunas só com causa automática registrada (drand só com falta no registro público); paradas sem causa e rede local fora são desvios; tetos de 144 desvios e 720 perdas totais, em ciclos do calendário (3.6) |
| 15 | **Ética** | Consentimento das casas, LGPD, nenhuma abordagem a pessoas vulneráveis ou em fim de vida, Umbanda só com praticantes |

### 7.1 Cegamento da coleta (T-156) **[corrigido em 11/dez/2026, auditoria do S3; rodada 2: integridade do injetor, predeterminação e alvos; rodada 3: bloco legível só depois do selo; rodada 4: trava de tempo do drand no lugar da chave do guardião, fsync e cobertura de carimbo; rodada 5: sem olhada, T com PERGUNTA, persistência do log]**

**O problema.** Com a condição, a direção ou o texto da chamada em claro no log, quem acessa a máquina ou o repositório calcula S a qualquer momento: em PEDIDO, a direção está no texto; em PERGUNTA, basta juntar a polaridade do texto ao drand público. Espiar e depois parar vira parada opcional (3.6, regra das lacunas). Com uma chave guardada por alguém, quem a tem sabe o s de cada PEDIDO no início do ciclo e, se a fonte tiver deriva entre ciclos, prevê o d pelo último ciclo selado e interrompe os ciclos desfavoráveis antes do selo, sem ver os bits deles (descarte preditivo; conta própria, saída do script, seção 12). A T-156 é **condição para selar** o pré-registro da F1.

**Em resumo** (T-156, condição para selar; decisão do lead em 11/dez/2026, rodada 4, sobre parecer do `engenheiro-pipeline` da mesma data):
- **como o daemon obtém a condição e a direção:** sorteia no próprio ciclo com o gerador criptográfico do sistema, antes de abrir o áudio. Não existe semente, então não há semente a ficar legível (item 2);
- **o que fica trancado até a liberação:** o registro de cada ciclo (condição, direção ou polaridade, id do texto, marca de injeção) e o registro de fim de ciclo do injetor (contagem de bits alterados e hash do bruto antes do injetor). O bloco bruto fica cifrado só até o selo do próprio ciclo, com uma chave efêmera que o selo revela (itens 3 e 6);
- **com que trava:** a **trava de tempo do drand** (tlock) na quicknet. Todo registro é cifrado para uma única rodada futura fixada no pré-registro, **R_fim** (item 1; sem olhada, item 7). O registro só decifra com a assinatura dessa rodada, que a rede drand publica no horário dela;
- **quem guarda a chave:** **ninguém**. Não há par de chaves nem guardião; o dono não consegue decifrar antes da hora, e o experimentador também não. A T-042 deixa de exigir um guardião para o cegamento;
- **onde acontece a injeção:** na coleta, dentro do daemon, só em ciclos PEDIDO marcados, no bit bruto, antes do hash, da cifragem do bloco e do selo (item 5).

**O mecanismo** (especificação do `metodologo-reg`; implementação do `engenheiro-pipeline`, T-156):

1. **Trava de tempo [rodada 4].** O pré-registro e o arquivo de parâmetros (T-054) fixam: a cadeia quicknet do drand (hash `52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971`, esquema `bls-unchained-g1-rfc9380`, período de 3 s), a chave pública dela, copiada da API do drand e conferida antes de selar (conferida em 11/dez/2026 pela recomputação do hash da cadeia a partir da chave, da gênese, do período, do group_hash e do beacon_id, que o `config/validar_parametros.py` refaz em toda execução), e a rodada de liberação **R_fim**, a primeira com horário ≥ fim do dia 14 + F_ots **[rodada 5: R_olh saiu com a olhada]**. F_ots é a folga para que as cabeças da cadeia estejam carimbadas no Bitcoin antes da liberação (item 8); o valor sai da latência do OpenTimestamps medida na T-149 e vai para o arquivo de parâmetros (`config/parametros-porteiro.json`, blocos `trava_de_tempo` e `ots`). O daemon usa a chave pública fixada e não a busca na rede. A cifragem não precisa de rede.
   - **Ferramenta:** tlock (repositório drand/tlock, licença Apache-2.0 e MIT; `tle` em Go, `tlock-js` em JavaScript). Não há biblioteca Python oficial; a escolha da implementação é do `engenheiro-pipeline` (T-156). No teste do engenheiro em 11/dez/2026 (`tlock-js` 0.9.0, quicknet real): cifrar levou 19 ms em média; decifrar antes da rodada falhou; depois da rodada, decifrou online e offline, com a assinatura salva, e o texto voltou idêntico; com a assinatura adulterada, falhou. Em 10 dias, com dois registros trancados por ciclo (sorteio e fim de ciclo), são 2 × 14.400 = 28.800 cifras, ~9 min de CPU a 19 ms cada (conta em `config/validar_parametros.py`, linha "tlock na coleta"); o espaço depende do tamanho fixo do registro, ainda a fixar (`config/parametros-porteiro.json`, bloco `tlock_implementacao`, T-156) **[corrigido na rodada 2 da revisão do arquivo de parâmetros: o texto dizia 15 dias e ~21.600 cifras, um registro por ciclo]**.
   - **Garantia e hipótese:** é computacional (cifragem baseada em identidade sobre a assinatura BLS de limiar). Ninguém decifra antes da rodada, salvo conluio de pelo menos t nós da League of Entropy, que poderiam assinar rodadas futuras (12 de 22 no lançamento da quicknet, out/2023; conferir o valor atual antes de selar). Não resiste a computador quântico. A recusa de decifrar antes da hora no cliente é só uma checagem do relógio local; a garantia real é a criptográfica.
2. **Sorteio no ciclo.** No início de cada ciclo, antes de abrir o stream de áudio, o daemon sorteia com o gerador criptográfico do sistema (`os.urandom`): a condição (30/30/25/15), a direção (PEDIDO e SILÊNCIO) ou a polaridade (PERGUNTA), o texto do banco e, só em PEDIDO, a marca de injeção (~4%). O sorteio não lê nada da fonte nem de buffer de áudio anterior, e não é refeito: um ciclo com bloco reprovado fica inválido com o sorteio que teve, e o ciclo seguinte sorteia de novo **[rodada 2 da auditoria do S3]**.
3. **Registro trancado, de tamanho fixo.** O daemon monta o registro do ciclo (nº do ciclo, condição, direção ou polaridade, id do texto, marca de injeção, nonce), preenche até um tamanho fixo, para que o tamanho não revele o braço, cifra com a trava de tempo para R_fim e grava no log encadeado o texto cifrado e o compromisso SHA-256(registro ‖ nonce). Os dois entram no log antes de qualquer bit e antes do horário de R\*. O número da rodada de liberação fica em claro no cabeçalho da cifra; isso não revela nada do ciclo. Depois da geração, o daemon monta um segundo registro trancado da mesma forma, **de fim de ciclo**, também de tamanho fixo e presente em todo ciclo, marcado ou não: a contagem de bits alterados pelo injetor, medida como popcount(bruto antes ⊕ bruto depois do injetor) a partir dos dois buffers e não pela flag, e o SHA-256 do bloco bruto antes do injetor **[rodada 2 da auditoria do S3]**. **Ordem de gravação dos bits [rodada 3; persistência na rodada 4]:**
   - (a) o bloco bruto, já com a injeção, é cifrado com uma chave efêmera sorteada para o ciclo (cifragem simétrica autenticada; a chave fica só na memória) e gravado no disco, com **fsync do arquivo do bloco e fsync do diretório**. No macOS, o `fsync` comum não esvazia o cache do próprio disco; o daemon usa `fcntl(F_FULLFSYNC)` (a conferir pelo `engenheiro-pipeline` na T-059);
   - (a′) uma **cópia redundante** do bloco cifrado é gravada noutro **dispositivo físico** (outro disco; outra partição do mesmo SSD divide o cache e o controlador e não conta) **[rodada 5]**, também com fsync do arquivo e do diretório;
   - (b) só depois de (a) e (a′) confirmados entra no log, num único registro, o selo: SHA-256 do bloco bruto, resultado dos health tests, registro de fim de ciclo e a chave efêmera em claro (3.2 passo 5).
   - (c) **persistência do log [rodada 5]:** o log recebe fsync (F_FULLFSYNC no macOS) depois de **cada** registro: lacre, registro de sorteio, selo, registro de recuperação e registro de falha da cifragem (passo d), a mesma lista de `config/parametros-porteiro.json` (`persistencia.fsync_log_apos_cada_registro`). **Regra de recuperação, fixada antes:** no reinício, o daemon confere a cadeia; se o último registro estiver incompleto (linha cortada por queda de energia), ele o trunca, grava no log um registro de recuperação com o hash do trecho truncado e a hora, e o ciclo vira perda comum (conta nos tetos de 3.6). Nada além do último registro é truncado; uma quebra da cadeia em outro ponto reprova o portão (3.9).
   - (d) **falha da cifragem tlock [arremate da rodada 5; regra prévia]:** a cifragem vem de implementação externa (`tle` ou `tlock-js`, provavelmente por subprocesso) e pode falhar por software (exceção, processo que não sobe, tempo esgotado). Nesse caso o daemon tenta de novo, dentro do ciclo, cifrar o **mesmo** registro, sem novo sorteio, até um prazo fixado no arquivo de parâmetros (T-054; `config/parametros-porteiro.json`, bloco `falha_tlock_prazo`, que fixa também o prazo do registro de fim de ciclo), bem anterior ao horário de R\*. Se não conseguir, abandona o ciclo e grava no log, com fsync, um registro de falha da cifragem com a causa e a hora, sem nada do sorteio; o sorteio não é reaproveitado, e o ciclo seguinte sorteia de novo (item 2). O ciclo vira perda comum e conta nos tetos de 3.6 como **desvio**, porque a causa é registrada só pelo próprio daemon (como a rede local fora). Não conta no teto de ciclos com lacre e sem registro de sorteio (3.9), que é para a perda sem causa registrada. A taxa de falha da cifragem é medida no teste de aceite (T-058) antes de selar.
   - Antes de (b), nada derivado dos bits do ciclo é legível fora da memória do daemon; depois de (b), o ciclo está selado, e nenhuma causa o tira do primário (3.6). Uma queda antes de (b) deixa um bloco que ninguém decifra: é perda, decidida sem ver os bits. Com essa ordem e o fsync, uma queda de energia não deveria deixar o selo no disco sem o bloco; um selo sem nenhuma das duas cópias reprova o portão (3.9). Motivo da ordem: com os bits legíveis antes do selo, quem soubesse o s interromperia só os ciclos com s·d < 0, e o teto das perdas não limita isso (3.6, regra das lacunas; conta própria, saída do script, seção 12). Motivo do fsync: sem ele, uma queda de energia honesta pode gravar o log (b) e perder o bloco (a), que ainda estava no cache, e um único caso invalidaria a F1 inteira, apagando um sinal real por acidente (auditoria da rodada 3).
4. **Texto em claro só durante a geração.** O texto da chamada existe em claro só na memória do processo do daemon enquanto os bits do ciclo são gerados. Depois do selo, essa memória é sobrescrita; nada em claro vai para o disco nem para o painel.
5. **A injeção acontece na coleta, dentro do daemon.** Só em ciclos PEDIDO, o único braço em que s é conhecido na geração (em PERGUNTA, s depende de R\*). Num ciclo marcado, o injetor inverte exatamente k_inj bits (o inteiro round(200 × √max(1, κ̂)) fixado no pré-registro, 3.8), escolhidos ao acaso entre as posições em que a saída XOR discorda de s. A saída XOR do injetor é calculada na memória com a mesma função fixa do analisador (3.2 passo 4), e a inversão é feita no bit bruto correspondente, antes do hash, da cifragem do bloco e do selo. O desvio injetado (k_inj uns) fica abaixo de meio desvio padrão de d, então nenhum bloco gravado denuncia um ciclo injetado; a marca existe só no registro trancado. Em todo ciclo, marcado ou não, o bloco bruto passa pelo injetor e a contagem medida de bits alterados vai para o registro de fim de ciclo (item 3); fora dos ciclos marcados ela tem de ser 0. A injeção testa a cadeia inteira (leitura, XOR derivado, selo, análise) no caminho de PEDIDO; uma fase de máscara diferente entre injetor e analisador faria as injeções irem para o lado errado e reprovaria o portão. O caminho do alvo de PERGUNTA (R\* e polaridade) **não** é coberto pela injeção: cobrem-no o teste de referência com rodadas reais do quicknet no exame de admissão (3.8) e a conferência independente dos alvos na abertura (3.9) **[rodada 2 da auditoria do S3]**.
6. **O que fica em claro.** Depois do selo de cada ciclo: o bloco bruto (a chave efêmera está no selo), os hashes, os selos, as rodadas drand, a saúde da fonte e a rodada de liberação de cada registro. Antes do selo, nada do ciclo. Sem s, os blocos não dão S, porque o alvo é independente da fonte. O `/status-cego` funciona só com isso, ciclo a ciclo depois do selo. Não há bloco XOR gravado (3.2 passo 4).
7. **Sem olhada (T-150) [rodada 5; decisão do lead em 11/dez/2026].** A F1 não tem olhada intermediária. Todo registro, de sorteio e de fim de ciclo, é trancado para R_fim, e ninguém decifra nenhum antes da abertura. Uma olhada com a trava de tempo pediria uma segunda rodada de liberação e deixaria o Z da janela legível, depois dela, por qualquer um com o log (parecer do `engenheiro-pipeline`, 11/dez/2026, item 6; auditoria da rodada 4), além de exigir um corte de janela único. Sem olhada, o α inteiro vai para o teste final (3.6). Uma olhada pode voltar na F2, com desenho próprio (4.3).
8. **Abertura.** Depois que a rodada R_fim sai, a abertura (`/abrir-lacre`) baixa e verifica a assinatura de R_fim e decifra os registros; qualquer pessoa com o log e a assinatura pública de R_fim refaz isso. Cada registro é conferido contra o compromisso gravado antes de R\*; um registro que não decifre ou não confira reprova o portão (`config/parametros-porteiro.json`, bloco `portao_validade`). Antes do portão e do Z, o script de abertura confere: que todo selo tem o seu bloco (pelo menos uma das duas cópias), que decifra com a chave efêmera e tem o hash selado; o injetor (contagem 0 e hash do bruto igual ao gravado em todo ciclo não marcado; contagem k_inj e hashes diferentes em todo marcado); os alvos por uma implementação independente; a rodada de liberação de cada registro; e a **cobertura de carimbo** **[rodada 4]**: cada ciclo selado está coberto por uma cabeça da cadeia (a do próprio ciclo ou uma posterior) com atestação do OpenTimestamps num bloco do Bitcoin cujo horário, com uma folga para a imprecisão do horário dos blocos fixada na T-054, é anterior ao horário da rodada que libera o registro desse ciclo. Motivo: depois da liberação o s fica público, e quem tem o log poderia apagar os PEDIDO com s·d < 0 e refazer a cadeia (3.6; saída do script, seção 12, linha "seletivo"); uma cabeça carimbada antes da liberação, que a cadeia refeita não reproduz, denuncia a reescrita. Falha em qualquer um: **Inválido (artefato)** (3.9).
9. **Teste de aceite (T-156, com T-062) [ampliado nas rodadas 2, 3 e 4 da auditoria do S3].** Quatro partes, todas exigidas antes do selo:
   - **confidencialidade:** com acesso só à máquina, ao repositório e às rodadas do drand já publicadas, um script não recupera a condição, a direção, a polaridade nem a marca de injeção de nenhum ciclo, e o `/status-cego` segue funcionando. Todo registro aponta para R_fim, e decifrar antes dela falha. Com o daemon interrompido (SIGSTOP, SIGKILL, tomada) em instantes sorteados durante a geração, nenhum arquivo, log ou painel traz dado legível dos bits do ciclo não selado;
   - **persistência [rodada 4]:** N = 60 cortes de energia reais (máquina sem bateria ou desligamento forçado, não SIGKILL), em instantes sorteados entre o início da gravação do bloco (item 3, passo a) e 5 s depois do selo, com **zero selo sem bloco** (nenhum selo cujas duas cópias faltem ou não confiram) e, **[rodada 5]** depois de cada reinício, **cadeia do log verificável** pela regra de recuperação (item 3, passo c). Com zero falhas em 60 cortes, o limite superior de 95% da chance de falha por corte é 0,049; com 5 cortes reais na coleta, isso ainda deixa P(algum selo sem bloco) ≤ 0,221 (conta própria, saída do script, seção 13). O teste não prova chance zero; quem protege é o fsync com a cópia redundante, e o teste confere que o código os faz. A tarefa é do `engenheiro-pipeline` (T-058, T-059); N e janelas: `config/parametros-porteiro.json`, bloco `teste_de_aceite`;
   - **injetor de ponta a ponta:** o daemon roda inteiro com uma fonte de fixture (arquivo de bits conhecido) e uma rodada de liberação de teste já publicada, por pelo menos 2.000 ciclos (~600 PEDIDO, ~24 marcados). Exige-se: bloco bruto bit a bit idêntico à fixture em todo ciclo não marcado; exatamente k_inj inversões, todas na direção de s na saída XOR calculada pela função do analisador a partir do bruto gravado, em todo ciclo marcado; fração de marcados entre os PEDIDO compatível com 4% (intervalo binomial de 99%); contagem do registro de fim de ciclo igual à diferença real em todos os ciclos;
   - **predeterminação:** com `os.urandom` substituído por um gerador fixo, o daemon roda duas vezes com duas fixtures de áudio diferentes e produz exatamente os mesmos sorteios (condição, direção ou polaridade, texto, marca); o registro do sorteio é gravado antes da abertura do stream de áudio, conferido no log; nenhum caminho do código refaz o sorteio de um ciclo.

**O que o cegamento não cobre** (declarado antes) **[reescrito na rodada 4]**:
- **um processo com acesso à memória do daemon** (no macOS, ler a memória de outro processo exige root ou privilégio de depuração) **[reescrito no arremate da rodada 5]**. O s do ciclo existe em claro na memória do daemon enquanto os bits são gerados, e os bits também: a chave efêmera protege o disco, não a memória. Quem lê essa memória faz:
  - **o descarte seletivo:** lê o s e o d parcial ou completo do ciclo e mata o daemon antes do selo quando s·d < 0. O registro de sorteio já está gravado, então o teto de ciclos com lacre e sem registro (3.9) não se aplica; o T usa d_prev, e não o d do ciclo, então, com d sem correlação entre ciclos, T ~ N(0,1) e o portão passa; o bloco do ciclo perdido nunca decifra. No nulo, 86 perdas assim dão P(Z_dec ≥ 2,576) ≈ 0,34 e 200 dão ≈ 0,97, dentro dos tetos (conta própria, saída do script, seção 12, linha "seletivo");
  - **a edição da cauda do log:** com a mesma permissão, apaga da cauda do log, ainda não ancorada, os registros de um ciclo já selado com s·d < 0 e reinicia o daemon. A cadeia refeita é ancorada de novo antes de R_fim, e a cobertura de carimbo não vê isso;
  - também o descarte preditivo e a parada depois de espiar o Z, com os números do conluio da League (item abaixo).

  O descarte seletivo e a edição da cauda ficam limitados só pelos tetos gerais (144 desvios, 720 perdas), que não os limitam; **nem o T, nem o teto de ciclos com lacre e sem registro, nem a cobertura de carimbo os veem**. O hash do código selado não ajuda, porque o código do daemon não muda. É ataque ativo à máquina. Redução da exposição, por procedimento (T-058): daemon com hardened runtime e sem o entitlement `get-task-allow`, SIP ligado, usuário dedicado e nenhuma sessão root durante a coleta. Isso não fecha a porta; **a resposta estrutural é a segunda máquina da F2** (4.3);
- **a independência entre s e os bits em PEDIDO depende do código selado do daemon** **[rodada 2 da auditoria do S3]**. Sem semente comprometida, a abertura não consegue recalcular o sorteio; a ordem "registro antes dos bits" vale pela ordem do log que o próprio daemon escreve, e o OpenTimestamps não resolve segundos (T-149). Um sorteio feito depois da leitura, que reaproveite buffer de áudio ou que seja refeito conforme d e s faria s depender de d. Contra isso valem o teste de predeterminação (item 9) e o hash do código selado; não há conferência na abertura;
- **conluio de pelo menos t nós da League of Entropy.** Quem conspirasse decifraria cedo sem deixar rastro e, com acesso ao log, saberia o s de cada ciclo. O que isso permitiria, e o que o portão pega (conta própria, saída do script, seções 9 e 12):
  - **parar ou pausar depois de espiar o Z**, com d independente entre ciclos: α ≈ 0,0066 (paradas que aparecem como desvio) ou ≈ 0,0091 (disfarçadas de causa automática, até o teto total), com as perdas concentradas nos braços primários;
  - **descarte preditivo**, com deriva entre ciclos **[rodada 5: nos dois braços primários, simulado no calendário inteiro]**: sem o portão, o nulo cruza 2,576 em ≈ 0,012, 0,004, 0,020 e 0,73 das vezes com 144 perdas e ρ = 0,05, 0,1, 0,2 e 0,9, e em ≈ 0,015, 0,041, 0,22 e 1,00 com 720 perdas; feito só em PERGUNTA, em ≈ 0,004, 0,010, 0,018 e 0,63 e em ≈ 0,016, 0,040, 0,23 e 1,00. A estatística T (3.9) reprovou todos esses ataques (P(portão passa e Z_dec ≥ 2,576) = 0,000 nas dezesseis linhas, 1.000 experimentos cada); o T da rodada 4, só com PEDIDO, não teria visto nenhum dos ataques só em PERGUNTA (P(|T_ped| ≥ 3) = 0,000). Um atacante que conhece o portão e mantém |T| < 3 ainda chegou a ≈ 0,023 (144 perdas) e ≈ 0,079 (720) com ρ = 0,9, numa heurística, e a ≤ 0,010 com ρ ≤ 0,2; o teto aproximado do ganho desse atacante dá ≈ 0,053 e ≈ 0,19 com ρ = 0,9 e ≈ 0,014 com ρ = 0,2. Por isso a T-060 mede a autocorrelação de d entre ciclos consecutivos;
- **o fim da League of Entropy, ou uma rodada de liberação que nunca saia.** A documentação do drand diz que, se a rede encerrar e as chaves forem apagadas, as cifras para rodadas futuras ficam indecifráveis. Aí a F1 não abre: **Inválido (artefato)**, publicado. Isso não fabrica sinal. Uma parada ou atraso da rede só adia a abertura, porque a assinatura de uma rodada depende só do número dela; como a rede se recupera depois de uma parada longa não foi verificado (parecer do `engenheiro-pipeline`, 11/dez/2026);
- **provocar um Inválido** (apagar um bloco ou as provas do OpenTimestamps, passar do teto de desvios). Para quem não conhece o s, não fabrica um positivo: só invalida, e a F1 seguinte sai com a contagem das tentativas anteriores (3.9). **[arremate da rodada 5]** Para um processo com acesso à memória do daemon, apagar não é só provocar um Inválido: a edição da cauda do log, ainda não ancorada, tira os ciclos com s·d < 0 sem invalidar (primeiro item desta lista);
- provocar de propósito uma causa automática (tirar a tomada, desligar o Wi-Fi, desligar segurando o botão). Não fica impune: a rede local fora é desvio, toda perda, de qualquer causa salvo falta no registro público do drand, conta no teto total de 720 ciclos (3.6), pela ordem do item 3 a interrupção não vê os bits do ciclo interrompido, e, com a trava de tempo, ninguém sabe o s do ciclo que interrompe. Fica no log e no relatório.

---

## 8. Agentes e skills

### 8.1 Princípios da reconciliação

- O revisor tem **foco de engenharia**, não de ceticismo. É decisão de 11/dez (`1b - avaliacao-criador-de-skills.md` §5c, `1c` §2.2): a pergunta dele é "como isto daria positivo sem sinal real?". Por isso a "Banca Cética" dos cinco planos vira o `auditor-de-sinal`, e as lentes de Hyman, Jeffers e Alcock entram como **lista de modos de falha**, não como identidade.
- **A tese da interseção é do time de saberes.** Os consultores de lente e o conselho da proposta original saem, porque o `curador-da-tese` e as áreas de `fontes/` já cobrem o papel.
- **O REG caseiro está congelado.** Isso esvazia por ora a parte de firmware e eletrônica.
- **Modelo:** sempre definido **no spawn**. Os agentes têm `model` omitido ou `inherit` no frontmatter e `memory: local` (o repositório é público, conforme `1b - claude-code-specialist` §4.3). Os agentes ficam em `.claude/agents/` do projeto, que ainda não existe.
- **Peças de código, sem agente:** o daemon do Porteiro, o **injetor** (script de chave separada) e o placar. Os planos `sinal` e `ia-escala` propunham um "injetor cego" como agente; aqui ele vira código, porque uma chave lacrada não precisa de julgamento.

### 8.2 Agentes: o que fica, o que muda, o que sai

**Primeira onda (F0-F2):**

| Agente | Modelo no spawn | Papel no plano | Origem e reconciliação |
|---|---|---|---|
| `metodologo-reg` | opus | Pré-registros de F1, F2 e F3; poder; árvore; fonte única de parâmetros; texto para o OSF | **Fica e muda.** Absorve o `estatistico-preregistro` (CC specialist), o `pre-registrador` (mínimo), o "estatístico desenhista" (sinal) e o "arquiteto de pré-registro" (ia-escala). O foco muda do HI-LO tripolar do REG caseiro para a soma suave assinada do Porteiro. |
| `engenheiro-pipeline` | sonnet (opus em decisão de arquitetura) | Daemon, cliente drand com verificação, log, OpenTimestamps, leitor do microfone e do TrueRNG, health tests, injetor | **Muda: é o `engenheiro-reg` renomeado.** Firmware e eletrônica saem do escopo até a F5; se voltarem, o agente reabre esse escopo. Absorve `porteiro-dev` e `engenheiro-interfone`. |
| `analista-reg` | sonnet | Analisador validado, time slides, V̂ empírica, execução do script congelado na abertura | **Fica.** Absorve o `analista-dados-reg`, o "analista cego" e o "analista de desblindagem". |
| `auditor-de-sinal` | opus | Revisa cada pré-registro antes de selar e cada abertura antes de publicar. Só lê; emite parecer `aprovado`, `com ressalvas` ou `bloqueado`. | **Muda de nome e de foco.** É o `cetico-interno` (prompts e CC specialist) com o foco de engenharia decidido em 11/dez. Absorve a "Banca Cética" dos cinco planos. |

**Saberes (`/time-saberes`, já em criação):**

| Agente | Modelo | Papel no plano |
|---|---|---|
| `curador-da-tese` | opus | Monta o **banco de chamadas** com as áreas. Transforma convergências em previsões rivais e as entrega ao `metodologo-reg` (seção 6.2). Absorve o `redator-de-evocacoes` (interfone), o "Tradutor de Tradições" (tradições), o "Curador de tradições" (ia-escala) e o "Consultor de tradições" (sinal). |
| `espiritismo`, `abraamico`, `oriente`, `esoterismo`, `pesquisa-psiquica`, `ciencia` | opus | Respondem pelo próprio acervo de `fontes/<área>/`. `espiritismo` cobre Kardec em 3 camadas (o `consultor-espirita` dos planos). `ciencia` traz o estado da evidência. |
| `mente-e-cerebro`, `sinal-e-metodo` | opus | **Reconciliar:** a `SKILL.md` em criação já lista essas duas áreas (8 no total), mas `fontes/` tem só 6 pastas e o `1c` previa 6. A regra do `1c` §2.3 diz que área nova só entra com corpus primário próprio. Decidir se ganham pasta em `fontes/` ou se viram perguntas-padrão do curador. Os temas delas vêm de `intersecoes/`. |
| Bibliotecário (`pesquisador-de-pensadores`) | sonnet | Amplia o acervo sob aprovação (regra de licença do `1c` §3.3). **Fica.** |

**Segunda onda (sem pressa; nada da F1 depende deles):**

| Agente | Modelo | Decisão |
|---|---|---|
| `teorico-tri` | opus | **Fica e muda.** A tarefa passa a ser a tabela de modelos rivais com assinatura e critério de refutação, e a reescrita do doc 3 §4. |
| `auditor-de-fontes` | sonnet | **Fica.** Funde o `pesquisador-bibliografico` (prompts), o `auditor-citacoes` (CC) e o `auditor-de-fontes` (skills): conferência de `docs/4-referencias/`, PortREG e críticas. |
| `redator-autoral` | sonnet | **Fica, adiado.** Funde com o `redator-editor` (CC). README, docs 1-3 e publicação dos resultados. |
| `articulador-casas` | sonnet | **Novo** (vem de tradições), **adiado até a F3**: convite às casas, consentimento, LGPD e ata. |
| `estrategista-divulgacao` | — | **Adiado.** Só depois da F1 publicada. |

**Saem:**
- `consultor-religiao`, `consultor-espiritualidade`, `consultor-ciencia` e `conselho-intersecao` (prompts): substituídos pelo time de saberes;
- `pesquisador-intersecao` (CC): idem;
- `estatistico-preregistro` e `analista-dados-reg` (CC): fundidos acima;
- o "auditor diário" (interfone, ia-escala) vira a skill `/status-cego` em haiku, sem agente;
- o "injetor cego" vira código.

### 8.3 Skills

**P0, necessárias para a F0 e a F1:**

| Skill | Execução | Faz | Funde |
|---|---|---|---|
| `exame-de-admissao` | fork · sonnet · agente `analista-reg` | 5.000 experimentos nulos (e os cenários de estresse da variância), injeção de poder e cobertura do ε_sup, com os critérios de 3.8 (corrigido em 11/dez/2026, contradição achada no teste S3). Roda a cada mudança no analisador. | `validar-analisador` (skills), `validar-analise-reg` (CC), `/ensaio-nulo` (interfone) |
| `selar` | fork · haiku · `effort: low` | Nonce, SHA-256, OpenTimestamps e log. Sela pré-registro, script de análise, banco de chamadas e os parâmetros da trava de tempo (cadeia e chave pública da quicknet, rodada R_fim; §7.1). | `selar-documento`, `proof-of-intent`, `/pre-registrar`, `/registrar-fase` |
| `status-cego` | fork · haiku · `effort: low` | Saúde do sistema: ciclos, selos, assinaturas, health tests, lacunas. **Nunca mostra o Z.** | `painel-saude`, `auditar-fonte`, `/status-porteiro` |
| `abrir-lacre` | `disable-model-invocation: true` (só o dono dispara) · fork · sonnet | Confere hashes, baixa e verifica a assinatura da rodada de liberação R_fim, decifra os registros trancados (§7.1) e confere os compromissos, roda o script congelado uma vez e entrega ao `auditor-de-sinal` | `/abrir-lacre`, `abrir-dados`, `/desblindar`, `placar-selado`, `analisar-lote` |
| `controle-de-qualidade` | fork · opus · agente `auditor-de-sinal` | Parecer antes de selar ou publicar | `revisao-cetica` (CC) |
| `atualizar-memoria` | inline | Sincroniza o `memory/` do projeto e o auto-memory | `fechar-sessao` (CC) |

**P1:**
- `pesquisar`, `verificar-fontes` e `leitura-critica`, no serviço do time de saberes e do `auditor-de-fontes`;
- `ficha-falsificabilidade`, para o `teorico-tri`.

**P2 (a partir da F3):**
- `registrar-sessao`, que **muda**: deixa de sortear HI/LO/BL do REG caseiro e passa a abrir sessão humana com envelope criptográfico, portão de prontidão e ata;
- `sincronizar-parametros`.

**Sai:** `mapa-intersecao`, já absorvida pelo curador.

### 8.4 Ordem de criação

1. `metodologo-reg`, `engenheiro-pipeline`, `analista-reg` e `auditor-de-sinal`, mais `exame-de-admissao`, `selar` e `controle-de-qualidade`. Criar num turno e spawnar só no turno seguinte (a definição só é relida aí).
2. Fechar o `/time-saberes` (6 ou 8 áreas) e pedir o banco de chamadas.
3. `status-cego` e `abrir-lacre` antes de ligar a coleta.

---

## 9. Decisões que só o dono pode tomar

| # | Decisão | Recomendação deste plano |
|---|---|---|
| 1 | **Aceitar o critério de fracasso antes de começar.** Um nulo é resultado e se publica; "ninguém atendeu" não é saída admitida. | Aceitar e assinar no pré-registro. Sem isso, o plano perde o valor. |
| 2 | Começar com o microfone do Mac (R$ 0) | Sim |
| 3 | **Encomendar 1 TrueRNG v3 agora** (~US$ 40-99 + importação, a confirmar) ou só depois da F1 | Agora: a F2 depende dele para ter poder na escala do PortREG, e a entrega é o gargalo |
| 4 | Congelar o REG-Schumann e a compra dos 31 itens | Congelar |
| 5 | Mac ligado 24/7 por ~4 semanas, ou um Raspberry Pi | Mac primeiro |
| 6 | Conta no OSF; pré-registro público já ou com embargo; nome do dono público | Público, com hash e OpenTimestamps |
| 7 | Chave da API da Anthropic em `.env` (regra do projeto) e teto de gasto | Teto de US$ 10/mês até a F3 (o Moinho pede ~US$ 25/mês) |
| 8 | Cegamento da coleta (condição, direção e injeção; §7.1): trava de tempo do drand, sem guardião de chave, com o resíduo declarado (conluio da League of Entropy, fim da rede, instrumentação do daemon) | Adotar a trava de tempo (decisão do lead na rodada 4 da auditoria do S3, sobre parecer do `engenheiro-pipeline`); o dono confirma na T-042 |
| 9 | Tradições no banco de chamadas: evocação nominal de mortos sim ou não; Umbanda só com praticantes | Convite aberto sem nomes. Umbanda só com autorização. |
| 10 | Interlocução com casa espírita, médium e NUPES para a F3 | Começar a conversa só depois da F1 publicada |
| 11 | O dono como operador na F3 (30-45 min/dia) | Decidir antes da F3 |
| 12 | Fazer a Trilha M (autoexperimento moral, 8 semanas); usar wearable | Sim, com diário e humor no mínimo |
| 13 | Separar publicamente o REG da TCI e reposicionar o README | Sim, depois do pré-registro da F1 |
| 14 | A campanha de e-mail continua suspensa até a F1 publicada | Sim |
| 15 | O `/time-saberes` fica com 6 ou 8 áreas (`mente-e-cerebro`, `sinal-e-metodo`) | 8, se cada uma ganhar corpus em `fontes/`; senão, viram perguntas-padrão do curador |
| 16 | Pendências antigas: licença (CC BY 4.0 + MIT sugeridos) e limpeza do histórico | Licença antes de publicar o kit |

---

## Anexo: ranking dos 5 planos

| Posição | Plano | Média | Velocidade | Informação | Visão |
|---|---|---|---|---|---|
| 1º | Interfone Primeiro | 7,67 | 7,5 | 7,0 | 8,5 |
| 2º | O mínimo e o mais rápido | 7,50 | 9,0 | 6,5 | 7,0 |
| 3º | Engenharia de sinal e estatística | 7,33 | 7,0 | 8,5 | 6,5 |
| 4º | IA em escala | 7,17 | 6,0 | 7,5 | 8,0 |
| 5º | As tradições ditam o método | 6,17 | 4,5 | 5,0 | 9,0 |

**1º. Interfone Primeiro (`interfone`).** Trata o interfone como um canal binário com ruído e testa primeiro um "Porteiro codificado": a cada minuto, uma pergunta sobre a rodada drand futura, respondida por 10⁶ bits de um TrueRNG, com um segundo TrueRNG como testemunha que nunca decide. O primário é único (Z = Σsᵢzᵢ/√n, n = 1.000). Os braços de F2 (Corrente, Moinho, Oráculo do Livro) ficam pré-registrados desde já, e na F3 vêm Hadamard, pilotos, SPRT e a Caixa Postal. Venceu por ser o que mais caminha até o interfone de conteúdo. Perdeu pontos pela dependência de importar dois RNGs, pelo buraco entre os critérios de sucesso e de fracasso, pelo teto de ε que não alcança a escala do PortREG e pela ausência da lei moral.

**2º. O mínimo e o mais rápido (`minimo`).** Começa com o microfone do Mac como fonte, com R$ 0 de compra e a primeira resposta em ~5-6 dias. O argumento é que, com gabarito externo e futuro, uma fonte imperfeita só aumenta a variância. Separa o braço PEDIDO (PK com direção conhecida) do braço PERGUNTA (informação) e do SILÊNCIO. Transforma Kardec em hipóteses que se excluem (A Gênese XIV-14, LM 74, 143 e 318) e rejeita automaticamente qualquer commit posterior ao alvo. Os pontos fracos foram a dúvida sobre o processamento do áudio no macOS, a falta de testemunha e de time slides, o plano B pela ANU, que não fecha a conta (~US$ 440/dia), e a pouca ambição rumo ao interfone de conteúdo.

**3º. Engenharia de sinal e estatística (`sinal`).** Pergunta "de que tipo é o efeito" com um fatorial de 18 células: chamada, fluxo (XOR, hash ou PRNG) e N oficial. Os prefixos aninhados de um mesmo bloco de 10⁷ bits fazem todo ciclo alimentar a curva em √N. Tem dois primários com Bonferroni e limite de ε abaixo de 6,3e-6 numa semana, o único que alcança a escala do PortREG. Traz a tabela de assinaturas por modelo e o aviso de que um positivo significa "processo orientado a meta", não "Espírito". Foi o melhor em informação. Perdeu em visão (frio, de laboratório), em velocidade (2 RNGs, sensores, complexidade com risco de bug) e por um critério de sucesso conjuntivo que rejeitaria um efeito de meta real.

**4º. IA em escala (`ia-escala`).** Usa a cadência máxima do drand (uma pergunta a cada 3 s, 28.800 por dia) para juntar ~8e10 bits em 7 dias. A condição é sorteada por HMAC, com o hash da semente publicado antes. Faz injeção cega em produção (no estilo do LIGO) e tem SILÊNCIO ativo com TTS na "sala do Porteiro". Sua melhor ideia é a regra oracular como previsão rival: a alta cadência contra uma pergunta sincera por dia. Perdeu pela injeção subdimensionada (z ≈ 1,5, que tornaria qualquer nulo inválido pela própria regra), pela cadência que contamina o contraste CHAMADA/SILÊNCIO, pela dependência de ~333 kbit/s não medidos e pelas 3-4 semanas até a primeira resposta.

**5º. As tradições ditam o método (`tradicoes`).** Copia as regras das tradições ao pé da letra numa "tiptologia eletrônica com envelope lacrado": casa espírita, médium, prece canônica, código de sinais, 25 perguntas por sessão, feedback com trecho do Evangelho e um braço sem médium em paralelo, para testar o LM 74. A F2 disseca a receita sorteando os ingredientes. Foi o mais fiel à tese da interseção (visão 9) e o único que trouxe a lei de ação e reação moral, com um autoexperimento pró-social. Ficou em último por ser o mais lento (8-10 semanas e dependência de recrutar uma casa), por ter poder só para acertos de 60% ou mais e por uma olhada intermediária e uma extensão sem gasto de α declarado.
