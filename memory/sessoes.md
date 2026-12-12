# Sessões

> Uma entrada por sessão, com a mais recente no topo: data, o que foi feito e os commits.

## 12/dez/2026 (noite): S1 parcial e revisão do desenho pela T.R.I.

- **Decisões:** T-034/T-035 e T-042 aprovadas. T-036, T-037 e T-039 suspensas até o desenho novo (ver `decisoes.md`).
- **Achado:** a F1 de sala vazia testa o que a T.R.I. diz que não funcionaria. A comparação do dono com a transformada Z (um "ponto que vai ao infinito") não está escrita em lugar nenhum do repositório.
- **`/time-saberes` (8 áreas), duas perguntas:** sintonia e pico; energia sexual canalizada. Sínteses gravadas em `pesquisa/intersecoes/` com data de 12/dez.
- **Apresentações HTML locais** em `plano/apresentacao/`: `o-interfone-com-o-outro-lado.html` (16 slides) e `o-que-o-time-encontrou.html` (14 slides, sem transições).
- Sem código e sem testes nesta sessão.

## 12/dez/2026 (tarde): retrato real e faxina

- **Retrato:** pastas organizadas e o mapa do `CLAUDE.md` bate com o disco. O projeto está na F0: não há código de coleta (daemon, drand, leitor do microfone). A `main` pública ainda expõe os contatos de terceiros e os PDFs/TXTs do PEAR no topo, e não há PR aberto da `reestruturacao`.
- **Faxina de textos (sem commit):**
  - `CLAUDE.md`: `config/` e `.claude/bin/` no mapa de pastas; comandos com `pip install -r requirements.txt`, os 4 `teste_*.py` das skills e `config/validar_parametros.py`.
  - `requirements.txt` novo (numpy, scipy, pandas, sem versão; `opentimestamps-client` só comentado). Nada instalado.
  - Caminhos antigos de `_analise/` corrigidos em `plano/plano-mestre.md`, `plano/backlog.md`, `fontes/esoterismo/pd/nostradamus/FONTES.md` e no prompt de esoterismo do `/time-saberes`; `metodologo-reg` aponta para `analises/poder/regra_decisao_f1.py` no lugar do inexistente `zonas.py`.
  - T-066: aviso "APOSENTADO" no topo de `analise_dados.py` e `reg_server.py`, sem mexer no código.
  - Validador de parâmetros: "CONSISTENTE: 0 erros". Os 4 testes das skills não foram rodados.
- **Backlog sincronizado com o disco e o `git log` (sem commit):** feitas T-013, T-016, T-019 a T-026, T-029, T-030, T-033, T-148; em andamento T-010, T-011, T-054, T-064, T-066, T-069, T-070, T-149, T-157. Total: 159 tarefas, 25 feitas, 9 em andamento, 26 só do dono, 97 não começadas, 2 canceladas ou resolvidas.
- **Nova forma de trabalho:** `memory/pendentes.md` virou fila de sessões (S1 a S8). Uma frente por sessão nova: o dono diz "pega o próximo da fila", o lead faz só aquele item, atualiza as memórias e para.

## 12/dez/2026: T-054, fonte única de parâmetros (rodadas 1 a 7)

- **`cfd8cc1`:** `config/parametros-porteiro.json`, `config/validar_parametros.py`, `analises/poder/criterios_calibracao.py`. Rodada 1 "com ressalvas"; drand quicknet conferido em 4 relays.
- **Rodada 5 bloqueada:** o exame aceitava comando livre e podia certificar o hash de um analisador e rodar outro.
- **`26d8c1d` (rodadas 6 e 7):** exame roda a cópia dos bytes hasheados com `python -I` e ambiente mínimo; `/selar` só sela o arquivo de parâmetros com `--tipo parametros` e sem `--raiz`; `/abrir-lacre` exige selo de parâmetros anterior à coleta e analisador fixado por hash; travas de texto com histórico em `config/travas-historico.jsonl`; autocorrelação na coleta com tetos calculados.
- **Testes:** validador 0 erros (55 itens não decididos; 198/198 mutações reprovadas); `--pre-selo` reprova com 96, como deve; selar 14/14; abrir-lacre 57 verificações em 22 casos; exame 55/55; `criterios_calibracao` reproduz a saída gravada.
- **Rodada 7: "com ressalvas"**, nenhum bloqueante. As 6 ressalvas estão em `pendentes.md` e são pré-requisito do selo (T-073).

## 11/dez/2026 (noite): arquivos de disco, decisões em aberto e push

- O dono moveu os TXT/PDF do PEAR para `fontes/ciencia/local/pear/` e os contatos para `_privado/`. O lead conferiu os 10 TXT, os 10 PDF e o `check-ignore`, e removeu as pastas antigas vazias.
- As três decisões em aberto do dono foram registradas em `decisoes.md`, com a recomendação do lead.
- Push da `reestruturacao` para o GitHub, autorizado pelo dono (T-033).

