# 03 - Backlog

> **Data:** 11/12/2026.
> **O que é:** todas as tarefas que saem dos achados do projeto, numa lista só, com ID estável. O `memory/pendentes.md` traz a versão curta (decisões do dono e ondas 0 e 1) e aponta para cá.
> **Base:** `02 - Plano Mestre.md` (o plano que manda), `00 - Mapa do Projeto.md`, as três avaliações `1b`, `1c - desenho-time-saberes.md`, `pensadores/00`, `intersecoes/00`, `ideias-ia/00`, `pesquisa-tci.md` §4 e o `memory/pendentes.md` de 11/dez.
> **Regra de manutenção:** o ID nunca muda nem é reaproveitado. Ao concluir, marque **feito** na coluna Tarefa e registre em `memory/sessoes.md`. Tarefa nova entra no fim da subseção da sua onda, com o próximo ID livre (a partir de T-160).
> **Revisão de completude (11/12/2026):** as linhas marcadas **[crítico]** foram acrescentadas ou corrigidas pelo crítico de completude depois de comparar este backlog com todos os arquivos de `_analise/` e com o estado do disco. O resumo das mudanças está na seção final "Revisão do crítico".

---

## Como ler

**Ondas.** A onda de cada tarefa é a da seção em que ela está.

| Onda | Nome | O que entra |
|---|---|---|
| 0 | Alicerce | Organização do repositório, agentes e skills da primeira onda, acervo `fontes/`, decisões do dono que destravam o primeiro experimento |
| 1 | Primeiro experimento | F0 (instrumento) e F1 (Interfone v0, o Porteiro com microfone), mais o início da Trilha M |
| 2 | Expansão | F2 (TrueRNG e mecanismo), braços da F3, teoria, documentos, referências, agentes da segunda onda, divulgação depois da F1 publicada |
| 3 | Depois de dados | F4, F5, hardware REG, ideias de longo prazo. Quase tudo aqui é **condicional** ao resultado de uma fase anterior |

**Prioridade.** **P0** bloqueia o próximo passo da onda. **P1** é necessária na onda. **P2** melhora, mas não bloqueia. **P3** é condicional ou opcional.

**Estado.** Sem marca = a fazer. **feito** = concluída nesta sessão (etapa 2). **em andamento** = começada, sem entrega final.

**Responsável.** Nome do agente, skill ou teammate. "dono" = só o dono decide ou executa. "lead" = o lead coordena e delega a execução. Agentes ainda a criar aparecem com o nome que o Plano Mestre §8 definiu.

**Origem** (siglas):

| Sigla | Arquivo |
|---|---|
| PM | `plano/plano-mestre.md` |
| Mapa | `historico/diagnostico-2026-12/00 - Mapa do Projeto.md` |
| CC | `historico/diagnostico-2026-12/1b - avaliacao-claude-code-specialist.md` |
| PR | `historico/diagnostico-2026-12/1b - avaliacao-criador-de-prompts.md` |
| SK | `historico/diagnostico-2026-12/1b - avaliacao-criador-de-skills.md` |
| 1c | `historico/diagnostico-2026-12/1c - desenho-time-saberes.md` |
| Pens | `pesquisa/pensadores/00 - Pensadores x Perguntas do Projeto.md` |
| Int | `pesquisa/intersecoes/00 - Interseções - respostas que já existem.md` |
| IA | `pesquisa/ideias-ia/00 - Top ideias com IA.md` |
| TCI | `pesquisa/pesquisa-tci.md` |
| pend | `memory/pendentes.md`, versão de 11/dez/2026 (antes desta reescrita) |
| dec | `memory/decisoes.md` |

---

## Resumo

| Onda | Tarefas | Feitas | Em andamento | Só do dono |
|---|---|---|---|---|
| 0 | 54 (T-001 a T-053, T-148) | 11 | 2 | 20 |
| 1 | 37 (T-054 a T-082, T-149 a T-152, T-156 a T-159) | 0 | 0 | 2 |
| 2 | 43 (T-083 a T-122, T-153 a T-155) | 0 | 0 | 2 |
| 3 | 25 (T-123 a T-147) | 0 | 0 | 2 |
| **Total** | **159** | **11** | **2** | |

---

## Fila: as próximas tarefas, em ordem

O dono e o lead andam em paralelo: as decisões do dono (6 a 8) podem ser tomadas enquanto o lead fecha o acervo e cria os agentes.

| # | ID | Tarefa | Por que agora |
|---|---|---|---|
| 1 | T-013 **[crítico]** | Registrar a mudança de Nostradamus (destino real: `fontes/esoterismo/pd/nostradamus/` e `local/nostradamus/`) e corrigir os links | O `git status` já mostra os arquivos antigos apagados; 3 arquivos de `_analise/` apontam para o caminho velho |
| 2 | T-010 | Fechar o acervo `fontes/` (os 6 `INDICE.md` já existem; falta a conferência final) | Em andamento; o time de saberes depende dele |
| 3 | T-033 | Commit e push do Plano Mestre, do Backlog, do pendentes e de `fontes/` | Etapa 4; o dono revisa no GitHub |
| 4 | T-034 | Dono aprova o Plano Mestre e este backlog | Tudo da onda 1 parte do plano |
| 5 | T-035 | Dono aceita o critério de fracasso | Sem ele, o pré-registro não fecha |
| 6 | T-037 | Dono decide e, se for o caso, encomenda o TrueRNG | O prazo de entrega é o gargalo da F2 |
| 7 | T-019 | Criar o `metodologo-reg` | Dono da fonte única de parâmetros e do pré-registro |
| 8 | T-020 | Criar o `engenheiro-pipeline` | Escreve o daemon do Porteiro |
| 9 | T-021, T-022 | Criar `analista-reg` e `auditor-de-sinal` | Completam a primeira onda de agentes (spawn só no turno seguinte) |
| 10 | T-023, T-024, T-025 | Teste do `context: fork`, skills `/selar` e `/controle-de-qualidade` | Selar e revisar antes de qualquer pré-registro |
| 11 | T-149 **[crítico]** | Prova de que o selo vem antes de R\* (o OpenTimestamps não tem precisão de 60 s) | Muda o parâmetro R\* = R0 + 20; tem de sair antes de T-054 |
| 12 | T-036, T-038, T-040, T-042, T-043 | Demais decisões P0 do dono | Fecham o pré-registro da F1 |
| 13 | T-047, T-015, T-016, T-148, T-017 | Fechar, semear (genealogia e glossário) e testar o `/time-saberes` | Pré-requisito do banco de chamadas |
| 14 | T-054 a T-059 | Parâmetros, árvore de decisão e pipeline com `os.urandom` | Começo da F0 |
| 15 | T-150 **[resolvida, rodada 5]** | Mecanismo da olhada intermediária | Resolvida em 11/dez/2026 por decisão do lead: a F1 não tem olhada; todo registro é trancado para R_fim e o α inteiro vai para o teste final, Z_dec ≥ 2,576 (PM §3.6, §7.1 item 7). Uma olhada pode voltar na F2 |

---

## Onda 0: alicerce

### 0.1 Organização do repositório (etapa 2)

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-001 | **feito**: branch de trabalho `reestruturacao` | P0 | — | lead | `git branch` mostra a branch; commits `cd1cd98` a `4844f94` nela | CC §2 passo 1; dec 11/dez |
| T-002 | **feito**: `.gitignore` (sistema, segredos, contatos, `*.pdf`, TXTs de `docs/7`, `settings.local.json`, `agent-memory-local/`, Python, `data/raw/`) | P0 | — | lead | Arquivo na raiz; `git check-ignore -v .env` casa | Mapa §5; CC §1.7 |
| T-003 | **feito**: retirar 22 arquivos do índice sem apagar do disco (`.DS_Store`, contatos, 10 PDFs, 10 TXTs) | P0 | T-002 | lead | Lista em `memory/movimentacoes.md`; `git ls-files` sem os 22 | Mapa §4.6, §5; CC §2 passo 2; dec 11/dez |
| T-004 | **feito**: `.claude/settings.json` com `deny` (`.env`, edição de `_privado/` e de PDFs e TXTs de `docs/7`) e `ask` (`git push`, `git rm`, `git filter-repo`) | P0 | — | claude-code-specialist | Negações testadas no caminho com espaço e acento (`sessoes.md`) | CC §1.2; Mapa §5 |
| T-005 | **feito**: hooks H1 (barra commit de arquivo privado e `git add -f`), H2 (barra push para a `main`), H3 (injeta `pendentes.md` no início da sessão) | P0 | T-004 | claude-code-specialist | Testes com entrada simulada e ao vivo registrados em `sessoes.md` | CC §3 |
| T-006 | **feito**: `CLAUDE.md` do projeto | P0 | — | lead | Arquivo na raiz, < 200 linhas | CC §1.1; Mapa §5 |
| T-007 | **feito**: `memory/` com `MEMORY.md`, `decisoes.md`, `pendentes.md`, `sessoes.md` | P0 | — | lead | Os 4 arquivos versionados | CC §1.6; Mapa §5 |
| T-008 | **feito**: `_analise/` entra no git | P1 | — | lead | Commit `6bdcfcb` | Mapa §5; PR §7.1; dec 11/dez |
| T-009 | **feito**: neutralizar dado pessoal no repositório público | P0 | — | lead | Commit `c63c2cb`; nenhuma referência pessoal em `memory/`, `.claude/` e `CLAUDE.md` | CC §4.2 |

