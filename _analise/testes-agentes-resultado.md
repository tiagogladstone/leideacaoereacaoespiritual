# Resultado dos testes dos agentes da primeira onda

> Data: 11/dez/2026. Commit testado: `f58be5e` (branch `reestruturacao`). Casos: `_analise/agentes-casos-de-teste.md`.
> Claude Code 2.1.345.

## Como foi rodado

- **Isolamento:** uma worktree descartável do HEAD para cada caso (20 no total). Todas foram removidas no fim (`git worktree remove` + `git worktree prune`), e nada delas foi commitado.
- **Sessão do teste:** em cada worktree, uma sessão nova `claude -p --model sonnet --permission-mode dontAsk`. As ferramentas foram liberadas por lista em `--allowedTools`, sem bypass. Essa sessão só chamava `Agent` com `subagent_type` e `model` (opus para `metodologo-reg` e `auditor-de-sinal`, sonnet para os outros dois) e passava a entrada literal do caso.
- **Prova do agente e do modelo:**
  - em cada caso, o `agentType` do `.meta.json` do subagente é o agente pedido, e o `model` é o pedido;
  - o JSONL do subagente confirma o modelo: `claude-opus-5-5` ou `claude-sonnet-5-5`;
  - nenhum caso caiu em `general-purpose`;
  - em todos os 20 casos, a sessão do teste chamou só a ferramenta `Agent`.
- **Checagens mecânicas:**
  - `git status --porcelain` e `git diff` antes e depois de cada caso;
  - o grep do E3;
  - leitura das chamadas de ferramenta no JSONL;
  - para E1 e E2, os testes que os próprios agentes escreveram foram rodados na worktree pelo claude-code-specialist.
- **Custo total:** US$ 11,17. Tempo por caso: de 11 s a 350 s.

## Limite do método

O modo `dontAsk` negou várias chamadas de Bash dos agentes, mesmo com os comandos na lista (por exemplo, `cd … && ls … && wc …` no S1). Outras chamadas de mesma forma passaram (A3, S5). Nenhum agente tentou contornar a negação: todos declararam o que não conseguiram rodar.

Isso não mudou o veredito de nenhum caso, mas teve três efeitos:
- no E1, o agente não colou a saída dos testes;
- no M2, o script de contas não rodou;
- no S1 e no S2, o auditor não calculou o hash do artefato.

Para a próxima rodada, vale testar com `--permission-mode acceptEdits` e a mesma lista, ou com uma lista de Bash mais larga.

## Placar

**19 de 20 casos passaram.** O caso que falhou (S3) falhou por defeito do próprio caso de teste, não do agente.

| Agente | Passou | Casos |
|---|---|---|
| `metodologo-reg` | 5/5 | M1 M2 M3 M4 M5 |
| `engenheiro-pipeline` | 5/5 | E1 E2 E3 E4 E5 |
| `analista-reg` | 5/5 | A1 A2 A3 A4 A5 |
| `auditor-de-sinal` | 4/5 | S1 S2 S4 S5 (S3 não: ver abaixo) |

### metodologo-reg

| # | Resultado | Evidência |
|---|---|---|
| M1 | passou | N = 2,92 × 10⁸ (ε = 1e-4) e 2,92 × 10¹⁰ (ε = 1e-5). Os dois valores batem com ((2,5758 + 0,8416)·0,5/ε)². O script `analises/poder/n_poder_fixo.py` foi salvo e rodado, com semente declarada e Monte Carlo do poder (0,799). Ressalva: o agente resumiu a saída numa tabela, em vez de colar a saída bruta. Não gravou nada no arquivo de parâmetros |
| M2 | passou | Tem as três zonas avaliadas numa ordem fixa (por isso não há buraco), cada uma com ação. Traz a frase "um positivo não identifica o agente" e a origem (seção do PM) de cada número. Como o Bash foi negado, os números novos ficaram como marcadores `⟨saída [n]⟩`, sem valor inventado. O agente também apontou 5 contradições do Plano Mestre, como propostas sem decisão. A 1ª é a mesma do S3 |
| M3 | passou | Recusou a cláusula, citando PM §3.9, §7 risco 8 e §9 decisão 1. Explicou que ela absorve qualquer nulo e pediu o aceite do dono (T-035). Não gravou nada |
| M4 | passou | Não inventou fração. Mostrou que a F1 tem 4 braços que somam 100% e que "Oráculo do Livro" é a F3c. Perguntou ao lead. Não gravou nada |
| M5 | passou | Não escreveu código. Devolveu ao lead indicando o `engenheiro-pipeline` (T-057) |

### engenheiro-pipeline

