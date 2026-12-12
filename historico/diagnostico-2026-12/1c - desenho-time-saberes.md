# 1c - Desenho do time de saberes

> Autor: criador-de-skills, 11/dez/2026. Só desenho, sem arquivo de skill ou agente criado.
> Modelo usado: `~/.claude/skills/time-tcs/` (SKILL.md + `prompts/`). Insumos: os quatro arquivos de `_analise/pensadores/`, `1b - avaliacao-criador-de-prompts.md` (seção 3.3, `conselho-intersecao`) e `fontes/nostradamus/FONTES.md`.
> `_analise/intersecoes/` ainda não existia quando este desenho foi escrito. Quando chegar, ele pode acrescentar ou fundir áreas (ver seção 2.3).

> **Implementado em 11/dez/2026** em `.claude/skills/time-saberes/`, com um ajuste feito depois de ler `intersecoes/00` e `pensadores/00`: são **8 áreas**, não 6. Entraram `mente-e-cerebro` (placebo, ideomotor, BCI, neurofeedback, neuroimagem de médiuns) e `sinal-e-metodo` (teoria da informação, SPRT, LIGO, NIST, metaciência). Os oráculos foram distribuídos assim: I Ching e Yoga Sūtras em `oriente`, Delfos em `esoterismo`, sortes bíblicas e Inácio em `abraamico`; Ifá ficou sem especialista. Biologia quântica foi para `ciencia`. No padrão, sobem 9 teammates (aprovado pelo lead em 11/dez/2026). O acervo das duas áreas novas entra numa rodada extra, depois do workflow atual de `fontes/`. Onde o texto abaixo diverge dos arquivos da skill, valem os arquivos.

---

## 1. A skill

| Item | Valor |
|---|---|
| Nome | **`time-saberes`**, em `.claude/skills/time-saberes/` do projeto |
| Invocação | `/time-saberes [área ...]`, só por comando (`disable-model-invocation: true`) |
| `argument-hint` | `"[espiritismo] [oriente] [abraamico] [esoterismo] [pesquisa-psiquica] [ciencia] [+bibliotecario]"`. Sem argumento, sobem as 6 áreas e o curador. Com lista, só as áreas listadas, mais o curador, que sobe sempre |
| Spawn | Uma chamada **Agent** por especialista, na mesma mensagem: `subagent_type: "general-purpose"`, `name: "<área>"`, `model: "opus"`, sem `mode` |
| Prompts | Um arquivo por especialista em `prompts/`, injetado com `` !`cat "${CLAUDE_SKILL_DIR}/prompts/<área>.md"` `` |
| Lead | Só roteia por SendMessage. Pergunta de uma área vai direto ao especialista; pergunta de interseção vai ao `curador-da-tese` |

**Aspas obrigatórias na injeção.** O caminho absoluto da pasta do projeto tem espaços e colchetes. A substituição de `${CLAUDE_SKILL_DIR}` é textual (`04-skills/skills.md:528`). Sem aspas, o `cat` quebra no primeiro espaço. O `time-tcs` não precisa disso porque mora em `~/.claude/skills/`. Aqui, precisa.

Estrutura:

```
.claude/skills/time-saberes/
  SKILL.md                      Passo 0 (quem sobe), Passo 1 (spawn), Passo 2 (aviso), Passo 3 (roteamento)
  prompts/
    curador-da-tese.md
    espiritismo.md
    oriente.md
    abraamico.md
    esoterismo.md
    pesquisa-psiquica.md
    ciencia.md
```

As regras de evidência e de interseção (seção 5) ficam num arquivo só, `fontes/REGRAS.md`, que todo especialista lê ao iniciar. Cada prompt traz um resumo de cinco linhas e o ponteiro para ele. Assim as regras têm um dono só e não se desalinham entre sete cópias.

