# Wald (1945), Sequential Tests of Statistical Hypotheses (SPRT): ficha

- **Referência:** Wald, A. "Sequential Tests of Statistical Hypotheses". *Annals of Mathematical Statistics* 16(2):117-186, 1945. doi:10.1214/aoms/1177731118 (conferido no Crossref: título, volume, páginas, ano).
- **Licença:** publicado pela Institute of Mathematical Statistics; sem licença livre registrada no Crossref. Wald morreu em 1950 (Brasil: domínio público desde 2021), mas a edição do periódico não foi avaliada, e o status nos EUA de 1945 (renovação) não foi verificado. Só ficha no git.
- **Cópia local:** nenhuma. **Lacuna do corpus.** O Project Euclid devolveu página de 1,1 KB (não o PDF) ao `curl`; não contornei.
- **Onde obter:** https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-16/issue-2/Sequential-Tests-of-Statistical-Hypotheses/10.1214/aoms/1177731118.full (aberto no navegador); livro de Wald, *Sequential Analysis* (1947).
- **Verificação:** `[via secundária]`, de `pesquisa/intersecoes/sinal-fraco-em-ruido.md` (linha 39 e bibliografia, linha 235). Não li o artigo. O próprio arquivo de origem marca "páginas não reconferidas"; aqui as páginas 117-186 vêm do Crossref.

## Pontos relevantes
- O teste sequencial da razão de verossimilhanças (SPRT) acumula evidência e para ao cruzar um de dois limites; em média usa menos amostras que um teste de tamanho fixo com os mesmos erros de tipo I e II (`sinal-fraco-em-ruido.md:39`).
- Projeto: no desenho do "interfone", o SPRT com limites pré-registrados e um teto de bits que devolve "indeterminada" (`sinal-fraco-em-ruido.md`, R5; linhas 148-163).

## Para as perguntas do projeto
- (P5, P8) Parar cedo reduz o custo médio de bits por pergunta, não o pior caso. Ganho depende de existir efeito: sob H0 o teste vai até o teto.

## Cuidados
- Parada por "olhar os dados" sem limites pré-fixados é o contrário do SPRT (infla erro). A regra de parada precisa ser pré-registrada.
- Afirmações numéricas sobre quanto o SPRT economiza (aprox. 50% em alguns casos) NÃO estão confirmadas aqui; buscar no artigo ou em Wald (1947).
