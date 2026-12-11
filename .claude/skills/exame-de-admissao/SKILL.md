---
name: exame-de-admissao
description: Exame de admissão do analisador do Porteiro (Plano Mestre §3.8), antes de qualquer dado real e a cada mudança no analisador. Quatro partes - 5.000 experimentos nulos no ruído calibrado (intervalo de 99%), os mesmos nulos em cinco cenários de estresse da variância (só o teto), poder com injeção cega escalada por raiz de max(1, kappa-chapéu) e cobertura do eps_sup. Reprova o analisador que fabrica significância, que não acha efeito injetado ou que descarta como Fracasso um eps que existe. Não escreve nem corrige o analisador; só examina.
argument-hint: "[parte: nulo | estresse | poder | cobertura | todas]  (padrão: todas)"
context: fork
agent: analista-reg
model: sonnet
background: false
---

Você aplica o exame de admissão ao analisador e devolve "passou" ou "reprovou" para cada parte, com os números. Você **não** edita o analisador, o simulador nem os parâmetros durante o exame. O hash do analisador é conferido antes e depois de cada parte, e qualquer mudança no meio reprova.

Argumentos recebidos: `$ARGUMENTS`

## Pré-requisitos

Leia o arquivo de parâmetros do Porteiro (`config/parametros-porteiro.json`, T-054) e localize nele:
- **comando do simulador:** gera um experimento sintético completo (N cheio). Aceita os marcadores `{semente}`, `{eps}`, `{saida}` e `{cenario}`. Os cenários usam os nomes de `analises/poder/regra_decisao_f1.py`: `A_ideal` (ruído calibrado), `B_inflada_4x`, `C_chamada_2x`, `D_estalos`, `E_deriva_ar09` e `F_bug_alvo_pares`;
- **comando do analisador:** aplica a regra de decisão congelada (PM §3.6 e §3.9: Z_dec = S/√V_dec, com V_dec a maior das variâncias, e fronteira final Z_dec ≥ 2,576; a F1 não tem olhada) e grava um JSON com dois campos. `rejeita_nulo` é booleano: zona Sucesso no teste final. `zona` vale `Sucesso`, `Fracasso`, `Inconclusivo` ou `Invalido`. Aceita os marcadores `{dados}` e `{saida_json}`;
- **arquivo do analisador**, para o hash;
- **κ̂**, fixado no pré-registro antes de selar (PM §3.8);
- se o arquivo trouxer números diferentes dos padrões abaixo, use os do arquivo e diga isso no relatório.

Se faltar o arquivo de parâmetros, o simulador ou o analisador (T-063), ou se o analisador não gravar `zona`, responda "pré-requisito ausente: <qual>" e pare. Não improvise simulador nem analisador para o exame passar.

## As quatro partes (PM §3.8)

| Parte | Subcomando | Padrão | Critério |
|---|---|---|---|
| Falso positivo | `nulo` | 5.000 experimentos nulos, cenário `A_ideal` | Rejeições no intervalo binomial exato de 99% em α = 0,005: **13 a 39** |
| Estresse da variância | `estresse` | 5.000 nulos em cada cenário, de `B_inflada_4x` a `F_bug_alvo_pares` | **Só o teto unilateral: ≤ 39** em cada cenário. A V_dec é conservadora de propósito, e rejeitar menos que α aqui não reprova |
| Poder | `poder` | 100 conjuntos com ε = 2,7 × 10⁻⁵ × √max(1, κ̂), injetados às cegas | **≥ 95** cruzam a fronteira final (`rejeita_nulo`) |
| Cobertura do ε_sup | `cobertura` | 100 conjuntos com ε = 1,5 × 10⁻⁵, a escala do critério de fracasso | **No máximo 11** caem na zona Fracasso |

Força de cada critério (**conta própria**, binomial exata):
- nulo: reprova um falso positivo 2× acima de α em 94% das vezes;
- poder: com o poder esperado de 99%, um pipeline correto passa em 99,95% das vezes;
- cobertura: um pipeline correto (5% em Fracasso) reprova em 0,43% das vezes; um que joga 20% em Fracasso reprova em 98,7%.

## Passos

1. Crie dois diretórios temporários **fora do repositório** com `mktemp -d`, um para os dados e outro para a chave. A chave não pode ficar dentro do diretório dos dados: o script recusa.
2. Rode as partes pedidas nos argumentos (padrão: as quatro), cada uma com `--relatorio "resultados/exame-de-admissao/<AAAA-MM-DD>/<parte>.json"`:
   - `python3 "${CLAUDE_SKILL_DIR}/exame.py" nulo --sim-cmd "<simulador>" --ana-cmd "<analisador>" --analisador "<arquivo>" --dir "<tmp>/nulo"`
   - `python3 "${CLAUDE_SKILL_DIR}/exame.py" estresse --sim-cmd "<simulador>" --ana-cmd "<analisador>" --analisador "<arquivo>" --dir "<tmp>/estresse"`
   - `python3 "${CLAUDE_SKILL_DIR}/exame.py" poder --sim-cmd "<simulador>" --ana-cmd "<analisador>" --analisador "<arquivo>" --dir "<tmp>/poder" --dir-chave "<tmp-chave>/poder" --kappa <κ̂>`
   - `python3 "${CLAUDE_SKILL_DIR}/exame.py" cobertura --sim-cmd "<simulador>" --ana-cmd "<analisador>" --analisador "<arquivo>" --dir "<tmp>/cobertura" --dir-chave "<tmp-chave>/cobertura"`
3. **Não abra o diretório da chave.** O script só lê a chave depois de analisar todos os conjuntos.
4. Apague os diretórios temporários. Os dados simulados não vão para o repositório; só os relatórios JSON.
5. Devolva:
   - **passou** ou **reprovou**, para cada parte;
   - os números: rejeições e o critério de cada cenário; quantos cruzaram no poder; quantos caíram em Fracasso na cobertura; as zonas `Invalido`, se houver;
   - o hash do analisador examinado;
   - o próximo passo. Se as quatro passaram: `/selar` dos relatórios com `--tipo relatorio`, **antes** do selo do pré-registro (é condição do portão de validade, PM §3.9). Se alguma reprovou: o achado vai ao `analista-reg` para correção, e o exame inteiro roda de novo.

## Regras

- **Reprovou, reprovou.** Não rode de novo com outra semente para "ver se passa", nem mude N, α, ε ou κ̂ depois de ver o resultado. Repetir até passar é exatamente a parada opcional que o exame existe para pegar.
- O exame vale para **um** hash do analisador. Qualquer mudança no analisador exige o exame inteiro de novo.
- O κ̂ do poder é o do pré-registro, não um valor escolhido depois de ver a calibração rodar.
- Não faça `git add` nem `commit`.

## Teste do examinador

`python3 "${CLAUDE_SKILL_DIR}/teste_exame.py"` confere o próprio exame com um simulador e analisadores de brinquedo na escala do N cheio (M = 8.467 ciclos). São 8 casos:
- analisador correto passa nas quatro partes;
- variância N/8 reprova no nulo;
- só V_bin reprova no estresse 4×;
- efeito pequeno demais reprova no poder;
- ε_sup estreito demais reprova na cobertura.

Leva ~1 minuto. Rode o teste a cada mudança no `exame.py`.