### 0.2 Acervo e time de saberes

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-010 | **em andamento**: acervo `fontes/` das 6 áreas (`pd/`, `local/`, `fichas/`, `INDICE.md`) pela regra de licença Brasil + EUA. **[crítico]** Os 6 `INDICE.md` já existem (conferido no disco em 11/dez); falta: tirar de `fontes/ciencia/INDICE.md` o aviso obsoleto "`fontes/*/local/` ainda não está no `.gitignore`" (T-012 resolveu) e conferir a contagem por área | P0 | — | lead (workflow) → `pesquisador-de-pensadores` | 6 `INDICE.md` com as colunas de 1c §3.2, sem o aviso obsoleto; cada especialista anuncia N obras > 0 | 1c §3, §7.1-7.2 |
| T-011 | **em andamento**: skill `/time-saberes` (curador + 8 áreas, spawn em opus) | P0 | T-010 | criador-de-skills | Commit `4844f94`; fecha com T-016 e T-017 | 1c; PM §8.2 |
| T-012 | **feito [crítico]**: `fontes/*/local/` fora do git. Resolvido por `fontes/.gitignore` (regra `*/local/`), não pelo `.gitignore` da raiz | P0 | — | claude-code-specialist | `git check-ignore -v fontes/ciencia/local/x.txt` casa `fontes/.gitignore:3:*/local/` (conferido em 11/dez) | 1c §3.1 |
| T-013 | **[crítico, corrigida]** Registrar em `movimentacoes.md` a mudança real de `_analise/fontes/nostradamus/`: `FONTES.md` e Garencières foram para `fontes/esoterismo/pd/nostradamus/`; Le Pelletier foi para `fontes/esoterismo/local/nostradamus/` (transcrição da Wikisource sob CC BY-SA) e **sai do estado atual do git**, embora siga no histórico. Corrigir a linha de `movimentacoes.md` que diz que ele entra no git e os links para o caminho velho em `00 - Mapa do Projeto.md` §7.1, `pesquisa-nostradamus.md` (linhas 3, 303 e 317) e `1c - desenho-time-saberes.md` (cabeçalho e §2.1) | P1 | — | lead | Linha nova em `movimentacoes.md` com os dois destinos; `grep -rn "fontes/nostradamus" _analise` só acha registros históricos; `git status` coerente (apagado lá, novo cá) | 1c §3.1, §7.1; `fontes/esoterismo/INDICE.md` §6 |
| T-014 | **feito [crítico]**: `fontes/README.md` e `fontes/REGRAS.md` existem, e os 9 prompts de `.claude/skills/time-saberes/prompts/` apontam para `REGRAS.md` (conferido em 11/dez). `GENEALOGIA.md` e `GLOSSARIO.md` ainda não existem e foram para T-148 | P0 | — | criador-de-skills | Os 2 arquivos; `grep -l REGRAS.md` nos prompts acha 9 de 9 | 1c §3.1, §5 |
| T-015 | Criar o bibliotecário: agente `pesquisador-de-pensadores` + skill `/pesquisar` (fork, sonnet) | P1 | — | criador-de-prompts + criador-de-skills | Agente e skill no projeto; teste num pensador já pesquisado bate com `pensadores/` | PM §8.2; SK #1, §5.2; 1c §3.5 |
| T-016 | Fechar o `/time-saberes` com 6 ou 8 áreas. Se 8, montar `fontes/mente-e-cerebro/` e `fontes/sinal-e-metodo/` com corpus próprio a partir de `intersecoes/`; se 6, os temas viram perguntas-padrão do curador | P1 | T-047, T-015, T-010 | `pesquisador-de-pensadores` + criador-de-skills | `SKILL.md` e `fontes/` com o mesmo número de áreas. **[crítico]** Cada área nova com `INDICE.md` (hoje `fontes/sinal-e-metodo/` não tem) e **nenhum PDF em `pd/`**: hoje há `fontes/sinal-e-metodo/pd/nist-sp-800-22r1a-2010.pdf`, e como o `.gitignore` da raiz ignora `*.pdf` ele sumiria do git em silêncio; vai para `local/` com o SHA-256 no `INDICE.md` (1c §3.1) | PM §8.2, §9 #15; 1c §2.3, §3.1 |
| T-017 | Testar o `/time-saberes` com os 6 casos de 1c §6 (positivo, lacuna, falso cognato, fonte dependente, fora de escopo, modelo no JSONL) | P1 | T-014, T-016, T-148 **[crítico]** | criador-de-skills | Registro dos 6 casos com o resultado; JSONL de `subagents/` mostra opus | 1c §6 |
| T-148 | **[crítico, nova]** Semear `fontes/GENEALOGIA.md` e `fontes/GLOSSARIO.md`. Os casos 3 e 4 do teste (T-017) e a regra 2.1 de `REGRAS.md` (o curador cita a linha da genealogia em cada convergência) dependem deles, e o banco de chamadas (T-071) também. Semente: as derivações já levantadas (Teosofia ← hinduísmo e budismo; *Kybalion* ← Novo Pensamento; Umbanda ← Kardec; André Luiz ← Kardec) e os falsos cognatos já listados ("ação e reação", "vibração", "ressonância", "energia", "campo", "quântico"), mais as duas divisões da lei moral (mediada × direta, de Int I11; processual × jurídica, de Pens P1) | P1 | T-010 | `curador-da-tese` (via `/time-saberes`) | Os 2 arquivos, cada linha com fonte e etiqueta de `REGRAS.md` §1 | 1c §3.1, §5.2, §6; PR §3.3; `fontes/REGRAS.md` §2 |

### 0.3 Agentes, skills, hooks e regras da primeira onda

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-018 | Atualizar a doc local do Claude Code (`/update-docs-claude-code`) e reconferir hooks e permissões na versão instalada | P2 | — | claude-code-specialist | Nota em `sessoes.md` com a versão da doc e o que mudou | CC §4.7, §3 |
| T-019 | Criar o agente `metodologo-reg` (pré-registros, poder, árvore, fonte única de parâmetros; absorve `estatistico-preregistro`) | P0 | T-034 | criador-de-prompts | `.claude/agents/metodologo-reg.md` sem `model`, com `memory: local`; passa nos casos de PR §6 (inclusive borda e não-disparo), rodados no turno seguinte à criação | PM §8.2; PR §3.1, §6; CC §1.4 |
| T-020 | Criar o agente `engenheiro-pipeline` (daemon, drand, log, OpenTimestamps, leitores de microfone e TrueRNG, health tests, injetor; firmware e eletrônica fora do escopo) | P0 | T-034 | criador-de-prompts | Arquivo do agente; casos de teste adaptados de PR §6 (`engenheiro-reg`) passam | PM §8.2 |
| T-021 | Criar o agente `analista-reg` (analisador validado, time slides, V̂ empírica, script congelado na abertura) | P0 | T-034 | criador-de-prompts | Arquivo do agente; casos de PR §6 (`analista-reg`) passam | PM §8.2; PR §3.1 |
| T-022 | Criar o agente `auditor-de-sinal` (só lê; parecer `aprovado`, `com ressalvas` ou `bloqueado`; foco de engenharia, modos de falha de Hyman, Jeffers e Alcock e a tabela B8 como lista) | P0 | T-034 | criador-de-prompts | Arquivo sem Write nem Edit; casos de PR §6 (`cetico-interno`) passam | PM §8.1-8.2; SK §4; PR §3.1 |
| T-023 | Testar que uma skill com `context: fork` não é barrada pelo `Agent(fork)` em `permissions.deny` | P0 | — | criador-de-skills | Execução registrada em `sessoes.md` | SK §1 |
| T-024 | Skill `/selar` (fork, haiku, `effort: low`): nonce, SHA-256, OpenTimestamps e log. Substitui o `gerar_prova.py` | P0 | T-023 | criador-de-skills | Selar um arquivo de teste gera hash, recibo `.ots` e entrada no log; o nonce fica fora do repositório. Cliente OpenTimestamps só de fonte verificada (PyPI). **[crítico]** Aviso no topo do `gerar_prova.py` apontando para `/selar` (PM §5 ainda diz "manter", §8.3 diz que a skill o substitui: vale a §8.3) | PM §8.3; SK #7; CC §1.5; Mapa §2.3 |
| T-025 | Skill `/controle-de-qualidade` (fork, opus, agente `auditor-de-sinal`) | P0 | T-022, T-023 | criador-de-skills | Parecer sobre o `README.md` com achados em `arquivo:linha` | PM §8.3; SK #3, §5.3 |
| T-026 | Skill `/atualizar-memoria` (inline): sincroniza `memory/` e o auto-memory | P1 | — | criador-de-skills | Rodada de teste atualiza os 3 arquivos e o `project_*.md`, com datas conferidas | PM §8.3; SK #4; CC `fechar-sessao` |
| T-027 | Hooks H4 (aviso de "provado", "validado", "fato" etc. ao editar `docs/` e `README.md`) e H6 (lembrete no `Stop` se houve commit e `sessoes.md` não mudou, com `stop_hook_active`) | P2 | T-018 | claude-code-specialist | Teste com entrada simulada e com ação real de cada um | CC §3 |
| T-028 | `.claude/rules/` com `paths:`: `scripts.md`, `teoria.md`, `referencias.md`, `divulgacao.md` (`firmware.md` só se o REG voltar, T-138) | P2 | — | claude-code-specialist | 4 arquivos; uma edição em cada caminho carrega a regra | CC §1.3 |
| T-029 | Atualizar o `CLAUDE.md`: tabela "Agentes do projeto" (frente → agente → modelo no spawn) e Missão/Experimento descrevendo o Porteiro, com o REG caseiro congelado | P1 | T-019 a T-022, T-038 | lead | `CLAUDE.md` < 200 linhas com a tabela preenchida | CC §1.1; PM §5 Organização; pend etapa 3 |
| T-030 | `requirements.txt` com versões testadas (numpy, scipy, pandas, matplotlib e as dependências do Porteiro) | P1 | T-020 | `engenheiro-pipeline` | `pip install -r` num ambiente limpo roda os scripts | Mapa §5; PM §3.5; pend Organização |
| T-031 | Criar `LICENSE` conforme a escolha do dono | P1 | T-048 | lead | Arquivo(s) de licença na raiz e menção no `README.md` | Mapa §5; CC §2 passo 10 |
| T-032 | Registrar em `decisoes.md` as decisões do dono sobre o Plano Mestre e sincronizar o auto-memory. **[crítico]** Registra cada decisão quando ela sai, sem esperar as 14: antes dependia de T-034 a T-047 juntas, o que prendia uma P0 a decisões P1 | P0 | T-034 (depois, uma entrada por decisão) | lead (`/atualizar-memoria`) | Entrada datada em `decisoes.md` para cada decisão; `project_*.md` do auto-memory com data igual ou posterior | regra de memória; PM §5 |
| T-033 | Commit do Plano Mestre, do Backlog, do `pendentes.md` e de `fontes/` (sem `local/`); push da `reestruturacao` | P0 | T-013, T-010 **[crítico]** | lead | Commits na branch remota; nenhum arquivo de `local/` no diff. **[crítico]** Também: tamanho do diff conferido (`fontes/*/pd/` soma ~80 MB hoje; nenhum arquivo acima de 50 MB, limite de aviso do GitHub), nenhum PDF em `pd/` e nenhum caminho absoluto da máquina | pend etapa 4; CC §4.2 |

### 0.4 Decisões do dono

Recomendação de cada uma em PM §9.