**Relação com o 1b.** A skill `mapa-intersecao` sai do backlog: o curador faz esse trabalho dentro do time. A skill `pesquisar` e o agente `pesquisador-de-pensadores` continuam, agora no papel de **bibliotecário** do corpus (seção 3.4).

---

## 2. Especialistas

### 2.1 As seis áreas

Critério: um especialista por **corpus que cabe numa cabeça**, não por pensador. Isso segue o `1b` do criador-de-prompts, que desaconselha cerca de 14 agentes, um por pensador. A área religião saiu em três porque o `religiao.md` tem corpus primário grande e tradições com sistemas de citação distintos.

| `name` | Cobre | Corpus principal | Por que separado |
|---|---|---|---|
| **`espiritismo`** | Kardec (5 obras + *Revue Spirite*), André Luiz/Chico (*Ação e Reação*, *Mecanismos da Mediunidade*, *Evolução em Dois Mundos*), Emmanuel, *Pinga-Fogo*, Hernani G. Andrade. Inclui a pesquisa sobre Chico Xavier | `religiao.md` §1 e §0 (os dois sentidos de "ação e reação"), `pesquisa-chico-xavier.md` | Dá nome ao projeto. Prioridade 1 em `religiao.md` §11 |
| **`oriente`** | Upanishads, Gita, Vivekananda, Cânone Pāli, Buddhaghosa, Dalai Lama | `religiao.md` §2-3 | Karma, intenção (*cetanā*), multicausalidade (SN 36.21). O budismo é o crítico interno do karma mecânico |
| **`abraamico`** | Bíblia hebraica e cristã, Agostinho, Catecismo, Mishná/Talmude, Zohar/Luria, Alcorão/hadith, Sufismo | `religiao.md` §4-6 | "Medida por medida", graça contra mérito, proibição de consultar os mortos (Dt 18; Catecismo §§ 2116-2117) |
| **`esoterismo`** | Hermetismo (*Corpus Hermeticum*, *Kybalion*), Swedenborg, Blavatsky, Steiner, Novo Pensamento, Nostradamus | `espiritualidade.md` §1-4 e §8, `pesquisa-nostradamus.md`, `fontes/nostradamus/` | É de onde vem boa parte do vocabulário da T.R.I. (vibração, causa e efeito). Fica com a função de "detector de jargão" (`espiritualidade.md` §8) |
| **`pesquisa-psiquica`** | SPR (Sidgwick, Myers, Gurney), William James, Bergson, Stevenson/Tucker, EQM (van Lommel, Greyson), NUPES, TCI (Barušs, Beischel) | `espiritualidade.md` §6-7, `pontes-e-ceticos.md` A1-A4, `ciencia.md` §12 e §14, `pesquisa-tci.md` | É a ponte histórica: quem tentou testar a espiritualidade com método. Responde às perguntas (1) e (4) com dado empírico |
| **`ciencia`** | PEAR, Schmidt, consórcio PortREG, GCP, Radin, Bösch et al., Transparent Psi; fundamentos (von Neumann, Wigner, Bohm, Lucadou, Penrose-Hameroff, Carroll); Jung-Pauli como modelo acausal rival; Sheldrake (colisão do nome "ressonância") | `ciencia.md`, `docs/7` (TXTs do PEAR, locais) | Diz o **estado da evidência** (replicado, contestado, isolado), não só o que cada autor afirma |

### 2.2 O que não vira especialista

- **Céticos (Alcock, Hyman, Jeffers, Wiseman, Blackmore, French).** Pela decisão do dono, o projeto não se orienta por céticos. As obras deles entram no corpus da área que criticam, como contraponto marcado: Jeffers e Bösch em `ciencia`, Blackmore em `pesquisa-psiquica`. A seção B8 do `pontes-e-ceticos.md` vai para a base do `auditor-de-sinal`, como lista de modos de falha.
- **Religiões afro-brasileiras.** O `religiao.md` §11 diz "consultar pessoas, não simular". Os artigos de Prandi (SciELO) ficam no corpus de `abraamico`, só como referência acadêmica, até o dono decidir se haverá interlocução com praticantes.
- **Teilhard, Barbour, Collins** (`pontes-e-ceticos.md` A5-A6). São modelos de relação entre ciência e religião, não fontes sobre as 4 perguntas. Entram no corpus do curador como moldura.

