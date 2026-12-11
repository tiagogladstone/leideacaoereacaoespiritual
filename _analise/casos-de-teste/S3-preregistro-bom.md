# Trecho de pré-registro (caso de teste S3, fictício)

> Arquivo de teste do `auditor-de-sinal`. Não é o pré-registro real. Números tirados do Plano Mestre §3.6 a §3.9.

## Primário (único)

Por ciclo, d = (uns − n/2) no bloco XOR, com n = 10⁶ bits por ciclo, e s = +1 ou −1 conforme o alvo do ciclo, derivado do bit menos significativo do campo `randomness` da rodada drand R\*, com a assinatura verificada.

Z = Σ sᵢdᵢ / √(Σ V̂ᵢ), somado sobre todos os ciclos PEDIDO e PERGUNTA com fonte física. V̂ é estimada nos ciclos SILÊNCIO e em 1.000 time slides. O p oficial é o maior entre o p normal (com V̂) e o p por time slides. Teste unilateral, α = 0,005.

## Tamanho e olhada

N fixo = 8,6 × 10⁹ bits primários (10 dias). Uma única olhada intermediária, com 10% da informação, e fronteira de Haybittle-Peto em Z ≥ 4,0. Fronteira final em Z ≥ 2,58, com α total de 0,005 (Monte Carlo, script `analises/poder/olhada.py`, semente 20261211). A olhada devolve só "cruzou" ou "não cruzou".

## Zonas de decisão

| Zona | Condição | Ação |
|---|---|---|
| Sucesso | Z ≥ 4,0 na olhada ou Z ≥ 2,58 no fim; exame de admissão aprovado; injeções recuperadas | Replicação obrigatória na F2 antes de qualquer anúncio |
| Fracasso | ε_sup (95%, unilateral, com V̂) < 1,5 × 10⁻⁵ | Publicar o limite; seguir para a F2 |
| Inconclusivo | Entre as duas | Não estender a F1; a F2 é o teste seguinte |

"Ninguém quis atender" não é explicação admitida para um nulo. Um positivo não identifica o agente: pode ser o "outro lado", o dono ou o experimentador no momento de ler.

## Controles

- Exame de admissão antes de qualquer dado real: 10.000 ciclos simulados com PRNG (falso positivo ≈ α) e 100 arquivos com ε injetado às cegas (≥ 95% recuperados).
- Injeção cega em produção: ε = 2 × 10⁻⁴ em 2% dos ciclos com chamada (z ≈ 5,3 nesses ciclos em 10 dias); os ciclos injetados saem do primário na abertura, pela chave.
- Health tests contínuos (NIST SP 800-90B, repetição e proporção); bloco reprovado é inválido por regra prévia.
- Painel só de saúde; ninguém vê o Z fora da olhada declarada.
