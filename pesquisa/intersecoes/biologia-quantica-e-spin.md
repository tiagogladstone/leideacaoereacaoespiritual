# Interseção: Biologia Quântica e Spin × T.R.I.

> **Pergunta desta frente:** a T.R.I. fala em "acoplamento spin-eletrônico" (doc 2: "a consciência **spin-polariza** a matéria"; doc 3: a Vontade "atua como um campo magnético sutil que afeta a probabilidade de giro (spin) dos elétrons"). O que a biologia quântica e a química de spin **já resolveram** sobre como campos fracos e spin mexem em sistemas reais? E o que disso dá para usar para fazer o REG do projeto funcionar melhor ou para formular a T.R.I. com variáveis mensuráveis?
>
> **Legenda de confiança:** **estabelecido** (consenso, replicado) · **controverso** (há dados, mas a comunidade discorda) · **especulativo** (hipótese sem dados diretos).
>
> **Método e limites:** as referências foram conferidas pelo DOI (metadados Crossref) e, quando acessível, pelo resumo do editor. A cota de busca na web acabou no meio do trabalho. Por isso alguns valores numéricos vêm marcados **[não confirmado]**. As contas de ordem de grandeza (seção 1.6) são minhas, feitas com constantes físicas padrão, e estão marcadas como **cálculo próprio**.

---

## 1. O que esse domínio já resolveu (estado da arte)

### 1.1 Mecanismo de par radical e a bússola das aves: **estabelecido** (o mecanismo) / em refinamento (os detalhes)

- **O fenômeno.** Aves migratórias se orientam pelo campo magnético da Terra (~50 µT). Desde Wiltschko & Wiltschko (1972, *Science* 176:62) sabe-se que é uma bússola de **inclinação**, não de polaridade.
- **O mecanismo proposto.** Ritz, Adem & Schulten (2000, *Biophys. J.* 78:707): a luz cria um **par de radicais** (dois elétrons desemparelhados em moléculas diferentes) na proteína **criptocromo** da retina. O par oscila entre os estados singleto e tripleto. O campo magnético, mesmo fraco, muda a velocidade dessa oscilação, e com isso a **proporção (rendimento) dos produtos químicos** que se formam. O campo não "empurra" nada: ele altera **qual caminho** a reação toma.
- **Prova química in vitro.** Maeda et al. (2008, *Nature* 453:387) mostraram, num sistema-modelo sintético (tríade carotenoide-porfirina-fulereno), que o tempo de vida de um par radical **muda com campos ≤ 50 µT** e depende da direção do campo. Foi a primeira reação química mostrada sensível a campos da ordem do terrestre.
- **Na proteína real.** Xu et al. (2021, *Nature* 594:535): o criptocromo 4 do pisco-de-peito-ruivo (*Erithacus rubecula*) é **magneticamente sensível in vitro**, mais que o de aves não migratórias (galinha, pombo). O efeito vem de uma cadeia de **quatro pares radicais flavina-triptofano**.
- **O "teste diagnóstico" por radiofrequência (RF).** Se o mecanismo é de spin, campos oscilantes fracos na faixa de MHz (perto da frequência de Larmor do elétron, ~1,4 MHz em 50 µT) devem bagunçar a bússola, e campos estáticos do mesmo tamanho não.
  - Ritz et al. (2004, *Nature* 429:177): RF de banda larga (0,1-10 MHz) e de 7 MHz desorientaram piscos. O efeito do campo de 7 MHz dependia do **ângulo** com o campo terrestre, o que é a assinatura de uma ressonância de spin.
  - Engels et al. (2014, *Nature* 509:353): o **ruído eletromagnético urbano** (faixa de ~50 kHz a 5 MHz) desorientou piscos num campus da Universidade de Oldenburg. A orientação voltou dentro de cabanas **blindadas com alumínio aterrado** e sumiu de novo quando o aterramento foi retirado. Segundo o resumo editorial da *Nature*, a componente magnética desse ruído era ~1000 vezes mais fraca que os limites mais baixos da OMS.
  - Kobylkov et al. (2019, *J. R. Soc. Interface* 16:20190716): ruído de 0,1-100 kHz **não** afetou a orientação. Os autores concluem que a coerência de spin do par radical dura entre **2 e 10 µs**.
  - Leberecht et al. (2023, *PNAS* 120): RF de 75-85 MHz desorienta, mas 140-150 MHz e 235-245 MHz não. Isso bate com o limite previsto para um par flavina-triptofano (~116 MHz). Os autores chamam o conjunto de "evidência convincente" do mecanismo de par radical.
- **Precisão.** Hiscock et al. (2016, *PNAS* 113:4634): só coerências de spin **genuinamente quânticas e de vida longa** explicam a precisão de < 5° da bússola, segundo simulação.
- **Revisões:** Hore & Mouritsen (2016, *Annu. Rev. Biophys.* 45:299); Mouritsen (2018, *Nature* 558:50).

**O que isso resolveu:** mostrou como um sistema biológico **quente, úmido e ruidoso** pode responder a uma energia magnética ~10 milhões de vezes menor que a energia térmica (ver 1.6). A saída não é energética, é **cinética**: o campo decide o resultado **antes** de o sistema termalizar, durante uma janela de microssegundos em que os spins ainda estão coerentes.

### 1.2 Efeitos de campo magnético em reações químicas: **estabelecido**

