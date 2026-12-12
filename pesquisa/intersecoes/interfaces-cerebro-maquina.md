# Interseção: interfaces cérebro-máquina, neurofeedback e biofeedback

> **Pergunta deste arquivo:** a intenção já controla aparelhos. Isso acontece todo dia em laboratórios de interface cérebro-máquina (BCI). O que esse campo aprendeu sobre operador, feedback, decodificação e calibração que serve para o "interfone" com REG?
>
> **Data:** 11/12/2026.
>
> **Nota de método:** cada citação abaixo foi conferida de uma de três formas:
> - busca na web;
> - metadados do DOI (Crossref ou Europe PMC);
> - leitura do texto (PDF da Freedman et al. em *Cortex*, artigo da Delorme et al. em *Frontiers* e os TXTs do PEAR em `fontes/ciencia/local/pear/txts/`).
>
> A cota de buscas da sessão acabou no meio do trabalho. Por isso, alguns detalhes ficaram marcados **[não confirmado]**. Nenhum número foi inventado.
>
> **Graus de confiança usados:**
> - **estabelecido:** consenso, replicado;
> - **controverso:** publicado, mas contestado ou não replicado de forma independente;
> - **especulativo:** hipótese nossa, nascida da interseção.

---

## 0. A diferença que não pode ser esquecida

Em uma BCI, a intenção **não move o aparelho diretamente**. A intenção muda a atividade elétrica do cérebro, sensores físicos medem essa atividade e um algoritmo traduz o que foi medido. O canal é conhecido e o sinal é grande (microvolts no EEG, disparos de neurônios no implante). O REG do projeto pede algo de outra natureza: a intenção alteraria um processo físico **fora do corpo**, por um mecanismo desconhecido e com um efeito, se existir, da ordem de 1 em 10.000 por bit. O próprio PEAR relata "an overall effect size on the order of a few parts in 10,000" (TXT 04 em `fontes/ciencia/local/pear/txts/`).

| | BCI / neurofeedback | REG do projeto |
|---|---|---|
| Existência do efeito | estabelecida | controversa (Bösch et al., 2006; PortREG, 2000) |
| Canal físico | conhecido (EEG, implante) | desconhecido |
| Relação sinal/ruído por tentativa | alta (decodificação em uma única tentativa é rotina) | ~1e-4 por bit (se existir) |
| Aprendizado do operador | demonstrado | relatado de forma anedótica ("assinaturas" do PEAR) |

Portanto, o que se transfere é **método**: como treinar, calibrar, decodificar, dar feedback e controlar placebo. Nada aqui prova que o REG responde à intenção. O que este arquivo oferece são ferramentas para descobrir isso, e para fazer funcionar **se** o efeito existir.

---

## 1. O que esse domínio já resolveu (estado da arte)

### 1.1 BCI invasiva (implantes): a intenção já "fala"

- **Escrita imaginada.** Um participante tetraplégico imaginava escrever à mão, e o implante decodificava as letras (Willett, Avansino, Hochberg, Henderson, Shenoy, *Nature* 593:249–254, 2021, doi:10.1038/s41586-021-03506-2).
- **Fala tentada a 62 palavras/min.** O participante tem ELA. A taxa de erro foi de 9,1% com 50 palavras e de 23,8% com 125.000 palavras (Willett et al., *Nature* 620:1031–1036, 2023). Os autores chamam o resultado de "prova de conceito".
- **Fala com avatar.** Grade ECoG, mediana de 78 palavras/min e 25% de erro (Metzger et al., *Nature* 620:1037–1046, 2023).
- **Calibração rápida.** No primeiro dia de uso (25 dias após a cirurgia), a precisão foi de 99,6% com vocabulário de 50 palavras. Com mais dados de treino, chegou a 97,5% sustentados por 8,4 meses, com conversa a cerca de 32 palavras/min (Card, Wairagkar, Iacobacci, Hou, Singer-Clark, Willett et al., *NEJM* 391:609–618, 2024, doi:10.1056/NEJMoa2314132).

**Lição de fundo:** o desempenho vem de três coisas juntas: (1) **muitos dados de calibração por usuário**, (2) **um decodificador estatístico treinado para aquela pessoa** e (3) **um modelo de linguagem** que corrige o canal ruidoso usando o contexto, ou seja, informação prévia sobre o que é provável.

### 1.2 BCI não invasiva (EEG): sinais fracos, muita repetição

- **Soletrador P300** (Farwell & Donchin, *Electroencephalogr. Clin. Neurophysiol.* 70:510–523, 1988, doi:10.1016/0013-4694(88)90149-6). Linhas e colunas de uma matriz de letras piscam. Quando pisca a linha ou coluna da letra desejada, o cérebro gera um potencial (P300). Como cada resposta isolada é fraca, **o sistema repete os flashes e soma as respostas** até ter evidência suficiente.
- **Imaginação motora para controle 2D de cursor** (Wolpaw & McFarland, *PNAS* 101:17849–17854, 2004, doi:10.1073/pnas.0403504101). Feito com treino de várias sessões: **operador e algoritmo se adaptam um ao outro**.
- **Revisão de referência** (Wolpaw, Birbaumer, McFarland, Pfurtscheller & Vaughan, *Clin. Neurophysiol.* 113:767–791, 2002). Formaliza a BCI como canal de comunicação e consolida a **taxa de transferência de informação (ITR)**, em bits por minuto, como métrica comum. A fórmula exata está nessa revisão. **[não confirmado]**: conferi a citação, mas não o trecho da fórmula. A fórmula usada na seção 2 é a capacidade de canal de Shannon, que é padrão.
- **Cadeira de rodas por EEG** com controle assíncrono e "controle compartilhado" (o robô completa a intenção). Galán, Nuttin, Lew, Ferrez, Vanacker, Philips, Millán et al., *Clin. Neurophysiol.* 119:2159–2169, 2008.