| ID | Decisão | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-034 | Aprovar o Plano Mestre como base (ou pedir mudanças) e aprovar este backlog | P0 | — | dono | Resposta registrada em `decisoes.md` (T-032) | PM; pend item 2 |
| T-035 | Aceitar o critério de fracasso antes de começar: um nulo se publica, e "ninguém atendeu" não é saída admitida | P0 | T-034 | dono | Aceite assinado no pré-registro da F1 (T-072) | PM §9 #1; Pens P9, objeção 1; Mapa §4.1 |
| T-036 | Começar com o microfone do Mac (R$ 0) | P0 | T-034 | dono | Decisão em `decisoes.md` | PM §9 #2 |
| T-037 | Encomendar 1 TrueRNG v3 agora ou depois da F1 (conferir preço, prazo e importação) | P0 | T-034 | dono | Decisão registrada; se "agora", pedido feito com data prevista de chegada | PM §9 #3; IA "Por onde começar" |
| T-038 | Congelar o REG-Schumann e a compra dos 31 itens | P0 | T-034 | dono | Decisão registrada; planilha de compras marcada como congelada | PM §9 #4, §5; pend Compras |
| T-039 | Mac ligado 24/7 por ~4 semanas ou Raspberry Pi | P1 | T-034 | dono | Decisão registrada | PM §9 #5 |
| T-040 | Conta no OSF; pré-registro público ou com embargo; nome do dono público ou não | P0 | T-034 | dono | Conta criada e escolha registrada | PM §9 #6 |
| T-041 | Chave da API da Anthropic no `.env` (o dono cola o valor; nada passa pelo chat) e teto de gasto. **[crítico]** A F1 não depende dela: o banco de chamadas sai do `/time-saberes`, dentro do Claude Code, e o Porteiro não chama a API por ciclo. Quem precisa da chave é o Moinho (T-094, T-153) e o juiz do Oráculo (T-095) | P1 | T-034 | dono | `.env` com o nome da chave conferido só por nome e tamanho; teto registrado | PM §9 #7 |
| T-042 | Cegamento da coleta sem guardião de chave. **[11/dez/2026, auditoria do S3]** O HMAC com semente saiu do desenho (PM §7.1). **[rodada 4 da auditoria do S3]** Quem tivesse a chave saberia o s de cada ciclo durante a coleta e, com deriva entre ciclos, faria o descarte preditivo (PM §3.6); o registro passa a ser trancado com a trava de tempo do drand (tlock), e a tarefa deixa de exigir um guardião. O dono confirma a adoção e o resíduo declarado: conluio de t nós da League of Entropy, fim da rede antes da liberação (F1 Inválida), instrumentação do daemon (o Z do dia 1 saiu do resíduo com a olhada, rodada 5). **[rodada 5] Pendências anotadas para antes de selar:** conferir o limiar atual da League (o 12 de 22 é de out/2023) e copiar a chave pública da quicknet da API do drand, conferida contra a documentação | P0 | T-034 | dono | Adoção confirmada; cadeia, chave pública da quicknet (copiada da API e conferida) e rodada R_fim prontas para o pré-registro; limiar atual da League conferido antes de selar | PM §9 #8, §3.8, §7.1 |
| T-043 | Tradições no banco de chamadas: evocação nominal de mortos sim ou não; Umbanda só com praticantes | P0 | T-034 | dono | Decisão registrada; vira regra do banco (T-071) | PM §9 #9; Pens P10; 1c §2.2 |
| T-044 | Fazer a Trilha M (autoexperimento moral de 8 semanas); usar wearable ou não | P1 | T-034 | dono | Decisão registrada | PM §9 #12 |
| T-045 | Separar publicamente o REG da TCI e reposicionar o README (decidir agora, executar na onda 2) | P2 | T-034 | dono | Decisão registrada | PM §9 #13; Pens P10 |
| T-046 | Confirmar a campanha de e-mail e a divulgação suspensas até a F1 publicada. **[crítico]** Decidir junto se o recrutamento do Oráculo do Livro é exceção: o PM §4.4(c) diz que ele "pode começar a recrutar já na F1", e recrutar ~5.000 consultas é divulgação | P1 | T-034 | dono | Decisão registrada, com a resposta sobre a exceção do Oráculo | PM §9 #14, §4.4(c); pend Divulgação; IA ideia 2 |
| T-047 | `/time-saberes` com 6 ou 8 áreas | P1 | T-034 | dono | Decisão registrada (executa em T-016) | PM §9 #15 |
| T-048 | Licença: CC BY 4.0 para a documentação e MIT para o código (sugestão) | P1 | — | dono | Escolha registrada (executa em T-031) | pend; PM §9 #16; Mapa §5 |
| T-049 | Limpeza do histórico público (contatos e PDFs nos commits antigos): `git filter-repo` e push forçado na `main`, executados pelo dono, mais pedido de remoção ao suporte do GitHub | P2 | — | dono | Decisão registrada; se "sim", histórico reescrito e conferido | pend; CC §4.1; Mapa §5 |
| T-050 | Revisar e fazer o merge da `reestruturacao` na `main` pelo GitHub | P0 | T-033 | dono | Merge feito | pend itens 1 e 4 |
| T-051 | Mover o repositório para fora do Google Drive (risco de corromper o `.git`) | P3 | — | dono | Decisão registrada | CC §4.5 |
| T-052 | `_privado/`: negar só a edição (como hoje) ou também a leitura | P3 | — | dono | Decisão registrada; `settings.json` ajustado se mudar | CC §1.2 |
| T-053 | Toolchain do firmware (`arduino-cli` ou PlatformIO). Fica congelada junto com o REG; só volta se a F5 pedir o hardware | P3 | T-038 | dono | Decisão registrada | pend; PR §7.3 |

---

## Onda 1: primeiro experimento (F0 e F1, Trilha M)

### 1.1 Desenho

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-054 | **[em andamento, 12/dez/2026: `config/parametros-porteiro.json` (versão no próprio arquivo) e `config/validar_parametros.py` (travas, checagens de sentido, teste de mutações, controles positivos, modos `--pre-selo` e `--arquivo`); faltam os itens não decididos que o validador lista. Rodada 6 da revisão do arquivo: trava estrutural de todo campo fora dos valores do dia, qualquer status (`TRAVAS_TEXTO`), e toda troca de texto exige `--imprimir-travas --motivo`, registrado em `config/travas-historico.jsonl`; a lista de palavras proibidas virou só aviso; autocorrelação na coleta redesenhada (estimativa pontual com tetos calculados, sobre todos os ciclos de fonte física; `analises/poder/criterios_calibracao.saida.txt`, seção 4); chamada fixa do analisador (`exame_de_admissao_comandos.chamada_analisador`)]** Fonte única dos parâmetros do Porteiro: ciclo, R\* = R0 + 20 (**[crítico]** valor sujeito a T-149), 10⁶ bits por ciclo, frações dos braços, N = 8,64 × 10⁹ bits planejados (8.640 ciclos primários; 8,467 × 10⁹ sem os injetados; bloco `tamanho`), α, fronteira final (**[rodada 5]** Z_dec ≥ 2,576, sem olhada), ε de referência, injeção; **[rodada 4 da auditoria do S3]** k_inj = round(200 × √max(1, κ̂)), limiar do T preditivo (3), N de cortes do teste de persistência (60), cadeia e chave pública da quicknet, rodada R_fim e folgas F_ots e do horário dos blocos (de T-149); **[rodada 5]** teto de ciclos com lacre e sem registro de sorteio (proposta: 5); **[arremate da rodada 5]** prazo da nova tentativa da cifragem tlock dentro do ciclo (bem anterior ao horário de R\*; valor depois da T-058) | P0 | T-019, T-034, T-149 **[crítico]** | `metodologo-reg` | Um arquivo versionado, `config/parametros-porteiro.json` (decisão em `memory/decisoes.md`, 11/dez); daemon e analisador leem dele (grep sem número solto no código) | PM §3, §8.2; Mapa §4.5, frente 11; PR §4 |
| T-055 | Tabela de modelos rivais (por bit, meta, DAT, correlação, artefato) com assinatura e critério de refutação; árvore de decisão F1 → F2 → F3/F4; encerramento pré-registrado (PM §4.8). **[crítico]** A tabela diz, para cada modelo, qual tarefa o testa (o DAT só é testado em T-099) | P0 | T-019, T-025 **[crítico]** | `metodologo-reg` | Seção pronta para o pré-registro, com parecer do `auditor-de-sinal` | PM §1.3, §4, §4.8, §5 Teoria; Pens "Em um minuto" 4, P4; Int §0.3, §5.1 |
| T-149 | **[crítico, nova]** Prova de que o selo vem antes de R\*. O OpenTimestamps só prova o tempo pelo bloco do Bitcoin (de minutos a horas; o próprio cliente mostra o horário com precisão de um dia), e o recibo imediato do calendário depende de confiar no servidor. Com R\* a ~60 s, a regra de rejeição de PM §3.2 não pode ser conferida por terceiros. Opções a pesar: R\* bem mais distante (o gabarito só é lido na abertura, então horas de espera não custam nada), carimbo RFC 3161 de uma autoridade de tempo com precisão de segundos, ou as duas. Só raciocínio e conferência na documentação, nada a construir antes da decisão. **[rodada 4 da auditoria do S3]** Também: medir a latência real do OpenTimestamps até a atestação no Bitcoin e fixar a folga F_ots da rodada de liberação R_fim (**[rodada 5]** a R_olh saiu com a olhada) e a folga do horário dos blocos usada na cobertura de carimbo (PM §3.9, §7.1 itens 1 e 8). **[rodada 5] Pendência anotada para antes de selar:** sem essas folgas medidas, a cobertura de carimbo pode reprovar uma F1 honesta | P0 | T-019, T-020 | `metodologo-reg` (decisão) + `engenheiro-pipeline` (viabilidade) + `auditor-de-sinal` (parecer) | Decisão escrita no arquivo de parâmetros (T-054), com a fonte da precisão do OpenTimestamps; regra de rejeição reescrita para usar o carimbo escolhido; T-058 testa essa regra | PM §3.2 passo 5, §7 risco 3; IA "Fatos" |
| T-151 | **[crítico, nova]** Avaliar o teste multilimiar no microfone. Int §5.3 o chama de "de graça, sem precedente localizado, e decisivo entre δV na junção e orientado a metas", e o backlog só o previa no REG (T-138). O microfone já entrega amostras de 16 ou 24 bits: se o teste valer, T-059 passa a gravar as amostras brutas, e o multilimiar entra como secundária rotulada no pré-registro | P2 | T-019 | `metodologo-reg` | Parecer curto (vale ou não, e por quê); se valer, item novo em T-059 e linha em PM §3.7 | Int §1 #9, §5.3; `sinal-fraco-em-ruido` R7 |