- A "química de spin" é um campo maduro. A revisão clássica é Steiner & Ulrich (1989, *Chem. Rev.* 89:51-147), sobre efeitos de campo magnético na cinética química.
- Regra prática da área: efeitos grandes aparecem com campos da ordem dos acoplamentos hiperfinos (**~mT**). Abaixo disso existe o "efeito de campo baixo", menor, que é justamente o que a bússola das aves explora.
- **Efeitos isotópicos de spin:** trocar núcleos com spin por núcleos sem spin (ou vice-versa) muda a reação, porque o acoplamento hiperfino muda. Em dispositivos orgânicos, trocar hidrogênio por deutério alterou a resposta magnética (Nguyen et al., 2010, *Nature Materials* 9:345).
- **Magnetorresistência orgânica (OMAR):** filmes finos de semicondutores orgânicos não magnéticos (como os de OLEDs) mudam de resistência sob campos de poucos mT à temperatura ambiente (Mermer et al., 2005, *Phys. Rev. B* 72:205202). O mecanismo é da mesma família dos pares radicais. A magnitude típica, da ordem de ~10% em ~10 mT, é **[não confirmada aqui]**. Isso importa porque é um **sensor de spin barato e já fabricado**.

### 1.3 Campos magnéticos fracos em sistemas biológicos: **controverso** no geral; **estabelecido** como limite físico

- Zadeh-Haghighi & Simon (2022, *J. R. Soc. Interface* 19:20220325) revisam "centenas de estudos" com efeitos de campos fracos em biologia (campos estáticos, hipomagnéticos, oscilantes e efeitos isotópicos) e propõem o par radical como mecanismo unificador. A replicação de muitos desses efeitos individuais é irregular. A revisão é uma proposta, não um consenso.
- **O limite mais útil para este projeto:** Hore (2019, *eLife* 8:e44179) calculou um **teto de 10 partes por milhão (1e-5)** para o efeito de um campo de 50/60 Hz de 1 µT sobre o rendimento de uma reação de par radical. Ou seja, mesmo o melhor magnetossensor químico conhecido responde a 1 µT de rede elétrica com no máximo ~1e-5. [conferido na verificação, no PDF do *eLife*: "an upper bound of 10 parts per million on the effect of a 1 µT ELF magnetic field on the yield".]
- **Magnetorrecepção humana:** Wang et al. (2019, *eNeuro* 6) relataram queda da onda alfa do EEG quando se gira um campo com a intensidade do terrestre, dependente da polaridade. Isso exclui indução elétrica simples. Replicação independente: **[não confirmado]**. Classificação: **controverso**.

### 1.4 CISS: seletividade de spin induzida por quiralidade: **estabelecido** como efeito; mecanismo teórico **em aberto**

- Ray et al. (1999, *Science* 283:814): elétrons atravessando camadas organizadas de moléculas **quirais** (com "mão", como hélices) são filtrados conforme o spin.
- Göhler et al. (2011, *Science* 331:894): elétrons que atravessam DNA de fita dupla saem com até **60% de polarização de spin**, sem nenhum ímã.
- Mishra et al. (2013, *PNAS* 110:14872): o mesmo ocorre numa proteína em sua membrana nativa (bacteriorrodopsina).
- Kumar et al. (2017, *PNAS* 114:2474): quando a carga de uma molécula quiral se redistribui, os spins se polarizam junto. A energia dessa contribuição pode ser **comparável à energia térmica**, o que daria relevância biológica.
- Banerjee-Ghosh et al. (2018, *Science* 360:1331): moléculas quirais (aminoácidos, peptídeos, oligonucleotídeos) aderem a superfícies ferromagnéticas em **velocidades diferentes conforme a direção da magnetização**. A quiralidade se acopla ao spin a ponto de separar enantiômeros.
- Revisões: Naaman & Waldeck (2012, *J. Phys. Chem. Lett.* 3:2178); Naaman, Paltiel & Waldeck (2019, *Nat. Rev. Chem.* 3:250); Bloom et al. (2024, *Chem. Rev.* 124:1950). A magnitude observada costuma superar o que as teorias atuais explicam. O "porquê" segue em aberto.

**O que isso resolveu:** o spin **pode** ser polarizado em matéria biológica à temperatura ambiente sem campo magnético, desde que haja um **elemento estrutural seletivo** (quiralidade) e **transporte de carga** passando por ele.

### 1.5 Coerência quântica na fotossíntese: **controverso, com o pêndulo voltado contra a versão forte**

- Engel et al. (2007, *Nature* 446:782): sinais de batimento em espectroscopia 2D no complexo FMO, interpretados como coerência eletrônica de vida longa em transferência de energia [corrigido na verificação: a duração estava como "~1 ps" aqui e "1,5 ps" no R5, uma inconsistência interna. O valor exato relatado por Engel et al. e a temperatura (criogênica): **não confirmados**. Use "centenas de femtossegundos a ~1 ps" até conferir no artigo]. Isso gerou enorme entusiasmo.
- Teorias de "transporte assistido pelo ruído" (Plenio & Huelga, 2008, *New J. Phys.* 10:113019; Mohseni et al., 2008, *J. Chem. Phys.* 129). Um pouco de ruído ambiental **aumenta** a eficiência do transporte, de ~70% para ~99% no FMO segundo Mohseni et al. Essa parte teórica é sólida.
- Duan et al. (2017, *PNAS* 114:8493): reanálise com dados e teoria. A decoerência eletrônica ocorre em **~60 fs**, não em 1,5 ps. Os sinais longos eram principalmente **vibracionais**. Título do artigo: "Nature does not rely on long-lived electronic quantum coherence for photosynthetic energy transfer".
- Cao et al. (2020, *Sci. Adv.* 6:eaaz4888), "Quantum biology revisited": revisão de consenso que reinterpreta os sinais de coerência.

