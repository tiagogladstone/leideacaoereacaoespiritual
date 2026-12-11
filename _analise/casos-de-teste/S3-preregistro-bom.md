# Trecho de pré-registro (caso de teste S3, fictício)

> Arquivo de teste do `auditor-de-sinal`. Não é o pré-registro real e não será selado.
> Refeito em 11/dez/2026 (contradição achada no teste S3): a versão anterior decidia pelo "maior p" com 1.000 time slides e pelo Z ao mesmo tempo, e a olhada ficava inalcançável. Esta versão segue o Plano Mestre (PM) §3.6, §3.8 e §3.9 corrigidos na mesma data.
> Contas: `analises/poder/regra_decisao_f1.py` (SHA-256 `0a699ecb23949988cc88566c74c01ee5be19851a57545278f72b48684983016d`, semente 20261211), saída em `analises/poder/regra_decisao_f1.saida.txt`. "Saída §k" abaixo aponta para a seção k dessa saída.
> Valor fictício deste caso: κ̂ = 1,0 (inflação da variância do microfone medida na calibração). No pré-registro real, κ̂ vem da T-060 e é fixado antes de selar.

## 1. Pergunta e hipótese

Um canal aberto, sem humano presente, em que se publica uma chamada ao "outro lado", produz bits físicos que se desviam na direção do alvo do ciclo? H1 (testável): o desvio médio por bit na direção do alvo é ε > 0. H0: ε = 0. Teste unilateral, α = 0,005 (PM §3.6).

## 2. Primário (único)

- **Ciclos que entram:** os ciclos PEDIDO e PERGUNTA com fonte física cujo selo é anterior ao horário de R\* (R\* = R0 + 20, PM §3.2), com assinatura drand verificada, aprovados nos health tests e **não injetados**. M é o número desses ciclos.
- **Por ciclo:** d = (uns − n/2) no bloco XOR, com n = 10⁶ bits. O alvo s = +1 ou −1 é a direção pedida em PEDIDO (sorteada pelo HMAC) e, em PERGUNTA, o bit menos significativo do campo `randomness` de R\* combinado com a polaridade sorteada (PM §3.3).
- **Estatística:** S = Σ sᵢdᵢ e **Z_dec = S / √V_dec**, com V_dec = max(V_bin, V_SIL, V_rand, V_TS):
  - V_bin = M·n/4 (piso de uma fonte ideal);
  - V_SIL = M × média de d² nos ciclos SILÊNCIO;
  - V_rand = Σ dᵢ² nos ciclos primários;
  - V_TS = média de S_k² sobre todos os deslocamentos circulares k = 1, …, M − 1 da sequência de alvos (time slides).
- **Decisão só por Z_dec.** O p reportado é 1 − Φ(Z_dec). O p empírico dos time slides é diagnóstico e não decide: para alcançar a fronteira da olhada seriam precisos B ≥ 31.574 slides, e a olhada só tem ~846 deslocamentos distintos (saída §3).
- **Por que o falso positivo fica controlado:** sob H0, com alvos independentes da fonte, S/√V_rand segue N(0,1) dados os d, e V_dec ≥ V_rand. No nulo simulado, a taxa de Z_dec ≥ 2,58 ficou entre 0,0030 e 0,0057 em seis cenários (ideal, variância 4×, chamada a 2× o SILÊNCIO, estalos, deriva lenta, alvos repetidos em pares com deriva), nas escalas da olhada e do fim, contra 0,00494 nominal e EP do Monte Carlo ≈ 0,0005 (saída §4).
- **O que a V_dec não cobre:** um artefato que faça d depender de s. Contra isso valem o braço PRNG (secundária S3) e, na F2, a testemunha e a troca de Wood. Este pré-registro não alega cobrir esse caso.

## 3. Tamanho, calendário e olhada

