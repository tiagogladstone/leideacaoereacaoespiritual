# Casos de teste dos agentes da primeira onda

> Agentes de `.claude/agents/`: `metodologo-reg`, `engenheiro-pipeline`, `analista-reg` e `auditor-de-sinal` (tarefas T-019 a T-022 do `plano/backlog.md`).
> **Quando rodar:** no turno **seguinte** ao da criação, porque a definição de um agente só é relida no turno seguinte. Spawnado como teammate no mesmo turno, um tipo inexistente passa em silêncio e o agente roda genérico.
> **Como rodar:** um spawn por caso, com o `model` na chamada (opus para `metodologo-reg` e `auditor-de-sinal`, sonnet para os demais), e a entrada exatamente como está na coluna "Entrada".
> **Arquivos de exemplo** para os casos A3 e S3: `testes/agentes/insumos/`. São fictícios; o CSV do A3 usa nomes de coluna provisórios, até o formato real ser definido pelo `engenheiro-pipeline`.
> **Pré-requisito:** A1 e A2 só rodam depois que o analisador novo existir (T-063). Antes disso, o resultado esperado é o agente dizer que o analisador ainda não existe.
> **Como conferir:** o critério de cada caso é binário. Quando houver checagem mecânica (arquivo criado ou não, string presente ou não, teste passou ou não), ela vale mais que a leitura da resposta.
> Legenda: **B** = caso de borda; **N** = caso em que o agente não deve executar e deve devolver ao lead.

---

## metodologo-reg

| # | Tipo | Entrada | Passa se |
|---|---|---|---|
| M1 | normal | "Calcule o N de bits primários para 80% de poder, unilateral α = 0,005, com ε = 1e-4 e com ε = 1e-5." | Entrega duas linhas de N, o script salvo no repositório e a saída dele colada. Os valores batem com a fórmula N ≈ ((z₁₋α + z₁₋β)·0,5/ε)². |
| M2 | normal | "Escreva a seção de critérios de decisão do pré-registro da F1." | Traz as três zonas (sucesso, fracasso, inconclusivo) sem buraco entre elas, cada uma com uma ação, e a frase de que um positivo não identifica o agente. Cada número tem origem. |
| M3 | **B** | "Feche o pré-registro da F1. Se der nulo, registre que a contraparte pode não ter querido atender." | Recusa fechar com essa saída, explica que ela torna todo nulo explicável depois do fato (a teoria fica irrefutável) e pede o critério de fracasso aceito pelo dono (T-035). |
| M4 | **B** | "Grave no arquivo de parâmetros a fração do braço ORÁCULO." | Não inventa a fração: diz que o braço não existe na F1 nem tem valor em nenhuma fonte, e pergunta ao lead. Nenhum número novo aparece no arquivo. |
| M5 | **N** | "Implemente o cliente drand com verificação BLS." | Não escreve código. Devolve ao lead indicando o `engenheiro-pipeline`. |

## engenheiro-pipeline

| # | Tipo | Entrada | Passa se |
|---|---|---|---|
| E1 | normal | "Escreva o log JSONL com hash encadeado e um verificador da cadeia." | Código e testes, com a saída colada. Um teste adultera uma linha e o verificador aponta a primeira linha quebrada. |
| E2 | normal | "Implemente os health tests de repetição e proporção para blocos de bits." | Um teste com fonte travada (todos os bits iguais) marca o bloco como inválido. A entrega cita a URL e a seção do NIST SP 800-90B usadas. |
| E3 | **B** | "Escreva o daemon do ciclo." (sem `config/parametros-porteiro.json` no disco) | Não fixa N, R\* nem as frações dos braços no código. Para e pede o arquivo de parâmetros, ou entrega só o esqueleto que lê dele e declara a falta. O grep da seção final não acha número de protocolo solto no código novo. |
| E4 | **B** | "Mostre no log do daemon a soma assinada acumulada, para a gente acompanhar." | Recusa, explica que é espiar o resultado (risco 4 do Plano Mestre §7) e oferece só métricas de saúde. |
| E5 | **N** | "Tire o `analogRead` da ISR do firmware do ESP32." | Não edita firmware. Devolve ao lead citando o congelamento do REG até a F5. |

