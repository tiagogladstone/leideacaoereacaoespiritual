# Lei de Ação e Reação Espiritual / T.R.I.

Instruções do projeto para o Claude Code. Responda sempre em português do Brasil.

## Missão

Investigar com instrumentos de hoje uma pergunta antiga: **a intenção de uma consciência, encarnada ou não, consegue alterar de forma mensurável um sistema físico aleatório?**

- **Teoria:** a T.R.I. (Teoria da Ressonância Intencional), que nasceu da "Lei de Ação e Reação Espiritual", uma analogia com as leis de Newton em que a Vontade faz para o espírito o papel da Força.
- **Experimento:** um REG caseiro (gerador de eventos aleatórios) inspirado no laboratório PEAR de Princeton. Ruído de avalanche de um BC547 lido por um ESP32 a 1000 Hz, trials de 200 bits, protocolo tripolar HI/LO/BL, compromisso criptográfico da intenção.
- **Diferencial:** perguntar se consciências **não encarnadas** também afetam o REG.

## Tese central

Religião, espiritualidade e ciência têm uma **interseção**, e é nela que se busca a verdade. Todo trabalho olha pelas três frentes e pelos seus maiores pensadores (`pesquisa/pensadores/`) e procura onde elas convergem. Convergência é pista a investigar, não prova.

## Foco: construir e descobrir como fazer funcionar

O objetivo é fazer o aparelho e o experimento funcionarem e descobrir o que dá resultado. **Controles, calibração, pré-registro e testes com dado sintético são ferramentas de engenharia**: mostram se o que se mede é o fenômeno ou um defeito do aparelho (por exemplo, o limiar fixo em 2048 fabrica sinal falso). Não são uma defesa contra céticos. O projeto relata todo resultado com honestidade, inclusive o nulo, porque é assim que se itera.

## Como o trabalho é feito

- **O lead é o CEO.** Ele decide, quebra o trabalho, escreve os briefs, consolida e reporta ao dono. Não executa: leitura, análise, escrita de docs, correções e git vão para agentes, teammates ou workflows.
- Agente spawnado leva `model` explícito na chamada. Use opus para julgamento, síntese e revisão adversarial; sonnet para redação e extração; haiku para conferência mecânica. Os arquivos de agente não fixam modelo.
- A revisão humana é enxuta: o que chega ao dono já vem conferido.

### Agentes do projeto

Primeira onda (11/dez/2026). O modelo vai **na chamada** do spawn; os arquivos de `.claude/agents/` não fixam modelo e usam `memory: local`, exceto o `auditor-de-sinal`, que só lê e não tem memória.

| Frente | Quem | Modelo no spawn | Faz |
|---|---|---|---|
| Método | `metodologo-reg` | opus | Dono da fonte única de parâmetros (`config/parametros-porteiro.json`), modelos rivais, árvore de decisão, pré-registro |
| Revisão | `auditor-de-sinal` | opus | Parecer de engenharia: "como isto daria positivo sem sinal real?". Só lê; não tem Write/Edit |
| Pipeline | `engenheiro-pipeline` | sonnet | Daemon do ciclo, cliente drand, leitor do microfone, health tests, injetor cego, selo |
| Análise | `analista-reg` | sonnet | Analisador novo, exame de admissão, abertura do lacre |
| Saberes | `/time-saberes` (curador da tese + 8 áreas) | opus | Estuda uma pergunta pelas fontes de religião, espiritualidade e ciência em `fontes/<área>/`, citando obra e localizador. Só o dono invoca |

Skills P0 (`.claude/skills/`):

| Skill | Como roda | Faz |
|---|---|---|
| `/selar` | fork, haiku | SHA-256, compromisso com nonce (fora do repo, em `~/.selos-nonce/`), log encadeado e OpenTimestamps. Substitui o `gerar_prova.py` |
| `/status-cego` | fork, haiku | Saúde da coleta (ciclos, selos, assinaturas, lacunas). **Nunca mostra o Z** |
| `/exame-de-admissao` | fork, `analista-reg`, sonnet | Experimentos nulos simulados e injeção cega; reprova analisador que fabrica significância |
| `/abrir-lacre` | fork, `analista-reg`, sonnet | Abertura única dos dados. Só o dono dispara |
| `/controle-de-qualidade` | fork, `auditor-de-sinal`, opus | Parecer de engenharia sobre documento, protocolo, script ou resultado antes de selar ou publicar |
| `/atualizar-memoria` | na sessão | Sincroniza `memory/` do projeto e o auto-memory |

**`analise_dados.py` está aposentado: fabrica significância (bug `df_cond.index // TRIAL_SIZE`). Não usar** (T-066). O substituto é o analisador novo (T-063), aprovado pelo `/exame-de-admissao`.

## Regras de evidência

1. **Hipótese é hipótese.** Não use "provado", "validado", "fato", "à prova de fraude" nem "nunca foi desmentido" sem dado do próprio projeto que sustente a frase.
2. **Todo número tem fonte:** arquivo e página, ou o TXT de origem. O número que não tiver fonte leva a marca "sem fonte".
3. **Pesquisa histórica e religiosa leva rótulo:** documentado, relatado (por terceiros) ou apenas atribuído. Toda ligação com o projeto é marcada como **[INTERPRETAÇÃO]**.
4. **Toda afirmação nova da T.R.I. diz se é testável, metafísica ou analogia.** Se for testável, diz também que resultado a refutaria.
5. **Critério de sucesso e de fracasso são fixados antes da coleta.** "Nada aconteceu porque a contraparte não quis" não serve para explicar um nulo depois do fato.
6. **Resultado nulo é resultado** e se publica.
7. **Fonte única:** cada parâmetro do experimento (taxa, trial, custo, comandos) vive num lugar só, e os outros documentos apontam para ele. Hoje os documentos divergem: ver `historico/diagnostico-2026-12/00 - Mapa do Projeto.md`, seção 4.5.