### 1.3 Problemas que o campo enfrentou e resolveu em parte

- **"Analfabetismo de BCI".** Algo entre 15% e 30% das pessoas não consegue controlar BCIs de imaginação motora. Vidaurre & Blankertz ("Towards a cure for BCI illiteracy", *Brain Topography* 23:194–198, doi:10.1007/s10548-009-0121-6) mostraram que **calibração adaptativa e co-adaptativa** deu controle a parte dos usuários que antes falhavam. Revisões posteriores falam de 10% a 50% (Sannelli et al., 2019, PMC6347432). **Variar muito de pessoa para pessoa é a regra, não a exceção.**
- **Potenciais de erro (ErrP).** Quando a máquina faz algo diferente do que a pessoa queria, o cérebro gera uma onda de "erro" detectável em uma única tentativa. No paradigma de BCI, essa onda tem picos por volta de 200, 250 e 320 ms. A precisão típica de detecção é de cerca de 80%. Em um estudo, desfazer as ações marcadas como erro reduziu o erro da imaginação motora de ~30% para menos de 9% (Ferrez & Millán, 2008). O sinal também serve para **re-treinar o decodificador sem rótulo externo**. Revisão: Chavarriaga, Sobolewski & Millán, "Errare machinale est", *Front. Neurosci.* 8:208, 2014.

### 1.4 Neurofeedback: aprender a modular o próprio cérebro

- **Revisão de base:** Sitaram et al., "Closed-loop brain training: the science of neurofeedback", *Nat. Rev. Neurosci.* 18:86–100, 2017.
- **Teoria de aprendizagem** (Sherlin, Arns, Lubar, Heinrich, Kerson, Strehl, *J. Neurotherapy* 15:292–304, 2011). O neurofeedback é condicionamento operante, e por isso valem as regras de recompensa imediata, de moldagem gradual (limiar adaptativo) e de especificidade. A latência ideal da recompensa (em ms) citada no artigo é **[não confirmado]**: o texto completo estava bloqueado.
- **Aprender sem estratégia.** No treino de ritmo sensório-motor (SMR), os 4 participantes que relataram **não usar nenhuma estratégia específica** melhoraram de forma linear ao longo de 10 sessões. Os que descreviam estratégias vívidas não melhoraram (Kober, Witte, Ninaus, Neuper & Wood, *Front. Hum. Neurosci.* 7:695, 2013). A amostra é pequena (n=4 no subgrupo). A interpretação dos autores é de **aprendizagem implícita**.
- **Placebo.** Thibault & Raz (*American Psychologist* 72:679–688, 2017) argumentam que boa parte dos benefícios clínicos do neurofeedback por EEG vem de efeitos placebo, e que só o **feedback simulado (sham)** separa uma coisa da outra.

### 1.5 Médiuns e meditadores no aparelho

- **Psicografia (SPECT).** Peres, Moreira-Almeida, Caixeta, Leão & Newberg, *PLoS ONE* 7:e49360, 2012. Participaram 10 médiuns brasileiros, 5 experientes e 5 menos experientes. Nos **experientes**, a psicografia, comparada à escrita normal, teve **menor** atividade em hipocampo esquerdo, **cingulado anterior esquerdo**, giro pré-central direito, giro temporal superior direito, cúlmen esquerdo e occipital inferior esquerdo. Mesmo assim, o texto psicografado teve **maior** complexidade. [corrigido na verificação, no resumo do artigo: o número mais citado, 16,8 contra 14,4 (p = 0,007), é da **amostra inteira** de 10 médiuns. Nos experientes, a diferença teve p = 0,041; nos menos experientes, p = 0,066. O cingulado anterior esquerdo é **uma de seis** áreas com menos atividade.] Nos menos experientes, o padrão foi o oposto (aumento). Os autores chamam o estudo de preliminar.
- **Mediunidade (EEG).** Delorme, Beischel, Michel, Boccuzzi, Radin & Mills, *Front. Psychol.* 4:834, 2013. Seis médiuns alternaram quatro estados (percepção, lembrança, fabricação e "comunicação"). Os estados diferiram dentro de cada médium, principalmente em gama alto (75–110 Hz). Só **um** médium teve correlação entre acerto e EEG (theta frontal menor com acerto maior, p<0,01). Os próprios autores admitem que **artefato muscular e ocular** pode explicar o gama, e o artigo tem inconsistências internas entre o resumo e as figuras.
- **Meditadores (EEG).** Oito praticantes budistas de longo prazo produziram gama de alta amplitude e sincronia de fase durante meditação de compaixão. A razão gama/lento já era maior em repouso e continuou maior depois da meditação (Lutz, Greischar, Rawlings, Ricard & Davidson, *PNAS* 101:16369–16373, 2004). A amostra é pequena e não se sabe se a diferença é causa ou consequência do treino.

