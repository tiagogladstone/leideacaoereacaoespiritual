# Ideias rejeitadas que venceram (e as que não venceram): lições para fazer o REG funcionar

> Domínio: história da ciência, sociologia do conhecimento e metaciência.
> Pergunta: o que, concretamente, fez algumas ideias rejeitadas virarem ciência aceita, e o que derrubou as outras? O que isso ensina para o projeto do REG / T.R.I. **dar certo**?
> Data: 11/12/2026. As fontes estão em cada item e na seção 4. O que não consegui confirmar está marcado **[não confirmado]**.
> Limite desta pesquisa: a cota de buscas na web acabou no meio do trabalho. Os casos centrais foram conferidos em páginas de referência (Wikipedia com as fontes primárias que ela cita, APS News, transcrição de Langmuir em Princeton). Alguns detalhes ficaram sem segunda fonte e estão marcados.

---

## 0. Por que este domínio interessa ao projeto

O objetivo do projeto é **fazer funcionar**, não convencer céticos. Este domínio mostra uma coisa que vale para os dois objetivos: **os mesmos erros que impedem a comunidade de aceitar um efeito também impedem o próprio pesquisador de saber se o efeito existe.** Blondlot, Benveniste e Weber não enganaram só os outros: enganaram primeiro a si mesmos e gastaram anos otimizando ruído. As ideias vencedoras venceram porque, em algum momento, alguém montou uma situação em que **o efeito aparecia mesmo quando ninguém podia influenciar a leitura**. Para quem quer um "interfone" que funcione de verdade, esse é o critério de engenharia, não de retórica.

---

## 1. O que esse domínio já resolveu (estado da arte)

### 1.1 Os casos, resumidos

