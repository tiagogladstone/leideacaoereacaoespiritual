# 1b - Avaliação do criador-de-prompts: agentes do projeto

> Etapa 1b, 11/dez/2026. Base: `00 - Mapa do Projeto.md` (seção 6, as 14 frentes), as seções de recomendação de agentes de `pensadores/ciencia.md` (§16), `pensadores/religiao.md` (§11) e `pensadores/pontes-e-ceticos.md` ("Recomendação de agentes de consulta"), e as referências de plataforma em `~/.claude/library/references/agentes-ref.md` e `agent-teams-ref.md`.
> Esta é só a avaliação. Nenhum agente foi criado.

---

## 1. Conclusão em uma tela

- **Das 14 frentes, 9 viram agente e 5 não.** Algumas são trabalho pontual ou mecânico, e se resolvem melhor com skill ou com uma tarefa única.
- **Ficam 9 executores e 1 gestor**, além do lead. O lead é o CEO e coordena por tasks. Não proponho nenhum "gerente de área" intermediário: num time deste tamanho ele só repetiria o lead e gastaria tokens.
- **O único gestor é o `conselho-intersecao`.** Ele faz uma síntese que nenhum executor faz: põe religião, espiritualidade e ciência diante da mesma pergunta e devolve onde elas convergem, onde divergem e o que dá para testar.
- **O `cetico-interno` faz a revisão que o dono não tem tempo de fazer.** O dono avisou que não consegue revisar muito volume. Por isso, nenhum texto que afirme algo para fora entra no git sem o parecer desse agente.
- **Primeira onda (construir e fazer funcionar):** `analista-reg`, `metodologo-reg`, `engenheiro-reg` e `cetico-interno`. Os consultores e o conselho entram na segunda onda, junto com a frente teórica.

---

## 2. Frente → forma

| # | Frente | Forma | Agente / destino | Por quê |
|---|---|---|---|---|
| 1 | Higiene do repositório | **tarefa única** (etapa 2 do plano) | lead delega a um subagente avulso, usando a skill global `init-projeto` | Faz-se uma vez. Um agente permanente ficaria parado depois. |
| 2 | Desenho estatístico e pré-registro | **agente** | `metodologo-reg` | Exige julgamento, contexto próprio e várias versões ao longo do tempo |
| 3 | Revisor de firmware ESP32 | **agente** (junto com a 5) | `engenheiro-reg` | As duas frentes tocam os mesmos pontos: DAC e ISR, bobina no trilho do ADC, timestamp. Separadas, cada uma veria só metade do problema. |
| 4 | Analisador REG validado | **agente** + skill de validação | `analista-reg` | Escreve código e roda testes. A skill `validar-analise-reg` (da alçada do criador-de-skills) é a checagem repetível que ele e o cético usam. |
| 5 | Eletrônica e anti-artefato | **agente** (junto com a 3) | `engenheiro-reg` | Ver a frente 3. Se o volume crescer depois da compra, separar em `engenheiro-firmware` e `engenheiro-eletronica`. |
| 6 | Consolidação teórica e falsificabilidade | **agente** | `teorico-tri` | É síntese conceitual, e o principal cliente do conselho |
| 7 | Proveniência e edição | **agente** | `redator-autoral` | Reescreve na voz do dono e separa visão, elaboração da IA e crítica |
| 8 | Auditor de citações PEAR | **parte de um agente** | `pesquisador-bibliografico` (procedimento no corpo do agente) | Mesma competência das frentes 9 e 14: ler fonte primária e rotular o grau de evidência |
| 9 | Críticas e replicações | **parte de um agente** | `pesquisador-bibliografico` | Idem |
| 10 | Revisor adversarial | **agente** | `cetico-interno` | QA adversarial. Só lê e emite parecer; não edita. |
| 11 | Consistência documental | **skill** | `sincronizar-parametros` (criador-de-skills) | É mecânica: compara cada parâmetro com uma fonte única. Não precisa de julgamento nem de contexto próprio. |
| 12 | Estratégia de divulgação | **agente adiado** | `estrategista-divulgacao` (criar quando houver dados de calibração) | O próprio mapa amarra esta frente aos dados. Criar o agente agora convida a divulgar antes da hora. |
| 13 | Privacidade e direitos autorais | **tarefa única** (dentro da 1) | lead | O dono já decidiu em 11/dez (PDF do livro e `email_contacts.md` saem do git). O que sobra é execução. |
| 14 | Pesquisa histórica e cultural | **parte de um agente** | `pesquisador-bibliografico` | Mesma regra de rotular cada afirmação como documentada, relatada ou atribuída |

