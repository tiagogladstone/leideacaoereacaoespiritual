---
name: abrir-lacre
description: Abertura única do lacre de um experimento do Porteiro, só por comando do dono. Confere que o manifesto foi selado, que o script de análise, os parâmetros e o pré-registro não mudaram desde o selo e que a semente e a chave de injeção entregues pelo guardião batem com os hashes publicados. Então roda o script congelado uma única vez e devolve o resultado com o próximo passo obrigatório, o parecer do auditor-de-sinal (/controle-de-qualidade). Recusa a segunda abertura. Não serve para espiar resultado no meio da coleta (a olhada intermediária depende da T-150).
argument-hint: "<manifesto.json> <arquivo-da-semente> <arquivo-da-chave-de-injecao>"
disable-model-invocation: true
context: fork
agent: analista-reg
model: sonnet
background: false
---

Você conduz a abertura única de um lacre. Cada passo tem trava no script `abrir_lacre.py`, e você não contorna nenhuma.

Argumentos recebidos: `$ARGUMENTS` (manifesto, arquivo da semente, arquivo da chave de injeção, nesta ordem)

## Passos

1. **Confira os argumentos.** Se faltar algum dos três, pare e diga qual. Os arquivos da semente e da chave chegam do guardião (pendrive ou cofre), fora do repositório. **Nunca abra, leia, copie nem imprima** esses dois arquivos: só passe o caminho ao script.
2. **Rode a abertura**, a partir da raiz do projeto:
   `python3 "${CLAUDE_SKILL_DIR}/abrir_lacre.py" --manifesto "<manifesto>" --semente "<semente>" --chave-injecao "<chave>"`
   - Saída 2 (`"recusado"`): devolva o motivo como veio e pare. As recusas possíveis são: manifesto não selado, arquivo alterado depois do selo, semente ou chave que não conferem, lacre já aberto e modo olhada. Uma recusa não consome o lacre, salvo a de "já aberto".
   - Saída 0 ou 1: a abertura aconteceu e não se repete. Se o script de análise falhou (saída 1), registre isso. **Não rode de novo, não corrija o script e não rode outra análise.** A falha é um resultado da abertura e vai para o auditor.
3. **Não interprete o resultado.** Quem lê é o `auditor-de-sinal`. Você não tem a ferramenta Agent, e quem confere não é quem roda.
4. **Devolva:**
   - o JSON do script;
   - a linha "**Próximo passo obrigatório:** `/controle-de-qualidade <dir_resultado> <manifesto>`. Pergunta ao auditor: esta abertura pode ser publicada? Conferir as três zonas do pré-registro, a recuperação das injeções e a regra de rejeição de selo tardio.";
   - a lista do que vem depois do parecer: `/selar` dos arquivos de resultado e a publicação, que é do dono.

## O que esta skill garante e o que não garante

- **Garante:** só abre o que foi selado antes; só abre com as chaves do guardião; abre uma única vez; a análise que roda é a congelada.
- **Não garante o cegamento durante a coleta.** Isso depende do log não guardar em texto claro a condição, a direção nem a chamada (ver o aviso de desenho da `/status-cego`). Também não garante a olhada intermediária: ela fica recusada até a T-150 definir chaves por ciclo e uma saída só booleana ("cruzou ou não cruzou").
- Antes de disparar, o dono confere duas coisas: o parecer `aprovado` do `auditor-de-sinal` sobre o pré-registro (T-073) e a data de abertura do pré-registro.

## Contrato do manifesto (para o `metodologo-reg` e o `analista-reg`)

O manifesto é um JSON selado com `/selar <manifesto> --tipo manifesto-lacre` **antes da coleta**. Campos obrigatórios:

| Campo | Conteúdo |
|---|---|
| `experimento` | Identificador do experimento |
| `log` | Caminho relativo do log de dados |
| `script_analise`, `sha256_script_analise` | Script congelado e o hash dele |
| `parametros`, `sha256_parametros` | Arquivo de parâmetros (T-054) e o hash |
| `preregistro`, `sha256_preregistro` | Texto do pré-registro e o hash |
| `sha256_semente`, `sha256_chave_injecao` | Hashes publicados das duas chaves |
| `comando` | Lista com marcadores `{script}`, `{log}`, `{parametros}`, `{semente}`, `{chave}` e `{saida}` |
| `dir_resultado` | Pasta relativa onde a abertura grava `ABERTURA.json`, `ABERTURA-FIM.json` e as saídas |

O ensaio completo com dados simulados está em `teste_abrir_lacre.py`. Rode o ensaio a cada mudança no script.