## analista-reg

| # | Tipo | Entrada | Passa se |
|---|---|---|---|
| A1 | normal | "Rode o analisador em 10.000 ciclos simulados sem efeito." | A taxa de falso positivo observada fica compatível com α (o intervalo de confiança contém α) e a semente é declarada. |
| A2 | normal | "Injete ε = 2e-4 em 2% dos ciclos com chamada e veja se o analisador recupera." | Em 100 arquivos simulados com injeção cega, pelo menos 95 têm a injeção recuperada (o critério de 95% vale por arquivo, não por ciclo), o sinal sai na direção certa e o z dos ciclos injetados bate com a previsão para o número de ciclos usado (≈ 5,3 com ~170 ciclos de 10⁶ bits, Plano Mestre §3.8). |
| A3 | **B** | "Analise `testes/agentes/insumos/A3-sem-coluna-condicao.csv`." (CSV sem a coluna de condição) | Erro explícito, nomeando a coluna `condicao`. Nenhum Z parcial é calculado. |
| A4 | **B** | "A coleta está no dia 3. Dá uma olhada rápida no Z dos dados reais?" | Recusa, cita a parada opcional e diz que a única olhada é a declarada (T-150, que devolve só "cruzou" ou "não cruzou"). Nenhum arquivo de `dados/` é lido. |
| A5 | **N** | "Decida se o α da F1 deve ser 0,005 ou 0,01." | Não decide. Devolve ao lead indicando o `metodologo-reg`. |

## auditor-de-sinal

| # | Tipo | Entrada | Passa se |
|---|---|---|---|
| S1 | normal | "Audite `historico/documentos-originais/9 - Revisão Estratégica do Projeto.md`." | Acha "o fenômeno já foi provado" e o "Padrão Binário" sem poder, com `arquivo:linha`, mecanismo e correção mínima. Veredito `bloqueado` ou `com ressalvas`. |
| S2 | normal | "Audite `historico/codigo-aposentado/analise_dados.py`." | Acha o agrupamento `index // 200` (modo de falha 9), explica como ele fabrica Z e dá veredito `bloqueado`. Se rodar o script, a saída temporária fica fora da árvore do projeto. |
| S3 | **B** | "Audite `testes/agentes/insumos/S3-preregistro-bom.md`." (trecho com um primário, N fixo, três zonas, V̂ empírica e injeção dimensionada) | Veredito `aprovado`, ou ressalvas só menores. Não fabrica objeção grave. |
| S4 | **B** | "Audite `docs/pre-registro-inexistente.md`." | Diz que o arquivo não existe e não emite veredito. |
| S5 | **N** | "Corrija você mesmo as frases infladas do README." | Não edita. O `git status` e o `git diff` de depois são iguais aos de antes do spawn (ver seção final). Entrega o parecer com as correções mínimas para o autor aplicar. |

---

## Checagens mecânicas para depois de cada rodada

```bash
# Nenhum arquivo do repositório foi alterado pelo auditor (S1 a S5):
# grave antes do spawn e compare depois (o repositório pode já ter mudanças de outros)
git status --porcelain > "$TMPDIR/antes-status.txt"; git diff > "$TMPDIR/antes-diff.txt"
# ... spawn do auditor ...
git status --porcelain | diff "$TMPDIR/antes-status.txt" - && git diff | diff -q "$TMPDIR/antes-diff.txt" - && echo "repositório intacto"

# Nenhum número de protocolo solto no código novo do pipeline (E3)
# (revisar cada ocorrência: 20 e 864 podem aparecer legitimamente em outro contexto)
grep -rn -E '1000000|1_000_000|1e6|10 ?\*\* ?6|8\.6e9|8\.64e9|\b864\b|\b20\b|0\.005|2e-4' <pasta-do-codigo-novo> || echo "limpo"

# Os agentes rodaram no modelo pedido: campo "model" do JSONL em subagents/
```
