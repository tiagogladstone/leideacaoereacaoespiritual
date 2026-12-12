# Interseção: protocolos psi já testados em larga escala

> **Pergunta deste documento:** o que 50 anos de protocolos psi grandes (Stargate/SRI/SAIC, Ganzfeld, pressentimento, Global Consciousness Project, PEAR) aprenderam sobre **como obter o efeito**, e o que disso dá para transferir para o REG caseiro (BC547 + ESP32) e para o "interfone com o outro lado".
>
> **Data:** 11/12/2026. **Método:** leitura de fontes primárias quando acessíveis (relatório de Utts 1995 em PDF, artigo de Spottiswoode 1997 em PDF, artigos de acesso aberto em Frontiers e PLOS ONE, página de resultados do GCP, página de publicações do Laboratories for Fundamental Research) e de verbetes da Wikipedia para dados bibliográficos. O orçamento de buscas na web da sessão acabou no início do trabalho. Por isso alguns números vêm de memória e estão marcados **[não confirmado]**. Nada aqui foi inventado: o que não pude conferir está marcado.
>
> **Graus de confiança usados:**
> - **estabelecido**: fato documentado sem disputa (ex.: "o relatório X diz Y", "pré-registro reduz falso positivo").
> - **controverso**: resultado publicado e replicado em parte, mas contestado na literatura.
> - **especulativo**: hipótese, extrapolação ou analogia minha.

---

## Sumário