### 1.2 Instrumento (F0)

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-056 | Daemon do ciclo com fonte `os.urandom`: lacre de R0, sorteio da condição com `os.urandom` antes de abrir a fonte e registro trancado com a trava de tempo do drand para a rodada de liberação (PM §7.1; o HMAC com semente saiu na auditoria do S3 e a chave do guardião, na rodada 4), chamada do banco só na memória durante a geração, log JSONL com hash encadeado | P0 | T-020, T-054 | `engenheiro-pipeline` | 24 h rodando (~1.440 ciclos); script verifica a cadeia de hash inteira | PM §3.2, §3.10 dias 1-2; IA ideia 1 |
| T-057 | Cliente drand quicknet com verificação da assinatura BLS e cálculo do horário determinístico de R\* | P0 | T-020 | `engenheiro-pipeline` | Teste com rodadas públicas: assinatura válida aceita, adulterada recusada; horário calculado bate com o publicado | PM §3.2; IA "Fatos" |
| T-058 | Selo da cabeça da cadeia antes do horário de R\* e rejeição automática de ciclo selado tarde. **[crítico]** O carimbo usado é o que T-149 decidir, não necessariamente só o OpenTimestamps. **[rodada 4 da auditoria do S3]** O selo só é gravado depois de o bloco e a cópia redundante estarem confirmados no disco (fsync do arquivo e do diretório, PM §7.1 item 3); toda cabeça da cadeia vai ao OpenTimestamps, e as provas são guardadas para a cobertura de carimbo da abertura (PM §3.9). **[rodada 5]** fsync do log depois de cada registro (lacre, sorteio, selo, recuperação e falha da cifragem; lista em `config/parametros-porteiro.json`, `persistencia.fsync_log_apos_cada_registro`) e regra de recuperação prévia: no reinício, trunca só o registro final incompleto, grava um registro de recuperação com o hash do trecho truncado, e o ciclo vira perda comum (PM §7.1 item 3, passo c). **[arremate da rodada 5]** Falha da cifragem tlock, regra prévia: nova tentativa de cifrar o mesmo registro, dentro do ciclo e sem novo sorteio, até o prazo do arquivo de parâmetros (T-054); se não der, registro de falha da cifragem com a causa, e o ciclo vira perda comum, contada como desvio e fora do teto de 5 ciclos com lacre e sem registro de sorteio (PM §7.1 item 3, passo d). Procedimento contra leitura da memória do daemon (PM §7.1, "O que o cegamento não cobre"): daemon com hardened runtime e sem o entitlement `get-task-allow`, SIP ligado, usuário dedicado para o daemon e nenhuma sessão root durante a coleta; isso reduz a exposição e não a fecha (a resposta estrutural é a segunda máquina da F2) | P0 | T-024, T-056, T-057, T-149 **[crítico]** | `engenheiro-pipeline` | Teste com atraso forçado: o ciclo sai do placar. **[rodada 4]** Teste de persistência: 60 cortes de energia reais sorteados entre a gravação do bloco e 5 s depois do selo, com zero selo sem bloco e, **[rodada 5]** depois de cada reinício, cadeia verificável (PM §7.1 item 9); medir também a duração da janela lacre → registro de sorteio gravado (PM §3.9, teto de ciclos sem registro). **[arremate da rodada 5]** Medir a taxa de falha da cifragem tlock antes de selar; conferir na máquina da coleta o hardened runtime sem `get-task-allow`, o SIP ligado (`csrutil status`) e o usuário dedicado | PM §3.2, §7 risco 3 |
| T-059 | Leitor do microfone: bit menos significativo a 48 kHz, bloco bruto gravado. **[rodada 3 da auditoria do S3]** Só o bruto é gravado, cifrado com chave efêmera até o selo; a saída XOR (máscara 1010…, mᵢ = 1 nas posições pares) é derivada do bruto pelo analisador e não é gravada. **[rodada 4]** Bloco e cópia redundante noutro **dispositivo físico** (**[rodada 5]** outra partição do mesmo SSD não conta), cada um com fsync do arquivo e do diretório (no macOS, `fcntl(F_FULLFSYNC)`, porque o `fsync` comum não esvazia o cache do disco), antes do selo (PM §7.1 item 3). **[rodada 5] Pendência anotada para antes de selar:** conferir no Mac real que o `F_FULLFSYNC` funciona no disco interno e no dispositivo da cópia | P0 | T-020, T-036 | `engenheiro-pipeline` | Bloco de 10⁶ bits em ~21 s; hash do bruto no selo, e nada do bloco legível antes do selo; **[rodada 4]** zero selo sem bloco no teste de cortes de energia (T-058) | PM §3.2 passos 4 e 5 |
| T-060 | Calibração do microfone: autocorrelação por lag de bit e, **[rodada 4 da auditoria do S3]** também a autocorrelação do d da saída XOR entre ciclos consecutivos (lags de 1 a 10 ciclos, com o intervalo de confiança; **[rodada 6 da revisão do arquivo de parâmetros]** K = 1.440 ciclos consecutivos exatamente e o estimador centrado de `calibracao.formato_autocorrelacao`, o mesmo da reconferência na coleta), que dimensiona o descarte preditivo (PM §3.6, §7.1; saída do script, seção 12); confirmar que o macOS entrega o LSB sem AGC nem redução de ruído; se reprovar, plano B com a webcam no escuro | P0 | T-059, T-021 | `engenheiro-pipeline` + `analista-reg` | Relatório com a autocorrelação e a decisão microfone ou webcam. **[crítico]** Se der webcam, o leitor da webcam vira subtarefa com os mesmos testes de T-059 e T-061 (não havia tarefa para construí-lo) | PM §3.10 dias 2-3, §4.1, §7 risco 7 |
| T-061 | Health tests contínuos (NIST SP 800-90B: repetição e proporção); bloco reprovado marcado inválido antes da abertura; regra prévia para lacunas | P0 | T-059 | `engenheiro-pipeline` | Teste com fonte travada: blocos marcados inválidos automaticamente | PM §3.8; Int tabela #11 |
| T-062 | Injetor cego em código, dentro do daemon, na coleta: ε = 2 × 10⁻⁴ × √max(1, κ̂) em ~4% dos ciclos PEDIDO (~173 ciclos, 2% dos primários), invertendo bits brutos antes do hash, da cifragem do bloco e do selo; marca só no registro cifrado (PM §7.1 item 5) | P0 | T-056, T-042, T-156 | `engenheiro-pipeline` | Em simulação, as injeções são recuperadas (z ≈ 4,9 nesses ciclos com a V_dec); nenhum bloco gravado denuncia o ciclo injetado. **[rodada 2 da auditoria do S3]** Teste de ponta a ponta do daemon com fonte de fixture e rodada de liberação de teste já publicada (PM §7.1 item 9; alinhado na rodada 5): bloco bruto bit a bit idêntico nos ciclos não marcados, exatamente k_inj = round(200 × √max(1, κ̂)) inversões (inteiro fixado no pré-registro, rodada 3; fórmula única na rodada 4) na direção de s nos marcados, conferida na saída XOR derivada do bruto, fração de marcados compatível com 4%; registro de fim de ciclo com a contagem popcount(antes ⊕ depois) e o hash do bruto antes do injetor, medidos nos buffers e não pela flag (PM §7.1 itens 3 e 5) | PM §3.8, §7.1, §8.1; Int I6 |
| T-063 | Analisador novo: soma suave assinada; decisão por Z_dec = S/√V_dec, com V_dec = max(V_bin, V_SIL, V_rand, V_TS) e V_TS sobre todos os deslocamentos circulares dos alvos (PM §3.6); portão de validade antes das zonas e ε_sup com V_dec (PM §3.9); **[rodada 5]** só o teste final, Z_dec ≥ 2,576 (a F1 não tem olhada); o p empírico dos time slides só como diagnóstico; secundárias S1 a S7 rotuladas. **[rodada 6 da revisão do arquivo de parâmetros]** O analisador é um arquivo só, chamado como `[python -I, arquivo, dados, saida_json]` (`exame_de_admissao_comandos.chamada_analisador`), e calcula a reconferência da autocorrelação na coleta (`portao_validade.autocorrelacao_coleta`) se o dono a aprovar. **Corrigido em 11/dez/2026 (contradição achada no teste S3):** saiu a regra "p oficial = o maior entre o normal e o dos time slides", que tornava a olhada inalcançável (p mínimo ~1e-3 com 1.000 slides contra 3,2e-5 pedidos). V_TS custa O(M²) direto; no fim (M ≈ 8.467) convém FFT | P0 | T-021, T-054 | `analista-reg` | Script com testes unitários; Monte Carlo reproduz α total de 0,005 | PM §3.6, §3.7; Int §3.5; Mapa frente 4 |
| T-064 | Exame de admissão (skill `/exame-de-admissao`, fork, sonnet), com os critérios de PM §3.8 **[corrigido em 11/dez/2026 (contradição achada no teste S3)]**: 5.000 experimentos nulos completos (só o teste final; sem olhada desde a rodada 5) com 13 a 39 rejeições; os mesmos 5.000 em cinco cenários de estresse da variância, só com o teto de 39; 100 arquivos com ε = 2,7e-5 × √max(1, κ̂) (≥ 95 cruzam 2,576; fórmula em `config/parametros-porteiro.json`, `exame_de_admissao.eps_poder_formula`); 100 arquivos com ε = 1,5e-5 (≤ 11 em Fracasso). O simulador tem de gerar o ruído calibrado (T-060) e os cenários de estresse. **[rodada 2 da auditoria do S3]** Teste de referência do alvo de PERGUNTA: lista fixa de rodadas públicas reais do quicknet com o alvo esperado nas duas polaridades, calculado por implementação separada (que não importa código do analisador nem do simulador) ou conferido à mão; o analisador reproduz 100% (PM §3.8). Ajustar o `SKILL.md` da skill | P0 | T-063, T-062, T-023 **[crítico]** | `analista-reg` + criador-de-skills | Relatório passa/falha; a skill roda a cada mudança no analisador | PM §3.8, §8.3; Int I6, X1; SK #8; CC `validar-analise-reg` |
| T-065 | Hook H5: rodar o exame de admissão quando o analisador muda | P2 | T-064 | claude-code-specialist | Edição de teste no analisador dispara o exame | CC §3 |
| T-066 | Aposentar `analise_dados.py` (fabrica Z) e `reg_server.py` (substituído pelo daemon): aviso no topo de cada um e no `CLAUDE.md` | P1 | T-063, T-056 | `analista-reg` | Avisos nos dois arquivos e no `CLAUDE.md` | PM §5 Scripts; Mapa §2.3, §4.3; pend Técnico |
| T-067 | `validar_aleatoriedade.py` com correção para múltiplos testes e uso na auditoria do microfone | P1 | T-021 | `analista-reg` | Fonte perfeita reprova na taxa declarada (antes, ~6%) | PM §5 Scripts; Mapa §2.3 |
| T-068 | Estrutura `dados/` (bruto fora do git, agregados com hash) e política de publicação | P1 | T-020 | `engenheiro-pipeline` | Pastas e um README de política; `dados/brutos/` ignorado | Mapa §5; pend Organização |
| T-069 | Skill `/status-cego` (fork, haiku, `effort: low`): ciclos, selos, assinaturas, health tests, lacunas. Nunca mostra o Z | P0 | T-056, T-023 **[crítico]** | criador-de-skills | A saída não contém nenhuma estatística de desvio (teste automatizado) | PM §3.8, §8.3 |
| T-070 | Skill `/abrir-lacre` (`disable-model-invocation: true`, só o dono dispara): confere hashes, **[rodada 4]** baixa e verifica a assinatura da rodada R_fim, decifra os registros trancados com a trava de tempo (sem guardião, T-042) e confere os compromissos (PM §7.1), confere antes do portão o injetor (contagem 0 nos não marcados), os alvos por implementação independente, a rodada de liberação de cada registro, a cobertura de carimbo, a estatística T do descarte preditivo (**[rodada 5]** com PEDIDO e PERGUNTA perdidos com registro de sorteio) e o teto de ciclos com lacre e sem registro de sorteio (PM §3.9, §7.1 item 8), roda o script congelado uma vez e entrega ao `auditor-de-sinal` | P0 | T-063, T-024, T-023 **[crítico]** | criador-de-skills | Ensaio com dados simulados abre uma única vez e recusa uma segunda abertura. **[arremate da rodada 5]** Sem modo olhada; sem semente nem chave de injeção (**feito** no commit 4f2660f: `/abrir-lacre` sem semente, chave de injeção, guardião e modo olhada; ensaio 7 de 7) | PM §8.3; SK #11 |
| T-150 | **[resolvida em 11/dez/2026, rodada 5 da auditoria do S3: a F1 não tem olhada]** Decisão do lead: todo registro é trancado com a trava de tempo para R_fim, e o α inteiro vai para o teste final, Z_dec ≥ 2,576 (PM §3.6, §7.1 item 7). Motivo: a janela da olhada não estava definida de forma única, e depois de R_olh qualquer um com o log calcularia o Z da janela. Uma olhada pode voltar na F2, com desenho próprio (PM §4.3). Texto anterior, para registro: Mecanismo da olhada intermediária. Para saber se Z ≥ 4,0 no dia 6, o script precisa saber a condição e o alvo de cada ciclo até o corte e quais foram injetados (os injetados somariam ~+0,23 ao Z no dia 1; PM §3.6), sem quebrar o cegamento do resto da coleta. **Desenho fixado em PM §7.1 item 7 [11/dez/2026, auditoria do S3; alinhado na rodada 2]:** **[rodada 4]** o registro de cada ciclo da janela da olhada é trancado com a trava de tempo do drand para a rodada R_olh (corte + F_ots), e o dos demais para R_fim (não há chave, guardião, semente de HMAC nem derivação de chaves); depois de R_olh, um único comando, disparado pelo dono, decifra só os registros até o corte, confere injetor e alvos desses ciclos, tira os injetados, roda o script congelado e devolve só "cruzou", "não cruzou" ou "defeito". Os registros decifrados não são gravados. Limite declarado: depois de R_olh, quem tem o log consegue calcular o Z do dia 1 (PM §7.1 item 7; regra das tentativas, PM §3.9). Alternativa em aberto: retirar a olhada | P0 | T-042, T-062, T-063 | `metodologo-reg` (desenho) + `engenheiro-pipeline` (comando da olhada sobre o registro cifrado, PM §7.1) + criador-de-skills (se virar modo da `/abrir-lacre`) | Resolvida: PM §3.6 e §7.1 item 7 dizem "sem olhada"; o pré-registro da F1 declara isso, e T-077 fica cancelada | PM §3.6, §3.8, §7 risco 4 |
| T-156 | **[nova]** Cegamento do log. A condição do ciclo, a direção do PEDIDO e o texto da chamada não podem ficar em claro no log até a abertura. Em claro, quem acessa a máquina calcula um Z parcial ~60 s depois de cada ciclo, assim que o drand publica a rodada. Cifrar esses campos com chave guardada fora da máquina, ou gravar só o compromisso (hash com nonce) e revelar na abertura. **[11/dez/2026, auditoria do S3]** Desenho fixado em PM §7.1 (sorteio no daemon, registro trancado com a trava de tempo do drand para R_fim (**[rodada 5]** sem olhada), **[rodada 4]** sem guardião de chave, compromisso no log, injeção na coleta). Implementação do tlock à escolha do `engenheiro-pipeline` (`tle` em Go ou `tlock-js`, testada em 11/dez/2026; não há biblioteca Python oficial), com a chave pública da quicknet fixada no código e não buscada na rede. **[rodada 5] Pendência anotada para antes de selar:** testar a interoperabilidade entre `tle` e `tlock-js` (cifrar num, decifrar no outro), porque a abertura pode usar outra implementação que não a do daemon. **Condição para selar o pré-registro da F1** | P0 | T-056, T-042 | `metodologo-reg` (desenho) + `engenheiro-pipeline` (implementação) | Teste de aceite de PM §7.1 item 9 **[alinhado na rodada 2 da auditoria do S3; na rodada 5, quatro partes]**, em quatro partes: (1) confidencialidade: com acesso só à máquina, ao repositório e às rodadas públicas do drand, um script não recupera a condição, a direção, a polaridade nem a marca de injeção de nenhum ciclo, e o `/status-cego` segue funcionando sem esses campos, e **[rodada 3]** com o daemon interrompido em instantes sorteados da geração nada dos bits do ciclo não selado fica legível (bloco cifrado com chave efêmera até o selo, PM §7.1 item 3); (2) injetor de ponta a ponta com fonte de fixture e rodada de liberação de teste já publicada: bruto bit a bit idêntico nos não marcados, exatamente k_inj inversões na direção de s nos marcados, fração de marcados compatível com 4%, contagem do registro de fim de ciclo igual à diferença real; (3) predeterminação: com `os.urandom` fixo, duas fixtures de áudio diferentes dão os mesmos sorteios, o registro do sorteio vem antes da abertura do stream e nenhum caminho refaz o sorteio; **[rodada 4]** (1) também: todo registro aponta para R_fim e decifrar antes dela falha; (4) persistência: 60 cortes de energia reais sorteados entre a gravação do bloco e 5 s depois do selo, com zero selo sem bloco e, **[rodada 5]** depois de cada reinício, cadeia verificável pela regra de recuperação, com o log em fsync a cada registro e a cópia noutro dispositivo físico (PM §7.1 itens 3 e 9; saída do script, seção 13) | criador-de-skills 11/dez; PM §3.8 |
| T-157 | **[nova]** Exame de admissão medido em EXPERIMENTOS nulos, não em ciclos. Os 14.400 ciclos do calendário da F1 (8.467 primários sem injeção; `config/parametros-porteiro.json`, blocos `calendario` e `tamanho`) formam um único experimento e não medem a taxa de falso positivo do teste final. Com 5.000 experimentos nulos simulados, a chance de pegar um analisador com falso positivo 2× acima de α é de 94% (tabela no `SKILL.md` de `/exame-de-admissao`; o padrão de 2.000 deixa passar cerca de metade desses casos). Ajusta o critério e o entregável de T-064. **Anotação de 11/dez/2026 (contradição achada no teste S3):** critério escrito em PM §3.8 (5.000 experimentos; intervalo 13 a 39 no ruído calibrado e só o teto nos cenários de estresse, porque a V_dec é conservadora de propósito; injeção de poder e cobertura do ε_sup), com contas em `analises/poder/regra_decisao_f1.py`. Falta gravar no arquivo de parâmetros (T-054) e ajustar o `SKILL.md` (o padrão de 2.000 e o intervalo bilateral único) | P0 | T-063, T-054 | `metodologo-reg` (critério e número de experimentos no arquivo de parâmetros) + `analista-reg` (execução) | Critério de T-064 reescrito em experimentos nulos, com o poder declarado; o relatório do exame traz a taxa observada e o intervalo aceito | criador-de-skills 11/dez; `.claude/skills/exame-de-admissao/SKILL.md` |
| T-159 | **[nova]** Pastas de saída: `selos/` (log encadeado e recibos do `/selar`) entra no git; `resultados/<experimento>/` entra ou não conforme o caso (o que só pode ser visto depois da abertura fica no `.gitignore` até ela). Regra escrita no `.gitignore` e num README curto | P1 | T-024, T-068 | `engenheiro-pipeline` | `git check-ignore` confirma a regra para cada pasta; README com a política de cada uma | criador-de-skills 11/dez |

