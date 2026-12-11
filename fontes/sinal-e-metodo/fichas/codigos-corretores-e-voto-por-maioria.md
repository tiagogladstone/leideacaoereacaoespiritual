# Códigos corretores e votação por maioria: Hamming (1950), von Neumann (1956), Cover e Thomas (1991), MacKay (2003): ficha

- **Referências:**
  - Hamming, R. W. "Error Detecting and Error Correcting Codes". *Bell System Technical Journal* 29(2):147-160, 1950. doi:10.1002/j.1538-7305.1950.tb00463.x (Crossref: título, volume, páginas, ano).
  - von Neumann, J. "Probabilistic Logics and the Synthesis of Reliable Organisms from Unreliable Components". In: Shannon, C. E.; McCarthy, J. (orgs.), *Automata Studies*. Princeton University Press, 1956, p. 43-98. **[referência de memória; NÃO confirmada nesta sessão]**
  - Cover, T. M.; Thomas, J. A. *Elements of Information Theory*. Wiley, 1991. (Dados de `sinal-fraco-em-ruido.md`.)
  - MacKay, D. J. C. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press, 2003.
- **Licença:** todas protegidas. Hamming morreu em 1998, von Neumann em 1957 (Brasil só em 2028). Só ficha no git; MacKay em `local/`.
- **Cópia local:** MacKay: `local/mackay-2003-information-theory-inference-learning.{pdf,txt}` (matemática truncada no TXT). Hamming: o scan do archive.org (`bstj29-2-147`) não tem camada de texto e foi descartado. Os demais: nenhuma.
- **Verificação:** `[corpus]` só para MacKay (capítulo 1, trechos lidos). Os demais, `[via secundária]` ou `[lacuna]`.

## Pontos relevantes (MacKay, `[corpus]`)
- Canal binário simétrico (BSC): modelo do canal com probabilidade de inversão f (`local/mackay-...txt:803`, figura 1.4).
- Código de repetição R3: repete cada bit três vezes e decide por maioria (`local/mackay-...txt:897-901`; tabela 1.7 na linha 904). Num BSC com f = 0,1, o R3 tem erro por bit após a decodificação de pb ≃ 0,03 (`local/mackay-...txt:1044-1045`).
- O próprio MacKay compara: R3 comunica com pb = 0,03 a taxa R = 1/3; Shannon mostra ser possível melhor, com capacidade C ≃ 0,53 para f = 0,1 (`local/mackay-...txt:1565-1568`). Isto é o que o projeto usa: voto por maioria é um código de repetição, longe do limite de Shannon quando o ruído é alto.

## Para as perguntas do projeto
- (P8) `[INTERPRETAÇÃO]`: no regime de relação sinal-ruído baixíssima do REG, o limite da seção 0 do `sinal-fraco-em-ruido.md` (ex.: 3,5 × 10⁷ bits contra 1,35 × 10⁸ do voto por maioria) mostra que o código pouco ganha; "taxa de bits" só ajuda se o efeito for por bit (`prompts/sinal-e-metodo.md`, regras da área). Essas contas NÃO foram refeitas aqui.

## Cuidados
- Hamming e von Neumann: só citar após lê-los; o projeto os conhece pelo nome.
- A referência de von Neumann foi escrita de memória: conferir antes de usar.