| Caso | Rejeitado por quê | O que virou o jogo | Fonte |
|---|---|---|---|
| **Meteoritos** | Pedras caindo do céu eram tidas como superstição; Chladni (1794) argumentou a origem extraterrestre a partir de relatos compilados | Em 26/04/1803 caíram mais de 3.000 fragmentos em L'Aigle (Normandia). A Academia Francesa mandou **Jean-Baptiste Biot** investigar. O relatório juntou **duas linhas independentes**: pedras físicas idênticas a outras quedas relatadas e **muitas testemunhas** independentes. É considerado o marco fundador da meteorítica | Wikipedia, "L'Aigle (meteorite)", e fontes ali citadas |
| **Deriva continental (Wegener)** | Apresentada em 06/01/1912 e no livro de 1915. Evidência boa (encaixe das costas, fósseis e rochas iguais nos dois lados do Atlântico), mas **sem mecanismo plausível** e com **velocidade errada**: Wegener estimou ~250 cm/ano; o valor aceito hoje é ~2,5 cm/ano | **Instrumento novo**: paleomagnetismo (anos 1950) e magnetômetros rebocados sobre o fundo do mar. **Vine e Matthews** (*Nature* 199:947-949, 1963) previram listras magnéticas **simétricas** em torno das dorsais, um padrão que só o espalhamento do fundo oceânico explicava. Confirmação por Pitman e Heirtzler (*Science* 154:1164, 1966). Detalhe: Lawrence Morley teve a mesma ideia e teve os artigos **rejeitados** pela *Nature* e pelo *JGR* em 1963 | Wikipedia, "Alfred Wegener" e "Vine–Matthews–Morley hypothesis"; Vine & Matthews 1963; Pitman & Heirtzler 1966 |
| **Semmelweis** | Na 1ª Clínica de Viena (médicos) a mortalidade por febre puerperal era ~10%; na 2ª (parteiras), <4%. Após a lavagem com cal clorada (maio/1847), a mortalidade mensal caiu de **18,3% (abril) para 2,2% (junho) e 1,2% (julho)**. Mesmo assim foi rejeitado: não tinha mecanismo, contrariava a teoria vigente, **demorou a publicar** (livro só em 1861) e brigou com todo mundo em cartas abertas | Só foi aceito **depois da morte dele (1865)**, quando Pasteur (teoria dos germes) e Lister (antissepsia) deram o mecanismo | Wikipedia, "Ignaz Semmelweis" |
| **H. pylori (Marshall e Warren)** | Úlcera era "estresse e ácido". O resumo de 1983 foi recusado e posto entre os 10% piores do congresso australiano de gastroenterologia | (1) **Um parâmetro de protocolo estava errado**: as culturas eram descartadas após 2 dias; uma placa esquecida no feriado de Páscoa de 1982 mostrou que a bactéria cresce devagar (os relatos variam entre 4, 5 e 6 dias). (2) **Autoexperimento** (Marshall bebeu a cultura em 1984; *Med J Aust* 1985). (3) **Aplicação prática**: antibiótico + bismuto **curava** a úlcera. Nobel 2005 | Wikipedia, "Barry Marshall"; LiveScience; UWA News |
| **Quasicristais (Shechtman)** | Simetria de ordem 5 era "proibida". Em 08/04/1982 ele viu o padrão; o chefe mandou "voltar a ler o livro-texto" e ele foi convidado a deixar o grupo. Linus Pauling se opôs até morrer (1994) | O **instrumento dava uma imagem inequívoca** (padrão de difração), publicada na *PRL* em 1984 (Shechtman, Blech, Gratias, Cahn). **Outros grupos produziram amostras** e por volta de 1987 já havia várias confirmações. Em 1992 a IUCr mudou a definição de cristal. Em 2009 achou-se **quasicristal natural** num meteorito (Bindi, Steinhardt, Yao, Lu, *Science* 324:1306). Nobel 2011 | Wikipedia, "Dan Shechtman" e "Quasicrystal" |
| **Ondas gravitacionais: Weber (perdeu) e LIGO (venceu)** | Joseph Weber anunciou detecção em 1969 com barras de alumínio. Garwin (IBM) construiu detector parecido e viu 1 pulso em 6 meses; o grupo de Heinz Billing (Max Planck, 1972) não viu nada. **David Douglass achou um erro no programa de análise de Weber** que fazia "sinal" surgir do ruído | LIGO (GW150914, 14/09/2015; *PRL* 116:061102, 2016): **dois detectores a ~3.000 km**, sinal com 7 ms de diferença (compatível com a velocidade da luz), significância ≥5,1σ, **forma de onda prevista pela teoria** e **injeções cegas** de sinais falsos que só 4 pessoas conheciam (o "Big Dog", 16/09/2010, foi um sinal falso injetado e só revelado depois da análise completa; o exercício expôs bugs no software). Evidência indireta prévia: pulsar binário de Hulse e Taylor (1974; Nobel 1993). Nobel 2017 | Wikipedia, "Joseph Weber" e "First observation of gravitational waves"; GWOSC; Fairhurst 2012; Abbott et al. 2016 |
| **Rádio transatlântico (Marconi)** | Em 12/12/1901 Marconi disse ter ouvido a letra "S" (três cliques) da Cornualha na Terra Nova. **Não houve confirmação independente**, o sinal se confundia com ruído atmosférico e **ele sabia de antemão o que esperar ouvir** (não era cego). Ainda hoje há ceticismo sobre essa recepção específica | O que venceu foi a **demonstração repetida e registrada em fita** (fev/1902, no navio SS *Philadelphia*: recepção registrada em fita a 1.550 milhas, mais forte à noite) e o **uso comercial**. A teoria (ionosfera, Kennelly-Heaviside) veio depois **[a cronologia da ionosfera não foi conferida nesta pesquisa]** | Wikipedia, "Guglielmo Marconi" (cita Belrose 1995) |
| **Raios N (perdeu)** | Blondlot (1903) "via" raios N num anteparo fosforescente; quem não via "não tinha olhos sensíveis" | **Robert W. Wood**, em visita (1904), **tirou o prisma do aparelho no escuro** sem que ninguém soubesse; Blondlot continuou "vendo" o mesmo padrão. Carta na *Nature* de 29/09/1904. Em meses, quase ninguém acreditava mais | APS News, "This Month in Physics History" (ago/2007) |
| **Poliágua (perdeu)** | Fedyakin (1961) e Derjaguin: água condensada em capilares com propriedades "novas" | Rousseau e Porto (Bell Labs, *Science* 1970): a "poliágua" era sobretudo cloro e sódio. **Rousseau (1971) mostrou que o próprio suor dele tinha o mesmo espectro**: contaminação vinda do corpo do experimentador. Derjaguin admitiu em 1973 (*Nature*, com Churaev) | Wikipedia, "Polywater"; Franks, *Polywater* (MIT Press, 1981) |
| **Fusão a frio (perdeu)** | Fleischmann e Pons anunciaram em **coletiva de imprensa** (23/03/1989) antes da revisão por pares. Réplicas falharam (ex.: Nathan Lewis, Caltech) | Painel do DOE (nov/1989): sem evidência convincente. **Revisão do DOE (2004)**: a maioria dos revisores achou os efeitos não repetíveis e **sem crescer em magnitude em mais de uma década**. Projeto financiado pelo Google (~US$ 10 milhões, *Nature* 2019) também não achou fusão a frio | Wikipedia, "Cold fusion"; Berlinguette, C. P. et al. (2019), "Revisiting the cold case of cold fusion", *Nature* 570:45-51 [corrigido na verificação: conferido pelo DOI 10.1038/s41586-019-1256-6 no Crossref] |
| **Memória da água (perdeu)** | Davenas et al. (Benveniste), *Nature* 333:816-818, 30/06/1988, publicado com ressalva editorial e com a condição de uma verificação independente | Equipe Maddox, Stewart e Randi acompanhou 7 repetições. Em condições não cegas, as contagens ficavam **mais próximas entre si do que a estatística permite** (sinal de viés inconsciente na leitura). Com **duplo-cego desenhado em comum acordo** (e sem objeções ao procedimento antes de abrir os resultados), o efeito sumiu. Relatório: "'High-dilution' experiments a delusion", *Nature* 334:287-290 (1988). Teste financiado pelo Departamento de Defesa dos EUA com o equipamento do próprio Benveniste: nenhum efeito replicável (Jonas et al., *FASEB J*, 2006) | Wikipedia, "Jacques Benveniste", e fontes citadas |
| **Bônus metodológico: OPERA (2011)** | Neutrinos "mais rápidos que a luz" (60 ns, 6σ) | Era um **conector de fibra óptica mal encaixado** (73 ns) entre GPS e relógio mestre, parcialmente compensado por um oscilador fora da especificação. O experimento ICARUS, no mesmo feixe, mediu velocidade compatível com a da luz. Resultado final: 6,5 ± 15 ns | Wikipedia, "Faster-than-light neutrino anomaly" |
| **Bônus de parapsicologia: Transparent Psi Project** | Bem (2011) relatou precognição (53,07% de acertos) | Réplica com desenho de **consenso entre 29 especialistas (15 favoráveis à interpretação psi, inclusive o próprio Bem, e 14 céticos)**, pré-registro e dados depositados direto da coleta: **49,89%** de acertos. Bem não foi replicado | Kekecs et al., *Royal Society Open Science*, 2023, doi:10.1098/rsos.191375; resumo no DOAJ e em *The Skeptic* (Chris French, mar/2023) |

### 1.2 O que a metaciência já formalizou

