# Interseção: engenharia da fonte de aleatoriedade e dos sensores

> Domínio: geradores de números aleatórios (quânticos, ruído de avalanche/zener, pseudoaleatórios), desviesamento, testes estatísticos, blindagem, magnetometria, ressonância Schumann, sensores ambientais e REGs comerciais.
> Pergunta-guia: **o que esse domínio já resolveu que diz COMO fazer o REG caseiro do projeto funcionar e responder alguma coisa?**
> Data: 11/12/2026. Legenda de confiança: **estabelecido** (consenso técnico ou dado direto), **controverso** (há dados publicados, mas contestados ou não replicados), **especulativo** (ideia nova ou inferência sem teste).
> Fontes conferidas nesta pesquisa trazem link. Itens que citei de memória e não consegui abrir nesta sessão estão marcados **[não confirmado nesta pesquisa]**. A cota de buscas da sessão acabou no meio do trabalho, então alguns preços e status de produtos ficaram sem confirmação (marcados).

---

## 1. O que esse domínio já resolveu (estado da arte)

### 1.1 Engenharia de RNG físico: resolvido e maduro

| Tema | O que se sabe | Fonte |
|---|---|---|
| Fontes físicas usadas em REGs de pesquisa | Ruído térmico (Johnson) de resistor (PEAR PortREG), FET/tunelamento (Mindsong MicroREG), dois diodos zener com XOR (Orion), corrente reversa de diodo por tunelamento (Psyleron), decaimento radioativo Sr-90 (Schmidt), óptica quântica (Quantis). | [GCP, REG devices](https://www.global-mind.org/reg.html); Collesso, Forrester & Barušs 2021 (JSE 35(2), p. 320); [fourmilab, Schmidt 1974](https://fourmilab.ch/rpkp/comparison.html); [IDQ Quantis](https://www.idquantique.com/random-number-generation/products/quantis-random-number-generator/) |
| Formato de dados padrão da área | Trial = soma de **200 bits**; GCP grava 1 trial/s; PEAR amostrava a ~1 kHz; calibração com **1 milhão ou mais de trials** e testes de runs, autocorrelação, assimetria e curtose. | [GCP, REG devices](https://www.global-mind.org/reg.html) |
| Máscara XOR | PEAR: XOR com 1010...; Mindsong: máscara de 560 bits (70 bytes com quatro 1s e quatro 0s); Orion: XOR entre duas fontes. O XOR **força P(1)=0,5** mesmo com deriva térmica, mas **não corrige a variância** (que fica N·p·(1−p)) nem os momentos pares. | [GCP, XOR](https://www.global-mind.org/xor.html) (notas de York Dobyns e Peter Bancel) |
| Extrator de von Neumann | Pares 01→0, 10→1, descarta 00 e 11. Tolera viés constante, mas **exige bits independentes**; com correlação entre bits vizinhos a saída deixa de ser uniforme. | [Wikipedia, Randomness extractor](https://en.wikipedia.org/wiki/Randomness_extractor) |
| Validação de fonte de entropia | NIST SP 800-90B (jan/2018): princípios de projeto, *health tests* e estimativa de min-entropia para fontes de entropia. Os testes clássicos são o *Repetition Count Test* e o *Adaptive Proportion Test* [detalhe dos testes não confirmado nesta pesquisa; está no PDF]. | [NIST SP 800-90B](https://csrc.nist.gov/pubs/sp/800/90/b/final) |
| Bateria de testes | Dieharder (R. G. Brown, Duke) estende o Diehard de Marsaglia e incorpora testes do NIST STS. Precisa de **muito dado**: se o arquivo acabar, ele rebobina e os p-valores ficam errados. Passar nos testes é indício de qualidade, não prova. | [Dieharder](https://webhome.phy.duke.edu/~rgb/General/dieharder.php) |
| RNG interno do ESP32 | `esp_random()` só é verdadeiramente aleatório com Wi-Fi/BT ligado ou com o SAR ADC habilitado (`bootloader_random_enable()`). **Sem isso, é pseudoaleatório.** `bootloader_random_disable()` é obrigatório antes de usar ADC, I2S ou rádio. | [Espressif, Random Number Generation](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/random.html) |

### 1.2 Blindagem e campos: resolvido na física

- **Faraday (alumínio, cobre, tela)** blinda campo elétrico e RF. Para campo magnético, só funciona bem em RF (a Wikipedia cita acima de ~100 kHz). **Não** blinda campo magnético estático nem de baixa frequência, como 7,83 Hz. O Mapa do Projeto (4.3) já calculou profundidade de pele de ~29 mm no alumínio a 7,83 Hz. ([Wikipedia, Mu-metal](https://en.wikipedia.org/wiki/Mu-metal))
- **Mu-metal** não "bloqueia": desvia o fluxo por um caminho de baixa relutância. Tem permeabilidade relativa de 80.000 a 100.000 (aço comum: alguns milhares). Perde permeabilidade se for dobrado ou sofrer choque depois do recozimento em hidrogênio. Blindagem séria usa várias camadas, com aço por fora para não saturar. (mesma fonte)

### 1.3 Ressonância Schumann: o fenômeno físico é real; a biologia é outra história

- Fundamental em ~7,83 Hz e harmônicos em ~14,1, 20,3, 26,3 e 32,5 Hz. Amplitude magnética de **~1 pT** (o campo da Terra tem 30–50 µT, ou seja, 30 a 50 milhões de vezes mais) e elétrica de ~300 µV/m. Varia ao longo do dia conforme os centros de raios (Ásia ~9 UT, África ~14 UT, América do Sul ~20 UT). ([Wikipedia, Schumann resonances](https://en.wikipedia.org/wiki/Schumann_resonances), que cita Price, Pechony & Greenberg 2006)
- **Biologia:** a página técnica da Wikipedia não traz nenhum efeito biológico estabelecido. Há trabalhos antigos sobre ritmos circadianos em bunker blindado (Rütger Wever, Andechs, anos 1960–70) que relataram efeito de campos de ~10 Hz [não confirmado nesta pesquisa]. Classificação: **controverso a especulativo**. Não há base estabelecida para dizer que "sintonizar em 7,83 Hz" amplifica alguma coisa.

### 1.4 Tipo de fonte e efeitos de intenção: o que a parapsicologia relata (controverso)

| Estudo | Fontes comparadas | Resultado relatado |
|---|---|---|
| Schmidt 1974, *J. Parapsychology* 38:47-55 | Simples (Sr-90 + contador Geiger) vs. complexa (gerador rápido) | Confirmatório: 55,3% (S, CR 4,40) vs. 53,8% (C, CR 3,0). **Sem diferença significativa entre fontes.** Schmidt propôs a "hipótese de equivalência": o efeito independe da complexidade da fonte, desde que as condições sensoriais sejam as mesmas. Calibração: 49,96% (S) e 49,8% (C) em ~40.306 números. ([fourmilab](https://fourmilab.ch/rpkp/comparison.html)) |
| Jahn, Dunne, Nelson, Dobyns & Bradish 1997, *J. Scientific Exploration* 11(3):345-367 | Placa de ruído comercial (Elgenco), pseudoaleatório algorítmico (Turbo Basic), registrador de deslocamento de 31 flip-flops, **híbrido** (registrador com clock dirigido por elemento analógico), cascata mecânica (RMC) | Efeito de ~10⁻⁴ bit por bit, composto > 7σ (p ≈ 3,5×10⁻¹³), HI-LO z = 3,81 [esclarecido na verificação, no TXT 04: o 7,18σ é o composto ponderado pelos dados de **todas** as fontes físicas (Tabela 3); o z = 3,81 é só o experimento de referência (diodo, local)]. Fontes físicas com magnitudes "comparáveis". **As duas fontes totalmente determinísticas deram desvio nulo; o híbrido, que mantém um elemento físico, deu efeito.** O REG tinha "monitores de tensão e térmicos". ([reprint metapsychique.org](https://www.metapsychique.org/?p=230)) |
| Citação de Jahn et al. 1987 por Collesso et al. 2021 | PseudoREG no PEAR | "29 séries com PseudoREG" teriam dado desvios significativos. **Isso contradiz o resumo de 1997.** [verificação: o texto de 1997 (TXT 04) é explícito, com nulo nas fontes determinísticas (PDLR, APL, APR, APC; composto z ≈ −0,67) e "the 'Decision Augmentation Theory'... is clearly incompatible with this observed difference". A citação de 1987 via Collesso **não foi conferida na fonte primária**.] O Mapa (4.2) registra que, em 2005, o PEAR disse que a questão do pseudoaleatório "permanece sem resolução". Divergência aberta na própria literatura do PEAR. |
| Collesso, Forrester & Barušs 2021, *JSE* 35(2):311-344, doi:10.31275/20211891 | Exp. 1: **PseudoREG usado por erro de programação**. Exp. 2: REG Psyleron real, com meditação e visualização | Exp. 1 nulo, t(29) = −1,26, p = 0,22. Exp. 2 significativo, t(29) = 2,66, p = 0,01, d = 0,49. Diferença entre os experimentos: t(58) = −2,69, p = 0,009. **Fonte e meditação ficaram confundidas**, e os autores dizem que **não fizeram calibração nem rodadas de controle**. N = 30 por experimento. (PDF do JSE, p. 311, 321, 331-333) |
| Maier, Dechamps & Pflitsch 2018, *Frontiers in Psychology* 9:379 | QRNG Quantis (IDQ), sem buffer; 12.571 participantes online; parada sequencial em BF = 10 | **BF01 = 10,07 a favor do nulo.** Média de 50,02%; simulação sem observador 50,00%. Os autores tentaram ainda um padrão oscilatório *post hoc* (modelo de von Lucadou). ([PMC5872141](https://pmc.ncbi.nlm.nih.gov/articles/PMC5872141)) |
| Grote 2018, *Frontiers in Psychology* 9:1350 (comentário) | Reanálise do padrão oscilatório de Maier et al. | Com 1.000 permutações, p ≈ 0,328: o padrão é compatível com acaso [conferido na verificação: "General Commentary", 1.000 permutações dos 12.571 pontos, p = 0,328]. Uma oscilação constante do efeito sempre parece "declínio" num gráfico de z cumulativo. ([Frontiers](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.01350/full)) |
| Bancel 2016/2017, *Explore* 13(2):94-101, doi:10.1016/j.explore.2016.12.003 | Rede GCP com dispositivos e máscaras XOR diferentes | O GCP rejeita o nulo em ~7σ em ~500 eventos. Bancel argumenta que, como os dispositivos usam XORs incompatíveis, um "campo físico" não explicaria a correlação. Ele interpreta o resultado como **efeito orientado ao objetivo** e ligado a indivíduos, possivelmente o próprio experimentador ao escolher horários e parâmetros (parente da Decision Augmentation Theory de May et al.). Roger Nelson contesta. (resumos secundários; ver [psi-encyclopedia](https://psi-encyclopedia.spr.ac.uk/articles/global-consciousness-theories/)) |
| Pallikari 2015, arXiv:1507.02219 (preprint) | Reanálise de meta-análise | Conclui que não há validação da interação cérebro-máquina sem dispositivo de interface e atribui a evidência aparente a erros de coleta e análise e ao efeito de expectativa do experimentador. ([arXiv](https://arxiv.org/abs/1507.02219)) |

**Síntese honesta:** a engenharia sabe fazer fontes aleatórias boas e verificáveis (**estabelecido**). Se o **tipo** de fonte importa para o efeito de intenção, ninguém resolveu. Schmidt e o PEAR dizem que fontes físicas diferentes dão efeito parecido. O PEAR de 1997 diz que fonte determinística dá nulo, mas outra citação do próprio PEAR diz o contrário. Bancel lê os dados do GCP como efeito que age no **resultado final**, e não na física da fonte. O maior estudo com QRNG (Maier 2018) deu nulo forte. Tudo isso é **controverso**. E é exatamente aí que o projeto pode contribuir: pode testar o tipo de fonte de forma barata, o que quase ninguém fez com desenho limpo.

---

## 2. Respostas transferíveis

### R1. Transformar o "tipo de fonte" num fator do experimento, sorteado e cego

- **(a) O que foi feito lá.** Schmidt (1974) alternou duas fontes de complexidade diferente e não achou diferença. O PEAR (1997) comparou fontes físicas, pseudoaleatórias e híbridas: as determinísticas deram nulo e as híbridas deram efeito. Barušs (2021) acabou rodando um PseudoREG sem querer, e isso misturou o tipo de fonte com a meditação.
- **(b) Analogia.** A T.R.I. afirma um mecanismo físico específico: "modulação local da estatística de elétrons no circuito". Esse mecanismo faz uma **previsão diferenciadora**. Se ele estiver certo, o efeito aparece no ruído do BC547 e **some** numa sequência pseudoaleatória pré-gerada. Se o efeito for "orientado ao objetivo" (Bancel) ou de seleção (DAT), ele aparece também no pseudoaleatório, ou aparece em qualquer fonte que alimente o feedback.
- **(c) Como aplicar.**
  - **Hardware/firmware:** três canais por trial, escolhidos por sorteio. (1) BC547 → ADC → bit. (2) RNG interno do ESP32 com SAR ADC habilitado. Atenção: `bootloader_random_disable()` é obrigatório antes de usar o ADC do canal 1, então os dois não podem rodar ao mesmo tempo. Na prática, use **blocos alternados** ou um segundo microcontrolador. (3) Pseudoaleatório **pré-gerado** a partir de uma semente commitada com SHA-256 e OpenTimestamps antes da sessão.
  - **Protocolo:** o operador e quem analisa não sabem qual canal está ativo. A lista de sorteio é gerada antes e commitada por hash. Cada trial grava `source_id`. Isso evita o erro de Barušs: a fonte usada fica registrada e auditável em cada trial.
  - **Análise:** um modelo pré-registrado com o efeito de intenção (HI−LO) por fonte e com o teste da interação intenção × fonte.
- **(d) Confiança.** Técnica: **estabelecido** (o sorteio e o log são triviais). Hipótese sobre o resultado: **controverso**.

### R2. A escolha do desviesamento é uma escolha teórica: grave o bruto e decida antes o que vira desfecho

- **(a) O que foi feito lá.** O PEAR e o GCP usam máscara XOR para anular a deriva da média. Dobyns e Bancel notam que o XOR força a média a 0,5, mas deixa a variância e os momentos pares tortos. Produtos comerciais como o TrueRNG fazem "whitening" interno, e esse branqueamento costuma ser criptográfico ou algorítmico [método exato não confirmado nesta pesquisa]. O argumento central de Bancel usa justamente o XOR: um viés **físico** na fonte seria cancelado pela máscara, então, se o efeito sobrevive ao XOR, ele não é um simples viés físico.
- **(b) Analogia.** O projeto tem um viés conhecido: limiar fixo em 2048 com o ADC centrado perto de 2000 (Mapa 4.3, item 2). Isso fabrica Z falso. Ao mesmo tempo, **cada camada de processamento muda o que "intenção" consegue mover.** Um hash destrói qualquer viés pequeno nos bits brutos. Um XOR alternado cancela viés constante, mas preserva um viés que alterne em fase com a máscara.
- **(c) Como aplicar.**
  - **Firmware:** grave **três fluxos**. (i) A amostra bruta do ADC, 12 bits. (ii) O bit bruto, com limiar adaptativo (mediana móvel de calibração) no lugar do 2048 fixo. (iii) O bit com XOR 1010.... A máscara é o padrão PEAR, documentado e simples.
  - **Pré-registro:** o desfecho primário é o fluxo XOR, como no PEAR, para comparar com a literatura. Os demais são exploratórios.
  - **Não use** como desfecho primário fonte com whitening criptográfico (TrueRNG, `esp_random`). Use essas fontes como **controle mecanístico** (ver E2).
  - **Von Neumann:** só serve se a autocorrelação de lag 1 for desprezível. Meça antes. Ele também reduz muito a taxa de bits: com p ≈ 0,5, fica com cerca de 1/4 dos bits [cálculo padrão; não conferido em fonte nesta pesquisa].
- **(d) Confiança.** Técnica de desviesamento: **estabelecido**. Leitura de que o efeito sobreviver ou não ao XOR/hash revela o mecanismo: **controverso** (argumento de Bancel, contestado por Nelson).

### R3. Calibração contínua e *health tests* de engenharia: o REG precisa provar que é aleatório enquanto mede

- **(a) O que foi feito lá.** O PEAR calibrava "extensa e frequentemente, sem operador", e o GCP calibra com mais de 1 milhão de trials. O NIST SP 800-90B exige *health tests* contínuos na fonte de entropia. Dieharder e NIST STS validam offline. A Quantis passou em SP 800-22, SP 800-90B e Dieharder.
- **(b) Analogia.** O projeto ainda não tem dados (Mapa 1). O primeiro produto do REG não é "efeito"; é **um arquivo de calibração que passa nos testes**. Sem isso, qualquer Z é suspeito. Barušs (2021) não fez calibração e por isso o resultado dele fica difícil de interpretar.
- **(c) Como aplicar.**
  - **Firmware:** contadores de *health test* contínuos, como repetição de valores e proporção numa janela, no estilo SP 800-90B. Se o teste disparar, o firmware marca o bloco como inválido **antes** da análise.
  - **Protocolo:** fase 0 só de calibração. Pelo menos 1 milhão de trials de 200 bits (~55 h a 1 kHz) sem ninguém. Rode Dieharder (`-g 201`, arquivo bruto) e NIST STS no fluxo XOR **e** no bruto. Gere arquivo suficiente para o Dieharder não rebobinar.
  - **Análise:** intercale blocos de calibração não anunciados entre as sessões de intenção. Esses blocos servem de controle "sem ninguém" no mesmo dia e no mesmo ambiente.
- **(d) Confiança.** **Estabelecido.**

### R4. Registrar o ambiente junto, como covariável e como "sentinela de artefato"

- **(a) O que foi feito lá.** O REG do PEAR tinha monitores de tensão e de temperatura (Jahn 1997). O GCP justifica o XOR pela deriva por temperatura, campo e envelhecimento. Na física de semicondutores, a tensão de ruptura por avalanche varia com a temperatura (coeficiente positivo) [princípio-padrão; valor para o BC547 não confirmado nesta pesquisa].
- **(b) Analogia.** O projeto tem fontes de artefato conhecidas (Mapa 4.3, item 5): bobina de ~0,4 A no mesmo trilho do ADC, DAC a ~2 kHz contra amostragem a 1 kHz, Wi-Fi dentro da gaiola, alimentação sem documentação. Qualquer uma delas imita um efeito "on/off".
- **(c) Como aplicar.** Some ao ESP32, por I²C ou 1-Wire, sensores baratos e comuns (modelos citados como exemplo; preços não confirmados):
  - **Temperatura** junto ao BC547 (ex.: DS18B20);
  - **Tensão e corrente** do trilho do ADC (ex.: INA219);
  - **Magnetômetro de 3 eixos** (ex.: QMC5883L, MMC5603), para registrar o campo real da bobina e do ambiente;
  - **Estado do rádio** Wi-Fi/BT, uma flag por bloco.

  Faça log por trial ou por segundo. No pré-registro, declare: (1) teste de que temperatura, tensão e campo **não diferem** entre HI, LO e BL; (2) inclusão como covariáveis. Puxe também o índice Kp (atividade geomagnética, NOAA) por sessão, como covariável **exploratória**.
- **(d) Confiança.** Engenharia: **estabelecido**. Uma relação entre atividade geomagnética e efeitos psi: **especulativo** [há literatura de Persinger e Spottiswoode, não conferida nesta pesquisa].

### R5. Bobina "Schumann": use controle sham bifilar e meça o campo, porque a bobina não "reforça" a Schumann

- **(a) O que foi feito lá.** Em bioeletromagnetismo, a prática de duplo-cego é a bobina **bifilar**: dois fios enrolados juntos. Corrente no mesmo sentido gera campo. Corrente em sentidos opostos gera campo quase nulo, com a mesma corrente, o mesmo calor e o mesmo ruído elétrico. Um exemplo é Wang et al. 2019, *eNeuro* (laboratório de Kirschvink), sobre o campo geomagnético e a onda alfa [não confirmado nesta pesquisa]. Da física: a Schumann natural tem ~1 pT.
- **(b) Analogia.** Uma espira simples tem campo no centro B = µ₀·N·I/(2R). Com N = 100 espiras, I = 0,4 A e R = 10 cm, isso dá ~250 µT. Esse valor é **da ordem de 10⁸ vezes a Schumann natural** e até maior que o campo da Terra. Os parâmetros reais da bobina do projeto não foram conferidos aqui; o cálculo só ilustra a ordem de grandeza. Ou seja: a bobina não "sintoniza" a ressonância da Terra. Ela é um campo ELF artificial forte, que também pode induzir tensão no circuito do REG. Alumínio não blinda isso, e mu-metal só blinda com várias camadas e com cuidado.
- **(c) Como aplicar.**
  - **Hardware:** bobina bifilar com relé de inversão. São três condições sorteadas pelo firmware: campo, sham (corrente oposta) e desligada. O operador não sabe qual está ativa.
  - **Alimentação:** bateria **separada** para a bobina. Aterramento estrela.
  - **Medição:** o magnetômetro confirma, no log, o campo de cada condição.
  - **Teste de artefato:** rode bobina × sham × off **sem operador** primeiro. Se o REG distinguir essas condições sozinho, há acoplamento elétrico e não dá para testar a hipótese.
  - **Teoria:** se a T.R.I. quer usar a Schumann, precisa dizer **qual intensidade e por quê**. "7,83 Hz" sozinho não é especificação.
- **(d) Confiança.** Técnica do sham e cálculo do campo: **estabelecido**. Efeito biológico ou psi da Schumann: **especulativo**.

### R6. Estatística sequencial com regra de parada pré-registrada, e nulo por permutação para qualquer padrão "descoberto"

- **(a) O que foi feito lá.** Maier et al. (2018) usaram um desenho sequencial bayesiano com parada em BF = 10 e uma simulação sem observador como controle. Grote (2018) mostrou que o padrão oscilatório *post hoc* some quando comparado a 1.000 conjuntos permutados.
- **(b) Analogia.** Com ~10⁻⁴ bit/bit, a conta é: z = 2δ√N, então N ≈ (z/2δ)² ≈ 10⁸ bits para z = 2. Isso dá ~500 mil trials de 200 bits, ou ~28 h de intenção **por condição** a 1 kHz. Um tamanho fixo e enorme é inviável para uma pessoa só. O desenho sequencial permite parar cedo se o nulo ficar claro, sem inflar o falso positivo. O teste por permutação protege o dono da tentação de ver padrões (Mapa 4.6, risco pessoal).
- **(c) Como aplicar.** Pré-registre no OSF: desfecho primário, priors, BF de parada (ex.: 10 para H1 ou H0) e um teto de trials. Todo padrão novo (oscilação, declínio, hora do dia) só vale se bater mais de 95% de ≥ 1.000 conjuntos permutados ou simulados com o **mesmo** pipeline. O servidor **não mostra** Z cumulativo ao operador nem ao analista durante a coleta (Mapa 4.4).
- **(d) Confiança.** **Estabelecido** como método. O modelo de von Lucadou (declínio por "proteção do no-signal") é **controverso**.

### R7. Automatizar toda decisão do experimentador (horários, parâmetros, cortes)

- **(a) O que foi feito lá.** Bancel (GCP) e a DAT de May, Utts e Spottiswoode afirmam que o desvio pode vir das **escolhas** do experimentador: quando começar, onde cortar, qual parâmetro usar. Se isso acontecer, seria por "psi inconsciente" ou por viés comum. Pallikari (2015) atribui tudo ao efeito de expectativa do experimentador.
- **(b) Analogia.** A pergunta-chave do projeto é se o efeito vem do operador, de "outra consciência" ou de nada. Ela só fica limpa se nenhum humano escolher nada que toque nos dados.
- **(c) Como aplicar.**
  - **Agenda:** horários de início de cada bloco sorteados e commitados por hash. As janelas da "Chamada Aberta" (doc 9) seguem o mesmo esquema.
  - **Análise:** o script de análise é congelado e tem hash publicado antes.
  - **Teste do "outro lado" sem humano informado:** blocos em que o REG roda e **ninguém sabe** que existe uma condição de intenção. Exemplo: a intenção da "contraparte" é commitada por sorteio automático e só é revelada depois.
  - **Uma consequência importante:** se o efeito for orientado ao objetivo, então "nenhum humano sabe a condição" é o **único** desenho que separa operador vivo de outra causa.
- **(d) Confiança.** Desenho: **estabelecido**. Interpretação psi da DAT: **controverso**.

### R8. A prática do operador: o que os dados (fracos) sugerem

- **(a) O que foi feito lá.** Jahn et al. (1997) relatam que os melhores operadores descreviam a máquina com termos de vínculo ou empatia (citado por Collesso et al. 2021). Barušs (2021) achou efeito no grupo com relaxamento de 2–3 min, visualização de 3–5 min e indução de "sentimento de amor". A pontuação de amor subiu entre as fases, F(1,58) = 4,31, p = 0,04. Uma correlação *post hoc* sugeriu que "racionalidade" atrapalha (r = −0,40), mas ela **não replicou** numa das metades da amostra. Radin et al. (2012, *Physics Essays*) relatam meditadores com mais efeito em fenda dupla [não confirmado nesta pesquisa].
- **(b) Analogia.** É a variável "V" e o fator "U" (inconsciente) da T.R.I.: estado do operador e alinhamento entre intenção consciente e não consciente (Carpenter 2004, citado por Barušs).
- **(c) Como aplicar.** Padronize um roteiro curto (relaxamento + visualização + afeto positivo, sem frustração com o feedback). Os roteiros dos apêndices A–C de Collesso et al. 2021 podem servir de base, pois o artigo é CC-BY-NC. Para testar se o roteiro ajuda, **sorteie** sessões com e sem roteiro no mesmo operador e na mesma fonte. Assim você não repete a confusão fonte × meditação de Barušs.
- **(d) Confiança.** **Especulativo a controverso**: N pequeno, fonte confundida, sem calibração.

### R9. REGs comerciais como canal de referência

| Dispositivo | Fonte | Situação e custo | Uso no projeto |
|---|---|---|---|
| **TrueRNG** (ubld.it) | Avalanche numa junção semicondutora, > 350 kbit/s, **whitening interno**, passa Dieharder, ENT e rngtest | v2 descontinuado (US$ 49,95 a unidade, tabela antiga); v3 disponível, preço atual **não confirmado** (relato de ~US$ 60) | Canal de controle "já branqueado" (E2). Benchmark de qualidade. ([ubld.it](https://ubld.it/products/truerng-hardware-random-number-generator/)) |
| **Orion RNG** | Dois zener independentes + XOR, RS-232, 9600 baud (~7.600 bit/s) | O fabricante estava extinto em 2010, segundo a página do GCP | Referência histórica de projeto: duas fontes + XOR é um modelo bom para copiar com dois BC547. ([GCP](https://www.global-mind.org/reg.html)) |
| **Psyleron REG-1** | Corrente reversa de diodo (tunelamento), com softwares FieldREG e "PEAR Classic" | Usado por Barušs (2021). Preço e disponibilidade **não confirmados** (site sem resposta nesta sessão) | Seria o caminho mais direto para comparar com a literatura pós-PEAR |
| **Quantis USB** (ID Quantique) | Óptica quântica, até 4 Mbit/s; certificado (METAS, CTL); passa SP 800-22, SP 800-90B e Dieharder | **Descontinuado**; PCIe até 240 Mbit/s, preço sob consulta | Usado por Maier (2018). Caro demais para o escopo; só citar. ([IDQ](https://www.idquantique.com/random-number-generation/products/quantis-random-number-generator/)) |
| **RNG do ESP32** | Ruído do RF ou do SAR ADC; pseudo se nenhum estiver ativo | Grátis (já está na placa) | Segundo canal físico barato (R1), com o conflito de ADC observado |

---

## 3. Ideias de experimento novas (pequenas, baratas, com o hardware do projeto)

Todas pressupõem a fase 0 (calibração que passa nos testes) e pré-registro. Nenhuma prova "espírito". Cada uma separa **mecanismos** que a T.R.I. mistura.

**E1. Fonte cega (custo ~zero).** Blocos sorteados entre BC547 (XOR), RNG do ESP32 (SAR ADC) e pseudoaleatório pré-commitado. O operador não sabe a fonte. Previsão da T.R.I.: efeito só nas fontes físicas. Previsão "orientada ao objetivo": efeito em todas. *Especulativo, mas decisivo para a teoria.*

**E2. Bruto vs. XOR vs. hash: qual fluxo alimenta o feedback (custo ~zero; opcional TrueRNG).** O mesmo fluxo físico é processado de três formas, e um sorteio por run escolhe **qual delas vira o feedback** que o operador vê. Pergunta: o efeito aparece no fluxo que o operador "mira" (orientado ao objetivo) ou no fluxo bruto, sempre (físico)? *Especulativo; inspirado no argumento do XOR de Bancel.*

**E3. Bits pré-gravados selados (retro-PK de Schmidt).** Grave os bits dias antes. Sele com SHA-256 + OpenTimestamps e não deixe ninguém ver. Depois o operador faz intenção HI/LO sobre a reprodução. Se houver efeito aqui, o mecanismo "modulação local de elétrons no momento da geração" está errado ou é incompleto. Schmidt relatou efeitos com alvos pré-gravados (Schmidt 1976, *JASPR* 70; Schmidt & Stapp 1993, *J. Parapsychology* 57) [não confirmado nesta pesquisa]. *Controverso.*

**E4. Bobina bifilar campo/sham/off (custo: fio, relé, magnetômetro).** Primeiro sem operador, para provar ausência de artefato. Depois com operador, cego para a condição. Sem esse passo, qualquer "efeito Schumann" é indistinguível de acoplamento elétrico. *Técnica estabelecida; hipótese especulativa.*

**E5. Bits por trial: o efeito é por bit ou por decisão?** Sorteie trials de 200, 2.000 e 20.000 bits (taxas maiores no ADC) com o mesmo tempo de intenção. Se o efeito for físico por bit, o z cresce com √bits. Se for por decisão ou por trial, o tamanho de efeito por bit **cai** com mais bits. O PEAR teria discutido isso [não confirmado nesta pesquisa]. [corrigido na verificação: confirmado. A Tabela 2 do TXT 04 traz D2K (trials de 2.000 bits, 15,1 ± 5,6 × 10⁻⁵ por bit) contra DL (200 bits, 20,8 ± 5,5) e D20 (20 bits, −74,7 ± 78,1). Isso pende **fracamente** (~1,5σ) para "por bit". O texto diz que bits por trial e taxa "não alteram de forma consistente" o efeito.] *Especulativo, barato e muito informativo para o dimensionamento. Custo real: com ε ~1e-4, separar os modelos pede ~10⁸ a 10⁹ bits por tamanho de trial [acrescentado na verificação].*

**E6. Dois REGs: sentinela.** Um REG com o operador e outro idêntico em outro cômodo, sem ninguém, os dois com temperatura, tensão e magnetômetro. Se os dois desviarem juntos, é ambiente (ou efeito "de campo", à la GCP). Se só o do operador desviar, a hipótese é local. *Engenharia estabelecida; interpretação controversa.*

**E7. Roteiro do operador × fonte (fatorial 2×2).** Roteiro (sim/não) × fonte (física/pseudo), tudo dentro do mesmo operador e sorteado. Corrige de uma vez as duas confusões de Barušs (2021). *Controverso.*

---

## 4. Referências essenciais

**Conferidas nesta pesquisa (link aberto):**

1. Jahn, R. G., Dunne, B. J., Nelson, R. D., Dobyns, Y. H., & Bradish, G. J. (1997). Correlations of random binary sequences with pre-stated operator intention: A review of a 12-year program. *Journal of Scientific Exploration*, 11(3), 345–367. Reprint: https://www.metapsychique.org/?p=230
2. Schmidt, H. (1974). Comparison of PK action on two different random number generators. *Journal of Parapsychology*, 38, 47–55. https://fourmilab.ch/rpkp/comparison.html
3. Collesso, T., Forrester, M., & Barušs, I. (2021). The effects of meditation and visualization on the direct mental influence of random event generators. *Journal of Scientific Exploration*, 35(2), 311–344. https://doi.org/10.31275/20211891
4. Maier, M. A., Dechamps, M. C., & Pflitsch, M. (2018). Intentional observer effects on quantum randomness: A Bayesian analysis reveals evidence against micro-psychokinesis. *Frontiers in Psychology*, 9, 379. https://pmc.ncbi.nlm.nih.gov/articles/PMC5872141
5. Grote, H. (2018). Commentary on Maier et al. (2018). *Frontiers in Psychology*, 9, 1350. https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.01350/full
6. Bancel, P. A. (2016/2017). Searching for global consciousness: A seventeen year exploration. *Explore*, 13(2), 94–101. doi:10.1016/j.explore.2016.12.003
7. Global Consciousness Project: REG devices (https://www.global-mind.org/reg.html) e XOR (https://www.global-mind.org/xor.html)
8. Pallikari, F. (2015). Investigating the nature of intangible brain-machine interaction. arXiv:1507.02219
9. NIST SP 800-90B (2018). Recommendation for the entropy sources used for random bit generation. https://csrc.nist.gov/pubs/sp/800/90/b/final
10. Brown, R. G. Dieharder: A random number test suite. https://webhome.phy.duke.edu/~rgb/General/dieharder.php
11. Espressif. ESP-IDF: Random Number Generation. https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/random.html
12. Wikipedia: Schumann resonances; Mu-metal; Randomness extractor (para os dados físicos, com as fontes primárias citadas lá: Price, Pechony & Greenberg 2006 etc.)
13. ubld.it: TrueRNG. https://ubld.it/products/truerng-hardware-random-number-generator/ · ID Quantique: Quantis. https://www.idquantique.com/random-number-generation/products/quantis-random-number-generator/

**Citadas de memória, não conferidas nesta sessão:**

- Bösch, H., Steinkamp, F., & Boller, E. (2006). *Psychological Bulletin*, 132(4), 497–523 (meta-análise de RNG; já está no Mapa 4.2).
- Radin, D. I., & Nelson, R. D. (1989). Evidence for consciousness-related anomalies in random physical systems. *Foundations of Physics*, 19(12), 1499–1514.
- May, E. C., Utts, J. M., & Spottiswoode, S. J. P. (1995). Decision augmentation theory. *Journal of Scientific Exploration*, 9(4).
- Jahn, R. G., et al. (2000). Mind/Machine Interaction Consortium: PortREG replication experiments. *JSE*, 14(4) (já está no Mapa 4.2).
- Schmidt, H. (1976), *JASPR* 70; Schmidt, H., & Stapp, H. (1993), *J. Parapsychology* 57 (alvos pré-gravados).
- Radin, D., et al. (2012). Consciousness and the double-slit interference pattern: Six experiments. *Physics Essays*, 25(2).
- Wang, C. X., et al. (2019). *eNeuro* (bobinas de controle sham em estudo de campo geomagnético).
- Wever, R. (anos 1960–70), experimentos em bunker blindado em Andechs.

---

## Verificação (verificador adversarial, 11/12/2026)

**Confirmado**
- Jahn et al. (1997), no TXT 04:
  - efeito de ~10⁻⁴ por bit e composto de 7,18σ (p = 3,5 × 10⁻¹³) para as fontes físicas;
  - HI−LO z = 3,81 no experimento de referência;
  - nulo nas determinísticas (z composto ≈ −0,67);
  - "voltage and thermal monitors";
  - os melhores operadores descrevem a máquina em termos de "bond or resonance".
- Maier et al. (2018): BF01 = 10,07, média de 50,02%, Quantis, 12.571 participantes.
- Grote (2018): comentário geral, 1.000 permutações, p = 0,328.
- Contas:
  - bobina de 100 espiras, 0,4 A e R = 10 cm dá ~251 µT (~2,5 × 10⁸ vezes 1 pT);
  - N ≈ (2/2e-4)² = 10⁸ bits para z = 2 (~28 h a 1 kHz);
  - 1 milhão de trials de 200 bits = 2 × 10⁸ bits (~55 h a 1 kHz).

**Corrigido**
- **E5.** "O PEAR teria discutido isso [não confirmado]" passou a confirmado, com os números da Tabela 2. A conclusão pende fracamente para "por bit". Acrescentei o custo em bits.
- **Tabela 1.4.** Esclareci que o 7σ e o z = 3,81 são de conjuntos diferentes. Na linha Jahn 1987/Collesso, registrei que o texto de 1997 é explícito sobre o nulo determinístico; a citação de 1987 não foi conferida.

**Não verificado**
- Schmidt (1974) (55,3% contra 53,8%) e Collesso et al. (2021), números de t e p: o autor diz ter lido; não foram reconferidos.
- Wang 2019 (bobina bifilar), Wever (Andechs), Radin 2012 (*Physics Essays*), Schmidt 1976 e Schmidt & Stapp 1993, preços e status do TrueRNG v3 e do Psyleron.
- A amplitude da Schumann (~1 pT; ~300 µV/m) e a permeabilidade do mu-metal vêm da Wikipedia citada.

**Pontos adversariais que mudam a interpretação dos experimentos**
1. **E1 (fonte cega): o resultado que o PEAR de 1997 prevê já está escrito.**
   - Efeito só nas fontes físicas e nulo na pseudoaleatória pré-commitada. É justamente a previsão que o arquivo atribui à T.R.I. "física".
   - Um nulo na pseudo, sozinho, não distingue a T.R.I. de "efeito orientado ao objetivo que exige indeterminação física".
   - O E1 decide mais se for cruzado com o E2 (qual fluxo alimenta o feedback).
2. **E2 (bruto × XOR × hash).**
   - O REG de referência do PEAR já contava contra gabarito alternado, o que equivale a XOR. O efeito relatado já é pós-XOR.
   - Pelo argumento de Bancel, isso já pesa contra "viés físico simples" (ver também a Verificação de `biologia-quantica-e-spin.md`).
   - A previsão para o fluxo com hash é a mais forte: um hash criptográfico destrói qualquer viés físico. Efeito ali, com o hash alimentando o feedback, só se explica por seleção ou por algo orientado ao objetivo.
   - Vale pré-registrar exatamente essa previsão.
3. **R1, canal 2 (RNG do ESP32 com SAR ADC).**
   - Ele não é independente do canal 1: usa o mesmo ADC e precisa de `bootloader_random_disable()` antes do ADC, como o arquivo já nota.
   - Para um teste de fonte limpo, o canal 2 deveria rodar num segundo microcontrolador. Em blocos alternados no mesmo chip, qualquer artefato do ADC contamina os dois.
