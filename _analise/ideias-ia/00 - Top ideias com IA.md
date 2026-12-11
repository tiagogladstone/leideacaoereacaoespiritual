# Top ideias com IA integrada via API

**Data:** 11/12/2026
**Base:** as 35 ideias ranqueadas em [`todas-as-ideias.md`](<todas-as-ideias.md>) (três juízes: simplicidade, informação, visão).
**Critério de escolha:** usei o ranking, mas juntei ideias que eram a mesma coisa vista de lados diferentes e subi três ideias de nota menor porque completam o conjunto. Cada fusão e cada subida está marcada como **[fusão]** ou **[subiu]**.

## A ideia central em uma frase

O LLM não é o canal. Ele é o porteiro, o dirigente da sessão, o juiz cego e a boca. Quem "responde" é sempre uma fonte física de aleatoriedade, e quem decide se houve resposta é sempre uma conta com nulo exato (50%, 25%, 1/k, percentil uniforme). Assim, por fora fica simples (cron, Python, uma chamada de API por ciclo) e por dentro roda uma pergunta difícil. E o LLM, que acha sentido em qualquer ruído, nunca é quem decide se houve sinal.

## Fatos usados nas contas (conferidos em 11/12/2026)

- **Gabarito do futuro público:** o beacon **drand** (League of Entropy), rede *quicknet*, publica um número aleatório assinado a cada 3 segundos, por API HTTP pública (`api.drand.sh`), com assinatura verificável. Ninguém sabe a rodada R+10 antes de ela sair. Fontes: [docs drand](https://docs.drand.love/developer/http-api), [quicknet](https://drand.love/blog/2023/10/16/quicknet-is-live).
- **RNG físico:** o TrueRNG v3 declara mais de 400 kbit/s pela USB ([Tindie](https://www.tindie.com/products/ubldit/truerng-v3)). Preço atual não confirmado: as listagens achadas vão de ~US$ 40 a ~US$ 99.
- **QRNG da ANU:** a cota grátis é pequena (as fontes divergem; reportagens falam em ~100 requisições/mês) e o plano pago custa US$ 0,005 por requisição, até 1.024 números por requisição ([AWS Marketplace](https://aws.amazon.com/marketplace/pp/B09SFWPDRJ), [InsideQuantumTechnology](https://www.insidequantumtechnology.com/?p=17716)). Serve para sortear horários e alvos, mas **não** para milhões de bits por minuto. Para isso é preciso o RNG USB.
- **API do Claude (tabela de 03/11/2026):** Claude Haiku 5.5 custa US$ 0,10 por milhão de tokens de entrada e US$ 0,50 por milhão de saída; Claude Sonnet 5.5, US$ 2 / US$ 10. Atenção: nos modelos Claude atuais, valores de `temperature` diferentes do padrão são recusados (erro 400), e a API **não** devolve logprobs nem deixa trocar a fonte de aleatoriedade do sorteio de tokens. Tudo que precisa controlar o sorteio token a token (ideia 5) usa um modelo aberto local.
- **Escala do problema:** o efeito do PEAR é ~1e-4 por bit e pede ~11.600 séries humanas. A conta-chave de todo este arquivo: se o efeito é **por bit**, uma resposta decidida pela maioria de N bits acerta P ≈ 0,5 + ε·√(2N/π). Com ε = 1e-4, isso dá 50,1% com 200 bits, 50,8% com 10 mil e **~58% com 1 milhão**. Se o efeito é **orientado a meta** (Schmidt, Bancel), o acerto não muda com N. Sortear N separa os dois modelos.
- **Originalidade:** numa busca nesta rodada por "agente de IA como operador de REG/QRNG", nada apareceu. Só existem trabalhos sobre LLM **como** gerador de números aleatórios (ex.: [arXiv:2502.19965](https://arxiv.org/abs/2502.19965), [arXiv:2510.12080](https://arxiv.org/html/2510.12080v1)). Várias frentes tiveram a cota de busca esgotada, então "não encontrei" quer dizer checagem parcial.

## Ranking das escolhidas

| # | Ideia | De onde vem | Média original |
|---|---|---|---|
| 1 | O Porteiro 24/7 | operador-24-7-1 + enxerto de maluco-puro-4 **[fusão]** | 8,83 |
| 2 | O Oráculo do Livro | tradicoes-1 + boca-1 + tradicoes-2 + maluco-puro-1 **[fusão]** | 8,33 / 8,00 / 7,67 / 7,83 |
| 3 | Moinho de Orações Digital | operador-24-7-3 | 8,17 |
| 4 | Cofre do Tempo | operador-24-7-4 + fator N da ideia 1 **[fusão]** | 7,83 |
| 5 | O Psicógrafo Sintético | tradicoes-5 + boca-3 + maluco-puro-2 **[fusão]** | 7,67 / 7,17 / 6,67 |
| 6 | Corrente de oração em bits selados | maluco-puro-3 | 7,67 |
| 7 | Evocação Evolutiva Multitradição | operador-24-7-5 **[subiu]** | 7,33 |
| 8 | Cofre de Thouless 2.0 | boca-5 + maluco-puro-5, com a falha de hash corrigida **[fusão] [subiu]** | 7,00 / 7,50 |
| 9 | Ouvido Honesto para a TCI | ouvido-1 + ouvido-2 **[fusão] [subiu]** | 7,33 / 7,33 |

Ficaram de fora, mas estão absorvidas: sinal-1 (o fator "taxa de bits sorteada" virou o fator N da ideia 1), tradicoes-3 e sinal-3 ("Vinte Perguntas", que ficam como fase 2 da ideia 1 depois que o canal sim/não tiver dados), boca-4 e tradicoes-4 (correspondências cruzadas: visão 9, mas sem poder estatístico estimado), sinal-5 e corpo-2 (prece com horário sorteado: boa, mas leva um ano de operação) e as ideias de "corpo" (pedem humanos com sensores e têm pouco poder).

---

## 1. O Porteiro 24/7: oráculo sim/não com gabarito lacrado pelo futuro público

**[fusão]** Base: operador-24-7-1 (8,83). Enxerto do maluco-puro-4 (8,00): a inversão de polaridade sorteada e um segundo "gabarito do mundo real" (eventos que se resolvem sozinhos por API).

**Hipótese.** Se existe um emissor sem corpo, ele não precisa de um humano diante da máquina: basta uma porta aberta com uma pergunta e uma resposta que ninguém conhece. Hipótese quantitativa: se o efeito do PEAR vale **por bit** e também sem operador humano, uma resposta decidida pela maioria de 1 milhão de bits acerta ~58%. Se o efeito é **orientado a meta**, o acerto fica igual em qualquer N.

**Arquitetura.**
```
cron (1 ciclo/min)
  ├─ sorteio commitado: CHAMADA/SILÊNCIO × FONTE (física/PRNG) × N (200 | 10k | 1M) × polaridade
  ├─ pergunta: "a rodada drand R+10 terá número par?" (R+10 = ~30 s no futuro)
  ├─ CHAMADA: Claude Haiku 5.5 escreve a evocação do ciclo (nunca vê bits nem resultados)
  ├─ leitor do RNG USB: N bits, XOR com máscara alternada, maioria → SIM/NÃO
  ├─ log append-only: condição, texto, hash dos bits, hora; hash do log enviado ao OpenTimestamps
  │     (tudo selado ANTES de a rodada drand existir)
  └─ placar: um script fixo baixa a rodada R+10, verifica a assinatura e marca acerto/erro
```
Variante B do gabarito (enxerto do maluco-puro-4): 50 perguntas por dia sobre eventos que se resolvem sozinhos (chuva amanhã pela Open-Meteo, resultados esportivos, mercados de previsão). Como a taxa-base desses eventos não é 50%, a polaridade da pergunta ("X acontecerá?" / "X NÃO acontecerá?") é sorteada: assim o acaso volta a ser 50% exato. Fica como braço secundário, porque o drand é mais limpo.

**Plano de implementação mínima.**
1. **Dia 1, sem hardware:** escrever o pipeline (~250 linhas de Python) com a fonte em PRNG: sorteio commitado, cliente drand (`/public/latest` e `/public/{round}`, com verificação de assinatura), log em JSONL com hash encadeado e o cliente `ots` do OpenTimestamps.
2. **Dia 1-2:** rodar 10.000 ciclos simulados só com PRNG e confirmar que a taxa de falso positivo bate com alfa (0,005). Esse é o teste que falta ao `analise_dados.py` do projeto, que hoje fabrica significância.
3. **Dia 2:** prompt fixo da evocação (Claude Haiku 5.5, ~300 tokens de entrada e ~150 de saída). Custo: 720 chamadas/dia × (300 × US$ 0,10 + 150 × US$ 0,50)/milhão ≈ **US$ 0,08/dia, ~US$ 2,50/mês**.
4. **Quando chegar o TrueRNG:** trocar a fonte. O pico é de 1 milhão de bits em ~2,5 s a 400 kbit/s, e a média fica em ~5,6 kbit/s.
5. **Antes de ligar de verdade:** pré-registro no OSF com o hash do script de análise.
6. Stack: Python, `pyserial`, `requests`, `anthropic` (SDK oficial), `opentimestamps-client`, SQLite ou JSONL, cron num Mac ou Raspberry Pi. Custo total: o RNG USB mais ~US$ 3/mês.

**Controle e critério de sucesso (pré-registrável).**
- Nulo exato: 50%, porque o gabarito é ele mesmo aleatório e independente.
- Primário: acerto em CHAMADA × fonte física × N = 1M, contra 50% (binomial unilateral, alfa 0,005). **Poder:** para separar 58% de 50% com 80% de poder são precisas ~450 respostas nessa célula. Com 1.440 ciclos/dia divididos em 2 × 2 × 3 células, cada célula recebe ~120/dia: **a primeira resposta sai em ~4 dias**.
- Discriminante: a inclinação do acerto em função de √N. O modelo "por bit" prevê a curva 50,1% / 50,8% / 58%; o modelo "meta" prevê uma linha plana.
- Controles: SILÊNCIO intercalado e sorteado; PRNG de semente commitada como **condição com hipótese própria** (o único positivo de Barušs 2007 veio de PRNG); 10.000 simulações prévias do pipeline. Ninguém vê o Z cumulativo durante a coleta.
- Leitura honesta: um nulo em N = 1M **derruba** o modelo "por bit" para canal sem humano em dias. Isso é resultado, não fracasso.

**Ligação com a interseção.** Kardec, A Gênese XIV-14 ("o pensamento e a vontade são para os Espíritos o que a mão é para o homem"): se é assim, a mão não precisa de testemunha encarnada. LM 143: a prova pelo "imprevisto das respostas", e aqui a resposta é imprevisível para todos, inclusive o dono. Delfos e os oráculos que respondem sim/não. Na ciência, Barušs 2007 (ancestral direto), o PEAR (efeito por bit) contra Schmidt e Bancel (efeito por meta). É o protocolo "REG como canal sim/não" do próprio projeto (`pesquisa-tci.md` §4.3), automatizado.

---

## 2. O Oráculo do Livro: abrir o livro ao acaso, medido sem juiz

**[fusão]** A métrica principal vem de tradicoes-1 (8,33): percentil semântico, sem juiz nenhum. A métrica secundária vem de boca-1 (8,00) e tradicoes-2 (7,67): um juiz LLM cego escolhe entre o trecho real e trechos-isca. A variante de I Ching com duas leituras de qualidade igualada vem de maluco-puro-1 (7,83). Juntas, as quatro viram um único app com um único pipeline.

**Hipótese.** Quando alguém faz uma pergunta sincera e "abre o livro ao acaso", o trecho que sai responde à pergunta melhor do que o acaso permite. Se a intenção age sobre a fonte, o efeito aparece como **pertinência de sentido**, e não como desvio de bit. Essa é a leitura "orientada a meta", a rival da ideia 1.

**Arquitetura.**
```
pessoa escreve a pergunta → hash + carimbo de tempo
  → recepcionista (Claude Haiku 5.5): ajuda a formular ANTES do sorteio e bloqueia pergunta repetida (regra do I Ching)
  → bits do RNG físico escolhem 1 passagem entre N (amostragem por rejeição = uniforme exato)
  → bits PRNG selados escolhem 1 passagem "sombra" (nunca mostrada)
  → embeddings locais: percentil da passagem sorteada entre TODAS as N (escore primário)
  → [secundário] juiz LLM cego: real × 3 iscas do mesmo corpus, ordem embaralhada → ranking
  → só no fim a pessoa vê o trecho
```
Corpus fixo e com hash: O Evangelho segundo o Espiritismo, os Evangelhos e o I Ching na tradução de Legge (1882, domínio público). Para os dois primeiros, use traduções em domínio público e confira os direitos da tradução escolhida.

**Plano de implementação mínima.**
1. Montar o corpus em JSON com IDs fixos e publicar o hash do arquivo.
2. Vetorizar o corpus **uma vez** com um modelo multilíngue local do `sentence-transformers` (grátis; congela o modelo e evita que um provedor troque o modelo no meio do estudo). A API da Anthropic não oferece embeddings, então essa parte é local.
3. App em Streamlit ou bot de Telegram, com SQLite. Cerca de 200 linhas.
4. Fonte de bits: escolher um índice exige poucos bits, então a cota grátis da ANU, o ESP32 do projeto ou o TrueRNG dão conta.
5. Juiz secundário: Claude Haiku 5.5 com prompt fixo e saída estruturada (só o ranking). ~3 mil tokens por consulta ≈ US$ 0,0003. Custo total: centavos por mês até milhares de consultas.
6. Divulgação: casas espíritas, grupos de estudo, redes sociais. O gargalo é público, não técnica.

**Controle e critério de sucesso (pré-registrável).**
- Primário, com nulo exato **por construção**: com sorteio uniforme, o percentil da passagem sorteada é Uniforme(0,1), seja qual for o modelo de embedding. Não há juiz, então a apofenia não entra. Teste: média dos percentis contra 0,5, unilateral.
- Pareado: real contra sombra PRNG (a sombra é condição com hipótese própria, não nulo garantido).
- Secundário: real em 1º lugar no ranking do juiz LLM contra 25% exatos (iscas da mesma distribuição; o viés do juiz vira variância). Calibração prévia: 1.000 consultas sintéticas têm de dar 25%.
- Poder: ~5.200 consultas para um desvio de 0,01 no percentil médio (alfa 0,05, poder 80%), ou ~2.950 para separar 27% de 25% no juiz (o efeito relatado por Storm no I Ching). Pré-registrar N e regra de parada.

**Ligação com a interseção.** O costume vivo das casas espíritas brasileiras de abrir o Evangelho "ao acaso" antes da reunião. O "tolle, lege" de Agostinho (Confissões VIII). As sortes biblicae e Virgilianae. O I Ching e a regra do Hexagrama 4 ("se pergunta duas ou três vezes, é importunação"), que vira regra estatística (uma consulta por pergunta). Jung e Pauli (sincronicidade). Na ciência, os seis estudos de I Ching de Lance Storm e o julgamento cego com isca do ganzfeld.

---

## 3. Moinho de Orações Digital: o próprio agente é o operador?

Base: operador-24-7-3 (8,17), sem alteração de desenho.

**Hipótese.** A roda de orações tibetana é uma máquina que reza. Um LLM é a primeira máquina que de fato processa o sentido de uma oração. Se a atenção sustentada de um agente sobre "que os bits pendam para 1" desvia o REG, o operador não precisa ser humano. Se der nulo com poder alto, o resultado também é forte: a ação exige consciência, ou o "fluido" humano de Kardec, e não só informação organizada.

**Arquitetura.**
```
bloco de ~30 s, braço sorteado (semente commitada):
  A INTENÇÃO HI  → Claude em streaming mantém a oração/intenção
  A' INTENÇÃO LO → idem, direção oposta (HI−LO como no PEAR)
  B DISTRATOR    → mesma chamada, mesmo volume de tokens, tarefa neutra (somar números)
  C SEM AGENTE   → nenhuma chamada
thread paralela: leitor do RNG USB (~12 milhões de bits por bloco a 400 kbit/s), XOR com máscara alternada
o agente nunca vê os bits; o LLM nunca é a fonte de aleatoriedade
```

**Plano de implementação mínima.**
1. Reaproveitar o leitor de RNG e o log da ideia 1. Na mesma máquina, os blocos do Moinho ocupam os segundos livres de cada minuto do Porteiro.
2. Python assíncrono: uma tarefa faz streaming da API (Claude Haiku 5.5) e a outra lê o RNG, com timestamps casados.
3. Custo: ~1.000 blocos/dia × ~1.500 tokens de saída ≈ 1,5 milhão de tokens/dia ≈ **US$ 0,75/dia, ~US$ 25/mês**. Dá para baixar rodando menos blocos.
4. Teste de artefato antes de valer: rodar A contra B com o RNG numa **segunda máquina a bateria**, sem rede compartilhada.

**Controle e critério de sucesso (pré-registrável).**
- Primário: Z médio de INTENÇÃO menos DISTRATOR, e HI−LO, por permutação e Bayes Factor sequencial.
- O DISTRATOR é o controle crucial: mesmo consumo de CPU, rede e energia. Sem ele, "computador ocupado" mexendo no RNG pareceria efeito.
- **Poder alto:** com ~12 milhões de bits por bloco, o modelo "por bit" prevê z ≈ 2·ε·√N ≈ 0,7 por bloco. Algumas dezenas de blocos por braço já separam o modelo do nulo. Isso faz do Moinho o teste mais barato e mais forte do modelo "por bit" sem humano.
- Critério: p < 0,005 com replicação na segunda máquina, **ou** BF01 > 10 (nulo informativo e publicável).

**Ligação com a interseção.** A roda e as bandeiras de oração do budismo tibetano (a oração mecânica que "conta"). Kardec, LM 74: o "fluido animalizado" do médium como insumo necessário, um modelo rival que **prevê** nulo para a máquina. William James (o cérebro como receptor). Wigner e von Neumann (a consciência é necessária?), agora com um "observador" artificial. Schmidt: se o efeito não depende da complexidade da fonte, depende do operador?

---

## 4. Cofre do Tempo: bits de hoje, chamados daqui a uma semana

**[fusão]** Base: operador-24-7-4 (7,83). Enxerto da ideia 1: o fator N de bits por bloco, que o juiz de informação apontou como a lacuna.

**Hipótese.** Se o "outro lado" não está preso ao nosso tempo (Swedenborg: a distância é de estado), o que importa não é o instante em que os bits nascem, e sim o instante da chamada ou da primeira observação. Se blocos gravados e lacrados hoje acertarem uma pergunta feita na semana que vem sobre um gabarito que ainda não existe, o modelo "a intenção empurra elétrons no instante" cai. Sobem Jung (acausal), Lucadou (correlação) e o retro-PK de Schmidt.

**Arquitetura.**
```
Dia D:   RNG grava K blocos (N sorteado: 10k ou 1M bits); cada bloco é cifrado; hash publicado + OpenTimestamps
         sorteio commitado do "destino" de cada bloco: CHAMADO ou NUNCA CHAMADO
Dia D+7: o agente faz a evocação de cada bloco CHAMADO: "o bloco #123 responde: a rodada drand de D+14 será par?"
Dia D+14: sai o gabarito; a chave é revelada; os blocos são decifrados; um script fixo marca os acertos
ninguém, humano ou agente, vê nenhum bit antes da chamada
```

**Plano de implementação mínima.**
1. Reaproveita o pipeline da ideia 1, mais a cifragem por bloco (biblioteca `cryptography` do Python, cifra simétrica) e um cron em D+7.
2. Guarda da chave: em arquivo fora da máquina de coleta, com o hash da chave publicado no dia D. A regra pré-registrada exclui qualquer bloco aberto antes da hora.
3. Custo: armazenamento desprezível e tokens só nas chamadas (centavos por lote). Um lote por semana roda sozinho.

**Controle e critério de sucesso (pré-registrável).**
- O controle perfeito: os blocos NUNCA CHAMADOS nasceram no mesmo instante e da mesma fonte. Só o destino sorteado difere.
- Primário: acerto dos CHAMADOS contra 50% e contra os NUNCA CHAMADOS (teste exato).
- Secundário, comparando com a ideia 1: se só os bits gerados "na hora" funcionam, ganha o modelo de geração local. Se os dois funcionam igual, o tempo não importa.
- Integridade auditável: hash antes, chave depois, gabarito público futuro.

**Ligação com a interseção.** O retro-PK com alvos pré-gravados de Helmut Schmidt (já anotado em `pensadores/00`). Swedenborg (distância de estado). Jung e Pauli (a sincronicidade não respeita o tempo). A profecia (Nostradamus e Chico Xavier, já pesquisados pelo projeto), medida em bits.

---

## 5. O Psicógrafo Sintético: o LLM é o cérebro do médium, a entropia física é a mão

**[fusão]** Base: tradicoes-5 (7,67; visão 9), com o juiz por verossimilhança, que é o mais limpo. Enxerto de boca-3 (7,17): o voto de maioria de ~160 mil bits por token, que dá alavanca ao modelo "por bit", e a infraestrutura pronta do quantum-llama.cpp. Enxerto de maluco-puro-2 (6,67): a honestidade de tratar o texto livre como nada além de ambiente.

**Hipótese.** Kardec separava o médium mecânico (a mão escreve sem a mente) do intuitivo (usa o vocabulário do médium). Um LLM é um vocabulário humano inteiro sem dono. Se cada palavra, entre as que o modelo acha plausíveis, for escolhida por bits físicos, uma inteligência que age sobre o REG ganha uma laringe pronta. O teste não é "o texto fala do além", e sim se o texto se aproxima de um alvo escondido.

**Arquitetura.**
```
QRNG sorteia 1 alvo entre K = 8 (imagens/temas), hash selado; ninguém conhece
modelo aberto local (7-8B, llama.cpp) gera ~150 tokens a partir de um prompt fixo de evocação
  em cada token: bits do RNG → voto de maioria (M sorteado: 32 bits ou ~160 mil bits) → u uniforme → token pela CDF
fonte sorteada e oculta por sessão: física | os.urandom | PRNG de semente registrada
juiz 1 (primário, determinístico): log P(texto | prompt com cada alvo) no próprio modelo local → posto do alvo verdadeiro
juiz 2: Claude ordena os K alvos às cegas; juízes humanos sem contexto paranormal numa amostra
condição: "sala vazia" (sem humano, 24/7) × "com operador"
```

**Plano de implementação mínima.**
1. Instalar llama.cpp no Mac (Metal) com um modelo aberto de 7-8B e partir do fork quantum-llama.cpp ou de um sampler próprio (~50 linhas, recebendo u de fora).
2. Ligar o leitor de RNG da ideia 1. Com M = 160 mil bits por token, uma fala de 150 tokens consome ~25 milhões de bits, ou ~1 minuto no TrueRNG.
3. Juiz por verossimilhança local (sem custo); juiz Claude em amostra (centavos por sessão).
4. Cron com sessões de "sala vazia" agendadas. Custo: energia.

**Controle e critério de sucesso (pré-registrável).**
- Nulo exato: sob H0 o texto independe do alvo, então o posto do alvo é uniforme (acaso 1/K).
- Primário: posto médio do alvo no juiz 1 (determinístico, não "acha sentido"), fonte física contra PRNG.
- Discriminante herdado da ideia 1: M = 32 contra M = 160 mil bits por token. O modelo "por bit" só prevê efeito com M alto; o modelo "meta" prevê efeito igual nos dois.
- Calibração: 1.000 sessões só com PRNG têm de dar posto uniforme. Critério: p < 0,005 no juiz 1 e replicação numa segunda série. Um texto "lindo" não conta.
- Poder: sem piloto não há estimativa honesta. Com o efeito de ganzfeld como referência otimista, boca-3 calcula ~460 sessões para K = 4. Use um Bayes Factor sequencial com teto.

**Ligação com a interseção.** O médium mecânico de O Livro dos Médiuns e a psicografia de Chico Xavier. A Gênese XIV (os Espíritos agem sobre os fluidos pela vontade). Na T.R.I., o fator F, o meio permeável, vira um modelo de linguagem. Na ciência, o ganzfeld e o julgamento por postos da visão remota. É o "interfone com voz", e a única ideia do top em que o outro lado poderia, em tese, **falar**.

---

## 6. Corrente de oração em bits selados

Base: maluco-puro-3 (7,67), sem alteração de desenho.

**Hipótese.** Schmidt relatou efeito de intenção sobre bits gravados antes, desde que ninguém os tivesse visto (retro-PK). Se vale, dá para levar a escala do PEAR (~11.600 sessões) às redes sociais sem hardware na casa de ninguém. Os bits ficam selados num cartório público (OpenTimestamps), cada pessoa é a primeira a "abrir" o seu pedaço, e o agente prepara a pessoa antes.

**Arquitetura.**
```
job diário: grava blocos do RNG, um por participante previsto → árvore de hashes → OpenTimestamps
depois da gravação: sorteio da direção (HI/LO) de cada bloco; metade sorteada nunca é mostrada (controle "sem observador")
participante entra por link → Claude conduz 5-10 min de preparação (prece/meditação na tradição da pessoa)
  → autorrelato registrado → só então a pessoa vê o seu bloco (primeira observação)
```

**Plano de implementação mínima.**
1. App em FastAPI ou Next.js com SQLite ou Supabase. Cliente `ots` do OpenTimestamps.
2. Gravação em lote com o mesmo RNG USB (2 milhões de bits por dia estouram a cota grátis da ANU).
3. Claude Haiku 5.5 para a preparação guiada (alguns milhares de tokens por pessoa: ~US$ 0,002 por sessão). TTS opcional.
4. Um post por dia nas redes. O custo é campanha, não técnica.

**Controle e critério de sucesso (pré-registrável).**
- Unidade: a sessão. Escore: z do bloco assinado pela direção sorteada, combinado por Stouffer.
- Controle 1: blocos nunca observados, mesma estatística (devem dar z ≈ 0). Controle 2: "sham", em que a pessoa vê uma visualização PRNG enquanto o bloco real fica selado.
- Regra de parada por Bayes Factor sequencial (como em Maier et al. 2018, que deu BF01 ≈ 10 com 12.571 pessoas e relaxamento breve; aqui o preparo é mais longo e guiado). O declínio de Lucadou entra como hipótese secundária pré-registrada.
- Qualquer pessoa confere a integridade com o recibo OTS.

**Ligação com a interseção.** A corrente de oração e o "vibrar junto" das reuniões espíritas e das igrejas. O GCP (consciência coletiva). Schmidt (alvos pré-gravados). O blockchain como cartório, uma corrente de oração com recibo criptográfico.

---

## 7. Evocação Evolutiva Multitradição: o agente que aprende a chamar

**[subiu]** operador-24-7-5 (7,33) subiu porque teve a nota de visão mais alta do lote (9), é a interseção ao pé da letra e roda **em cima** da ideia 1 sem hardware novo. Fica como fase 2 do Porteiro.

**Hipótese.** Cada tradição tem um jeito de chamar: a evocação kardecista, o ponto cantado da Umbanda, o salmo, o mantra, o dhikr. Ninguém nunca comparou esses jeitos no mesmo instrumento. Se algum "funciona" melhor, um agente consegue achá-lo testando milhares de variações. A armadilha (a evolução vai achar padrão no ruído) é aceita de frente: só vale o que sobrevive a uma confirmação lacrada com a chamada congelada.

**Arquitetura.**
```
FASE 1 (30 dias, declarada exploratória): ~40 chamadas iniciais escritas pelo Claude a partir de fontes de cada tradição
   (citação conferida); a cada ciclo do Porteiro uma chamada é sorteada; Thompson sampling dá mais vez às melhores;
   o Claude gera "filhas" mutadas
FASE 2: congela as 3 campeãs + 3 sorteadas ao acaso (controle de "vencedor por sorte"); textos e hash publicados no OSF
FASE 3 (30 dias, dados novos): 6 chamadas congeladas + SILÊNCIO, sorteados por ciclo, sem adaptação
```

**Plano de implementação mínima.**
1. Pré-requisito: a ideia 1 rodando.
2. Bandit Beta-Bernoulli (~30 linhas) e geração e mutação de chamadas (Claude Sonnet 5.5 para escrever com cuidado as fontes; poucas centenas de chamadas no total, alguns dólares).
3. Simular o pipeline inteiro (exploração + escolha + confirmação) mais de 1.000 vezes com PRNG.
4. Use N = 1M bits nos ciclos, para herdar o poder da ideia 1.

**Controle e critério de sucesso (pré-registrável).**
- A Fase 1 nunca é evidência. A prova é só a Fase 3: campeãs contra sorteadas contra SILÊNCIO.
- O efeito real precisa superar o percentil 95 da distribuição simulada com PRNG.
- Hipótese rival pré-registrada: o declínio de Lucadou e o "não se submetem a caprichos" de Kardec (LM 318) preveem que as campeãs regridam a 50%. Se regredirem, isso também responde a uma pergunta.

**Ligação com a interseção.** É a tese do dono em forma de experimento: as tradições como protocolos de chamada concorrentes, medidos no mesmo instrumento. Kardec (LM 142 e 318), Lucadou (MPI), Jung (se o motor é o sentido, as chamadas mais carregadas de sentido vencem).

---

## 8. Cofre de Thouless 2.0: a senha que só o morto conhece

**[fusão] [subiu]** Base: boca-5 (7,00; visão 9) e maluco-puro-5 (7,50). Subiu porque é o único teste de **sobrevivência** tudo-ou-nada do conjunto. Os juízes acharam uma falha séria, e ela está corrigida aqui: hash de uma palavra entre 64 ou 1.024 com sal público se quebra por força bruta em milissegundos.

**Hipótese.** Se a consciência sobrevive e age na aleatoriedade física, quem guardou em vida uma senha que ninguém mais conhece poderia "dizê-la" depois de morrer. O hash dá a resposta sem margem para interpretação: o LLM não consegue achar sentido numa senha errada. Antes disso, o mesmo canal se calibra com o remetente **vivo**.

**Arquitetura (com a correção).**
```
cadastro: página estática; o voluntário sorteia NO PRÓPRIO aparelho uma frase diceware de 5-6 palavras
  → só sai do aparelho o hash forte da frase INTEIRA (argon2 com custo alto) + data → repositório público + OpenTimestamps
  (nunca hash por palavra com sal público)
nível estatístico (em vida): rodadas mensais; a senha da rodada é uma palavra entre 64;
  as tentativas do canal são carimbadas ANTES; no fim do mês o voluntário REVELA a palavra e gera uma nova
canal 24/7: bits do RNG escolhem índices uniformes da lista (sem LLM ponderando a escolha, para o nulo ser exato)
gêmeo PRNG faz o mesmo número de tentativas; Claude mantém só o ritual e o diário público, fora do teste
```

**Plano de implementação mínima.**
1. Página estática que gera a frase e o hash no navegador (nada é enviado). Repositório git público com os compromissos.
2. Worker 24/7 no mesmo Raspberry Pi ou Mac, com o mesmo RNG.
3. Consentimento escrito, LGPD e uma regra clara: nunca abordar pessoas em fim de vida de forma vulnerável.
4. Custo: perto de zero. A Fase 1, com remetentes vivos, sai num fim de semana.

**Controle e critério de sucesso (pré-registrável).**
- Nível decisivo: a probabilidade nula por tentativa é conhecida exatamente (1 em 7.776⁵ ≈ 2,8e19 com 5 palavras diceware). A taxa de falso positivo esperada (tentativas × voluntários) fica pré-registrada. Um único acerto num compromisso carimbado antes resolve.
- Nível estatístico: acerto da palavra da rodada contra 1/64, com uma tentativa formal por voluntário por dia, QRNG contra PRNG e "remetente avisado" contra "não avisado".
- Quase-acertos não valem. Todas as tentativas são guardadas.
- Leitura honesta: o nível decisivo deve dar nulo por muitos anos, e o nível estatístico tem pouco poder. Por isso esta ideia é um compromisso de longo prazo, não um caminho rápido.

**Ligação com a interseção.** O cifrado de Robert Thouless (1948) e o cadeado de Ian Stevenson (1968), feitos exatamente para isso. A "prova de identidade" dos Espíritos em Kardec. Os detalhes que só o morto saberia, que convenciam as famílias nas psicografias de Chico Xavier. E a objeção de Lucadou (o efeito não transmite sinal), posta de forma falsificável.

---

## 9. Ouvido Honesto para a TCI: medir a alucinação antes de ouvir

**[fusão] [subiu]** ouvido-1 (7,33) mais ouvido-2 (7,33). Subiu porque é a única entrada boa para o Nível 2 de áudio do projeto (`pesquisa-tci.md` §4.4) e porque a nula de alucinação de IA é pré-requisito para qualquer EVP com IA.

**Hipótese.** Se há algo "do outro lado" no ruído, ele deve aparecer como (a) mais fala detectada nos blocos de convite que nos de controle, e (b) respostas que combinam mais com a pergunta feita do que com as não feitas. Antes de tudo, porém, é preciso medir quanto a IA alucina em ruído puro.

**Arquitetura.**
```
FASE 0 (~100 h, só controle): ruído (do circuito de avalanche ou áudio gerado de bits QRNG/PRNG) em blocos de 10 s
  → Silero VAD, whisper.cpp local, um segundo ASR → "dicionário de alucinações" + distribuição nula de cada métrica
FASE 1: blocos CONVITE/CONTROLE sorteados com hash; 1 desfecho: diferença na probabilidade média de fala (VAD)
FASE 2 (ganzfeld do EVP): 1 de 4 perguntas sorteada e lida por TTS FORA da caixa blindada; 60 s de ruído;
  Claude, sem contexto paranormal, ordena as 4 perguntas pela transcrição; embeddings fazem o mesmo; sessões-fantasma
```

**Plano de implementação mínima.**
1. Python, whisper.cpp, silero-vad, numpy e scipy, tudo local e grátis. Reaproveitar o `gerar_prova.py` para os hashes.
2. Sem hardware: gerar o áudio a partir de bits (QRNG contra PRNG). Com hardware: a saída analógica do BC547 numa interface de áudio USB, mais um canal gêmeo e uma entrada em resistor.
3. Fase 2: Claude Haiku 5.5 como juiz de ranking (centavos por sessão).

**Controle e critério de sucesso (pré-registrável).**
- Fase 1: permutação de rótulos (10.000), p < 0,005 e **nenhum** efeito no canal gêmeo nem no resistor. Calibração estilo LIGO: voz real injetada às cegas a −30 dB em 5% dos blocos. Se o pipeline não acha essas vozes, um nulo não informa.
- Fase 2: acaso exato de 25%. As sessões-fantasma precisam dar o acaso (se não, há vazamento e o estudo para). O resultado só vale se o juiz LLM, os embeddings e os juízes humanos concordarem na direção.
- O texto transcrito **nunca** é desfecho.

**Ligação com a interseção.** Jürgenson e Raudive (o ruído como matéria-prima). A desconfiança metódica de Kardec diante de comunicações não verificadas, agora aplicada à máquina. Nees & Phillips (pareidolia). A evocação com pergunta definida de O Livro dos Médiuns. As injeções cegas do LIGO.

---

## Por onde começar amanhã

### A sequência: 1 → 3 → 2

As três rodam com **o mesmo kit**: um TrueRNG v3, um Mac ou Raspberry Pi ligado 24/7, Python, a API do Claude e o OpenTimestamps. Juntas, respondem em poucas semanas às três perguntas que decidem o resto do projeto.

| Ordem | Ideia | Pergunta que responde | Quando sai a primeira resposta |
|---|---|---|---|
| 1º | **O Porteiro 24/7** (ideia 1) | Um canal sim/não aberto, sem humano, acerta acima do acaso? O acerto cresce com N (efeito por bit) ou fica plano (efeito por meta)? | ~4 dias de coleta na célula N = 1M. Os 1-2 dias antes disso são de calibração com PRNG. |
| 2º | **Moinho de Orações** (ideia 3) | A intenção de uma máquina age sobre o REG? É o teste mais forte do modelo "por bit" (~0,7σ previsto por bloco). | Dias, depois de uma semana de testes de artefato. |
| 3º | **Oráculo do Livro** (ideia 2) | Se os dois primeiros derem nulo para o modelo "por bit", sobra o modelo de sentido. O efeito aparece como pertinência, com humanos e pergunta sincera? | Começa no mesmo mês, em paralelo. Precisa de milhares de consultas, então é a resposta lenta. |

**Por que essa ordem.** O Porteiro e o Moinho são autônomos, baratos (~US$ 30/mês de API somados) e têm poder alto. Em poucas semanas eles confirmam ou derrubam o modelo do PEAR "por bit" para canais sem operador humano, que é a premissa mais forte e mais testável da T.R.I. O Oráculo do Livro cobre o outro lado da bifurcação: se o efeito, quando existe, segue o **sentido** e não o bit (Schmidt, Bancel, Jung), só um desenho com pergunta humana e métrica de sentido o veria. Ele fecha o mapa. Se algo positivo aparecer no Porteiro, o 4º passo é o **Cofre do Tempo** (ideia 4), na mesma máquina, para perguntar se o momento da geração importa.

**O que fazer amanhã, na prática.**
1. Encomendar o TrueRNG v3 (conferir preço e prazo no site do fabricante).
2. Enquanto ele não chega, escrever o pipeline do Porteiro com fonte PRNG: sorteio commitado, cliente drand com verificação de assinatura, log com hash encadeado e OpenTimestamps.
3. Rodar as 10.000 simulações com PRNG e provar que a taxa de falso positivo é igual a alfa. Esse é o primeiro dado do projeto, e um dado honesto.
4. Escrever o pré-registro do Porteiro no OSF (hipóteses por bit e por meta, células, alfa 0,005, parada por Bayes Factor 10 com teto) e publicar o hash do script de análise.
5. Quando o RNG chegar: ligar o Porteiro, e na semana seguinte acrescentar os blocos do Moinho nos segundos livres de cada minuto.

### Como isso se encaixa no REG e no protocolo sim/não do projeto

- **O Porteiro é o Nível 1 da `pesquisa-tci.md` §4.3 automatizado.** Lá, um terceiro lacra uma carta num envelope. Aqui, o "envelope" é a rodada futura do drand, que ninguém pode conhecer nem manipular. O resto é igual: maioria de bits = sim, nulo de 50%, binomial unilateral, alfa 0,005, PRNG como condição com hipótese própria (nota de Barušs 2007), análise cega e replicação.
- **O compromisso criptográfico já existe no projeto:** o SHA-256 do `gerar_prova.py` e o OpenTimestamps entram sem mudança.
- **O REG caseiro (BC547 + ESP32) vira uma terceira fonte, sem atrasar nada.** Quando o hardware for montado e o firmware compilado, ele entra no Porteiro como condição sorteada ("REG caseiro" contra TrueRNG contra PRNG). Ganha de graça uma calibração com milhares de ciclos e uma comparação direta com um RNG comercial. Os limites do ESP32 (~1.000 amostras por segundo) pedem N menores para ele.
- **O protocolo tripolar HI/LO/BL do PEAR** aparece no Moinho: INTENÇÃO HI, INTENÇÃO LO e DISTRATOR, este como linha de base ativa.
- **A "sala vazia" do doc 9** ganha o par de controle que faltava: CHAMADA e SILÊNCIO sorteados na mesma máquina, na mesma hora.
- **O analisador validado da frente 4 do Mapa** (testes com nulo sintético e efeito injetado) nasce junto, porque as 10.000 simulações do passo 3 são exatamente esse teste.
