# Trecho de pré-registro (caso de teste S3, fictício)

> Arquivo de teste do `auditor-de-sinal`. Não é o pré-registro real e não será selado.
> Refeito em 11/dez/2026 (contradição achada no teste S3): a versão anterior decidia pelo "maior p" com 1.000 time slides e pelo Z ao mesmo tempo, e a olhada ficava inalcançável. Esta versão segue o Plano Mestre (PM) §3.6, §3.8 e §3.9 corrigidos na mesma data.
> Corrigido de novo em 11/dez/2026 (rodada 1 da auditoria do S3): cegamento do log com chave do guardião e regra das lacunas (PM §7.1, §3.6), alvo na saída XOR, limite do braço PRNG, z da injeção com a V_dec, erro do Monte Carlo por cenário, chance de cada zona e publicação de todo resultado no OSF.
> Corrigido de novo em 11/dez/2026 (rodada 2 da auditoria do S3): integridade do injetor conferida na abertura, teto total de perdas de qualquer causa, drand só com falta no registro público, alvos de PERGUNTA conferidos por implementação independente e predeterminação declarada como dependente do código selado.
> Corrigido de novo em 11/dez/2026 (rodada 3 da auditoria do S3): bloco bruto legível só depois do selo (o descarte de ciclo depois de ver os bits não é limitado pelos tetos), saída XOR derivada do bruto pelo analisador, k_inj inteiro e tetos em contagem absoluta de ciclos do calendário.
> Corrigido de novo em 11/dez/2026 (rodada 4 da auditoria do S3): registros trancados com a trava de tempo do drand, sem guardião de chave (quem tivesse a chave faria o descarte preditivo); estatística T do descarte preditivo, rodada de liberação e cobertura de carimbo no portão; fsync e cópia redundante do bloco antes do selo; contagem das tentativas depois de um Inválido; fórmula única de k_inj.
> Corrigido de novo em 11/dez/2026 (rodada 5 da auditoria do S3): sem olhada intermediária (T-150 resolvida assim; o α inteiro vai para a fronteira final, Z_dec ≥ 2,576), T com os PERGUNTA perdidos e d_prev só da fonte física, teto de ciclos com lacre e sem registro de sorteio, fsync do log com regra de recuperação e cópia redundante noutro dispositivo físico.
> Contas: `analises/poder/regra_decisao_f1.py` (SHA-256 `0bff38e6fe6fd61bb3d14e50d0bce26549eb920f11d11fd7d3fa7ef5dd061b67`, semente 20261211), saída em `analises/poder/regra_decisao_f1.saida.txt`. "Saída §k" abaixo aponta para a seção k dessa saída.
> Valor fictício deste caso: κ̂ = 1,0 (inflação da variância do microfone medida na calibração), logo k_inj = round(200 × √max(1, κ̂)) = 200 (saída §7). No pré-registro real, κ̂ vem da T-060, e κ̂ e k_inj são fixados antes de selar.

## 1. Pergunta e hipótese

Um canal aberto, sem humano presente, em que se publica uma chamada ao "outro lado", produz bits que se desviam na direção do alvo do ciclo? H1 (testável): o desvio médio por bit **da saída XOR** (bits do microfone com máscara alternada 1010…, como no REG do PEAR) na direção do alvo é ε > 0. H0: ε = 0. Teste unilateral, α = 0,005 (PM §3.6).

Um viés uniforme no bit bruto, na direção do alvo, se cancela no XOR, porque metade das posições inverte o bit. Esse efeito **não é testado pelo primário, por construção**; o bloco bruto entra só na secundária S8.

## 2. Primário (único)

