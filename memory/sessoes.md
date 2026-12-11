# Sessões

> Uma entrada por sessão, com a mais recente no topo: data, o que foi feito e os commits.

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
