---
name: atualizar-memoria
description: Sincroniza as duas memórias do projeto no fim de uma etapa, depois de uma decisão, quando o próximo passo muda ou antes de /compact. A memória do projeto (memory/decisoes.md, pendentes.md, sessoes.md e MEMORY.md, versionada e pública) e o auto-memory do Claude Code (project_*.md e feedback_*.md, pessoal). Roda na própria sessão porque precisa do histórico da conversa. Não faz commit.
argument-hint: "[resumo opcional do que mudou]"
---

Sincronize as duas memórias com o que aconteceu nesta sessão. Trabalhe só com o que está no histórico da conversa e nos argumentos. Não invente decisão que não foi tomada.

Resumo passado nos argumentos (pode estar vazio): `$ARGUMENTS`

## 1. Levante o que mudou

Liste, para você mesmo:
- **decisões** do dono, ou do lead com delegação do dono, com a data;
- **mudança de próximo passo** ou de prioridade;
- **o que foi feito**: arquivos criados ou alterados e commits;
- **feedback** do dono sobre como trabalhar.

Se a lista ficar vazia, diga "nada a registrar" e pare.

## 2. Memória do projeto (`memory/`, versionada)

**O repositório é público.** Aqui não entra dado pessoal: nem nome, nem e-mail, nem frase pessoal do dono, nem caminho absoluto da máquina. O que for pessoal vai só para o auto-memory (passo 3).

| Arquivo | O que fazer |
|---|---|
| `memory/decisoes.md` | Uma entrada por decisão: data absoluta (ex.: 11/dez/2026), a decisão, quem decidiu e o porquê em uma linha. Não reescreva entradas antigas; decisão revista ganha entrada nova que aponta para a anterior. |
| `memory/pendentes.md` | Fila curta do próximo passo real. Tire o que foi feito e ponha no topo o que passou a ser o próximo. Se o item vier do backlog, use o número dele (T-xxx). |
| `memory/sessoes.md` | Entrada nova **no topo**: data, o que foi feito, commits e testes com o resultado. |
| `memory/MEMORY.md` | Só se mudou a estrutura (arquivo novo, pasta nova). É um índice, não um diário. |

Leia cada arquivo antes de editar e edite só o trecho necessário.

## 3. Auto-memory (pessoal, não versionado)

É o diretório de memória automática deste projeto: o caminho aparece nas instruções de memória da sessão, em `~/.claude/projects/<slug-do-projeto>/memory/`.
- Atualize o `project_*.md` que descreve a fase ativa: decisão nova, próximo passo, data.
- Feedback novo do dono sobre como trabalhar vira um `feedback_*.md`, com **Why** e **How to apply**, e uma linha no `MEMORY.md` desse diretório.
- Antes de criar um arquivo, procure um que já cubra o assunto e atualize esse.

## 4. Confira

- A data de cada entrada nova é absoluta, não "hoje" nem "ontem".
- O `project_*.md` do auto-memory tem data igual ou posterior à última entrada de `decisoes.md`. Se não tiver, falta sincronizar.
- Nenhum dado pessoal entrou em `memory/`. O hook H1 barra arquivo privado no commit, mas não lê o conteúdo: isso é com você.

## 5. Reporte

Em até 5 linhas: quais arquivos mudaram e o que entrou em cada um. Não faça `git add` nem `commit`. O commit é decisão da sessão principal.
