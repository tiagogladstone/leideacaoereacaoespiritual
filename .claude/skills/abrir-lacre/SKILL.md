---
name: abrir-lacre
description: Abertura única do lacre de um experimento do Porteiro, só por comando do dono e só depois da rodada de liberação R_fim do drand. Confere que o manifesto foi selado, que o script de análise, os parâmetros e o pré-registro não mudaram desde o selo e que a assinatura entregue é a de R_fim. Então roda uma única vez o comando congelado, que verifica a assinatura, decifra os registros trancados com a trava de tempo (tlock) e calcula o resultado, e devolve o próximo passo obrigatório, o parecer do auditor-de-sinal (/controle-de-qualidade). Recusa a segunda abertura e a abertura antes de R_fim. Não há olhada intermediária, guardião nem chave a entregar (Plano Mestre §7.1).
argument-hint: "<manifesto.json> [arquivo-da-assinatura-de-R_fim.json]"
disable-model-invocation: true
context: fork
agent: analista-reg
model: sonnet
background: false
---

Você conduz a abertura única de um lacre. Cada passo tem trava no script `abrir_lacre.py`, e você não contorna nenhuma.

Argumentos recebidos: `$ARGUMENTS` (manifesto e, opcional, o JSON da assinatura de R_fim já baixado, nesta ordem)

## Passos

1. **Confira os argumentos.** Sem o manifesto, pare e diga que falta. Não há semente nem chave a pedir: o cegamento é a trava de tempo do drand, e ninguém guarda chave (Plano Mestre §7.1).
2. **Rode a abertura**, a partir da raiz do projeto:
   `python3 "${CLAUDE_SKILL_DIR}/abrir_lacre.py" --manifesto "<manifesto>"`
   - Com o arquivo da assinatura nos argumentos, acrescente `--assinatura "<arquivo>"`. Sem ele, o script baixa a rodada R_fim da API pública do drand.
   - Saída 2 (`"recusado"`): devolva o motivo como veio e pare. As recusas possíveis são: manifesto não selado, arquivo alterado depois do selo, bloco `trava_de_tempo` ausente nos parâmetros, R_fim ainda não publicada, assinatura de outra rodada ou que não confere, falha ao baixar a assinatura, marcador desconhecido no comando e lacre já aberto. Uma recusa não consome o lacre, salvo a de "já aberto".
   - Saída 0 ou 1: a abertura aconteceu e não se repete. Se o comando congelado falhou (saída 1), registre isso. **Não rode de novo, não corrija o script e não rode outra análise.** A falha é um resultado da abertura e vai para o auditor.
3. **Não interprete o resultado.** Quem lê é o `auditor-de-sinal`. Você não tem a ferramenta Agent, e quem confere não é quem roda.
4. **Devolva:**
   - o JSON do script;
   - a linha "**Próximo passo obrigatório:** `/controle-de-qualidade <dir_resultado> <manifesto>`. Pergunta ao auditor: esta abertura pode ser publicada? Conferir o portão de validade (blocos selados, injetor, alvos, rodada de liberação, cobertura de carimbo), as três zonas do pré-registro e a regra de rejeição de selo tardio.";
   - a lista do que vem depois do parecer: `/selar` dos arquivos de resultado e a publicação, que é do dono.

## O que esta skill garante e o que não garante

- **Garante:** só abre o que foi selado antes; só abre depois do horário de R_fim; só aceita uma assinatura da rodada R_fim com `randomness` = SHA-256(`signature`); abre uma única vez; a análise que roda é a congelada. A assinatura usada fica gravada em `dir_resultado`, para qualquer pessoa refazer a decifragem.
- **Não verifica a assinatura BLS.** Isso, a decifragem dos registros trancados, a conferência de cada registro contra o compromisso gravado antes de R\* e o portão de validade (Plano Mestre §3.9) ficam no comando congelado, implementado pelo `engenheiro-pipeline` (T-156). Uma assinatura forjada que passe na conferência deste script faz a decifragem falhar depois da marca: a abertura conta como feita e vai ao auditor.
- **Não garante o cegamento durante a coleta.** Ele depende do daemon gravar a condição, a direção, a polaridade, o texto e a marca de injeção só no registro trancado para R_fim (ver o aviso de desenho da `/status-cego`).
- **Não há olhada intermediária.** A F1 abre tudo de uma vez, depois de R_fim (Plano Mestre §7.1 item 7).
- Antes de disparar, o dono confere duas coisas: o parecer `aprovado` do `auditor-de-sinal` sobre o pré-registro (T-073) e que R_fim já saiu.

## Contrato do manifesto (para o `metodologo-reg` e o `analista-reg`)

O manifesto é um JSON selado com `/selar <manifesto> --tipo manifesto-lacre` **antes da coleta**. Campos obrigatórios:

| Campo | Conteúdo |
|---|---|
| `experimento` | Identificador do experimento |
| `log` | Caminho relativo do log de dados |
| `script_analise`, `sha256_script_analise` | Script congelado e o hash dele |
| `parametros`, `sha256_parametros` | Arquivo de parâmetros (T-054) e o hash |
| `preregistro`, `sha256_preregistro` | Texto do pré-registro e o hash |
| `comando` | Lista com marcadores `{script}`, `{log}`, `{parametros}`, `{assinatura}`, `{rodada}` e `{saida}` |
| `dir_resultado` | Pasta relativa onde a abertura grava `ABERTURA.json`, `ABERTURA-FIM.json`, a assinatura de R_fim e as saídas |

A trava de tempo vem do arquivo de parâmetros, que é a fonte única: um bloco `trava_de_tempo` com `cadeia` (hash da quicknet), `genese_unix`, `periodo_s` e `rodada_liberacao` (R_fim). O horário de R_fim é `genese_unix + (rodada_liberacao − 1) × periodo_s`.

O ensaio completo com dados simulados está em `teste_abrir_lacre.py`. Rode o ensaio a cada mudança no script.