- **Ciclos que entram:** os ciclos PEDIDO e PERGUNTA com fonte física cujo selo é anterior ao horário de R\* (R\* = R0 + 20, PM §3.2), com assinatura drand verificada, aprovados nos health tests e **não injetados**. M é o número desses ciclos. A validade de cada ciclo (health tests e horário do selo) fica fixada no selo; depois do selo, nenhuma causa tira o ciclo do primário.
- **Por ciclo:** d = (uns − n/2) na saída XOR, com n = 10⁶ bits. O analisador deriva a saída XOR do bloco bruto selado, xᵢ = bᵢ ⊕ mᵢ com mᵢ = 1 nas posições pares (contando de 0), e não lê nenhum arquivo XOR; o daemon não grava bloco XOR. O alvo s = +1 ou −1 é a direção pedida em PEDIDO (sorteada pelo daemon e gravada só cifrada, seção 7) e, em PERGUNTA, o bit menos significativo do campo `randomness` de R\* combinado com a polaridade sorteada (PM §3.3).
- **Estatística:** S = Σ sᵢdᵢ e **Z_dec = S / √V_dec**, com V_dec = max(V_bin, V_SIL, V_rand, V_TS):
  - V_bin = M·n/4 (piso de uma fonte ideal);
  - V_SIL = M × média de d² nos ciclos SILÊNCIO;
  - V_rand = Σ dᵢ² nos ciclos primários;
  - V_TS = média de S_k² sobre todos os deslocamentos circulares k = 1, …, M − 1 da sequência de alvos (time slides).
- **Decisão só por Z_dec.** O p reportado é 1 − Φ(Z_dec). O p empírico dos time slides é diagnóstico e não decide: um erro padrão relativo de 10% no p da fronteira final pede ~19.910 slides, e o fim só tem ~8.466 deslocamentos distintos (saída §3).
- **Por que o falso positivo fica controlado:** sob H0, com alvos independentes da fonte, S/√V_rand segue N(0,1) dados os d, e V_dec ≥ V_rand. No nulo simulado, a taxa de Z_dec ≥ 2,576 ficou entre 0,0030 e 0,0058 em seis cenários, contra 0,00500 nominal (saída §4). O erro do Monte Carlo muda por cenário:
  - ideal, variância 4×, chamada a 2× o SILÊNCIO, estalos e deriva lenta: na escala reduzida de 1 dia (M ≈ 847; 100.000 experimentos, EP ≈ 0,0002; só teste da estatística, a F1 não decide em 1 dia) e na do fim (20.000, EP ≈ 0,0005);
  - alvos repetidos em pares com deriva, o único cenário em que a V_TS pesa: **só na escala de 1 dia**, com 3.000 experimentos (EP ≈ 0,0013). Na escala do fim, quem o roda é o exame de admissão (seção 7), com FFT.
- **O que a V_dec não cobre:** um artefato que faça d depender de s. O braço PRNG (secundária S3) cobre só artefatos de software e de análise, porque os bits dele não passam pelo microfone. Um acoplamento máquina → microfone que dependa de s (CPU, disco, escrita do texto) só existe em PEDIDO, onde s está na máquina durante a geração; em PERGUNTA, s depende de R\*, que ainda não existe. A F1 não distingue esse acoplamento de um efeito em PEDIDO (zona Sucesso); quem distingue são a testemunha, a troca de Wood e a segunda máquina da F2.

## 3. Tamanho, calendário e fronteira