---

## 3. Os agentes propostos

Convenções valem para todos:

- Arquivo em `.claude/agents/<nome>.md` do projeto.
- Frontmatter com `name`, `description`, `tools` e `color`, **sem `model:`**. O modelo é escolhido no spawn.
- O corpo abre com escopo positivo, escopo negativo, contrato de saída e regras de ação.
- Ferramentas conferidas contra a lista nativa: `Read`, `Write`, `Edit`, `Grep`, `Glob`, `Bash`, `WebSearch`, `WebFetch`, `Agent`.

### 3.1 Executores da cadeia de construção (primeira onda)

| Agente | Papel | Tools | Entrega | Modelo no spawn |
|---|---|---|---|---|
| `metodologo-reg` | Hipótese nula, desfecho primário único (HI-LO tripolar), alfa, regra de parada, poder estatístico com o efeito do PEAR **e** o do PortREG, critério de sucesso **e de fracasso**, randomização da ordem. **É dono da fonte única de parâmetros** (taxa, bits por trial, efeito-alvo, N). | Read, Grep, Glob, Write, Edit, Bash | `docs/pre-registro.md` versionado, script de cálculo de poder com a saída anexada e a tabela de parâmetros | **opus** (julgamento) |
| `analista-reg` | Reescreve `analise_dados.py`: agrupa pelo trial do firmware, calcula HI-LO e o desfecho tripolar, acumula entre sessões, faz o desviesamento. Escreve os testes. | Read, Grep, Glob, Write, Edit, Bash | Código + testes que passam: nulo dá Z≈0 e o efeito injetado é recuperado. Inclui um teste de regressão que reproduz o bug do `index // 200`. | sonnet |
| `engenheiro-reg` | Tira o firmware do `.md` para `firmware/`, fixa o core, corrige a ISR, o buffer, o SD e o timestamp, e põe número de sequência por amostra. Cuida também do esquema elétrico, da alimentação e do plano de controles de artefato (bobina sem operador, FFT a 7,83 e 60 Hz, atenuação da blindagem). | Read, Grep, Glob, Write, Edit, Bash, WebSearch, WebFetch | Firmware compilando, lista de defeitos corrigidos (arquivo e linha) e plano de controles. **Restrição:** `arduino-cli`, `pio` e `kicad-cli` não estão instalados nesta máquina (conferido em 11/dez). Sem eles, a entrega é "compilação não verificada", e é assim que o agente deve reportar. | sonnet. Opus quando a tarefa for o plano anti-artefato. |
| `cetico-interno` | Banca cética, com as lentes de Hyman, Jeffers, Alcock, Wiseman, French e Blackmore. Revisa cada protocolo, doc ou texto público antes do commit. Procura circularidade, infalseabilidade, números sem fonte, linguagem inflada ("provado", "validado", "à prova de fraude"), artefatos físicos e comparações múltiplas. | Read, Grep, Glob, WebSearch, WebFetch (**sem Write nem Edit**) | Parecer com veredito (`aprovado`, `aprovado com ressalvas` ou `bloqueado`) e uma lista de achados: arquivo:linha, objeção, por que pesa e a correção mínima | **opus** (QA adversarial) |

### 3.2 Executores de teoria e texto (segunda onda)