1. **Sintomas de "ciência patológica" (Irving Langmuir, palestra de 1953; publicada na *Physics Today* 42(10):36-48, 1989).** Texto da transcrição de Princeton:
   1. "O efeito máximo é produzido por uma causa de intensidade quase indetectável, e a magnitude do efeito é substancialmente independente da intensidade da causa."
   2. "O efeito fica perto do limite de detectabilidade; ou são necessárias muitas medidas por causa da baixíssima significância estatística."
   3. "Alegações de grande precisão."
   4. "Teorias fantásticas contrárias à experiência."
   5. "Críticas respondidas com desculpas *ad hoc* inventadas na hora."
   6. "A proporção de apoiadores sobe até perto de 50% e depois cai gradualmente até o esquecimento."

   **Leitura honesta para o projeto:** o efeito PEAR, como hoje descrito (~1e-4 bit/bit, dependente de poucos operadores, replicações uma ordem de grandeza abaixo; ver o Mapa, seção 4.2), **bate nos sintomas 1 e 2**. A teoria "nada acontecer não refuta, a contraparte não quis atender" (Mapa, 4.1) **bate no sintoma 5**. Isso não prova que o efeito é falso (Langmuir descrevia padrões, não teoremas), mas diz exatamente **onde o projeto está no mapa e para onde precisa andar**.

