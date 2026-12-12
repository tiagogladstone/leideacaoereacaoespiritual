# Bancel e Nelson (2008), o experimento de eventos do GCP: ficha

- **Referência:** Bancel, P.; Nelson, R. "The GCP Event Experiment: Design, Analytical Methods, Results". *Journal of Scientific Exploration* 22(3):309-333, 2008.
- **Licença:** JSE usa CC BY-NC (declarado em journalofscientificexploration.org/index.php/jse/about, acesso em 2026-12-11). Não comercial: vai para `local/`, não para `pd/`. Direitos "compartilhados com os autores".
- **Cópia local:** `fontes/ciencia/local/bancel-nelson-2008-jse-gcp-event-experiment.txt` (e `.pdf`). Fora do git.
- **Origem:** journalofscientificexploration.org/index.php/jse/article/view/123 (PDF `.../article/download/123/61`).
- **Verificação:** `[corpus]`, lido no arquivo local nesta sessão.

## Pontos relevantes (arquivo:linha do TXT local)
- **Linhas 25-29 e 61-64:** mais de 250 réplicas do protocolo desde 1998; **236 eventos** formais (os que atendem a critérios de estabilidade da rede e de definição de hipótese); resultado cumulativo "4.5 standard deviations" (p ≈ 3 x 10^-6); "secondary analyses show that the result is driven by correlations in the RNG network across global distances" (abstract).
- **Linhas 438-439:** ZTot = 4,55 (p = 3 x 10^-6, unicaudal): "This is the main result of the experiment".
- **Linhas 297-300:** os REGs são processados com **XOR** contra uma sequência conhecida de p = 0,5 para eliminar vieses; "The Mindsong and PEAR hardware designs include the XOR; it is applied in software to the output of the Orion device". Ponto-chave contra uma "força clássica sobre os bits": o próprio GCP descreve o XOR.
- **Linhas 556-558:** uma análise de variância usa 212 eventos (retirados 19 eventos de Ano Novo e 5 de duração muito longa).

## Para as perguntas do projeto
- (2)/(3) Registro formal antes da análise (predefinição da hipótese e do algoritmo por evento); checar se o TRNG do projeto usa XOR e declarar.

## Cuidados
- Os 7 sigma (≈ p 10^-12, cerca de 500 eventos até 2015) vistos em `ciencia.md` §6 vêm de Bancel 2017 `[via secundária]`, não deste artigo, que traz 4,5 sigma com 236 eventos (2008).
- O próprio analista principal (Bancel) concluiu depois que os dados não sustentam um campo de consciência global; ver `bancel-2017-gcp-seventeen-years-nelson-scargle.md`.