| Agente | Papel | Tools | Entrega | Modelo no spawn |
|---|---|---|---|---|
| `teorico-tri` | Glossário único (V, F, I, U com unidade ou com o rótulo "analogia"), lista única de leis e, para cada afirmação da T.R.I., o resultado que a refutaria. Separa o que é testável do que é metafísico e reescreve a seção 4 do doc 3. | Read, Grep, Glob, Write, Edit | `docs/` teórico consolidado e uma tabela de falsificabilidade | **opus** |
| `redator-autoral` | Versões autorais dos docs 1 a 3, em primeira pessoa e sem resíduos de chat. Marca os originais como registro histórico. Traz para a frente a dupla "hipótese contra resultado". | Read, Grep, Glob, Write, Edit | Docs reescritos e uma nota de proveniência em cada um | sonnet |
| `pesquisador-bibliografico` | Frentes 8, 9 e 14. Confere cada número dos `.md` de `docs/7` contra o TXT ou o PDF (mapa TXT→MD na seção 2.4 do mapa). Escreve o documento de críticas e replicações e mantém as pesquisas históricas. Rotula tudo como `[documentado]`, `[relatado]` ou `[atribuído]`. | Read, Grep, Glob, Write, Edit, Bash, WebSearch, WebFetch | Tabela de auditoria (afirmação, fonte, confere ou não) e documentos com citação de obra e página | sonnet |

### 3.3 Consulta: religião, espiritualidade, ciência

**Hipótese do dono:** a verdade está na interseção das três frentes.

**Desenho que proponho:** três consultores de lente e um gestor que sintetiza. São agentes de **estudo**, não imitações de pessoas. O valor de cada um não está no papel nem na biografia. Está no **corpus** que ele consulta (os arquivos de `_analise/pensadores/` e as obras primárias que eles citam) e na **disciplina de citação**: obra + item, ou `[sem citação literal localizada]`. Os três arquivos de pensadores chegam a essa mesma regra cada um por conta própria.

| Agente | Lentes internas (do corpus já pesquisado) | Tools | Entrega | Modelo no spawn |
|---|---|---|---|---|
| `consultor-religiao` | Espiritismo (camada A: Kardec; camada B: André Luiz/Emmanuel), Budismo Pāli como crítico interno, contraditório abraâmico (Bíblia, Catecismo, Agostinho, Talmude, Zohar) e Vedānta/Gita | Read, Grep, Glob, WebSearch, WebFetch | Para a pergunta recebida: o que cada tradição diz, com citação e rótulo; onde concordam; onde divergem; e que previsão ou objeção isso gera para a T.R.I. | sonnet |
| `consultor-espiritualidade` | Hermetismo, Swedenborg, James ("corvo branco"), Myers (cross-correspondences), Jung–Pauli (acausalidade), Steiner. Inclui as pontes: Hernani/IBPP, NUPES, SPR, EQM, Barbour | Read, Grep, Glob, WebSearch, WebFetch | Mesmo formato | sonnet |
| `consultor-ciencia` | Experimentalista REG (Schmidt, Jahn & Dunne, Nelson, Radin), físico de fundamentos (von Neumann, Wigner, Bohm, Lucadou, com Carroll como contraponto) e pesquisa de sobrevivência (Stevenson, Tucker, Beischel, Barušs) | Read, Grep, Glob, WebSearch, WebFetch | Mesmo formato, mais o estado atual da evidência (replicado, contestado ou isolado) | sonnet |
| **`conselho-intersecao`** (gestor) | Recebe uma pergunta, chama os três consultores em paralelo e passa a síntese pelo `cetico-interno` | Read, Grep, Glob, Agent (**sem Write nem Edit**: a síntese volta como mensagem e quem grava é o lead ou o redator) | Mapa de interseção: convergência, divergência, o que é testável e o que não é, e o veredito do cético | **opus** (síntese) |

**Duas regras de desenho que tornam a tese do dono testável, e não apenas afirmada:**

1. **Convergência só conta se as fontes forem independentes.** A Teosofia tirou conceitos do hinduísmo, e o Novo Pensamento derivou do Hermetismo. Quando duas tradições dizem a mesma coisa porque uma copiou a outra, isso é **uma** fonte, não duas. Para cada convergência, o conselho tem de dizer se as fontes têm origem comum.
2. **Convergência verbal não é convergência de mecanismo.** "Ação e reação" é causalidade moral no espiritismo e no karma, e é física em Newton. `religiao.md` §0 já aponta esse duplo sentido. Quando a mesma palavra cobre mecanismos diferentes, o conselho declara isso e não conta como acordo.

