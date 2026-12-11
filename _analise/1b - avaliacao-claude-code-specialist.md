# 1b - Avaliação pela ótica do Claude Code (claude-code-specialist)

> Base: `_analise/00 - Mapa do Projeto.md` (seções 4.6, 5 e 6), o estado do disco em 11/dez/2026 (sem `.claude/`, `memory/`, `.gitignore` nem `CLAUDE.md`; `.DS_Store` versionado; remote público) e as decisões de 11/dez já registradas no auto-memory (repo público; PDF do *Margins of Reality* e `email_contacts.md` só locais; push para a branch `reestruturacao`; limpeza de histórico é decisão separada).
> Doc oficial consultada: `~/.claude/docs/claude-code/` na **v2.1.341**. O Claude Code instalado está na **v2.1.345**: o que depende de comportamento recente está marcado como "conferir na 2.1.345".
> Escopo: tudo no **projeto**. Nenhuma alteração global proposta.

---

## 1. Estrutura alvo

```
leideacaoereacaoespiritual/
├── CLAUDE.md                      # instruções do projeto (< 200 linhas)
├── .gitignore
├── LICENSE                        # decisão do dono (CC BY 4.0 docs + MIT código é o comum)
├── requirements.txt
├── .claude/
│   ├── settings.json              # versionado: permissions + hooks
│   ├── settings.local.json        # NÃO versionado (exceções pessoais)
│   ├── rules/                     # regras com `paths:` (carregam só quando o arquivo casa)
│   ├── agents/                    # um .md por frente
│   ├── skills/<nome>/SKILL.md
│   ├── hooks/                     # scripts chamados pelo settings.json
│   └── agent-memory-local/        # memória dos agentes (NÃO versionada, ver risco 4.3)
├── memory/                        # memória do PROJETO (versionada)
│   ├── MEMORY.md  decisoes.md  pendentes.md  sessoes.md
├── _privado/                      # gitignored: contatos, PDFs protegidos, rascunhos pessoais
├── _analise/                      # decisão do dono: versionar ou ignorar
├── docs/ ...                      # como está hoje (reorganização é outra frente)
├── firmware/                      # .ino / platformio.ini (frente 3)
└── data/                          # raw/ ignorado; só agregados com hash publicados
```

### 1.1 `CLAUDE.md` (raiz)

Alvo: menos de 200 linhas (`01-configuracao/memory.md:90`). O que passar disso vai para `.claude/rules/` com `paths:` ou para `memory/`. Conteúdo:

1. **Missão e tese central**, em 3 a 5 linhas: investigar se a intenção de uma consciência altera um sistema físico aleatório; o dono parte da tese de que religião, espiritualidade e ciência se encontram numa **interseção**, e todo trabalho olha pelas três lentes procurando convergência, sem confundir convergência com prova.
2. **Estágio real**, numa linha só, apontando para `memory/pendentes.md` (hardware não montado, sem dados, analisador com bug).
3. **Papel do lead**: o lead é CEO, coordena e delega; trabalho pesado vai para os agentes de `.claude/agents/`. Tabela curta "frente → agente → modelo no spawn" (opus para julgamento, sonnet para redação e extração, haiku para conferência mecânica). Os agentes ficam com `model` omitido ou `inherit` no frontmatter; quem define o modelo é o spawn.
4. **Regras de tom e de evidência** (a parte mais importante para este projeto):
   - Hipótese é hipótese. Proibido "provado", "validado", "fato", "à prova de fraude", "nunca foi desmentido" sem dado do próprio projeto.
   - Rótulos obrigatórios em pesquisa: **documentado / relatado / atribuído / [INTERPRETAÇÃO]**.
   - Todo número citado aponta para a fonte (arquivo e página ou TXT).
   - Resultado nulo é resultado e se publica.
   - Toda afirmação nova da T.R.I. vem com o que a refutaria.
