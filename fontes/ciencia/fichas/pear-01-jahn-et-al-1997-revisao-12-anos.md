# Jahn et al. (1997), revisão de 12 anos do PEAR: ficha

- **Referência:** Jahn, R. G.; Dunne, B. J.; Nelson, R. D.; Dobyns, Y. H.; Bradish, G. J. "Correlations of Random Binary Sequences with Pre-Stated Operator Intention: A Review of a 12-Year Program". *Journal of Scientific Exploration* 11(3):345-367, 1997.
- **Licença:** protegida (copyright SSE/autores; JSE hoje sob CC BY-NC). Só ficha no git; texto integral fica fora do git.
- **Cópia local (já existente, não copiada para `fontes/`):** `docs/7 - Referências Científicas/Artigos/txts/04 - Correlations of Random Binary Sequences (12-Year Review).txt` (268 linhas). Resumo do projeto: `docs/7 - Referências Científicas/Artigos/00 - PEAR 12-Year Review (CRÍTICO).md`. Existe também `pdfs/Correlations of Random Binary Sequences.pdf`.
- **Onde obter:** JSE vol. 11 no site da Society for Scientific Exploration (scientificexploration.org). Não consegui baixar de lá (o servidor recusou o cliente); a cópia do projeto é a referência.
- **Verificação:** números abaixo conferidos nesta sessão no TXT local, `[corpus]`.

## Números-chave (arquivo:linha do TXT 04)
- **Linha 34:** 91 operadores, 2.497.200 trials em 522 séries tripolares (experimento de referência, REG de 200 bits, 1000 bits/s; linha 26).
- **Linhas 37-45 (Tabela 1):** HI-LO: Nt = 1.676.450; zµ = **3,809**; pµ = **6,99 x 10^-5** (unicaudal). Colunas: CAL (calibração) z = -0,826; HI z = 3,369; LO z = -2,016; BL (basal) z = 1,713.
- **Linha 65:** inclinações médias dos gráficos cumulativos em "bits de desvio por bit processado": cerca de **1,3 x 10^-4** (HI) e -7,8 x 10^-5 (LO). Linha 185: "da ordem de 10^-4 bits por bit processado".
- **Linha 11 (abstract) e 185:** mais de 1000 séries, quatro categorias de dispositivos; efeito composto "exceeds 7σ (p ~ 3,5 x 10^-13)". Atenção: o 3,809 é só o experimento de referência; os 7σ são o composto de todas as bases.
- **Linha 60:** 57% das séries com separação HI-LO na direção pretendida (zs = 3,15, ps = 8 x 10^-4); mas só 52% dos operadores (z = 0,31, p = 0,38, não significativo).
- **Linha 88:** diferença por sexo: cerca de 66% dos operadores homens separam HI e LO na direção pretendida, contra 34% das mulheres.
- **Linhas 109-110:** efeito sem dependência de distância (operadores a milhares de milhas, ~396.000 trials) e experimentos "off-time" (de 73 h antes a 336 h depois da operação da máquina), com efeito de escala parecida.
- **Linha 112:** "the most effective operators tend to speak of the devices in frankly anthropomorphic terms, and to associate successful performance with the establishment of some form of bond or resonance with the device, akin to that one might feel for one's car, tools, musical instruments, or sports equipment" (citação literal).
- **Linha 117:** fontes aleatórias x geradores determinísticos (pseudoaleatórios): 58,4% de 1014 séries com separação positiva nas fontes aleatórias (zs = 5,339), contra 49,7% no grupo determinístico (zs = -0,132). Ou seja, o efeito não aparece em gerador pseudoaleatório. Relevante para a escolha do hardware do projeto.
- **Linha 104:** não há efeito de aprendizado: o efeito não melhora com a experiência do operador.

## Para as perguntas do projeto
- (3) Dá a escala do efeito (10^-4 por bit) e o protocolo tripolar (HI, LO, BL) com calibração em paralelo. O cálculo de tamanho de amostra do projeto parte daqui (ver `_analise/pensadores/ciencia.md` seção 17).
- (2) A frase da linha 112 é a origem textual do termo "ressonância" no PEAR.

## Cuidados
- **Estado da evidência:** contestado. O consórcio PEAR/Freiburg/Giessen (2000) achou efeito cerca de 10 vezes menor e sem significância; ver ficha `jahn-et-al-2000-portreg-consorcio.md`. A meta-análise de 2006 (Bösch et al.) aponta viés de publicação como explicação possível; ver `bosch-steinkamp-boller-2006-meta-analise-rng.md`.
- Crítica do "operador 10": ver ficha do PEAR 2005 e `ciencia.md` seção 2 (fonte secundária).
