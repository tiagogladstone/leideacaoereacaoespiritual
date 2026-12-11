# Dicke (1946) e Michels e Curtis (1941): detecção síncrona e lock-in: ficha

- **Referências:**
  - Dicke, R. H. "The Measurement of Thermal Radiation at Microwave Frequencies". *Review of Scientific Instruments* 17(7):268-275, 1946. doi:10.1063/1.1770483 (conferido no Crossref: título, volume, páginas, ano).
  - Michels, W. C.; Curtis, N. L. "A Pentode Lock-In Amplifier of High Frequency Selectivity". *Review of Scientific Instruments* 12(9):444, 1941. (Dados só de `sinal-fraco-em-ruido.md`; não conferidos no Crossref.)
- **Licença:** protegidas (AIP). Dicke morreu em 1997 (Brasil só em 2068). Só ficha no git.
- **Cópia local:** nenhuma. **Lacuna do corpus.**
- **Verificação:** `[via secundária]`, de `_analise/intersecoes/sinal-fraco-em-ruido.md` (seção 1.2, linhas 41-44; R2, linhas 122-128). Não li nenhum dos dois artigos.

## Pontos relevantes
- Lock-in: multiplica o sinal por uma referência conhecida e integra; o que não está na frequência e na fase da referência se cancela. A invenção é atribuída a Dicke, com antecedente em Michels e Curtis (`sinal-fraco-em-ruido.md:43`). A frase de que o lock-in detecta sinais "até um milhão de vezes menores que componentes de ruído" é do arquivo de origem e depende da reserva dinâmica do instrumento.
- Radiômetro de Dicke: alterna rapidamente o receptor entre antena e carga de referência; a diferença cancela a deriva de ganho (`sinal-fraco-em-ruido.md:44`).
- Uso no projeto: estatística primária passa a ser a correlação saída × código (+1 HI, −1 LO), de modo que viés de limiar, deriva térmica e campo da bobina somem por não seguirem o código (`sinal-fraco-em-ruido.md:128`).

## Para as perguntas do projeto
- (P8, P9) Modulação ON/OFF com código conhecido pelo analisador e não pelo operador; confiança do método no campo de origem: estabelecida; aplicação ao REG: especulativa (ε controverso).

## Cuidados
- A atribuição da invenção do lock-in tem disputa histórica e não foi checada aqui.