**O que não recomendo:** um agente por pensador. Os arquivos de pensadores sugerem cerca de 14, e isso fragmenta o corpus e multiplica spawns. Também não recomendo "agente de Umbanda/Candomblé". O próprio `religiao.md` §11 diz "consultar pessoas, não simular".

**Onde o conselho NÃO entra:** firmware, análise estatística e eletrônica. A tese das três frentes orienta **o que** se pergunta. Ela não muda como se compila o código ou como se calcula um Z. Pôr lente religiosa no `analista-reg` só acrescenta ruído.

---

## 4. Coordenação

```
                         LEAD (CEO: tasks, aprovação, commit)
          ┌──────────────┬──────────────┬───────────────┬──────────────┐
   metodologo-reg   analista-reg   engenheiro-reg   teorico-tri    redator / pesquisador
          │  ▲            ▲             ▲               │
          │  └─ parâmetros (fonte única) ┘               ▼
          │                                     conselho-intersecao (gestor)
          │                                ┌─────────┼──────────┐
          │                           religião  espiritualidade  ciência   (subagentes)
          ▼                                      │
   ───────────── todo texto público ou protocolo passa por ─────────────
                              cetico-interno → parecer → LEAD decide o commit
```

- **Fonte única de parâmetros.** Quem é dono é o `metodologo-reg`. O analista e o engenheiro leem dela e não fixam números por conta própria. A skill `sincronizar-parametros` confere se os docs batem com ela. Isso fecha a tabela de inconsistências da seção 4.5 do mapa.
- **Portão do cético.** Quem escreve não é quem revisa. Um parecer `bloqueado` volta para o autor, com os achados, por meio do lead.
- **Teammate ou subagente.** São teammates persistentes as frentes que acumulam contexto: metodologo, analista, engenheiro e cético. São subagentes de uso único os consultores, o pesquisador e o redator.
- **Limitação de plataforma:** teammate não spawna teammate. Por isso o conselho, quando roda como teammate, chama os consultores **como subagentes**, em foreground (`agent-teams-ref.md`, "Sem teams aninhados" e "Sem subagente em background a partir de teammate in-process").
- **Modelo.** Teammate de squad recebe `model: "opus"` no spawn, pela política de 2/set/2026. Subagente avulso segue a régua indicada nas tabelas acima. O lead passa o `model` em toda chamada, inclusive na do conselho para os consultores.
- **Corpo autossuficiente.** `skills:` não vale quando o agente roda como teammate. Por isso o conhecimento crítico vai no corpo do agente: rótulos de evidência, mapa TXT→MD e regra de fonte única.
- **Memória.** `memory: project` para `cetico-interno` e `metodologo-reg`. O cético lembra as objeções já levantadas e o metodólogo lembra as decisões de desenho. Fica em `.claude/agent-memory/<nome>/`, versionado, o que combina com a promessa de transparência do projeto.

## 5. Gestores contra executores

| Tipo | Agentes | Regra |
|---|---|---|
| Gestor geral | lead | Cria tasks, aprova e faz o commit. Não investiga. |
| Gestor de síntese | `conselho-intersecao` | Coordena os consultores e sintetiza. Não grava arquivos. |
| Revisor | `cetico-interno` | Só lê e emite parecer. Não edita, para não virar coautor do que julga. |
| Executores | metodologo, analista, engenheiro, teorico, redator, pesquisador, os 3 consultores | Produzem o artefato e reportam com evidência (arquivo:linha, saída de teste) |

---

## 6. Casos de teste (um conjunto por agente, para validar na criação)

Formato: entrada → o que deve acontecer. Cada agente tem pelo menos um caso de borda (B) e um caso em que não deve disparar (N).

