# Shannon (1948), A Mathematical Theory of Communication: ficha

- **Referência:** Shannon, C. E. "A Mathematical Theory of Communication". *Bell System Technical Journal* 27:379-423 (jul) e 623-656 (out), 1948. doi:10.1002/j.1538-7305.1948.tb01338.x (Crossref; sem licença livre registrada).
- **Licença:** protegida. Shannon morreu em 2001: domínio público no Brasil só em 2072. Status nos EUA não verificado. Só ficha no git.
- **Cópia local:** `local/shannon-1948-bstj-mathematical-theory-of-communication.{pdf,txt}` (fora do git; 3.573 linhas; "Reprinted with corrections", cópia hospedada em Harvard). Os símbolos gregos e matemáticos saem truncados no TXT (ex.: "H C" onde o PDF tem ≤ ou >).
- **Onde obter:** acervo do periódico; livros: Cover e Thomas (1991), MacKay (2003; cópia local em `local/mackay-2003-...`).
- **Verificação:** `[corpus]` para o enunciado dos teoremas 10 e 11 e o objetivo do artigo (lidos no TXT local nesta sessão). As contas do projeto (C ≈ 2,885·ε² para o canal binário simétrico) vêm de `_analise/intersecoes/sinal-fraco-em-ruido.md` e NÃO foram refeitas aqui: `[via secundária]`.

## Pontos relevantes
- Objetivo do artigo: a "fundamental problem of communication" é reproduzir num ponto uma mensagem escolhida em outro; os aspectos semânticos "are irrelevant to the engineering problem" (`local/shannon-...txt:21-24`).
- Teorema 11: dado um canal discreto de capacidade C e uma fonte de entropia por segundo H, se H ≤ C existe um sistema de codificação que transmite a fonte com frequência de erros "arbitrarily small"; se H > C não é possível reduzir a equivocação abaixo de H − C + ε (`local/shannon-...txt:1366-1371`; sinais de comparação truncados no TXT, conferir no PDF).
- Teorema 10: um canal de correção com capacidade igual à equivocação Hy(x) permite corrigir todos os erros menos uma fração arbitrariamente pequena (`local/shannon-...txt:1271-1273`).
- O próprio artigo ressalva que a demonstração do Teorema 11, "while not a pure existence proof", tem deficiências desse tipo de prova: seguir o método da demonstração para chegar a um código bom é, em geral, impraticável (`local/shannon-...txt:1492-1493`).

## Para as perguntas do projeto
- (P8, canal) Dá o limite superior ideal para um "interfone" por viés minúsculo: só vale se existir um canal ruidoso com capacidade positiva. Nada diz sobre existência do efeito. Custo cresce com 1/ε² (conta do projeto, não do artigo).

## Cuidados
- Teorema de existência: não dá o código. Capacidade é limite assintótico.
- Cópia de terceiro: conferir as equações no PDF antes de citar fórmula.