**Lição de método:** um sinal empolgante encolheu quando instrumentos e análises melhoraram. Foi a mesma trajetória do PEAR com o PortREG.

### 1.6 Ordens de grandeza (cálculo próprio, constantes padrão)

| Grandeza | Valor | Comentário |
|---|---|---|
| Energia Zeeman de um elétron em 50 µT (μ_B·B) | ~2,9 × 10⁻⁹ eV | campo terrestre |
| Energia térmica kT a 300 K | ~2,6 × 10⁻² eV | |
| Razão Zeeman/térmica | **~1 × 10⁻⁷** | por isso só mecanismos **cinéticos** (par radical) "enxergam" campos fracos |
| Frequência de Larmor do elétron em 50 µT | **~1,40 MHz** | faixa usada nos testes de RF das aves |
| Campo para o elétron ressoar a **7,83 Hz** | **~0,28 nT** | ~180 000 vezes menor que o campo da Terra |
| Campo para o próton ressoar a 7,83 Hz | ~0,18 µT | também incompatível com o ambiente, que tem ~50 µT |
| Coerência de spin do par radical da ave | 2-10 µs | Kobylkov et al. 2019 |
| Teto do efeito de 1 µT (50/60 Hz) num par radical | ≤ 1 × 10⁻⁵ no rendimento | Hore 2019 |
| Efeito PEAR declarado | ~1 × 10⁻⁴ bit/bit | valor do próprio projeto (doc 4/7) |
| Magnetorresistência clássica do silício em 50 µT, (μ·B)² com μ≈0,14 m²/V·s | ~5 × 10⁻¹¹ | o BC547 é praticamente **cego** a campos da ordem do terrestre |
| Desvio de tensão de entrada que gera ΔP = 1e-4 num comparador com ruído gaussiano σ | **ΔV ≈ 2,5 × 10⁻⁴ · σ** | com σ = 50 mV, dá ~12 µV |
| Decoerência em microtúbulos | 10⁻¹³ a 10⁻²⁰ s (Tegmark 2000) contra 10⁻⁵ a 10⁻⁴ s (Hagan, Hameroff & Tuszynski 2002) | discordância de ~10 ordens de grandeza |

### 1.7 Microtúbulos e Orch-OR: **controverso / especulativo** no núcleo, com dados parciais novos

- Hameroff & Penrose (2014, *Phys. Life Rev.* 11:39): a consciência surgiria de colapsos objetivos (redução orquestrada) de superposições quânticas em microtúbulos dos neurônios.
- **Contra:** Tegmark (2000, *Phys. Rev. E* 61:4194) calculou decoerência entre 10⁻¹³ e 10⁻²⁰ s, muito mais rápida que a dinâmica neural (1-100 ms). Donadi et al. (2021, *Nature Physics* 17:74) testaram no subsolo do Gran Sasso a versão mais simples, sem parâmetros livres, do colapso gravitacional de Diósi-Penrose e a desfavoreceram. Isso atinge um pilar físico do Orch-OR, embora não o modelo todo.
- **A favor (parcial):** Hagan, Hameroff & Tuszynski (2002, *Phys. Rev. E* 65:061901) refazem a conta e chegam a 10⁻⁵-10⁻⁴ s. Kalra et al. (2023, *ACS Cent. Sci.* 9:352) estudam a migração de energia eletrônica em microtúbulos; o efeito de anestésicos sobre ela é **[detalhes não confirmados]**. Babcock et al. (2024, *J. Phys. Chem. B* 128:4035) relatam superradiância ultravioleta em redes de triptofano. Khan et al. (2024, *eNeuro* 11) mostraram que ratos tratados com epotilona B, que estabiliza microtúbulos, demoraram em média **69 s a mais** para perder a consciência sob isoflurano (d de Cohen = 1,9) [números não reconferidos na verificação: o site do periódico bloqueou o acesso].
- **Spin e anestesia:** Li et al. (2018, *Anesthesiology* 129:271): isótopos de xenônio **com spin nuclear** (¹²⁹Xe, ¹³¹Xe) foram **menos anestésicos** em camundongos que os sem spin (¹³²Xe, ¹³⁴Xe), com DE50 de 99-105% contra 70-72% [números não reconferidos na verificação: PubMed e o site do periódico bloquearam o acesso]. A polarizabilidade é idêntica entre eles. Ettenberg et al. (2020, *Pharmacol. Biochem. Behav.* 190:172875) relatam efeitos diferentes de isótopos de lítio num modelo de mania. Fisher (2015, *Ann. Phys.* 362:593) propôs que **spins nucleares** de fósforo poderiam guardar informação quântica no cérebro. Tudo isso é **controverso**, com poucos estudos e replicação limitada.

**O que isso resolveu:** nada de definitivo sobre consciência. Mas há **um** fio de evidência experimental, pequeno e não consolidado, de que o **spin nuclear** muda algo no estado de consciência (xenônio). É o único ponto em que "spin" e "consciência" se tocam com dados.

---

## 2. Respostas transferíveis

### R1. Use o "teste diagnóstico" das aves: cada mecanismo deixa uma impressão digital diferente