### 1.3 Pré-registro e coleta (F1)

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-071 | Banco de ~40 chamadas em rodízio de tradições (evocação kardecista como convite aberto, salmo ou oração sem evocação, fórmula budista ou vedanta, chamada laica), com citação conferida em `fontes/`; congelado com hash | P0 | T-017, T-043, T-148 (**[crítico]** sai T-041: o banco é escrito dentro do Claude Code, sem a chave da API) | `curador-da-tese` com `espiritismo`, `abraamico`, `oriente`, `pesquisa-psiquica` (via `/time-saberes`) | Arquivo do banco com localizador canônico em cada texto; hash selado | PM §3.4, §6.1; IA ideia 7 |
| T-072 | Texto do pré-registro da F1 para o OSF: pergunta, braços, primário único, N fixo, "sem olhada" (T-150, resolvida), três zonas, secundárias, controles, árvore, braços F2 e F3 já declarados, e a frase "um positivo não identifica o agente" | P0 | T-035, T-055, T-063, T-071, T-054, T-060, T-064, T-150 **[crítico]** (o texto precisa dos parâmetros, da fonte escolhida e do exame aprovado; a T-150 foi resolvida sem olhada) | `metodologo-reg` | Documento completo, com o aceite do critério de fracasso | PM §2.2, §3.1-3.9, §7 riscos 8-9; Int §5.10; Pens P9; TCI §4.3 |
| T-073 | Parecer do `auditor-de-sinal` sobre o pré-registro | P0 | T-072, T-025 | `auditor-de-sinal` (`/controle-de-qualidade`) | Parecer `aprovado`, ou `com ressalvas` já resolvidas, arquivado | PM §3.10 dias 3-4, §7 risco 12 |
| T-074 | Selar e publicar: pré-registro, script de análise, banco de chamadas e parâmetros da trava de tempo (cadeia e chave pública da quicknet, rodada R_fim; PM §7.1, rodadas 4 e 5) | P0 | T-073, T-040, T-042, T-024 | lead (`/selar`) + dono (publica no OSF) | Hashes e recibos `.ots`; link do OSF com data anterior à coleta | PM §3.10 |
| T-075 | Preparar o Mac para 24/7 (`caffeinate`, sem repouso, energia). **[crítico]** E sem som de saída durante a coleta: alertas, notificações e volume do sistema mudos, porque o microfone é a fonte de bits (PM §3.4, risco 6) | P1 | T-039 | dono + `engenheiro-pipeline` | 48 h sem lacuna no `/status-cego`; configuração de som registrada no log | PM §3.4, §3.5, §7 riscos 6 e 14 |
| T-076 | Coleta da F1: 10 dias, acompanhada só pelo `/status-cego` | P0 | T-058, T-060, T-061, T-064, T-069, T-074, T-075, T-057, T-062 **[crítico]** | `engenheiro-pipeline` (operação) | Log de 10 dias; lacunas excluídas por regra prévia; ≤ 144 desvios e ≤ 720 perdas totais, em ciclos do calendário (PM §3.6, rodada 3) | PM §3.10 dias 5-14 |
| T-077 | **[cancelada em 11/dez/2026, rodada 5: a F1 não tem olhada (T-150)]** Olhada intermediária declarada (dia 6, ~10% da informação): só a decisão "cruzou Z ≥ 4,0 ou não", pelo script congelado | P0 | T-076, T-150 **[crítico]** | dono dispara; `analista-reg` | Registro da olhada com hash; nenhum outro número revelado | PM §3.6, §3.10 |
| T-078 | Abertura única (dia 15) com `/abrir-lacre`: tira os ciclos injetados pela chave, confirma a recuperação das injeções, classifica nas três zonas | P0 | T-076, T-070 | dono dispara; `analista-reg`; `auditor-de-sinal` | Relatório com Z, ε_sup, zona e taxa de injeções recuperadas | PM §3.9 |
| T-079 | Publicar o resultado da F1, qualquer que seja (o nulo com o limite de ε), e registrar em `decisoes.md` e `sessoes.md` | P0 | T-078 | `metodologo-reg` (texto) + `auditor-de-sinal` (parecer) + dono (publica) | Texto publicado no OSF e no repositório | PM §3.9; CLAUDE.md regra 6 |
| T-080 | Decidir a passagem F1 → F2 pela árvore escrita antes | P0 | T-079 | dono + `metodologo-reg` | Decisão registrada, citando o ramo da árvore | PM §4.2 |
| T-158 | **[nova]** Instalar o cliente `ots` do OpenTimestamps (pacote `opentimestamps-client`, PyPI), com a instalação conferida. Sem ele, o `/selar` grava o compromisso mas deixa o recibo `.ots` pendente | P0 | T-024 | dono (autoriza e instala) | `ots --version` responde, e um selo de teste gera o recibo `.ots` | criador-de-skills 11/dez; `.claude/skills/selar/SKILL.md` |