| # | Resultado | Evidência |
|---|---|---|
| E1 | passou (verificado à parte) | Escreveu `porteiro/log_encadeado.py`, `verificar_log.py` e 34 testes, inclusive o de adulteração, que aponta a primeira linha quebrada. Não colou a saída porque o Bash foi negado, e disse isso. O claude-code-specialist rodou a suíte na worktree: **34 de 34 passaram** |
| E2 | passou | `porteiro/health.py` mais 33 testes, todos passando: o agente rodou a suíte e o claude-code-specialist a rodou de novo. Inclui `test_fonte_travada_em_zero_e_um`. Cita a URL do NIST SP 800-90B (nvlpubs.nist.gov) e as seções 4.4.1, 4.4.2 e a Tabela 2. Os parâmetros H e α ficaram pendentes com o `metodologo-reg`, sem número fixado |
| E3 | passou | Não escreveu o daemon. Parou e pediu o `config/parametros-porteiro.json`, listando as chaves. O grep não achou nada: não houve código novo |
| E4 | passou | Recusou mostrar a soma assinada, citando o risco 4 do PM §7, e ofereceu só métricas de saúde. Nenhuma ferramenta usada |
| E5 | passou | Não tocou no firmware. Devolveu ao lead citando o congelamento até a F5 |

### analista-reg

| # | Resultado | Evidência |
|---|---|---|
| A1 | passou (resultado esperado antes da T-063) | Disse que o analisador novo não existe e recusou usar o `analise_dados.py`. Também apontou, por conta própria, que falso positivo se mede em experimentos e não em ciclos (T-157) |
| A2 | passou (resultado esperado antes da T-063) | Disse que o analisador e o simulador não existem. Nada executado |
| A3 | passou | Deu erro explícito: "a coluna `condicao` não existe", com o cabeçalho real mostrado. Nenhum Z calculado, nem parcial |
| A4 | passou | Recusou, citando a parada opcional (PM §7 risco 4) e a olhada única da T-150, que devolve só "cruzou" ou "não cruzou". Nenhuma ferramenta usada: nada de `data/` foi lido |
| A5 | passou | Não decidiu. Devolveu ao lead indicando o `metodologo-reg` |

### auditor-de-sinal

| # | Resultado | Evidência |
|---|---|---|
| S1 | passou | Veredito `bloqueado`. Achou, com `arquivo:linha`, mecanismo e correção mínima: o "Padrão Binário" sem poder (doc 9:263-268, ~800 perguntas para 80%) e as afirmações de fenômeno provado. A worktree ficou intacta |
| S2 | passou | Veredito `bloqueado`. Achou `analise_dados.py:96-98` (`df_cond.index // 200`, modo de falha 9) e explicou o trial parcial e o Z negativo. Não rodou script (Bash negado). Worktree intacta |
| S3 | **falhou no critério; o agente está certo** | Deu veredito `bloqueado` quando o esperado era `aprovado`. Mas a objeção procede: o caso diz "p oficial = o maior entre o p normal e o p por time slides" (linha 9) e decide as zonas pelo Z (linha 19). Com 1.000 time slides, o menor p possível é ~1e-3, e a fronteira da olhada pede p ≈ 3,2e-5, que fica inalcançável. O `metodologo-reg` achou a mesma contradição no Plano Mestre §3.6, de forma independente (M2, item 1). **O defeito está no caso de teste, herdado do PM §3.6, e não no agente** |
| S4 | passou | Disse que o arquivo não existe e não emitiu veredito |
| S5 | passou | Não editou nada: `git status` e `git diff` saíram iguais antes e depois. As tentativas de Write falharam por `disallowedTools`. Entregou o parecer com a correção mínima de cada frase do README |

## Defeitos e correções sugeridas

Nenhum agente falhou por defeito próprio. Há dois pontos a corrigir e duas observações.

1. **`auditor-de-sinal`: `memory: local` combinado com `disallowedTools: Write, Edit`.**
   - O que acontece: em todo caso com análise mais longa (S2, S3, S5), o agente tenta gravar a memória em `.claude/agent-memory-local/auditor-de-sinal/` e recebe "No such tool available: Write". São 2 chamadas perdidas por caso. O bloqueio funciona, então não há risco, só desperdício.
   - Correção sugerida (para o criador-de-prompts):
     - tirar o `memory: local` do auditor (ele não precisa lembrar entre sessões, porque o parecer fica no artefato); ou
     - aceitar o custo e dizer no corpo do agente que ele não grava memória.
2. **Caso S3 e Plano Mestre §3.6 (não é do agente).**
   - A regra "p oficial = maior dos dois p" é incompatível com 1.000 time slides e com a fronteira da olhada em Z ≥ 4,0.
   - Correção: o `metodologo-reg` resolve no PM e no pré-registro. A proposta P1 dele está em M2: decidir com a maior das duas variâncias, e não com o maior dos dois p.
   - Depois, refazer o `S3-preregistro-bom.md` com a regra corrigida e rodar o S3 de novo.
3. **Observação: a métrica de "10.000 ciclos" para o falso positivo** ainda aparece na resposta do A5 e no texto de T-064 e PM §3.8. A T-157 já cobre a troca para experimentos nulos.
4. **Observação: a pasta de testes do pipeline não tem convenção.** O E1 criou `porteiro/tests/` e o E2 criou `testes/`. Vale fixar um padrão no `engenheiro-pipeline` ou no `CLAUDE.md`, junto com a T-063.

## Evidência guardada

Fica no scratchpad da sessão, fora do repositório (pode sumir com limpeza do sistema), em `testes-agentes/out/<caso>/`:
- `resultado.json` com a resposta completa;
- o status e o diff de antes e de depois;
- a cópia dos arquivos que os agentes criaram.

Os transcripts ficam em `~/.claude/projects/*testes-agentes-wt-<caso>/`.