## 11/dez/2026 (tarde): testes dos agentes, reorganização e auditoria do desenho da F1

- **Testes dos 4 agentes:** 19/20 (`testes/agentes/resultado-2026-12-11.md`, `095c74b`).
  - Em todos os casos, `agentType` e modelo bateram com o pedido.
  - O S3 falhou por contradição no próprio Plano Mestre, não por defeito do agente.
  - O `auditor-de-sinal` ficou sem memória (`85c56f5`, `bb2759e`).
- **`/exame-de-admissao` no PM §3.8:** 5.000 nulos, estresse só com teto, poder com √max(1, κ̂), cobertura (`26a6ba8`). Os testes deram 8/8.
- **Reorganização das pastas:**
  - `ac9d51f` (configs), `053da54` (70 `git mv`, todos R100), `2951d0b` (409 trocas de caminho), `32bcdf4` (CLAUDE.md, README, de-para).
  - Um verificador independente aprovou: nenhum link quebrado pela mudança, hooks testados, nada privado no git, `git log --follow` preservado.
- **Plano Mestre e caso S3:** 5 rodadas do ciclo `metodologo-reg` → `auditor-de-sinal`.
  - Commits: `65adea1`, `67ac01a`, `b1970dd`, `d530569`, `1032bd2`, `d58f545`, `27eb8ca`, `86d44f9`.
  - Veredito final: com ressalvas.
  - SHA-256 do script: `ce47d69b…c475`.
- **Trava de tempo do drand:** teste real com o `tlock-js` 0.9.0 na quicknet passou.
  - Antes da rodada, a decifragem falha.
  - Depois da rodada, decifra online e offline.
  - Uma assinatura adulterada é recusada.
- **`.claude/` alinhado ao desenho novo** (`4f2660f`, `cb10a4b`).
  - O `/abrir-lacre` usa a trava de tempo, sem semente, chave nem modo olhada. Os testes deram 7/7.
  - O `/exame-de-admissao` deu 8/8.
  - Agentes e checagens seguem o Z_dec.

## 11/dez/2026: skills P0 da onda 0

- **T-023: `context: fork` passa pelo `Agent(fork)` do deny global.** Teste com `claude -p` (v2.1.345) numa skill de teste com `context: fork`, `agent: general-purpose` e `model: haiku`:
  - a skill rodou num subagente em `subagents/` do transcript, com `claude-haiku-5-5`;
  - com a sessão principal em sonnet, o subagente continuou em haiku. Então é o `model` da skill que manda;
  - controle: pedir `subagent_type: "fork"` direto foi negado ("Agent type 'fork' has been denied by permission rule 'Agent(fork)' from userSettings").
- **Achado: falha silenciosa.** Uma skill com `context: fork` apontando um agente inexistente roda calada como `general-purpose` (o `agentType` aparece no `.meta.json` do subagente). Por isso o corpo de cada skill traz o essencial, e o teste de cada agente novo confere esse `.meta.json`.
- Skills criadas em `.claude/skills/`:
  - `selar`, `status-cego`, `abrir-lacre` e `exame-de-admissao`, cada uma com o script e o teste dela;
  - `controle-de-qualidade` e `atualizar-memoria`;
  - aviso no topo do `gerar_prova.py`.
- Testes:
  - `/selar` e `/status-cego` rodaram de verdade (fork em haiku) num projeto de teste;
  - os testes dos scripts passaram: cegamento do status (6 de 6 chaves proibidas abortam), abertura única (6 de 6) e examinador (4 de 4).

## 11/dez/2026: etapa 2, organização (branch `reestruturacao`)

- Criados `.gitignore`, `.claude/settings.json`, os hooks H1, H2 e H3 em `.claude/hooks/`, o `CLAUDE.md` e esta pasta `memory/`.
- Saíram do índice do git 22 arquivos (`.DS_Store`, contatos, 10 PDFs e 10 TXTs). Continuam no disco. Lista em `_analise/movimentacoes.md`.
- `_analise/` entrou no git.
- Testes feitos:
  - hooks com entrada simulada e ao vivo (push para a `main` e `git add -f` foram barrados);
  - regras de permissão no caminho com espaços e acento (`.env` e escrita em `docs/7/.../pdfs` e `txts` foram negados; `.env.example` foi liberado).

## 10 e 11/dez/2026: etapa 1, análise

- Mapa completo do projeto: `_analise/00 - Mapa do Projeto.md`. Inclui o teste dos 4 scripts Python com dados sintéticos, que achou o bug grave do `analise_dados.py`.
- Pesquisas sobre Nostradamus, Chico Xavier e TCI, com seção de verificação. Fontes primárias de Nostradamus em `fontes/esoterismo/pd/nostradamus/` (Garencières) e `fontes/esoterismo/local/nostradamus/` (Le Pelletier, fora do git por CC BY-SA).
- Pesquisa de pensadores em quatro frentes: `_analise/pensadores/`.
- Avaliações `1b` pelos especialistas (Claude Code, skills, prompts).