### 1.6 A ponte que já existe: fisiologia + REG/psi

- **"Filtro frontal" (Freedman et al.), lido no PDF.**
  - *JSE* 17:651–668, 2003: pacientes com lesão frontal tentaram mover uma seta comandada por REG. O resultado foi nulo no geral, com uma exceção: um paciente com lesão frontal esquerda extensa (p=0,0015, replicado com p=0,0115).
  - *EXPLORE* 14:76–85, 2018: os dois pacientes "bons" tinham sobreposição de lesão na **região frontal média-medial esquerda (áreas de Brodmann 9, 10 e 32)**.
  - *Cortex* 172:222–233, doi:10.1016/j.cortex.2023.10.016: 108 voluntários saudáveis, com inibição por TMS repetitiva (theta burst) à esquerda, à direita ou sham. O REG era Psyleron, a 200 bits/s, em tentativas de 200 bits (o mesmo formato do PEAR e do projeto), com 500 tentativas por direção de intenção mais controles sem ninguém na sala. **A análise sem ponderação, que era a pré-especificada, deu nulo (p=0,31).** A significância apareceu só com uma **ponderação no tempo criada depois** (peso maior nas tentativas logo após a TMS). Os autores reconhecem que a ponderação foi post hoc. Hipótese deles: o cérebro **inibe** o psi, e reduzir o automonitoramento frontal o liberaria. [conferido na verificação, no texto do artigo: modelo sem ponderação "t = −1,02, p = 0,31, d = 0,11"; "this significant effect was found only after we applied a post hoc weighting procedure"; REG Psyleron a 200 bits por segundo; 36 participantes por grupo.] **Críticas publicadas na mesma revista** [acrescentado na verificação]: Pilacinski et al. (2024), "Questionable evidence for prefrontal cortex as an alleged psi inhibitor", *Cortex* 172:242–244; Pisoni et al. (2024), "Enhanced mind–matter interactions? A commentary on Freedman et al., 2024", *Cortex* 172:245–248; e Schwarzkopf, "Implausible paraneuroscience" [dados das críticas vindos de resultado de busca; textos não lidos].
- **Intenção a distância e atividade eletrodérmica.** Schmidt, Schneider, Utts & Walach, *Br. J. Psychol.* 95:235–247, 2004. Nos estudos de olhar à distância, d=0,13. Nos de intenção à distância (DMILS), segundo a *Psi Encyclopedia*, foram 36 estudos e d=0,11. Os próprios autores falam de "indícios" e de falta de replicação independente.
- **"Pressentimento" fisiológico.** Mossbridge, Tressoldi & Utts, *Front. Psychol.* 3:390, 2012: meta-análise de 26 relatos, ES=0,21 (IC 0,13–0,29). Trabalhos posteriores do mesmo grupo admitem que práticas de pesquisa questionáveis e artefatos fisiológicos podem imitar o efeito. **Controverso.**
- **Meta-análise de REG.** Bösch, Steinkamp & Boller, *Psychological Bulletin* 132:497–523, 2006: efeito minúsculo, muito heterogêneo, compatível com viés de publicação.

---

## 2. Respostas transferíveis

### R1. Calcule o "orçamento de informação" do interfone, como a BCI calcula a ITR

- **(a) O que foi feito lá.** A BCI mede o canal em bits por minuto (Wolpaw et al., 2002). Quando o sinal é fraco, como no P300, repete o estímulo e acumula evidência até decidir. Isso é a "parada dinâmica".
- **(b) Analogia.** O interfone é um canal binário com ruído enorme. A pergunta "quantos bits por hora o REG entrega?" responde se a ideia é viável.
- **(c) Como aplicar.** Conta feita aqui com a fórmula de Shannon, supondo o efeito do PEAR de 1e-4 por bit:
  - capacidade de ~2,9e-8 bit de informação por bit do REG;
  - a 1.000 bits/s (taxa do firmware atual), isso dá **1 bit de informação a cada ~9,6 horas**;
  - uma única resposta sim/não com 90% de acerto pede ~4,1×10⁷ bits do REG (**~11 h a 1 kHz**); com 99%, ~1,4×10⁸ bits (**~38 h**).

  Consequências práticas:
  1. **O "interfone" de frases é inviável nessa taxa, mesmo se o efeito for real.** A unidade realista é uma pergunta sim/não por dia ou por semana. Isso não é ceticismo: é aritmética.
  2. **A variável de hardware mais importante passa a ser a taxa de bits.** Se o efeito for **por bit**, um REG a 1 Mbit/s faria a resposta de 90% em ~41 s. Se o efeito for **por tentativa ou por tempo de intenção**, aumentar a taxa não ajuda. O PEAR testou taxas diferentes (TXT 01 e TXT 02 citam "different bit-sampling rates"), mas **não confirmei o resultado [não confirmado]**. Isso vira o experimento E1. [corrigido na verificação: o TXT 04 (Jahn et al. 1997) tem dados sobre **tamanho do trial**, não sobre taxa. Na Tabela 2, trials de 2.000 bits deram 15,1 ± 5,6 × 10⁻⁵ por bit, contra 20,8 ± 5,5 com 200 bits. Isso favorece "por bit" só de forma fraca, ~1,5σ (ver a seção Verificação de `sinal-fraco-em-ruido.md`). O texto diz que a taxa e o número de bits por trial "não alteram de forma consistente" a escala do efeito.]
  3. Na análise, use **teste sequencial pré-registrado** (SPRT, ou fator de Bayes com limiar de parada), como a parada dinâmica do P300, em vez de um N fixo. Em média, economiza dados.
