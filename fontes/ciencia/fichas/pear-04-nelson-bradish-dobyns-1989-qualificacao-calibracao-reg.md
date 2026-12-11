# Nelson, Bradish e Dobyns (1989), qualificação, calibração e análise de REG: ficha

- **Referência:** Nelson, R. D.; Bradish, G. J.; Dobyns, Y. H. "Random Event Generator Qualification, Calibration, and Analysis". PEAR Technical Note 89001, Princeton Engineering Anomalies Research, Princeton University, abril de 1989 (46 pp.).
- **Licença:** protegida (relatório técnico da Universidade de Princeton). Só ficha no git.
- **Cópia local (já existente):** `docs/7 - Referências Científicas/Artigos/txts/03 - REG Qualification Calibration Analysis.txt` (670 linhas, inclui apêndice com código C nas linhas ~560-650, com OCR ruidoso) e `docs/7 - Referências Científicas/Artigos/pdfs/random-event-generator-qualification-calibration-and-analysis.pdf` (27 MB). Resumo do projeto: `docs/7 - Referências Científicas/Artigos/02 - REG Qualification Calibration Analysis.md`.
- **Onde obter:** relatórios técnicos do PEAR (arquivo do ICRL/Princeton).
- **Verificação:** pontos abaixo conferidos no TXT local, `[corpus]`.

## Pontos relevantes (arquivo:linha do TXT 03)
- **Linha 16 (abstract):** efeito estatístico só é "credibly established" depois que equipamento, protocolo e métodos analíticos forem demonstrados livres de artefatos; os testes de calibração (inclui comparação com a lei do arco-seno) não mostram não-aleatoriedade em nenhum nível de concatenação dos dados de calibração.
- **Linha 74:** combinação típica analisada: corridas de 50 trials, 200 binários por trial, amostragem "alternating" a 1000 por segundo.
- **Linhas 84-85:** desenho estatístico: sem influência do operador, a saída segue a binomial com média np e desvio (npq)^1/2.
- **Linhas 96, 106:** testes de funcionamento do circuito de contagem (sequências de teste conhecidas, contadores externos separados de pulsos positivos e negativos) e testes de vulnerabilidade ambiental (ex.: temperatura perto da fonte de ruído).
- **Linhas 203-204:** teste de calibração pela lei do arco-seno do passeio aleatório.

## Para as perguntas do projeto
- (3) Modelo para o plano de qualificação e calibração do TRNG do projeto: calibração intercalada com sessões ativas, testes de aleatoriedade em vários níveis de concatenação.

## Cuidados
- A pasta tem um resumo próprio sobre "16 critérios de qualidade" e NIST (`docs/7 .../README.md`). **Não achei "NIST" no TXT 03** (busca nesta sessão sem resultado); essa menção vem de outro lugar e precisa de fonte antes de ser usada.