5. **Mapa de pastas** em 10 linhas, com a regra "fonte única": parâmetros do experimento (taxa, trial, custo, comandos) vivem num arquivo só; os outros docs apontam para ele.
6. **O que nunca entra no git**: contatos de terceiros, PDFs protegidos, `.env`, dados brutos, `_privado/`. O repositório é público.
7. **Git**: branch de trabalho `reestruturacao`, commits granulares com mensagem clara, nada direto na `main`, nada destrutivo sem o dono.
8. **Memória**: os dois sistemas (o `memory/` do projeto e o auto-memory) e a regra de sincronizar os dois ao fim de cada etapa.
9. **Como rodar**: `pip install -r requirements.txt`; scripts em `docs/6 - Projeto Tecnico/scripts/`; o caminho tem espaços, então sempre entre aspas.

Não importar `memory/*.md` com `@`: import carrega o arquivo inteiro em toda sessão e não reduz custo de contexto (`01-configuracao/memory.md:90`). O hook de SessionStart (seção 3) injeta só o trecho de `pendentes.md` que importa.

### 1.2 `.claude/settings.json` (versionado)

Repete o padrão do dono (`~/.claude/rules/segredos-e-git.md`), ajustado ao projeto:

```json
{
  "permissions": {
    "deny": [
      "Read(.env)",
      "Read(.env.*)",
      "Read(!.env.example)",
      "Edit(_privado/**)",
      "Edit(docs/7 - Referências Científicas/Artigos/pdfs/**)"
    ],
    "ask": [
      "Bash(git push *)",
      "Bash(git rm *)",
      "Bash(git filter-repo *)"
    ]
  },
  "hooks": { "...": "ver seção 3" }
}
```

Observações conferidas na doc:

- `Read(.env)` casa em qualquer profundidade abaixo do diretório da sessão (`08-seguranca-e-permissoes/permissions.md:439-443`). Também bloqueia `Edit`/`Write` no mesmo caminho e `cat`/`head`/`tail`/`sed`/`tee` no Bash, mas **não** script Python que abre o arquivo por dentro nem `grep -r` (`permissions.md:372-385`). Hoje o projeto não tem `.env`; a regra fica pronta para o dia em que houver chave do OpenTimestamps ou de API.
- `Write(...)` em regra de path não casa; escrever `Edit(...)` (`permissions.md:387-391`).
- `_privado/**` no deny de `Edit` protege os contatos de edição acidental, mas **não** de leitura (a campanha de e-mail precisa ler). Se o dono quiser que nenhum agente leia os contatos, trocar por `Read(_privado/**)`, que bloqueia as duas coisas.
- `permissions.defaultMode: auto` em settings de projeto é ignorado (`01-configuracao/settings-reference.md:1155`); o modo vem do settings global do dono, que não mexemos.
- O `env` do projeto não precisa de `CLAUDE_CODE_SUBAGENT_MODEL`: o global já tem. Não duplicar.
- `.claude/settings.local.json` é para exceções pessoais. Quando o Claude Code cria o arquivo, ele já fica fora do git; se for criado à mão, precisa entrar no `.gitignore` (`01-configuracao/settings.md:29,50`).

### 1.3 `.claude/rules/` (regras com `paths:`)

Carregam só quando o Claude mexe em arquivo que casa (`01-configuracao/memory.md:204-215`). Tiram peso do CLAUDE.md:

| Arquivo | `paths:` | Regra |
|---|---|---|
| `referencias.md` | `docs/7 - Referências Científicas/**` | número só com fonte conferida no TXT/PDF; mapa TXT→MD; rótulo "fonte lida" / "sem fonte" |
| `scripts.md` | `docs/6 - Projeto Tecnico/scripts/**` | toda mudança roda o teste com dado sintético nulo (Z≈0) e com efeito injetado |
| `firmware.md` | `firmware/**` | core ESP32 fixado; nada de ADC/DAC em ISR; número de sequência por amostra |
| `teoria.md` | `docs/1*`, `docs/2*`, `docs/3*` | toda proposição recebe "testável / metafísica / analogia" e critério de refutação |
| `divulgacao.md` | `README.md`, `docs/email_*` | nenhuma promessa de entrega que não exista; posicionamento único |

### 1.4 `.claude/agents/`

Derivados das 14 frentes do mapa, enxugados para não virar 14 agentes. Frontmatter mínimo: `name`, `description`, `tools`, `memory: local`. Sem `model` no arquivo.