- **(d) Confiança.** Matemática **estabelecida**. A aplicação depende de o efeito existir (**controverso**).

### R2. Calibração por usuário com decodificador congelado (separar treino de teste)

- **(a) O que foi feito lá.** Toda BCI de alto desempenho treina um decodificador **para aquela pessoa** (Card et al., 2024; Willett et al., 2023) e mede o desempenho em dados **novos**, que não entraram no treino.
- **(b) Analogia.** O PEAR descreveu "assinaturas" de operador: padrões de desvio próprios e consistentes ao longo de muitas séries, que alguns operadores mantinham até em outro aparelho e em pseudo-REG (TXT 01, *Margins of Reality*, e TXT 04 em `fontes/ciencia/local/pear/txts/`). Há operadores que só funcionam em uma direção e há os que vão no sentido inverso ("psi-missing"). Se isso é real, a média de todos os operadores **cancela o sinal**. É isso que o decodificador individual da BCI evita.
- **(c) Como aplicar.**
  1. Fase de **calibração** por operador (ex.: 10 sessões) para estimar a assinatura: direção (HI, LO ou invertida), magnitude e momento da sessão em que aparece.
  2. **Congelar** a regra de decodificação daquele operador, com hash e data registrada (o `gerar_prova.py` já tem essa função).
  3. Fase de **teste**, com dados novos, usando a regra congelada. Só o teste conta como evidência.

  Em software: um arquivo `operador_X_decoder.json` versionado antes do teste. No protocolo: "o operador Y é decodificado com sinal invertido" passa a ser legítimo **se** declarado antes.
- **(d) Confiança.** Em BCI, **estabelecido**. Assinaturas do PEAR, **controverso**. O método protege contra a principal crítica (escolher o padrão depois de ver os dados).

### R3. Triagem de operadores com dados novos (o "analfabetismo de BCI" do REG)

- **(a) O que foi feito lá.** O campo aceita que 15% a 30% (ou mais) não controlam BCI e faz triagem e treino adaptativo (Vidaurre & Blankertz).
- **(b) Analogia.** No PEAR, só cerca de 52% dos operadores foram na direção pretendida, e o efeito vinha de poucos (Mapa, §4.2). [corrigido na verificação, no TXT 04: os 52% (z = 0,31) são dos operadores do experimento de referência. Somando todos os experimentos com fonte física, foram 57,3% de 199 operadores (z = 2,06, p = 0,02). A Psi Encyclopedia fala em ~15% de operadores não selecionados com "sucesso", que é outro critério.] No *Cortex* de Freedman, as estimativas por participante variaram muito.
- **(c) Como aplicar.** Desenho em dois estágios, pré-registrado:
  1. Estágio 1: triagem de N pessoas com poucas sessões cada.
  2. Estágio 2: os 2 ou 3 melhores repetem com dados novos e com o critério de sucesso fixado antes.

  Os dados do estágio 1 **nunca** entram na análise confirmatória. Isso enfrenta de frente a heterogeneidade sem cair na armadilha de selecionar e depois testar nos mesmos dados.
- **(d) Confiança.** Método **estabelecido**. Que existam operadores "bons", **controverso**.

### R4. Feedback imediato e aprendizagem implícita ("deixar acontecer")

- **(a) O que foi feito lá.**
  - Neurofeedback segue o condicionamento operante: recompensa imediata e limiar que sobe aos poucos (Sherlin et al., 2011).
  - Quem aprendeu SMR de forma consistente foi quem **parou de usar estratégia explícita** (Kober et al., 2013).
  - Freedman propõe que o automonitoramento frontal **inibe** o efeito. No *Cortex*, a tarefa era uma seta que se movia com o REG.
  - O PEAR já tinha observado que alguns operadores ignoram o feedback e outros dependem dele (TXT 01).
- **(b) Analogia.** Mais força de vontade pode ser contraproducente. A T.R.I. diz "I = V × F", mas os dados de neurofeedback sugerem que **esforço consciente demais atrapalha**. Isso conversa com o fator U (inconsciente) que o doc 8 adicionou.
- **(c) Como aplicar.**
  - *Hardware/software:* feedback **contínuo e imediato** do REG (seta, tom ou luz que segue a soma acumulada, como no *Cortex*), com baixa latência. Mostrar o desvio acumulado da sessão, **nunca o Z ao vivo**: Z na tela vira critério informal de parada.
  - *Prática do operador:* instrução padronizada do tipo "deseje o resultado e solte", em vez de "force".
  - *Protocolo:* comparar "esforço" contra "deixar acontecer" como condição sorteada.