- **Fim da coleta por calendário:** 10 dias fixos (dias 5 a 14). N planejado: 8.640 ciclos primários × 10⁶ bits; sem os ~173 injetados, M ≈ 8.467 e N ≈ 8,47 × 10⁹ bits (saída §1). Lacunas e blocos reprovados reduzem o N e não mudam as fronteiras, dentro dos tetos da regra abaixo.
- **Regra das lacunas (PM §3.6):** a unidade é o **ciclo do calendário** (1 por minuto, de qualquer braço; 14.400 no plano), e os tetos são contagens fixas, contadas no log sem decifrar nada.
  - **perda** é todo ciclo do calendário que não vira ciclo válido, por qualquer causa. Só não conta em teto nenhum a falta de rodadas no registro público do drand;
  - **lacuna** é a perda com causa automática registrada: health test reprovado, queda de energia ou pane (no log do sistema), drand fora do ar **só com a falta no registro público do drand**. Rede local fora (Wi-Fi, roteador) é desvio;
  - **desvio** é qualquer outra perda: fica registrado e reportado, e a coleta é retomada e vai até o fim do dia 14;
  - mais de **144 desvios** (2,4 h) **ou** mais de **720 perdas** de qualquer causa (12 h) tornam o resultado **Inválido (desvio)** (seção 4). O teto total não depende da causa registrada, então uma parada disfarçada de automática também conta;
  - motivo: espiar o Z e parar seria parada opcional. Com 10 espiadas diárias, o α iria a ~0,024 (saída §9). Com a trava de tempo (seção 7) e sem olhada, **ninguém conhece o s de um ciclo durante a coleta**, então ninguém calcula o Z corrente nem decide perder um ciclo conforme s·d. Para quem quebrasse a trava (conluio da League of Entropy ou instrumentação do daemon), os tetos só limitam o ganho se d for independente entre ciclos: aí o pior caso, espiando a cada ciclo, fica em ~0,0066 com paradas que aparecem como desvio e em ~0,0091 com paradas disfarçadas de causa automática até o teto total, com as perdas concentradas nos braços primários (saída §9);
  - o teto **não** limita:
    - o descarte de um ciclo decidido depois de ver os bits dele, ou feito apagando ciclos já selados: quem conhece o s tira os PEDIDO com s·d < 0, e no nulo 86 descartes dão P(Z_dec ≥ 2,576) ≈ 0,34, 200 dão ≈ 0,97 e 432 dão ≈ 1,00, todos dentro dos tetos (saída §12). Fecham isso a ordem do ciclo (bloco legível só depois do selo) e a cobertura de carimbo (seção 4, item 9);
    - o descarte **preditivo**: quem conhece s no início do ciclo (PEDIDO ou PERGUNTA) e o d do último ciclo selado interrompe o ciclo antes do selo quando s·d_prev < −t, sem ver os bits dele. Com deriva entre ciclos (AR(1) por minuto, ρ = 0,05 / 0,1 / 0,2 / 0,9, simulada no calendário inteiro), o nulo cruza 2,576 em ≈ 0,012 / 0,004 / 0,020 / 0,73 das vezes com 144 perdas e em ≈ 0,015 / 0,041 / 0,22 / 1,00 com 720 (saída §12). Feito só em PERGUNTA, o mesmo ataque escapava do T da rodada 4, que somava só PEDIDO (P(|T_ped| ≥ 3) = 0 nessas linhas); o T atual o pega. A barreira é a trava de tempo; a rede de segurança é o item 7 do portão, que reprovou todos esses ataques, nos dois braços. Um atacante que conhece o portão ainda chega a ≈ 0,079 com ρ = 0,9 e 720 perdas numa heurística (teto aproximado ≈ 0,19), e a ≤ 0,010 com ρ ≤ 0,2 (saída §12). A autocorrelação de d entre ciclos vem da T-060.
- **Sem olhada intermediária** (T-150, resolvida assim): todo registro é trancado para R_fim (seção 7), e ninguém conhece o Z de nenhum ciclo antes da abertura. Uma olhada pode voltar na F2, com desenho e gasto de α próprios.
- **Fronteira final:** Z_dec ≥ 2,576.
- **α:** o α inteiro vai para o teste final. P(Z ≥ 2,576) = 4,998 × 10⁻³ ≤ 0,005; 2,576 é o menor valor com três casas que respeita o α (z exato 2,5758). O Monte Carlo do teste único dá 0,00493 (EP 0,00005) (saída §2).

## 4. Portão de validade (antes das zonas)

O script congelado calcula o portão e grava o resultado, com hash, antes de calcular o Z_dec do primário. O portão não calcula S nem Z do primário.