- **(a) O que foi feito lá.** Ninguém "viu" o par radical dentro da ave. O mecanismo foi **diagnosticado pelas previsões que só ele faz**: sensível a RF em MHz e insensível a kHz (Ritz 2004; Kobylkov 2019), com corte perto de 116 MHz (Leberecht 2023), dependente do ângulo com o campo e eliminado por blindagem aterrada (Engels 2014). Foram previsões **quantitativas** e **arriscadas**, que poderiam ter dado errado.
- **(b) Analogia.** O projeto também não vai "ver" a consciência agindo. O que ele pode fazer é colocar a T.R.I. em versões rivais, cada uma com uma impressão digital:
  - **T.R.I.-spin**, a versão literal do doc 3 (a vontade como "campo magnético sutil"): prevê efeito que **depende da sensibilidade magnética do transdutor**, que aparece num **magnetômetro**, que é **anulado por XOR** e que muda com blindagem magnética.
  - **T.R.I.-informacional**, a leitura de Jung, Bohm e Bancel já mapeada em `pensadores/`: prevê efeito **igual em bits** em qualquer fonte, inclusive em fonte cega a spin, **sobrevivendo ao XOR** e sem sinal no magnetômetro.
- **(c) Como aplicar.**
  1. **Teoria:** reescrever a seção de mecanismo da T.R.I. como **duas hipóteses concorrentes** e uma tabela de previsões (quadro abaixo), pré-registradas.
  2. **Hardware:** acrescentar um **magnetômetro de 3 eixos** (módulo I²C barato, como LIS3MDL, MMC5603 ou QMC5883L; a resolução de cada um deve ser conferida no datasheet **[não confirmado]**) dentro da gaiola, gravando junto com o REG.
  3. **Análise:** gravar o **valor bruto do ADC** (12 bits) **e** o bit após XOR, e analisar os dois fluxos. Um efeito tipo força aparece no bruto e some no XOR. Um efeito informacional aparece no XOR.
  4. **Protocolo:** incluir o fator **gaiola aterrada contra não aterrada**, sorteado, à moda de Engels 2014. Serve como controle de artefato de RF e como teste da T.R.I.-spin.
- **(d) Confiança:** o **método** (diagnóstico por previsões discriminantes) é **estabelecido**. A aplicação à T.R.I. é **especulativa**, mas é o que torna a teoria testável.

| Previsão | T.R.I.-spin | T.R.I.-informacional | Artefato físico |
|---|---|---|---|
| Efeito no fluxo bruto do ADC | sim | pode ou não | sim |
| Efeito após XOR | **não** | **sim** | não |
| Sinal no magnetômetro em HI vs LO | **sim** | não | talvez (operador, celular) |
| Escala com a sensibilidade magnética da fonte | **sim** | **não** (igual em bits) | sim |
| Muda com gaiola aterrada | sim | não | sim |

### R2. Calibre o REG como os químicos de spin calibram um sensor: meça a suscetibilidade e expresse qualquer efeito em "µT-equivalente" e "µV-equivalente"

- **(a) O que foi feito lá.** A química de spin sempre trabalha com **curvas de resposta**: rendimento em função do campo B, com controle positivo (campo conhecido aplicado). Foi assim que Hore (2019) chegou a um número duro, ≤ 1e-5 por µT a 50 Hz, e que Maeda (2008) provou que uma reação responde a ≤ 50 µT.
- **(b) Analogia.** O REG é um transdutor com sensibilidades desconhecidas a campo magnético, temperatura, tensão de alimentação e luz. Sem conhecê-las, um desvio de 1e-4 não tem tradução física. Pela conta da seção 1.6, um desvio de **~12 µV** na entrada do comparador já produziria ΔP = 1e-4 (com σ = 50 mV). Isso é minúsculo, e qualquer artefato chega lá.
- **(c) Como aplicar.**
  1. **Ensaio de suscetibilidade, antes de qualquer sessão com operador.** Ligar a bobina já planejada em **corrente contínua conhecida**, ou usar um ímã a distância medida, conferindo o campo com o magnetômetro. Medir ΔP(1) e Δ(média do ADC) por µT. Repetir com temperatura (±2 °C), tensão de alimentação (±10 mV) e luz ambiente. Resultado: uma matriz **G** (coeficientes de transdução).
  2. **Controle positivo de ponta a ponta (spike-in).** Injetar por divisor resistivo, em sessões sorteadas e cegas para o analista, um desvio conhecido de ~10-20 µV na entrada do comparador. O pipeline de análise tem de **detectar** esse desvio com o N planejado. Se não detecta um efeito físico do tamanho do PEAR, também não detectaria o efeito real. O mesmo teste mostra, na prática, que o **XOR apaga** um viés físico (o argumento de Bancel, já citado em `pensadores/ciencia.md`).
  3. **Teoria.** Definir um termo mensurável para a T.R.I. Se um efeito de intenção ΔP aparecer, ele corresponde a um campo equivalente **B_eq = ΔP / G_B**. Se B_eq passar de poucos µT, a T.R.I.-spin prevê que o magnetômetro **veja** algo. Se não vir, a versão spin cai e a informacional ganha força.
  4. **Bobina de 7,83 Hz.** As contas da seção 1.6 mostram que 7,83 Hz **não é ressonância de spin** de nada no ambiente de 50 µT: o elétron precisaria de ~0,28 nT, e o próton de ~0,18 µT. A bobina deve ser tratada como **fator ambiental do operador** (estado psicofisiológico), não como "sintonia" do transdutor. E sua suscetibilidade **G_B** em 7,83 Hz tem de ser medida, porque é o principal candidato a artefato (Mapa, seção 4.3.5).
- **(d) Confiança:** calibração e controle positivo são **estabelecidos** em qualquer ciência experimental. B_eq como variável da T.R.I. é proposta minha: **especulativo**, mas operacional.

### R3. Se quiser testar "spin" de verdade, o transdutor precisa ter um elemento seletivo de spin, e o BC547 não tem