| Agente | Frentes | Modelo no spawn | Observação |
|---|---|---|---|
| `cetico-interno` | 10 | opus | QA adversarial de todo documento antes de commit/publicação |
| `estatistico-preregistro` | 2, 4 (desenho) | opus | H0, desfecho primário, poder com efeito PEAR **e** PortREG, critério de fracasso |
| `engenheiro-reg` | 3, 5 | sonnet (opus em decisão de arquitetura) | firmware + eletrônica + controles de artefato |
| `analista-dados-reg` | 4 | sonnet | reescreve `analise_dados.py` com testes |
| `teorico-tri` | 6 | opus | glossário V/F/I/U, ficha de falsificabilidade |
| `pesquisador-intersecao` | 9, 14 + tese | opus | uma lente por pedido (ciência / religião / espiritualidade / pontes-e-céticos), sempre com rótulos de evidência; base em `_analise/pensadores/` |
| `auditor-citacoes` | 8, 11 | sonnet (haiku na conferência mecânica) | confere números contra TXT; consistência entre docs |
| `redator-editor` | 7, 12 | sonnet | versões autorais dos docs 1-3, README e e-mails |

A tese da interseção entra como **instrução do `pesquisador-intersecao` e regra do CLAUDE.md**, e o `cetico-interno` revisa a saída dele. Isso dá ao dono convergência buscada com método, sem que a busca vire confirmação.

Cuidados verificados:
- `tools:` sem `mcp__<nome>` tira todo MCP do agente (memória do especialista). Nenhuma frente precisa de MCP hoje.
- Definição criada ou editada só é relida no turno seguinte; como teammate, spawn com tipo inexistente passa em silêncio e roda genérico. Criar os agentes num turno e spawnar no outro.
- `memory: local` grava em `.claude/agent-memory-local/<agente>/`, fora do git; `memory: project` grava em `.claude/agent-memory/<agente>/` e é feito para ser versionado (`03-agentes-e-subagentes/sub-agents.md:685-699`). Num repo público, `local` é o padrão seguro (risco 4.3).

### 1.5 `.claude/skills/`

| Skill | Tipo | Faz |
|---|---|---|
| `revisao-cetica` | `context: fork`, `agent: cetico-interno` | roda o checklist adversarial num arquivo e devolve achados |
| `validar-analise-reg` | `context: fork` | gera dado sintético nulo e com efeito, roda o analisador, falha se nulo der \|Z\|>3 ou se o efeito não for recuperado |
| `auditar-citacao` | `context: fork` | confere um `.md` de `docs/7` contra o TXT correspondente |
| `ficha-falsificabilidade` | template | para cada afirmação: testável? métrica? resultado que refuta? |
| `leitura-critica-artigo` | template | n, p, efeito, limitações, replicação, críticas |
| `proof-of-intent` | `disable-model-invocation: true` | gera hash com nonce de intenção **e** plano de análise (substitui o uso solto de `gerar_prova.py`) |
| `fechar-sessao` | `disable-model-invocation: true` | atualiza `memory/sessoes.md`, `pendentes.md`, `decisoes.md` e o auto-memory |

A `init-projeto` não existe em `~/.claude/skills/` hoje; a etapa 2 é one-shot e pode ser feita direto pelo lead/teammates, sem virar skill.

### 1.6 `memory/` do projeto

| Arquivo | Conteúdo inicial |
|---|---|
| `MEMORY.md` | índice de até 200 linhas: missão, estágio, links para os outros três e para o mapa |
| `decisoes.md` | datado: as decisões espalhadas nos docs 8 e 9 (1000 Hz, tripolar, RTC/SD, `I = V×U×F`) + as de 10-11/dez (repo público, contatos e PDF só locais, branch `reestruturacao`, histórico não reescrito por ora) |
| `pendentes.md` | próximo passo real no topo (corrigir analisador, pré-registro, compra e montagem); é o que o hook de SessionStart injeta |
| `sessoes.md` | uma entrada por sessão: data, o que foi feito, commits |

O `memory/` vai para o GitHub público. Regra: nada pessoal do dono ali além do que ele aceita publicar (ver 4.3). O auto-memory (`~/.claude/projects/<slug>/memory/`) continua sendo o lugar para o que é pessoal.

### 1.7 `.gitignore`