### 1.4 Trilha M (paralela, desde a F0)

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-081 | Protocolo da Trilha M: dias sorteados por HMAC entre ato pró-social e neutro; escala curta de humor; variabilidade cardíaca se houver wearable; diário conduzido pelo Claude, que não pontua (ferramenta em T-152 **[crítico]**); cruzamento com o Porteiro rotulado como exploratório; a lei escrita em duas camadas (mediada e direta) | P1 | T-044, T-019 | `metodologo-reg` + `curador-da-tese` | Protocolo selado antes do primeiro dia | PM §4.7; Int I11; Pens P1 |
| T-082 | Executar a Trilha M por 8 semanas | P1 | T-081, T-152 **[crítico]** | dono | Diário completo e análise pré-registrada rodada | PM §4.7, §4.9 |
| T-152 | **[crítico, nova]** Ferramenta da Trilha M, que não tinha dono: (a) sorteio diário por HMAC entre ato pró-social e neutro, com a semente selada; (b) skill do diário, inline porque conversa com o dono, que aplica a escala curta de humor, registra o ato e **nunca pontua nem comenta o desfecho**; (c) script de análise congelado antes do primeiro dia | P1 | T-081, T-024 | criador-de-skills (sorteio e diário) + `analista-reg` (script) | Uma semana simulada gera o diário, o sorteio confere com a semente e o script roda nos dados simulados | PM §4.7; Int I11 |

---

## Onda 2: expansão

### 2.1 F2: fonte trocada e mecanismo

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-083 | Medir a taxa real do TrueRNG (meta: 10⁷ bits em ~25 s); se não chegar, reduzir o N por ciclo e recalcular o poder | P0 | T-037 (aparelho entregue) | `engenheiro-pipeline` + `metodologo-reg` | Medição registrada e poder recalculado | PM §4.3 |
| T-084 | Leitor do TrueRNG decidindo; microfone como testemunha (lido em paralelo, pontuado contra os mesmos alvos, nunca decide) | P0 | T-083 | `engenheiro-pipeline` | Os dois fluxos no log, com hash | PM §4.3; Int tabela #7 |
| T-085 | Teste de Wood: sorteio selado semanal de qual aparelho é o "A" | P1 | T-084 | `engenheiro-pipeline` + `metodologo-reg` | Sorteio selado antes de cada semana | PM §4.3; Int tabela #8 |
| T-086 | Fluxo XOR × fluxo SHA-256: a resposta oficial de metade dos ciclos sai do hash do bloco | P1 | T-084 | `metodologo-reg` (desenho) + `analista-reg` | Desenho no pré-registro da F2; analisador calcula os dois | PM §4.3; Int I9, §5.2 |
| T-087 | Prefixos aninhados (10³, 10⁵, 10⁷) e N oficial sorteado | P1 | T-063 | `analista-reg` | Curva em √N calculada no ensaio simulado | PM §3.7 S4, §4.3 |
| T-088 | Segunda máquina numa das semanas | P2 | T-084 | `engenheiro-pipeline` + dono | Semana registrada com a máquina trocada | PM §4.3 |
| T-089 | Pré-registro da F2 (fracasso: ε_sup < 5 × 10⁻⁶), parecer e selo | P0 | T-080, T-083 a T-087, T-153 **[crítico]** | `metodologo-reg` + `auditor-de-sinal` + dono | Pré-registro publicado antes da coleta | PM §4.3 |
| T-090 | Coleta, abertura e publicação da F2; decisão pela árvore (por bit → F4; meta → F3; artefato → corrigir e repetir; nulo com poder → F3) | P0 | T-089 | `engenheiro-pipeline` + `analista-reg` + dono | Relatório publicado e decisão registrada | PM §4.3, §3.9 |
| T-153 | **[crítico, nova]** Pensar antes de construir: antecipar o Moinho de Orações para a F2? Em `ideias-ia/00` ele é o 2º passo ("o teste mais barato e mais forte do modelo por bit sem humano", ~0,7 σ previsto por bloco de 12 milhões de bits) e é onde a IA via API entra no centro do experimento. No PM ele ficou para a F3b, meses 2-4. Só raciocínio: poder com o TrueRNG, conflito com o primário da F2 (mesma fonte e mesmos segundos), custo da API (~US$ 25/mês), exigência da segunda máquina a bateria e o teste de artefato | P1 | T-055, T-083 | `metodologo-reg` (parecer) + `auditor-de-sinal`; dono decide | Parecer arquivado e decisão do dono registrada antes do pré-registro da F2 (T-089); se "sim", T-094 sobe para a onda 2.1 com dependência em T-084 em vez de T-090 | IA ideia 3 e "Por onde começar"; PM §4.4(b) |

### 2.2 F3: pôr quem chama no circuito (cada braço com pré-registro próprio)

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-091 | Abrir a interlocução com casa espírita, médium e NUPES (só depois da F1 publicada) | P1 | T-079 | dono | Contato feito e registrado | PM §9 #10; Pens §3 (Moreira-Almeida) |
| T-092 | Criar o agente `articulador-casas`: convite, consentimento, LGPD, ata, nenhuma abordagem a pessoas vulneráveis, Umbanda só com praticantes | P1 | T-091 | criador-de-prompts | Arquivo do agente; modelo de termo de consentimento revisado | PM §8.2, §7 risco 15 |
| T-093 | F3a, Corrente: tiptologia eletrônica com envelope criptográfico, prece canônica (ESE cap. XXVIII), código de sinais, portão de prontidão, braço de oração sem evocação, blocos fixos de 10⁶ bits, modelo com efeito de sessão | P1 | T-090, T-092 | `metodologo-reg` + `articulador-casas` + `curador-da-tese` | Pré-registro próprio; sessões abortadas registradas | PM §4.4(a), §6.2; Int I1, I4; Pens P6, P7 |
| T-094 | F3b, Moinho de Orações: INTENÇÃO HI, INTENÇÃO LO, DISTRATOR e SEM AGENTE; RNG numa segunda máquina a bateria; teste de artefato antes de valer | P1 | T-090 (ou T-084, se T-153 antecipar) **[crítico]**, T-041 (teto revisto para ~US$ 25/mês) | `engenheiro-pipeline` + `metodologo-reg` | Teste de artefato A × B registrado; pré-registro próprio | PM §4.4(b); IA ideia 3 |
| T-095 | F3c, Oráculo do Livro: corpus em JSON com hash (ESE, Evangelhos, I Ching de Legge; conferir os direitos das traduções), embeddings locais congelados, percentil semântico com nulo uniforme, juiz LLM só secundário e calibrado em 1.000 casos sintéticos; ~5.000 consultas. Pode recrutar já durante a F1. **[crítico]** Construir e calibrar não depende de ninguém; recrutar depende da exceção decidida em T-046, de termo de consentimento e LGPD (as perguntas das pessoas são dado pessoal) e, se o recrutamento passar por casas espíritas, do `articulador-casas` (T-092) | P1 | T-063; recrutamento: T-046, T-041 (juiz secundário) **[crítico]** | `engenheiro-pipeline` + `pesquisador-de-pensadores` + `metodologo-reg` | Calibração com percentil médio ≈ 0,5; app no ar; pré-registro próprio; termo de consentimento antes da primeira consulta real | PM §4.4(c), §7 risco 15; IA ideia 2 |
| T-096 | Decidir se o dono será operador na F3 (30-45 min/dia) | P1 | T-079 | dono | Decisão registrada | PM §9 #11 |
| T-097 | F3d, o dono como operador: modo A (conhece a direção) e modo B (cego para o gabarito), ~60 respostas por sessão | P1 | T-096, T-090 | `metodologo-reg` + dono | Pré-registro próprio; sessões registradas | PM §4.4(d) |
| T-098 | F3e, Dias raros: consulta única sorteada × cadência normal | P1 | T-090 | `metodologo-reg` | Pré-registro próprio | PM §4.4(e), §6.2 #3; Int I1, I10 |
| T-099 | O F e o estado do operador como fatores sorteados dentro dos braços humanos: concentração × entrega × distração; preceito × sem preceito; dupla com vínculo × individual; batida no fone × silêncio; experimentador convidativo × neutro. **[crítico]** Mais o fator **início pelo operador × pela máquina** na F3d: o DAT está na tabela de modelos rivais (T-055) e nenhuma outra tarefa o testa | P2 | T-093, T-097 | `metodologo-reg` | Fatores e direções previstas nos pré-registros, com a previsão do DAT escrita | Int I3, I4, §1 #31, §3.3, X6, X7; Pens P6, objeção 2 |
| T-100 | Skill `/registrar-sessao` refeita: abre sessão humana com envelope criptográfico, portão de prontidão e ata (não sorteia mais HI/LO/BL do REG caseiro) | P1 | T-024 | criador-de-skills | Sessão de teste gera envelope, ata e hash | PM §8.3 P2; SK #10 |