- **(d) Confiança.** Princípios de feedback, **estabelecidos** em neurofeedback. "Sem estratégia é melhor": evidência pequena, **controverso**. A transferência para o REG é **especulativa**.

### R5. Controle com feedback simulado (sham)

- **(a) O que foi feito lá.** O neurofeedback só separou efeito real de placebo com **feedback sham**: o participante vê um feedback que não vem do próprio cérebro, sem saber (Thibault & Raz, 2017). O *Cortex* usou **TMS sham** e controles sem ninguém na sala.
- **(b) Analogia.** Se o operador "aprende" a mexer o REG, é preciso mostrar que o aprendizado depende do REG ao vivo, e não da expectativa.
- **(c) Como aplicar.** Em uma fração sorteada das sessões (ex.: 1 em 4), o feedback na tela vem de uma sequência **gravada antes** ou de um PRNG, e o REG real é gravado em paralelo. O operador e quem conduz não sabem quais sessões são sham. O sorteio fica selado por hash. Isso permite testar:
  1. se o REG real desvia mesmo quando o operador vê outra coisa (o efeito segue a intenção ou o feedback?);
  2. se o "aprendizado" entre sessões existe só nas sessões reais.

  Também resolve parte do problema de "cegamento só no nome" (Mapa, §4.4).
- **(d) Confiança.** Método **estabelecido**.

### R6. O canal fisiológico como covariável ou "gatilho" **prospectivo**, nunca como filtro posterior

- **(a) O que foi feito lá.**
  - BCIs assíncronas detectam **quando** o usuário está em estado de comando antes de decodificar (Galán et al., 2008).
  - O neurofeedback define o estado-alvo antes do treino.
  - Os estudos DMILS usam a atividade eletrodérmica (GSR) como desfecho pré-definido (Schmidt et al., 2004).
- **(b) Analogia.** A ideia do projeto de só liberar a coleta em "coerência" (biofeedback) é boa como gatilho. Hoje, porém, ela **seleciona dados** (Mapa, §4.4). A BCI resolve isso porque o gatilho é decidido **antes** e sem olhar a saída do REG.
- **(c) Como aplicar.**
  - *Hardware:* sensor de pulso/HRV ou GSR no operador, lido por um **segundo microcontrolador** ou com isolamento galvânico. Sem terra comum com o REG e alimentado por bateria. O EEG do Delorme foi contaminado por músculo e olho, e o mesmo pode acontecer com o REG via acoplamento.
  - *Protocolo, opção A ("gatilho"):* a tentativa só começa quando o estado (ex.: coerência de HRV acima de um limiar fixado antes) é atingido. Isso é comparado a **tentativas acopladas** que começam em instantes sorteados com o mesmo número de bits.
  - *Protocolo, opção B ("covariável"):* grava-se tudo, e a análise pré-registrada é `desvio_REG ~ condição × estado_fisiológico`.
  - Todas as tentativas são guardadas e publicadas.
- **(d) Confiança.** Método **estabelecido**. Que o estado fisiológico module o REG, **especulativo**.

### R7. Estado cerebral como "amostra enriquecida", com a lição de Freedman sobre análise post hoc

- **(a) O que foi feito lá.** Freedman manipulou o cérebro (TMS) e não só o ambiente. O resultado é instrutivo nos dois sentidos:
  - Promissor: um estudo com bom poder, sham e o mesmo REG de 200 bits do PEAR.
  - Alerta: o desfecho pré-especificado deu nulo (p=0,31), e o "efeito" saiu de uma ponderação inventada depois.
- **(b) Analogia.** O projeto já pensa em "estados favoráveis" (ambiente acolhedor, bobina Schumann). A interseção traz uma alavanca mais direta, o **estado do operador**: transe, meditação, absorção, baixa autocrítica.
- **(c) Como aplicar.**
  - Testar práticas **não invasivas** que reduzem o automonitoramento: meditação, transe mediúnico, música repetitiva. Cada uma entra como **condição sorteada** contra uma condição neutra, no mesmo operador.
  - **Pré-registrar também o decaimento no tempo:** se o estado se perde ao longo da sessão, a ponderação temporal precisa estar no plano antes dos dados. Freedman não fez isso, e é exatamente aí que o resultado fica vulnerável.
  - Sessões curtas (5–10 min) logo após a indução.
- **(d) Confiança.** **Controverso** (um laboratório, resultado dependente de análise post hoc).

### R8. Convergência neuroanatômica médium ↔ "filtro frontal"

- **(a) O que foi feito lá.**
  - Peres et al. (2012): médiuns **experientes** em psicografia mostraram **menor** atividade no **cingulado anterior esquerdo** (entre outras áreas), com produção **mais** complexa.
  - Freedman et al. (2018; *Cortex*): as lesões dos dois pacientes com efeito em REG se sobrepunham na região frontal média-medial **esquerda**, áreas de Brodmann 9, 10 e **32**. A área 32 é o cingulado anterior dorsal/pré-genual.
