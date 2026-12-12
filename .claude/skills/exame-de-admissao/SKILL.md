---
name: exame-de-admissao
description: Exame de admissão do analisador do Porteiro (Plano Mestre §3.8), antes de qualquer dado real e a cada mudança no analisador. Quatro partes - 5.000 experimentos nulos no ruído calibrado da T-060, AR(1) ou AR(10) com kappa-chapéu e rho medidos (intervalo de 99%), os mesmos nulos em cinco cenários de estresse da variância (só o teto), poder com injeção cega escalada por raiz de max(1, kappa-chapéu) e cobertura do eps_sup. Todos os parâmetros vêm de config/parametros-porteiro.json. Sem a calibração no arquivo, roda no A_ideal e declara que NÃO é o exame válido. Reprova o analisador que fabrica significância, que não acha efeito injetado ou que descarta como Fracasso um eps que existe. Não escreve nem corrige o analisador; só examina.
argument-hint: "[parte: nulo | estresse | poder | cobertura | todas]  (padrão: todas)"
context: fork
agent: analista-reg
model: sonnet
background: false
---

Você aplica o exame de admissão ao analisador e devolve "passou" ou "reprovou" para cada parte, com os números. Você **não** edita o analisador, o simulador nem os parâmetros durante o exame. O hash do analisador é conferido antes e depois de cada parte, e qualquer mudança no meio reprova.

Argumentos recebidos: `$ARGUMENTS`

## Pré-requisitos

O `exame.py` lê tudo de `config/parametros-porteiro.json` (T-054; `--config` muda o caminho) e não usa default fixo: alfa, N dos nulos, intervalo 13 a 39 e teto (recalculados pela binomial exata e conferidos contra o arquivo; se divergirem, erro), cenários de estresse, N e mínimo do poder, ε base e a fórmula `eps_poder_base * sqrt(max(1, kappa_hat))`, ε e máximo da cobertura, M (`tamanho.ciclos_primarios_sem_injecao`), n por ciclo e a calibração. Chave faltando é erro de saída 2: pare e peça ao `metodologo-reg`. Do arquivo vêm também os dois programas, em `exame_de_admissao_comandos.arquivo_simulador` e `arquivo_analisador` (caminhos relativos à raiz do repositório, sem `..`, terminados em `.py`: a mesma regra do validador e da abertura). **Quando o arquivo traz o caminho, `--simulador` e `--analisador` são recusados (saída 2).** Com o caminho ainda `null`, eles servem só para depurar: o relatório grava a origem (`insumos_do_analisador.origem_do_analisador`) e não abre lacre nenhum, porque a abertura só aceita relatórios com o `config_sha256` dos parâmetros selados e o `analisador_sha256` de `sha256_analisador`. O mesmo vale para `--config`, que muda o arquivo de parâmetros só para depurar.
- **arquivo do simulador** (`arquivo_simulador`): um arquivo Python que gera um experimento sintético completo (N cheio). Contrato fixo, argumentos posicionais: `simulador.py <semente> <eps> <saida> <cenario> <modelo> <kappa> <rho> <n_ciclos> <n_bits>`. `modelo` é IID, AR1 ou AR10; `kappa` é a variância de d em unidades de n/4; `rho` são as autocorrelações dos lags 1 a p separadas por vírgula; `n_ciclos` é M e `n_bits` os bits por ciclo. O gerador de referência do ruído calibrado é `exame.gerar_ar(m, kappa, rho, rng)`. Cenários: `calibrado_T060`, `A_ideal`, `B_inflada_4x`, `C_chamada_2x`, `D_estalos`, `E_deriva_ar09` e `F_bug_alvo_pares` (nomes de `analises/poder/regra_decisao_f1.py`);
- **arquivo do analisador** (`arquivo_analisador`): um arquivo Python que aplica a regra de decisão congelada (PM §3.6 e §3.9: Z_dec = S/√V_dec, com V_dec a maior das variâncias, e fronteira final Z_dec ≥ 2,576; a F1 não tem olhada). Contrato fixo, o mesmo da abertura (`exame_de_admissao_comandos.chamada_analisador`): `analisador.py <parametros> <assinatura> <dados> <saida_json>`. `parametros` é uma cópia somente-leitura dos bytes do arquivo de parâmetros que o exame leu (SHA-256 = `config_sha256`); `assinatura` é uma cópia somente-leitura de uma assinatura simulada no formato do drand (`round`, `randomness`, `signature`), com `round` = `trava_de_tempo.rodada_liberacao` (1 se ainda `null`, com aviso). O analisador grava um JSON com dois campos. `rejeita_nulo` é booleano: zona Sucesso no teste final. `zona` vale `Sucesso`, `Fracasso`, `Inconclusivo` ou `Invalido`. Um analisador em vários arquivos precisa de um arquivo único que os reúna;
- **não existe comando livre** (rodada 6). O exame monta a chamada: `[python do exame, "-I", <cópia do arquivo>, <argumentos posicionais>]`, com ambiente mínimo (só PATH e LANG) e diretório de trabalho privado. O `-I` tira PYTHONPATH, o site do usuário e o diretório do script do caminho de importação. O exame lê os bytes do arquivo UMA vez, calcula o SHA-256 desses bytes, grava os mesmos bytes numa cópia somente-leitura num diretório privado e executa a cópia, re-hasheada antes de cada execução. O hash que o relatório certifica é, portanto, o do que rodou. Se o original mudar durante o exame, a parte reprova (`analisador_mudou_no_meio`). Se `exame_de_admissao_comandos.sha256_analisador` (ou `sha256_simulador`) estiver preenchido, o hash dos bytes lidos tem de ser igual a ele, senão sai com 2 antes de rodar nada. `comando_analisador` e `comando_simulador` do arquivo de parâmetros são ignorados (só descrição, com aviso); `--sim-cmd` e `--ana-cmd` não existem.