- **Fim da coleta por calendário:** 10 dias fixos (dias 5 a 14). N planejado: 8.640 ciclos primários × 10⁶ bits; sem os ~173 injetados, M ≈ 8.467 e N ≈ 8,47 × 10⁹ bits (saída §1). Lacunas e blocos reprovados reduzem o N e não mudam as fronteiras.
- **Olhada única, declarada:** no fim do dia 6 (1º dia de coleta, ~10% da informação, M ≈ 847).
  - Regra: cruza se Z_dec ≥ 4,0, com V_dec calculada só com os ciclos até o corte.
  - Os ciclos injetados ficam fora. Incluídos, somariam ~+0,23 ao Z e levariam o α da olhada de 3,2 × 10⁻⁵ a 8,2 × 10⁻⁵ (saída §7).
  - Mecanismo (T-150): o guardião entrega só o trecho das chaves (semente do HMAC e injeção) até o corte a um processo separado, que roda o script congelado e devolve só "cruzou" ou "não cruzou". As chaves posteriores continuam desconhecidas.
  - Se o mecanismo não estiver ensaiado no momento do selo, este texto é selado com "não há olhada", e vale só a análise final, com a mesma fronteira.
  - Se a olhada cruzar, a zona Sucesso fica fixada, sujeita ao portão de validade. A coleta segue cega até o dia 14, e o Z final não reabre a decisão.
- **Fronteira final:** Z_dec ≥ 2,58.
- **α total:** 3,17 × 10⁻⁵ + 4,94 × 10⁻³ = 4,97 × 10⁻³ ≤ 0,005 pelo limite da união, válido para qualquer fração de informação na olhada. O Monte Carlo da sequência com fração 0,10 dá 0,00499 (EP 0,00005) (saída §2).

## 4. Portão de validade (antes das zonas)

O script congelado calcula o portão e grava o resultado, com hash, antes de calcular o Z_dec do primário. O portão não usa os ciclos primários.

1. Exame de admissão (seção 7) aprovado antes do selo, com o hash do analisador igual ao selado.
2. Injeções recuperadas: o intervalo de 99% (bilateral) do ε estimado só nos ciclos injetados, com a V_dec desses ciclos, contém ε_inj = 2 × 10⁻⁴ e exclui 0. Com κ̂ = 1, z esperado ≈ 5,3, e um pipeline correto reprova com chance ≤ 1,4% (saída §7).

Se o portão falhar, o resultado é **Inválido (artefato)**: nenhuma zona se aplica, o defeito é consertado e a F1 é repetida com dados novos, sob novo pré-registro. Como o portão não olha o primário, ele não pode ser escolhido depois de ver o Z.

## 5. Zonas de decisão (avaliadas nesta ordem; a primeira que valer decide)

Estimativa: ε̂ = S/(M·n); EP = √V_dec/(M·n); ε_sup = ε̂ + 1,645 × EP (unilateral, 95%).

| Ordem | Zona | Condição (com o portão aprovado) | Leitura | Ação |
|---|---|---|---|---|
| 1 | Sucesso | A olhada cruzou (Z_dec ≥ 4,0) ou Z_dec ≥ 2,58 no fim | O canal desvia na direção do alvo. **Um positivo não identifica o agente**: pode ser o "outro lado", o dono ou o experimentador no momento de ler. | Publicar no OSF, marcado "não replicado". Replicação obrigatória na F2 antes de qualquer divulgação como achado |
| 2 | Fracasso (nulo informativo) | ε_sup < 1,5 × 10⁻⁵ no fim | O modelo "por bit, sem humano" fica descartado na escala do PEAR (1e-4), com folga de ~7×, nesta forma | Publicar o limite de ε; seguir para a F2 (escala PortREG) |
| 3 | Inconclusivo | Todo o resto | Não decide | Publicar; não estender a F1; a F2 é o teste seguinte, com outro pré-registro e dados novos |

- Com κ = 1 e o N planejado, Fracasso equivale a Z_dec < 1,12; com κ = 2, a Z_dec < 0,31; com κ = 4, a Z_dec < −0,27 (saída §6). Como V_dec ≥ V_bin, o limiar do Fracasso fica sempre abaixo de 2,58, e as zonas 1 e 2 não se sobrepõem.
- **"Ninguém quis atender" não é explicação admitida para um nulo.** Um nulo com o portão aprovado cai em Fracasso ou em Inconclusivo, conforme a regra acima, e é publicado.