2. **Regresso do experimentador (Harry Collins, *Changing Order*, 1985; caso Weber em Collins, 1981 e *Gravity's Shadow*, 2004).** Num campo sem consenso de método, não se sabe se o instrumento funciona sem ter o resultado esperado, e não se sabe se o resultado é real sem confiar no instrumento. Weber tinha "resposta técnica para cada ponto" e mesmo assim não convenceu. **O regresso só se quebra com um teste de instrumento que não depende do fenômeno em disputa**: no LIGO, as injeções cegas e a calibração com sinais conhecidos.

3. **Análise cega (MacCoun e Perlmutter, "Blind analysis: Hide results to seek the truth", *Nature* 526:187-189, 2015).** Prática padrão em física de partículas e cosmologia: a análise é toda decidida com os dados mascarados (deslocamento oculto, rótulos embaralhados, dados falsos misturados) e só então se "abre a caixa". Os detalhes das técnicas citadas aqui vêm do conhecimento geral da área; **o conteúdo do artigo não pôde ser lido nesta pesquisa (paywall)**.

4. **Pré-registro e colaboração adversarial.** O caso Bem (2011) foi um dos estopins da crise de replicação; a resposta mais forte veio do próprio campo psi (Transparent Psi Project, 2023), com proponentes e céticos desenhando juntos.

5. **Historiografia.** Naomi Oreskes, *The Rejection of Continental Drift* (Oxford University Press, 1999), mostra que a recusa a Wegener era também sobre **estilo de evidência** (o que contava como prova em cada comunidade), não só sobre falta de mecanismo **[livro não consultado nesta pesquisa]**.

### 1.3 A síntese: o que separa vencedoras de perdedoras

| Fator | Vencedoras | Perdedoras |
|---|---|---|
| **Tamanho do efeito** | Grande ou inequívoco: pedra na mão (meteoritos), 18% → 2% (Semmelweis), úlcera curada (Marshall), imagem de difração (Shechtman) | No limite da detecção: raios N, poliágua, memória da água, fusão a frio, barras de Weber |
| **Quem lê o resultado** | Instrumento ou registro objetivo (fita de Marconi, difração, magnetômetro, interferômetro) | **Olho ou julgamento humano** (anteparo de Blondlot, contagem de basófilos de Benveniste, cliques de Marconi em 1901) |
| **Replicação** | Independente e rápida (quasicristais em ~3 anos; LIGO com 2 detectores) | Só no laboratório de origem, ou sumiu com cegamento |
| **Teste do instrumento** | Calibração com sinal conhecido, injeção cega | Erro de software não detectado (Weber), conector solto (OPERA) |
| **Controle do corpo do experimentador** | Separado do sistema medido | Contaminação pelo próprio corpo (poliágua) |
| **Previsão de padrão, não só de "desvio"** | Listras simétricas (Vine-Matthews), forma de onda do LIGO, 7 ms entre detectores | "Algo acima do acaso" |
| **Mecanismo** | **Não foi o fator decisivo** para aceitar (Semmelweis, Wegener e Marconi venceram antes ou sem mecanismo correto), mas acelerou muito a aceitação | Mecanismo "fantástico" sem previsão arriscada |
| **Aplicação prática** | Cura da úlcera, telegrafia comercial | Nunca gerou um uso que funcionasse fora do laboratório de origem |
| **Comunicação** | Dados claros, publicados; quem brigou (Semmelweis) atrasou a própria vitória | Coletiva de imprensa antes de réplica (fusão a frio) |

**A lição central:** mecanismo e prestígio ajudaram, mas **o que decidiu foi um de dois caminhos**: (a) um efeito grande o bastante para não depender de estatística fina; ou (b) um **instrumento novo e auditável** que tornou o sinal inequívoco, com teste do próprio instrumento (calibração, injeção cega, detector duplo). O projeto REG, com efeito esperado minúsculo, **não tem o caminho (a) garantido**, então precisa construir o caminho (b).

---

## 2. Respostas transferíveis

### R1. "O teste de Wood": troca oculta da fonte (raios N)

- **(a) Lá:** Wood removeu o prisma sem avisar; o "efeito" continuou aparecendo, o que provou que vinha do observador, não do aparelho.
- **(b) Analogia:** se o operador "sente" que está funcionando, ou se a análise mostra desvio, o desvio tem de **depender da fonte física de ruído**. Se aparecer igual quando a fonte foi trocada sem ele saber, o efeito está na leitura, na análise ou na seleção dos dados.
- **(c) Como aplicar:**
  - **Hardware/firmware:** um modo em que o ESP32, por sorteio oculto feito no início da sessão, entrega ao operador e ao log um fluxo **pseudoaleatório pré-gerado** (semente registrada e com hash comprometido antes) em vez dos bits do BC547. Proporção fixa (ex.: 1 sessão em cada 5). O sorteio fica gravado num arquivo selado (hash publicado antes da sessão) e só é aberto na análise.
  - **Pré-registro:** declarar antes o que cada resultado significa. Efeito só nas sessões com BC547 → a favor de uma ação sobre a física da fonte. Efeito igual nos dois → artefato de análise ou seleção (ou, na interpretação PEAR, algo não físico; o PEAR relatou anomalias até com fonte pseudoaleatória, Mapa 4.2). [corrigido na verificação, no TXT 04: no artigo de 1997, as fontes **totalmente determinísticas** deram **nulo** e só a **híbrida**, com elemento físico aleatório, deu efeito. Pelo PEAR de 1997, então, a previsão é "efeito só no BC547", o que torna o teste de Wood ainda mais discriminante.] Isso precisa ser decidido **antes**, ou vira o sintoma 5 de Langmuir.
- **(d) Confiança:** **estabelecido** como método (controle cego por substituição). A interpretação do caso "efeito também no pseudoaleatório" é **controversa**.

### R2. Injeção cega no pipeline de análise (LIGO "Big Dog"; Weber)

- **(a) Lá:** o LIGO injetava sinais falsos que só 4 pessoas conheciam; isso testou o sistema de ponta a ponta e revelou bugs. Weber, sem esse teste, teve um erro de programa que criava sinal a partir do ruído (descoberto por Douglass).
- **(b) Analogia:** o Mapa (4.3) registra que o `analise_dados.py` **fabrica Z de -5 a -40 em dados aleatórios**. É exatamente o erro de Weber. Sem injeção cega, um bug desses vira "descoberta".
- **(c) Como aplicar:**
  - Uma pessoa de fora (ou um script com semente secreta) gera arquivos sintéticos no formato exato do ESP32: alguns com p = 0,5 exato, outros com desvio conhecido (ex.: p = 0,5 + 5e-4 só nos trials HI de certas sessões), alguns com viés de bit (simulando o limiar 2048 contra centro ~2000).
  - O pipeline tem de: (1) dar Z ≈ N(0,1) nos nulos (histograma de Z em 1.000 arquivos nulos, com cerca de 5% acima de |1,96|); (2) recuperar o desvio injetado no tamanho certo; (3) acusar o viés de bit **antes** de comparar condições.
  - Só depois desse "exame de admissão" a análise roda em dados reais. Repetir a cada mudança de código (vira teste automatizado no repositório).
- **(d) Confiança:** **estabelecido** (prática padrão em física de altas energias e ondas gravitacionais).

### R3. Dois detectores e "time slides" (LIGO contra Weber)

- **(a) Lá:** o LIGO exige coincidência em dois detectores distantes dentro da janela física (±10 ms). O fundo (quantas "coincidências" o acaso produz) é estimado **deslocando artificialmente no tempo os dados de um detector em relação ao outro** por mais do que o tempo de viagem e contando quantas coincidências falsas aparecem (procedimento descrito em Abbott et al., *PRL* 116:061102, 2016).
- **(b) Analogia:** o projeto tem uma pergunta de engenharia ("o operador age sobre **este** REG?") e uma pergunta exploratória ("existe um campo difuso", à la Global Consciousness Project?). Dois REGs separam as duas.
- **(c) Como aplicar:**
  - **REG-A** (alvo) diante do operador; **REG-B** (testemunha) idêntico, ligado ao mesmo relógio, em outro cômodo e sem papel no protocolo.
  - Previsão da hipótese "ação dirigida": desvio HI/LO em A e **nada** em B. Desvio igual em A e B → causa ambiental comum (alimentação, temperatura, rede elétrica, a bobina), não intenção.
  - **Time slides para o fundo:** recalcular a estatística "HI−LO em A" usando os rótulos de condição deslocados no tempo (ex.: os rótulos da sessão k aplicados aos dados da sessão k+3). Mil deslocamentos dão a distribuição nula **empírica**, que já incorpora as não idealidades reais do hardware, sem depender da suposição de bits independentes.
  - Custo: um segundo BC547 + ESP32 (alguns poucos reais a mais na lista de compras).
- **(d) Confiança:** **estabelecido** como técnica (coincidência e fundo por deslocamento temporal). A aplicação a REG é adaptação nossa.

### R4. Parâmetro de protocolo errado esconde efeito real (Marshall: 2 dias contra 5)

- **(a) Lá:** a bactéria existia o tempo todo; o protocolo de cultura (descarte em 48 h) a escondia. O feriado de Páscoa mudou o parâmetro por acaso.
- **(b) Analogia:** se existe algum efeito, ele pode depender de parâmetros que o projeto fixou por herança do PEAR, sem justificativa própria: **taxa de bits, tamanho do trial (200 bits), duração da sessão, feedback visual ou não, horário, operador**. Pode haver uma "incubação" errada.
- **(c) Como aplicar:**
  - Dividir o projeto explicitamente em **Fase E (exploratória)** e **Fase C (confirmatória)**. Na Fase E é permitido variar parâmetros e "pescar"; tudo é rotulado como exploratório e **nada é anunciado**. A Fase C testa **uma** configuração escolhida na Fase E, com pré-registro e dados novos.
  - Parâmetro mais informativo a explorar: **taxa de bits** (ver Experimento 3, seção 3). Ele separa "efeito por bit" de "efeito por intenção/trial".
  - Usar o **sintoma 1 de Langmuir como teste**: se o efeito for independente de qualquer parâmetro físico que se mude (quantidade de bits, fonte, blindagem), isso é ou uma descoberta importante (efeito não físico, "por intenção") ou um sinal de artefato. Decidir antes como interpretar cada caso.
- **(d) Confiança:** a lição "parâmetro de protocolo pode esconder efeito" é **estabelecida**; a separação E/C é **estabelecida** em metaciência. Que exista um parâmetro ótimo para psicocinese em REG é **especulativo**.

### R5. Tirar o humano da leitura e o corpo do sistema (Benveniste, Blondlot, poliágua, Marconi 1901)

- **(a) Lá:** Benveniste: contagens humanas não cegas "perfeitas demais". Blondlot: o olho via o que esperava. Poliágua: o corpo do pesquisador (suor) contaminava a amostra. Marconi em 1901: o ouvido humano, sabendo o que esperar, num canal ruidoso; em 1902, registro em fita.
- **(b) Analogia:** no REG o humano entra em três pontos: (1) **escolhendo quando começar e parar** (seleção), (2) **olhando o Z ao vivo** (o Mapa, 4.4, diz que o servidor imprime o Z ao vivo), (3) **com o corpo perto do circuito** (calor, capacitância parasita, celular, eletricidade estática). O ponto (3) é o equivalente direto do suor de Rousseau.
- **(c) Como aplicar:**
  - **Registro integral e imutável:** o ESP32 grava todos os bits de todas as sessões, inclusive as abortadas, com hash encadeado (cada bloco inclui o hash do anterior). Nenhuma sessão pode ser excluída depois.
  - **Duração fixa** decidida antes; o operador não decide quando parar.
  - **Sem Z cumulativo na tela.** Se houver feedback (o PEAR usava), ele é **trial a trial** e o protocolo é fixo; o Z global só existe na análise.
  - **Controle do corpo:** o protocolo tripolar já é a melhor defesa, porque em HI e LO o operador está igualmente presente e só a intenção muda (o corpo se cancela no contraste HI−LO). Por isso o **desfecho primário deve ser HI−LO, não HI−BL nem "operador contra sala vazia"**. Em comparações com sala vazia, adicionar um **controle de presença passiva** (uma pessoa lendo um livro, ou uma lâmpada incandescente que imite o calor de um corpo na mesma posição).
  - Registrar **temperatura** (sensor de R$ 10 junto ao BC547) e **tensão de alimentação** a cada segundo, para testar depois se elas explicam algum desvio.
- **(d) Confiança:** **estabelecido**.

### R6. Prever um padrão, não só "um desvio" (Vine-Matthews; forma de onda do LIGO; o erro de velocidade de Wegener)

- **(a) Lá:** a deriva só convenceu quando previu algo **específico, quantitativo e arriscado** (listras simétricas) que nenhuma alternativa previa. A teoria de Wegener perdeu pontos por um número errado em 100 vezes (250 contra 2,5 cm/ano). O LIGO só aceitou o sinal porque ele tinha a **forma prevista** pela relatividade geral.
- **(b) Analogia:** "o REG desvia acima do acaso" é uma previsão fraca: qualquer artefato a satisfaz. A T.R.I. precisa de **assinaturas** que um artefato não imitaria. Também precisa **parar de usar números exagerados** (7σ, "já foi provado"; Mapa 4.2 e 4.5), que são o "250 cm/ano" do projeto.
- **(c) Como aplicar (teoria):** escrever, antes da coleta, de 2 a 4 previsões arriscadas da T.R.I., por exemplo:
  - **Simetria:** HI e LO desviam em direções opostas e com magnitudes semelhantes, com BL no meio. Um artefato de viés de bit desloca as três condições juntas.
  - **Especificidade:** desvio em REG-A e não em REG-B (R3).
  - **Dependência ou independência da taxa de bits** (R4): escolher uma e declarar.
  - **Dose-resposta com V:** se V (vontade) tem medida independente (ex.: escala de esforço declarada **antes** do trial), o desvio cresce com V. Sem medida prévia de V, a relação `I = V × F` não é testável (Mapa 4.1).
  - E **um critério de fracasso**: "se depois de N trials (calculado) o intervalo de confiança de HI−LO excluir efeitos ≥ X, a hipótese H1 da T.R.I. está refutada nesta configuração".
- **(d) Confiança:** o princípio (previsão arriscada e específica pesa mais que desvio genérico) é **estabelecido**. As previsões em si são **especulativas**, pois a T.R.I. ainda não as gera de forma derivada.

### R7. Aplicação prática como prova final (Marconi; antibiótico de Marshall): o "interfone" é o teste certo, mas custa caro

- **(a) Lá:** a telegrafia sem fio venceu as dúvidas sobre 1901 porque **passou a funcionar todo dia** e virou negócio; a úlcera virou fato quando o antibiótico curou. A aplicação não precisa de teoria e não admite desculpa *ad hoc*: ou a mensagem chega, ou não chega.
- **(b) Analogia:** o objetivo do dono, um "interfone com o outro lado", é exatamente um **canal de comunicação**. Isso é bom: transforma a pergunta vaga ("há influência?") numa pergunta de engenharia ("quantos bits por hora passam com que taxa de erro?").
- **(c) Como aplicar:**
  - **Teste de canal com alvo oculto:** um sorteio criptográfico, registrado com hash e **desconhecido do operador e do experimentador**, escolhe uma sequência de bits-alvo (ex.: 8 bits). Para cada bit-alvo, o operador (ou a "contraparte" invocada) é instruído a "enviar". O que se mede: **taxa de acerto por bit**, comparada com 50%.
  - **Conta honesta (Shannon e estatística básica, estabelecido):** com desvio de ~1e-4 por bit (ordem de grandeza PEAR; Mapa 4.3), detectar **um único bit** com 99% de confiança (z ≈ 2,33) exige cerca de **1,4 × 10⁸ bits brutos**, ou seja, **~38 horas a 1.000 Hz**. Para 99,9% (z ≈ 3,09), ~2,4 × 10⁸ bits (~66 h). **Um interfone com o efeito do tamanho do PEAR transmitiria cerca de um bit confiável a cada um ou dois dias.**
  - Consequências práticas: (1) aumentar a taxa de bits (ex.: 100 kHz ou mais com outra fonte e ADC) só ajuda **se o efeito for por bit**, daí a importância do Experimento 3; (2) **codificação com redundância e voto majoritário** é a ferramenta certa de engenharia; há literatura parapsicológica sobre "voto majoritário" (ex.: Ryzl, anos 1960; Carpenter, 1991) **[não confirmado]**; [corrigido na verificação: confirmado ao menos Carpenter (2010), *J. Scientific Exploration* 24(4):667-690. No estudo 1, votos individuais com 51,7% de acerto viraram 92% de decisões corretas por maioria (11 de 12, p = 0,004). No estudo 2, a análise planejada falhou (7 de 12, p = 0,56). Detalhes em `sinal-fraco-em-ruido.md` §1.7]; (3) só vale a pena perseguir o interfone depois que a Fase C mostrar um efeito, e com o tamanho estimado.
- **(d) Confiança:** a lógica "aplicação inequívoca encerra a controvérsia" é **estabelecida** historicamente; a conta de bits é **estabelecida** (matemática); que um canal desses funcione é **especulativo**.

### R8. Replicação independente com hardware aberto e colaboração adversarial (Shechtman; Transparent Psi; Benveniste)

- **(a) Lá:** quasicristais viraram fato quando outros grupos fizeram as próprias amostras (~1987). Benveniste perdeu quando o cegamento foi desenhado **em comum acordo** e ninguém objetou ao protocolo antes de abrir os dados. O Transparent Psi Project pôs proponentes (inclusive Bem) e céticos para desenhar juntos.
- **(b) Analogia:** o "objeto" a ser reproduzido aqui é o **REG + firmware + protocolo + pipeline**. Se só existe uma unidade, operada por quem acredita, o resultado não sai do regresso de Collins, nem para o próprio dono.
- **(c) Como aplicar:**
  - Kit totalmente aberto: esquema, lista de compras, firmware **compilado e versionado**, pipeline com os testes de injeção (R2). Alvo: alguém de fora monta um REG idêntico com o que está no repositório.
  - **Antes** da Fase C, pedir a 1 ou 2 céticos (e a 1 ou 2 simpatizantes) que critiquem o protocolo e registrar por escrito: "concordo que, se o resultado for X, isso conta". É o "ninguém objetou antes de abrir" da equipe da *Nature* no caso Benveniste.
  - **Não divulgar resultado antes da réplica** (lição da coletiva de 1989). Divulgar **protocolo e pré-registro** pode e deve.
- **(d) Confiança:** **estabelecido**.

### R9. Teste "o efeito encolhe com rigor?" (fusão a frio, DOE 2004; Langmuir, sintoma 2)

- **(a) Lá:** o sinal típico de artefato foi o efeito **não crescer, ou encolher**, à medida que os instrumentos melhoravam (DOE 2004: magnitude não aumentou em mais de uma década). Fenômenos reais ficam **mais nítidos** com instrumentos melhores (LIGO em relação a Weber; difração em quasicristais melhores).
- **(b) Analogia:** o projeto vai passar por várias versões de hardware e protocolo. Isso é uma oportunidade de medir.
- **(c) Como aplicar:** registrar, por versão (v1 sem blindagem, v2 com desviesamento XOR e gaiola, v3 com cegamento total...), o tamanho de efeito estimado e o intervalo de confiança. Pré-registrar: "se o efeito cair de forma monotônica a cada melhoria de controle, tratamos isso como evidência de artefato". É um termômetro honesto para o dono, nos dois sentidos.
- **(d) Confiança:** **estabelecido** como heurística (também chamada de "decline effect" na metaciência). Não é prova isolada.

### R10. Transformar anedota em dado com investigador de campo (meteoritos: Chladni, Biot)

- **(a) Lá:** havia séculos de relatos de "pedras do céu" descartados como superstição. Chladni compilou; Biot foi a campo num caso com **muitas testemunhas independentes e objetos físicos**.
- **(b) Analogia:** o material de TCI, mediunidade e relatos de "contato" (ver `pesquisa-tci.md` e `pesquisa-chico-xavier.md`) está no estágio pré-Biot: relatos numerosos e heterogêneos, sem coleta padronizada.
- **(c) Como aplicar (prática do operador):** um **diário de eventos** com campos fixos, preenchido **antes** de olhar os dados do REG: data e hora, o que foi pedido, o que se sentiu, previsão do operador ("acho que esta sessão foi forte/fraca"). Depois, testar se as previsões do operador se correlacionam com o desvio real do REG. Se correlacionarem, o operador tem um "sensor" interno útil (que vira ferramenta de seleção de sessões **em estudos futuros pré-registrados**). Se não, o operador aprende a não confiar na sensação, o que também é uma informação valiosa.
- **(d) Confiança:** o método (padronização e coleta prospectiva) é **estabelecido**; a hipótese de que a sensação do operador prediz o desvio é **especulativa**.

### Uma nota sobre mecanismo (Semmelweis, Wegener, Marconi)

A história mostra que **não é preciso ter o mecanismo certo para ter o efeito certo**: Semmelweis tinha um mecanismo parcialmente errado ("partículas cadavéricas"), Wegener tinha um mecanismo errado, Marconi não sabia da ionosfera. Para o projeto, isso significa: **não deixar a T.R.I. travar a coleta**, e não usar a falta de teoria como desculpa para não coletar. Mas também significa o oposto: uma teoria cheia de termos sem medida (`V`, `F`, `U`) **não ajuda** a ser aceito nem a fazer funcionar. Na prática, a teoria deve entrar só como **fonte de previsões arriscadas** (R6). (**Estabelecido** como padrão histórico nesses casos; não é lei geral.)

---

## 3. Ideias de experimento novas (pequenas, baratas, com o hardware do projeto)

| # | Experimento | Origem | Custo extra | O que responde |
|---|---|---|---|---|
| 1 | **Exame de admissão do pipeline**: 1.000 arquivos sintéticos nulos + 100 com desvio injetado às cegas por outra pessoa. O pipeline precisa acertar antes de tocar dado real | LIGO "Big Dog", bug de Weber | Zero (só software) | Se a análise fabrica ou perde efeitos. Pega o bug do `analise_dados.py` |
| 2 | **Teste de Wood**: em 20% das sessões, sorteadas em segredo, o ESP32 entrega bits pseudoaleatórios pré-gerados (semente comprometida por hash) em vez dos do BC547 | Raios N | Zero (firmware) | O efeito depende da fonte física? |
| 3 | **Por bit ou por intenção?** Alternar, por sorteio e sem o operador saber, sessões a 1 kHz e a 10 kHz (ou mais, se o ADC e o circuito aguentarem). Mesmo tempo de sessão, quantidade de bits 10 vezes diferente | Marshall (parâmetro), Langmuir (sintoma 1) | Zero (firmware) | Se o efeito é proporcional aos bits (física) ou por trial/intenção [corrigido na verificação: a frase "o PEAR teria sugerido a segunda opção" estava **errada**. Na Tabela 2 do TXT 04, trials de 2.000 bits deram efeito **por bit** parecido com o de 200 bits (15,1 ± 5,6 contra 20,8 ± 5,5 × 10⁻⁵), o que pende **fracamente** (~1,5σ) para a **primeira** opção]. Define se vale a pena acelerar o "interfone" |
| 4 | **Detector testemunha + time slides**: REG-B idêntico em outro cômodo, mesmo relógio. Fundo estimado deslocando os rótulos de condição | LIGO | Um segundo kit BC547 + ESP32 | Separa intenção dirigida de artefato ambiental comum |
| 5 | **Controle de corpo**: sessões "presença passiva" (pessoa presente lendo, sem intenção) e "lâmpada no lugar do corpo", comparadas com sala vazia; temperatura e tensão gravadas a cada segundo | Poliágua | Sensor de temperatura (~R$ 10) | Quanto do "BL contra sala vazia" é físico (calor e capacitância) |
| 6 | **Teste de canal com 8 bits ocultos** (só depois de a Fase C mostrar efeito): alvo sorteado e selado com hash, "transmissão" com redundância e voto majoritário | Marconi, Marshall (aplicação) | Zero | Se o "interfone" transmite informação; mede bits por hora |
| 7 | **Termômetro de rigor**: tabela do tamanho de efeito por versão de hardware e protocolo, com regra pré-registrada de interpretação | Fusão a frio (DOE 2004) | Zero | Se o efeito encolhe com controle (artefato) ou se mantém ou cresce |
| 8 | **Diário prospectivo do operador**: previsão "sessão forte/fraca" registrada antes de abrir os dados; correlação com o desvio real ao fim de cada bloco de 50 sessões | Meteoritos (anedota → dado) | Zero | Se a sensação do operador é um sensor útil |
| 9 | **Revisão adversarial do protocolo**: enviar o pré-registro a 2 céticos e 2 simpatizantes; arquivar as objeções e as respostas antes da coleta | Transparent Psi; Benveniste/*Nature* | Zero | Fecha as portas para o sintoma 5 de Langmuir (desculpa *ad hoc* depois) |

Ordem sugerida: **1 → 2 e 5 (embutidos no firmware desde a v1) → 4 → Fase E com o 3 e o 8 → 9 → Fase C → 6 e 7.**

---

## 4. Referências essenciais

**História dos casos**
- APS News (ago/2007). "This Month in Physics History: September 1904: Robert Wood debunks N-rays". https://www.aps.org/apsnews/2007/08/robert-wood-debunks-nrays
- Wood, R. W. (1904). Carta em *Nature*, 29/09/1904 (sobre os raios N).
- Wikipedia, "L'Aigle (meteorite)" (relatório de Biot, 1803; Chladni, 1794). https://en.wikipedia.org/wiki/L%27Aigle_(meteorite)
- Wikipedia, "Alfred Wegener". https://en.wikipedia.org/wiki/Alfred_Wegener
- Vine, F. J. & Matthews, D. H. (1963). *Nature* 199:947-949.
- Pitman, W. C. & Heirtzler, J. R. (1966). *Science* 154:1164-1171.
- Wikipedia, "Vine–Matthews–Morley hypothesis". https://en.wikipedia.org/wiki/Vine%E2%80%93Matthews%E2%80%93Morley_hypothesis
- Oreskes, N. (1999). *The Rejection of Continental Drift*. Oxford University Press. [não consultado nesta pesquisa]
- Wikipedia, "Ignaz Semmelweis" (dados mensais de mortalidade, 1847). https://en.wikipedia.org/wiki/Ignaz_Semmelweis
- Wikipedia, "Barry Marshall"; LiveScience, "How Easter Helped Bring Down a Medical Myth About Ulcers". https://www.livescience.com/50374-easter-helicobacter-pylori-discovery.html
- Marshall, B. J. et al. (1985). Autoexperimento, *Medical Journal of Australia*.
- Shechtman, D., Blech, I., Gratias, D. & Cahn, J. W. (1984). *Physical Review Letters* 53:1951 (número da página pelo conhecimento geral, [não confirmado nesta pesquisa]).
- Bindi, L., Steinhardt, P. J., Yao, N. & Lu, P. J. (2009). "Natural Quasicrystals". *Science* 324:1306-1309. doi:10.1126/science.1170827
- Wikipedia, "Joseph Weber". https://en.wikipedia.org/wiki/Joseph_Weber
- Abbott, B. P. et al. (LIGO/Virgo) (2016). "Observation of Gravitational Waves from a Binary Black Hole Merger". *Physical Review Letters* 116:061102.
- GWOSC, página do "blind injection" GW100916 ("Big Dog"). https://gwosc.org/eventapi/html/event/blind_injection ; Fairhurst, S. (2012), palestra GWPAW. https://gwpaw2012.aei.mpg.de/talks/06-tuesday-3rd-session/fairhurst.pdf
- Wikipedia, "Guglielmo Marconi" (seção sobre 1901 e 1902; cita Belrose, 1995). https://en.wikipedia.org/wiki/Guglielmo_Marconi
- Wikipedia, "Polywater"; Franks, F. (1981). *Polywater*. MIT Press. https://en.wikipedia.org/wiki/Polywater
- Wikipedia, "Cold fusion" (painéis do DOE de 1989 e 2004; projeto do Google de 2019). https://en.wikipedia.org/wiki/Cold_fusion
- Davenas, E. et al. (1988). *Nature* 333:816-818; Maddox, J., Randi, J. & Stewart, W. W. (1988). "'High-dilution' experiments a delusion". *Nature* 334:287-290; Jonas, W. B. et al. (2006). *FASEB Journal*. Via Wikipedia, "Jacques Benveniste". https://en.wikipedia.org/wiki/Jacques_Benveniste
- Wikipedia, "Faster-than-light neutrino anomaly" (OPERA, 2011-2012). https://en.wikipedia.org/wiki/Faster-than-light_neutrino_anomaly

**Metaciência**
- Langmuir, I. (1953/1989). "Pathological Science". *Physics Today* 42(10):36-48. Transcrição: https://www.cs.princeton.edu/~ken/Langmuir/langB.htm
- Collins, H. M. (1985). *Changing Order: Replication and Induction in Scientific Practice*. SAGE; Collins, H. M. (2004). *Gravity's Shadow*. University of Chicago Press.
- MacCoun, R. & Perlmutter, S. (2015). "Blind analysis: Hide results to seek the truth". *Nature* 526:187-189. doi:10.1038/526187a
- Kekecs, Z. et al. (2023). "Raising the value of research studies in psychological science by increasing the credibility of research reports: the transparent Psi project". *Royal Society Open Science*. doi:10.1098/rsos.191375 (título completo pelo conhecimento geral, [não confirmado nesta pesquisa]; os números 49,89% contra 53,07% e o painel de 29 especialistas vêm do resumo indexado) [verificação: 49,89% contra 53,07% conferidos no resumo; painel de 29 (15 + 14), 2.115 participantes, 37.836 tentativas e 10 laboratórios conferidos em French, *The Skeptic*, 2023. Há uma correção publicada em 2023, doi:10.1098/rsos.231080, sobre desvios de protocolo (não lida)]
- French, C. (2023). "The Transparent Psi Project: the results are in, so where are all the headlines?". *The Skeptic*. https://www.skeptic.org.uk/2023/03/the-transparent-psi-project-the-results-are-in-so-where-are-all-the-headlines/
- Bösch, H., Steinkamp, F. & Boller, E. (2006). *Psychological Bulletin* (meta-análise de REG; já citada no Mapa, seção 4.2).

---

## Verificação (verificador adversarial, 11/12/2026)

**Confirmado**
- Berlinguette et al. (2019), *Nature* 570:45-51 (Crossref). Pela Wikipedia: cerca de US$ 10 milhões do Google e "no cold fusion".
- A revisão do DOE de 2004 conclui que o efeito "não aumentou em mais de uma década" (Wikipedia, "Cold fusion").
- Transparent Psi: 49,89% contra 53,07%, painel de 29 (15 favoráveis e 14 céticos), 2.115 participantes, 37.836 tentativas e 10 laboratórios.
- Conta do R7: 99% exige ~1,35 × 10⁸ bits (~38 h a 1 kHz) e 99,9% exige ~2,4 × 10⁸ (~66 h).
- O LIGO de 2016 (*PRL* 116:061102, ≥5,1σ) e a data da injeção cega "Big Dog" (GW100916) batem com o que foi conferido em `sinal-fraco-em-ruido.md`.

**Corrigido**
- **Experimento 3.** "O PEAR teria sugerido a segunda opção (por trial/intenção)" estava **errado**. A Tabela 2 do TXT 04 pende, fracamente, para "por bit". Isso não muda a recomendação de fazer o teste, mas tira um viés: não há base no PEAR para esperar que acelerar o REG seja inútil.
- **R1 (teste de Wood).** "O PEAR relatou anomalias até com fonte pseudoaleatória" foi corrigido: no artigo de 1997, a fonte determinística deu nulo. O teste de Wood fica **mais** forte, porque o PEAR prevê efeito só na fonte física.
- **R7.** A literatura de voto majoritário saiu de "não confirmado": Carpenter 2010 foi conferido.
- **Fusão a frio.** A autoria do artigo de 2019 foi confirmada.

**Não verificado**
- Wegener (250 cm/ano), Semmelweis (18,3% → 2,2% → 1,2%), Shechtman (*PRL* 53:1951), OPERA (73 ns; 6,5 ± 15 ns), Marconi (1.550 milhas), Rousseau (suor), Benveniste (*Nature* 334:287-290) e Langmuir (*Physics Today* 42(10):36-48).
- Todos foram atribuídos a páginas de referência que o autor diz ter lido. Pela memória do verificador, os números de Semmelweis, Shechtman e OPERA batem; não houve conferência em fonte nesta sessão.

**Ponto adversarial**
- A tabela 1.3 diz que o mecanismo "não foi o fator decisivo", com Semmelweis, Wegener e Marconi como exemplos. Os três tinham efeito **grande** ou instrumento inequívoco: 18% → 2%, encaixe das costas e fósseis, recepção registrada em fita.
- O próprio arquivo conclui que o REG não tem esse caminho. Então a lição "dá para vencer sem mecanismo" **não se transfere** para efeitos de 1e-4.
- Nesse regime, o único caso histórico de vitória citado é o LIGO, que tinha um mecanismo e uma forma de onda previstos com precisão.
- Isso reforça o R6 (previsões de padrão) acima da nota sobre mecanismo.