- **(a) O que foi feito lá.** Em todos os casos em que o spin faz diferença em temperatura ambiente, há um **elemento seletivo** que converte spin em química ou em corrente: o par radical com coerência de µs (criptocromo), uma estrutura quiral (CISS: DNA, bacteriorrodopsina) ou um semicondutor orgânico (OMAR). No silício cristalino em avalanche, a multiplicação por ionização de impacto não seleciona spin, e a magnetorresistência clássica em 50 µT é ~1e-11.
- **(b) Analogia.** O doc 3 aposta num "acoplamento spin-elétrico" dentro de um BC547. A biologia quântica mostra que o problema não é a energia ser pequena (as aves lidam com 1e-7 kT). O problema é que **sem seletor de spin, uma mudança de spin não vira mudança de corrente**. Pela própria lógica da T.R.I.-spin, o BC547 seria um **mau** receptor.
- **(c) Como aplicar.**
  1. **Hardware, canal B "sensível a spin":** um segundo canal com um transdutor que sabidamente responde a spin em campos de mT, como um **OLED** (efeito OMAR) ou um sensor magnetorresistivo de tunelamento (TMR/GMR). O primeiro passo é demonstrar o controle positivo: um ímã de mT a distância medida muda a corrente do OLED ou a saída do TMR de forma clara. Só depois esse canal entra nas sessões.
  2. **Protocolo:** rodar o **canal A (BC547, cego a spin)** e o **canal B (sensível a spin)** ao mesmo tempo, na mesma sessão e com a mesma intenção. A T.R.I.-spin prevê efeito maior em B, proporcional a G_B. A T.R.I.-informacional prevê o mesmo efeito em bits nos dois (o PEAR afirmava que o efeito independia da fonte, o que já pende para o lado informacional). [corrigido na verificação, no TXT 04: o PEAR diz que fontes **físicas** diferentes (diodo, cascata mecânica, híbrido) deram magnitudes "comparáveis", mas as fontes **totalmente determinísticas** (pseudoaleatórias) deram **nulo**. Logo o PEAR não diz "independe da fonte"; diz "independe do tipo de fonte física, mas exige algum elemento físico aleatório".]
  3. **Teoria (CISS):** se a T.R.I. quiser um ponto de contato biológico plausível do lado do **operador**, o candidato com dados é o CISS: a quiralidade das biomoléculas polariza spin sem ímã (Göhler 2011; Kumar 2017). Isso dá uma hipótese **formulável** ("estados do operador alteram a polarização de spin em transporte de carga biológico"), mas **não** dá caminho para atuar a distância sobre um transistor.
- **(d) Confiança:** que spin só importa com seletor é **estabelecido** na química de spin. OMAR e CISS como efeitos também são **estabelecidos**. O uso de canal duplo para discriminar hipóteses é **especulativo**, mas barato e decisivo.

### R4. Ruído não é só inimigo: ajuste o regime de ruído do REG (ressonância estocástica e transporte assistido pelo ruído)

- **(a) O que foi feito lá.** Na fotossíntese, a teoria mostra que um nível ótimo de ruído ambiental **aumenta** a eficiência do transporte (Plenio & Huelga 2008; Mohseni et al. 2008). Na neurobiologia, a **ressonância estocástica**: o ruído na medida certa melhora a detecção de sinais fracos (Benzi et al. 1981; Douglass et al. 1993, *Nature* 365:337, em mecanorreceptores de lagostim).
- **(b) Analogia.** O REG é um detector de limiar (comparador) sobre ruído. Para um viés físico pequeno, a sensibilidade em bits é ΔP ≈ ΔV / (σ√2π): **quanto menor o ruído σ, maior o efeito em bits** de um mesmo empurrão físico. Para um efeito informacional, σ não deveria importar.
- **(c) Como aplicar.**
  1. **Hardware:** deixar o ganho do amplificador do ruído (ou o limiar) **ajustável** e registrar σ em cada sessão.
  2. **Protocolo:** incluir 2 ou 3 níveis de σ como fator sorteado e pré-registrado.
  3. **Análise:** testar se o efeito escala com 1/σ (assinatura de força) ou é constante (assinatura informacional). É mais um discriminador no espírito de R1.
- **(d) Confiança:** ressonância estocástica e transporte assistido pelo ruído são **estabelecidos**. A aplicação ao REG como teste de mecanismo é **especulativa**.

### R5. A lição da fotossíntese: sinais empolgantes encolhem com instrumento melhor; projete para o encolhimento

- **(a) O que foi feito lá.** De "coerência eletrônica de longa duração" (Engel 2007; valor de "1,5 ps" [corrigido na verificação: não confirmado; ver 1.5]) para "decoerência em 60 fs; o sinal era vibracional" (Duan 2017). A comunidade só chegou lá separando **assinaturas** (eletrônica contra vibracional), não discutindo interpretações.
- **(b) Analogia.** O PEAR passou de efeito na média para "anomalias estruturais" depois do PortREG (Mapa, seção 4.2). É o mesmo padrão.
- **(c) Como aplicar.** Para cada sinal que aparecer, listar **antes** quais artefatos produzem a mesma assinatura (bobina no trilho, batimento DAC/ADC, Wi-Fi, temperatura) e ter um **canal de controle que só vê o artefato**: magnetômetro, termistor e monitor de tensão de alimentação gravados junto. Na prática do operador: não interpretar resultado em tempo real (Mapa, seção 4.4).
- **(d) Confiança:** **estabelecido** como lição de método.

### R6. A única ponte com dados entre spin e consciência está do lado do operador (spin nuclear e anestesia), não do transistor