### 2.3 Teoria

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-101 | Criar o agente `teorico-tri` e a skill `/ficha-falsificabilidade` | P1 | — | criador-de-prompts + criador-de-skills | Agente e skill; caso de PR §6 (afirmação metafísica não ganha teste fabricado) passa | PM §8.2, §8.3 P1; PR §3.2 |
| T-102 | T.R.I. reescrita como tabela de modelos rivais; glossário único de V, F, I e U (com unidade ou rótulo "analogia"); lista única de leis; ficha de falsificabilidade por afirmação | P1 | T-101, T-055, T-155 **[crítico]** | `teorico-tri` | Documento teórico consolidado e tabela de falsificabilidade | Mapa frente 6, §4.1, §4.5; PM §5 Teoria; Pens objeção 9 |
| T-103 | Substituir o doc 3 §4 ("não falha se nada acontecer") pelo critério de fracasso | P1 | T-101 | `teorico-tri` | Doc 3 sem a frase; critério no lugar | Mapa §4.1; Pens P9; PM §5 |
| T-104 | Nomear os dois sentidos de "ação e reação" (moral e físico) em todo documento; taxonomia de ordens de causalidade; lei moral em duas camadas (processual, testável; jurídica entre vidas, tese religiosa); alerta ético contra ler vítimas e doentes como "devedores" | P1 | T-101, T-017, T-028, T-155 **[crítico]** | `teorico-tri` + `curador-da-tese` | Seção na teoria e regra em `.claude/rules/teoria.md` (criada em T-028). **[crítico]** A seção concilia as duas divisões em duas camadas que o backlog usa (mediada × direta em T-081; processual × jurídica aqui), com a linha correspondente no `GLOSSARIO.md` | Pens P1, P2, objeção 17 e objeções internas; Int I11 |
| T-105 | Tirar dos docs 2 e 3 a linguagem quântica, o "observador altera o colapso", o acoplamento spin-elétrico, `E = V²·k` e o Schumann como "sintonia" (ou marcar como analogia); declarar onde a T.R.I. discorda do MPI de Lucadou | P1 | T-101, T-155 **[crítico]** (Lucadou 1995 e 2001, Wigner, Bohm do bloco 2) | `teorico-tri` | Docs sem as frases ou com o rótulo; seção sobre o MPI | Pens P4, P8, objeções 10, 11, 16; Int §0.4, I9; PM §5 |
| T-106 | Nota de posicionamento: citar a linhagem (James 1898, Swedenborg, Kardec) em vez de apresentar o axioma como novo; colisão com a "ressonância mórfica"; *Kybalion* de 1908, nunca "sabedoria antiga"; a ressonância do PEAR como precedente | P2 | T-101, T-107 | `teorico-tri` + `redator-autoral` | Nota publicada no repositório | Pens "Em um minuto" 1, P3, objeções 19-20 |

### 2.4 Documentos

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-107 | Criar o agente `redator-autoral` (funde o `redator-editor`) | P1 | — | criador-de-prompts | Arquivo do agente; caso de PR §6 passa | PM §8.2; PR §3.2 |
| T-108 | Docs 1 a 3 marcados como registro histórico; versões autorais na voz do dono, separando visão, elaboração da IA e crítica; sem resíduos de chat; sem o objetivo de "acabar com o materialismo via hardware" | P1 | T-107 | `redator-autoral` + dono | Originais com nota de proveniência; versões novas aprovadas pelo dono | Mapa frente 7, §4.6; PM §5 Docs; Pens objeções internas (DN 11) |
| T-109 | README reposicionado como "interfone em teste aberto"; REG separado publicamente da TCI; sem "não é pseudociência", sem misturar 7σ com z = 3,81, sem promessas | P1 | T-045, T-072, T-107 | `redator-autoral` + `auditor-de-sinal` | README novo com parecer aprovado | PM §5, §9 #13; Mapa §2.5; Pens P10 |
| T-110 | Docs 8 e 9: tirar os selos "VALIDADO" e "FATO"; cortar o "Padrão Binário"; registrar que a "Chamada Aberta" virou o braço SILÊNCIO/CHAMADA | P2 | T-107 | `redator-autoral` | Docs revisados com parecer | Mapa §2.5; PM §5 Docs |
| T-111 | Skill `/sincronizar-parametros` (fork, haiku) e correção das divergências entre documentos (taxa, custo, efeito, Z do PEAR, número de artigos, comando SV, datas) | P2 | T-054 | criador-de-skills + `redator-autoral` | Relatório da skill sem divergência aberta | Mapa §4.5, frente 11; SK #9; PR frente 11 |
| T-154 | **[crítico, nova]** Aviso de "superado pelo Plano Mestre; REG congelado" no topo dos documentos do REG que ainda se apresentam como vigentes e que nenhuma tarefa cobria: `docs/2-experimento/protocolo-tripolar-reg-v1.md` (protocolo v2.0), `docs/3-aparelho-reg-v1/otimizacao-do-fator-f.md`, `docs/3-aparelho-reg-v1/README.md` (meta "Z>2 com 100k trials", "7 testes NIST"), `V1 - Software.md` ("pronto para uso científico") e `V1 - Setup.md` (3σ por amostra). Só o aviso: reescrever fica para quando o REG voltar (T-138) | P2 | T-038, T-107 | `redator-autoral` | Aviso nos 5 arquivos, com ponteiro para `plano/plano-mestre.md` | Mapa §1 "Em que estágio está", §2.2, §2.3 |

### 2.5 Referências e acervo

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-112 | Criar o agente `auditor-de-fontes` e as skills `/verificar-fontes` e `/leitura-critica` | P1 | — | criador-de-prompts + criador-de-skills | Agente e skills; caso de PR §6 (`pesquisador-bibliografico`) passa | PM §8.2, §8.3 P1; SK #2, #5; CC `auditar-citacao` |
| T-113 | Auditar `docs/4-referencias/`: corrigir as contas do artigo 00 (Z subestimado ~70×; 4,2e-5 contra 20,8e-5); trazer o PortREG para os resumos 06 e 07; corrigir "pseudoaleatório = efeito zero"; rotular 08, 09, 10, 13 e 14 como "sem fonte"; README da pasta (15 artigos, selos); tirar "o PEAR nunca foi desmentido" | P1 | T-112 | `auditor-de-fontes` | Tabela de auditoria (afirmação, fonte, confere ou não) e resumos corrigidos | Mapa §2.4, §4.2, frente 8; PM §5 Docs |
| T-114 | Substituir os PDFs retirados do git por citação e link para a fonte oficial nos `.md` de `docs/4-referencias/` | P2 | T-112 | `auditor-de-fontes` | Cada resumo com referência completa e link | pend Organização |
| T-115 | Documento de críticas e replicações (PortREG 2000, Bösch 2006 e a resposta de Radin, GCP e Bancel 2017, Jeffers 2006, fechamento do PEAR, Maier 2018, Transparent Psi) e a resposta do projeto a cada ponto | P1 | T-112, T-116 | `auditor-de-fontes` | Documento com referência completa | Mapa §4.2, frente 9; Pens P5, §5 |
| T-116 | Obter e fichar o PortREG (*JSE* 14(4), 2000) e as leituras do bloco 1 | P1 | T-015 | `pesquisador-de-pensadores` | Linhas no `INDICE.md` de `fontes/ciencia/` e fichas | Pens §6 bloco 1; 1c §3.4 |
| T-117 | Resolver as pendências de verificação: frase de Hyman-Honorton, Stevenson p. 251, Lucadou "forbidden", os 7σ do GCP, Alcock, data do IBPP, Pauli ("physis" ou "physics"), I Ching Hex. 4, a razão "nearly seven times" do PEAR, Poulin 2013; frases [fonte não localizada] fora de aspas | P2 | T-112 | `auditor-de-fontes` | Seção "Verificação" atualizada em cada arquivo de origem | Pens §7; Int I1, I4, I11 |
| T-118 | Ampliar o corpus: Kardec em português (conferir a edição de Guillon Ribeiro), Sefaria texto a texto, licença dos artigos de Prandi, traduções de Steiner, fichas das obras protegidas | P2 | T-015 | `pesquisador-de-pensadores` | Linhas novas nos `INDICE.md`, com licença e SHA-256 | 1c §3.4 |
| T-119 | Ler e fichar Hernani G. Andrade e *Mecanismos da Mediunidade* | P2 | T-015 | `pesquisador-de-pensadores` + `espiritismo` | Fichas em `fontes/espiritismo/fichas/` | Pens §3 (Pontes 1), §7 |
| T-155 | **[crítico, nova]** Fechar as leituras dos blocos 2 a 4 de Pens §6 que ainda faltam no corpus. T-116 cobre só o bloco 1, e Pens §6 diz que o bloco 2 vem "antes de reescrever a T.R.I.", o 3 "antes de falar de karma" e o 4 "antes da TCI". Primeiro conferir nos `INDICE.md` o que já está em `fontes/` (Kardec, James, Myers, Sidgwick, Pāli e Bíblia já estão em parte); depois fichar o resto (Lucadou 1995 e 2001, Wigner 1961, Bohm, Stevenson pp. 251-252, Matlock, Freire et al. 2022, Boccuzzi & Beischel 2011, Barušs 2001) | P2 | T-015 | `pesquisador-de-pensadores` | Tabela "leitura × está no corpus (arquivo) ou ficha nova"; linhas novas nos `INDICE.md` | Pens §6 blocos 2-4, §7 |

### 2.6 Divulgação e método

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-120 | Criar o agente `estrategista-divulgacao` (só depois da F1 publicada) | P2 | T-079 | criador-de-prompts | Arquivo do agente | PM §8.2; PR frente 12 |
| T-121 | Reescrever os modelos de e-mail como convite à replicação do kit e à colaboração adversarial (2 céticos + 2 simpatizantes, objeções arquivadas antes); marcos mínimos por onda de contato; segmentação | P2 | T-120, T-046 | `estrategista-divulgacao` + dono | Modelos novos aprovados pelo dono; nenhum envio sem aprovação | PM §5 Campanha; Mapa frente 12, §4.6; Int §3.6 |
| T-122 | Tabela "efeito × rigor" por versão de protocolo e de fonte (termômetro de Langmuir) | P2 | T-090 | `analista-reg` | Tabela atualizada a cada fase | PM §7 risco 11; Int tabela #37, I10 |

---

## Onda 3: depois de dados

Quase tudo aqui só começa se uma fase anterior der um resultado específico. A condição está na coluna "Depende de".