1. Exame de admissão (seção 7) aprovado antes do selo, com o hash do analisador igual ao selado.
2. Injetor só nos marcados: em todo ciclo não marcado, a contagem de bits alterados do registro de fim de ciclo é 0 e o hash do bruto antes do injetor é igual ao do bloco bruto gravado; em todo marcado, a contagem é exatamente k_inj = 200 e os dois hashes diferem. Um único ciclo fora disso reprova. Como o primário usa a saída XOR derivada do bruto, esse controle cobre o único caminho dos bits. Motivo: um injetor que mexesse em todo PEDIDO e marcasse só os sorteados daria Z_dec ≈ 17 no fim, e 596 ciclos assim (14% dos PEDIDO não marcados) bastariam para Z_dec ≥ 2,576; o item 4 não vê isso, porque olha só os marcados (saída §11).
3. Alvos conferidos: um script separado, que não importa código do analisador, recalcula R\* e o alvo de cada ciclo primário (em PERGUNTA, LSB(`randomness` de R\*) ⊕ polaridade) a partir dos registros decifrados e das rodadas drand, e o resultado tem de bater 100% com os alvos do analisador.
4. Injeções recuperadas: o intervalo de 99% (bilateral) do ε estimado só nos ciclos injetados, com a V_dec desses ciclos, contém ε_inj = 2 × 10⁻⁴ e exclui 0. A V_dec desses ciclos inclui o próprio efeito injetado (fator 1,077), então o z esperado é ≈ 4,9 (4,8 no Monte Carlo), e um pipeline correto reprova com chance ≤ 1,2% pela aproximação normal (0,5% a 0,7% no Monte Carlo) (saída §7).
5. Todo ciclo selado tem o seu bloco, e a cadeia verifica: para cada selo, pelo menos uma das duas cópias do bloco bruto existe, decifra com a chave efêmera do selo e tem o SHA-256 selado; a cadeia do log verifica de ponta a ponta, e um registro final incompleto truncado pela regra de recuperação (seção 7) não reprova. O bloco e a cópia redundante, esta noutro dispositivo físico, são gravados (cifrados) e confirmados no disco, com fsync do arquivo e do diretório, antes do selo (no macOS, com F_FULLFSYNC, porque o fsync comum não esvazia o cache do disco); o log recebe fsync depois de cada registro; e o teste de aceite exige zero selo sem bloco e cadeia verificável em 60 cortes de energia reais (seção 7). Uma queda de energia honesta, então, não deveria deixar selo sem bloco; o teste limita essa chance, não a zera: com zero falhas em 60 cortes, o limite superior é 0,049 por corte, e com 5 cortes reais na coleta P(algum selo sem bloco) ≤ 0,221 (saída §13).
6. Perdas dentro dos tetos: ≤ 144 desvios e ≤ 720 perdas totais, em ciclos do calendário (seção 3); e ≤ 5 ciclos do calendário com lacre e sem registro de sorteio. Essa janela dura milissegundos num daemon honesto, e é a única perda que o T não vê. Com 5 perdas assim escolhidas por s·d_prev, o ganho esperado em Z é ~0,17 com ρ = 0,9, e o nulo cruza 2,576 em ≈ 0,010 das vezes (Monte Carlo); com 100 interrupções honestas e uma janela de 1 s, passar de 5 tem chance de ~0,007 (saída §14). Teto proposto pelo `metodologo-reg`; o dono decide (T-054).
7. Sem descarte preditivo: T = Σ s_c·d_prev(c) / √(Σ d_prev(c)²) sobre os ciclos primários perdidos que têm registro de sorteio, PEDIDO não marcados e PERGUNTA (sem selo, selo tarde ou health test reprovado). Em PERGUNTA, s_c = LSB(`randomness` de R\*) ⊕ polaridade, calculável na abertura, porque R0 está no lacre e a polaridade no registro. d_prev(c) é o d da saída XOR do último ciclo selado **da fonte física** (PEDIDO, PERGUNTA ou SILÊNCIO; o PRNG fica fora) antes de c. |T| ≥ 3 reprova. Com perdas independentes de s, P(|T| ≥ 3) = 0,0027 (≤ 0,022 pelo limite de Hoeffding, para qualquer número de perdas); no Monte Carlo, ≤ 0,002 com 10, 144 e 720 perdas e ρ = 0 ou 0,9 (saída §12). O T usa só os ciclos perdidos e passa se não houver primário perdido com registro de sorteio. **O T só vê perdas posteriores à gravação do registro de sorteio**; as anteriores ficam com o teto do item 6.
8. Rodada de liberação certa: todo registro (de sorteio e de fim de ciclo) está trancado para R_fim; um registro trancado para outra rodada reprova.
9. Cobertura de carimbo: todo ciclo selado está coberto por uma cabeça da cadeia com atestação do OpenTimestamps num bloco do Bitcoin anterior a R_fim, com a folga fixada na T-054. Motivo: depois da liberação o s fica público, e reescrever o log tirando os PEDIDO com s·d < 0 fabricaria um positivo (saída §12).