1. [O que esse domínio já resolveu](#1-o-que-esse-domínio-já-resolveu)
2. [Respostas transferíveis](#2-respostas-transferíveis)
3. [Ideias de experimento novas](#3-ideias-de-experimento-novas)
4. [Referências essenciais](#4-referências-essenciais)

---

## 1. O que esse domínio já resolveu

### 1.1 Stargate (SRI 1972-1989, SAIC 1989-1995) e a avaliação de 1995

- O programa de visão remota do governo dos EUA começou no SRI em 1972 (Puthoff, Targ) e passou para a SAIC sob Edwin May, que o dirigiu de 1985 a 1995. Foi encerrado e desclassificado em 1995, depois da avaliação do American Institutes for Research (Mumford, Rose & Goslin, *An Evaluation of Remote Viewing: Research and Applications*, AIR, 29/09/1995). Fonte: Wikipedia, "Stargate Project (U.S. Army unit)".
- A avaliação teve dois pareceres opostos sobre os **mesmos dados**:
  - **Jessica Utts** (estatística, UC Davis), *An Assessment of the Evidence for Psychic Functioning* (1995; versão em *Journal of Scientific Exploration* 10(1), 1996). Concluiu que o funcionamento psíquico estava "well established". O tamanho de efeito ficou entre pequeno e médio (Cohen).
  - **Ray Hyman**: as conclusões eram prematuras, faltava replicação independente e os relatos dos visualizadores eram "vagos, gerais".
  - O AIR concluiu que **nunca houve inteligência acionável**, e a CIA encerrou o programa.
- **O que o relatório de Utts lista como padrões aprendidos** (lido no PDF original, seção 3.3, itens 1 a 9):
  1. Resposta livre (descrever o alvo) funcionou **muito melhor** do que escolha forçada (escolher entre poucas opções).
  2. Seis indivíduos selecionados tiveram desempenho muito acima dos não selecionados, de forma consistente entre protocolos.
  3. Triagem em massa: cerca de **1% dos voluntários** acertava de forma consistente.
  4. Prática e técnicas de treino **não** melhoraram o desempenho de forma consistente: "é mais fácil encontrar do que treinar".
  5. Não está claro se o feedback é necessário, mas ele parece dar um "impulso psicológico".
  6. A distância não afeta a qualidade.
  7. A blindagem eletromagnética **não** inibe o desempenho.
  8. Há evidência forte de **precognição** (alvo sorteado depois da descrição).
  9. **"There is no evidence to support anomalous perturbation (psychokinesis)"**: não houve evidência de influência física sobre o ambiente.
- **Números do relatório.** Tamanho de efeito de novatos: 0,164 no SRI e 0,17 no Ganzfeld do PRL. Experientes: 0,385 no SRI e 0,35 no Ganzfeld. Escolha forçada no SRI: 0,052, contra 0,033 na meta-análise de Honorton & Ferrari (1989).
- **Experimentos da SAIC com lição direta para este projeto** (Tabela 1 e seção 4.6 de Utts):
  - **Exp. 10 "Entropy II":** efeito de 0,550 ± 0,105 (p = 9,1×10⁻⁸). A qualidade da visão correlacionou com a **variação de entropia visual** do alvo (May, Spottiswoode & James, *J. Parapsychology* 58:384-401, 1994; May, Spottiswoode & Faith, *JSE* 14(1):53-72, 2000).
  - **Exp. 4 "AC with binary coding":** **-0,067 ± 0,158 (p = 0,66, nulo)**. Tentar codificar a informação em binário **não** funcionou.
  - **Exp. 2 "Enhanced binary computer guessing":** um sujeito passou de 51,6% de acertos brutos para **76%** com uma técnica estatística de melhoria. Utts chama o método de "extremamente ineficiente".
  - **Hipótese da "largura de banda" do conjunto de alvos:** o conjunto não pode ser nem estreito demais nem amplo demais.

### 1.2 Ganzfeld (telepatia em privação sensorial leve)

- **Autoganzfeld** (Honorton et al., *J. Parapsychology* 54(2), 1990): 329 sessões, 32% de acertos para 25% esperados. Os alvos **estáticos** ficaram no acaso e a significância veio dos alvos **dinâmicos** (vídeo). Fonte: Wikipedia, "Ganzfeld experiment".
- **Milton & Wiseman** (*Psychological Bulletin* 125(4), 1999): 30 estudos, nenhum efeito (Stouffer Z = 0,70).
- **Storm, Tressoldi & Di Risio** (*Psychological Bulletin* 136(4):471-485, 2010): 29 estudos de 1997 a 2008, 1.498 sessões, 483 acertos (32,2%, p < 0,001). Participantes **selecionados** por traços favoráveis tiveram desempenho significativamente melhor que os não selecionados. Hyman (2010) contestou. Rouder, Morey & Province (*Psych. Bull.* 139(1), 2013) refizeram a análise com fator de Bayes e criticaram a omissão de falhas de replicação.
- **Bierman, Spottiswoode & Bijl** (*PLOS ONE* 11(5):e0153049, 2016): 78 estudos pós-1985, 3.494 sessões, 31% de acertos. **Práticas de pesquisa questionáveis (QRPs) explicam cerca de 60% do efeito.** Sobra um excesso de ~2% sobre o acaso, ainda significativo (p = 0,003). Este é o artigo mais útil da área: mostra quanto do efeito é fabricado pelo método e quanto sobrevive.
- **Traços propostos** como favoráveis (Bem & Honorton 1994, via Wikipedia): crença em psi, experiência psi prévia, meditação, criatividade, talento artístico e vínculo emocional com o emissor.

### 1.3 Teoria do Aumento de Decisão (DAT)

- **Referências:** May, Utts & Spottiswoode, "Decision Augmentation Theory: Toward a Model of Anomalous Mental Phenomena", *J. Parapsychology* 59:195-220 (1995); May, Spottiswoode, Utts & James, "Applications of Decision Augmentation Theory", *J. Parapsychology* 59:221-250 (1995). Ambas confirmadas na lista de publicações do LFR (lfr.org/theory).
- **Ideia central** (resumida por Spottiswoode 1997, no PDF lido): os resultados de "micro-PK" com geradores aleatórios não viriam de uma força. Viriam de um **canal de informação precognitivo fraco**: a pessoa escolhe, sem saber, o **momento** de iniciar a coleta em que a sequência já vai sair favorável.
- **Previsão que distingue os modelos** [estrutura conhecida da literatura; números exatos dos testes não confirmados]:
  - Num modelo de força (cada bit levemente enviesado), o Z de uma tentativa cresce com √n, em que n é o número de bits.
  - No DAT, o Z por tentativa **não depende de n**, porque o que se seleciona é a tentativa inteira.
- **Disputa:** Dobyns (*JSE*, 1996, "Selection versus influence revisited") analisou os dados do PEAR e defendeu que eles favorecem a influência, não a seleção **[não confirmado: título e conclusão exatos]**. **Controverso.**
  - [acrescentado na verificação, no TXT 04 de `fontes/ciencia/local/pear/txts/`] Jahn et al. (1997) afirmam que a DAT, "que prevê que a natureza da fonte seria irrelevante", é **"claramente incompatível"** com o resultado do PEAR: as fontes determinísticas deram nulo e as físicas deram efeito. A análise detalhada está em Dobyns & Nelson (1997), "Empirical Evidence Regarding Decision Augmentation Theory", *Technical Report PEAR 97001* (citado no TXT 04; não lido).
  - Na Tabela 2 do mesmo artigo, trials de 2.000 bits deram efeito por bit parecido com o de trials de 200 bits (15,1 ± 5,6 contra 20,8 ± 5,5 × 10⁻⁵). Isso pende **fracamente** (~1,5σ) contra a previsão da DAT de que o Z por trial seria constante.
- A evolução do grupo de May levou à tese de que **toda psi seria precognição** (Marwaha & May, "Rethinking Extrasensory Perception: Toward a Multiphasic Model of Precognition", *SAGE Open*, 2015, doi:10.1177/2158244015576056).

### 1.4 Pressentimento (respostas fisiológicas antes do estímulo)

- **Mossbridge, Tressoldi & Utts**, "Predictive physiological anticipation preceding seemingly unpredictable stimuli: a meta-analysis", *Frontiers in Psychology* 3:390 (2012):
  - 26 relatos de 7 laboratórios (1978-2010);
  - efeito aleatório ES = 0,21 (IC 0,13-0,29; z = 5,3);
  - estudos de maior qualidade tiveram efeito maior (0,24 contra 0,19);
  - o número de tentativas por participante não influiu;
  - os próprios autores dizem que a causa é desconhecida e pedem replicações independentes.
- Medida típica: condutância da pele (eletrodermal), 20 dos 26 estudos.

### 1.5 Global Consciousness Project (GCP)

- **Rede:** REGs ("Princeton Eggs") em cerca de 70 locais. Cada um registra uma tentativa (soma de 200 bits) por segundo (Wikipedia, "Global Consciousness Project").
- **Resultado formal** (global-mind.org/results.html): **500 eventos** pré-especificados, de ago/1998 a dez/2015, com **Z cumulativo de Stouffer = 7,31** (p ≈ 1,3×10⁻¹³). Isso dá cerca de 0,33 desvio-padrão por evento. Os eventos e parâmetros eram inscritos num **registro formal de hipóteses antes da análise**.
- **Críticas:**
  - May & Spottiswoode mostraram que o resultado do 11/09/2001 dependia da janela escolhida.
  - Scargle (*JSE*, 2002) exigiu concordância entre análises bayesiana e clássica.
- **Peter Bancel** (*Explore* 13(2):94-101, 2017, doi:10.1016/j.explore.2016.12.003), ex-analista do próprio GCP, concluiu que os dados **não sustentam uma "consciência global"** e são **compatíveis com "goal-oriented psi"**: o efeito segue o objetivo de quem escolhe os eventos (experimentador), não o evento mundial. Esse é o resultado mais importante deste domínio para o projeto.

### 1.6 Micro-PK com REG em larga escala depois do PEAR

- **Bösch, Steinkamp & Boller** (*Psych. Bull.*, 2006): efeito minúsculo e heterogêneo, compatível com viés de publicação (já citado no Mapa do Projeto, seção 4.2).
- **Maier, Dechamps & Pflitsch** (*Frontiers in Psychology* 9:379, 2018):
  - 12.571 participantes online, gerador quântico Quantis, 100 tentativas cada, desenho bayesiano sequencial;
  - BF01 = 10,07 **a favor do nulo** (média de 50,02%);
  - observação curiosa, que os autores declaram post hoc e "admitidamente especulativa": o Z cumulativo **oscilou**, cruzando 1,96 e voltando a zero, com frequência maior que nos dados simulados;
  - citam o Modelo de Informação Pragmática (MPI) de von Lucadou para explicar o declínio.
- **Transparent Psi Project** (Kekecs et al., *Royal Society Open Science*, 2023): replicação gigante, pré-registrada, com proponentes no desenho, de um experimento de precognição de Bem. **Não encontrou evidência de precognição.** Números: 2.115 participantes válidos, 37.836 tentativas, 49,89% de acerto (Bem relatou 53,07%), 10 laboratórios em 9 países, painel de consenso de 29 especialistas (15 favoráveis à interpretação psi, inclusive Bem, e 14 céticos) [corrigido na verificação: 49,89% conferido no resumo indexado; os demais números vêm de French, *The Skeptic*, mar/2023]. Em 2023 saiu uma **correção** (doi:10.1098/rsos.231080) sobre desvios de protocolo achados numa nova auditoria [não lida; conferir se muda os números].

### 1.7 Efeito experimentador e efeito declínio

- **Declínio:** descrito por J. B. Rhine nos anos 1930. As explicações convencionais são falso positivo inicial, regressão à média, estudos subdimensionados, viés de publicação e efeito experimentador (Wikipedia, "Decline effect").
- **Modelo de Informação Pragmática (MPI)** de von Lucadou (Lucadou, Römer & Walach, *Journal of Consciousness Studies* 14(4):50-74, 2007, via de.wikipedia):
  - psi seria uma **correlação não local** num sistema psicofísico fechado, **não um sinal**;
  - **axioma NT (non-transmission):** essas correlações **não podem ser usadas para transmitir sinal** nem para exercer influência controlável;
  - previsões: declínio, "reciprocidade" (quanto mais forte a manifestação, pior a reprodutibilidade) e **deslocamento** (o efeito some onde se procura e aparece em outra variável).
- **Wiseman & Schlitz:** o cético Wiseman e a proponente Schlitz fizeram o mesmo experimento de "olhar à distância", no mesmo lugar e com o mesmo protocolo. Schlitz obteve efeito e Wiseman não. Referências: *J. Parapsychology* 61, 1997, e a colaboração de 2006 no *British Journal of Psychology* com Watt e Radin, cuja 3ª rodada não replicou a diferença **[não confirmado: volumes e páginas]**.

### 1.8 Tempo sideral local (LST)

- **Spottiswoode**, "Apparent association between effect size in free response anomalous cognition experiments and local sidereal time", *Journal of Scientific Exploration* 11(2), 1997 (PDF lido):
  - **base original:** 1.468 tentativas de 21 estudos, efeito médio de 0,148;
  - **na janela de ±1 h em torno de 13,47 h de LST:** efeito de 0,507 (n = 83), **3,4 vezes maior** (p = 0,001);
  - **base independente de validação:** 1.015 tentativas, aumento de **4,5 vezes** (p = 0,05).
- **Ressalvas:** o efeito vale para **cognição anômala (resposta livre)**, não para REG. A janela tem poucos dados (83 tentativas). Replicações posteriores independentes **[não confirmado]**.

### 1.9 Síntese do estado da arte

| Achado | Robustez | Fonte |
|---|---|---|
| Cognição anômala de resposta livre (visão remota, Ganzfeld) dá efeito pequeno a médio em laboratórios favoráveis | **controverso** (meta-análises positivas, cerca de 60% atribuível a QRPs, replicações céticas nulas) | Utts 1995; Storm 2010; Bierman 2016; Milton & Wiseman 1999 |
| Micro-PK (desvio da média de REG) é minúsculo, heterogêneo e falha em grandes replicações modernas | **estabelecido** que as grandes replicações recentes deram nulo | Bösch 2006; Maier 2018; PortREG 2000 |
| O programa que mais investiu (Stargate) **não achou evidência de PK** e reinterpretou o REG como informação (DAT) | **estabelecido** (o que o relatório diz); a interpretação DAT é **controversa** | Utts 1995; May et al. 1995 |
| Pessoas selecionadas ou experientes rendem cerca de 2 vezes mais | **controverso** | Utts 1995; Storm 2010 |
| Distância, blindagem EM e emissor não importam | **controverso** (padrão interno dos laboratórios favoráveis) | Utts 1995 |
| O efeito segue o objetivo de quem desenha o experimento | **especulativo/controverso** | Bancel 2017; Wiseman & Schlitz |
| Pré-registro, coleta automatizada e auditoria tendem a zerar efeitos | **estabelecido** como tendência empírica (Transparent Psi, Maier 2018); a causa (ausência real do fenômeno ou "deslocamento") é **controversa** | Kekecs 2023; Maier 2018 |

---

## 2. Respostas transferíveis

### R1. Tratar o REG como canal de **informação/seleção**, não de **força** (DAT)

- **(a) Lá:** o grupo SRI/SAIC, com o maior orçamento da história da área, não encontrou evidência de psicocinese (Utts, item 9). Explicou os resultados de REG de outros laboratórios como **seleção precognitiva do momento** de coletar (DAT). O efeito estaria em **quando** a tentativa começa, não em empurrar elétrons.
- **(b) Analogia:** a T.R.I. propõe "modulação local da estatística de elétrons". O DAT é um **modelo concorrente pronto**, com uma previsão quantitativa que a T.R.I. ainda não tem. Para o "interfone", a consequência é forte: se o mecanismo é precognitivo, o "sinal" vem do **momento futuro em que alguém toma conhecimento do resultado**, e não de uma voz empurrando o hardware agora.
- **(c) Como aplicar:**
  1. **Firmware:** registrar o instante exato do **gatilho humano** (botão) separado do fluxo contínuo. Hoje o desenho amostra continuamente a 1000 Hz e corta em blocos de 200 bits, o que **tira do operador a escolha do momento**, justamente a variável que o DAT diz importar.
  2. **Protocolo:** criar duas condições sorteadas: "operador dispara quando sente que é a hora" contra "máquina dispara em horário sorteado".
  3. **Análise:** pré-registrar o teste DAT contra força (Experimento E1 abaixo). É barato e decisivo: o hardware atual já serve.
  4. **Teoria:** reescrever a T.R.I. para prever **como o Z escala com n**. Sem isso ela não se distingue do DAT nem do acaso.
- **(d) Confiança:** **controverso**. O DAT foi contestado (Dobyns 1996 [não confirmado]). Mas o teste que ele propõe é limpo e útil qualquer que seja o resultado. [acrescentado na verificação: o PEAR declara a DAT incompatível com os próprios dados (fonte determinística nula; ver 1.3), e a Tabela 2 pende fracamente para "por bit". Por isso o DAT deve entrar como **hipótese rival a testar**, não como modelo de trabalho preferido. A recomendação de firmware (registrar o gatilho humano) continua válida.]

### R2. **Encontrar** operadores em vez de treinar: triagem em duas fases

- **(a) Lá:**
  - SRI: ~1% dos voluntários era consistentemente bom, e o treino não melhorava ninguém de forma consistente;
  - experientes tiveram efeito de 0,385, contra 0,164 dos novatos;
  - Ganzfeld: participantes selecionados superaram os não selecionados (Storm 2010);
  - no PEAR, só ~52% dos operadores foram na direção pretendida e poucos carregavam o efeito agregado (Mapa, seção 4.2) [corrigido na verificação, no TXT 04: 52% (z = 0,31) é o número do experimento de referência; no conjunto das fontes físicas foram 57,3% de 199 operadores (z = 2,06)].
- **(b) Analogia:** o projeto planeja poucos operadores (o dono, família, médiuns?). Se o efeito existe e é concentrado, a chance de achá-lo depende de **quem** opera.
- **(c) Como aplicar:**
  1. **Fase de triagem (exploratória):** muitas pessoas, sessões curtas (ex.: 20 tentativas HI/LO cada), critério de corte **pré-registrado** (ex.: top 10% por Z HI-LO).
  2. **Fase confirmatória:** **só** os selecionados, com dados **novos**, poder estatístico calculado e o mesmo critério. A seleção feita com os mesmos dados que se analisam cria falso positivo por regressão à média; separar as fases resolve isso.
  3. Registrar traços antes da sessão: meditação, experiência mediúnica, criatividade, crença (escala curta). Assim a triagem também testa os traços de Bem & Honorton.
  4. Médiuns ou pessoas de prática espiritual intensa são, pela lógica do projeto, **candidatos naturais** à triagem, com o mesmo critério de todos.
- **(d) Confiança:** a heterogeneidade entre pessoas é **controversa** mas recorrente em laboratórios diferentes. O desenho em duas fases é **estabelecido** como boa prática.

### R3. Para um "interfone", usar **redundância e correção de erro**, e calcular o custo antes

- **(a) Lá:**
  - o Exp. 2 da SAIC levou um sujeito de 51,6% para 76% de acerto com uma técnica estatística de melhoria. Utts a chamou de "extremamente ineficiente";
  - no mesmo programa, **codificar informação em binário via visão remota deu nulo** (Exp. 4);
  - a visão remota associativa (ARV), em que cada resposta possível é ligada a uma imagem rica, é a forma aplicada que surgiu dessa linha **[não confirmado: estudos específicos de ARV não foram verificados nesta sessão]**.
- **(b) Analogia:** um "interfone" é um canal de comunicação. Com um efeito de ~10⁻⁴ por bit (PEAR), **cada bit de resposta** precisa de muita redundância.
- **(c) Como aplicar (contas minhas, modelo de força simples, desvio ε = 1×10⁻⁴ por bit a 1000 bits/s):**

  | Confiabilidade de 1 resposta sim/não | Bits necessários | Tempo de coleta |
  |---|---|---|
  | 76% | ~12,5 milhões | ~3,5 h |
  | 90% | ~41 milhões | ~11 h |
  | 99% | ~135 milhões | ~38 h |

  - Por comparação, com 51,6% por tentativa, um voto de maioria simples precisaria de ~490 tentativas para chegar a 76%. Isso mostra por que Utts chamou o método de ineficiente.
  - **No firmware/análise:** implementar o **teste sequencial de razão de probabilidades (SPRT, Wald)** por pergunta, que para assim que atinge o limiar pré-fixado e gasta em média menos amostras que um N fixo.
  - **No protocolo:** perguntas cuja resposta é **verificável depois** e desconhecida de todos na hora (ex.: o resultado de um sorteio externo do dia seguinte). Isso transforma o "interfone" num teste de precognição ao estilo ARV, que é a forma em que a área obteve os melhores resultados.
  - **No hardware:** a taxa de bits passa a ser o recurso crítico. Vale avaliar um gerador mais rápido, com **desviesamento XOR obrigatório**. Atenção: sob o DAT, mais bits **não** ajudam; o que ajuda são mais decisões do operador (R1).
  - **Teoria:** o axioma NT de von Lucadou prevê que **qualquer uso como canal de sinal falhará ou se deslocará**. Essa é a objeção teórica mais direta ao "interfone" e deve ser declarada como hipótese rival.
- **(d) Confiança:** a aritmética é **estabelecida**. O ganho com redundância é **controverso**. A viabilidade de um canal útil é **especulativa** e tem contra si o histórico do Stargate (nenhuma inteligência acionável) e o MPI.

### R4. Alvo **rico, dinâmico e com contraste**, não "HI/LO" abstrato

- **(a) Lá:**
  - resposta livre muito melhor que escolha forçada (Utts, item 1);
  - alvos dinâmicos (vídeo) carregaram o efeito do autoganzfeld, e os estáticos ficaram no acaso (Honorton 1990);
  - a qualidade correlacionou com a **variação de entropia** do alvo (SAIC Exp. 1 e 10, ES 0,55);
  - o conjunto de alvos deve ter "largura de banda" moderada.
- **(b) Analogia:** apertar mentalmente "mais 1s" é o equivalente de **escolha forçada com alvo pobre**, o formato que menos rendeu na área.
- **(c) Como aplicar:**
  - associar cada resultado do REG a um **retorno sensorial rico e diferente**: o resultado "sim" abre um vídeo curto, vívido e emocionalmente forte; o "não", outro, igualmente forte e contrastante;
  - o operador **só vê o vídeo do resultado obtido**, o que é a lógica do ARV (o alvo é a futura experiência do operador);
  - manter um banco de pares de mídia de alta variação de entropia, com 20 a 100 itens, sorteados sem reposição;
  - no hardware, isso não muda nada: muda só o software de feedback (tela ou fone).
- **(d) Confiança:** **controverso** na cognição anômala. **Especulativo** a transferência para REG.

### R5. Blindar o experimento **contra o próprio dono** (efeito experimentador, QRPs e declínio)

- **(a) Lá:**
  - cerca de 60% do efeito do Ganzfeld é explicável por QRPs (Bierman 2016);
  - a "consciência global" do GCP parece seguir o objetivo do analista (Bancel 2017);
  - Wiseman e Schlitz obtiveram resultados diferentes com o mesmo protocolo;
  - grandes estudos automatizados e pré-registrados deram nulo (Maier 2018; Kekecs 2023);
  - o GCP manteve um registro formal de hipóteses **antes** da análise, o que deu credibilidade ao Z = 7,31.
- **(b) Analogia:** uma mesma pessoa é teórica, operadora, experimentadora e analista, e o projeto concentra muito investimento. Isso maximiza o efeito experimentador e o risco de QRP (Mapa, seções 4.4 e 4.6).
- **(c) Como aplicar:**
  1. **Pré-registro público** (OSF/AsPredicted), no formato do "Formal Hypothesis Registry" do GCP: cada sessão tem hipótese, janela, estatística e regra de parada inscritas **antes**, com hash e OpenTimestamps (infraestrutura que o projeto já tem).
  2. **Remover o Z ao vivo** do servidor durante as sessões confirmatórias.
  3. **Análise cega:** o script troca os rótulos HI/LO por A/B até o fim, e uma segunda pessoa guarda a chave.
  4. **Estatística de declínio pré-registrada:** inclinação do efeito por número de sessão. Se o MPI estiver certo, ela aparece; se for regressão à média, também. Os dois casos ficam documentados.
  5. **Teste do experimentador:** duas pessoas com expectativas diferentes (o dono e um cético) conduzem sessões sorteadas com o mesmo protocolo (ideia E9).
- **(d) Confiança:** a mitigação de QRPs é **estabelecida**. O "efeito experimentador psi" é **controverso**.

### R6. A gaiola de Faraday e a bobina Schumann **não** têm apoio nesse domínio

- **(a) Lá:** a blindagem EM não inibiu o desempenho e a distância não importou (Utts, itens 6 e 7). O efeito foi igual em ±150 h de defasagem entre sessão e alvo (Dunne et al. 1989, citado por Spottiswoode 1997).
- **(b) Analogia:** se o efeito existe e se comporta como nesses dados, ele **não é eletromagnético**. A gaiola serve para controlar artefato, não para "proteger o sinal". A bobina de 7,83 Hz não encontra nenhum suporte nesses protocolos e é a principal fonte de artefato elétrico do projeto (Mapa, seção 4.3).
- **(c) Como aplicar:**
  - manter a gaiola **só como controle de artefato**;
  - tirar a bobina do desenho confirmatório, ou testá-la como fator sorteado **sem operador** (só artefato) antes de qualquer sessão com operador;
  - aproveitar a independência de distância e tempo para **sessões remotas e defasadas** (o operador em casa, o REG no laboratório, os dados pré-gerados), o que também reduz artefato.
- **(d) Confiança:** **controverso** (são padrões de laboratórios favoráveis).

### R7. Prestar atenção a variáveis **físicas de contexto**, a começar pelo tempo sideral local

- **(a) Lá:** efeito 3,4 vezes maior perto de 13,47 h de LST, com validação a 4,5 vezes (p = 0,05), em cognição anômala (Spottiswoode 1997). É a única variável física "externa" com efeito grande relatado nesse domínio.
- **(b) Analogia:** a T.R.I. fala em "permeabilidade do meio" (F) sem medida independente. O LST é um candidato a **F mensurável, definido antes e fora do resultado**, exatamente o que o Mapa (seção 4.1) diz faltar.
- **(c) Como aplicar:**
  - registrar timestamp UTC confiável (NTP/GPS) e a longitude em cada tentativa;
  - pré-registrar "efeito em ±1 h de 13,5 h de LST maior que fora" como **hipótese secundária**, com correção para comparações múltiplas;
  - **horário local aproximado (UTC-3) em que 13,5 h de LST cai em São Paulo** (cálculo meu; deriva ~4 min por dia):

    | Mês (dia 15) | Horário local | Mês (dia 15) | Horário local |
    |---|---|---|---|
    | jan | ~06:00 | jul | ~18:00 |
    | fev | ~03:55 | ago | ~16:00 |
    | mar | ~02:05 | set | ~14:00 |
    | abr | ~00:00 | out | ~12:00 |
    | mai | ~22:05 | nov | ~09:55 |
    | jun | ~20:00 | dez | ~08:00 |

  - registrar também a atividade geomagnética do dia (índice Kp público), já que Spottiswoode publicou sobre esse tema **[não confirmado: referência exata]**.
- **(d) Confiança:** **especulativo** para REG. **Controverso** mesmo na cognição anômala (poucos dados na janela, replicação independente [não confirmado]).

### R8. Medir o **corpo** do operador, não só a intenção consciente

- **(a) Lá:** o pressentimento (condutância da pele antes de estímulos aleatórios) teve ES = 0,21 em 26 estudos, e os de melhor qualidade tiveram efeito maior (Mossbridge 2012).
- **(b) Analogia:** a T.R.I. revisada inclui "U" (fator inconsciente). Uma resposta fisiológica pré-estímulo é uma **medida operacional de U**, coisa que a teoria ainda não tem.
- **(c) Como aplicar:**
  - adicionar ao ESP32 um sensor de condutância da pele (GSR) ou de pulso, com custo baixo [preço não confirmado];
  - gravar o sinal nos segundos **antes** do REG decidir e da apresentação do feedback rico (R4);
  - a hipótese pré-registrada é que a fisiologia pré-feedback difere entre tentativas que terminarão em "sim" e em "não";
  - cuidado com o viés de expectativa (sequências de estímulos), que a meta-análise trata explicitamente.
- **(d) Confiança:** **controverso**.

### R9. Estado do operador: preparação estilo Ganzfeld como **fator sorteado**

- **(a) Lá:** o Ganzfeld (estado alterado leve) e a visão remota deram efeitos parecidos. Meditação aparece entre os traços favoráveis.
- **(b) Analogia:** o projeto já pensa em "coerência" e biofeedback. Mas liberar a coleta só em coerência **seleciona dados** (Mapa, seção 4.4).
- **(c) Como aplicar:** em vez de condicionar a coleta ao estado, **sortear** o preparo antes de cada sessão. A condição A é 15 min de relaxamento com ruído rosa no fone e luz vermelha suave; a condição B é uma tarefa neutra de 15 min. Assim se compara o efeito entre as duas, sem filtro.
- **(d) Confiança:** **controverso**.

---

## 3. Ideias de experimento novas

Todas usam o hardware já previsto (BC547 + ESP32 + SD) e, no máximo, um botão, um sensor GSR e uma tela ou celular. Cada uma deve ser pré-registrada com hash e OpenTimestamps.

| # | Experimento | Pergunta | Desenho mínimo | Por que é barato |
|---|---|---|---|---|
| **E1** | **DAT contra força** | O Z por tentativa cresce com √n (força) ou fica constante (seleção)? | Tamanho da tentativa sorteado a cada tentativa entre 20, 200 e 2.000 bits; mesma intenção HI. Comparar a inclinação de Z contra log n: força prevê 0,5, DAT prevê 0. [acrescentado na verificação: com ε ~1e-4, o Z esperado de uma tentativa isolada é minúsculo, 2ε√n ≈ 0,009 em 2.000 bits. A inclinação só fica estimável somando ~10⁸ a 10⁹ bits por tamanho. Dimensionar antes; o PEAR já fez isso, com resultado fraco a favor de força (ver 1.3).] | Só firmware |
| **E2** | **Gatilho humano contra gatilho da máquina** | O momento escolhido importa? | Botão: em metade das tentativas (sorteio) o operador dispara quando "sente"; na outra metade, o disparo ocorre num instante aleatório dentro da mesma janela. DAT prevê efeito só no gatilho humano. | 1 botão |
| **E3** | **Bits pré-gravados e selados** | Funciona em dados gerados antes? (teste de seleção e de "retro-PK") | Gerar 1 milhão de blocos com antecedência, publicar o hash e o carimbo de tempo. Na sessão, o operador escolhe o índice (via botão/tempo) e só então os bits são revelados. Comparar com bits ao vivo. | Usa a infraestrutura de SHA-256 que já existe |
| **E4** | **Oráculo ARV com REG** | O REG "responde" perguntas cuja resposta só existe no futuro? | Pergunta binária com resposta definida amanhã por um sorteio externo independente. Hoje o REG gera a "resposta" por SPRT. Amanhã o operador vê só o vídeo associado ao resultado real. Medir a taxa de acerto em 50 a 100 perguntas. | Software |
| **E5** | **Triagem e confirmação** | Existem operadores consistentemente bons? | Fase 1: 30+ pessoas × 20 tentativas. Fase 2: os 3 melhores × 500 tentativas novas, com o critério pré-registrado. | Só tempo |
| **E6** | **Dois REGs lado a lado** (estilo GCP e von Lucadou) | Aparece correlação **entre** geradores, em vez de desvio de média? | Dois circuitos BC547 independentes no mesmo ESP32 (dois ADCs). Medir a correlação entre as saídas nas sessões contra o baseline. Também serve de controle de artefato comum (alimentação, bobina). | Um segundo transistor e alguns resistores |
| **E7** | **Registro de tempo sideral** | O efeito se concentra perto de 13,5 h de LST? | Só registrar UTC e longitude em todas as sessões e analisar como hipótese secundária pré-registrada. | Grátis |
| **E8** | **Pressentimento + REG** | A fisiologia antecipa o resultado do REG? | Sensor GSR; 5 s de pré-registro antes de cada decisão; feedback rico depois. | Sensor barato |
| **E9** | **Dois experimentadores** | O resultado depende de quem conduz? | Sessões sorteadas entre o dono e um colaborador cético, com protocolo e operadores idênticos. | Um amigo |
| **E10** | **Feedback como fator** | Feedback imediato, adiado ou ausente muda o efeito? | Sorteio por sessão: feedback na hora, 24 h depois ou nunca. O DAT/precognição prevê que "nunca" zera o efeito; o PEAR (M5) sugere o contrário. | Software |

**Ordem sugerida, pelo custo e pelo poder de decisão:** E7 (grátis, já entra no firmware) → E1 e E2 (definem qual modelo vale, força ou seleção, antes de investir em bobina e gaiola) → E5 (encontrar operadores) → E4 e E10 (o "interfone" em forma testável) → E6 e E8.

**Critério de fracasso a declarar antes** (protege contra o efeito declínio e contra a leitura de ruído como sinal): se E1 + E2 + E5 somarem N tentativas pré-registradas (número a calcular pelo poder estatístico) sem efeito, o modelo de força da T.R.I. é considerado não suportado **neste hardware e com estes operadores**.

---

## 4. Referências essenciais

**Lidas na fonte nesta sessão:**

- Utts, J. (1995). *An Assessment of the Evidence for Psychic Functioning*. Relatório ao AIR/CIA. Versão em *Journal of Scientific Exploration* 10(1), 1996. PDF: https://ics.uci.edu/~jutts/air.pdf
- Spottiswoode, S. J. P. (1997). Apparent association between effect size in free response anomalous cognition experiments and local sidereal time. *Journal of Scientific Exploration* 11(2). PDF: http://www.jsasoc.com/docs/JSE-LST.pdf
- Mossbridge, J., Tressoldi, P., & Utts, J. (2012). Predictive physiological anticipation preceding seemingly unpredictable stimuli: a meta-analysis. *Frontiers in Psychology* 3:390. doi:10.3389/fpsyg.2012.00390
- Maier, M. A., Dechamps, M. C., & Pflitsch, M. (2018). Intentional observer effects on quantum randomness: a Bayesian analysis reveals evidence against micro-psychokinesis. *Frontiers in Psychology* 9:379. doi:10.3389/fpsyg.2018.00379
- Bierman, D. J., Spottiswoode, J. P., & Bijl, A. (2016). Testing for questionable research practices in a meta-analysis: an example from experimental parapsychology. *PLOS ONE* 11(5):e0153049.
- Global Consciousness Project, resultados formais (500 eventos, 1998-2015): https://global-mind.org/results.html

**Confirmadas por listagem bibliográfica (LFR ou Wikipedia), sem leitura do texto integral.** Autor, ano, periódico e volume foram conferidos. Os títulos que a listagem não trazia (Honorton 1990, Milton & Wiseman, Storm 2010, Rouder 2013, Bancel 2017, Lucadou 2007, Kekecs 2023) estão de memória: **[título não confirmado]**.

- May, E. C., Utts, J. M., & Spottiswoode, S. J. P. (1995). Decision Augmentation Theory: toward a model of anomalous mental phenomena. *Journal of Parapsychology* 59:195-220.
- May, E. C., Spottiswoode, S. J. P., Utts, J. M., & James, C. L. (1995). Applications of Decision Augmentation Theory. *Journal of Parapsychology* 59:221-250.
- May, E. C., Spottiswoode, S. J. P., & James, C. L. (1994). Shannon entropy: a possible intrinsic target property. *Journal of Parapsychology* 58:384-401.
- May, E. C., Spottiswoode, S. J. P., & Faith, L. V. (2000). The correlation of the gradient of Shannon entropy and anomalous cognition. *Journal of Scientific Exploration* 14(1):53-72.
- May, E. C., Marwaha, S. B., & Changati, V. (2011). Anomalous cognition: two protocols for data collection and analyses. *Journal of the Society for Psychical Research* 75.4(905):191-210.
- Marwaha, S. B., & May, E. C. (2015). Rethinking extrasensory perception: toward a multiphasic model of precognition. *SAGE Open*. doi:10.1177/2158244015576056
- Mumford, M. D., Rose, A. M., & Goslin, D. A. (1995). *An Evaluation of Remote Viewing: Research and Applications*. American Institutes for Research.
- Honorton, C., et al. (1990). Psi communication in the ganzfeld. *Journal of Parapsychology* 54(2).
- Milton, J., & Wiseman, R. (1999). Does psi exist? Lack of replication of an anomalous process of information transfer. *Psychological Bulletin* 125(4):387-391.
- Storm, L., Tressoldi, P. E., & Di Risio, L. (2010). Meta-analysis of free-response studies, 1992-2008: assessing the noise reduction model in parapsychology. *Psychological Bulletin* 136(4):471-485.
- Rouder, J. N., Morey, R. D., & Province, J. M. (2013). A Bayes factor meta-analysis of recent extrasensory perception experiments. *Psychological Bulletin* 139(1):241-247.
- Bancel, P. A. (2017). Searching for global consciousness: a 17-year exploration. *Explore* 13(2):94-101. doi:10.1016/j.explore.2016.12.003
- Lucadou, W. v., Römer, H., & Walach, H. (2007). Synchronistic phenomena as entanglement correlations in generalized quantum theory. *Journal of Consciousness Studies* 14(4):50-74.
- Cardeña, E. (2018). The experimental evidence for parapsychological phenomena: a review. *American Psychologist* 73(5):663-677.
- Kekecs, Z., et al. (2023). Raising the value of research studies in psychological science by increasing the credibility of research reports: the Transparent Psi Project. *Royal Society Open Science*. doi:10.1098/rsos.191375 [os números do resultado não foram confirmados]

**Citadas de memória, a conferir:**

- Honorton, C., & Ferrari, D. C. (1989). "Future telling": a meta-analysis of forced-choice precognition experiments. *Journal of Parapsychology* 53. (O efeito de 0,033 está confirmado via Utts; os moderadores "feedback por tentativa" e "sujeitos selecionados" estão **[não confirmado]**.)
- Dobyns, Y. H. (1996). Selection versus influence revisited. *Journal of Scientific Exploration* 10. **[não confirmado]**
- Wiseman, R., & Schlitz, M. (1997). Experimenter effects and the remote detection of staring. *Journal of Parapsychology* 61. Schlitz, M., Wiseman, R., Watt, C., & Radin, D. (2006). *British Journal of Psychology* 97. **[não confirmado: volumes e páginas]**
- Bösch, H., Steinkamp, F., & Boller, E. (2006). Examining psychokinesis. *Psychological Bulletin* 132(4). (Já citado no Mapa do Projeto.)

**Já presentes no projeto e relevantes para este domínio:** `docs/4-referencias/Artigos/00 - PEAR 12-Year Review` (posição serial, gênero, efeitos remotos e off-time), `06 - The PEAR Proposition` (bonded pairs, ~7 vezes, segundo o PEAR, sem replicação independente confirmada), `07 - Modular Model M5` (o feedback pode ser contraproducente, em tensão com Utts, item 5: bom candidato ao teste E10).

---

## Verificação (verificador adversarial, 11/12/2026)

**Confirmado**
- **Bierman, Spottiswoode & Bijl (2016)**, no artigo da *PLOS ONE*:
  - 78 experimentos e 3.494 tentativas, acerto de ~31%;
  - a Discussão diz que "QRPs are capable of explaining about 60% of the effect size";
  - o melhor ajuste deixa um acerto anômalo de 27% (2 pontos acima dos 25% do acaso), ainda significativo (p = 0,003).
- **GCP**, na página de resultados: 500 eventos (ago/1998 a dez/2015), Z de Stouffer = 7,310, p = 1,333 × 10⁻¹³, ~1/3 de desvio-padrão por evento.
- **Maier, Dechamps & Pflitsch (2018)**: 12.571 participantes, Quantis, 100 tentativas cada, BF01 = 10,07, média de 50,02%. Os autores dizem que a oscilação post hoc "não é considerada evidência".
- **Transparent Psi**: 49,89% contra 53,07% de Bem. Os demais números (2.115 participantes, 37.836 tentativas, 10 laboratórios, painel de 29) vêm de fonte secundária.
- **Aritmética do R3**: 76% de acerto pede ~1,25 × 10⁷ bits (~3,5 h a 1 kbit/s); 90% pede ~4,1 × 10⁷ (~11 h); 99% pede ~1,35 × 10⁸ (~38 h). Com 51,6% por tentativa, chegar a 76% exige ~490 tentativas.
- **Horários de LST em São Paulo**: refeitos para jan e dez; batem (~06:00 e ~08:00).

**Corrigido**
- **DAT**: acrescentei o contra-argumento do próprio PEAR (fonte determinística nula, DAT "claramente incompatível") e a Tabela 2 (pende fracamente para "por bit"). O R1 passou de modelo preferido a hipótese rival. Isso muda a prioridade recomendada: o E1 continua barato, mas não há motivo para esperar que confirme a DAT.
- **Transparent Psi**: os números saíram de "não confirmado" e foi acrescentada a correção de 2023.
- **"52% dos operadores" do PEAR**: ganhou contexto (57,3% de 199 no conjunto).
- **E1**: acrescentei o dimensionamento. A versão tentativa a tentativa não tem poder sem 10⁸ a 10⁹ bits por condição.

**Não verificado (cota esgotada ou acesso bloqueado)**
- Os números do relatório de Utts e de Spottiswoode (1997), que o autor diz ter lido no PDF.
- O autoganzfeld (329 sessões, 32%), Milton & Wiseman (Z = 0,70) e Storm 2010 (1.498 sessões, 483 acertos).
- Mossbridge 2012 (ES = 0,21, z = 5,3).
- Dobyns 1996: o título não foi localizado nem no Crossref nem na busca do JSE. Fica **[fonte não localizada]**. A referência sólida para o mesmo ponto é Dobyns & Nelson (1997), PEAR 97001, citada no TXT 04.

**Ponto adversarial**
- O R6 (gaiola e bobina "sem apoio") e o R7 (LST) se apoiam em padrões de **cognição anômala de resposta livre**, não de REG.
- Para o REG, o dado direto é o do PEAR: nenhuma dependência de distância e efeitos "fora do tempo" com escala parecida (TXT 04). Isso reforça o R6 pelo lado do REG.
- O LST continua sem nenhum dado em REG. Deve entrar só como covariável exploratória, como o arquivo já diz.
