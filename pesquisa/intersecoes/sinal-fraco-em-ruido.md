# Interseção: detecção de sinal fraco em ruído × teoria da informação × REG

> Pergunta deste documento: **como a engenharia e a física extraem sinais minúsculos do ruído, e o que disso serve para fazer o "interfone" funcionar?**
> Data: 11/12/2026. Escrito para o dono do projeto. Não pretende convencer céticos, mas separa com cuidado o que é **estabelecido**, o que é **controverso** e o que é **especulativo**.
> Limite desta pesquisa: a cota de buscas na web acabou no meio do trabalho. O que não consegui conferir numa fonte aparece como **[não confirmado]**. As contas numéricas foram feitas por mim (Python) e podem ser refeitas por qualquer pessoa.

---

## 0. A resposta curta: quantos bits brutos para 1 bit confiável?

Modelo: cada bit do REG sai `1` com probabilidade `0,5 + ε` quando a intenção é "1" (e `0,5 − ε` quando é "0"). No PEAR, ε é da ordem de 1e-4 ("10⁻⁴ bits de desvio por bit processado", Jahn et al., 1997, TXT 04 da pasta `fontes/ciencia/local/pear/txts/`).

| ε por bit | Limite de Shannon (bits brutos por bit de informação, mensagem longa) | Voto por maioria, 1 bit com 95% de acerto | idem, 99% | idem, 99,9% | 99% a 1 kbit/s | 99% a 1 Mbit/s |
|---|---|---|---|---|---|---|
| 1e-4 (PEAR) | 3,5 × 10⁷ | 6,8 × 10⁷ | 1,35 × 10⁸ | 2,4 × 10⁸ | **37,6 h** | **2,3 min** |
| 2e-4 (PEAR, melhor série) | 8,7 × 10⁶ | 1,7 × 10⁷ | 3,4 × 10⁷ | 6,0 × 10⁷ | 9,4 h | 34 s |
| 1e-3 (operador 10× melhor) | 3,5 × 10⁵ | 6,8 × 10⁵ | 1,35 × 10⁶ | 2,4 × 10⁶ | 22 min | 1,4 s |
| 0,024 (nível alegado por Schmidt, 1987) | 600 | 1.170 | 2.350 | 4.140 | 2,4 s | instantâneo |

Fórmulas usadas:
- Capacidade do canal binário simétrico: `C = 1 − H(0,5 + ε) ≈ 2,885·ε²` bits por bit bruto (Shannon, 1948; forma em MacKay, 2003).
- Voto por maioria (soma dos desvios): `N = (z / 2ε)²`, com z = 1,645 (95%), 2,326 (99%), 3,09 (99,9%).

Três consequências, todas **estabelecidas** como matemática (o ε em si é que é controverso):

1. **O custo cresce com 1/ε².** Dobrar ε corta o tempo por 4. Multiplicar ε por 10 corta por 100. Toda melhoria do operador, do ambiente ou do protocolo vale ao quadrado.
2. **Código corretor de erro não salva um viés de 1e-4.** Com SNR tão baixo, a capacidade é linear no SNR. O melhor código possível fica só cerca de 4× melhor que a repetição simples para 1 bit. Para uma letra de 5 bits com 99% de acerto: repetição bit a bit precisa de ~1,0 × 10⁹ bits brutos; um código ortogonal de 32 palavras (Hadamard) precisa de ~5,5 × 10⁸; o limite de Shannon é ~1,7 × 10⁸. A 1 kbit/s, isso é **~153 horas por letra** com código bom. A 1 Mbit/s, **~9 minutos**.
3. **Por isso a pergunta mais importante do projeto não é "existe efeito?", e sim "o efeito é por bit ou por intenção?".** Se ε por bit se mantém quando a taxa sobe 1000×, o interfone vira questão de engenharia (minutos por resposta). Se o efeito é por "ato de intenção" (não cresce com a taxa), o gargalo é o tempo humano, e uma resposta sim/não confiável custa horas ou dias. Ver a seção 2, R1, e o experimento E1.

---

## 1. O que esse domínio já resolveu (estado da arte)

### 1.1 Teoria da informação (estabelecido)