```gitignore
# macOS / Drive
.DS_Store
Icon?
.~lock.*
# segredos
.env
.env.*
!.env.example
# privado (contatos, PDFs protegidos)
_privado/
docs/email_contacts.md
docs/7 - Referências Científicas/Artigos/pdfs/*Margins*
# Claude Code pessoal
.claude/settings.local.json
.claude/agent-memory-local/
# Python
__pycache__/
*.pyc
.venv/
# dados
data/raw/
*.png
```

O nome exato do PDF do *Margins of Reality* precisa ser conferido antes (`git ls-files`). `.gitignore` não tira do índice o que já está rastreado: é preciso `git rm --cached` nos arquivos (não apaga do disco). `_analise/` fica de fora desta lista até o dono decidir.

---

## 2. O que falta hoje e ordem de correção

Hoje falta tudo da seção 1. Ordem proposta, cada passo um commit na branch `reestruturacao`:

1. **Branch**: `git switch -c reestruturacao`.
2. **Tirar o que não pode estar público do índice**: `.gitignore` + `git rm --cached` em `.DS_Store`, `docs/email_contacts.md` e no PDF do livro, movendo os dois últimos para `_privado/` (registrar a lista antes, como acordado). Vem primeiro porque todo commit seguinte reenvia o estado da árvore.
3. **`.claude/settings.json`** com deny/ask. Vem antes dos agentes para que as proteções já valham quando eles começarem a trabalhar.
4. **`CLAUDE.md`** (seção 1.1).
5. **`memory/`** com os 4 arquivos e sincronização do auto-memory.
6. **`.claude/rules/`** (5 arquivos curtos).
7. **`.claude/agents/`**: primeiro `cetico-interno` e `estatistico-preregistro` (desbloqueiam as frentes 2 e 10); os outros depois. Spawn só no turno seguinte à criação.
8. **`.claude/hooks/` + bloco `hooks` no settings** (seção 3), testando cada um à mão antes de confiar.
9. **`.claude/skills/`**, começando por `validar-analise-reg` e `revisao-cetica`.
10. **`LICENSE`, `requirements.txt`, `firmware/`**: `LICENSE` depende do dono escolher.
11. **Push** para `reestruturacao`; o dono revisa e faz o merge.

Pendentes de decisão do dono, sem bloquear os passos acima: `_analise/` no git ou não; licença; limpeza do histórico (risco 4.1).

---

## 3. Hooks e automações úteis

Todos em `.claude/hooks/*.sh`, chamados com `"${CLAUDE_PROJECT_DIR}/.claude/hooks/x.sh"` entre aspas, porque o caminho do projeto tem espaços e colchetes.

| # | Evento / filtro | Faz | Por quê |
|---|---|---|---|
| H1 | `PreToolUse`, `if: "Bash(git commit *)"` | lê `git diff --cached --name-only`; nega (`permissionDecision: "deny"`) se houver `.env*`, `_privado/`, `email_contacts`, `.pdf` novo ou `.DS_Store` | segunda trava contra vazar dado num repo público |
| H2 | `PreToolUse`, `if: "Bash(git push *)"` | nega push para `main`; libera `reestruturacao` e outras | combina com o acordo "push só na branch, dono faz o merge" |
| H3 | `SessionStart` | devolve `additionalContext` com as primeiras ~40 linhas de `memory/pendentes.md` | toda sessão começa sabendo o próximo passo, sem `@import` do arquivo inteiro |
| H4 | `PostToolUse`, `if: "Edit(docs/**)"` e outro para `Edit(README.md)` | procura "provado", "validado", "fato", "à prova de fraude", "nunca foi desmentido" no arquivo editado; devolve `additionalContext` de aviso, sem bloquear | a regra de tom mais violada nos docs atuais |
| H5 | `PostToolUse`, `if: "Edit(docs/6 - Projeto Tecnico/scripts/**)"` | roda o teste sintético do analisador e devolve o resultado | impede que o bug "Z fabricado" volte (só depois que o teste existir) |
| H6 | `Stop` | se houve commit na sessão e `memory/sessoes.md` não mudou, devolve lembrete; checar `stop_hook_active` para não entrar em loop | sincronização dos dois memorys |

Base na doc: campo `if` e onde ele vale (`05-hooks/hooks.md:441`); `additionalContext` limitado a 10.000 caracteres (`hooks.md:1128`); `additionalContext` em `SessionStart`, `PostToolUse` e `Stop` (`hooks.md:1246,1258,2431-2440`); `stop_hook_active` (`hooks.md:2974`).