Se faltar o arquivo de parâmetros, o simulador ou o analisador (T-063), ou se o analisador não gravar `zona`, responda "pré-requisito ausente: <qual>" e pare. Não improvise simulador nem analisador para o exame passar. Não há opção de linha de comando para mudar N, α, ε, κ̂ ou mínimos: mudar um deles é mudar o arquivo de parâmetros (e a versão dele).

## O que é o "ruído calibrado"

`A_ideal` **não** é o ruído calibrado: é d iid N(0,1), sem κ̂ e sem autocorrelação. O cenário calibrado (`exame_de_admissao.cenario_calibrado = calibrado_T060`, modelo em `modelo_ruido_calibrado`) é o ruído medido na calibração T-060, em unidades de √(n/4), em todos os braços de fonte física:
- **AR(1)** gaussiano estacionário, variância κ̂ (`calibracao.kappa_hat`) e coeficiente de lag 1 igual a `calibracao.rho_lag1_ic_sup` (o limite superior, o lado conservador);
- **AR(10)** gaussiano estacionário de Yule-Walker com as autocorrelações medidas (`autocorrelacao_d_entre_ciclos.rho`), variância κ̂ e o lag 1 trocado por `rho_lag1_ic_sup` quando isso mantém o processo estacionário, se o Ljung-Box sobre os resíduos do AR(1) rejeitar com `alfa_compat_ar1`. Quem decide é o `p_ljung_box_ar1` que a T-060 grava em `autocorrelacao_d_entre_ciclos` (9 graus de liberdade, `calibracao.teste_compat_ar1`); sem ele, o exame sai com 2 e não calcula nada por conta própria: com autocorrelações só até o lag 10 faltaria o lag 11 para o resíduo do lag 10, e a conta de 8 graus contrariaria o config.

O falso positivo, o poder e a cobertura rodam nesse cenário. O `A_ideal` roda também, como cenário nomeado, junto do estresse e com o mesmo teto de 39.