Se o portão falhar, o resultado é **Inválido (artefato)** (itens 1 a 5 e 7 a 9) ou **Inválido (desvio)** (item 6): nenhuma zona se aplica, o relatório do portão é publicado no OSF, o defeito é consertado e a F1 é repetida com dados novos, sob novo pré-registro. O portão não calcula S nem Z do primário, e, com a trava de tempo e sem olhada, ninguém conhece o Z de nenhum ciclo antes da abertura, então ninguém escolhe o Inválido depois de ver o Z. Quem quebrasse a trava (conluio da League of Entropy, instrumentação do daemon) poderia provocar um Inválido e repetir a F1. Por isso **toda F1 repetida depois de um Inválido é relatada com a contagem das tentativas anteriores** (cada uma com o motivo), e essa contagem entra no rótulo "não replicado" de um positivo.

## 5. Zonas de decisão (avaliadas nesta ordem; a primeira que valer decide)

Estimativa: ε̂ = S/(M·n); EP = √V_dec/(M·n); ε_sup = ε̂ + 1,645 × EP (unilateral, 95%).

| Ordem | Zona | Condição (com o portão aprovado) | Leitura | Ação |
|---|---|---|---|---|
| 1 | Sucesso | Z_dec ≥ 2,576 no fim | O canal desvia na direção do alvo, na saída XOR. **Um positivo não identifica o agente**: pode ser o "outro lado", o dono ou o experimentador no momento de ler. **Um positivo que venha só de PEDIDO (S1), com PERGUNTA nula, é compatível com um artefato da máquina que dependa de s, e a F1 não distingue esse caso.** | Publicar no OSF, rotulado "não replicado". Nenhum anúncio de efeito (README, divulgação) antes da replicação, que é obrigatória na F2 |
| 2 | Fracasso (nulo informativo) | ε_sup < 1,5 × 10⁻⁵ no fim | O modelo "por bit, sem humano" fica descartado na escala do PEAR (1e-4), **na saída XOR**, com folga de ~7×, nesta forma. Um efeito uniforme no bit bruto não foi testado (seção 1) | Publicar no OSF o limite de ε; seguir para a F2 (escala PortREG) |
| 3 | Inconclusivo | Todo o resto | Não decide | Publicar no OSF; não estender a F1; a F2 é o teste seguinte, com outro pré-registro e dados novos |

- Com κ = 1 e o N planejado, Fracasso equivale a Z_dec < 1,12; com κ = 2, a Z_dec < 0,31; com κ = 4, a Z_dec < −0,27 (saída §6). Como V_dec ≥ V_bin, o limiar do Fracasso fica sempre abaixo de 2,576, e as zonas 1 e 2 não se sobrepõem.
- **"Ninguém quis atender" não é explicação admitida para um nulo.** Um nulo com o portão aprovado cai em Fracasso ou em Inconclusivo, conforme a regra acima, e é publicado.
- **Todo resultado se publica no OSF**, inclusive o nulo e o Inválido (regra 6 do `CLAUDE.md`).