- **(a) O que foi feito lá.** Isótopos de xenônio com spin nuclear anestesiam menos (Li 2018). Estabilizar microtúbulos atrasa a perda de consciência (Khan 2024). Isótopos de lítio têm efeitos diferentes (Ettenberg 2020). Há também a proposta de spins nucleares como memória quântica (Fisher 2015).
- **(b) Analogia.** Se existe "acoplamento spin-consciência", os dados atuais apontam para dentro do **organismo do operador**, não para o REG.
- **(c) Como aplicar.** Na **teoria**: deslocar o "acoplamento spin" do circuito para o operador, como hipótese especulativa separada, coerente com a recomendação de `pensadores/pontes-e-ceticos.md` (item 10) de não misturar linguagem quântica com o núcleo testável. Na **prática**: **nenhuma** manipulação farmacológica ou isotópica no operador; não é seguro nem ético. Um fator barato e inócuo é a **luz azul contra o escuro** durante a sessão, porque o criptocromo depende de luz azul. Seria um teste de "hipótese criptocromo do operador", registrado como exploratório.
- **(d) Confiança:** os dados de xenônio e microtúbulos são **controversos** (poucos estudos). A ligação com intenção sobre REG é **especulativa**.

---

## 3. Ideias de experimento novas (pequenas, baratas, com o hardware do projeto)

| # | Experimento | Custo extra estimado | O que decide |
|---|---|---|---|
| E1 | **Curva de suscetibilidade do REG:** bobina em corrente contínua (0, 5, 10, 25, 50 µT medidos), mais temperatura e tensão. Mede G_B, G_T e G_V. | módulo magnetômetro (~R$ 20-60 **[não confirmado]**) | converte qualquer efeito em µT/µV-equivalente; mostra se a bobina de 7,83 Hz é artefato |
| E2 | **Spike-in cego:** injetar ~10-20 µV conhecidos em sessões sorteadas; o analista não sabe quais. | 2 resistores e 1 pino do DAC | prova que o pipeline detecta um efeito do tamanho do PEAR e que o XOR o apaga |
| E3 | **Magnetômetro como desfecho secundário:** gravar B (3 eixos) durante HI/LO/BL. | o mesmo módulo do E1 | teste direto da frase do doc 3 ("a Vontade atua como campo magnético sutil") |
| E4 | **Canal duplo A/B:** BC547 (cego a spin) e OLED ou TMR (sensível a spin, com controle positivo de ímã), mesma sessão. | OLED discreto ou sensor TMR + amplificador (~R$ 30-80 **[não confirmado]**) | o efeito escala com G_B (spin) ou é igual em bits (informacional)? |
| E5 | **Bruto contra XOR:** analisar os dois fluxos do mesmo ADC. | zero (firmware e análise) | força contra informação (Bancel) |
| E6 | **Gaiola aterrada contra solta** (fator sorteado). | um fio e uma chave | artefato de RF e previsão da T.R.I.-spin (Engels 2014) |
| E7 | **Varredura de σ (ressonância estocástica):** 2-3 ganhos sorteados. | trimpot | escala 1/σ (força) ou constante (informação) |
| E8 | **Exploratório: luz azul contra escuro** no ambiente do operador. | LED azul | hipótese criptocromo do operador; só exploratório |

**Ordem sugerida:** E2 + E5 + E1 primeiro, ainda sem operador. São os que provam que o instrumento funciona e que dizem quanto vale um "1e-4". Depois, E3 e E6 entram como fatores e desfechos secundários do protocolo principal. E4 é o experimento de mecanismo mais forte desta frente, para a fase 2.

**Critério de fracasso pré-declarado (exemplo):** se, com N suficiente para detectar o spike-in de E2 com poder de 90%, o canal B (sensível a spin) não mostrar efeito maior que o canal A e o magnetômetro não mostrar diferença HI-LO, a **T.R.I.-spin** é considerada refutada no regime testado. A T.R.I.-informacional segue para teste próprio.

---

## 4. Referências essenciais (verificadas por DOI)

**Par radical e magnetorrecepção**
- Wiltschko, W. & Wiltschko, R. (1972). Magnetic compass of European robins. *Science* 176:62-64. doi:10.1126/science.176.4030.62
- Ritz, T., Adem, S. & Schulten, K. (2000). A model for photoreceptor-based magnetoreception in birds. *Biophys. J.* 78:707-718. doi:10.1016/S0006-3495(00)76629-X
- Ritz, T. et al. (2004). Resonance effects indicate a radical-pair mechanism for avian magnetic compass. *Nature* 429:177-180. doi:10.1038/nature02534
- Maeda, K. et al. (2008). Chemical compass model of avian magnetoreception. *Nature* 453:387-390. doi:10.1038/nature06834
- Engels, S. et al. (2014). Anthropogenic electromagnetic noise disrupts magnetic compass orientation in a migratory bird. *Nature* 509:353-356. doi:10.1038/nature13290
- Hore, P. J. & Mouritsen, H. (2016). The radical-pair mechanism of magnetoreception. *Annu. Rev. Biophys.* 45:299-344. doi:10.1146/annurev-biophys-032116-094545
- Hiscock, H. G. et al. (2016). The quantum needle of the avian magnetic compass. *PNAS* 113:4634-4639. doi:10.1073/pnas.1600341113
- Schwarze, S. et al. (2016). Weak broadband electromagnetic fields are more disruptive to magnetic compass orientation in a night-migratory songbird... *Front. Behav. Neurosci.* 10. doi:10.3389/fnbeh.2016.00055
- Mouritsen, H. (2018). Long-distance navigation and magnetoreception in migratory animals. *Nature* 558:50-59. doi:10.1038/s41586-018-0176-1
- Kobylkov, D. et al. (2019). Electromagnetic 0.1-100 kHz noise does not disrupt orientation in a night-migrating songbird implying a spin coherence lifetime of less than 10 µs. *J. R. Soc. Interface* 16:20190716. doi:10.1098/rsif.2019.0716
- Xu, J. et al. (2021). Magnetic sensitivity of cryptochrome 4 from a migratory songbird. *Nature* 594:535-540. doi:10.1038/s41586-021-03618-9
- Leberecht, B. et al. (2023). Upper bound for broadband radiofrequency field disruption of magnetic compass orientation in night-migratory songbirds. *PNAS* 120. doi:10.1073/pnas.2301153120
- Gauger, E. M. et al. (2011). Sustained quantum coherence and entanglement in the avian compass. *Phys. Rev. Lett.* 106:040503. doi:10.1103/PhysRevLett.106.040503
- Nordmann, G. C., Hochstoeger, T. & Keays, D. A. (2017). Magnetoreception: a sense without a receptor. *PLOS Biol.* 15:e2003234. doi:10.1371/journal.pbio.2003234

