# 00 - Mapa do Projeto: Lei de Ação e Reação Espiritual / T.R.I.

> Síntese da análise feita em 10 e 11/dez/2026. Nenhum arquivo versionado do projeto foi alterado: tudo o que esta análise produziu está em `_analise/`, que não é rastreado pelo git.
> Base: leitura de todos os arquivos de `docs/` e do `README.md`, execução dos 4 scripts Python com dados sintéticos e três pesquisas externas, conferidas depois (ver seção 7).
> Caminhos relativos à raiz do repositório. Os links para `docs/` partem de `_analise/` (`../docs/...`).

> **Nota de 11/dez/2026:** os caminhos citados no texto são os da época (`_analise/`, `docs/1` a `docs/9`). Os links foram atualizados; o de-para está em `memory/movimentacoes.md`.

---

## Sumário

1. [Visão geral](#1-visão-geral)
2. [Mapa por área](#2-mapa-por-área)
3. [Como as áreas se conectam](#3-como-as-áreas-se-conectam)
4. [Lacunas, riscos e inconsistências](#4-lacunas-riscos-e-inconsistências)
5. [Organização do repositório](#5-organização-do-repositório)
6. [Frentes de trabalho](#6-frentes-de-trabalho-candidatas-a-agentes-e-skills)
7. [Pesquisas: Nostradamus, Chico Xavier e TCI](#7-pesquisas-nostradamus-chico-xavier-e-tci)

---

## 1. Visão geral

### O que é

O projeto propõe uma teoria e um experimento para investigar uma pergunta antiga com instrumentos de hoje: **a intenção de uma consciência, encarnada ou não, consegue alterar de forma mensurável um sistema físico aleatório?**

Tem duas camadas:

- **Teoria.** A "Lei de Ação e Reação Espiritual" nasceu de uma analogia com as leis de Newton: a Vontade seria, para o espírito, o equivalente da Força. Ela evoluiu para a **T.R.I. (Teoria da Ressonância Intencional)**, cuja relação central é `I = V × F` (interação = vontade × permeabilidade do meio). O doc 8 revisou essa relação para `I = V × U × F`, com U como fator inconsciente. O mecanismo proposto é a modulação local da estatística de elétrons dentro de um circuito, sem onda viajando "de lá para cá".
- **Experimento.** Um REG (gerador de eventos aleatórios) caseiro, inspirado no laboratório PEAR de Princeton (1979-2007): ruído de avalanche de um transistor BC547 lido por um ESP32 a 1000 Hz, trials de 200 bits, protocolo tripolar HI/LO/BL, gaiola de Faraday, bobina de 7,83 Hz (ressonância Schumann), compromisso criptográfico da intenção (SHA-256 e OpenTimestamps). O diferencial declarado em relação ao PEAR é perguntar se **consciências não encarnadas** também afetam o REG (doc 9).

### Missão

Segundo o `README.md` e o doc 9, a missão é replicar o efeito PEAR com baixo custo e de forma aberta, testar a pergunta nova (outras consciências) e atrair pesquisadores e colaboradores. É o objetivo central do projeto, e por isso os resultados precisam ser sólidos o bastante para orientar as próximas decisões.

### Em que estágio está

| Frente | Estágio real | Evidência |
|---|---|---|
| Teoria | Rascunho conceitual. Hipóteses e analogias, sem formalismo nem previsão quantitativa. | `docs/1` a `docs/3`, majoritariamente texto gerado em conversas com IA |
| Protocolo experimental | Escrito (v2.0), mas sem pré-registro, poder estatístico nem cegamento real | `docs/4 - Experimento.md`, `docs/9` |
| Hardware | **Não montado.** 2 de 33 itens comprados (kit de chaves e estilete) | `docs/6 - Projeto Tecnico/Controle de Compras.xlsx` |
| Firmware | Escrito dentro de um `.md`, **nunca compilado nem testado** | `docs/6 - Projeto Tecnico/V1 - Software.md` |
| Scripts de análise | 4 scripts. 3 rodam corretamente; o de análise tem um bug que fabrica resultado significativo | `docs/6 - Projeto Tecnico/scripts/` |
| Dados | **Nenhum** (nem reais, nem sintéticos versionados) | - |
| Referências | Biblioteca de 15 resumos, 10 com PDF e TXT de origem | `docs/7 - Referências Científicas/` |
| Divulgação | README em formato de landing page, 4 modelos de e-mail e lista de contatos. Não há registro de envio. | `README.md`, `docs/email_templates.md`, `docs/email_contacts.md` |
| Repositório | Público no GitHub, 8 commits, todos de 22/01/2026, sem atividade desde então | `git log` |

Resumo do estágio: **pesquisa e documentação avançadas, execução física ainda não começou.** O `README.md` marca corretamente a compra dos componentes como a etapa em andamento. Já o `V1 - Software.md` ("pronto para uso científico") e o doc 9 ("o fenômeno já foi provado") descrevem o projeto como mais adiantado do que está.

---

## 2. Mapa por área

Legenda de estado: **completo** (cumpre o que promete), **rascunho** (útil, mas incompleto ou com erros), **desatualizado** (superado por outro arquivo), **esqueleto** (quase vazio).

### 2.1 Núcleo teórico (`docs/1` a `docs/3`)

Objetivo: formular a T.R.I. e um protocolo mínimo de rigor.

| Arquivo | Estado | Conteúdo | Principais problemas |
|---|---|---|---|
| [`docs/1 - Reflexao.md`](<../documentos-originais/1 - Reflexao.md>) | rascunho | Transcrição de conversa com IA (link do Google AI Studio). A semente: Vontade = Força, eletromagnetismo como "matéria" do espírito, "peso eletromagnético" explicando por que as vozes de EVP são curtas e metálicas. | Texto da IA, em tom elogioso. Fala em onda eletromagnética que "aparece aqui", o que os docs 2 e 3 rejeitam. Etiqueta solta "TI Terceiriza CS" no topo. |
| [`docs/2 - Lei de Ação e Reação.md`](<../../docs/1-teoria/lei-de-acao-e-reacao.md>) | rascunho | Três "leis da termodinâmica espiritual": frequência fundamental, conversão de vontade (`E_em = V²·k`) e custo entrópico. Propõe o acoplamento indutivo (spin) e o "Interferômetro de Entropia" (na prática, um REG). | Resíduo de chat ("Qual o próximo passo?"). `V²·k` conflita com o `V×F` do doc 3. Trata a sequência 0-0-0-0-0-0 como prova. Conservação de energia não é abordada. |
| [`docs/2.1 - Melhoria.md`](<../../docs/1-teoria/lei-de-acao-e-reacao-melhoria.md>) | rascunho | Revisão "pós-crítica": V operacional como `I/F`, protocolo "Fantasma Cego", estratégia open source e "Proof of Intent" (SHA-256 + OpenTimestamps). **É o texto mais rigoroso do núcleo.** | V definido como "a anomalia que sobrar" (circular). F muda de sentido (aqui é ruído de baseline, no doc 3 é permeabilidade). Limite de 3σ sem correção para comparações múltiplas. O hash de exemplo é o SHA-256 de "Hello World", não do texto mostrado. Promete "à prova de fraude" e "prova judicial". |
| [`docs/3 - Teoria da Ressonância Intencional.md`](<../../docs/1-teoria/teoria-da-ressonancia-intencional.md>) | rascunho | "Documento de Fundação": consciência como campo fundamental, três leis em analogia com Newton (inércia vibracional, `I = V × F`, ação e reação entrópica), acoplamento spin-elétrico e a seção sobre a **voluntariedade** da contraparte ("o telefone que ninguém atende"). | Resíduo de chat ("sua ideia genial"). "Ressonância" não tem condição física definida. V e F não têm unidade nem medida independente. A seção 4 diz que o experimento "não falha" se nada acontecer, o que torna a teoria impossível de refutar. |

Ideias centrais: analogia Newton → espírito; `I = V × F`; modulação local em vez de onda; distância "vibracional"; consciência como campo de fundo; contraparte com livre-arbítrio; rigor via cegamento, hash e blockchain; legitimação por ciência cidadã.

### 2.2 Experimento e equipamento (`docs/4`, `docs/5`)

Objetivo: dizer como a T.R.I. seria testada e com que aparelho.

| Arquivo | Estado | Conteúdo | Principais problemas |
|---|---|---|---|
| [`docs/4 - Experimento.md`](<../../docs/2-experimento/protocolo-tripolar-reg-v1.md>) | rascunho | Protocolo v2.0 (22/jan/2026): comandos HI/LO/BL/CAL/SV, séries tripolares de 150 trials, fases 0 a 3, checklists, ficha de sessão com hash, níveis de sucesso de 1 a 4 e 5 experimentos (validação básica, fator ambiental, fadiga, *bonded pairs*, FieldREG). Termina com uma seção honesta de "expectativas realistas". | Sem hipótese nula formal, teste primário único, alfa nem regra de parada. **Sem análise de poder:** com o efeito citado (~1e-4 bit/bit), 100 a 500 séries dão Z esperado de 0,3 a 0,6, longe de significância. Ordem HI/LO/BL fixa, operador sabe a condição. Calibração com tolerância ~100 vezes maior que o efeito-alvo. Cita o PEAR sem falar das replicações que falharam. |
| [`docs/5 - Equipamento.md`](<../../docs/3-aparelho-reg-v1/otimizacao-do-fator-f.md>) | rascunho | Primeira metade conceitual (Faraday dupla, bobina de 7,83 Hz como "portadora", operador como "bateria bio-assistida" com biofeedback, sensor multimodal). Segunda metade prática: lista de compras, esquema e montagem. | Mistura hipótese espiritual com especificação técnica. "Chance de ser acaso é zero" está errado. Wi-Fi do ESP32 e bobina dentro da própria gaiola. Schumann embutido no aparelho, quando deveria ser variável sorteada. Biofeedback que só libera a coleta em "coerência" cria viés de seleção. |

### 2.3 Projeto técnico (`docs/6 - Projeto Tecnico/`)

Objetivo: documentar o "REG-Schumann V2": ESP32 + BC547 em ruptura reversa (12-14 V via MT3608) + op-amp MCP6002 + bobina por TIP122 + RTC DS3231 + cartão SD, e o pipeline de dados.

| Arquivo | Estado | Observação principal |
|---|---|---|
| [`README.md`](<../../docs/3-aparelho-reg-v1/README.md>) | desatualizado | Bom documento-mestre, mas diz que `reg_server.py` envia comandos (não envia), fala em "7 testes NIST" (só 2 são NIST) e põe a meta "Z>2 com 100k trials" ao lado de uma tabela que dá Z≈0,42 para 100k. |
| [`Lista de Equipamentos.md`](<../../docs/3-aparelho-reg-v1/Lista de Equipamentos.md>) | completo | Numeração duplicada; quantidades divergem do `V1 - Hardware.md`; falta o item que alimenta o ESP32 pela bateria. |
| [`V1 - Hardware.md`](<../../docs/3-aparelho-reg-v1/V1 - Hardware.md>) | desatualizado | Seção 4 traz firmware antigo. Ganho 101× conflita com o trimpot de 500k-1M do Manual. |
| [`Manual de montagem.md`](<../../docs/3-aparelho-reg-v1/Manual de montagem.md>) | completo | Claro e prático. Não diz como o ESP32 recebe 5 V da bateria; RTC e SD não aparecem. |
| [`V1 - Software.md`](<../../docs/3-aparelho-reg-v1/V1 - Software.md>) | desatualizado | Firmware v2.0 completo, nunca compilado. Leitura estática achou 4 defeitos (ver 4.3). Embute cópias dos scripts que divergem dos arquivos reais. |
| [`V1 - Setup.md`](<../../docs/3-aparelho-reg-v1/V1 - Setup.md>) | desatualizado | Script antigo que marca como "evento improvável" qualquer amostra acima de 3σ (0,27% delas passam por acaso). Calibração de 1 h, contra 24-48 h do README. |
| [`Troubleshooting.md`](<../../docs/3-aparelho-reg-v1/Troubleshooting.md>) | completo | Anterior ao firmware v2.0; não cobre os problemas dele. |
| `Controle de Compras.csv` | desatualizado | 33 itens, R$ 440,68. Superado pelo `.xlsx`. |
| `Controle de Compras.xlsx` | rascunho | Versão viva: 31 "A comprar", 2 "Recebido", R$ 498,35 nos 18 itens com preço, 15 sem preço. Única evidência de progresso físico. |
| [`scripts/reg_server.py`](<../../docs/3-aparelho-reg-v1/scripts/reg_server.py>) | completo | **Testado com UDP sintético: funciona.** Não grava a condição (HI/LO/BL) no CSV, não detecta pacote perdido, não faz flush e mostra o Z ao vivo (o que anula o "modo cego"). |
| [`scripts/analise_dados.py`](<../codigo-aposentado/analise_dados.py>) | rascunho | Roda, mas tem **bug grave**: a análise por condição usa `index // 200` em linhas não contíguas e cria trials parciais. Com dados 100% aleatórios, devolveu Z de cerca de -5,5 por condição (e de -30 a -40 em blocos curtos). Também não calcula HI-LO. |
| [`scripts/validar_aleatoriedade.py`](<../../analises/validar_aleatoriedade.py>) | completo | **Testado: detecta bem viés real.** Sem correção para múltiplos testes, reprova uma fonte perfeita em cerca de 6% das vezes (aconteceu com um PRNG do numpy). |
| [`scripts/gerar_prova.py`](<../codigo-aposentado/gerar_prova.py>) | completo | **Testado: o hash bate.** Sem nonce (o conteúdo é adivinhável). Cobre só a intenção, não o plano de análise. Chama de "duplo-cego" algo que não é. |

Os PDFs, o xlsx e o CSV não foram alterados. Os testes foram feitos em cópias, no diretório temporário da sessão.

### 2.4 Referências científicas (`docs/7 - Referências Científicas/`)

Objetivo: base bibliográfica e metodológica do PEAR para o REG caseiro.

- [`README.md`](<../../docs/4-referencias/README.md>) (**desatualizado**): índice e ordem de leitura. Diz "14 artigos", mas são 15. Marca os 15 como "✅ Completo", inclusive 5 sem fonte na pasta. Não menciona o consórcio de replicação.
- [`1 - PEAR (Princeton).md`](<../../docs/4-referencias/1 - PEAR (Princeton).md>) (**completo**): visão geral, com a única tabela de críticas da pasta (genérica, sem fontes) e a frase "o PEAR nunca foi desmentido", que a própria pasta não sustenta.
- **Resumos com fonte na pasta (PDF + TXT)**: 00 (12-Year Review), 01 (REGs / *Margins of Reality*), 02 (Qualificação e calibração), 03 (Radin & Nelson 1989), 04 (Blasband, emoção), 05 (FieldREG), 06 (*PEAR Proposition*), 07 (Modelo M5), 11 (Cura intencional), 12 (Acústica de estruturas antigas). Os números principais conferem com os TXTs. Erros relevantes:
  - **Artigo 00:** a tabela "Expectativas Realistas" subestima o Z esperado em cerca de 70×. Pelo efeito da Tabela 2 (~2,1e-4), 1 milhão de trials daria Z≈2,9, não 0,42. O efeito "~4,2e-5" contradiz os 20,8e-5 da mesma tabela.
  - **Artigos 06 e 07:** os TXTs de origem descrevem o consórcio PortREG (2000, PEAR + Freiburg + Giessen), em que as diferenças HI-LO ficaram uma ordem de grandeza abaixo das do PEAR e sem significância persuasiva. Os `.md` omitem isso.
  - **Artigo 00:** "pseudoaleatório = efeito zero" é apresentado como regra fechada, mas o próprio PEAR (2005, TXT 02) diz que a questão "permanece sem resolução".
- **Resumos sem fonte na pasta** (**rascunho**): 08 (Random Robot Redux), 09 (Imagination and Reality), 10 (C. elegans), 13 (Global REG Music Event), 14 (Scientific Anomalies). Parecem reconstruídos a partir do título. O 10 não traz resultado algum, mas o README diz "vermes podem afetar REG".
- `Artigos/pdfs/` (10 PDFs, ~42 MB) e `Artigos/txts/` (10 TXTs): a numeração dos TXTs não bate com a dos `.md` (só 01 e 07 coincidem). Todos os TXTs começam com o placeholder `[COLE AQUI...]`. O livro *Margins of Reality* inteiro está num repositório público.

Mapa TXT → MD: txt01→md01, txt02→md06, txt03→md02, txt04→md00, txt05→md03, txt06→md04, txt07→md07, txt08→md05, txt09→md12, txt10→md11.

### 2.5 Estratégia, divulgação e infraestrutura

| Arquivo | Estado | Conteúdo | Principais problemas |
|---|---|---|---|
| [`docs/8 - Análise Cruzada T.R.I. x PEAR.md`](<../documentos-originais/8 - Análise Cruzada T.R.I. x PEAR.md>) | completo | Leitura cuidadosa dos artigos, com citações. Traz ajustes corretos: efeito de ~1e-4 exige semanas ou meses de coleta, feedback atrapalha, cuidado com *data selection* e *optional stopping*. | Selos "VALIDADO" para itens que o PEAR não demonstra (fator F, 3ª Lei, Schumann). Diz "100 Hz", mas o firmware já usa 1000 Hz. |
| [`docs/9 - Revisão Estratégica do Projeto.md`](<../documentos-originais/9 - Revisão Estratégica do Projeto.md>) | desatualizado | Documento de decisão (dez/2025): coleta 24/7, três experimentos ("Chamada Aberta", "Padrão Binário", "Schumann On/Off") e roadmap em 4 fases. | "O fenômeno já foi provado" e "✅ FATO". O "Padrão Binário" (>8 de 10 acertos em janela de 5 min) é incompatível com um efeito de 1e-4 por bit. Sem hipótese nula nem pré-registro. |
| [`README.md`](<../../README.md>) | completo | Landing page: "A Consciência Afeta a Matéria?", números do PEAR, hardware, custo, roadmap e o bloco "o que NÃO é". | Diz que não é comunicação com entidades, mas o doc 9 e o nome do repositório dizem o contrário. "Não é pseudociência" e "replicação rigorosa" sem dados. Mistura 7σ com z=3,81. Sem LICENSE. |
| [`docs/email_templates.md`](<../../plano/divulgacao/modelos-de-email.md>) | rascunho | 4 modelos (inglês e português), personalização e sequência de 5 semanas. | Promete entregas que não existem (firmware com testes NIST, montagem testada). Custos divergentes (R$ 460, US$ 50, R$ 250). Começa pelas instituições mais exigentes, antes de ter dados. |
| [`docs/email_contacts.md`](<../../_privado/email_contacts.md>) | rascunho | Contatos de instituições, pesquisadores, revistas e comunidades. | **Nomes e e-mails de terceiros num repositório público** e no histórico git. |

Infraestrutura: remote `github.com/tiagogladstone/leideacaoereacaoespiritual` (público, sem licença, Issues ligado, Discussions desligado), branch `main` sincronizada, 62 arquivos rastreados, `.DS_Store` versionado desde o primeiro commit, sem `.gitignore`, `CLAUDE.md`, `.claude/`, `memory/`, `LICENSE` nem `CONTRIBUTING`. A pasta fica dentro do Google Drive.

---

## 3. Como as áreas se conectam

```
 TEORIA                    EXPERIMENTO             EQUIPAMENTO                ANÁLISE                     DIVULGAÇÃO
 docs/1 → 2 → 2.1 → 3  →   docs/4 (protocolo)  →   docs/5 + docs/6         →  scripts/ (reg_server,   →   README, docs/8, docs/9,
 V, F, I = V×F             HI/LO/BL, fases 0-3      BC547, ESP32, Faraday,     analise_dados,             email_templates,
 voluntariedade            5 experimentos           Schumann, RTC/SD           validar_aleatoriedade,     email_contacts
                                                                               gerar_prova)
        ↑                         ↑                         ↑                           ↑
        └──────────── docs/7 (PEAR): números, parâmetros (1000 Hz, 200 bits, tripolar), justificativa ─┘
                                  docs/8 e 9: revisão que gerou o firmware v2.0
```

Como o fluxo funciona hoje:

1. **Teoria → experimento.** O doc 3 dá as variáveis V (vontade), F (meio) e I (interação). O doc 4 tenta operacionalizá-las: o experimento 2 compara ambientes "resistente" e "condutivo" (F), o experimento 3 testa fadiga (3ª Lei, custo entrópico). **Ponto de ruptura:** o experimento mede a intenção de operadores vivos (como o PEAR), enquanto a T.R.I. postula agentes desencarnados. Um resultado positivo não separaria os dois casos.
2. **Experimento → equipamento.** O doc 4 pede TRNG físico, 1000 Hz, trials de 200 bits e modo cego. O doc 6 implementa isso no papel. O doc 5 acrescenta Schumann, biofeedback e sensores extras, que o doc 4 não usa. Há divergências de nomenclatura e parâmetros: SV é "Salvar no SD" no doc 4 e "Sala Vazia" no firmware; a tensão de avalanche é 12-14 V num documento e "5 V dá" em outro; a taxa de amostragem é 1000 Hz num e 10.000 leituras/s em outro.
3. **Equipamento → análise.** Firmware → SD e UDP → `reg_server.py` → CSV → `analise_dados.py`. **Ponto de ruptura:** o CSV do servidor não grava a condição, e o analisador por condição fabrica Z negativo. Hoje, os dados chegariam ao fim do pipeline sem rótulo, ou com uma conclusão falsa.
4. **Referências → tudo.** O doc 7 fornece os números (z 3,809, 2,5M trials, 1000 Hz, 200 bits, XOR). O doc 8 cruza esses números com a T.R.I. O doc 9 transforma o cruzamento em decisões que viraram o firmware v2.0 (RTC, SD, 1000 Hz, tripolar).
5. **Tudo → divulgação.** README e e-mails resumem o projeto para fora. Os e-mails repetem afirmações dos docs 8 e 9 ("já provado") e prometem entregas ainda inexistentes. A divulgação está à frente do experimento.

**Elo que falta:** não existe um documento de pré-registro que costure teoria, hipótese, métrica primária, tamanho de amostra, critério de sucesso e critério de fracasso. É ele que transformaria a cadeia acima em um teste de verdade.

---

## 4. Lacunas, riscos e inconsistências

### 4.1 O que é hipótese testável e o que não é

| Afirmação | Testável? | Como |
|---|---|---|
| A intenção de um operador desvia a média do REG (HI > BL > LO) | **Sim** | Desfecho primário único, pré-registrado, com tamanho de amostra calculado |
| A bobina de 7,83 Hz aumenta o efeito | **Sim**, se a bobina for sorteada (on/off) e balanceada, com controle de artefato elétrico | Desenho fatorial com e sem operador |
| O ambiente "acolhedor" (F alto) aumenta o efeito | **Parcialmente**: só se F for definido **antes** por critério independente (e não deduzido do resultado) | Classificação cega e prévia dos ambientes |
| O efeito decai com a fadiga ("custo entrópico") | **Sim**, como tendência por posição serial. A interpretação "custo energético lá" não é testável | Modelo de tendência pré-registrado |
| Perguntas sim/não respondidas pelo REG acima do acaso | **Sim** (ver o Nível 1 da pesquisa de TCI) | Teste binomial, respostas desconhecidas do operador |
| A causa é um espírito, não o operador vivo | **Não**, com o desenho atual. Exigiria condições sem nenhum humano informado, e mesmo assim não identifica o agente | - |
| Consciência é o campo fundamental; morte é mudança de fase | **Não** (proposição metafísica) | - |
| "Nada acontecer não refuta, porque a contraparte não quis atender" | **Não**: torna a teoria imune a qualquer resultado | Precisa ser substituída por um critério de fracasso declarado antes |
| `I = V × F`, `E_em = V²·k` | **Ainda não**: V e F não têm unidade nem medida independente | Definir grandezas e escala, ou declarar como analogia |

O núcleo testável é bom e claro: **o REG desvia ou não desvia, sob condições definidas antes.** O que torna o projeto vulnerável é a camada interpretativa (doc 3, seção 4; docs 8 e 9) apresentada como se já fosse resultado.

### 4.2 A questão das replicações do PEAR

O que a própria pasta `docs/7` contém, mas os resumos não trazem para a frente:

- **Consórcio PortREG (2000):** PEAR, IGPP/Freiburg e Giessen repetiram o experimento em três laboratórios. Segundo o próprio PEAR (TXT 02 e TXT 07), as diferenças HI-LO foram na direção pretendida, mas ficaram uma ordem de grandeza abaixo dos resultados originais e sem significância persuasiva. O PEAR passou a falar de "anomalias estruturais" em vez de deslocamento da média. Publicação: Jahn et al., *Journal of Scientific Exploration* 14(4), 2000.
- **Fonte pseudoaleatória:** em 2005, o PEAR admitiu que a questão "permanece sem resolução" (houve anomalias até em dados pseudoaleatórios).
- **Heterogeneidade:** só cerca de 52% dos operadores foram na direção pretendida; o efeito agregado depende de poucos operadores.
- **Fora da pasta:** a meta-análise de Bösch, Steinkamp e Boller (*Psychological Bulletin*, 2006) encontrou um efeito muito pequeno e muito heterogêneo, compatível com viés de publicação (estudos pequenos com efeitos maiores). O PEAR fechou em 2007. As críticas ao Global Consciousness Project (seleção de eventos depois do fato) também não aparecem nos resumos.

Consequência prática: frases como "o fenômeno já foi provado" (doc 9), "o PEAR nunca foi desmentido" (`1 - PEAR (Princeton).md`) e "replicação irregular, mas robusta" (artigos 06 e 14) não se sustentam diante de um leitor que conheça a literatura. A posição forte é a contrária: **"o PEAR relatou um efeito pequeno; as replicações independentes não o reproduziram na mesma magnitude; este projeto testa a questão de novo, de forma aberta e pré-registrada, e publicará qualquer resultado."** O projeto já tem a semente disso: o artigo 00 com aviso de efeito minúsculo, a seção de expectativas realistas do doc 4, a aceitação do resultado nulo no doc 8 e o "Proof of Intent" do doc 2.1.

### 4.3 Riscos técnicos

1. **Poder estatístico.** Com ~1e-4 bit/bit, Z≈2 exige da ordem de centenas de milhares a milhões de trials por condição. Os níveis de sucesso do doc 4 (10, 100, 500 séries) e a meta do README de `docs/6` não fecham. As contas do artigo 00 estão erradas na direção oposta (subestimam o Z em ~70×). É preciso refazer o dimensionamento do zero.
2. **Viés do bit.** Limiar fixo em 2048 com o centro do ADC perto de 2000 (o próprio Manual cita 2000) gera P(1)≠0,5 e um Z enorme falso. O PEAR usava máscara XOR; aqui não há desviesamento.
3. **Bug do `analise_dados.py`:** fabrica Z de -5 a -40 em dados aleatórios, justamente na análise por condição.
4. **Firmware (leitura estática, sem compilar):**
   - estouro de buffer quando está offline;
   - `analogRead`/`dacWrite` dentro de ISR;
   - SD aberto e fechado a cada amostra;
   - API de timer do core 2.x, sem versão fixada;
   - timestamp não monotônico (segundos do RTC + `millis()%1000`).
5. **Artefatos físicos:**
   - bobina de ~0,4 A no mesmo trilho de alimentação do ADC;
   - DAC a ~2004 Hz contra amostragem a 1000 Hz (batimento);
   - Wi-Fi dentro da "gaiola";
   - alumínio fino não blinda campo magnético a 7,83 Hz (profundidade de pele de ~29 mm).

   Qualquer um deles pode imitar um efeito "Schumann on/off".
6. **Alimentação:** o caminho da bateria até os 5 V do ESP32 não está documentado. `V1 - Hardware.md` e o Manual se contradizem.

### 4.4 Riscos metodológicos

- Sem pré-registro público (OSF, AsPredicted). O hash do `gerar_prova.py` cobre só a intenção, sem nonce e sem o plano de análise.
- "Cegamento" só no nome: o operador escolhe e sabe a condição, e o servidor imprime o Z ao vivo.
- Muitas comparações sem correção (HI-LO, HI-BL, LO-BL, por operador, por ambiente, 7 dias contínuos a 3σ).
- O biofeedback que só libera a coleta em "coerência" seleciona dados.
- Os experimentos "Chamada Aberta" e "Padrão Binário" (doc 9) não têm controle nem poder estatístico. Tendem a produzir falsos positivos.

### 4.5 Inconsistências entre documentos

| Tema | Valores encontrados |
|---|---|
| Taxa de amostragem | 100 Hz (doc 8) · 1000 Hz (doc 4, firmware) · 10.000 leituras/s (doc 5) |
| Custo | R$ 460 (README) · R$ 440,68 (CSV) · R$ 498,35 parcial (xlsx) · "menos de R$ 250" · "under $50" (e-mails) |
| Tamanho de efeito | 4,2e-5 · 2,08e-4 · ~1e-4 · 0,002 bit/bit (docs 7 e 4) |
| Z do PEAR | 7σ (README) · z=3,81 (e-mails) · 3,809 (artigo 00): grandezas diferentes (composto contra HI-LO) |
| Número de artigos | 10 (doc 8) · 14 (rodapé do README de `docs/7`) · 15 (real) |
| Comando SV | "Salvar no SD" (doc 4) · "Sala Vazia" (firmware) |
| Leis da teoria | 3 leis da termodinâmica (doc 2) contra 3 leis de Newton (doc 3) |
| Relação central | `E_em = V²·k` (doc 2) · `I = V × F` (doc 3) · `V = I/F` (doc 2.1) · `I = V × U × F` (doc 8) |
| Significado de F | permeabilidade do meio (doc 3) · ruído de baseline (doc 2.1) · força (doc 1) |
| Datas | dez/2025 (doc 9) · dez/2024 (rodapés de `docs/6`) · jan/2026 (commits e v2.0) |
| Comunicação com entidades | negada no README · central no doc 9 e no nome do repositório |

### 4.6 Riscos de autoria, reputação e legais

- **Proveniência:** os docs 1, 2, 2.1 e 3 são, em sua maior parte, saídas de IA com elogios ("brilhante", "genial") e resíduos de chat. Não separam o que é visão do dono, elaboração da IA e crítica externa. Um leitor externo perceberia isso.
- **Divulgação prematura:** e-mails para instituições e pesquisadores conhecidos antes de haver protótipo e dados desgastam uma credibilidade que é difícil recuperar.
- **Privacidade:** e-mails de terceiros num repositório público e no histórico git.
- **Direitos autorais:** o livro *Margins of Reality* e artigos pagos redistribuídos em PDF e TXT num repositório público.
- **Interpretação dos resultados:** como o projeto concentra muito investimento, há risco de ler ruído como sinal ou de abandoná-lo após um nulo. Um critério de fracasso definido antes protege o projeto nos dois sentidos.

---

## 5. Organização do repositório

Comparação com o padrão de projeto adotado pelo dono (CLAUDE.md, agentes, os dois sistemas de memória):

| Item | Situação | O que falta |
|---|---|---|
| `CLAUDE.md` (raiz ou `.claude/`) | **ausente** | Missão, estágio, convenções (nomes, onde fica cada coisa), regras de tom (hipótese contra resultado), fonte única do firmware, o que nunca versionar |
| `.claude/agents/` | **ausente** | Agentes das frentes da seção 6 |
| `.claude/settings.json` | **ausente** | `permissions.deny` para `.env` (se um dia houver chave de API ou do OpenTimestamps) |
| `memory/MEMORY.md` | **ausente** | Índice: stack, estado atual, links |
| `memory/decisoes.md` | **ausente** | Hoje as decisões vivem espalhadas nos docs 8 e 9. Por exemplo: 1000 Hz, tripolar, RTC/SD, `I = V×U×F` |
| `memory/pendentes.md` | **ausente** | Próximo passo real: comprar e montar, corrigir o analisador, pré-registrar |
| `memory/sessoes.md` | **ausente** | Histórico de sessões |
| Auto-memory (`~/.claude/projects/<slug>/memory/`) | existe | Sincronizar com o `memory/` do projeto assim que ele for criado |
| `.gitignore` | **ausente** | `.DS_Store`, `.env`, `.env.*`, `!.env.example`, `__pycache__/`, `*.pyc`, `data/raw/`, `*.csv` de coleta, `INTENCAO_*.json` (se não forem públicos), `.venv/`, saídas `*.png` da análise |
| `.DS_Store` | **versionado** (raiz, desde `fdcf82f`) | `git rm --cached .DS_Store` + `.gitignore`. A pasta no Google Drive faz esse arquivo reaparecer. |
| Binários pesados | 10 PDFs (~42 MB), `.xlsx`; `.git` com ~32 MB, pasta com ~75 MB | Decidir: manter só links e citações (e reescrever o histórico para reduzir o `.git`, operação destrutiva que exige autorização explícita) ou usar Git LFS. Avaliar direitos autorais antes. |
| `LICENSE` | **ausente** | O README fala em "open source", mas sem licença ninguém pode reutilizar legalmente. Opções comuns: CC BY 4.0 para documentação, MIT para código. |
| `CONTRIBUTING.md` | ausente | Como replicar e como reportar dados, inclusive nulos |
| `requirements.txt` | **ausente** | pandas, numpy, scipy, matplotlib (versões testadas: Python 3.14, numpy 2.5, scipy 1.18, pandas 3.1, matplotlib 3.11) |
| Firmware como código | **ausente** (só dentro de um `.md`) | `firmware/` com `.ino` ou `platformio.ini`, com o core do ESP32 fixado |
| Dados | inexistentes | Estrutura `data/` (raw, calibração, sessões) com política de publicação e hash |
| Dados de terceiros | `docs/email_contacts.md` público | Mover para fora do repositório e avaliar limpar o histórico |
| Nomes de arquivo | espaços e acentos (`docs/6 - Projeto Tecnico`) | Tolerável, mas dificulta scripts e links. Renomear é operação em massa: listar antes. |
| Histórico | 8 commits no mesmo dia, mensagens genéricas, tudo direto na `main` | Commits menores, branch e PR para mudanças de protocolo (rastreabilidade combina com a promessa de transparência) |
| `_analise/` | não rastreada | Decidir se entra no git (pode conter material de pesquisa extenso) ou vai para `.gitignore` |

---

## 6. Frentes de trabalho (candidatas a agentes e skills)

Consolidação das sugestões das cinco áreas. Ordenadas pela dependência: as primeiras desbloqueiam as outras.

| # | Frente | O que faz | Formato sugerido |
|---|---|---|---|
| 1 | **Higiene do repositório** | Criar `.gitignore`, `LICENSE`, `CLAUDE.md`, `memory/` (os 4 arquivos), `requirements.txt` e a pasta `firmware/`. Tirar `.DS_Store` do índice. Propor o destino dos PDFs e dos contatos. Nada destrutivo sem autorização. | Skill one-shot (`init-projeto`) |
| 2 | **Desenho estatístico e pré-registro** | Escrever hipótese nula, desfecho primário único (HI-LO tripolar), alfa, regra de parada, análise de poder com o efeito real do PEAR **e** com o efeito menor do PortREG, critério de sucesso **e de fracasso**, randomização da ordem das condições. Publicar no OSF antes da coleta. Unificar "Fantasma Cego" e "Proof of Intent". | Agente (opus: julgamento) |
| 3 | **Revisor de firmware ESP32** | Compilar com o core fixado, tirar ADC e DAC das ISRs, buffer circular, gravação em lote no SD, número de sequência por amostra, corrigir o estouro offline e o timestamp, receber comandos por UDP. | Agente técnico |
| 4 | **Analisador REG validado** | Reescrever `analise_dados.py`: agrupar pelo trial do firmware, calcular HI-LO e o desfecho tripolar, acumular entre sessões. Testes com dados sintéticos (nulo deve dar Z≈0; efeito injetado deve ser recuperado). Integrar desviesamento (XOR ou von Neumann) e um validador com correção para múltiplos testes. | Skill `validar-analise-reg` + testes |
| 5 | **Eletrônica e anti-artefato** | Fechar o esquema elétrico (KiCad), a alimentação do ESP32, o ganho do op-amp e o filtro do MT3608. Planejar controles: bobina ligada sem operador, bobina desconectada, FFT para 7,83 Hz e 60 Hz, atenuação real da blindagem em dB. | Agente técnico |
| 6 | **Consolidação teórica e falsificabilidade** | Glossário único (V, F, I, U com unidades ou rótulo de "analogia"), uma lista única de leis e uma ficha que diga, para cada afirmação da T.R.I., o resultado que a refutaria. Separar proposições testáveis de proposições metafísicas. Resolver a seção 4 do doc 3. | Agente (opus) |
| 7 | **Proveniência e edição** | Marcar os docs 1 e 2 como registro histórico (transcrição de conversa com IA) e produzir versões autorais, em primeira pessoa e sem resíduos de chat, separando visão do dono, elaboração da IA e crítica. | Agente redator |
| 8 | **Auditor de citações PEAR** | Conferir cada número dos `.md` de `docs/7` contra o TXT ou o PDF (o mapa TXT→MD está na seção 2.4), rotular "fonte lida" e "sem fonte", corrigir o artigo 00 e o README da pasta. | Skill de checagem (sonnet) |
| 9 | **Críticas e replicações** | Criar o documento que falta: PortREG 2000, pseudoaleatório não resolvido, Bösch et al. 2006, fechamento do PEAR em 2007, críticas ao GCP, e as respostas do projeto a cada ponto. Também um template de leitura crítica (n, p, efeito, limitações, replicação) para artigos novos. | Agente pesquisador + skill de template |
| 10 | **Revisor adversarial (cético interno)** | Revisar cada documento antes de publicar, procurando circularidade, infalsificabilidade, números sem fonte e afirmações infladas ("provado", "validado", "à prova de fraude"). | Agente (opus: QA adversarial) |
| 11 | **Consistência documental** | Sincronizar custo, taxa, contagem de artigos, comandos, datas e status entre o README, `docs/4`, `docs/5`, `docs/6`, `docs/8`, `docs/9` e os e-mails. Fonte única de cada parâmetro. Sincronizar xlsx e CSV. | Skill `sincronizar-doc-e-codigo` |
| 12 | **Estratégia de divulgação** | Definir marcos mínimos antes de cada onda de contato (pré-registro publicado → calibração → baseline). Segmentar contatos. Reescrever os templates como pedido de feedback. Unificar o posicionamento: o que o projeto é e o que não é. | Agente estrategista |
| 13 | **Privacidade e direitos autorais** | Avaliar a remoção de contatos e de PDFs protegidos (inclusive do histórico) e substituí-los por links e citações. | Faz parte da frente 1, com decisão do dono |
| 14 | **Pesquisa histórica e cultural** | Manter as pesquisas da seção 7 e da pasta `pensadores/` como contexto, com a mesma regra de marcar o que é documentado, relatado ou apenas atribuído. | Agente pesquisador |

Sequência sugerida: 1 → 2 e 4 (em paralelo) → 3 e 5 → compra e montagem → calibração → pré-registro publicado → coleta. As frentes 6 a 11 podem andar em paralelo. A 12 só depois de haver dados de calibração.

---

## 7. Pesquisas: Nostradamus, Chico Xavier e TCI

As três pesquisas foram feitas em 10/dez/2026 e depois conferidas. Cada arquivo termina com uma seção **"Verificação"** que lista o que foi confirmado e o que foi corrigido.

### 7.1 Nostradamus → [`pesquisa-nostradamus.md`](<../../pesquisa/pesquisa-nostradamus.md>)

Fontes primárias baixadas em [`fontes/nostradamus/`](<../../fontes/esoterismo/pd/nostradamus/FONTES.md>): Garencières (1672, Project Gutenberg) e Le Pelletier (1867, Wikisource).

- *Les Prophéties*: 942 quartetos, mais o Prefácio a César (1555) e a Epístola a Henrique II (1558), que são as únicas descrições do método nas palavras dele.
- O método descrito: noite, solidão, mente esvaziada, uma "chama tênue" com uma "voz", mais cálculo astrológico. A "bacia de água" é lenda posterior. **Nenhum quarteto fala de máquinas que falam**; o mais próximo são "bestas que falam", um prodígio clássico.
- **Isso prevê o projeto? Não.** A obscuridade era deliberada, os "acertos" são sempre identificados depois do fato, e os trechos foram encontrados porque o tema do projeto guiou a busca (viés de confirmação). Toda aproximação com o projeto está marcada como [INTERPRETAÇÃO].
- O que dá para aproveitar: um relato histórico do estado mental de "escuta", que sugere uma variável a registrar (estado do operador antes da sessão); a imagem do "sinal tênue e intermitente" como metáfora; e o alerta contra a "voz fingida" (IV.24) como abertura da seção de controles.
- Correções da verificação: a variante "proferer" de I.1 não está em Le Pelletier; "*possum errare*" (Garencières) contra "*possum non errare*" (Le Pelletier); Jâmblico, Plínio e Tito Lívio confirmados.

### 7.2 Chico Xavier → [`pesquisa-chico-xavier.md`](<../../pesquisa/pesquisa-chico-xavier.md>)

- **Documentado:** no Pinga-Fogo de 20/12/1971, Chico **não profetiza aparelho nem data**. Diz que Emmanuel pede "os mais ardentes votos para que a ciência do mundo atinja esta realização", condicionado a "que coletivamente sejamos merecedores" (*Dos Hippies aos Problemas do Mundo*, cap. 16). É a citação segura, e combina com um projeto que pede investigação.
- **Relatado por terceiros:** "haveremos de fabricar aparelhos" depois de julho de 2019 vem de um relato de Geraldo Lemos Neto (2011) sobre uma conversa de 1986. Há uma testemunha só, a data passou e o relato é contestado dentro do próprio meio espírita. Se for citado, deve ser como relato.
- **Só atribuído:** "o telefone só toca de lá para cá" não tem fonte localizada. No livro com Herculano Pires (*Diálogo dos Vivos*, **1974**, ano corrigido na verificação), o telefone aparece como metáfora **contra** a ideia de falar com os mortos com facilidade. Não há fonte para "interfone".
- Ligação com o projeto: o REG não é um "telefone para o outro lado". A analogia mais próxima na literatura psicografada é o psicoscópio de André Luiz, um medidor. O argumento do "telefone que ninguém atende" (doc 3) é coerente como ideia religiosa, mas, se usado para explicar um resultado nulo, torna a teoria irrefutável.

### 7.3 TCI / EVP → [`pesquisa-tci.md`](<../../pesquisa/pesquisa-tci.md>)

- **Histórico:** Edison (o "spirit phone" é mais lenda de imprensa do que projeto documentado), Jürgenson, Raudive, Spiricom (nunca replicado), Senkowski, Schreiber, Bacci e Sonia Rinaldi. As fontes estão classificadas como [A] acadêmica, [B] imprensa/referência e [C] proponente.
- **Pesquisa controlada:**
  - Barušs 2001: nada claramente anômalo.
  - Barušs 2007: 9 acertos em 11 perguntas sim/não, p=0,042. A verificação acrescentou que o gerador era **pseudoaleatório** (WordPerfect), que 10 das 11 perguntas foram feitas na última sessão, sem plano registrado, e que havia uma médium presente.
  - MacRae 2005 e Cardoso 2012: positivos, mas sem julgamento cego contra trechos de controle.
  - Nees & Phillips 2015 e Williams & Blagrove 2022: o *priming* paranormal faz as pessoas ouvirem mais vozes, mas só 13% concordam sobre o conteúdo.
- **Críticas:** pareidolia, interferência de rádio, artefatos de processamento, expectativa, falta de replicação controlada, fraude ou autoengano. Leitura equilibrada: as críticas não provam que nunca houve nada, mas o campo não tem um experimento controlado, cego, pré-registrado e replicado.

**Como a TCI se conecta ao projeto.** A TCI é a versão "voz e mensagem" da mesma pergunta que a T.R.I. faz em versão estatística. O doc 1 já tenta explicar as vozes de EVP ("sussurradas e metálicas"), e a pergunta "consciências não encarnadas afetam o REG?" (doc 9) é, na prática, uma TCI quantitativa. O hardware do projeto já tem o que serve: ruído físico de banda larga, blindagem, protocolo tripolar com baseline, hash prévio e análise automática. A pesquisa propõe dois níveis:

1. **Nível 1, recomendado primeiro: REG como canal sim/não.** Perguntas com resposta lacrada e desconhecida do operador, codificação fixada antes, teste binomial pré-registrado, sessões *sham* com uma segunda placa, análise cega e replicação obrigatória. Usa o hardware que já existe e não depende de ninguém interpretar som. Detalhe importante da verificação: o PRNG **não** pode ser tratado como controle garantidamente nulo, porque o único positivo de Barušs veio de um gerador pseudoaleatório. Ele deve entrar como condição pré-registrada, com hipótese própria.
2. **Nível 2: EVP de áudio com controles.** Gravar o ruído do próprio circuito em vários canais (caixa ativa, caixa gêmea, carga resistiva), monitorar RF com SDR, sortear blocos de "convite" e de controle, usar juízes cegos e sem *priming*, teste de correspondência pergunta-resposta e concordância entre juízes.

Esse caminho dá à pergunta do dono (comunicação com o "outro lado") uma forma testável e diferente do que o campo fez em 60 anos, desde que os critérios de sucesso e de fracasso sejam fixados antes.

### 7.4 Material complementar

A pasta [`pensadores/`](<../../pesquisa/pensadores/>) tem quatro frentes de pesquisa sobre as quatro perguntas do projeto (ação e reação moral, intenção sobre matéria, REG, TCI):

- [`ciencia.md`](<../../pesquisa/pensadores/ciencia.md>)
- [`religiao.md`](<../../pesquisa/pensadores/religiao.md>)
- [`espiritualidade.md`](<../../pesquisa/pensadores/espiritualidade.md>)
- [`pontes-e-ceticos.md`](<../../pesquisa/pensadores/pontes-e-ceticos.md>), que reúne quem tentou unir ciência e espiritualidade com método e os céticos mais fortes que o projeto precisa enfrentar

Esta síntese não as detalha.

---

## Pontos fortes a preservar

- A pergunta é clara e o núcleo é testável: o REG desvia ou não sob condições definidas antes.
- O doc 2.1 já pensa em pré-registro, cegamento e compromisso criptográfico. Isso é raro em projetos desse tipo.
- O doc 4 e o artigo 00 dizem com honestidade que uma sessão não prova nada e que o efeito é minúsculo. O doc 8 aceita o resultado nulo como resultado válido.
- A documentação técnica é bem organizada (ordem de leitura, BOM, manual, troubleshooting), e 3 dos 4 scripts funcionam.
- A biblioteca de referências tem fontes primárias reais, e os números principais conferem.
- O custo é baixo e o projeto foi pensado para ser replicado por outras pessoas.

O que separa o projeto de uma contribuição séria não é falta de ideia nem de esforço. É uma camada de método (pré-registro, poder estatístico, critério de fracasso, controles de artefato) e de calibração do discurso (hipótese apresentada como hipótese). As duas coisas estão ao alcance com o material que já existe.