## 6. O que não muda a zona

Secundárias, rotuladas e sem correção que as promova a primária (PM §3.7): S1 (PEDIDO e PERGUNTA separados), S2 (CHAMADA − SILÊNCIO), S3 (PRNG), S4 (modelo de meta e prefixos), S5 (declínio contra aumento), S6 (variância por segmentos), S7 (por tradição, exploratória), S8 (a mesma soma no bloco bruto, com d centrado pela média do SILÊNCIO). Também não mudam a zona: o p empírico dos time slides e qualquer análise feita depois da abertura. Exploração nunca é evidência.

## 7. Controles

- **Exame de admissão (F0), antes de qualquer dado real** (PM §3.8, T-157). Roda o procedimento inteiro (o teste final; não há olhada) sobre experimentos simulados completos, com o ruído calibrado:
  - 5.000 experimentos nulos: passa com 13 a 39 rejeições (intervalo binomial exato de 99%). A chance de reprovar um analisador com o dobro do falso positivo é de 94% (saída §8);
  - os mesmos 5.000 em cada cenário de estresse da variância (os de PM §3.8): passa com ≤ 39 rejeições;
  - poder: 100 arquivos com N cheio e ε = 2,7 × 10⁻⁵ injetado às cegas por um script de chave separada. Passa se ≥ 95 cruzarem 2,576. O poder esperado é de 99% (saída §8);
  - cobertura do ε_sup: 100 arquivos com ε = 1,5 × 10⁻⁵. Passa se ≤ 11 caírem em Fracasso (esperado: 5) (saída §8);
  - referência do alvo de PERGUNTA: uma lista fixa de rodadas públicas reais do quicknet, com o alvo esperado nas duas polaridades calculado por uma implementação separada (que não importa código do analisador nem do simulador) ou conferido à mão. Passa só com 100% dos alvos e das rodadas R\* reproduzidos. Os testes com arquivos simulados não pegam um erro de derivação que simulador e analisador compartilhem.
