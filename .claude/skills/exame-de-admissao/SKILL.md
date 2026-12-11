---
name: exame-de-admissao
description: Exame de admissão do analisador do Porteiro, antes de qualquer dado real e a cada mudança no analisador. Roda experimentos nulos simulados (a taxa de falso positivo tem de bater com alfa) e uma injeção cega (conjuntos com efeito misturados a iscas, chave separada; recuperação mínima de 95%). Reprova o analisador que fabrica significância ou que não acha efeito injetado. Não escreve nem corrige o analisador; só examina.
argument-hint: "[--n N] [--eps EPS]  (padrão: 2000 nulos; eps do arquivo de parâmetros, ou 2e-4)"
context: fork
agent: analista-reg
model: sonnet
background: false
---

Você aplica o exame de admissão ao analisador e devolve "passou" ou "reprovou", com os números. Você **não** edita o analisador, o simulador nem os parâmetros durante o exame: o hash do analisador é conferido antes e depois, e qualquer mudança no meio anula o exame.

Argumentos recebidos: `$ARGUMENTS`

## Pré-requisitos

Leia o arquivo de parâmetros do Porteiro (T-054) e localize nele:
- o **comando do simulador**: gera um experimento sintético completo e aceita os marcadores `{semente}`, `{eps}` e `{saida}`;
- o **comando do analisador**: aplica a regra de decisão completa do pré-registro, olhada intermediária incluída, e grava um JSON com o campo booleano `rejeita_nulo`; aceita os marcadores `{dados}` e `{saida_json}`;
- o **arquivo do analisador**, para o hash;
- o **alfa total** (0,005 no Plano Mestre) e o **ε da injeção** (2 × 10⁻⁴ no Plano Mestre §3.8).

Se faltar o arquivo de parâmetros, o simulador (T-062) ou o analisador (T-063), responda "pré-requisito ausente: <qual>" e pare. Não improvise um simulador nem um analisador para o exame passar.

## Passos

1. Crie dois diretórios temporários **fora do repositório**, um para os dados e outro para a chave, com `mktemp -d` duas vezes. A chave não pode ficar dentro do diretório dos dados: o script recusa.
2. **Nulos:**
   `python3 "${CLAUDE_SKILL_DIR}/exame.py" nulo --sim-cmd "<simulador>" --ana-cmd "<analisador>" --analisador "<arquivo>" --dir "<tmp-dados>/nulos" --n 2000 --alfa <alfa> --relatorio "resultados/exame-de-admissao/<AAAA-MM-DD>/nulo.json"`
   - Com N = 2.000 e alfa = 0,005, esperam-se ~10 rejeições. O script aceita a contagem que cair no intervalo binomial exato de 99% (3 a 19). Se o arquivo de parâmetros pedir outro N, use o dele.
3. **Injeção cega:**
   `python3 "${CLAUDE_SKILL_DIR}/exame.py" injecao --sim-cmd "<simulador>" --ana-cmd "<analisador>" --analisador "<arquivo>" --dir "<tmp-dados>/injecao" --dir-chave "<tmp-chave>" --n-injetados 100 --n-iscas 100 --eps <eps> --alfa <alfa> --relatorio "resultados/exame-de-admissao/<AAAA-MM-DD>/injecao.json"`
   - **Não abra o diretório da chave** antes de o script terminar: é ele que lê a chave, depois de analisar tudo.
4. Apague os diretórios temporários. Os dados simulados não vão para o repositório; só os dois relatórios JSON.
5. Devolva:
   - **passou** ou **reprovou**, para cada parte;
   - os números: rejeições e intervalo; taxa de recuperação; rejeições nas iscas;
   - o hash do analisador examinado;
   - o próximo passo. Se passou: `/selar` dos relatórios com `--tipo relatorio` e registro no pré-registro. Se reprovou: o achado vai ao `analista-reg` para correção, e o exame inteiro roda de novo depois.

## Regras

- **Reprovou, reprovou.** Não rode de novo com outra semente para "ver se passa", nem mude N, alfa ou ε depois de ver o resultado. Repetir até passar é exatamente a parada opcional que o exame existe para pegar.
- O exame vale para **um** hash do analisador. Qualquer mudança no analisador exige exame novo.
- Se o arquivo de parâmetros trouxer N ou ε diferentes dos padrões, use os do arquivo e diga isso no relatório.
- Não faça `git add` nem `commit`.

## Teste do examinador

`python3 "${CLAUDE_SKILL_DIR}/teste_exame.py"` confere o próprio exame com um analisador de brinquedo, correto e com bug. Rode o teste a cada mudança no `exame.py`.

**Nota para o `metodologo-reg`.** O Plano Mestre §3.8 fala em "10.000 ciclos simulados" para conferir o falso positivo. Mas uma taxa de falso positivo se mede em experimentos inteiros, não em ciclos. Poder do exame nulo com alfa = 0,005 (**conta própria**, binomial exata, intervalo de 99%):

| Experimentos nulos | Intervalo aceito | Reprova falso positivo 2× | Reprova falso positivo 3× |
|---|---|---|---|
| 2.000 | 3 a 19 | 53% | 98% |
| 5.000 | 13 a 39 | 94% | ~100% |
| 10.000 | 33 a 69 | ~100% | ~100% |

O padrão desta skill é 2.000, que pega um analisador grosseiro como o antigo `analise_dados.py`, mas deixa passar metade dos que só dobram o falso positivo. Se o simulador for rápido, 5.000 ou 10.000 é melhor. A escolha vai para o arquivo de parâmetros.
