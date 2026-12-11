# LIGO: deslocamento de tempo, canais de ambiente e injeção cega: ficha

- **Referências:**
  - Abbott, B. P. et al. "Observation of Gravitational Waves from a Binary Black Hole Merger". *Phys. Rev. Lett.* 116, 061102 (2016). CC BY 3.0. **No corpus:** `pd/ligo-2016-prl-116-061102-gw150914.txt`.
  - Abbott, B. P. et al. "Characterization of transient noise in Advanced LIGO relevant to gravitational wave signal GW150914". *Class. Quantum Grav.* 33, 134001 (2016). CC BY 3.0. **No corpus:** `pd/ligo-2016-cqg-33-134001-transient-noise-gw150914.txt`.
  - GWOSC, entrada `blind_injection` (sinal simulado de 16/set/2010). CC BY 4.0. **No corpus:** `pd/gwosc-blind-injection-2010-pagina-do-evento.txt`.
  - Abbott, B. P. et al. "GW150914: The Advanced LIGO Detectors in the Era of First Discoveries". *Phys. Rev. Lett.* 116, 131103 (2016). Sem CC BY confirmada; `local/ligo-2016-prl-116-131103-...txt`.
- **Licença:** ver acima; a ficha só traz paráfrase e citações curtas.
- **Verificação:** `[corpus]` para as afirmações com localizador abaixo. O relato do cegamento do "Big Dog" (quem sabia, quando abriu): `[via secundária]` (`pesquisa/intersecoes/ideias-rejeitadas-que-venceram.md:27`, que cita GWOSC, Fairhurst 2012 e Wikipedia). O artigo da colaboração sobre a injeção cega não está no corpus: `[lacuna]`.

## Pontos relevantes
- Resultado: deformação de pico de 1,0 × 10⁻²¹; taxa de falso alarme menor que 1 evento em 203 000 anos; significância maior que 5,1σ (`pd/ligo-2016-prl-116-061102-...txt:17-21`, repetido em 391-392). A busca genérica de transientes, menos dependente de modelo, dá 1 em 8 400 anos (`:305`).
- Fundo (falso alarme): as duas buscas "use a time-shift technique": os carimbos de tempo dos dados de um detector são deslocados artificialmente por um intervalo grande em relação ao tempo de propagação entre os sítios, gerando um novo conjunto de eventos; para ruído instrumental não correlacionado entre detectores isso estima o fundo (`pd/ligo-2016-prl-116-061102-...txt:255-262`, paráfrase).
- Monitoramento do ambiente: a susceptibilidade dos detectores a perturbações foi medida com excitações magnéticas, de rádio, acústicas e de vibração, e nenhum sensor ambiental registrou perturbação que evoluísse no tempo e na frequência como o sinal (`pd/ligo-2016-prl-116-061102-...txt:252-262`, paráfrase). O artigo de ruído transitório detalha esses testes de injeção de campo magnético (`pd/ligo-2016-cqg-33-134001-...txt:755-765`).
- Injeção cega: a página do GWOSC confirma só que há um "Simulated gravitational wave signal on September 16, 2010" em H1 e L1 (`pd/gwosc-blind-injection-2010-pagina-do-evento.txt`); não diz quem sabia (`[lacuna]`).

## Para as perguntas do projeto
- (P9) Exame de admissão do pipeline com sinal injetado às cegas por outra pessoa; fundo por deslocamento de tempo entre canais independentes; canais testemunha. Confiança do método no campo: estabelecida. Aplicação ao REG: o análogo de "dois detectores" é cego-ao-operador e dois REGs independentes; especulativo.

## Cuidados
- GW150914 mostra que um sinal de relação sinal-ruído pequena por amostra pode ser real quando há forma de onda prevista, dois detectores e fundo quantificado. O REG não tem forma de onda prevista: a analogia é só de método.