- **Shannon (1948)** provou que um canal com ruído transmite informação com erro tão pequeno quanto se queira, desde que a taxa fique abaixo da capacidade C. Para o canal binário simétrico, `C = 1 − H(p)`. Fonte: Shannon, C. E. (1948), "A Mathematical Theory of Communication", *Bell System Technical Journal* 27; fórmula do BSC em MacKay (2003), *Information Theory, Inference, and Learning Algorithms*, p. 15, e Cover & Thomas (1991), p. 187 (citados em https://en.wikipedia.org/wiki/Binary_symmetric_channel).
- **Regime de SNR muito baixo:** a capacidade fica proporcional a ε². Nesse regime, o ganho de códigos sofisticados sobre a repetição com decisão "suave" é limitado (fator de poucas vezes, ver tabela da seção 0). O que mais pesa é **somar a informação toda** em vez de jogar parte fora.
- **Decisão suave versus dura:** decidir cada trial de 200 bits por maioria (decisão dura) e depois votar entre trials joga informação fora; somar os desvios brutos (decisão suave) é melhor. Em canal gaussiano de SNR baixo a perda da decisão dura é de 2/π (~2 dB, ou seja, ~1,6× mais dados). Resultado clássico de livro-texto de comunicações digitais (ex.: Proakis, *Digital Communications*) **[número não reconferido nesta sessão]**.
- **Análise sequencial:** o teste sequencial da razão de probabilidades (SPRT) de Wald para de coletar assim que a evidência basta e, em média, usa bem menos amostras que um teste de tamanho fixo com os mesmos erros. Fonte: Wald, A. (1945), "Sequential Tests of Statistical Hypotheses", *Annals of Mathematical Statistics* 16(2) **[páginas não reconferidas]**.

### 1.2 Detecção coerente: lock-in e chave de Dicke (estabelecido)

- **Amplificador lock-in:** multiplica o sinal por uma referência conhecida e integra. Tudo o que não está na frequência e na fase da referência se cancela. Detecta sinais "até um milhão de vezes menores que componentes de ruído", dependendo da reserva dinâmica do instrumento. A invenção é atribuída a Robert H. Dicke (Princeton), com antecedentes em Michels & Curtis (1941), *Review of Scientific Instruments* 12(9):444. Fonte: https://en.wikipedia.org/wiki/Lock-in_amplifier.
- **Radiômetro de Dicke:** alterna rapidamente o receptor entre a antena e uma carga de referência; a diferença cancela a deriva de ganho do próprio receptor. Fonte: Dicke, R. H. (1946), "The measurement of thermal radiation at microwave frequencies", *Review of Scientific Instruments* 17(7):268-275, doi:10.1063/1.1770483.
- O PEAR já usava uma versão disso: contava os pulsos do REG contra um gabarito alternado `+,−,+,−` "eliminando diferencialmente qualquer distorção da aleatoriedade causada por deriva da referência de terra" (Jahn et al., 1997, TXT 04).

### 1.3 LIGO: o sinal mais fraco já medido (estabelecido)

- GW150914: deformação de pico de **1,0 × 10⁻²¹**, SNR de filtro casado (matched filter) de **24**, taxa de falso alarme **< 1 evento em 203.000 anos**, significância **> 5,1σ**. Fonte: Abbott et al. (LIGO/Virgo) (2016), *Physical Review Letters* 116, 061102, arXiv:1602.03837.
- Práticas que tornam o resultado confiável:
  - **Filtro casado:** só se detecta o que se sabe procurar. A busca compara os dados com modelos (templates) da forma de onda prevista.
  - **Dois detectores em coincidência** (Hanford e Livingston): um artefato local não aparece igual nos dois.
  - **Estimativa do fundo por deslocamento temporal (time slides):** desloca-se um detector em relação ao outro para gerar milhares de "experimentos nulos" com os dados reais e medir com que frequência o acaso produz um sinal daquele tamanho **[método descrito no artigo; detalhe não reconferido nesta sessão]**.
  - **Injeções cegas:** sinais falsos eram injetados sem que a equipe de análise soubesse; só quatro cientistas sabiam quando. Fonte: https://en.wikipedia.org/wiki/First_observation_of_gravitational_waves.
  - **Canais auxiliares** (sismógrafos, magnetômetros) para vetar artefatos ambientais **[não reconferido nesta sessão]**.

### 1.4 SETI e radioastronomia: alternância ON/OFF (estabelecido)

- O Breakthrough Listen observou 692 estrelas em blocos de 5 minutos no alvo intercalados com 5 minutos em alvos secundários; comparar ON e OFF identifica interferência terrestre (um sinal que aparece também no OFF não vem do alvo). Fonte: Enriquez et al. (2017), "The Breakthrough Listen Search for Intelligent Life: 1.1-1.9 GHz observations of 692 Nearby Stars", *ApJ*, doi:10.3847/1538-4357/aa8d1b, arXiv:1709.03491.
- Lição histórica do SETI: um evento único e não repetido (como o sinal "Wow!" de 1977) não é aceito como detecção. Exige-se reobservação **[exemplo citado de memória, não reconferido nesta sessão]**.

### 1.5 Espalhamento espectral (spread spectrum) (estabelecido)

- O sinal é multiplicado por um código pseudoaleatório rápido (chips) e o receptor correlaciona com o mesmo código. O "ganho de processamento" é a razão entre a banda espalhada e a banda original. Fonte: https://en.wikipedia.org/wiki/Process_gain.
- **Ponto honesto e importante:** o ganho de processamento **não vence o ruído branco**. Um sistema espalhado tem a mesma taxa de erro que um não espalhado diante de ruído térmico. O ganho real é contra **interferência estreita e deriva**, que não carregam o código (mesma fonte).
- Exemplo: o GPS civil (C/A) usa 1,023 Mchip/s com código de 1023 chips que se repete a cada 1 ms, carregando dados a 50 bit/s; o receptor acha o sinal por correlação com uma réplica local do código. Fonte: https://en.wikipedia.org/wiki/GPS_signals. (Razão 1,023 M / 50 ≈ 20.460, ou ~43 dB; conta minha.)

### 1.6 Ressonância estocástica (estabelecido, com limites)

- Em sistemas **não lineares com limiar** (ou biestáveis), um sinal periódico fraco abaixo do limiar fica detectável quando se adiciona ruído numa dose moderada: pouco ruído não cruza o limiar, muito ruído afoga o sinal. Proposta em 1981 para explicar a periodicidade das eras glaciais: Benzi, Sutera & Vulpiani (1981), *J. Phys. A* 14(11):L453-L457; Nicolis (1982), *Tellus* 34(1):1-9. Revisão: Gammaitoni, Hänggi, Jung & Marchesoni (1998), *Reviews of Modern Physics* 70(1):223-287. Outra: Wiesenfeld & Moss (1995), *Nature* 373:33-36. Aplicação humana: palmilhas vibratórias melhoram o equilíbrio (Priplata et al., 2006, *Annals of Neurology* 59(1):4-12). Fonte agregada: https://en.wikipedia.org/wiki/Stochastic_resonance.
- **Ressonância estocástica supralimiar:** num **conjunto** de muitos elementos com limiar e ruídos independentes, o ruído aumenta a informação transmitida mesmo para sinais acima do limiar. Fonte: Stocks, N. G. (2000), *Physical Review Letters* 84:2310-2313.
- **Limite:** a ressonância estocástica ajuda detectores **não ótimos** (limiar mal posicionado). Para um detector ótimo de um sinal conhecido em ruído gaussiano, acrescentar ruído não ajuda. Isso é teoria de detecção padrão; a discussão aparece em Chapeau-Blondeau & Rousseau, "Raising the noise to improve performance in optimal processing" **[referência listada na bibliografia da Wikipédia; não lida nesta sessão]**.

### 1.7 O que já se fez com psi e mensagens (controverso)

A ideia de transformar um efeito psi fraco em mensagem confiável por repetição tem nome e 70 anos de história. Nomes usados: "técnica do voto por maioria", "técnica da adivinhação repetida" e "redundância".

| Trabalho | O que fez | Resultado relatado |
|---|---|---|
| Fisk & West (1956), *J. Soc. Psychical Research* 38:1-7; (1957), 39:157-162 | Chamadas repetidas a alvos (relógio) combinadas por maioria, com escalas de humor | "resultados muito encorajadores" (1956); "psi-missing significativo" (1957) |
| Ryzl (1966), "A model of parapsychological communication", *J. Parapsychology* 30:18-30 | Um único sujeito treinado (Pavel Stepanek) chamou 5 listas de 10 alvos binários, muitas vezes | Após amostragem e média, "as cinco listas de 10 itens foram identificadas perfeitamente" |
| Brier & Tyminski (1970a, 1970b), *J. Parapsychology* 34:1-25 e 34:26-36 | Voto por maioria + **amostragem índice** (alvos de resposta conhecida para saber se o sujeito está acertando ou errando de propósito), aplicado a apostas em cassino | "significativamente positivo e aparentemente lucrativo"; maioria de 3 em 5 deu mais acerto que 5 em 5 |
| Kennedy (1979), "Redundancy in psi information", *J. Parapsychology* 43:290-314 | Revisão e nome do método ("redundância") | (revisão) |
| Carpenter (1983a, 1983b), *J. Parapsychology* 47:191-216 e 47:217-236 | Escala de humor que prevê a **direção** (acerto ou erro sistemático) e a variância dos escores, aplicada à adivinhação repetida | Base dos estudos seguintes |
| Puthoff (1985), "Calculator assisted psi amplification", *Research in Parapsychology 1984*:48-51; Puthoff, May & Thomson (1986), *Research in Parapsychology 1985*:73-77 | Voto por maioria de **comprimento variável** com amostragem sequencial | Citados como positivos por Carpenter (2010) |
| Radin (1991), "Enhancing effects in psi experiments with sequential analysis: A replication and extension", *Research in Parapsychology 1990*:21-25 | Análise sequencial | Positivo, mas dependia de participantes que já mostravam pequena tendência de acerto |
| Carpenter (1991), "Prediction of forced-choice ESP performance: Part III. Three attempts to retrieve coded information using mood reports...", *J. Parapsychology* 55:227-280 | Palavras em código Morse escondidas nos alvos; participantes não sabiam que metade dos alvos era mensagem; votos somados quando o humor previa acerto e **invertidos** quando previa erro | Recuperou a palavra "PEACE" com maioria correta nos 12 alvos; no total, **127 de 163 alvos (78%, contra 50% esperado)** (Psi Encyclopedia, verbete James Carpenter) [não reconferido na verificação] |
| Carpenter (2010), "Laboratory Psi Effects May Be Put to Practical Use: Two Pilot Studies", *J. Scientific Exploration* 24(4):667-690 | Prever alta ou baixa semanal de ativos financeiros (12 alvos binários) | Estudo 1: votos individuais 51,7% → decisões por maioria **92%** (11 de 12; p = 0,004). Estudo 2: análise planejada **não** funcionou (7 de 12, p = 0,56); análise exploratória deu 10 de 12 (p = 0,021) [conferido na verificação no PDF do JSE: votos combinados 51,7%; maioria 11 de 12, χ² = 8,33, p = 0,004] |

Fontes: Carpenter (2010), https://journalofscientificexploration.org/index.php/jse/article/view/35/201 ; verbete https://psi-encyclopedia.spr.ac.uk/?p=1607 .

**Com REG especificamente:**
- **Schmidt (1987)**, *J. Scientific Exploration* 1(2), reproduzido em https://fourmilab.ch/rpkp/strange.html : 50,9% de acerto em 32.768 bits (z = 3,3); 52,4% em 12.800 bits (z = 5,3); com fitas pré-gravadas, 54,6% de 832 blocos favoráveis. Detalhe relevante para o interfone: quando outra pessoa observava os dados **antes** do sujeito, o efeito sumia (z = 3,1 contra z = −0,7). O próprio Schmidt chama os efeitos de "decepcionantemente fracos" e reconhece possível viés de publicação.
- **PEAR (Jahn et al., 1997)**, *J. Scientific Exploration* 11(3):345-367 (TXT 04): ε ~ 1e-4; a taxa de geração de bits e o número de bits por trial "não alteram de forma consistente" a escala do efeito. Na Tabela 2, o efeito **por bit** com trials de 2000 bits (D2K: 15,1 ± 5,6 × 10⁻⁵) é parecido com o de 200 bits (DL: 20,8 ± 5,5 × 10⁻⁵). **Isso sugere, fracamente, dentro do PEAR, um efeito por bit, e não por trial.** [corrigido na verificação: os números foram conferidos na Tabela 2 do TXT 04, mas a discriminação é fraca. Se o efeito fosse por trial, o esperado para D2K seria ~20,8/√10 ≈ 6,6 × 10⁻⁵ por bit; o observado (15,1 ± 5,6) fica só ~1,5σ acima disso e ~0,7σ abaixo de DL. A mesma tabela tem D20 (trials de 20 bits, −74,7 ± 78,1 × 10⁻⁵), que não discrimina nada. Grau rebaixado: evidência **fraca**, não decisiva.]
- **Contra:** a meta-análise de Bösch, Steinkamp & Boller (2006), *Psychological Bulletin* 132(4):497-523 (380 estudos de RNG), achou efeito muito pequeno e fortemente relacionado ao tamanho da amostra: estudos pequenos com efeitos grandes. Isso é compatível com viés de publicação **ou** com um efeito que não cresce com o número de bits. O consórcio MMI (Jahn et al., 2000, *J. Scientific Exploration* 14(4):499-555; 3 laboratórios: Princeton, Freiburg e Giessen) não confirmou os resultados originais: houve tendências positivas não significativas, e "na medida primária de replicação, falhou" (Psi Encyclopedia, verbete PEAR) [corrigido na verificação; os números "227 participantes, ~2 milhões de trials" que estavam aqui: **fonte não localizada**] (citado em https://unfinishablemap.org/research/selection-only-mind-influence-information-limits-2026-05-05/ e no mapa do projeto, seção 4.2).
- **Global Consciousness Project:** Bancel (2017), ex-analista do projeto, concluiu que os dados não sustentam uma "consciência global" e são "compatíveis com psi orientado a metas" (goal-oriented). May & Spottiswoode (2002) não acharam mudança significativa no 11 de setembro fora da janela escolhida pelos autores. Fonte: https://en.wikipedia.org/wiki/Global_Consciousness_Project.
- **Hartmut Grote**, físico de ondas gravitacionais (GEO600/LIGO), publicou no *J. Scientific Exploration* uma série de estudos com REG [corrigido na verificação: confirmado]:
  - Grote (2015), "A Correlation Study between Human Intention and the Output of a Binary Random Event Generator", *JSE* 29(2): 288 milhões de bits, 40 sessões de 2 h (um participante por sessão), procedimento de análise fixado antes de ver os dados. Segundo o relato do próprio autor no estudo seguinte, o resultado geral **não foi significativo** (uma de quatro análises individuais foi).
  - Grote (2017), *JSE* 31(2): novo desenho com feedback por agulha de galvanômetro e correlação com questionários psicológicos.
  - Grote (2021), *JSE* 35(2): análise **cega** de um novo experimento de matriz de correlações, com REG de hardware novo.
  - Fonte: https://www.journalofscientificexploration.org/index.php/jse/article/view/793. É a interseção exata deste documento (física de sinal fraco + REG) e o desenho de análise cega dele serve de modelo.

**O axioma da não transmissão (controverso, e central para o interfone):**
- Walter von Lucadou, com Römer e Walach, propõe no Modelo da Informação Pragmática e na Teoria Quântica Generalizada que efeitos psi são **correlações**, e não sinais: "correlações de emaranhamento não podem ser usadas para transmitir sinais ou influências causais controláveis". A previsão é que qualquer tentativa de **usar** o efeito como sinal o faz sumir ou se deslocar para outra variável. Fonte primária: Lucadou, Römer & Walach (2007), "Synchronistic Phenomena as Entanglement Correlations in Generalized Quantum Theory", *Journal of Consciousness Studies* 14(4):50-74 [corrigido na verificação: volume e páginas vêm da de.wikipedia, citada em `protocolos-psi-ja-testados.md`; não reconferidos em fonte primária]. Resumo secundário: https://ejhong.substack.com/p/paradox-avoidance-the-foundational.
- Um caso concreto: a replicação pré-registrada em 5 laboratórios de um efeito de "evitação retroativa" com gerador quântico (Maier et al., 2020, *PLOS ONE* 15(8):e0238373; 2.004 participantes, 5 laboratórios) favoreceu o nulo (BF01 = 4,38) [conferido na verificação, no resumo do artigo].
- Kennedy também escreveu sobre a natureza "caprichosa e evasiva" do psi quando se tenta aplicá-lo **[referência exata não confirmada nesta sessão]**.

---

## 2. Respostas transferíveis

### R1. Tudo escala com 1/ε², e é preciso descobrir se ε é por bit ou por intenção

- **(a) Lá:** Shannon e a teoria da detecção mostram que, para um sinal de amplitude ε em ruído unitário, o número de amostras para uma decisão confiável cresce com 1/ε². Na radioastronomia isso aparece na "equação do radiômetro": a sensibilidade melhora com a raiz de (banda × tempo de integração), por isso se aumenta a banda e não só o tempo **[formulação clássica; não reconferida nesta sessão]**.
- **(b) Analogia:** cada bit do REG é uma amostra; o desvio por intenção é ε. O "interfone" é um canal binário com SNR baixíssimo.
- **(c) Como aplicar:**
  - Usar a tabela da seção 0 para **dimensionar** qualquer pergunta ao "outro lado" antes de fazê-la. A 1 kbit/s, com ε = 1e-4, uma resposta sim/não com 99% de confiança exige ~38 horas de coleta. Perguntar 20 coisas numa tarde é, pela matemática, ler ruído.
  - **Hardware:** construir a opção de taxa alta. Um comparador (ex.: LM393 ou 74HC14) na saída do amplificador de ruído entregaria bits digitais a um GPIO lido por um periférico rápido do ESP32 (SPI, I2S ou RMT) **[taxa máxima: conferir no datasheet do ESP32]**. O limite real é a **banda do ruído de avalanche**: bits amostrados mais depressa que essa banda ficam correlacionados entre si e não contam como bits novos. O REG do PEAR tinha ruído plano de 50 Hz a 20 kHz (TXT 04), o que dá da ordem de dezenas de kbit/s de bits independentes. Medir a autocorrelação e escolher a taxa por ela.
  - **Protocolo:** o experimento E1 (abaixo) decide se vale a pena subir a taxa.
- **(d) Confiança:** a matemática é **estabelecida**. A existência de ε > 0 é **controversa** (replicações nulas). A forma de escalonamento (por bit contra por intenção) é **controversa**: o PEAR sugere por bit, mas com evidência fraca (~1,5σ; ver 1.7) [corrigido na verificação]; Bösch et al. (2006) sugerem o contrário. O próprio PEAR de 1997 diz que a taxa de bits e o número de bits por trial "não alteram de forma consistente" a escala do efeito, sem dar um teste formal (TXT 04).

### R2. Modular a intenção com um código secreto e demodular por correlação (lock-in + Dicke + spread spectrum + ON/OFF do SETI)

- **(a) Lá:** o lock-in e a chave de Dicke alternam um sinal conhecido e correlacionam a saída com a referência. Assim, deriva, ruído 1/f e interferência que não seguem a referência se cancelam. No spread spectrum, a referência é um código pseudoaleatório, e a interferência estreita é rejeitada pelo ganho de processamento. O SETI alterna ON e OFF para descartar interferência terrestre.
- **(b) Analogia:** a sequência HI/LO/BL do protocolo **é** uma modulação. Hoje ela é escolhida pelo operador, é lenta e é conhecida. Os riscos técnicos listados no mapa (bobina no mesmo trilho do ADC, batimento DAC × amostragem, Wi-Fi, viés do limiar) são exatamente "interferência estreita e deriva".
- **(c) Como aplicar:**
  - Trocar a escolha livre da condição por um **cronograma pseudoaleatório secreto** (gerado por semente comprometida por hash antes da sessão), com blocos curtos (ex.: 10 a 60 s), alternando HI e LO com igual frequência e balanceado no tempo.
  - **Análise:** a estatística primária passa a ser a **correlação** entre o cronograma e a saída do REG (lock-in digital: soma de `saída × (+1 para HI, −1 para LO)`), e não a média de cada condição. Viés de limiar, deriva térmica e o campo da bobina somem da estatística porque não seguem o código.
  - **A bobina Schumann** deve ser ligada e desligada por **outro** código independente. A correlação com o código da intenção não é afetada; e o efeito da bobina se mede à parte com o código dela.
  - Manter o BL como "OFF" do SETI, em blocos intercalados.
- **(d) Confiança:** **estabelecido** como engenharia de rejeição de artefato. **Não** aumenta ε nem vence o ruído aleatório do próprio REG (ver 1.5). O ganho é que um resultado positivo deixa de poder ser explicado por deriva ou pela bobina.

### R3. Pilotos para medir o canal em tempo real (amostragem índice de Brier-Tyminski = símbolos piloto da telefonia celular)

- **(a) Lá:**
  - Nas comunicações móveis, o canal muda de ganho e de fase o tempo todo. Por isso se intercalam **símbolos piloto** conhecidos, que permitem estimar o canal e corrigir os dados **[prática padrão de telecom; sem fonte específica nesta sessão]**.
  - Em psi, o problema equivalente é o "psi-missing": o sujeito às vezes erra mais que o acaso, e um voto por maioria ingênuo se anula. Brier & Tyminski (1970) usaram **alvos índice** de resposta conhecida para saber, em cada momento, se o sujeito estava acertando ou errando. Carpenter (1983-2010) usou **escalas de humor** para prever a direção e **inverteu** os votos quando previa erro sistemático. Foi isso que levou de 51,7% por voto a 92% por maioria no estudo 1 de 2010.
- **(b) Analogia:** a T.R.I. já tem um "F" (permeabilidade) e um "U" (fator inconsciente) que variariam de sessão para sessão. Em engenharia, isso é um **canal com ganho variável e de sinal desconhecido**. Sem medir esse ganho, somar sessões pode cancelar sinal com sinal.
- **(c) Como aplicar:**
  - Em toda sessão de perguntas, intercalar **perguntas piloto de resposta conhecida pelo sistema e desconhecida pelo operador** (ex.: um bit sorteado por outro gerador, lacrado em hash, revelado só no fim). Os pilotos estimam o ε da sessão (sinal e tamanho).
  - **Ponderar** as respostas desconhecidas pelo ε estimado nos pilotos da mesma sessão (peso positivo, nulo ou negativo). Isso é exatamente o que Carpenter fez com o humor.
  - Registrar também o humor e o estado do operador antes de cada sessão (escala curta, fixa) como segundo preditor, a ser validado.
  - Pré-registrar a regra de ponderação **antes** de ver dados. A falha do estudo 2 de Carpenter (a análise planejada não funcionou e a exploratória sim) mostra o risco de escolher a regra depois.
- **(d) Confiança:** a técnica de pilotos é **estabelecida** em telecom. A aplicação em psi tem resultados positivos relatados, mas é **controversa** (amostras pequenas, análises exploratórias, sem replicação independente robusta que eu tenha localizado).

### R4. Decisão suave e teste sequencial no lugar de "maioria de trials"

- **(a) Lá:** somar os desvios brutos (decisão suave) aproveita mais informação que contar quantos trials deram "acima" (decisão dura). O SPRT de Wald para assim que a evidência basta. Puthoff, May & Thomson (1986) e Radin (1991) aplicaram amostragem sequencial a psi.
- **(b) Analogia:** os scripts atuais trabalham por trial de 200 bits e por condição, com Z impresso ao vivo.
- **(c) Como aplicar:**
  - Para cada pergunta, acumular a **soma de bits** (ou a correlação do R2) e aplicar um SPRT com limites pré-registrados: parar ao cruzar "sim", parar ao cruzar "não" ou parar num teto máximo de bits (resposta "indeterminada").
  - **Esconder o Z do operador** durante a coleta (o mapa aponta que o servidor imprime Z ao vivo). Com teste sequencial, olhar o Z e decidir parar por conta própria infla os falsos positivos.
  - Corrigir o bug do `analise_dados.py` antes de qualquer coisa (ver mapa, 4.3) e validar com o experimento E3.
- **(d) Confiança:** **estabelecido** como estatística. Ganho prático: algo como 1,5× a 2× menos bits para a mesma confiabilidade **[ordem de grandeza típica; não calculada para este caso]**.

### R5. Codificar a mensagem, intercalar no tempo e aceitar o "indeterminado"

- **(a) Lá:** códigos ortogonais (Hadamard, usados por exemplo em CDMA) se aproximam do limite de Shannon em SNR baixo. Já o **entrelaçamento** (interleaving) espalha no tempo os bits de cada palavra, para que um trecho ruim (rajada de erros) não destrua uma palavra inteira **[técnicas padrão; sem fonte específica nesta sessão]**.
- **(b) Analogia:** se ε varia por dia, por humor ou por "F", os dias ruins são rajadas de erro. Carpenter codificava palavras em Morse e as escondia entre os alvos.
- **(c) Como aplicar:**
  - Para perguntas de múltipla escolha (ex.: 1 de 32 letras ou opções), usar **um código ortogonal de 32 palavras** em vez de 5 perguntas sim/não independentes. Pela minha conta, isso dá ~1,9× menos bits brutos para 99% de acerto.
  - **Espalhar** os chips de cada palavra por várias sessões e dias, intercalados com outras perguntas e pilotos.
  - Ter sempre uma saída **"não sei"** (teto do SPRT). Num canal fraco, forçar uma resposta é fabricar uma.
- **(d) Confiança:** a codificação é **estabelecida**. O ganho é **modesto** (fator 2 a 4, nunca 100). Não resolve a falta de ε.

### R6. O pipeline do LIGO: injeções cegas, fundo por deslocamento temporal e canais testemunha

- **(a) Lá:** o LIGO injetou sinais falsos sem a equipe saber, estimou o fundo deslocando os detectores no tempo, exigiu coincidência entre dois detectores e monitorou o ambiente.
- **(b) Analogia:** o projeto tem um script que **fabrica** Z de −5 a −40 em dados aleatórios (mapa, 4.3), uma bobina capaz de imitar efeito e nenhum controle independente.
- **(c) Como aplicar:**
  - **Injeção cega:** um script independente insere, em segmentos sorteados e registrados num arquivo lacrado por hash, um viés artificial conhecido (ex.: ε = 1e-3) nos dados brutos. A análise precisa achar as injeções e **não** achar nada fora delas antes de rodar em dados reais.
  - **Fundo por deslocamento:** recalcular a estatística com o cronograma de intenção deslocado no tempo (milhares de deslocamentos). Isso gera a distribuição nula **empírica**, com os defeitos reais do hardware dentro, e substitui a suposição de que o REG é perfeito.
  - **Dois REGs:** um segundo REG idêntico, ligado ao mesmo ESP32 mas blindado e fora do foco do operador, é o "segundo detector" e a testemunha. Um efeito que aparece igual nos dois aponta para causa comum (fonte, temperatura, campo).
  - **Canais auxiliares:** registrar tensão de alimentação, temperatura e (se houver) um magnetômetro barato junto com cada bloco, e usá-los como vetos pré-definidos.
- **(d) Confiança:** **estabelecido** como metodologia. É o que separa "achei algo" de "achei algo que sobrevive a um auditor".

### R7. Ressonância estocástica: um teste barato do mecanismo (tensão no elétron ou probabilidade "orientada a metas"?)

- **(a) Lá:** num comparador com limiar θ e ruído de desvio σ, um deslocamento minúsculo de tensão δV muda a probabilidade do bit por cerca de `δV · φ(θ/σ)/σ`, onde φ é a densidade normal (conta minha). Com limiar **no centro** (θ = 0), a sensibilidade é máxima e menos ruído ajuda. Com limiar **deslocado**, existe um ruído ótimo (σ = θ): é a ressonância estocástica de um limiar simples.
- **(b) Analogia:** a T.R.I. propõe "modulação local da estatística de elétrons" (mapa, seção 1). Se isso for literal, a intenção agiria como um δV na junção do BC547, e o efeito sobre cada bit deveria seguir a curva acima. Se, ao contrário, o efeito for "orientado a metas" (Bancel, 2017; Schmidt; o PEAR achando o mesmo ε em fontes físicas muito diferentes), ele apareceria só **no bit que alimenta o feedback**, qualquer que seja o limiar.
- **(c) Como aplicar:**
  - Gravar **o valor bruto do ADC (12 bits)**, não só o bit. Isso permite derivar, depois, bits com vários limiares (centro, +1σ, −1σ, +2σ) **dos mesmos dados**.
  - O feedback ao operador usa só o limiar central. Pré-registrar a previsão: no modelo mecânico, o efeito nos limiares deslocados deve ser ~0,61× (para ±1σ) e ~0,14× (para ±2σ) o efeito central, com o mesmo sinal; no modelo orientado a metas, ~0 nos limiares deslocados.
  - Custo: zero de hardware, só firmware e espaço no SD.
  - Corrigir antes o viés do limiar (centro do ADC perto de 2000, e não 2048; mapa, 4.3): medir a mediana real em calibração e usar XOR com gabarito alternado, como o PEAR.
  - **Não** acrescentar ruído para "amplificar": com limiar central, mais ruído reduz a sensibilidade a um δV.
- **(d) Confiança:** a física do limiar é **estabelecida**. Usá-la para discriminar mecanismos de psi é **especulativo** (ideia minha, sem precedente localizado). Mas o teste é decisivo e de graça.

### R8. Vários REGs em paralelo (ressonância estocástica supralimiar de Stocks)

- **(a) Lá:** um conjunto de N limiares com ruídos independentes transmite mais informação que um só (Stocks, 2000).
- **(b) Analogia:** N fontes de ruído independentes (N transistores) com a mesma intenção.
- **(c) Como aplicar:** montar de 4 a 8 fontes de avalanche (cada uma custa poucos reais em componentes) e somar as saídas. No modelo por bit, o z por unidade de tempo cresce com √N. No modelo orientado a metas, a soma não ganha nada. É outra forma de responder à pergunta do R1.
- **(d) Confiança:** física **estabelecida**; aplicação **especulativa**.

### R9. Tratar o "efeito que foge" como propriedade do canal a ser medida, não como desculpa

- **(a) Lá:** o axioma da não transmissão (von Lucadou e colaboradores) prevê que usar o efeito como sinal o faz sumir ou mudar de lugar. O declínio por posição serial do PEAR (pico na 1ª série, queda na 2ª e 3ª; TXT 04) e a falha da análise planejada no estudo 2 de Carpenter são compatíveis com isso, e também com acaso e viés.
- **(b) Analogia:** se o axioma estiver certo, o interfone, no sentido de canal confiável, é **impossível por princípio**, e o máximo possível seriam correlações significativas mas não utilizáveis. Isso precisa ser enfrentado de frente, porque é a objeção mais séria **de dentro** da própria parapsicologia.
- **(c) Como aplicar:**
  - Pré-registrar duas condições: **"exploratória"** (respostas já conhecidas pelo sistema, sem consequência) e **"de uso"** (a resposta será usada para uma decisão real e verificável depois). Comparar ε entre elas.
  - Pré-registrar também onde o efeito "deslocado" seria procurado (variância, autocorrelação, o REG testemunha), com correção para comparações múltiplas. Sem isso, "o efeito foi para outro lugar" vira hipótese infalseável, que é exatamente o problema apontado no mapa (4.1).
- **(d) Confiança:** **especulativo/controverso**. O valor está em transformar a objeção em experimento.

---

## 3. Ideias de experimento (pequenas, baratas, testáveis com o hardware do projeto)

Todas pressupõem: bug da análise corrigido, viés do limiar medido, cronograma de intenção sorteado e lacrado por hash, plano de análise pré-registrado (OSF ou AsPredicted) e Z escondido do operador.

| # | Nome | O que muda | Pergunta que responde | Custo |
|---|---|---|---|---|
| **E0** | Calibração sem ninguém | REG ligado 48 h sem operador; medir viés, autocorrelação e a taxa máxima de bits independentes | Qual é a taxa útil do canal? O "zero" é zero? | Zero |
| **E1** | **Por bit ou por intenção?** | Dentro de cada sessão, blocos sorteados a taxa baixa (1 kbit/s) e alta (a maior taxa independente do E0); operador cego à taxa | Se ε por bit for igual nas duas taxas, o modelo é por bit e o interfone fica viável com hardware rápido. Se o z por bloco for igual nas duas, o efeito é por intenção | Comparador + firmware |
| **E2** | Multilimiar | Gravar o ADC bruto; derivar bits em 4 limiares; feedback só no central | Mecânico (δV na junção) ou orientado a metas? (R7) | Zero |
| **E3** | Injeção cega | Script independente injeta ε = 1e-3 e 3e-4 em segmentos sorteados de dados de calibração | A análise acha o que existe e não acha o que não existe? Qual é o menor ε detectável em X horas? | Zero |
| **E4** | Bobina como interferência | Bobina 7,83 Hz ligada e desligada por um código; intenção por outro código independente; inicialmente **sem operador**, com intenção simulada | A demodulação por correlação (R2) rejeita o artefato da bobina? Só depois disso vale a pena testar a bobina com operador | Bobina já prevista |
| **E5** | Carpenter com REG | 12 perguntas binárias cujas respostas são bits lacrados de outro gerador, revelados no fim + pilotos intercalados + escala de humor curta antes da sessão; SPRT por pergunta | Pilotos e humor predizem a direção? A maioria ponderada supera a ingênua? | Zero |
| **E6** | Dois REGs | Um REG no foco do operador e um testemunha blindado, gravados em paralelo | O efeito é local ao REG-alvo ou é causa comum? | Segundo módulo (poucos reais) |
| **E7** | Dose de fontes | 1, 2, 4 e 8 fontes somadas, sorteadas por bloco | O z cresce com √N (por bit) ou não (orientado a metas)? (R8) | Transistores extras |
| **E8** | Uso contra exploração | Mesma tarefa, sorteada como "exploratória" ou "de uso" | O efeito some quando vai ser usado? (R9) | Zero |

**Ordem sugerida:** E0 → E3 → E4 (validam o instrumento sem depender de psi) → E1 e E2 (as duas perguntas que mais mudam o projeto) → E5 a E8.

**Critério de fracasso declarado (proteção para o dono):** fixar antes um número de bits e de sessões. Se ao final o ε medido no E1 for compatível com zero e o limite superior de 95% ficar abaixo de, por exemplo, 3e-5, o interfone por REG nesta forma deve ser declarado inviável. Esse resultado também é publicável e útil.

---

## 4. Referências essenciais

**Teoria da informação e detecção**
- Shannon, C. E. (1948). A Mathematical Theory of Communication. *Bell System Technical Journal* 27.
- MacKay, D. J. C. (2003). *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press. (Capacidade do BSC, p. 15.)
- Cover, T. M. & Thomas, J. A. (1991). *Elements of Information Theory*. Wiley.
- Wald, A. (1945). Sequential Tests of Statistical Hypotheses. *Annals of Mathematical Statistics* 16(2).
- https://en.wikipedia.org/wiki/Binary_symmetric_channel

**Detecção coerente, radioastronomia, SETI, LIGO, spread spectrum**
- Dicke, R. H. (1946). The measurement of thermal radiation at microwave frequencies. *Review of Scientific Instruments* 17(7):268-275. doi:10.1063/1.1770483
- Michels, W. C. & Curtis, N. L. (1941). A Pentode Lock-In Amplifier of High Frequency Selectivity. *Review of Scientific Instruments* 12(9):444.
- Abbott, B. P. et al. (2016). Observation of Gravitational Waves from a Binary Black Hole Merger. *Physical Review Letters* 116, 061102. arXiv:1602.03837
- Enriquez, J. E. et al. (2017). The Breakthrough Listen Search for Intelligent Life: 1.1-1.9 GHz observations of 692 Nearby Stars. *ApJ*. doi:10.3847/1538-4357/aa8d1b, arXiv:1709.03491
- https://en.wikipedia.org/wiki/Lock-in_amplifier · https://en.wikipedia.org/wiki/Process_gain · https://en.wikipedia.org/wiki/GPS_signals

**Ressonância estocástica**
- Benzi, R., Sutera, A. & Vulpiani, A. (1981). The mechanism of stochastic resonance. *J. Phys. A* 14(11):L453-L457.
- Nicolis, C. (1982). Stochastic aspects of climatic transitions: response to a periodic forcing. *Tellus* 34(1):1-9.
- Gammaitoni, L., Hänggi, P., Jung, P. & Marchesoni, F. (1998). Stochastic resonance. *Reviews of Modern Physics* 70(1):223-287.
- Wiesenfeld, K. & Moss, F. (1995). Stochastic resonance and the benefits of noise: from ice ages to crayfish and SQUIDs. *Nature* 373:33-36.
- Stocks, N. G. (2000). Suprathreshold stochastic resonance in multilevel threshold systems. *Physical Review Letters* 84:2310-2313.

**Psi, redundância e mensagens**
- Fisk, G. W. & West, D. J. (1956). ESP and mood: Report of a "mass" experiment. *J. Society for Psychical Research* 38:1-7.
- Fisk, G. W. & West, D. J. (1957). Towards accurate predictions from ESP data. *J. Society for Psychical Research* 39:157-162.
- Ryzl, M. (1966). A model of parapsychological communication. *J. Parapsychology* 30:18-30.
- Brier, R. M. & Tyminski, W. V. (1970a, b). Psi Application: Part I e Part II (The majority vote technique). *J. Parapsychology* 34:1-25 e 26-36.
- Kennedy, J. E. (1979). Redundancy in psi information. *J. Parapsychology* 43:290-314.
- Carpenter, J. C. (1983a, b). Prediction of forced-choice ESP performance, Parts I e II. *J. Parapsychology* 47:191-216 e 217-236.
- Puthoff, H. E. (1985). Calculator assisted psi amplification. *Research in Parapsychology 1984*:48-51.
- Puthoff, H. E., May, E. C. & Thomson, M. J. (1986). *Research in Parapsychology 1985*:73-77.
- Radin, D. I. (1991). Enhancing effects in psi experiments with sequential analysis. *Research in Parapsychology 1990*:21-25.
- Carpenter, J. C. (1991). Prediction of forced-choice ESP performance, Part III. *J. Parapsychology* 55:227-280.
- Carpenter, J. C. (2010). Laboratory Psi Effects May Be Put to Practical Use: Two Pilot Studies. *J. Scientific Exploration* 24(4):667-690.
- Schmidt, H. (1987). The Strange Properties of Psychokinesis. *J. Scientific Exploration* 1(2). https://fourmilab.ch/rpkp/strange.html

**REG, replicações e limites**
- Jahn, R. G., Dunne, B. J., Nelson, R. D., Dobyns, Y. H. & Bradish, G. J. (1997). Correlations of Random Binary Sequences with Pre-Stated Operator Intention: A Review of a 12-Year Program. *J. Scientific Exploration* 11(3):345-367. (TXT 04 em `fontes/ciencia/local/pear/txts/`.)
- Jahn, R. G. et al. (2000). Mind/Machine Interaction Consortium: PortREG replication experiments. *J. Scientific Exploration* 14(4).
- Bösch, H., Steinkamp, F. & Boller, E. (2006). Examining psychokinesis: the interaction of human intention with random number generators. A meta-analysis. *Psychological Bulletin* 132(4):497-523.
- Lucadou, W. v., Römer, H. & Walach, H. (2007). Synchronistic Phenomena as Entanglement Correlations in Generalized Quantum Theory. *J. Consciousness Studies* [volume e páginas não confirmados].
- Maier, M. A. et al. (2020). A preregistered multi-lab replication of Maier et al. (2014, Exp. 4) testing retroactive avoidance. *PLOS ONE* 15(8):e0238373.
- Bancel, P. A. (2017). Searching for global consciousness: a 17-year exploration. *Explore* 13(2):94-101. doi:10.1016/j.explore.2016.12.003 [corrigido na verificação: dados bibliográficos vindos de `protocolos-psi-ja-testados.md`].
- Grote, H. (2015). A Correlation Study between Human Intention and the Output of a Binary Random Event Generator. *J. Scientific Exploration* 29(2). https://www.journalofscientificexploration.org/index.php/jse/article/view/793 [confirmado na verificação]
- Grote, H. (2017), *JSE* 31(2); Grote, H. (2021), *JSE* 35(2) (análise cega) [confirmados na verificação por listagem; não lidos].

**Pistas não confirmadas para buscar depois**
- Kennedy, J. E., artigo sobre a natureza evasiva do psi quando aplicado [não confirmado].
- Chapeau-Blondeau, F. & Rousseau, D., "Raising the noise to improve performance in optimal processing" [não lido].

---

## Verificação (verificador adversarial, 11/12/2026)

Método: tentei refutar as afirmações de maior peso, priorizando as que sustentam mudanças no projeto. Fontes usadas: busca na web (até a cota acabar), leitura direta de páginas e PDFs e o TXT 04 do PEAR em `fontes/ciencia/local/pear/txts/`. As contas numéricas foram refeitas à mão.

**Confirmado**
- Todas as contas da seção 0 e do R7: N = (z/2ε)² dá 1,35 × 10⁸ bits para 99% com ε = 1e-4 (37,6 h a 1 kbit/s; 2,3 min a 1 Mbit/s). O limite de Shannon dá 3,5 × 10⁷. A letra de 5 bits dá 1,0 × 10⁹ (repetição) contra 5,5 × 10⁸ (Hadamard). Os fatores 0,61 e 0,14 do multilimiar são φ(1)/φ(0) e φ(2)/φ(0).
- Tabela 2 do PEAR (TXT 04): DL 20,8 ± 5,5 e D2K 15,1 ± 5,6 (× 10⁻⁵).
- Carpenter (2010), no PDF do JSE: 51,7% por voto, 92% (11 de 12, p = 0,004) no estudo 1; no estudo 2, a análise planejada deu 7 de 12 (p = 0,56) e a exploratória deu 10 de 12 (p = 0,021).
- Schmidt (1987), no texto da fourmilab: 50,9% e z = 3,3; 52,4% e z = 5,3; 54,6% de 832 blocos; z = 3,1 contra z = −0,7 quando outra pessoa observava primeiro; "decepcionantemente fracos".
- Maier et al. (2020): N = 2.004, 5 laboratórios, BF01 = 4,38.
- Grote: existe, e são três estudos no JSE (2015, 2017, 2021). O de 2015 deu nulo no geral.

**Corrigido**
- O "efeito por bit no PEAR" foi rebaixado para **evidência fraca** (~1,5σ). Isso pesa no projeto: o E1 continua sendo o experimento mais importante, mas não há base para esperar de antemão que acelerar o REG funcione.
- Os números do consórcio MMI (227 participantes, ~2 milhões de trials): **fonte não localizada**. Ficou o resultado confirmado: falha na medida primária, em 3 laboratórios.
- Foram completados os dados bibliográficos de Bancel (2017) e de Lucadou et al. (2007). Lucadou foi completado por fonte secundária.

**Não verificado (cota esgotada ou acesso bloqueado)**
- Carpenter (1991), 127 de 163; o resultado de Fisk & West, Ryzl, Brier & Tyminski, Puthoff e Radin (vêm só da bibliografia de Carpenter 2010).
- Os detalhes do LIGO (time slides, canais auxiliares) e a perda de 2/π da decisão dura.

**Ponto adversarial que vale para todos os arquivos desta pasta**
- O "teste por bit ou por intenção" aparece com cinco desenhos diferentes:
  - aqui, E1: taxa de 1 kbit/s contra a máxima;
  - `interfaces-cerebro-maquina.md`, E1;
  - `protocolos-psi-ja-testados.md`, E1: trials de 20, 200 e 2.000 bits;
  - `mente-corpo-comprovado.md`, E3: trials de 100 e 1.000 bits;
  - `ideias-rejeitadas-que-venceram.md`, Exp. 3, e `fonte-de-aleatoriedade-e-sensores.md`, E5.
- Eles testam coisas parecidas, mas não idênticas. Variar a **taxa** mantendo o tempo de intenção testa "por bit × por tempo de intenção". Variar o **tamanho do trial** mantendo a taxa testa "por bit × por decisão/trial" (a DAT).
- Recomendação: um único desenho fatorial pré-registrado (taxa × tamanho do trial), em vez de cinco experimentos soltos.
- Para dimensionar: com ε = 1e-4, separar as duas hipóteses exige da ordem de 10⁸ a 10⁹ bits por célula. Esse experimento sozinho já custa dezenas de horas de operador.
