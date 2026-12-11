# Shannon (1948), A Mathematical Theory of Communication: ficha

- **Referência:** Shannon, C. E. "A Mathematical Theory of Communication". *Bell System Technical Journal* 27(3):379-423 e 27(4):623-656, 1948. (Páginas e partes conforme conhecimento geral; `_analise/intersecoes/sinal-fraco-em-ruido.md` só informa "Bell System Technical Journal 27".)
- **Licença:** protegida: Shannon morreu em 2001 (domínio público no Brasil só em 2072). Só ficha no git. Não baixei nenhuma cópia: as que encontro na web são hospedadas por terceiros, e não verifiquei se há versão gratuita oficial do titular.
- **Cópia local:** nenhuma. **Lacuna do corpus.**
- **Onde obter:** acervo do periódico em bibliotecas; livros: Cover e Thomas (1991), MacKay (2003, *Information Theory, Inference, and Learning Algorithms*, p. 15) para a forma do canal binário simétrico, conforme citados em `_analise/intersecoes/sinal-fraco-em-ruido.md` (seção 1.1).
- **Verificação:** `[via secundária]`, de `_analise/intersecoes/sinal-fraco-em-ruido.md` (seção 0, 1.1 e linha 232, bibliografia). Não li o artigo.

## Pontos relevantes (como o projeto os usa)
- Um canal ruidoso transmite informação com erro tão pequeno quanto se queira se a taxa ficar abaixo da capacidade C. Canal binário simétrico: C = 1 - H(p); para viés pequeno ε, C ≈ 2,885·ε² bits por bit bruto (`sinal-fraco-em-ruido.md`, seção 0, linha ~21).
- Aplicação ao projeto: com ε = 10^-4 (escala do PEAR), o limite de Shannon dá cerca de 3,5 x 10^7 bits brutos por bit de informação, e o voto por maioria cerca de 1,35 x 10^8 bits para 99% de acerto (tabela da seção 0). O custo cresce com 1/ε².
- Essa conta é matemática estabelecida; o **ε em si é controverso** (ver fichas do PEAR e `jahn-et-al-2000-portreg-consorcio.md`).

## Para as perguntas do projeto
- (4) Estabelece o custo mínimo de um canal de comunicação por viés minúsculo em ruído: pergunta é se o efeito é por bit ou por ato de intenção.

## Cuidados
- É o limite superior ideal; nada diz sobre existência do efeito.
