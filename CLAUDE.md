# Lei de Ação e Reação Espiritual / T.R.I.

Instruções do projeto para o Claude Code. Responda sempre em português do Brasil.

## Missão

Investigar com instrumentos de hoje uma pergunta antiga: **a intenção de uma consciência, encarnada ou não, consegue alterar de forma mensurável um sistema físico aleatório?**

- **Teoria:** a T.R.I. (Teoria da Ressonância Intencional), que nasceu da "Lei de Ação e Reação Espiritual", uma analogia com as leis de Newton em que a Vontade faz para o espírito o papel da Força.
- **Experimento:** um REG caseiro (gerador de eventos aleatórios) inspirado no laboratório PEAR de Princeton. Ruído de avalanche de um BC547 lido por um ESP32 a 1000 Hz, trials de 200 bits, protocolo tripolar HI/LO/BL, compromisso criptográfico da intenção.
- **Diferencial:** perguntar se consciências **não encarnadas** também afetam o REG.

## Tese central

Religião, espiritualidade e ciência têm uma **interseção**, e é nela que se busca a verdade. Todo trabalho olha pelas três frentes e pelos seus maiores pensadores (`_analise/pensadores/`) e procura onde elas convergem. Convergência é pista a investigar, não prova.

## Foco: construir e descobrir como fazer funcionar

O objetivo é fazer o aparelho e o experimento funcionarem e descobrir o que dá resultado. **Controles, calibração, pré-registro e testes com dado sintético são ferramentas de engenharia**: mostram se o que se mede é o fenômeno ou um defeito do aparelho (por exemplo, o limiar fixo em 2048 fabrica sinal falso). Não são uma defesa contra céticos. O projeto relata todo resultado com honestidade, inclusive o nulo, porque é assim que se itera.

## Como o trabalho é feito

- **O lead é o CEO.** Ele decide, quebra o trabalho, escreve os briefs, consolida e reporta ao dono. Não executa: leitura, análise, escrita de docs, correções e git vão para agentes, teammates ou workflows.
- Agente spawnado leva `model` explícito na chamada. Use opus para julgamento, síntese e revisão adversarial; sonnet para redação e extração; haiku para conferência mecânica. Os arquivos de agente não fixam modelo.
- O dono revisa pouco volume e confia no lead. O que chega a ele já vem conferido.

### Agentes do projeto

*A preencher na etapa 3, depois do backlog.* A tabela terá frente → agente (`.claude/agents/`) → modelo no spawn. As frentes candidatas estão em `_analise/00 - Mapa do Projeto.md`, seção 6.

## Regras de evidência

1. **Hipótese é hipótese.** Não use "provado", "validado", "fato", "à prova de fraude" nem "nunca foi desmentido" sem dado do próprio projeto que sustente a frase.
2. **Todo número tem fonte:** arquivo e página, ou o TXT de origem. O número que não tiver fonte leva a marca "sem fonte".
3. **Pesquisa histórica e religiosa leva rótulo:** documentado, relatado (por terceiros) ou apenas atribuído. Toda ligação com o projeto é marcada como **[INTERPRETAÇÃO]**.
4. **Toda afirmação nova da T.R.I. diz se é testável, metafísica ou analogia.** Se for testável, diz também que resultado a refutaria.
5. **Critério de sucesso e de fracasso são fixados antes da coleta.** "Nada aconteceu porque a contraparte não quis" não serve para explicar um nulo depois do fato.
6. **Resultado nulo é resultado** e se publica.
7. **Fonte única:** cada parâmetro do experimento (taxa, trial, custo, comandos) vive num lugar só, e os outros documentos apontam para ele. Hoje os documentos divergem: ver `_analise/00 - Mapa do Projeto.md`, seção 4.5.

## Estágio atual

Pesquisa e documentação avançadas; a execução física ainda não começou. O próximo passo real e as decisões pendentes estão em `memory/pendentes.md`, que é injetado no início de cada sessão.

## Mapa de pastas

| Pasta | Conteúdo |
|---|---|
| `docs/1` a `docs/3` | Teoria (T.R.I.); boa parte é transcrição de conversa com IA |
| `docs/4`, `docs/5` | Protocolo experimental e equipamento |
| `docs/6 - Projeto Tecnico/` | Hardware, firmware (ainda dentro de `.md`), manual, compras, `scripts/` em Python |
| `docs/7 - Referências Científicas/` | Resumos dos artigos do PEAR. PDFs e TXTs ficam **só no disco** |
| `docs/8`, `docs/9` | Análise cruzada T.R.I. x PEAR e revisão estratégica |
| `_analise/` | Mapa do projeto, avaliações, pesquisas, pensadores, registro de movimentações |
| `memory/` | Memória do projeto: `MEMORY.md`, `decisoes.md`, `pendentes.md`, `sessoes.md` |
| `.claude/` | `settings.json` (permissões e hooks), `hooks/`, depois `agents/` e `skills/` |

Os caminhos têm espaços e acentos: use sempre aspas em comandos.

## O que nunca vai para o git

O repositório no GitHub é **público**.

- Contatos de terceiros (`docs/email_contacts.md`) e qualquer dado pessoal
- PDFs e textos integrais de obras protegidas (`docs/7/.../pdfs/`, `docs/7/.../txts/`)
- `.env` e qualquer segredo; `_privado/`
- Dados brutos de coleta (`data/raw/`)
- `.DS_Store` e arquivos de sistema

A regra está no `.gitignore`. O hook H1 barra o commit e `git add -f` desses arquivos. Antes de tirar ou mover arquivo do git, registre a lista e o motivo em `_analise/movimentacoes.md`.

## Git

- Trabalhe na branch `reestruturacao` ou em outra branch de trabalho. **Nunca na `main`.** O hook H2 barra push para a `main`, e o dono faz o merge pelo GitHub.
- Commits granulares, um assunto por commit, mensagem clara em português.
- Nada destrutivo (reescrever histórico, `reset --hard`, push forçado) sem pedido explícito do dono.

## Memória

Há dois sistemas, e os dois precisam andar juntos:

1. **`memory/` do projeto** (versionado e público): as decisões vão para `decisoes.md`, o próximo passo para `pendentes.md` e o histórico para `sessoes.md`. Nada pessoal.
2. **Auto-memory do Claude Code** (pessoal, fora do git): recebe os feedbacks do dono e as decisões, que precisam ser espelhadas lá.

Ao fim de cada etapa, de cada push ou quando o próximo passo mudar, atualize os dois.

## Comandos

```bash
# análise (Python 3; requirements.txt ainda a criar)
python3 "docs/6 - Projeto Tecnico/scripts/validar_aleatoriedade.py" <arquivo.csv> [n_bits]
python3 "docs/6 - Projeto Tecnico/scripts/gerar_prova.py"   # interativo: pede os dados pelo terminal
```

O `analise_dados.py` tem um bug que fabrica Z significativo com dado aleatório. Não use o resultado dele até a correção (ver `memory/pendentes.md`).