- **(b) Analogia.** Duas linhas de pesquisa independentes, uma espírita (USP/Jefferson) e uma de neurologia (Baycrest/Toronto), apontam para a **mesma vizinhança cerebral, no lado esquerdo, com atividade reduzida**, associada a "algo de fora" passar. É exatamente o tipo de interseção que o dono procura.
- **(c) Como aplicar.**
  - Prever, **antes**, que médiuns experientes em transe produzem desvio maior no REG que eles mesmos fora do transe e que novatos.
  - Medir atividade frontal com EEG de consumo (theta/alpha frontal; ver E6) como **checagem de manipulação**: o transe aconteceu?
  - Na teoria, o "F" da T.R.I. (permeabilidade) ganha uma candidata a **medida independente**: menor atividade frontal-medial esquerda. Isso responde a uma lacuna do Mapa (§4.1: "V e F não têm medida independente").
- **(d) Confiança.** **Especulativo.** São dois estudos pequenos, com técnicas diferentes (SPECT e lesão/TMS), e a coincidência anatômica é aproximada. Mesmo assim, é a pista mais original desta interseção. [acrescentado na verificação: a sobreposição "BA 9, 10 e 32" foi conferida no texto do *Cortex*, mas vem de **dois pacientes**. O resultado com TMS dependeu de ponderação post hoc e recebeu duas críticas publicadas (ver 1.6). A convergência é uma hipótese para gerar teste, não um achado.]

### R9. Sinal de erro do operador (ErrP) para calibrar sem rótulo externo

- **(a) O que foi feito lá.** O cérebro marca automaticamente "isso não é o que eu queria" cerca de 200–350 ms depois de ver a ação da máquina. A BCI usa esse sinal para desfazer erros e re-treinar o decodificador (Chavarriaga et al., 2014).
- **(b) Analogia.** No interfone, o operador vê a "resposta" do REG. Se houver EEG, o ErrP indica quando a resposta foi percebida como errada.
- **(c) Como aplicar.** Na fase de calibração, com alvo conhecido (HI/LO), o ErrP do operador vira dado de treino sobre o próprio operador: quando ele "sente" que falhou. Uma hipótese testável e barata: **a ausência de ErrP antecede tentativas do REG que acertam?** Limite: em perguntas cuja resposta o operador desconhece, o ErrP mede a expectativa dele, não a verdade. Serve para calibração, não para o "oráculo".
- **(d) Confiança.** ErrP é **estabelecido**. O uso com REG é **especulativo**.

### R10. Fusão de canais fracos (modelo de linguagem / informação prévia)

- **(a) O que foi feito lá.** As próteses de fala combinam o decodificador neural com um **modelo de linguagem**, que corrige o canal ruidoso com probabilidades prévias (Willett et al., 2023; Card et al., 2024).
- **(b) Analogia.** Um interfone que quer palavras não pode depender só do REG. Precisa de um "dicionário" de respostas prováveis e de vários canais somando evidência: REG, mais fisiologia do operador, mais um segundo REG independente.
- **(c) Como aplicar.**
  - Restringir o vocabulário: sim/não, ou poucas opções, como os 50 termos do início de Card et al.
  - Combinar a evidência de **dois REGs fisicamente independentes** somando log-razões de verossimilhança. Se o efeito for real e independente em cada REG, o tempo por resposta cai pela metade. Se os dois REGs "concordarem" mais do que o acaso **sem** intenção, há acoplamento elétrico, e isso também é um teste de artefato.
  - **Cuidado:** usar informação prévia em pergunta aberta embute a expectativa do operador na resposta. Só vale para perguntas com resposta verificável depois.
- **(d) Confiança.** Fusão de evidência é **estabelecida** em estatística e BCI. A aplicação depende do efeito (**controverso**). O ganho com 2 REGs é **especulativo**.

---

## 3. Ideias de experimento novas (pequenas, baratas, testáveis)