**Sem calibração, o exame não vale.** Se `kappa_hat`, `rho_lag1_ic_sup` ou `autocorrelacao_d_entre_ciclos` ainda forem `null` (a T-060 não aconteceu), o exame roda no `cenario_referencia` (`A_ideal`), imprime o aviso "NAO e o exame de admissao valido", grava `valido_para_admissao: false` no relatório e sai com **código 3** (passou nos critérios, mas não vale). Esse resultado serve para depurar o analisador, nunca como portão nem como pré-requisito do selo (PM §3.9). Só `valido_para_admissao: true` (saída 0) conta.

## As quatro partes (PM §3.8)

| Parte | Subcomando | Padrão | Critério |
|---|---|---|---|
| Falso positivo | `nulo` | 5.000 experimentos nulos, cenário calibrado `calibrado_T060` | Rejeições no intervalo binomial exato de 99% em α = 0,005: **13 a 39** |
| Estresse da variância | `estresse` | 5.000 nulos em cada cenário, de `B_inflada_4x` a `F_bug_alvo_pares`, mais o `A_ideal` como cenário nomeado | **Só o teto unilateral: ≤ 39** em cada cenário. A V_dec é conservadora de propósito, e rejeitar menos que α aqui não reprova |
| Poder | `poder` | 100 conjuntos com ε = 2,7 × 10⁻⁵ × √max(1, κ̂), injetados às cegas, no cenário calibrado | **≥ 95** cruzam a fronteira final (`rejeita_nulo`) |
| Cobertura do ε_sup | `cobertura` | 100 conjuntos com ε = 1,5 × 10⁻⁵, a escala do critério de fracasso | **No máximo 11** caem na zona Fracasso |

Força de cada critério (**conta própria**, binomial exata):
- nulo: reprova um falso positivo 2× acima de α em 94% das vezes;
- poder: com o poder esperado de 99%, um pipeline correto passa em 99,95% das vezes;
- cobertura: um pipeline correto (5% em Fracasso) reprova em 0,43% das vezes; um que joga 20% em Fracasso reprova em 98,7%.

## Passos

1. Crie dois diretórios temporários **fora do repositório** com `mktemp -d`, um para os dados e outro para a chave. A chave não pode ficar dentro do diretório dos dados: o script recusa.
2. Rode as partes pedidas nos argumentos (padrão: as quatro), cada uma com `--relatorio "resultados/exame-de-admissao/<AAAA-MM-DD>/<parte>.json"`:
   (sem `--simulador` nem `--analisador`: os arquivos vêm de `exame_de_admissao_comandos`; enquanto o caminho for `null`, o exame é só depuração e o relatório não serve à abertura)
   - `python3 "${CLAUDE_SKILL_DIR}/exame.py" nulo --dir "<tmp>/nulo"`
   - `python3 "${CLAUDE_SKILL_DIR}/exame.py" estresse --dir "<tmp>/estresse"`
   - `python3 "${CLAUDE_SKILL_DIR}/exame.py" poder --dir "<tmp>/poder" --dir-chave "<tmp-chave>/poder"`
   - `python3 "${CLAUDE_SKILL_DIR}/exame.py" cobertura --dir "<tmp>/cobertura" --dir-chave "<tmp-chave>/cobertura"`