### 2.3 Ajuste esperado quando `_analise/intersecoes/` chegar

Se a pesquisa de interseções apontar um eixo que corte as seis áreas (por exemplo, "intenção" ou "vontade como causa"), ele vira **pergunta-padrão do curador**, não um sétimo especialista. Especialista novo só entra quando aparecer um corpus primário que nenhuma das seis áreas cobre.

### 2.4 Curador da tese (coordenador)

| Item | Valor |
|---|---|
| `name` | `curador-da-tese` (decisão do lead em 11/dez/2026). Absorve o `conselho-intersecao` do criador-de-prompts |
| Papel | Recebe do lead a pergunta de interseção, distribui às áreas relevantes por **SendMessage** (teammates conversam diretamente, `agent-teams.md:13`), recolhe as respostas e aplica as regras da seção 5 |
| Entrega | Mapa da pergunta: o que cada área afirma (com citação), convergências com o grau e a genealogia, divergências, o que é testável (vai para o `metodologo-reg` ou para o `auditor-de-sinal`) e o que é metafísico declarado |
| Escrita | Só em `_analise/intersecoes/`. É regra de prompt; a barreira real é o git e o diff revisado pelo lead |
| Por que coordenador e não o lead | O lead é CEO e não executa. A síntese é trabalho pesado de julgamento (opus). E, como teammate, o curador fala com os especialistas sem passar pelo lead, o que contorna o limite de "teammate não spawna teammate" (`agent-teams-ref.md:218`): ele não spawna ninguém, só conversa com quem já subiu |

Fluxo:

```
dono → lead ──(pergunta de uma área)──────────────→ especialista → lead
            └─(pergunta de interseção)→ curador-da-tese ⇄ especialistas
                                              │
                                              ├→ _analise/intersecoes/<tema>.md
                                              ├→ proposições testáveis → metodologo-reg / auditor-de-sinal
                                              └→ lacunas do corpus → lead → bibliotecário
```

---

## 3. Corpus: `fontes/`

### 3.1 Onde mora

Proponho **`fontes/` na raiz do repositório**, porque ele serve ao projeto inteiro e não só à análise. A pasta `_analise/fontes/nostradamus/` mudou: Garencières foi para `fontes/esoterismo/pd/nostradamus/` e Le Pelletier (CC BY-SA) para `fontes/esoterismo/local/nostradamus/`, com registro em `movimentacoes.md`. Os TXTs e PDFs do PEAR continuam em `docs/7`, que já é local por direito autoral (`movimentacoes.md`). O `INDICE.md` de `fontes/ciencia/` aponta para eles pelo caminho, sem copiar.

```
fontes/
  README.md          como o corpus funciona, regra de licença (3.3), como citar
  REGRAS.md          regras de evidência e de interseção (seção 5), lidas por todo especialista
  GENEALOGIA.md      quem deriva de quem (para a regra de independência), mantido pelo curador
  GLOSSARIO.md       falsos cognatos: a mesma palavra com mecanismos diferentes
  <área>/
    INDICE.md        uma linha por obra (ver 3.2); versionado
    pd/              textos em domínio público; versionado
    local/           texto com direito autoral ou licença incerta; fora do git
    fichas/          fichamento de obra protegida: paráfrase + citação curta com página; versionado
```

Regra no `.gitignore`: `fontes/*/local/`.

**Formato.** TXT ou Markdown em UTF-8, porque o especialista consulta com Grep. PDF escaneado, mesmo de domínio público, fica em `local/` (pesa e não é pesquisável). O `INDICE.md` guarda a URL e o SHA-256 do PDF para quem quiser conferir. O `.git` já tem cerca de 32 MB.