Limites:
- O filtro `if` é *best-effort*: se o Claude Code não conseguir dividir o comando Bash, o hook roda de qualquer jeito, e a doc manda usar permissões, não hook, para allow/deny rígido (`hooks.md:453-464`). Por isso H1 e H2 complementam o `ask` de `git push` do settings, não o substituem.
- `if` com `docs/**` casa só a partir do diretório da sessão; agente aberto numa subpasta não pega (`hooks.md:449`).
- Erro de hook é silencioso na prática: testar cada script à mão (`echo '{json}' | ./h1.sh`) e depois com uma ação real.
- `PreCompact` não aceita `additionalContext`; não usar para injetar contexto.
- Conferir na 2.1.345 se algo mudou em hooks desde a 2.1.341.

---

## 4. Riscos

### 4.1 Contatos e PDFs já estão no histórico público
Tirar do índice (passo 2) só para de publicar **daqui para frente**. Os arquivos continuam em todos os commits antigos, em clones e forks, e podem estar em cache e índices. Apagar de verdade exige reescrever o histórico (`git filter-repo`) **e** forçar o push na `main`. Duas barreiras:
- é operação destrutiva e já foi registrada como decisão separada do dono;
- o settings global do dono bloqueia `git push --force` em `main` no auto mode, sem exceção por aprovação. Se o dono decidir limpar, ele executa (`! comando`) ou altera o próprio settings. Nenhum agente deve tentar contornar.
Complemento possível: pedido de remoção de dado sensível ao suporte do GitHub, para cache e referências.

### 4.2 Tudo em `.claude/` e `memory/` vira público
Agentes, skills, rules, settings, hooks e `memory/` vão para o GitHub. Isso combina com a promessa de transparência, mas:
- nenhum caminho absoluto da máquina, e-mail ou nome de terceiro dentro desses arquivos;
- `sessoes.md` e `decisoes.md` não devem trazer o lado pessoal da missão ("missão de vida", família, finanças): isso vai para o auto-memory;
- os scripts de hook ficam legíveis por qualquer um (o que não é problema, desde que não carreguem segredo).

### 4.3 Memória dos agentes
`memory: project` grava em `.claude/agent-memory/`, pasta feita para ir ao git (`sub-agents.md:686,699`). Num repo público, anotações de trabalho dos agentes (hipóteses descartadas, comentários sobre pesquisadores contatados) ficariam expostas. Recomendo `memory: local` em todos os agentes e `.claude/agent-memory-local/` no `.gitignore`. O que for conhecimento do projeto vai para `memory/` por decisão consciente.

### 4.4 Direitos autorais além do *Margins of Reality*
A decisão cobriu o livro. Os outros 9 PDFs e os 10 TXTs (texto integral copiado) seguem públicos. Vale o `auditor-citacoes` listar quais são acesso aberto e quais não são, para o dono decidir com a lista na mão.

### 4.5 Projeto dentro do Google Drive
`.git` sincronizado pelo Drive pode corromper (arquivo de lock, conflito de versão) e o `.DS_Store` reaparece. O `.gitignore` resolve o segundo; o primeiro pede commits e pushes frequentes e evitar dois computadores mexendo ao mesmo tempo. Mover o repo para fora do Drive é decisão do dono.

### 4.6 Caminho com espaços, acentos e colchetes
Afeta hooks, regras de permissão e `paths:`. Sempre aspas nos scripts. Regra de permissão com espaço no caminho deve ser testada (tentar um `Edit` no PDF e ver a negação) antes de confiar.

### 4.7 Defasagem da doc
Toda referência acima é da doc v2.1.341. A versão instalada é a 2.1.345. Antes da etapa 2, vale rodar `/update-docs-claude-code` e reconferir hooks e permissões.

### 4.8 Risco de método amplificado por agentes
Com 8 agentes produzindo texto, a tendência é multiplicar o volume e as afirmações infladas que o mapa já apontou. As travas são o `cetico-interno` obrigatório antes de commit em `docs/` e `README.md`, o H4 e a regra de rótulos no CLAUDE.md. O dono revisa pouco volume, então o que chega a ele precisa já ter passado pelo cético.