3. **Não abra o diretório da chave.** Durante as análises a chave fica só na memória do exame; no disco há apenas o SHA-256 dela (`chave-exame.sha256`). O arquivo `chave-exame.json` é gravado depois da última análise. O diretório da chave tem de estar vazio.
4. Apague os diretórios temporários. Os dados simulados não vão para o repositório; só os relatórios JSON.
5. Devolva:
   - **passou** ou **reprovou**, para cada parte;
   - se o exame é **válido** (`valido_para_admissao`) e qual modelo de ruído rodou (`ruido`: AR1 ou AR10, κ̂, ρ; ou IID por falta de calibração, com o aviso);
   - os números: rejeições e o critério de cada cenário; quantos cruzaram no poder; quantos caíram em Fracasso na cobertura; as zonas `Invalido`, se houver;
   - o hash do analisador examinado;
   - o próximo passo. Se as quatro passaram **e o exame é válido**: `/selar` dos relatórios com `--tipo relatorio`, **antes** do selo do pré-registro e do início da coleta (é condição do portão de validade, PM §3.9; a `/abrir-lacre` recusa sem os quatro relatórios selados e amarrados aos parâmetros selados e ao analisador). Se alguma reprovou: o achado vai ao `analista-reg` para correção, e o exame inteiro roda de novo.

## Regras

- **Reprovou, reprovou.** Não rode de novo com outra semente para "ver se passa", nem mude N, α, ε ou κ̂ depois de ver o resultado. Repetir até passar é exatamente a parada opcional que o exame existe para pegar.
- O exame vale para **um** hash do analisador. Qualquer mudança no analisador exige o exame inteiro de novo.
- O κ̂ do poder é o do arquivo de parâmetros (o do pré-registro), não um valor escolhido depois de ver a calibração rodar.
- Saída 2 é erro de uso ou de parâmetro (falha alto), não é "reprovou": conserte e rode de novo, sem mudar nada que dependa do resultado.
- Não faça `git add` nem `commit`.

## Teste do examinador

`python3 "${CLAUDE_SKILL_DIR}/teste_exame.py"` confere o próprio exame com um simulador e analisadores de brinquedo na escala do N cheio (M = 8.467 ciclos), usando cópias do config real com a calibração e os N reduzidos. Cobre:
- ponta a ponta no cenário calibrado AR(1) com κ̂ = 1 e ρ = 0,2: analisador correto passa nas quatro partes; variância N/8 reprova no nulo; só V_bin reprova no estresse 4×; efeito pequeno demais reprova no poder; ε_sup estreito demais reprova na cobertura;
- cenário calibrado com κ̂ = 2: o analisador correto passa, o que ignora κ̂ reprova, o ε do poder sai 2,7 × 10⁻⁵ × √2 e o relatório traz o modelo de ruído;
- AR(10) escolhido quando o Ljung-Box rejeita o AR(1);
- sem calibração: roda no `A_ideal`, sai com 3 e marca `valido_para_admissao: false`; o config real de hoje cai nesse caso;
- entrada malformada (chave faltando, intervalo incoerente, `ic_sup[0]` divergente, fórmula de poder diferente, `olhadas` ≠ 0, arquivo ou comando ausente) falha alto com saída 2;
- o contrato fechado: o wrapper `mau.py bom.py` no config é ignorado (`mau.py` nunca roda; o hash certificado é o do `bom.py`); `--ana-cmd`, `--sim-cmd` e `env PYTHONPATH=... python3 bom.py` saem com 2; PYTHONPATH malicioso no ambiente do exame e módulo ao lado do analisador não chegam ao analisador (com controle: sem o `-I` o ataque funciona); arquivo trocado depois do hash (roda a cópia hasheada, e o original mudado reprova o exame de ponta a ponta); hash diferente de `sha256_analisador` ou de `sha256_simulador` sai com 2; ambiente mínimo, `-I` e quatro argumentos posicionais vistos de dentro do analisador; o caminho normal passa e certifica os hashes; com `arquivo_analisador` no config, `--analisador` sai com 2, e caminho com `..` também; o analisador recebe a cópia somente-leitura do config (SHA-256 = `config_sha256`) e a assinatura simulada; a chave da injeção cega não está no disco durante as análises;
- o modelo de ruído: Levinson-Durbin, geradores AR(1) e AR(10) com variância e autocorrelação certas, escolha pelo `p_ljung_box_ar1` (ausente = erro, sem cálculo próprio), estacionariedade.

Leva ~5 minutos. Rode o teste a cada mudança no `exame.py`.