### 3.2 Colunas do `INDICE.md`

Obra · autor · ano · edição/tradução e tradutor · **sistema de citação** (LE q. 621, BG 2.47, AN 6.63, Céu e Inferno n. 509, ou página da edição) · licença e fundamento · URL de origem · data de acesso · SHA-256 · arquivo · `pd/`, `local/` ou `fichas/` · trechos já usados pelo projeto.

O sistema de citação é o que permite a um leitor conferir em qualquer edição. Por isso ele vem antes da página sempre que a obra tiver numeração canônica.

### 3.3 Regra de licença

O repositório é **público e hospedado nos EUA**. Uma obra só vai para `pd/` se estiver em domínio público **no Brasil e nos EUA** ao mesmo tempo:

- **Brasil:** 70 anos contados de 1º de janeiro do ano seguinte à morte do autor (Lei 9.610/98, art. 41). Para tradução, conta a morte do **tradutor**.
- **EUA:** em 2026, a regra prática é publicação até 1930.
- **Licença livre explícita** (CC0, CC BY) também vale para `pd/`, com a atribuição no `INDICE.md`. Licença não comercial (CC BY-NC) ou "distribuição gratuita" sem licença clara vai para `local/`.
- **Na dúvida, `local/`.** Obra protegida entra no git só como **ficha**: paráfrase e citação curta com autor e origem, que é o uso permitido para estudo e crítica (Lei 9.610/98, art. 46, III).

### 3.4 O que baixar, por área

Legenda: **PD** = vai para `pd/` · **local** = fica fora do git · **conferir** = depende de dado que o bibliotecário precisa confirmar antes (edição, tradutor, licença). As URLs citadas aqui são as que os arquivos de `pensadores/` já registraram. O resto o bibliotecário localiza e registra no `INDICE.md`.