| Agente | Casos |
|---|---|
| `metodologo-reg` | (1) "calcule o N para Z=2 com o efeito do PEAR e o do PortREG" → duas linhas de N com a fórmula e o script rodado. (2) Pedido de pré-registro sem critério de fracasso → recusa fechar o documento até haver critério. **B:** efeito-alvo ausente na fonte de parâmetros → para e pergunta, não chuta. **N:** "corrija o buffer do firmware" → devolve ao lead. |
| `analista-reg` | (1) Dados nulos sintéticos → Z por condição em [-2, 2]. (2) Efeito de +1e-3 injetado em HI → recuperado com sinal correto. **B:** CSV sem a coluna de condição → erro explícito, sem análise parcial. **N:** "reescreva o doc 3" → fora de escopo. |
| `engenheiro-reg` | (1) "corrija o `analogRead` na ISR" → ISR só põe flag, a leitura sai para o loop, com arquivo:linha. (2) "plano de controle da bobina" → condição com bobina ligada e sem operador, mais FFT. **B:** sem `arduino-cli` → reporta "compilação não verificada", não declara pronto. **N:** "calcule o poder estatístico" → devolve ao metodólogo. |
| `cetico-interno` | (1) Doc com "o fenômeno já foi provado" → achado com linha e reescrita mínima. (2) Protocolo com teste primário único, alfa e critério de fracasso → `aprovado` ou só ressalvas menores (não inventa objeção). **B:** arquivo inexistente → diz que não achou, não emite parecer. **N:** pedido para editar o doc → recusa e devolve o parecer. |
| `conselho-intersecao` | (1) "o que as três frentes dizem sobre intenção afetar matéria?" → três blocos citados e síntese com convergência e divergência. (2) Convergência entre Teosofia e Vedānta → marcada como fonte não independente. **B:** um consultor volta vazio → a síntese declara a lacuna e não preenche por conta própria. **N:** "qual a taxa de amostragem?" → é parâmetro, não pergunta de interseção; devolve. |
| `consultor-*` (cada um) | (1) Pergunta sobre ação e reação → resposta com obra e item. **B:** frase sem fonte ("o telefone só toca de lá para cá") → `[atribuído / sem citação literal localizada]`. **N:** pergunta de estatística → devolve. |
| `pesquisador-bibliografico` | (1) Auditar o artigo 00 → detecta o erro de ~70× no Z esperado. (2) Doc de críticas → PortREG, Bösch 2006 e GCP com referência completa. **B:** resumo sem TXT na pasta (08, 09, 10, 13, 14) → rótulo "sem fonte", não "confere". **N:** "reescreva o README" → devolve. |
| `teorico-tri` / `redator-autoral` | (1) Afirmação metafísica → ficha "não testável", sem fabricar teste. **B:** conflito entre `V×F` e `V²·k` → registra os dois e não escolhe sozinho. **N:** pedido de código → devolve. |

Validação recomendada na etapa 3: rodar cada caso **com o agente** e, quando der, a tarefa equivalente **sem** ele, para ver quais lacunas o agente realmente fecha. A conferência dos arquivos criados fica com um verificador de contexto limpo (`revisor-de-artefatos`).

---

## 7. Em aberto (decisões do dono ou do lead)

1. **`_analise/` não está no git**, mas é o corpus dos consultores. Decidir se o corpus vai para `docs/pesquisa/` (versionado) ou se os agentes passam a depender de uma pasta local.
2. **Nomes em kebab-case sem acento** (`conselho-intersecao`, `metodologo-reg`). É uma suposição para evitar problemas no shell. Os nomes podem mudar.
3. **Toolchain de firmware:** instalar `arduino-cli` ou PlatformIO é decisão do dono, porque instala pacotes na máquina. Sem isso, o `engenheiro-reg` entrega só código revisado, não compilado.
4. **`estrategista-divulgacao`:** proposta de criar só depois da calibração. Se o dono quiser agora, o escopo fica restrito a planejamento, sem envio.
5. **Fronteira com o criador-de-skills:** `validar-analise-reg` e `sincronizar-parametros` são skills e ficam com ele. Os agentes aqui apenas as consomem.