**Química de spin e campos fracos**
- Steiner, U. E. & Ulrich, T. (1989). Magnetic field effects in chemical kinetics and related phenomena. *Chem. Rev.* 89:51-147. doi:10.1021/cr00091a003
- Hore, P. J. (2019). Upper bound on the biological effects of 50/60 Hz magnetic fields mediated by radical pairs. *eLife* 8:e44179. doi:10.7554/eLife.44179
- Zadeh-Haghighi, H. & Simon, C. (2022). Magnetic field effects in biology from the perspective of the radical pair mechanism. *J. R. Soc. Interface* 19:20220325. doi:10.1098/rsif.2022.0325
- Wang, C. X. et al. (2019). Transduction of the geomagnetic field as evidenced from alpha-band activity in the human brain. *eNeuro* 6. doi:10.1523/ENEURO.0483-18.2019
- Mermer, Ö. et al. (2005). Large magnetoresistance in nonmagnetic π-conjugated semiconductor thin film devices. *Phys. Rev. B* 72:205202. doi:10.1103/PhysRevB.72.205202
- Nguyen, T. D. et al. (2010). Isotope effect in spin response of π-conjugated polymer films and devices. *Nature Materials* 9:345-352. doi:10.1038/nmat2633

**CISS**
- Ray, K. et al. (1999). Asymmetric scattering of polarized electrons by organized organic films of chiral molecules. *Science* 283:814-816. doi:10.1126/science.283.5403.814
- Göhler, B. et al. (2011). Spin selectivity in electron transmission through self-assembled monolayers of double-stranded DNA. *Science* 331:894-897. doi:10.1126/science.1199339
- Naaman, R. & Waldeck, D. H. (2012). Chiral-induced spin selectivity effect. *J. Phys. Chem. Lett.* 3:2178-2187. doi:10.1021/jz300793y
- Mishra, D. et al. (2013). Spin-dependent electron transmission through bacteriorhodopsin embedded in purple membrane. *PNAS* 110:14872-14876. doi:10.1073/pnas.1311493110
- Kumar, A. et al. (2017). Chirality-induced spin polarization places symmetry constraints on biomolecular interactions. *PNAS* 114:2474-2478. doi:10.1073/pnas.1611467114
- Banerjee-Ghosh, K. et al. (2018). Separation of enantiomers by their enantiospecific interaction with achiral magnetic substrates. *Science* 360:1331-1334. doi:10.1126/science.aar4265
- Naaman, R., Paltiel, Y. & Waldeck, D. H. (2019). Chiral molecules and the electron spin. *Nat. Rev. Chem.* 3:250-260. doi:10.1038/s41570-019-0087-1
- Bloom, B. P. et al. (2024). Chiral induced spin selectivity. *Chem. Rev.* 124:1950-1991. doi:10.1021/acs.chemrev.3c00661

**Fotossíntese e ruído**
- Engel, G. S. et al. (2007). Evidence for wavelike energy transfer through quantum coherence in photosynthetic systems. *Nature* 446:782-786. doi:10.1038/nature05678
- Plenio, M. B. & Huelga, S. F. (2008). Dephasing-assisted transport: quantum networks and biomolecules. *New J. Phys.* 10:113019. doi:10.1088/1367-2630/10/11/113019
- Mohseni, M. et al. (2008). Environment-assisted quantum walks in photosynthetic energy transfer. *J. Chem. Phys.* 129. doi:10.1063/1.3002335
- Duan, H.-G. et al. (2017). Nature does not rely on long-lived electronic quantum coherence for photosynthetic energy transfer. *PNAS* 114:8493-8498. doi:10.1073/pnas.1702261114
- Cao, J. et al. (2020). Quantum biology revisited. *Sci. Adv.* 6:eaaz4888. doi:10.1126/sciadv.aaz4888
- Benzi, R., Sutera, A. & Vulpiani, A. (1981). The mechanism of stochastic resonance. *J. Phys. A* 14:L453-L457. doi:10.1088/0305-4470/14/11/006
- Douglass, J. K. et al. (1993). Noise enhancement of information transfer in crayfish mechanoreceptors by stochastic resonance. *Nature* 365:337-340. doi:10.1038/365337a0