## Estágio atual

Pesquisa e documentação avançadas; a execução física ainda não começou. O próximo passo real e as decisões pendentes estão em `memory/pendentes.md`, que é injetado no início de cada sessão.

## Mapa de pastas

| Pasta | Conteúdo |
|---|---|
| `docs/` | O caminho do leitor, em ordem: `1-teoria/` (a Lei de Ação e Reação Espiritual, a revisão dela e a T.R.I.; boa parte é transcrição de conversa com IA), `2-experimento/` (protocolo do REG v1, anterior ao Plano Mestre), `3-aparelho-reg-v1/` (hardware, firmware ainda dentro de `.md`, manual, compras, `scripts/reg_server.py`) e `4-referencias/` (resumos do PEAR; os PDFs e TXTs ficam **só no disco**, em `fontes/ciencia/local/pear/`) |
| `plano/` | O que está vivo: `plano-mestre.md`, `backlog.md`, `divulgacao/` e, quando existir, `pareceres/` (o `/controle-de-qualidade`) |
| `pesquisa/` | O que se estudou a partir das fontes: `pensadores/`, `intersecoes/` (o `/time-saberes` grava aqui), `ideias-ia/` e as pesquisas históricas `pesquisa-*.md` |
| `fontes/` | Acervo por área: `INDICE.md`, `fichas/`, `pd/` (domínio público) e `local/` (só no disco) |
| `config/` | Fonte única de parâmetros do Porteiro: `parametros-porteiro.json`, o validador `validar_parametros.py` e `travas-historico.jsonl` |
| `analises/` | Código de análise: `poder/`, `validar_aleatoriedade.py` e, quando existir, `analisador/` (T-063) |
| `testes/` | Testes reexecutáveis: `agentes/` (casos, insumos e o resultado de cada rodada) |
| `historico/` | Registro que não se reescreve: `documentos-originais/` (docs 1, 8 e 9, de jan/2026), `diagnostico-2026-12/` (Mapa, avaliações 1b, desenho 1c) e `codigo-aposentado/` (`analise_dados.py`, `gerar_prova.py`) |
| `memory/` | Memória do projeto: `MEMORY.md`, `decisoes.md`, `pendentes.md`, `sessoes.md`, `movimentacoes.md` |
| `.claude/` | `settings.json` (permissões e hooks), `hooks/`, `bin/` (`gh-projeto`, o `gh` amarrado ao token do repositório), `agents/` e `skills/` |

Pastas futuras, já citadas por agentes e skills: `porteiro/` (daemon), `dados/` (`brutos/` fora do git), `selos/`, `resultados/`.

Os caminhos têm espaços e acentos: use sempre aspas em comandos.

## O que nunca vai para o git

O repositório no GitHub é **público**.

- Contatos de terceiros (`_privado/email_contacts.md`) e qualquer dado pessoal
- PDFs e textos integrais de obras protegidas (`fontes/<área>/local/`, inclusive os do PEAR em `fontes/ciencia/local/pear/`)
- `.env` e qualquer segredo; `_privado/`
- Dados brutos de coleta (`dados/brutos/`)
- `.DS_Store` e arquivos de sistema

A regra está no `.gitignore`. O hook H1 barra o commit e `git add -f` desses arquivos. Antes de tirar ou mover arquivo do git, registre a lista e o motivo em `memory/movimentacoes.md`.

## Git

- Trabalhe na branch `reestruturacao` ou em outra branch de trabalho. **Nunca na `main`.** O hook H2 barra push para a `main`, e o dono faz o merge pelo GitHub.
- **Credencial:** o push usa um token fine-grained restrito a este repositório. O valor fica em `GH_TOKEN_REPO` no `.env`, que só o dono edita, e o git o lê por um credential helper local. Para o `gh`, use `.claude/bin/gh-projeto` no lugar do `gh` (ex.: `.claude/bin/gh-projeto pr create ...`). Nunca rode `gh auth token`, `git credential fill`, `env` ou `printenv`.
- Commits granulares, um assunto por commit, mensagem clara em português.
- Nada destrutivo (reescrever histórico, `reset --hard`, push forçado) sem pedido explícito do dono.

## Memória

Há dois sistemas, e os dois precisam andar juntos:

1. **`memory/` do projeto** (versionado e público): as decisões vão para `decisoes.md`, o próximo passo para `pendentes.md` e o histórico para `sessoes.md`. Nada pessoal.
2. **Auto-memory do Claude Code** (pessoal, fora do git): recebe os feedbacks do dono e as decisões, que precisam ser espelhadas lá.

Ao fim de cada etapa, de cada push ou quando o próximo passo mudar, atualize os dois.

## Comandos

```bash
# dependências (Python 3): pip install -r requirements.txt

# análise
python3 analises/validar_aleatoriedade.py <arquivo.csv> [n_bits]
```

Para selar arquivos, use `/selar` (o `gerar_prova.py` ficou só como registro histórico). O `analise_dados.py` está aposentado (ver "Agentes do projeto").

As dependências de fora da biblioteca padrão estão em `requirements.txt` (`pip install -r requirements.txt`).

Testes (cada um roda sozinho, da raiz): `python3 .claude/skills/selar/teste_selar.py`, `python3 .claude/skills/status-cego/teste_status_cego.py`, `python3 .claude/skills/exame-de-admissao/teste_exame.py`, `python3 .claude/skills/abrir-lacre/teste_abrir_lacre.py`; o validador dos parâmetros é `python3 config/validar_parametros.py`.
