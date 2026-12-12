# 00 - Interseções: respostas que já existem

> **Pergunta deste arquivo:** a tese do dono é que a resposta está na **interseção** de áreas, e que áreas aparentemente sem relação podem já ter resolvido partes do "interfone com o outro lado". Este arquivo junta as oito frentes desta pasta, a síntese dos pensadores e a pesquisa de TCI, e responde: **o que já existe, onde duas ou mais áreas apontam para a mesma coisa, e como montar o interfone com isso.**
>
> **Data:** 11/12/2026.
>
> **Base:** os 8 arquivos desta pasta, na versão corrigida pelo verificador adversarial (seção "Verificação" de cada um); `pensadores/00 - Pensadores x Perguntas do Projeto.md`; `pesquisa-tci.md`; seções 1 e 4 de `00 - Mapa do Projeto.md`. Foram feitas 2 buscas novas na web (ARV e Leibniz/I Ching) e 1 leitura direta de página (Psi Encyclopedia). Nenhum número novo foi inventado; as contas novas foram feitas em Python e estão marcadas como **conta própria**.
>
> **Legenda de confiança:**
> - **estabelecido:** consenso, replicado;
> - **controverso:** publicado, mas contestado ou não replicado de forma independente;
> - **especulativo:** hipótese nascida da interseção, sem dado direto.
>
> **Aviso honesto que vale para o arquivo todo:** a existência do efeito (intenção desviando um REG) é **controversa**. As grandes replicações modernas deram nulo (PortREG 2000; Maier et al. 2018, BF01 = 10,07; Transparent Psi 2023 para precognição). O que este arquivo oferece é a forma mais inteligente de **descobrir se funciona** e de **fazer funcionar se funcionar**. Nada aqui separa "consciência do outro lado" de "operador vivo"; isso continua em aberto (seção 5).

---

## Sumário