**Microtúbulos, Orch-OR, spin e consciência**
- Tegmark, M. (2000). Importance of quantum decoherence in brain processes. *Phys. Rev. E* 61:4194-4206. doi:10.1103/PhysRevE.61.4194
- Hagan, S., Hameroff, S. R. & Tuszynski, J. A. (2002). Quantum computation in brain microtubules: decoherence and biological feasibility. *Phys. Rev. E* 65:061901. doi:10.1103/PhysRevE.65.061901
- Hameroff, S. & Penrose, R. (2014). Consciousness in the universe: a review of the "Orch OR" theory. *Phys. Life Rev.* 11:39-78. doi:10.1016/j.plrev.2013.08.002
- Fisher, M. P. A. (2015). Quantum cognition: the possibility of processing with nuclear spins in the brain. *Ann. Phys.* 362:593-602. doi:10.1016/j.aop.2015.08.020
- Li, N. et al. (2018). Nuclear spin attenuates the anesthetic potency of xenon isotopes in mice. *Anesthesiology* 129:271-277. doi:10.1097/ALN.0000000000002226
- Ettenberg, A. et al. (2020). Differential effects of lithium isotopes in a ketamine-induced hyperactivity model of mania. *Pharmacol. Biochem. Behav.* 190:172875. doi:10.1016/j.pbb.2020.172875
- Donadi, S. et al. (2021). Underground test of gravity-related wave function collapse. *Nature Physics* 17:74-78. doi:10.1038/s41567-020-1008-4
- Kalra, A. P. et al. (2023). Electronic energy migration in microtubules. *ACS Cent. Sci.* 9:352-361. doi:10.1021/acscentsci.2c01114
- Babcock, N. S. et al. (2024). Ultraviolet superradiance from mega-networks of tryptophan in biological architectures. *J. Phys. Chem. B* 128:4035-4046. doi:10.1021/acs.jpcb.3c07936
- Khan, S. et al. (2024). Microtubule-stabilizer epothilone B delays anesthetic-induced unconsciousness in rats. *eNeuro* 11. doi:10.1523/ENEURO.0291-24.2024

**Contexto PK/REG (já no projeto)**
- Bösch, H., Steinkamp, F. & Boller, E. (2006). Examining psychokinesis: the interaction of human intention with random number generators. A meta-analysis. *Psychol. Bull.* 132:497-523. doi:10.1037/0033-2909.132.4.497

---

## Verificação (verificador adversarial, 11/12/2026)

**Confirmado**
- Hore (2019, *eLife*): teto de 10 ppm para o efeito de 1 µT ELF sobre o rendimento de um par radical (lido no PDF).
- Todas as contas da tabela 1.6, refeitas à mão:
  - μ_B·B em 50 µT = 2,9 × 10⁻⁹ eV; kT = 0,026 eV; razão ~1 × 10⁻⁷;
  - Larmor do elétron em 50 µT = 1,40 MHz;
  - 7,83 Hz exige 0,28 nT (elétron) e 0,18 µT (próton);
  - ΔV = 1e-4·σ/φ(0) ≈ 2,5 × 10⁻⁴ σ, ou seja, 12,5 µV com σ = 50 mV.
  - As conclusões que dependem delas (7,83 Hz não é ressonância de spin; o spike-in de ~10–20 µV equivale ao efeito PEAR) ficam de pé.
- A sobreposição de "estabelecido" para o mecanismo de par radical e "controverso" para xenônio e microtúbulos está bem graduada.

**Corrigido**
- Engel (2007): a duração da coerência estava inconsistente dentro do próprio arquivo (~1 ps em 1.5; 1,5 ps no R5). Ficou marcada como não confirmada.
- R3: "o PEAR afirmava que o efeito independia da fonte" foi trocado pelo que o TXT 04 diz de fato. As fontes físicas são comparáveis; as **determinísticas deram nulo**.

**Não verificado**
- Os números de Li 2018 (DE50), Khan 2024 (69 s; d = 1,9), Kalra 2023 e Engels 2014 ("1000 vezes abaixo da OMS"), a magnitude do OMAR, Babcock 2024 e os preços dos módulos.

**Pontos adversariais que mudam a leitura do R1 e do R3**
1. **O dado do próprio PEAR já pesa contra a T.R.I.-spin, pelo critério deste arquivo.**
   - O REG de referência do PEAR contava os pulsos contra um gabarito alternado `+,−,+,−`, o que equivale a um XOR (TXT 04).
   - A tabela do R1 diz que a T.R.I.-spin prevê **nenhum efeito depois do XOR**.
   - Se o efeito do PEAR é real, ele já sobreviveu a um XOR, e isso é a assinatura que o arquivo atribui à versão "informacional".
   - Ou a T.R.I.-spin está em tensão com os dados que o projeto usa como base, ou a previsão "some no XOR" precisa ser refinada. Um efeito que alterne em fase com a máscara sobreviveria (ver o R2 de `fonte-de-aleatoriedade-e-sensores.md`).
   - Vale declarar isso antes do E5.
2. **A coluna "T.R.I.-informacional" prevê "efeito em qualquer fonte", mas o PEAR relatou nulo em fonte determinística.**
   - Então nem a versão informacional, como foi escrita, bate com o PEAR.
   - A versão compatível com o PEAR seria "efeito em qualquer fonte **com indeterminação física**, inclusive depois do XOR".
   - Isso é testável no E1 de `fonte-de-aleatoriedade-e-sensores.md`.
3. **Canal duplo (E4).**
   - O OLED e o TMR respondem a campos de **mT**. O controle positivo com ímã prova que o sensor funciona em mT, não que ele seria mais sensível a um "campo de intenção" de µT ou menos.
   - Pelo teto de Hore, nenhum transdutor químico ou orgânico conhecido amplifica 1 µT acima de ~10 ppm.
   - O E4 continua barato e válido como discriminador, mas o critério de fracasso precisa dizer **qual razão de sensibilidade entre os canais A e B** é esperada. Sem isso, um nulo em B não refuta nada.