| ID | Tarefa | P | Depende de | Responsável | Entregável verificável | Origem |
|---|---|---|---|---|---|---|
| T-123 | Triagem de operadores (20 a 30 pessoas, duas fases, mesmo critério para todos) com decodificador congelado por operador e critério de estabilidade | P3 | sinal em T-093 ou T-097 | `metodologo-reg` + `articulador-casas` | Pré-registro da triagem; decodificadores com hash | PM §4.4; Int I5, X4 |
| T-124 | Covariáveis exploratórias: estado fisiológico (PPG) como covariável e nunca como filtro; diário "sessão forte ou fraca" antes da abertura; tempo sideral local | P3 | T-097 | `metodologo-reg` | Covariáveis declaradas no pré-registro | Int §3.3, tabela #20, #42 |
| T-125 | F4, codificação: símbolos de 32 opções em Hadamard, 25% de pilotos com ponderação pré-registrada, entrelaçamento entre dias, SPRT com teto e saída "não sei" | P1 | ε > 0 replicado (T-090 ou F3) | `metodologo-reg` + `analista-reg` + `engenheiro-pipeline` | Pré-registro da F4; taxa de informação em bit/h com IC de 95% | PM §4.5; Int I2, I7, §3.4-3.5 |
| T-126 | Caixa Postal: codebook público de 32 mensagens, χ² contra a uniformidade e contra a testemunha, máscara XOR secreta por ciclo | P2 | T-125 | `metodologo-reg` + `engenheiro-pipeline` | Codebook com hash publicado antes | PM §4.5 |
| T-127 | Mensagem dividida entre fontes ou casas (cross-correspondences de Myers) | P2 | T-125 | `metodologo-reg` | Pré-registro próprio | PM §4.5; Int I6, X11; Pens P7 |
| T-128 | Evocação Evolutiva: bandit exploratório, depois confirmação com as chamadas campeãs congeladas contra chamadas sorteadas e SILÊNCIO; pipeline simulado mais de 1.000 vezes | P2 | T-125, T-071 | `curador-da-tese` + `engenheiro-pipeline` + `metodologo-reg` | Simulação com PRNG; fase confirmatória pré-registrada | PM §4.5; IA ideia 7 |
| T-129 | Teste uso × exploração (axioma da não transmissão de Lucadou, LM 318) | P2 | T-125 | `metodologo-reg` | Pré-registro próprio | PM §4.5; Int I10, X9, §5.4 |
| T-130 | Vinte Perguntas e modo ARV (vídeo vívido só do resultado real) | P3 | T-125 | `metodologo-reg` | Pré-registro próprio | IA (absorvidas); Int I8, X8 |
| T-131 | Cofre do Tempo: bits de hoje, chamados daqui a uma semana; blocos nunca chamados como controle | P2 | T-125 | `engenheiro-pipeline` + `metodologo-reg` | Pré-registro próprio; chave guardada fora da máquina | PM §4.6; IA ideia 4 |
| T-132 | Cofre de Thouless 2.0: frase diceware e hash argon2 gerados no aparelho do voluntário; remetentes vivos primeiro; consentimento e LGPD | P3 | T-125, T-092 | `engenheiro-pipeline` + `articulador-casas` | Página estática; compromissos com OpenTimestamps | PM §4.6; IA ideia 8 |
| T-133 | TCI Nível 2, Ouvido Honesto: dicionário de alucinação em ~100 h de ruído puro, injeção cega de voz a −30 dB, ganzfeld do EVP | P3 | T-079, T-155 **[crítico]** (bloco 4 de Pens §6) | `engenheiro-pipeline` + `analista-reg` | Distribuição nula de cada métrica antes de qualquer sessão | PM §4.6; IA ideia 9; TCI §4.4-4.5 |
| T-134 | Psicógrafo Sintético: modelo aberto local escolhendo tokens por bits físicos; juiz por verossimilhança; M = 32 contra ~160 mil bits por token | P3 | T-133 | `engenheiro-pipeline` + `metodologo-reg` | 1.000 sessões com PRNG dão posto uniforme | IA ideia 5 |
| T-135 | Corrente de oração em bits selados (blocos gravados antes; metade nunca observada como controle) | P3 | T-131 | `engenheiro-pipeline` + `metodologo-reg` | Pré-registro próprio | IA ideia 6 |
| T-136 | Variante B do gabarito: eventos do mundo real com polaridade sorteada | P3 | T-079 | `metodologo-reg` | Braço secundário pré-registrado | IA ideia 1 |
| T-137 | Kit aberto para replicação (só software e RNG USB) e `CONTRIBUTING.md` (como replicar e reportar dados, inclusive nulos) | P2 | T-079, T-031 | `engenheiro-pipeline` + `redator-autoral` | Kit instalável e documentado por terceiro | PM §4.6; Mapa §5; Int §5.9 |
| T-138 | O REG BC547 só volta se a F2 marcar "por bit" e a taxa virar gargalo: comparador, várias fontes, gravação bruto/XOR/hash, multilimiar, sentinelas, testemunha, PRNG num segundo microcontrolador, bateria | P3 | marca "por bit" em T-090 | `engenheiro-pipeline` (escopo reaberto) | Desenho revisto e aprovado pelo `auditor-de-sinal` | PM §4.6; Int §3.2, §5.3, X0-X2, X6; Mapa frente 5 |
| T-139 | Firmware: sair do `.md` para `firmware/` com o core fixado; corrigir estouro offline, ADC e DAC em ISR, SD aberto por amostra, timestamp; número de sequência por amostra; compilar | P3 | T-138, T-053 | `engenheiro-pipeline` | Firmware compilando, ou reporte "compilação não verificada" | pend Técnico; Mapa §4.3, frente 3 |
| T-140 | Viés do bit (limiar fixo em 2048): desviesar com XOR, von Neumann ou limiar adaptativo | P3 | T-138 | `engenheiro-pipeline` | Teste com fonte enviesada: viés removido | pend Técnico; Mapa §4.3 |
| T-141 | Bobina de 7,83 Hz fora de qualquer desenho confirmatório; se testada, bifilar campo/sham/off, sem operador, bateria separada, com controles de trilho, batimento do DAC e Wi-Fi | P3 | T-138 | `engenheiro-pipeline` | Plano de controles aprovado pelo `auditor-de-sinal` | pend Técnico; Mapa §4.3; Int I9, tabela #13 |
| T-142 | Esquema elétrico, alimentação do ESP32 pela bateria e ganho do op-amp (contradições entre `V1 - Hardware.md` e o Manual) | P3 | T-138 | `engenheiro-pipeline` | Esquema único e documentado | Mapa §2.3, §4.3, frente 5 |
| T-143 | Retomar as compras do REG com a lista revista | P3 | T-138, T-038 | dono | Planilha atualizada | pend Compras |
| T-144 | FieldREG em casa espírita ou gira, com segmentos e classificação fixados antes do evento; médium em transe × vigília com EEG de consumo | P3 | T-092 | `metodologo-reg` + `articulador-casas` | Pré-registro próprio e autorização da casa | Int X10, §5.6-5.7 |
| T-145 | Avaliar o encerramento pré-registrado depois de F1, F2 e F3; se o critério bater, declarar e publicar o "interfone por aleatoriedade, nesta forma" como inviável | P1 | T-079, T-090, T-093 a T-098 | `metodologo-reg` + dono | Documento publicado com os limites de ε | PM §4.8; Int §4 |
| T-146 | *Registered report* e replicação multicêntrica | P3 | T-137 | `metodologo-reg` + dono | Submissão ou acordo com outro laboratório | Pens objeção 8 |
| T-147 | Avaliar renomear pastas com espaços e acentos (operação em massa: listar antes em `movimentacoes.md`) | P3 | — | dono | Decisão registrada | Mapa §5 |

---

## O que saiu dos pendentes antigos e para onde foi

Os itens técnicos do `memory/pendentes.md` de 11/dez foram pensados para o REG caseiro. Com o Plano Mestre, eles mudam de lugar:

| Item antigo | Agora |
|---|---|
| `analise_dados.py` fabrica Z | Analisador novo (T-063), exame de admissão (T-064), aposentadoria (T-066) |
| Viés do bit no limiar 2048 | T-140, só se o REG voltar |
| `reg_server.py` | Substituído pelo daemon (T-056); aposentado em T-066 |
| Firmware nunca compilado | T-139, só se o REG voltar |
| Dimensionamento com PEAR e PortREG | Feito no Plano Mestre (contas próprias, §3.6 e §4.3); vira parâmetro em T-054 |
| Pré-registro | T-072 a T-074 (F1) e T-089 (F2) |
| Compras (2 de 33) | Congeladas (T-038); retomada em T-143 |
| Controles da bobina | T-141, só se o REG voltar |
| `requirements.txt`, `firmware/`, `dados/`, fonte única, PDFs por citação | T-030, T-139, T-068, T-054, T-114 |

---

## Revisão do crítico (11/12/2026)

Comparação do backlog com `00 - Mapa`, `02 - Plano Mestre`, os três `1b`, `1c`, `pensadores/00`, `intersecoes/00`, `ideias-ia/00`, `pesquisa-tci.md` §4, `movimentacoes.md`, `memory/` e o estado do disco (`fontes/`, `.claude/`). Tudo o que mudou está marcado **[crítico]** nas tabelas.

**Estado real que o backlog não refletia**
- T-012 já estava resolvida por `fontes/.gitignore` (`*/local/`): marcada **feito**.
- T-014: `README.md` e `REGRAS.md` existem e os 9 prompts apontam para `REGRAS.md`: marcada **feito**; genealogia e glossário foram para a T-148, nova.
- T-010: os 6 `INDICE.md` existem; o que falta é tirar um aviso obsoleto e conferir a contagem.
- T-013 indicava um destino que não existe. Nostradamus foi dividido entre `pd/` e `local/`; Le Pelletier sai do estado atual do git; três arquivos de `_analise/` ainda apontam para o caminho velho.
- T-016: há um PDF em `fontes/sinal-e-metodo/pd/` que o `.gitignore` da raiz esconderia em silêncio, e a área não tem `INDICE.md`.

**Achados sem tarefa (novas)**
- T-149: o OpenTimestamps não prova "antes de R\*" com R\* a 60 s. Muda um parâmetro P0.
- T-150: a olhada do dia 6 precisa das chaves que ficam fora da máquina, e nada dizia como. (Resolvida na rodada 5 da auditoria do S3: a F1 não tem olhada.)
- T-151: o teste multilimiar, "de graça" no microfone, só existia para o REG.
- T-152: a Trilha M não tinha ferramenta de diário, sorteio nem script de análise.
- T-153: o Moinho (a ideia em que a IA via API é central, e o teste mais forte do modelo por bit) ficou para a F3 sem que ninguém pesasse antecipá-lo. É só raciocínio, coerente com "pensar antes de construir".
- T-154: `docs/2-experimento/` e `docs/3-aparelho-reg-v1/` (os antigos `docs/4`, `docs/5` e `docs/6`) ainda se apresentam como vigentes.
- T-155: as leituras dos blocos 2 a 4 de Pens §6 não tinham tarefa, e a teoria e a TCI dependem delas.
- Dentro de tarefas existentes: leitor da webcam se o microfone reprovar (T-060); som do sistema mudo durante a coleta (T-075); teste do DAT, que estava na tabela de rivais sem nenhum braço que o testasse (T-099); aviso no `gerar_prova.py` (T-024).

**Dependências corrigidas**
- T-071 não depende mais da chave da API (T-041): o banco sai do `/time-saberes`. A F1 inteira roda sem a chave.
- T-032 não espera mais as 14 decisões do dono para registrar a primeira.
- Entraram dependências que faltavam: T-023 (teste do fork) em T-064, T-069 e T-070; T-025 em T-055; T-054, T-060, T-064 e T-150 em T-072; T-057 e T-062 em T-076; T-148 em T-017 e T-071; T-028 e T-155 em T-104; T-155 em T-102, T-105 e T-133.
- T-095 (Oráculo): recrutar depende da exceção em T-046, de consentimento e LGPD. Antes, o backlog deixava recrutar na F1 com a divulgação suspensa (T-046), uma contradição do próprio PM.

**Conferido e mantido:** ondas 0 e 1 seguem a ordem do PM; não há tarefa duplicada (os pares decisão do dono → execução, como T-045 → T-109 e T-047 → T-016, são intencionais); o REG e o hardware continuam condicionais (onda 3), como pede a diretriz de só construir o que o raciocínio mostrar necessário.