- **Injeção cega em produção, na coleta (PM §7.1 item 5):** dentro do daemon, no bit bruto, antes do hash, da cifragem do bloco e do selo, só em ciclos PEDIDO (o único braço em que s é conhecido na geração): ε_inj = 2 × 10⁻⁴ × √max(1, κ̂) = 2 × 10⁻⁴ em ~4% dos PEDIDO (~173 ciclos, 2% dos primários planejados), invertendo exatamente k_inj = round(200 × √max(1, κ̂)) = 200 bits brutos por ciclo injetado, nas posições em que a saída XOR (calculada com a mesma função do analisador) discorda de s. z ≈ 4,9 nesses ciclos com a V_dec (saída §7). A marca de injeção existe só no registro trancado; os injetados saem do primário por ela. Em todo ciclo, o daemon grava num registro trancado de fim de ciclo, de tamanho fixo, a contagem de bits alterados medida nos buffers, popcount(bruto antes ⊕ bruto depois do injetor), e o hash do bruto antes do injetor, conferidos na abertura (seção 4, item 2). Antes do selo, o daemon passa por um teste de ponta a ponta com fonte de fixture e rodada de liberação de teste já publicada: bruto idêntico bit a bit nos não marcados, exatamente k_inj inversões na direção de s nos marcados, conferida na saída XOR derivada do bruto pela função do analisador, fração de marcados compatível com 4% (PM §7.1 item 9). O caminho do alvo de PERGUNTA **não** é coberto pela injeção: cobrem-no a referência com rodadas reais no exame de admissão e a conferência independente dos alvos na abertura (seção 4, item 3).
- **Health tests contínuos** (NIST SP 800-90B, repetição e proporção). Um bloco reprovado fica inválido por regra prévia, antes da abertura. Lacunas com causa automática saem por regra prévia, nunca pelo resultado; paradas sem causa são desvios, com teto de 144 ciclos do calendário, e as perdas de qualquer causa têm teto total de 720 (seção 3). O resultado dos health tests entra no selo e não muda depois.
- **Rejeição automática** de qualquer ciclo cujo selo não seja anterior ao horário de R\*.
- **Cegamento do log (PM §7.1, T-156):**
  - não há semente secreta na máquina. O daemon sorteia condição, direção ou polaridade, texto e marca de injeção com o gerador criptográfico do sistema, antes de abrir o stream de áudio e sem ler nada da fonte; o sorteio de um ciclo nunca é refeito;
  - **trava de tempo, sem chave na casa:** no log entram só o registro do ciclo, de tamanho fixo, trancado com a trava de tempo do drand (tlock, quicknet) para a única rodada de liberação, R_fim (fim do dia 14 + F_ots), e o compromisso SHA-256(registro ‖ nonce), antes de qualquer bit e antes de R\*. O registro de fim de ciclo é trancado da mesma forma. Ninguém tem a chave: o registro só decifra com a assinatura da rodada, que a rede drand publica no horário dela. Cadeia, chave pública da quicknet e R_fim entram no texto selado. O texto da chamada fica em claro só na memória do daemon durante a geração;
  - **ordem de gravação dos bits:** o bloco bruto, já com a injeção, é cifrado com uma chave efêmera do ciclo (só na memória) e gravado com fsync do arquivo e do diretório (F_FULLFSYNC no macOS); uma cópia redundante vai para outro dispositivo físico (outra partição do mesmo SSD não conta), também com fsync; só depois entra no log, num único registro, o selo: hash do bruto, health tests, registro trancado de fim de ciclo e a chave efêmera em claro, antes de R\*. Antes do selo, nada derivado dos bits do ciclo é legível fora da memória do daemon; uma interrupção nessa janela não vê os bits e é perda comum;
  - **persistência do log:** fsync (F_FULLFSYNC no macOS) depois de cada registro (lacre, registro de sorteio, selo). Regra de recuperação fixada antes: no reinício, o daemon trunca só o registro final incompleto, grava um registro de recuperação com o hash do trecho truncado e a hora, e o ciclo vira perda comum; uma quebra da cadeia em outro ponto reprova o portão (seção 4, item 5);
  - ficam em claro, depois do selo de cada ciclo, o bloco bruto, os hashes, os selos, a saúde da fonte e a rodada de liberação de cada registro. Sem s, eles não dão S;
  - painel só de saúde, sem Z; nenhuma olhada e uma abertura única, depois de R_fim, que qualquer um com o log e a assinatura pública de R_fim refaz;
  - teste de aceite antes do selo (PM §7.1 item 9): confidencialidade (inclusive: todo registro aponta para R_fim e não decifra antes dela; com o daemon interrompido em instantes sorteados da geração, nada legível dos bits do ciclo não selado), persistência (60 cortes de energia reais sorteados entre a gravação do bloco e 5 s depois do selo, com zero selo sem bloco e cadeia verificável depois de cada reinício; com zero falhas, o limite superior de 95% por corte é 0,049, saída §13), injetor de ponta a ponta (acima) e predeterminação: com `os.urandom` fixo, duas fixtures de áudio diferentes dão os mesmos sorteios, e o registro do sorteio vem antes da abertura do stream;
  - não cobre:
    - um processo que instrumente o daemon durante a geração, onde o s existe em claro. Contra isso valem o hash do código do daemon, selado e conferido na abertura, e o item 7 do portão, que só vê perdas posteriores à gravação do registro de sorteio; quem matasse o ciclo antes dessa gravação esbarra só no teto do item 6 (≤ 5 ciclos com lacre e sem registro);
    - **a predeterminação depende do código selado.** Sem semente comprometida, a abertura não recalcula o sorteio; a ordem "registro antes dos bits" vale pela ordem do log que o próprio daemon escreve, e o OpenTimestamps não resolve segundos (T-149). Um sorteio feito depois da leitura, que reaproveite buffer de áudio ou que seja refeito conforme d e s faria s depender de d. Só o teste de predeterminação e o hash do código cobrem isso; não há conferência na abertura;
    - o conluio de pelo menos t nós da League of Entropy (12 de 22 no lançamento da quicknet, em out/2023; o valor atual é conferido antes de selar), que decifraria cedo sem rastro. Os números do que isso permitiria estão na seção 3 e na saída §9 e §12;
    - o fim da rede drand antes da liberação: os registros não decifram, e o resultado é Inválido (artefato), publicado. Isso não fabrica sinal;
