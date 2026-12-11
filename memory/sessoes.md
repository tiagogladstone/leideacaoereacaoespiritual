# Sessões

> Uma entrada por sessão, com a mais recente no topo: data, o que foi feito e os commits.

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