0. [A resposta curta](#0-a-resposta-curta)
1. [Tabela: respostas transferíveis](#1-tabela-respostas-transferíveis)
2. [As interseções (o núcleo da tese)](#2-as-interseções-o-núcleo-da-tese)
3. [Como fazer o interfone: arquitetura em camadas](#3-como-fazer-o-interfone-arquitetura-em-camadas)
4. [Experimentos curtos e baratos, em ordem](#4-experimentos-curtos-e-baratos-em-ordem)
5. [O que continua em aberto: onde o projeto pode contribuir](#5-o-que-continua-em-aberto-onde-o-projeto-pode-contribuir)
6. [Fontes](#6-fontes)

---

## 0. A resposta curta

1. **A tese do dono se sustenta em parte, e de um jeito concreto.** Em pelo menos dez pontos, tradições religiosas, engenharia de comunicação, neurociência, metaciência e parapsicologia chegaram **à mesma regra por caminhos independentes**. O exemplo mais forte: as regras dos oráculos (I Ching, Delfos, Ifá, Kardec) coincidem com as regras de estatística que hoje protegem contra falso positivo. Isso não prova que o "outro lado" responda. Prova que **o jeito certo de perguntar já foi descoberto várias vezes**.
2. **O interfone é um problema de canal, e a matemática do canal é estabelecida.** Com o efeito do tamanho do PEAR (ε ≈ 10⁻⁴ por bit), uma resposta sim/não com 99% de confiança custa ~1,35 × 10⁸ bits: **~38 h a 1 kbit/s** (taxa atual do firmware). Frases são inviáveis nessa taxa. Duas alavancas mudam isso, e as duas são testáveis: **taxa de bits** (só ajuda se o efeito for "por bit") e **operador** (o custo cai com o quadrado de ε).
3. **A pergunta que mais muda o projeto não é "existe efeito?", e sim "de que tipo é o efeito?"**: por bit, por intenção, por decisão do operador (DAT) ou orientado ao objetivo (Bancel). Cada resposta leva a um interfone diferente. O projeto pode decidir isso com hardware barato.
4. **Cortar o que nenhuma área apoia:** a bobina de 7,83 Hz como "sintonia" (não é ressonância de spin de nada a 50 µT; é a maior fonte de artefato) e o "acoplamento de spin" no BC547 (não tem seletor de spin). Ritmo e estado vão **no operador**, não no circuito.

---

## 1. Tabela: respostas transferíveis

Colunas: **resposta** (o que já foi resolvido lá) · **domínio de origem** · **onde aplica** (T = teoria, H = hardware, P = protocolo, A = análise, O = operador) · **confiança** (do método / da aplicação ao REG) · **arquivo de origem**.

| # | Resposta transferível | Domínio de origem | Onde aplica | Confiança | Origem |
|---|---|---|---|---|---|
| 1 | O custo de 1 bit confiável cresce com 1/ε²; código corretor só ganha 2 a 4× em SNR baixíssimo | Teoria da informação (Shannon 1948) | A, H | estabelecido / ε controverso | `sinal-fraco-em-ruido` §0 |
| 2 | Somar desvios brutos (decisão suave) em vez de contar "trials acima" | Comunicações digitais | A | estabelecido | `sinal-fraco` R4 |
| 3 | Teste sequencial (SPRT) com teto e saída "não sei" | Estatística (Wald 1945); P300 em BCI | A, P | estabelecido | `sinal-fraco` R4; `interfaces` R1 |
| 4 | Modular a intenção por cronograma secreto e demodular por correlação (lock-in, Dicke, ON/OFF do SETI) | Física experimental, radioastronomia | P, A | estabelecido (rejeita artefato; não aumenta ε) | `sinal-fraco` R2 |
| 5 | Símbolos piloto de resposta conhecida para estimar o canal e o sinal (acerto ou "psi-missing") | Telecom; Brier & Tyminski 1970; Carpenter 1983-2010 | P, A | estabelecido em telecom / controverso em psi | `sinal-fraco` R3 |
| 6 | Voto por maioria com inversão quando o preditor indica erro: 51,7% por voto → 92% por maioria | Parapsicologia aplicada (Carpenter 2010, estudo 1; o estudo 2 falhou na análise planejada) | A, O | controverso | `sinal-fraco` §1.7 |
| 7 | Injeção cega de sinais falsos; fundo por deslocamento temporal; dois detectores; canais testemunha | LIGO; caso Weber | A, H | estabelecido | `sinal-fraco` R6; `ideias-rejeitadas` R2-R3 |
| 8 | Troca oculta da fonte ("teste de Wood") | História da ciência (raios N, 1904) | P, H | estabelecido como método | `ideias-rejeitadas` R1 |
| 9 | Registrar ADC bruto e derivar bits em vários limiares; prever 0,61× e 0,14× do efeito em ±1σ e ±2σ se for "empurrão físico" | Física de limiar, ressonância estocástica | H, A, T | física estabelecida / uso especulativo | `sinal-fraco` R7 |
| 10 | Gravar bruto, XOR e hash; o hash destrói qualquer viés físico | Engenharia de RNG; argumento de Bancel | H, A, T | técnica estabelecida / leitura controversa | `fonte-de-aleatoriedade` R2, E2 |
| 11 | Health tests contínuos e fase 0 de calibração (≥ 1 milhão de trials) | NIST SP 800-90B; prática do PEAR e do GCP | H, P | estabelecido | `fonte` R3 |
| 12 | Sensores sentinela (temperatura, tensão, magnetômetro, acelerômetro, microfone) | Engenharia; FieldREG; poliágua | H, A | estabelecido | `fonte` R4; `estados` R2 |
| 13 | Bobina bifilar campo/sham/off, testada primeiro sem operador | Bioeletromagnetismo | H, P | técnica estabelecida / efeito especulativo | `fonte` R5 |
| 14 | Sem seletor de spin, mudança de spin não vira corrente; 7,83 Hz exige 0,28 nT para ressoar o elétron | Química de spin, biologia quântica | T, H | estabelecido | `biologia-quantica` R3, §1.6 |
| 15 | Calibrar a suscetibilidade do REG (µT-equivalente, µV-equivalente); ~12 µV na entrada já dão ΔP = 1e-4 | Química de spin (curvas de resposta) | H, A, T | estabelecido / B_eq especulativo | `biologia` R2 |
| 16 | Calibração por usuário com decodificador congelado; teste só em dados novos | BCI (Card 2024; Willett 2023) | A, O | estabelecido em BCI / assinaturas do PEAR controversas | `interfaces` R2 |
| 17 | 10% a 50% das pessoas não controlam BCI; encontrar é mais fácil que treinar (SRI: ~1% consistentes) | BCI; Stargate (Utts 1995) | O, P | estabelecido em BCI / controverso em psi | `interfaces` R3; `protocolos` R2 |
| 18 | Feedback sham para separar aprendizagem real de expectativa | Neurofeedback (Thibault & Raz 2017) | P | estabelecido | `interfaces` R5 |
| 19 | Aprender sem estratégia explícita ("deixar acontecer") | Neurofeedback (Kober 2013, n = 4) | O | controverso | `interfaces` R4 |
| 20 | Estado fisiológico como covariável ou gatilho decidido antes, nunca filtro posterior | BCI assíncrona; DMILS | P, A | estabelecido | `interfaces` R6; `mente-corpo` 2.4 |
| 21 | Ideomotor: microações executam a expectativa; tirar do operador a escolha de quando começar e parar | Psicologia (Faraday 1853; Clever Hans) | P, H | estabelecido | `mente-corpo` 2.2 |
| 22 | Cegar o experimentador que também é operador; análise com rótulos embaralhados | Pigmalião, Clever Hans; física de partículas | A, P | estabelecido | `mente-corpo` 2.5 |
| 23 | Alvo rico, dinâmico e com contraste rende mais que escolha forçada abstrata; codificar binário diretamente deu nulo (SAIC Exp. 4) | Stargate, Ganzfeld | P, O | controverso | `protocolos` R4, R3 |
| 24 | ARV: cada resposta possível é ligada a uma imagem; o operador só vê a do resultado real | Parapsicologia aplicada | P | controverso (ver §2, I8) | `protocolos` R3; busca nova |
| 25 | Regras oraculares: pergunta única, fixada antes, não repetir, dia marcado, teste de prontidão antes | I Ching (Hex. 4), Delfos, Ifá, Kardec | P, A, O | correspondência com estatística estabelecida | `estados` R1 |
| 26 | Medir variância de segmentos definidos antes, não só a média | FieldREG II (PEAR) | A | método estabelecido / resultado controverso | `estados` R2 |
| 27 | Preparação, estado receptivo, ritmo e grupo coeso como variáveis sorteadas | Tradições (Delfos, Umbanda, sufismo, xamanismo, Nostradamus) | O, P | fato documental / efeito especulativo | `estados` §1.6, R3, R6 |
| 28 | Discernir o que vem: critério fixado antes, conteúdo imprevisto e verificável | 1 Jo 4:1; Inácio; Kardec LM 143; Sidgwick; Hyman | A | estabelecido como método | `estados` R5; `pensadores` P7 |
| 29 | Mensagem distribuída que só faz sentido junta (cross-correspondences) | Myers, SPR | P, A | histórico / controverso | `pensadores` P7 |
| 30 | Axioma da não transmissão: usar o efeito como sinal o faria sumir ou se deslocar | Parapsicologia teórica (Lucadou 2007) | T, P | controverso | `sinal-fraco` R9 |
| 31 | DAT: o desvio viria da escolha do momento, não de força | Stargate/SAIC (May et al. 1995) | T, H | controverso; o PEAR 1997 a declara incompatível com os próprios dados | `protocolos` R1 |
| 32 | Efeito orientado ao objetivo de quem desenha o experimento | GCP (Bancel 2017) | T, P | controverso | `protocolos` §1.5 |
| 33 | Fonte determinística deu nulo no PEAR; fontes físicas diferentes deram efeito comparável | PEAR 1997 (TXT 04) | T, H | controverso (dado do PEAR) | `fonte` §1.4 |
| 34 | Por bit ou por trial: 2.000 bits (15,1 ± 5,6) contra 200 bits (20,8 ± 5,5) × 10⁻⁵ por bit; pende fracamente (~1,5σ) para "por bit" | PEAR 1997, Tabela 2 | T, H | evidência fraca | `sinal-fraco` §1.7 |
| 35 | Fase exploratória separada da confirmatória; parâmetro errado pode esconder efeito (Marshall: cultura de 2 dias) | História da medicina; metaciência | P | estabelecido | `ideias-rejeitadas` R4 |
| 36 | Prever um padrão (simetria HI/LO, especificidade A/B), não só "um desvio" | Vine-Matthews; LIGO | T | estabelecido | `ideias-rejeitadas` R6 |
| 37 | "O efeito encolhe com rigor?" como termômetro por versão de hardware | Fusão a frio (DOE 2004); Langmuir | A | estabelecido como heurística | `ideias-rejeitadas` R9 |
| 38 | Colaboração adversarial e kit aberto antes de divulgar | Transparent Psi; Benveniste; Shechtman | P | estabelecido | `ideias-rejeitadas` R8 |
| 39 | Sham do REG com PRNG de semente comprometida (controle duro) e pré-gravado físico como teste separado de retro-PK | Placebo/SAMSON; Schmidt 1987 | P, H | estabelecido | `mente-corpo` 2.3 |
| 40 | Ação e reação moral já mensurável por via mediada (dar apoio, gastar com os outros) | Psicologia social (Brown 2003; Dunn 2008) | T | estabelecido como associação e para humor | `mente-corpo` 2.8 |
| 41 | Convergência médium (Peres 2012) e "filtro frontal" (Freedman) na região frontal-medial esquerda | Neuroimagem espírita + neurologia | T, O | especulativo (2 pacientes; Cortex com análise post hoc e duas críticas publicadas) | `interfaces` R8 |
| 42 | Tempo sideral local (~13,5 h LST) como covariável | Cognição anômala (Spottiswoode 1997) | A | especulativo para REG | `protocolos` R7 |

---

## 2. As interseções (o núcleo da tese)

Critério: só entra aqui o que **duas ou mais áreas independentes** apontam como a mesma coisa. Para cada uma: quem converge, o que sugere de concreto e o limite honesto.

### I1. "Pergunte uma vez, no dia marcado, e não repita": a regra oracular é a regra estatística

- **Quem converge:**
  - **I Ching**, Hexagrama 4: "Se pergunta duas ou três vezes, é importunação. Se importuna, nada informo" (tradução Wilhelm/Baynes, citada de memória no arquivo de origem: **[não reconferido]**).
  - **Delfos:** consulta um dia por mês; teste de prontidão (a cabra tinha de estremecer) **antes** de abrir o oráculo.
  - **Kardec**, LM 318: os Espíritos "não se submetem aos nossos caprichos".
  - **Estatística:** parada opcional e análises múltiplas inflam falso positivo; o remédio é pré-registro, tamanho fixo ou SPRT com regra fixada antes.
  - **Física de partículas e cosmologia:** análise cega (MacCoun & Perlmutter 2015).
  - **Caso real:** o único positivo de Barušs 2007 (9 de 11, p = 0,042) veio de perguntas decididas durante o estudo, 10 delas na última sessão. É exatamente a "pergunta repetida até sair a resposta" que o I Ching proíbe.
- **O que sugere de concreto:** um **Modo Oráculo** no firmware. Cada pergunta é registrada com hash antes; recebe um único bloco de bits de tamanho fixo (ou um SPRT com teto); pergunta repetida fica registrada como violação; número máximo de sessões por semana fixado antes; "portão de prontidão" decidido **antes** de gerar qualquer bit, com toda sessão abortada registrada.
- **Limite:** a correspondência é de **método** (estabelecida). Que o oráculo responda acima do acaso é **especulativo**.

### I2. "O sorteio binário é um canal": Ifá, sortes bíblicas, Leibniz e Shannon

- **Quem converge:**
  - **Ifá/merindilogun:** 256 sinais = 2⁸, com significado **fixo** de cada odu; o livro clássico de Bascom (1969) tem por subtítulo "Communication between Gods and Men".
  - **Bíblia:** "A sorte se lança no regaço, mas do Senhor procede toda decisão" (Pv 16:33); escolha de Matias por sorte (At 1:26); Urim e Tumim.
  - **Delfos:** na falta da Pítia, respostas sim/não com feijões de duas cores.
  - **Matemática:** em 4/11/1701, o jesuíta Joachim Bouvet escreveu de Pequim a Leibniz apontando a correspondência entre os hexagramas do I Ching (arranjo atribuído a Fuxi) e a aritmética binária. Leibniz recebeu a carta em 01/04/1703 e, em uma semana, enviou à Academia de Paris a *Explication de l'Arithmétique Binaire* (fonte: historyofinformation.com, com base em estudos citados ali). Um estudo em *Science in Context* nota que a correspondência é **puramente formal**.
  - **Shannon (1948):** um canal binário com ruído transmite informação com erro tão pequeno quanto se queira, abaixo da capacidade C.
- **O que sugere de concreto:**
  1. O REG **é** um lançador de sortes eletrônico. A linguagem do projeto pode assumir isso sem constrangimento.
  2. O **livro de códigos** (o que cada sequência significa) tem de ser **fixo e publicado antes**, como os 256 odus. Na prática: um arquivo `codebook.json` com hash e carimbo de tempo.
  3. Para múltipla escolha, usar um **código ortogonal de 32 palavras** (Hadamard): ~1,9× menos bits que 5 perguntas sim/não independentes (conta de `sinal-fraco` R5).
- **Limite:** a convergência mostra que **o formato** (binário, codebook fixo) é antigo e robusto. Não diz nada sobre se há alguém do outro lado escolhendo o resultado.

### I3. "Receptividade em vez de força"

- **Quem converge:**
  - **Tradições:** Nostradamus ("esvaziar a alma de todo cuidado"), a Pítia, o monitoramento aberto budista, a Gita 2.47 (agir sem apego ao fruto; a ligação com o REG é **hipótese**, não afirmação da Gita).
  - **William James:** "lowering of the brain-threshold" nos médiuns.
  - **PEAR:** operadores falavam em "sair do caminho"; o maior efeito individual veio de um operador que usava só o modo manual, "que permitia uma abordagem meditativa" (Psi Encyclopedia).
  - **Neurofeedback:** quem aprendeu SMR foi quem **parou** de usar estratégia explícita (Kober et al. 2013; n = 4 no subgrupo).
  - **Neurologia:** Freedman propõe que o automonitoramento frontal **inibe** o efeito.
  - **Neuroimagem espírita:** médiuns experientes em psicografia mostraram **menos** atividade em seis áreas, inclusive o cingulado anterior esquerdo, com texto mais complexo (Peres et al. 2012).
- **O que sugere de concreto:** trocar a instrução do doc 4 ("concentre-se com força") por um **fator sorteado** dentro do mesmo operador: (1) concentração firme, (2) entrega receptiva ("deseje e solte"), (3) distração (contar de 3 em 3 para trás). O sorteio é feito pelo firmware depois do commit da sessão.
- **Limite honesto, que pesa:** o próprio PEAR (TXT 04, seção E) achou "pouco padrão de correlação" entre estratégia e sucesso; o traço comum dos melhores era o **vínculo** com o aparelho (I4). O resultado do *Cortex* dependeu de ponderação post hoc (p = 0,31 na análise pré-especificada) e recebeu duas críticas publicadas. Por isso é **hipótese a sortear**, não recomendação.

### I4. "Vínculo e ressonância": o fator F tem rosto

- **Quem converge:**
  - **PEAR:** os operadores mais eficazes descreviam o aparelho em termos de "bond or resonance" (TXT 04); duplas com vínculo afetivo tiveram efeito maior que os indivíduos (Dunne 1991; `pensadores` cita "nearly seven times larger", mas `estados-de-consciencia` marca a razão como **[não reconferida]**).
  - **FieldREG II:** situações de "ressonância subjetiva" deram p = 2,2 × 10⁻⁶; reuniões "mundanas", p = 0,91.
  - **Ganzfeld:** vínculo emocional com o emissor entre os traços favoráveis (Bem & Honorton 1994).
  - **Kardec:** homogeneidade de pensamento do grupo; **Umbanda:** a "corrente" de médiuns; **sufismo:** círculo de *dhikr*.
- **O que sugere de concreto:** a primeira versão **operacional** do F da T.R.I.: (a) duplas com vínculo × indivíduo; (b) experimentador convidativo × cético; (c) situações classificadas como "ressonantes" ou "mundanas" **antes** do evento, no pré-registro, por alguém que não vê dados.
- **Limite:** todo o lado empírico vem do PEAR e de laboratórios favoráveis. E o FieldREG tem o mesmo problema que Bancel apontou no GCP: quem escolhe os segmentos é a equipe que espera o efeito. No Egito, o mesmo lugar deu efeito **com e sem** prática.

### I5. "O operador é raro: encontre, não fabrique"

- **Quem converge:**
  - **BCI:** 10% a 50% das pessoas não controlam BCI de imaginação motora ("analfabetismo de BCI"); o campo faz triagem e calibração individual.
  - **Stargate:** cerca de 1% dos voluntários acertava de forma consistente; "é mais fácil encontrar do que treinar" (Utts 1995, item 4) **[números do relatório não reconferidos]**.
  - **PEAR:** ~15% de operadores não selecionados com "sucesso" (Psi Encyclopedia); 57,3% de 199 separaram HI e LO na direção certa (z = 2,06).
  - **Ganzfeld:** selecionados se saíram melhor (Storm et al. 2010).
  - **Tradições:** vocação mediúnica, babalaô com anos de iniciação, "médium educado".
  - **Contraponto que confirma o padrão:** 12.571 pessoas comuns com relaxamento breve deram nulo (Maier et al. 2018).
- **O que sugere de concreto:** triagem em **duas fases** (exploratória com muita gente; confirmatória só com os selecionados e dados **novos**) e **decodificador por operador congelado** com hash antes do teste (inclusive "operador Y decodificado com sinal invertido", se declarado antes). É o que a BCI faz há 20 anos.
- **Limite:** a assinatura de um operador pode ser instável ("o que ajuda numa ocasião pode falhar na seguinte", TXT 04). Antes de congelar, exigir um critério pré-registrado de estabilidade (correlação entre as metades da calibração).

### I6. "Provai os espíritos" = validação cega

- **Quem converge:**
  - **Cristianismo:** "não creiais em todo espírito, mas provai" (1 Jo 4:1); regras de discernimento de Inácio.
  - **Kardec:** prova pelo **conteúdo imprevisto e verificável** (LM 143).
  - **Pesquisa psíquica:** Sidgwick e Myers; as cross-correspondences eram mensagens distribuídas entre médiuns que só faziam sentido juntas.
  - **Céticos:** Hyman pede o mesmo, informação desconhecida de todos os presentes.
  - **Física:** injeção cega do LIGO; teste de Wood nos raios N; o erro de programa de Weber que "fabricava" sinal.
  - **TCI:** só 13% de concordância sobre o conteúdo de "vozes" com *priming* (Nees & Phillips 2015).
  - `pensadores` P7 resume: "Kardec, Sidgwick, Myers e Hyman pedem a mesma coisa".
- **O que sugere de concreto:**
  - O decodificador é fixado antes; a mesma decodificação é aplicada a um **PRNG de controle**, e um avaliador cego compara.
  - Só conta resposta a pergunta cuja resposta é **desconhecida de todos na hora e verificável depois**.
  - **Exame de admissão do pipeline:** 1.000 arquivos nulos e 100 com efeito injetado às cegas por outra pessoa, antes de tocar dado real. Isso pega o bug do `analise_dados.py`, que fabrica Z de −5 a −40.
- **Limite:** nenhum. É método estabelecido, e protege o dono nos dois sentidos.

### I7. "Sinal fraco se recupera com repetição, pilotos e inversão de sinal"

- **Quem converge:**
  - **Telecom:** símbolos piloto conhecidos para estimar ganho e fase do canal.
  - **BCI P300:** o sistema repete os flashes e soma até ter evidência ("parada dinâmica").
  - **Parapsicologia aplicada:** Brier & Tyminski (1970) usaram alvos de resposta conhecida para saber se o sujeito estava acertando ou errando; Carpenter usou escalas de humor para prever a **direção** e **inverteu** os votos quando previa erro. Resultado do estudo 1 de 2010: 51,7% por voto, 92% por maioria (11 de 12, p = 0,004). O estudo 2 falhou na análise planejada (7 de 12, p = 0,56).
  - **Teoria da T.R.I.:** F e U variando de sessão para sessão são, em engenharia, um **canal de ganho variável e sinal desconhecido**. Somar sessões sem estimar o ganho pode cancelar sinal com sinal.
- **O que sugere de concreto:** intercalar **perguntas piloto** (bit sorteado por outro gerador, lacrado em hash, conhecido pelo sistema e desconhecido do operador) entre as perguntas reais. Os pilotos estimam o ε da sessão; a regra de ponderação (peso positivo, nulo ou negativo) é pré-registrada.
- **Limite:** a falha do estudo 2 de Carpenter mostra o risco exato: a regra escolhida depois funciona, a escolhida antes não. Só vale a regra fixada antes.

### I8. "O alvo é a experiência futura do operador": ARV, precognição e o 'imprevisto' de Kardec

- **Quem converge:**
  - **Stargate:** resposta livre rendeu muito mais que escolha forçada; a qualidade acompanhou a variação de entropia do alvo; **codificar binário diretamente via visão remota deu nulo** (SAIC Exp. 4).
  - **Ganzfeld:** alvos dinâmicos (vídeo) carregaram o efeito; os estáticos ficaram no acaso (Honorton 1990).
  - **DAT e sucessores:** toda psi seria precognição (Marwaha & May 2015).
  - **ARV aplicada** (busca nova, Psi Encyclopedia, "Psi for Financial Gain", e o resumo do artigo):
    - Smith, Laham & Moddel (*J. Scientific Exploration* 28(1):7-16, 2014): 10 visualizadores **sem experiência**, 7 previsões de alta ou baixa do Dow Jones, todas corretas (binomial p < 0,01). O 7º trade perdeu dinheiro por erro de horário. Sem replicação relatada.
    - Targ & Harary (1982): 9 de 9 previsões de prata corretas; **falhou no ano seguinte**, e Targ cita a pressão de até duas tentativas por semana.
    - Bierman & Rabeyron (2013): revisão de 17 estudos e relatos de ARV, taxa média de 65,5% **[via secundária]**.
  - **Kardec:** a prova está no "imprevisto das respostas".
- **O que sugere de concreto:** o REG decide a resposta por SPRT; a pergunta tem resposta definida **amanhã** por um sorteio externo; cada resposta possível é ligada a um vídeo curto, vívido e contrastante; o operador vê **só** o vídeo do resultado real. O hardware não muda; muda o software de feedback.
- **Limite:** é o formato que mais rendeu na área, mas os casos são pequenos e a falha de Targ no 2º ano repete o padrão de declínio (I10). A transferência de ARV para REG é **especulativa**.

### I9. "O efeito, se existe, não se comporta como força eletromagnética"

- **Quem converge:**
  - **Jung**, a partir dos dados de Rhine: o efeito não cai com a distância, então "não pode ser questão de causa e efeito" (sincronicidade).
  - **Stargate:** blindagem eletromagnética não inibiu e distância não importou (Utts, itens 6 e 7).
  - **PEAR:** sem dependência de distância; efeitos "fora do tempo" com escala parecida (TXT 04).
  - **Schmidt (1987):** efeito relatado em fitas pré-gravadas (54,6% de 832 blocos) e que sumia quando outra pessoa observava os dados antes (z = 3,1 contra −0,7).
  - **Bancel:** o REG de referência do PEAR já contava contra gabarito alternado (equivale a XOR), que apaga viés físico constante; o GCP usa máscaras incompatíveis entre aparelhos.
  - **Biologia quântica:** sem seletor de spin, spin não vira corrente; magnetorresistência do silício em 50 µT ~5 × 10⁻¹¹; 7,83 Hz não é ressonância de spin de nada num campo de 50 µT.
  - **Kardec:** os Espíritos "nunca atuam fora das leis da Natureza" (LE 525), e o projeto pode ler isso como "lei ainda não descrita", não como eletromagnetismo comum.
- **Mas atenção (dado do próprio PEAR):** fontes **totalmente determinísticas** deram **nulo** (z composto ≈ −0,67); só fontes com elemento físico aleatório deram efeito. A hipótese compatível com todos esses dados é: **"efeito em qualquer fonte com indeterminação física, mesmo depois do XOR, e independente de distância e blindagem"**.
- **O que sugere de concreto:**
  - Tirar a bobina de 7,83 Hz do desenho confirmatório, ou testá-la só como bifilar campo/sham/off **sem operador** primeiro.
  - A gaiola serve para **controlar artefato**, não para "proteger o sinal".
  - Ritmo (tambor, canto, batida de 4 a 7 Hz) vai no **fone do operador**, não no circuito.
  - O teste mais forte do mecanismo é barato: qual fluxo alimenta o feedback (bruto, XOR ou **hash**). Efeito no fluxo com hash só se explica por seleção ou por algo orientado ao objetivo.
- **Limite:** os padrões de Utts e Jung são de cognição anômala, não de REG. Para o REG, o dado é do PEAR.

### I10. "Não repita e não force": o declínio aparece em quatro línguas

- **Quem converge:**
  - **I Ching** (não repetir), **Kardec** (não se submetem a caprichos), **Buda** em DN 11 (exibir poderes não convence), **Yoga Sūtras** (os poderes são obstáculos) **[numeração não conferida]**.
  - **Lucadou** (Modelo da Informação Pragmática): psi seria correlação, não sinal; o "axioma da não transmissão" prevê declínio e deslocamento quando se tenta usar o efeito.
  - **PEAR:** declínio por posição serial (pico na 1ª série).
  - **ARV:** Targ & Harary, 9 de 9 e depois falha.
  - **Metaciência:** Langmuir (efeito perto do limite e que não cresce), fusão a frio (DOE 2004: o efeito não cresceu em uma década).
- **Duas leituras, e o dado atual não decide entre elas:** (a) o efeito é real e tem uma propriedade de "não transmissão"; (b) o efeito inicial era falso positivo e regride à média.
- **O que sugere de concreto:**
  - **Frequência de consulta limitada e fixada antes** (protege contra fadiga e contra parada opcional, sob as duas leituras).
  - **Teste "uso × exploração":** a mesma tarefa, sorteada como "exploratória" (resposta já conhecida pelo sistema) ou "de uso" (a resposta vai orientar uma decisão real e verificável). O axioma NT prevê ε menor no "uso".
  - **Termômetro de rigor:** tabela do tamanho de efeito por versão de hardware e protocolo, com a regra "se cair a cada melhoria de controle, tratamos como artefato" escrita antes.
  - **Critério de fracasso declarado antes.** É o que Sidgwick (1887) pedia e o que falta no doc 3 ("não falha se nada acontecer").
- **Limite:** sem o critério de fracasso, "o efeito foi para outro lugar" vira hipótese infalseável (Mapa, §4.1).

### I11. A lei de ação e reação moral já é mensurável, pela via do corpo e das relações

- **Quem converge:** karma (Budismo, Hinduísmo), "colher o que se planta", Espiritismo, e a psicologia social: **dar** apoio previu menor mortalidade (Brown et al. 2003), o estresse não previu mortalidade em quem ajudava (Poulin et al. 2013, **[números não reconferidos]**), gastar com os outros por sorteio aumentou a felicidade (Dunn et al. 2008).
- **Mas:** a versão "cósmica" (o bem volta sem nenhum canal humano) não tem evidência, e o STEP (1.802 pacientes) deu nulo para oração de estranhos sem o paciente saber.
- **O que sugere de concreto:** escrever a lei em **duas camadas**: (1) via mediada, estabelecida, com fontes; (2) via direta, hipótese que o REG testa. Autoexperimento barato: dias sorteados de ato pró-social × neutro, medindo humor e variabilidade cardíaca (efeito detectável em N pequeno) e, em seguida, o REG (que exige o N grande).
- **Limite:** cuidado com o "efeito carma" (Converse et al. 2012): fazer o bem **para** o REG dar certo é motivação, não prova.

### I12. "Corpo do operador: ponte e contaminante ao mesmo tempo"

- **Quem converge:** placebo e psiconeuroimunologia (a mente move o corpo por mediadores físicos identificados); ideomotor (Faraday: a mesa parou quando o indicador ficou visível); poliágua (o suor de Rousseau tinha o mesmo espectro); Delorme et al. 2013 (o gama dos médiuns pode ser músculo e olho); a ponte com o REG: um amplificador de avalanche reage a calor, capacitância e 60 Hz.
- **O que sugere de concreto:** desfecho primário **HI − LO** (o corpo está igualmente presente nos dois e se cancela); operador a 2-3 m ou em outro cômodo; sensor fisiológico num **segundo microcontrolador a bateria**, sem terra comum com o REG; braço "corpo presente sem intenção".
- **Limite:** nenhum. É engenharia estabelecida, e é a primeira coisa a fechar.

---

## 3. Como fazer o interfone: arquitetura em camadas

### 3.0 O orçamento do canal (conta própria, refeita em Python)

Resposta sim/não com 99% de acerto, decisão suave: N = (2,326 / 2ε)² bits.

| ε por bit | Bits por resposta | a 1 kbit/s (firmware atual) | a 50 kbit/s (1 fonte rápida) | a 400 kbit/s (8 fontes × 50 kbit/s) |
|---|---|---|---|---|
| 1 × 10⁻⁵ (ordem do consórcio PortREG) | 1,35 × 10¹⁰ | ~157 dias | ~75 h | ~9,4 h |
| 1 × 10⁻⁴ (PEAR) | 1,35 × 10⁸ | ~38 h | ~45 min | ~5,6 min |
| 1 × 10⁻³ (operador 10× melhor) | 1,35 × 10⁶ | ~23 min | ~27 s | ~3 s |

- As colunas de 50 e 400 kbit/s **só valem se o efeito for por bit**. A taxa real de bits independentes do BC547 é **[a medir no E0]**: o REG do PEAR tinha ruído plano de 50 Hz a 20 kHz, o que dá dezenas de kbit/s.
- Se o efeito for por intenção ou por decisão, só a linha (o operador) muda o custo; a taxa não.
- **Leitura honesta:** com o PEAR e o hardware atual, o interfone realista é **uma pergunta sim/não por dia ou por semana**. Frases exigem as duas alavancas juntas.

### 3.1 Camada 0: instrumento que prova que funciona (antes de qualquer operador)

| Elemento | Escolha | Por que (quem já fez) |
|---|---|---|
| Calibração | Fase 0: ≥ 1 milhão de trials de 200 bits (~55 h a 1 kHz) sem ninguém; Dieharder e NIST STS no bruto e no XOR | PEAR e GCP; NIST SP 800-90B |
| Health tests | Contadores contínuos no firmware; bloco marcado inválido **antes** da análise | NIST SP 800-90B |
| Pipeline | Exame de admissão com injeção cega (1.000 nulos + 100 injetados) e teste automatizado no repositório | LIGO ("Big Dog"); erro de Weber |
| Suscetibilidade | Medir ΔP por µT, por °C e por mV (matriz G) com magnetômetro, termistor e monitor de tensão | Química de spin (Hore 2019; curvas de resposta) |

### 3.2 Camada 1: fonte de aleatoriedade

| Elemento | Escolha | Por que |
|---|---|---|
| Fonte primária | BC547 em avalanche → **comparador** (ex.: LM393 ou 74HC14) → GPIO lido por periférico rápido; taxa escolhida pela autocorrelação medida | Só a taxa permite testar "por bit"; o limite real é a banda do ruído (`sinal-fraco` R1) |
| Três fluxos gravados | (i) ADC bruto 12 bits; (ii) bit com limiar adaptativo (mediana móvel, não 2048 fixo); (iii) bit com XOR 1010…; e, derivado, (iv) fluxo com hash | Primário = XOR (compara com o PEAR); o bruto permite o teste multilimiar; o hash é o teste mais forte de mecanismo (Bancel) |
| Fontes múltiplas | 4 a 8 fontes de avalanche independentes, somadas | Ressonância estocástica supralimiar (Stocks 2000); se por bit, z cresce com √N |
| REG testemunha | Segundo REG idêntico, outro cômodo, mesmo relógio | Dois detectores do LIGO; separa intenção de causa comum |
| Fonte de controle | PRNG de semente comprometida, **num segundo microcontrolador** (não o RNG do ESP32 no mesmo ADC) | O RNG do ESP32 usa o mesmo ADC e não é independente (`fonte`, verificação) |
| Sentinelas | Temperatura junto ao BC547, tensão/corrente do trilho, magnetômetro 3 eixos, acelerômetro na placa, microfone de nível, flag de rádio | PEAR (monitores de tensão e térmicos); FieldREG (atabaque e vibração); poliágua |
| Alimentação | Bateria, aterramento em estrela; Wi-Fi desligado durante a coleta | Mapa §4.3 (bobina no trilho, batimento DAC × ADC, Wi-Fi na gaiola) |
| Bobina 7,83 Hz | Fora do confirmatório; se ficar, bifilar campo/sham/off, bateria separada, testada sem operador | Nenhum domínio apoia "sintonia"; ~250 µT de uma bobina simples é ~10⁸ vezes a Schumann natural |

### 3.3 Camada 2: operador e estado de consciência

| Elemento | Escolha | Por que |
|---|---|---|
| Quem opera | Triagem em duas fases; médiuns e praticantes de longa data entram na triagem com o mesmo critério de todos | BCI, Stargate, PEAR, tradições (I5) |
| Preparo | "Preceito" padronizado (sono, sem álcool 24 h, 10 min de prece ou meditação, checklist no app), em dias **sorteados** com e sem | Delfos, Umbanda, Nostradamus; vira variável, não superstição |
| Instrução | Sorteio dentro do operador: concentração × entrega receptiva × distração | I3 (com o contraponto do PEAR) |
| Vínculo | Sessões em dupla com vínculo × individual; registrar como o operador se relaciona com o aparelho | I4 |
| Ritmo | Batida de 4-7 Hz ou canto **no fone**, como fator sorteado | Tambor, *dhikr*, pontos cantados; tira o ritmo do circuito |
| Corpo | Sensor PPG (ex.: MAX30102) num 2º microcontrolador isolado; coerência a ~0,1 Hz como **covariável pré-registrada**, nunca filtro | BCI assíncrona; neurofeedback; Mapa §4.4 |
| Feedback | Contínuo e imediato da soma acumulada ou, no modo ARV, vídeo rico só do resultado; **nunca o Z ao vivo** | Neurofeedback (recompensa imediata); Stargate/Ganzfeld (alvo rico); estatística (parada opcional) |
| Diário | Previsão "sessão forte/fraca" registrada antes de abrir os dados | Meteoritos (anedota → dado); serve para testar se a sensação do operador é um sensor |

### 3.4 Camada 3: codificação do sinal com redundância

| Elemento | Escolha | Por que |
|---|---|---|
| Alvo | Bits de resposta lacrados por hash, desconhecidos do operador e do experimentador; ou resposta definida por evento futuro verificável | Kardec (imprevisto), Hyman, ARV |
| Codebook | Fixo, com hash, publicado antes (sim/não; ou 32 opções em código Hadamard) | Ifá (256 odus fixos); Shannon |
| Modulação | Cronograma pseudoaleatório secreto de blocos HI/LO (10-60 s), semente comprometida; BL intercalado como "OFF" | Lock-in, Dicke, SETI ON/OFF |
| Pilotos | 20-30% das perguntas são pilotos de resposta conhecida pelo sistema | Telecom; Brier & Tyminski; Carpenter |
| Entrelaçamento | Os chips de cada palavra espalhados por vários dias e sessões | Interleaving (dias ruins = rajada de erro) |
| Distribuição | Opcional: partes da mesma mensagem-alvo em REGs, locais ou operadores diferentes, que só fazem sentido juntas | Cross-correspondences de Myers |
| Frequência | Teto de sessões por semana e proibição de repetir pergunta | I Ching, Delfos, Kardec; posição serial do PEAR |

### 3.5 Camada 4: decodificação estatística

| Elemento | Escolha | Por que |
|---|---|---|
| Estatística primária | Correlação entre o código da intenção e a saída (soma suave), não a média por condição | Lock-in; decisão suave (a contagem de "trials acima" perde ~20% do z, conta própria com √(2/π)) |
| Parada | SPRT por pergunta com limites e teto fixados antes; saída "não sei" | Wald; P300; "forçar resposta num canal fraco é fabricar uma" |
| Ponderação | Peso de cada sessão pelo ε estimado nos pilotos, regra pré-registrada | Carpenter (estudo 1 funcionou; estudo 2 mostrou o risco da regra escolhida depois) |
| Por operador | Decodificador calibrado em 10 sessões, congelado com hash, testado em dados novos; critério de estabilidade antes | BCI (Card 2024; Willett 2023) |
| Fusão | Somar log-razões de verossimilhança de REGs independentes (e da fisiologia, se validada) | Próteses de fala com modelo de linguagem; só vale em pergunta de resposta verificável |
| Segundo desfecho | χ² de Z² de segmentos definidos antes (variância), contra reamostragem | FieldREG II; "anomalias estruturais" do PortREG |
| Padrões novos | Só valem se baterem mais de 95% de ≥ 1.000 conjuntos permutados ou simulados com o mesmo pipeline | Grote 2018 (a "oscilação" de Maier: p = 0,328) |

**Exemplo numérico do Modo Oráculo (conta própria, ε = 10⁻⁴):** 200 perguntas com blocos fixos de 10⁶ bits cada (~17 min a 1 kHz; ~56 h no total). A taxa de acerto esperada por pergunta é ~57,9%; o teste binomial das 200 respostas daria z ≈ 2,2, e a estatística suave do conjunto, z ≈ 2,8. Ou seja: **o total de bits é o que importa, não como se divide em perguntas**. Com blocos de 10⁵ bits, o acerto esperado cai para ~52,5% e as mesmas 200 perguntas dão z < 1.

### 3.6 Camada 5: controles

| Controle | O que pega | De onde vem |
|---|---|---|
| Sessões sem ninguém intercaladas, não anunciadas | Deriva do dia e do ambiente | PEAR, GCP |
| Sham por PRNG (≈ 1 em 4 sessões, sorteio selado) | Erro de análise, seleção, expectativa | Placebo/SAMSON; feedback sham do neurofeedback |
| Teste de Wood (fonte trocada às ocultas) | Efeito na leitura, não no aparelho | Raios N |
| REG testemunha + time slides (1.000 deslocamentos) | Causa ambiental comum; nulo empírico com os defeitos reais do hardware | LIGO |
| "Corpo presente sem intenção" | Ponte física do corpo | Poliágua; ideomotor |
| Análise cega (rótulos A/B, chave com terceiro) | Escolhas do analista | Física de partículas; Bierman 2016 (~60% do efeito do Ganzfeld explicável por práticas questionáveis) |
| Pré-registro (OSF) no formato do registro de hipóteses do GCP, com hash e OpenTimestamps | Parada opcional, comparações múltiplas | GCP; Transparent Psi |
| Revisão adversarial do protocolo (2 céticos + 2 simpatizantes, objeções arquivadas antes) | Desculpa *ad hoc* depois (sintoma 5 de Langmuir) | Benveniste/*Nature*; Transparent Psi |
| Critério de fracasso escrito | Leitura de ruído como sinal, e abandono depois de um nulo | Sidgwick 1887; Mapa §4.6 |

---

## 4. Experimentos curtos e baratos, em ordem

Regra geral, vinda de I1 e de `ideias-rejeitadas` R4: **Fase E (exploratória)** pode variar parâmetros e "pescar", mas nada é anunciado. **Fase C (confirmatória)** testa uma configuração escolhida na Fase E, com pré-registro e dados novos.

Os cinco arquivos desta pasta propõem cinco versões do teste "por bit ou por intenção" (verificação de `sinal-fraco-em-ruido.md`). Aqui elas viram **um único desenho** (X6).

| Ordem | Experimento | O que responde | Custo | Tempo estimado |
|---|---|---|---|---|
| **X0** | **Bancada sem ninguém** (48 h, depois 55 h): viés, autocorrelação, taxa máxima de bits independentes, Dieharder/NIST, curva de suscetibilidade (bobina em CC, temperatura, tensão) | O "zero" é zero? Quanto vale 1e-4 em µV e µT? Qual a taxa útil? | Sensores sentinela (R$ dezenas **[preços não confirmados]**) | 1-2 semanas de máquina |
| **X1** | **Exame de admissão do pipeline**: 1.000 arquivos nulos + 100 injetados às cegas; spike-in de ~10-20 µV por divisor resistivo; mostrar que o XOR apaga o spike-in físico | A análise acha o que existe e não acha o que não existe? | R$ 0 (software) + 2 resistores | dias |
| **X2** | **Ponte física**: operador sem intenção, "perto e respirando forte" × "longe e calmo"; bobina bifilar campo/sham/off sem operador; "lâmpada no lugar do corpo" | O corpo ou a bobina mexem no REG sozinhos? | Sensor de temperatura, PIR, fio, relé | 1-2 semanas |
| **X3** | **Piloto do Modo Oráculo** (Fase E): 20-50 perguntas lacradas + pilotos + diário + checklist de preparo | Treina o processo inteiro (hash, codebook, SPRT, cegamento). **Não é evidência** | R$ 0 | 2-4 semanas |
| **X4** | **Triagem de operadores** (Fase E): 20-30 pessoas, sessões curtas, critério de corte pré-registrado; incluir médiuns e meditadores de longa data | Há candidatos a "operador bom" para a Fase C? | Tempo | 1-2 meses |
| **X5** | **Fonte e fluxo** (fatorial, Fase E): qual fluxo alimenta o feedback (XOR do BC547, hash do BC547 ou PRNG no 2º microcontrolador), sorteado e cego | Efeito exige indeterminação física? Segue o feedback (orientado ao objetivo) ou a física? | 2º microcontrolador | depende de ε; ~10⁸ bits por célula para z ≈ 2 |
| **X6** | **Por bit, por tempo ou por decisão** (um desenho fatorial): taxa (1 kbit/s × máxima) × tamanho de trial (200 × 2.000 bits) × início (operador × máquina); mais o **multilimiar** de graça no bruto | O interfone pode ficar ~50× mais rápido com hardware? DAT ou força? δV na junção ou orientado a metas? | Comparador; botão | o mais caro: 10⁸ a 10⁹ bits por célula; dezenas de horas de operador |
| **X7** | **Estado do operador** (dentro de cada operador selecionado): concentração × entrega × distração; preceito × sem preceito; dupla com vínculo × individual; batida no fone × silêncio | Qual estado aumenta ε? | PPG (opcional) | carona nas sessões do X6 |
| **X8** | **Modo Oráculo / ARV confirmatório** (Fase C): ≥ 200 perguntas, respostas desconhecidas e verificáveis depois, blocos fixos de ~10⁶ bits ou SPRT, pilotos, vídeo rico só do resultado real; decodificador do operador congelado | O interfone transmite informação acima do acaso? Quantos bits por hora? | R$ 0 | ~56 h de coleta a 1 kHz com ε = 1e-4 (ou muito menos se X6 mostrar "por bit" e a taxa subir) |
| **X9** | **Uso × exploração** (embutido no X8 por sorteio) | O efeito some quando vai ser usado (axioma de Lucadou)? | R$ 0 | carona no X8 |
| **X10** | **Estado mediúnico e FieldREG** (com autorização da casa): médium alterna "sintonia", "escrita comum" e "imaginar uma comunicação" em blocos de 5 min; REG na gira ou sessão espírita com segmentos e classificação fixados **antes do evento**; 2º REG distante; acelerômetro e microfone | O estado mediúnico ou a "ressonância" de grupo mudam média ou variância? É som ou vibração? | Acelerômetro, microfone | algumas sessões; prior baixo (canalização deu p = 0,30 no FieldREG II) |
| **X11** | **Mensagem distribuída à Myers** (só depois de X8 positivo): uma mensagem-alvo sorteada dividida entre 2-3 REGs, operadores ou locais; só decodifica junta | Existe informação coerente que nenhum canal sozinho carrega? | 2º/3º kit | meses |

**Critério de fracasso para escrever antes (exemplo, a ajustar no pré-registro):** se, depois de X6 + X8 com o N calculado, o limite superior de 95% de ε ficar abaixo de 3 × 10⁻⁵ e o Modo Oráculo não passar de 50% + margem pré-fixada, **o interfone por REG nesta forma, com estes operadores, é declarado inviável**. Esse resultado é publicável e encerra uma pergunta de 50 anos com mais clareza do que a área conseguiu até hoje.

---

## 5. O que continua em aberto: onde o projeto pode contribuir

1. **De que tipo é o efeito.** Nenhum estudo moderno pré-registrado cruzou taxa × tamanho de trial × quem inicia × qual fluxo alimenta o feedback. O PEAR tem só uma pista fraca (~1,5σ a favor de "por bit"). O X5 + X6 responderia, com o mesmo hardware, às quatro teorias em disputa (força/T.R.I., DAT, orientado ao objetivo, artefato). **Contribuição mais valiosa possível**, e é a que define se o interfone é engenharia ou não.
2. **O teste do hash.** Pôr um fluxo com hash criptográfico como feedback e ver se o efeito o acompanha. Pelo que os arquivos levantaram, **não há precedente localizado**. É um teste limpo entre "física da fonte" e "seleção/objetivo".
3. **O teste multilimiar** (R7 de `sinal-fraco`): de graça, sem precedente localizado, e decisivo entre "δV na junção" e "orientado a metas".
4. **O axioma da não transmissão posto à prova.** A maior objeção ao interfone vem de dentro da parapsicologia (Lucadou), e quase ninguém a testou de frente. O X9 transforma a objeção em experimento.
5. **Modo Oráculo com REG físico, pilotos e pré-registro.** O precedente mais próximo (Barušs 2007) usou PRNG do WordPerfect, perguntas decididas no meio do estudo e médium presente. Uma versão limpa seria inédita para a TCI quantitativa.
6. **A convergência médium ↔ filtro frontal.** Peres (USP/Jefferson) e Freedman (Baycrest) apontam para a mesma vizinhança cerebral. Um médium experiente em transe × vigília diante de um REG, com EEG de consumo como checagem de manipulação, é um teste novo e barato. Prior baixo, mas pergunta original.
7. **FieldREG em contexto afro-brasileiro e espírita, com segmentos pré-registrados antes do evento.** Corrige a crítica de Bancel/FieldREG e leva o instrumento aonde as tradições dizem que a "corrente" acontece.
8. **F operacional.** Vínculo, experimentador, estado, LST e atividade frontal como candidatos a medida independente de F, definidos antes. É o que o Mapa (§4.1) diz faltar para `I = V × F` ser testável.
9. **Instrumento aberto brasileiro no padrão Transparent Psi.** Kit replicável, pipeline com injeção cega, dados publicados qualquer que seja o resultado.
10. **O que continua fora de alcance:** separar "consciência do outro lado" do "operador vivo". O melhor desenho disponível é a condição em que **nenhum humano informado** conhece o alvo (alvo sorteado e lacrado por máquina, revelado só depois), mais a condição de "convite". Mesmo um positivo ali não identifica o agente: poderia ser o experimentador no momento de ler o resultado (Schmidt; Bancel). Isso deve ser dito por escrito antes, para não ser lido depois como prova de comunicação.

---

## 6. Fontes

**Arquivos do projeto (versões verificadas em 11/12/2026):** `pesquisa/intersecoes/sinal-fraco-em-ruido.md`, `interfaces-cerebro-maquina.md`, `biologia-quantica-e-spin.md`, `protocolos-psi-ja-testados.md`, `mente-corpo-comprovado.md`, `ideias-rejeitadas-que-venceram.md`, `estados-de-consciencia-e-pratica.md`, `fonte-de-aleatoriedade-e-sensores.md`; `pesquisa/pensadores/00 - Pensadores x Perguntas do Projeto.md`; `pesquisa/pesquisa-tci.md`; `historico/diagnostico-2026-12/00 - Mapa do Projeto.md`; TXT 04 de `fontes/ciencia/local/pear/txts/` (Jahn et al. 1997, *J. Scientific Exploration* 11(3):345-367), via as verificações. Todas as referências primárias citadas acima estão nesses arquivos, com o grau de verificação de cada uma.

**Buscas novas desta síntese:**
- Smith, C. C., Laham, D. & Moddel, G. (2014). "Stock Market Prediction Using Associative Remote Viewing by Inexperienced Remote Viewers". *Journal of Scientific Exploration* 28(1):7-16. Registro: [DOAJ](https://doaj.org/article/7e4acb2e071942239883f8aa4c469a98); resumo: [colorado.edu](https://www.colorado.edu/faculty/moddel/sites/default/files/attached-files/smith_sse10_abstract.pdf).
- Psi Encyclopedia (SPR), ["Psi for Financial Gain"](https://psi-encyclopedia.spr.ac.uk/articles/psi-financial-gain/): Targ & Harary (1982, 9 de 9 e falha no ano seguinte), Bierman & Rabeyron (2013, 17 estudos, 65,5%), Kolodziejzyk (2012, 60% de 181 trades), Rose & Blackmore (2002, nulo). Números **via secundária**.
- Leibniz e Bouvet: [historyofinformation.com](https://www.historyofinformation.com/detail.php?entryid=454) (carta de 04/11/1701; recebida em 01/04/1703; *Explication de l'Arithmétique Binaire*); [Cambridge, *Science in Context*](https://www.cambridge.org/core/journals/science-in-context/article/abs/is-the-fuxi-liushisi-gua-fangwei-diagram-attributed-to-shao-yong-binary-clarifying-a-consequence-of-its-analogy-with-the-binary-arithmetic-of-leibniz/9BA1DB9CFF13D5BEADCAF8FF954108AC) (correspondência "puramente formal"). A datação antiga do I Ching ficou **[não confirmada]**.

**Contas próprias (Python):** tabela 3.0 (N = (2,326/2ε)²); exemplo do Modo Oráculo em 3.5 (z = 2ε√n por bloco; acerto Φ(z); 200 perguntas); perda da decisão dura √(2/π) ≈ 0,80 no z.