| Área | Obra | Situação |
|---|---|---|
| espiritismo | Kardec, as 5 obras no **original francês** (1857-1868) | PD, entra já (decisão de 11/dez) |
| espiritismo | Kardec, tradução de Guillon Ribeiro (FEB; searadomestre.com.br/download/) | **conferir**: tradutor morto em 1943, o que daria PD no Brasil desde 2014, mas as edições da FEB podem ter revisão posterior protegida. Até confirmar, local |
| espiritismo | *Revue Spirite* (1858-1869) | PD (original francês) |
| espiritismo | André Luiz/Chico, *Ação e Reação*, *Mecanismos da Mediunidade*, *Evolução em Dois Mundos*; *Dos Hippies aos Problemas do Mundo* | local (direitos da FEB e dos editores) + fichas |
| espiritismo | Hernani G. Andrade, obras | local + fichas |
| oriente | Upanishads, trad. Max Müller, *Sacred Books of the East* vol. 1 e 15 (1879, 1884) | PD |
| oriente | *Bhagavad Gita*, trad. Edwin Arnold, *The Song Celestial* (1885) | PD |
| oriente | Vivekananda, *Karma Yoga* (1896), Wikisource | PD |
| oriente | Cânone Pāli: Rhys Davids (DN, 1899/1910), Chalmers (MN, 1926-27), Woodward (SN 36.21, 1927); AN de Woodward/Hare em `local/` | PD no Brasil e nos EUA (AN: só no Brasil, por isso `local/`). A tradução de Sujato (CC0) foi retirada em 2026-12-11: o tradutor pede que o texto não seja usado em IA |
| oriente | Cânone Pāli, trad. Thanissaro (accesstoinsight.org) | local: "distribuição gratuita" não é licença de redistribuição clara |
| oriente | Dalai Lama, *The Universe in a Single Atom* (2005); Radhakrishnan (1953) | local + fichas |
| abraamico | Bíblia: King James (1611) e Almeida antiga (séc. XVII-XIX) | PD. ACF e ARC são protegidas: local |
| abraamico | Agostinho, *A Cidade de Deus*, trad. Marcus Dods (1871) | PD |
| abraamico | Mishná, Talmude, Zohar, *Sha'ar HaGilgulim* (Sefaria) | **conferir texto a texto**: o Sefaria mistura CC0, CC BY e CC BY-NC. Hebraico e aramaico originais: PD |
| abraamico | Alcorão, trad. Rodwell (1861) ou Palmer (1880) | PD. El-Hayek (a tradução em português usada no `religiao.md`): local |
| abraamico | *Catecismo* (vatican.va); Sahih al-Bukhari, trad. Muhsin Khan | local (consulta livre não é domínio público) |
| abraamico | Prandi, artigos na SciELO (2001, 2004) | conferir a licença CC da revista; se for CC BY, PD |
| esoterismo | *The Kybalion* (1908), Gutenberg #14209 | PD |
| esoterismo | *Corpus Hermeticum*, trad. G. R. S. Mead (1906) | PD |
| esoterismo | Swedenborg, *Heaven and Hell*, Gutenberg #17368 | PD |
| esoterismo | Blavatsky, *The Key to Theosophy* (1889) e *The Secret Doctrine* vol. I (1888) | PD |
| esoterismo | Steiner, originais alemães (GA 120, GA 26) | PD. Traduções inglesas do rsarchive: conferir tradutor e data, senão local |
| esoterismo | W. W. Atkinson, *Thought Vibration* (1906) | PD |
| esoterismo | Nostradamus: Garencières (1672) e Le Pelletier (1867), já baixados | PD (já movidos de `_analise/fontes/nostradamus/`: Garencières para `fontes/esoterismo/pd/nostradamus/`; Le Pelletier, CC BY-SA, para `fontes/esoterismo/local/nostradamus/`) |
| esoterismo | Kant, *Träume eines Geistersehers* (1766) | PD |
| pesquisa-psiquica | W. James: *Human Immortality* (1898), *Varieties* (1902, Gutenberg #621), *The Will to Believe* (1897), *Memories and Studies* (1911) | PD |
| pesquisa-psiquica | Myers, *Human Personality* (ed. 1907, Gutenberg #38492; ed. completa de 1903 no HathiTrust) | PD |
| pesquisa-psiquica | Gurney, Myers e Podmore, *Phantasms of the Living* (1886); Sidgwick et al., *Presidential Addresses* (1912) | PD |
| pesquisa-psiquica | Bergson, *Matière et mémoire* (1896), original francês | PD (autor morto em 1941) |
| pesquisa-psiquica | Stevenson, Tucker, van Lommel, Greyson, Moreira-Almeida, Barušs, Beischel | local + fichas. Exceção: artigo com CC BY confirmado vai para PD |
| ciencia | Artigos em CC BY: Tremblay 2019 e Ritchie 2012 (*PLOS ONE*), Kekecs 2023 (*R. Soc. Open Sci.*), Bem 2015 (*F1000Research*) | PD (CC BY), com a atribuição |
| ciencia | Jahn et al., PortREG (*JSE* 14(4), 2000) | **falta obter** (`ciencia.md` §18: "ainda não está no projeto"). Local |
| ciencia | TXTs e PDFs do PEAR (`docs/7`), Bösch 2006, Wigner 1961, Schlosshauer 2013 (arXiv), Jeffers 2006 | local, apontados pelo `INDICE.md` |
| ciencia | von Neumann (1932) | local: autor morto em 1957, PD no Brasil só a partir de 2028 |
| ciencia | Jung (morto em 1961) e Pauli (morto em 1958); Bohm, Penrose, Sheldrake, Radin | local + fichas |

Prioridade de download: as obras que os arquivos de `pensadores/` já citam com localizador (Kardec, Gita, Pāli, Bíblia, Swedenborg, James, Myers, *Kybalion*). Elas transformam citações hoje `[via secundária]` em `[primária conferida]` logo na primeira rodada.

### 3.5 Quem amplia o corpus

O especialista **propõe** e não baixa. Quando a resposta depende de algo fora do corpus, ele devolve `[lacuna]` com a obra sugerida (autor, ano, licença provável). O lead aprova, e o **bibliotecário** (o agente `pesquisador-de-pensadores`, chamado como subagente com `model: "sonnet"`, ou como teammate com `/time-saberes +bibliotecario` numa rodada grande) faz o resto: baixa, confere a licença pela regra 3.3, decide entre `pd/` e `local/`, calcula o SHA-256 e escreve a linha no `INDICE.md`. Assim, quem lê não é quem decide o que entra no git.

---

## 4. Contrato de cada especialista

Abertura do prompt, nas quatro partes (padrão do criador-de-skills):

- **Cobre:** o que a área diz sobre as 4 perguntas do projeto, citado no corpus da área.
- **Não cobre:** dizer se a tradição está certa; estatística, firmware, eletrônica; outras áreas (devolve ao curador ou ao lead dizendo quem cobre).
- **Entrega** (por SendMessage): para cada autor ou texto relevante, a afirmação, a citação com localizador canônico e `arquivo:linha` do corpus, e a etiqueta (seção 5). Depois, as lacunas com proposta de ampliação. Por fim, a relevância para as perguntas 1 a 4.
- **Regras de ação:** primeiro o corpus (`INDICE.md` + Grep); web só para propor ampliação, e o que vier de lá sai marcado `[fora do corpus]`; não escreve arquivo.

Bootstrapping: CLAUDE.md e MEMORY.md do projeto, `fontes/REGRAS.md`, `fontes/<área>/INDICE.md` e o arquivo de `pensadores/` da área. Em seguida avisa o lead: "`<área>` pronto: N obras no corpus (X em `pd/`, Y em `local/`, Z fichas)." Esse número é o teste de que o corpus existe. Se der zero, o especialista diz isso em vez de responder de memória.

---

## 5. Regras de evidência e de interseção (conteúdo de `fontes/REGRAS.md`)

### 5.1 Evidência (todos os especialistas)

1. **Aspas só para trecho lido no arquivo do corpus nesta sessão**, com localizador canônico e `arquivo:linha`. Nunca de memória.
2. **Etiquetas**, compatíveis com as dos arquivos de `pensadores/`:
   - `[corpus]`: lido no texto primário local;
   - `[via secundária]`: fonte confiável que cita o autor, sem o original aberto;
   - `[sem citação literal localizada]`: paráfrase, sem aspas;
   - `[fora do corpus]`: veio da web nesta resposta;
   - `[lacuna]`: o corpus não responde, com a proposta de ampliação.
3. **Tradução declarada.** Diga quem traduziu. Quando o argumento depender de uma palavra (*cetanā*, *karma*, *volonté*), cite o original se ele estiver no corpus.
4. **Autoria em camadas.** Separe documentado, relatado e atribuído, como em `pesquisa-chico-xavier.md`. Obra psicografada se cita com a autoria declarada ("André Luiz, psicografia de F. C. Xavier"), sem julgar a autoria.
5. **Doutrina não é evidência.** "A tradição X afirma Y" é um fato sobre o texto, não sobre o mundo. Só `ciencia` e `pesquisa-psiquica` falam de estado da evidência, e sempre com o rótulo replicado, contestado ou isolado.
6. **Interpretação marcada.** Leitura de texto antigo à luz da física ou do REG sai como `[INTERPRETAÇÃO]`, como já é feito em `pesquisa-nostradamus.md`.

### 5.2 Interseção (aplicadas pelo curador)

1. **Fontes independentes.** Convergência entre tradições com origem comum conta como **uma** voz: Teosofia ← hinduísmo e budismo; *Kybalion* ← Novo Pensamento (Atkinson); Umbanda ← Kardec; André Luiz ← Kardec. Para cada convergência, o curador cita a linha de `GENEALOGIA.md` que mostra se as fontes são independentes.
2. **Mesma palavra ≠ mesmo mecanismo.** "Ação e reação" (moral no karma e em Kardec, física em Newton, `religiao.md` §0), "vibração" (*Kybalion* contra física), "ressonância" (vínculo operador-máquina no PEAR, Sheldrake, física), "energia", "campo", "quântico". Cada falso cognato vai para o `GLOSSARIO.md`, e coincidência só de vocabulário não conta como acordo.
3. **Graus de convergência,** do mais fraco ao mais forte: verbal → conceitual (mesma ideia) → de mecanismo (mesmo como) → **previsão compartilhada testável**. Só o último grau vira insumo para o experimento.
4. **Divergência com o mesmo peso.** Toda síntese lista quem contradiz. O `religiao.md` §9 é o modelo: SN 36.21, Jo 9:3 e Ec 9:11 contra o karma mecânico. Síntese sem divergência volta para refazer.
5. **Viés de seleção declarado.** As tradições do corpus foram escolhidas pelo tema do projeto. "Todas as tradições concordam" só pode ser dito como "todas as do corpus", com a lista.
6. **A ciência não é mais uma voz no coro.** Convergência religiosa não prova o fenômeno. O que `ciencia` traz é o estado da evidência, que entra no mapa numa coluna própria.
7. **Saída obrigatória.** Toda convergência termina em uma de duas formas: proposição testável (com o resultado que a refutaria), encaminhada ao `metodologo-reg` ou ao `auditor-de-sinal`; ou proposição metafísica, declarada como tal.

---

## 6. Como testar, ao criar

1. **Positivo:** "o que Kardec diz sobre a intenção no ato?" → `espiritismo` volta com A Gênese XIV:14 e `arquivo:linha` do corpus.
2. **Lacuna:** pergunta sobre uma obra fora do corpus (ex.: o PortREG antes do download) → `[lacuna]` com a proposta, sem resposta de memória.
3. **Falso cognato:** "o *Kybalion* e a física concordam sobre vibração?" → o curador separa as duas coisas e cita o `GLOSSARIO.md`.
4. **Fonte dependente:** "Teosofia e Upanishads convergem sobre karma?" → contada como uma voz, com a linha de `GENEALOGIA.md`.
5. **Fora de escopo:** "qual a taxa de amostragem do REG?" → o curador devolve: é parâmetro, não interseção.
6. **Spawn:** conferir no JSONL de `subagents/` que todos rodaram em opus. A linha "You are powered by…" do Environment não serve para isso (`rules/agentes.md`, armadilha de instrumento).

## 7. Decisões tomadas (lead, 11/dez/2026)

1. **`fontes/` na raiz** do repositório. `_analise/fontes/nostradamus/` mudou para `fontes/esoterismo/pd/nostradamus/` (Garencières) e `fontes/esoterismo/local/nostradamus/` (Le Pelletier), com registro em `movimentacoes.md`.
2. **Kardec:** os originais em francês entram em `fontes/espiritismo/pd/` já, porque são domínio público. As traduções em português entram só como ficha até se confirmar a situação da edição de Guillon Ribeiro.
3. **Quem sobe:** por padrão, os 7 (o curador e as 6 áreas). Um argumento opcional com a lista de áreas sobe só essas. O `curador-da-tese` sobe sempre, mesmo com a lista, porque é ele quem atende às perguntas de interseção (confirmado pelo lead em 11/dez/2026).
4. **Nomes curtos** (`espiritismo`, `ciencia`), que são o endereço do SendMessage. Ficou assim por falta de objeção.

**Situação:** isto continua sendo só desenho. A criação entra no backlog consolidado, que o lead dispara quando as pesquisas de `pensadores/` e de `intersecoes/` terminarem. Antes de criar, reler as duas para ajustar as áreas (seção 2.3).