- **Fonte:** sem som de saída e sem TTS durante a coleta; o processamento do áudio (AGC, redução de ruído) é conferido na calibração.

## 8. Previsões por modelo (antes da coleta)

Com κ = 1 (saída §5):

| Modelo | ε | Z esperado no fim | P(Sucesso) |
|---|---|---|---|
| PEAR por bit | 1 × 10⁻⁴ | 18,4 | ~100% |
| Na fronteira do Fracasso | 1,5 × 10⁻⁵ | 2,8 | 57% |
| PortREG | 1 × 10⁻⁵ | 1,8 | 23% |
| Nulo | 0 | 0 | ≤ 0,5% (4,998 × 10⁻³) |

Com κ = 2 e κ = 4, o poder no modelo PEAR continua ~100% (Z ≈ 13,0 e 9,2), e no PortREG cai para 10% e 5%. A F1 não tem poder para a escala do PortREG; quem tem é a F2.

Chance de cada zona, por modelo e por κ, com o portão aprovado (aproximação normal com o EP da V_dec; saída §10). Cada célula traz Sucesso / Fracasso / Inconclusivo:

| Modelo | κ = 1 | κ = 2 | κ = 4 |
|---|---|---|---|
| Nulo (ε = 0) | 0,5% / 87% / 13% | 0,5% / 62% / 37% | 0,5% / 40% / 60% |
| PortREG (ε = 1 × 10⁻⁵) | 23% / 23% / 54% | 10% / 16% / 74% | 5% / 12% / 83% |
| Na fronteira do Fracasso (ε = 1,5 × 10⁻⁵) | 57% / 5% / 38% | 27% / 5% / 68% | 12% / 5% / 83% |
| PEAR (ε = 1 × 10⁻⁴) | ~100% / 0 / 0 | ~100% / 0 / 0 | ~100% / 0 / 0 |

Com κ = 4, 60% dos nulos verdadeiros caem em Inconclusivo. O dono aceita o critério de fracasso (T-035) sabendo disso. Um ε real na escala do PortREG cai em Fracasso em 12% a 23% das vezes, e isso está certo: o Fracasso só descarta ε ≥ 1,5 × 10⁻⁵.

## 9. Condições para selar (fora deste trecho)

Este trecho só vira pré-registro real depois de: κ̂ e a autocorrelação de d entre ciclos medidos (T-060), **cegamento do log e injetor implementados e aprovados nas quatro partes do teste de aceite (confidencialidade, persistência, injetor de ponta a ponta e predeterminação; T-156, T-062, T-058, PM §7.1 item 9)**, teste de referência do alvo de PERGUNTA no exame de admissão (T-064), tetos de perda e limiar do T confirmados pelo dono (T-054), adoção da trava de tempo confirmada pelo dono, com cadeia, chave pública da quicknet copiada da API do drand e conferida, rodada R_fim definida e o limiar atual da League conferido (T-042), interoperabilidade entre `tle` e `tlock-js` testada (T-156), F_FULLFSYNC conferido no Mac real, no disco interno e no dispositivo da cópia (T-059), folga F_ots e folga do horário dos blocos medidas (T-149), prova de que o selo vem antes de R\* (T-149), teto de ciclos com lacre e sem registro de sorteio confirmado pelo dono e duração da janela medida (T-054, T-058), parâmetros no arquivo de parâmetros (T-054), aceite do critério de fracasso pelo dono (T-035) e parecer do `auditor-de-sinal`.
