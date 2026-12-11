# Weber (1969) e o caso das ondas gravitacionais "detectadas": ficha

- **Referência:** Weber, J. "Evidence for Discovery of Gravitational Radiation". *Physical Review Letters* 22(24):1320-1324, 1969. doi:10.1103/PhysRevLett.22.1320 (conferido no Crossref: título, volume, páginas, ano).
- **Licença:** protegida; o Crossref registra a licença padrão do APS (`aps-default-license`). Weber morreu em 2000 (Brasil só em 2071). Só ficha no git.
- **Cópia local:** nenhuma. **Lacuna do corpus.** Não tentei baixar (paywall do APS).
- **Verificação:** `[via secundária]`, de `_analise/intersecoes/ideias-rejeitadas-que-venceram.md` (linha 27 e referências), que se apoia na Wikipedia ("Joseph Weber"), em GWOSC, em Fairhurst (2012) e em Collins (1981; *Gravity's Shadow*, 2004). Não li Weber, Garwin, Billing nem Douglass.

## Pontos relevantes (como o projeto os usa)
- Weber anunciou detecção em 1969 com barras de alumínio; Garwin (IBM) construiu detector parecido e viu 1 pulso em 6 meses; o grupo de Billing (Max Planck, 1972) não viu nada; **Douglass achou erro no programa de análise de Weber** que fazia "sinal" surgir do ruído (`ideias-rejeitadas-que-venceram.md:27`). [As referências primárias de Garwin, Billing e Douglass não foram confirmadas nesta pesquisa.]
- Contraste: o LIGO venceu com dois detectores, forma de onda prevista, falso alarme quantificado por deslocamento de tempo e injeções de teste (ver `ligo-injecao-cega-e-time-slides.md` e `pd/ligo-2016-prl-116-061102-gw150914.txt:20-21, 255`).
- Lição do projeto: o `analise_dados.py` do projeto fabricava Z de −5 a −40 em dados aleatórios; sem injeção cega, bug assim vira "descoberta" (`ideias-rejeitadas-que-venceram.md:88`).

## Para as perguntas do projeto
- (P9) Exame de admissão do pipeline com sinal falso injetado às cegas antes de qualquer dado real.

## Cuidados
- "Erro de programa do Weber" é relato de terceiros aqui; antes de usar como afirmação, ler Douglass e Collins.