| # | Experimento | Pergunta | Hardware extra | Por que importa |
|---|---|---|---|---|
| **E1** | **Taxa de bits** | O efeito é por bit ou por tempo de intenção? Mesmo operador, blocos sorteados em duas taxas: 1 kbit/s e a maior que o hardware conseguir (ex.: comparador e contagem de bordas em GPIO em vez de `analogRead`; **limite do ESP32 a verificar na bancada**). Desfecho pré-registrado: Z por minuto de intenção contra Z por bit. | Nenhum ou um comparador barato | Decide se o interfone pode ficar ~1.000× mais rápido (R1) |
| **E2** | **Feedback real / sem feedback / sham** | Três braços sorteados dentro do operador, sorteio selado por hash. | Nenhum | Separa efeito de expectativa (R4, R5) |
| **E3** | **Calibrar e congelar** | 10 sessões de calibração estimam a "assinatura". A regra é congelada (hash). 10 sessões novas testam a previsão. | Nenhum | Torna legítimo o uso das assinaturas do PEAR (R2) |
| **E4** | **Gatilho fisiológico prospectivo** | A tentativa começa quando a coerência de HRV passa do limiar, comparada a tentativas acopladas em instantes sorteados. | Sensor de pulso ou GSR barato em um 2º microcontrolador a bateria **[preço não confirmado]** | Conserta o "biofeedback que seleciona dados" (R6) |
| **E5** | **Transe contra vigília em médium** | Um médium experiente alterna blocos sorteados de transe e vigília, mais um novato como comparação. Teste de manipulação: EEG de consumo (theta/alpha frontal). | Faixa de EEG de consumo ou placa aberta de EEG **[modelo e preço não confirmados]** | Testa a convergência Peres ↔ Freedman (R7, R8) |
| **E6** | **"Deixar acontecer" contra "forçar"** | Mesmo operador, instrução sorteada por bloco. | Nenhum | Testa Kober e o filtro frontal no REG (R4) |
| **E7** | **Dois REGs independentes** | Dois REGs (fontes, alimentação e gaiolas separadas) gravados juntos, com e sem operador. Desfechos: (i) correlação entre os REGs sem operador (detecta artefato); (ii) ganho da soma de evidência com operador. | Segundo circuito BC547 | Controle de artefato e teste da fusão (R10) |
| **E8** | **ErrP / pressentimento como covariável** | Com EEG ou GSR, registrar os 2–3 s antes de cada resultado revelado. Pergunta pré-registrada: a fisiologia antes do resultado prevê se o REG acertou? | O mesmo de E4 ou E5 | Junta Mossbridge (controverso) com ErrP (estabelecido) (R9) |

**Regras comuns a todos:**
1. Pré-registro (OSF ou AsPredicted) com o desfecho primário **único** e a regra de parada.
2. Corrida de controle sem operador intercalada.
3. Publicar todos os dados.
4. Critério de fracasso declarado antes (Mapa, §4.1).
5. Começar por E1, E2 e E7, que não exigem compra nenhuma ou só um 2º circuito, e respondem às perguntas mais estruturais.

---

## 4. Referências essenciais

**BCI e neurofeedback (estabelecido):**
1. Farwell, L. A., & Donchin, E. (1988). Talking off the top of your head. *Electroencephalogr. Clin. Neurophysiol.*, 70, 510–523. doi:10.1016/0013-4694(88)90149-6
2. Wolpaw, J. R., Birbaumer, N., McFarland, D. J., Pfurtscheller, G., & Vaughan, T. M. (2002). Brain-computer interfaces for communication and control. *Clin. Neurophysiol.*, 113, 767–791. doi:10.1016/s1388-2457(02)00057-3
3. Wolpaw, J. R., & McFarland, D. J. (2004). Control of a two-dimensional movement signal by a noninvasive BCI in humans. *PNAS*, 101, 17849–17854. doi:10.1073/pnas.0403504101
4. Galán, F., et al. (2008). A brain-actuated wheelchair. *Clin. Neurophysiol.*, 119, 2159–2169. doi:10.1016/j.clinph.2008.06.001
5. Vidaurre, C., & Blankertz, B. (2010). Towards a cure for BCI illiteracy. *Brain Topography*, 23, 194–198. doi:10.1007/s10548-009-0121-6
6. Chavarriaga, R., Sobolewski, A., & Millán, J. d. R. (2014). Errare machinale est. *Front. Neurosci.*, 8, 208. doi:10.3389/fnins.2014.00208
7. Willett, F. R., et al. (2021). High-performance brain-to-text communication via handwriting. *Nature*, 593, 249–254. doi:10.1038/s41586-021-03506-2
8. Willett, F. R., et al. (2023). A high-performance speech neuroprosthesis. *Nature*, 620, 1031–1036. doi:10.1038/s41586-023-06377-x
9. Metzger, S. L., et al. (2023). A high-performance neuroprosthesis for speech decoding and avatar control. *Nature*, 620, 1037–1046.
10. Card, N. S., et al. (2024). An accurate and rapidly calibrating speech neuroprosthesis. *NEJM*, 391, 609–618. doi:10.1056/NEJMoa2314132
11. Sherlin, L. H., et al. (2011). Neurofeedback and basic learning theory. *J. Neurotherapy*, 15, 292–304. doi:10.1080/10874208.2011.623089
12. Sitaram, R., et al. (2017). Closed-loop brain training: the science of neurofeedback. *Nat. Rev. Neurosci.*, 18, 86–100. doi:10.1038/nrn.2016.164
13. Kober, S. E., Witte, M., Ninaus, M., Neuper, C., & Wood, G. (2013). Learning to modulate one's own brain activity. *Front. Hum. Neurosci.*, 7, 695. doi:10.3389/fnhum.2013.00695
14. Thibault, R. T., & Raz, A. (2017). The psychology of neurofeedback: Clinical intervention even if applied placebo. *Am. Psychol.*, 72, 679–688. doi:10.1037/amp0000118

**Estados contemplativos e mediúnicos (preliminar ou estabelecido com amostra pequena):**