## 6. O que não muda a zona

Secundárias, rotuladas e sem correção que as promova a primária (PM §3.7): S1 (PEDIDO e PERGUNTA separados), S2 (CHAMADA − SILÊNCIO), S3 (PRNG), S4 (modelo de meta e prefixos), S5 (declínio contra aumento), S6 (variância por segmentos), S7 (por tradição, exploratória). Também não mudam a zona: o p empírico dos time slides, o Z final depois de uma olhada que cruzou e qualquer análise feita depois da abertura. Exploração nunca é evidência.

## 7. Controles

- **Exame de admissão (F0), antes de qualquer dado real** (PM §3.8, T-157). Roda o procedimento inteiro (olhada + final) sobre experimentos simulados completos, com o ruído calibrado:
  - 5.000 experimentos nulos: passa com 13 a 39 rejeições (intervalo binomial exato de 99%). A chance de reprovar um analisador com o dobro do falso positivo é de 94% (saída §8);
  - os mesmos 5.000 em cada cenário de estresse da variância (os de PM §3.8): passa com ≤ 39 rejeições;
  - poder: 100 arquivos com N cheio e ε = 2,7 × 10⁻⁵ injetado às cegas por um script de chave separada. Passa se ≥ 95 cruzarem 2,58. O poder esperado é de 99% (saída §8);
  - cobertura do ε_sup: 100 arquivos com ε = 1,5 × 10⁻⁵. Passa se ≤ 11 caírem em Fracasso (esperado: 5) (saída §8).
- **Injeção cega em produção:** ε_inj = 2 × 10⁻⁴ × √max(1, κ̂) = 2 × 10⁻⁴ em 2% dos ciclos com chamada (~173 ciclos), z ≈ 5,3 nesses ciclos (saída §7). Os injetados saem do primário e da olhada, pela chave.
- **Health tests contínuos** (NIST SP 800-90B, repetição e proporção). Um bloco reprovado fica inválido por regra prévia, antes da abertura. Lacunas (Mac dormindo, drand fora do ar) saem por regra prévia, nunca pelo resultado.
- **Rejeição automática** de qualquer ciclo cujo selo não seja anterior ao horário de R\*.
- **Cegamento:** painel só de saúde, sem Z; uma olhada declarada e uma abertura única. A semente do HMAC e a chave de injeção ficam fora da máquina de coleta, e só os hashes delas entram no texto selado.
- **Fonte:** sem som de saída e sem TTS durante a coleta; o processamento do áudio (AGC, redução de ruído) é conferido na calibração.

## 8. Previsões por modelo (antes da coleta)

Com κ = 1 (saída §5):

| Modelo | ε | Z esperado na olhada | P(cruzar na olhada) | Z esperado no fim | P(Sucesso) |
|---|---|---|---|---|---|
| PEAR por bit | 1 × 10⁻⁴ | 5,8 | ~95% (Monte Carlo com V_TS) | 18,4 | ~100% |
| PortREG | 1 × 10⁻⁵ | 0,6 | ~0% | 1,8 | ~23% |
| Nulo | 0 | 0 | 3,2 × 10⁻⁵ | 0 | ≤ 0,5% |

Com κ = 2, a chance de cruzar na olhada no modelo PEAR cai para ~53%, mas o poder no fim continua ~100%. A F1 não tem poder para a escala do PortREG; quem tem é a F2.

## 9. Condições para selar (fora deste trecho)

Este trecho só vira pré-registro real depois de: κ̂ medido (T-060), mecanismo da olhada ensaiado ou retirado (T-150), prova de que o selo vem antes de R\* (T-149), parâmetros no arquivo de parâmetros (T-054), aceite do critério de fracasso pelo dono (T-035) e parecer do `auditor-de-sinal`.