15. Peres, J. F., Moreira-Almeida, A., Caixeta, L., Leão, F., & Newberg, A. (2012). Neuroimaging during trance state. *PLoS ONE*, 7(11), e49360. doi:10.1371/journal.pone.0049360
16. Delorme, A., Beischel, J., Michel, L., Boccuzzi, M., Radin, D., & Mills, P. J. (2013). Electrocortical activity associated with subjective communication with the deceased. *Front. Psychol.*, 4, 834. doi:10.3389/fpsyg.2013.00834
17. Lutz, A., Greischar, L. L., Rawlings, N. B., Ricard, M., & Davidson, R. J. (2004). Long-term meditators self-induce high-amplitude gamma synchrony. *PNAS*, 101, 16369–16373. doi:10.1073/pnas.0407401101

**Fisiologia + psi/REG (controverso):**

18. Freedman, M., Jeffers, S., Saeger, K., Binns, M., & Black, S. (2003). Effects of frontal lobe lesions on intentionality and random physical phenomena. *J. Sci. Explor.*, 17, 651–668.
19. Freedman, M., et al. (2018). Mind-matter interactions and the frontal lobes of the brain. *EXPLORE*, 14(1), 76–85.
20. Freedman, M., Binns, M. A., Meltzer, J. A., Hashimi, R., & Chen, R. Enhanced mind-matter interactions following rTMS induced frontal lobe inhibition. *Cortex*, 172, 222–233. doi:10.1016/j.cortex.2023.10.016
21. Schmidt, S., Schneider, R., Utts, J., & Walach, H. (2004). Distant intentionality and the feeling of being stared at. *Br. J. Psychol.*, 95, 235–247. doi:10.1348/000712604773952449
22. Mossbridge, J., Tressoldi, P., & Utts, J. (2012). Predictive physiological anticipation preceding seemingly unpredictable stimuli. *Front. Psychol.*, 3, 390. doi:10.3389/fpsyg.2012.00390
23. Bösch, H., Steinkamp, F., & Boller, E. (2006). Examining psychokinesis. *Psychological Bulletin*, 132, 497–523. doi:10.1037/0033-2909.132.4.497

**Dentro do projeto:** `fontes/ciencia/local/pear/txts/01 - Margins of Reality (Livro).txt` e `04 - Correlations of Random Binary Sequences (12-Year Review).txt` (assinaturas de operador, feedback, tamanho de efeito).

**Pendências de verificação [não confirmado]:**
- a fórmula exata da ITR em Wolpaw et al. (2002);
- a latência de recompensa recomendada em Sherlin et al. (2011);
- o resultado do PEAR sobre a dependência da taxa de bits (Ibison, 1998?);
- modelos e preços de sensores de EEG, HRV e GSR;
- a capacidade máxima de amostragem do ESP32 para o REG.

---

## Verificação (verificador adversarial, 11/12/2026)

**Confirmado**
- Freedman et al. (*Cortex* 172:222–233), no texto do artigo: n = 108 (36 por grupo), REG Psyleron com trials de 200 bits, 500 trials por intenção, análise sem ponderação nula (p = 0,31, d = 0,11) e ponderação post hoc admitida pelos autores. A sobreposição das lesões em BA 9, 10 e 32 também foi conferida.
- Delorme et al. (2013), no resumo: 6 médiuns, 3 de 4 avaliáveis acima do acaso (p < 0,03). A correlação EEG × acerto foi significativa em theta frontal só para um médium (p < 0,01). Os autores admitem que artefato de olho e de músculo pode dominar a diferença de gama.
- Kober et al. (2013), no resumo: 20 participantes; 4 do grupo SMR sem estratégia específica melhoraram de forma linear; quem usava estratégia não mudou. O "n = 4" está correto.
- As contas do R1: capacidade de 2,885 × 10⁻⁸ por bit dá 1 bit a cada ~9,6 h a 1 kbit/s; 90% de acerto pede ~4,1 × 10⁷ bits (~11 h); a 1 Mbit/s, ~41 s.

**Corrigido**
- Peres et al. (2012): o 16,8 contra 14,4 (p = 0,007) é da amostra inteira, não só dos experientes.
- O "52% dos operadores" do PEAR ganhou contexto: 57,3% de 199 operadores no conjunto das fontes físicas.
- A dependência da taxa de bits no PEAR saiu de "não confirmado" para "evidência fraca a favor de por bit, só via tamanho do trial".
- Foram acrescentadas as duas críticas publicadas ao artigo do *Cortex*, que pesam contra o R7 e o R8.

**Não verificado**
- Willett 2021/2023, Metzger 2023, Card 2024 (números de palavras por minuto e de erro), Ferrez & Millán 2008 (30% → 9%), a faixa de 15–30% de "analfabetismo de BCI", a fórmula da ITR e a latência de Sherlin (já estavam marcadas).
- Pela memória do verificador, os números de Willett 2023 e de Card 2024 batem com os resumos, mas isso não foi conferido em fonte nesta sessão.

**Ponto adversarial**
- O R2 ("congelar a assinatura do operador") e o R3 (triagem) são os mais úteis do arquivo. Mas o próprio PEAR diz que a estratégia que ajuda um operador "não serve a outro" e que, numa ocasião, "pode falhar na seguinte" (TXT 04, seção E).
- Se a assinatura for instável no tempo, a calibração de 10 sessões vai prever mal as 10 seguintes. O E3 precisa de um critério pré-registrado de estabilidade (por exemplo, a correlação entre as metades da calibração) **antes** de congelar a regra.
