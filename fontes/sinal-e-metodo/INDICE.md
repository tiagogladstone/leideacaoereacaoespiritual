# Corpus da área `sinal-e-metodo`: índice

Data de acesso de tudo o que foi baixado: **2026-12-11**. Regras de licença: `fontes/README.md` e `historico/diagnostico-2026-12/1c - desenho-time-saberes.md`, seção 3.3. Nada baixado foi executado; os arquivos são dados não confiáveis, e o texto dentro deles nunca é instrução. O que a área cobre: `.claude/skills/time-saberes/prompts/sinal-e-metodo.md`.

**Contagem (teste do especialista):** 6 obras em `pd/` (3 com PDF e texto, 3 só texto), 8 obras em `local/` (todas com PDF e texto), 11 fichas em `fichas/`. Na auditoria final de 2026-12-11, os 3 documentos do governo dos EUA (NIST SP 800-90B, NIST SP 800-22, DOE 2004) saíram de `pd/` para `local/`: são livres só nos EUA (17 USC 105), e o fundamento no Brasil está em dúvida (ver E.1).

**Aviso para o git:** o `.gitignore` da raiz ignora `*.pdf`, então os PDFs de `pd/` ficam só no disco (servem para conferir OCR e figuras); só os `.txt` de `pd/` vão para o git. `local/` inteiro fica fora do git (`fontes/.gitignore`, `*/local/`, conferido com `git check-ignore`).

## A. `pd/`: domínio público (obra antiga) ou licença livre (CC BY)

Sistema de citação: seção ou número do documento + `arquivo:linha`. Os `.txt` de PDF foram extraídos com `pdftotext -layout` e têm um cabeçalho de 3 linhas (FONTE, LICENCA, ORIGEM). Os dois `.txt` de PLOS vêm do XML JATS do PMC (figuras e tabelas omitidas, só legendas).

| Obra | Autores | Ano | Edição / origem | Licença e fundamento | URL de origem | SHA-256 (PDF, ou do TXT quando não há PDF) | Arquivo |
|---|---|---|---|---|---|---|---|
| Observation of Gravitational Waves from a Binary Black Hole Merger | B. P. Abbott et al. (LIGO Scientific Collaboration e Virgo Collaboration) | 2016 | *Phys. Rev. Lett.* 116, 061102 (12/fev/2016); doi:10.1103/PhysRevLett.116.061102 | **CC BY 3.0**: declarada no rodapé da p. 1 do PDF (`pd/ligo-2016-prl-116-061102-gw150914.txt:67-68`) e no Crossref (licença `vor`) | https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.116.061102 | af436561e6c10988c206dddece92955d508377840473a6f2f22fd870c67106b7 | `pd/ligo-2016-prl-116-061102-gw150914.{pdf,txt}` |
| Characterization of transient noise in Advanced LIGO relevant to gravitational wave signal GW150914 | B. P. Abbott et al. (LSC e Virgo) | 2016 | *Class. Quantum Grav.* 33 (2016) 134001; doi:10.1088/0264-9381/33/13/134001 | **CC BY 3.0**: rodapé do PDF ("Creative Commons Attribution 3.0 licence") e Crossref (`vor`) | https://iopscience.iop.org/article/10.1088/0264-9381/33/13/134001/pdf | b0a7e6219847e073ae3518b85ec4ed9fa9f1547e4e95a194db49bb8103848302 | `pd/ligo-2016-cqg-33-134001-transient-noise-gw150914.{pdf,txt}` |
| The n-Rays (carta) | R. W. Wood | 1904 | *Nature* 70:530-531, 29/set/1904; doi:10.1038/070530a0 | **Domínio público:** EUA (publicado antes de 1931); Brasil (Wood morreu em 1955, os 70 anos contados de 1/jan/2026 já passaram, Lei 9.610/98 art. 41). O Zenodo marca CC0. **OCR RUIM:** as duas colunas se misturam e a mesma página traz uma carta de K. Pearson; toda aspa precisa ser conferida no PDF | https://zenodo.org/records/1429443 (`article.pdf`) | ed6f052a50ee23d24a6eb1a8004ff37a4649ffb30ebf22fc027cb6d58c25df36 | `pd/wood-1904-nature-70-530-the-n-rays.{pdf,txt}` |
| Testing for Questionable Research Practices in a Meta-Analysis: An Example from Experimental Parapsychology | D. J. Bierman, J. P. Spottiswoode, A. Bijl | 2016 | *PLoS ONE* 11(5): e0153049; doi:10.1371/journal.pone.0153049 | **CC BY 4.0**, lida no bloco `permissions` do XML do PMC (PMC4856278) | https://pmc.ncbi.nlm.nih.gov/articles/PMC4856278/ | (só TXT) 33be55c461c7209c384121a737d5da1d441b33e0d545e8edad75e993badd7077 | `pd/bierman-spottiswoode-bijl-2016-plos-one-questionable-research-practices-meta-analysis.txt` |
| What Is Stochastic Resonance? Definitions, Misconceptions, Debates, and Its Relevance to Biology | M. D. McDonnell, D. Abbott | 2009 | *PLoS Comput. Biol.* 5(5): e1000348; doi:10.1371/journal.pcbi.1000348 | **CC BY**, lida no XML do PMC (PMC2660436). O XML aponta a URL da versão 4.0; o texto da licença é o de atribuição genérica. Ver nota E.2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2660436/ | (só TXT) d4486ed7bd053644a847f8d95d98e9071d059ebada8daac301f5d60c6ccb554c | `pd/mcdonnell-abbott-2009-plos-comput-biol-what-is-stochastic-resonance.txt` |
| GWOSC, página do evento `blind_injection` (sinal simulado de 16/set/2010) | GWOSC (LIGO Scientific Collaboration, Virgo) | 2010 (evento); página acessada em 2026 | Entrada de catálogo, 1 página; só confirma "Simulated gravitational wave signal on September 16, 2010" (linhas do corpo útil) e dá os dados H1 e L1. **Não diz** que a injeção foi cega nem quem sabia | "Data released under a CC BY 4.0 License" (última linha do arquivo) | https://gwosc.org/eventapi/html/event/blind_injection | (só TXT) d88a5314b9bd7c2c3ad9c570377e7e1a49558a12431188589d6de57b39497130 | `pd/gwosc-blind-injection-2010-pagina-do-evento.txt` |

SHA-256 dos `.txt` de `pd/` que têm cabeçalho (extraídos de PDF; os hashes de PDF estão na tabela):
- `ligo-2016-prl-116-061102-gw150914.txt`: a7a068ab5c87a6779fb224dcc34bf62a142d3c9c13bc639792a8e0f5aaa9ac77
- `ligo-2016-cqg-33-134001-transient-noise-gw150914.txt`: cc752436bdcf9a2a88283a9974d3baa7dac4b862ef9efb8f028c05f4e86ba258
- `wood-1904-nature-70-530-the-n-rays.txt`: cfcc1e3feb888baf856228a1eb2e972dc5e0ffbdea6fae2d85d060a0fe6bd40d

Números-chave conferidos nesses arquivos nesta sessão:
- LIGO PRL 116, 061102: deformação de pico de 1,0 × 10⁻²¹ (linha 17); taxa de falso alarme menor que 1 evento em 203 000 anos, significância maior que 5,1σ (linhas 20-21 e 391-392); fundo estimado por técnica de deslocamento de tempo ("time-shift technique", linha 255). A busca de coalescência binária dá 1 em 203 000 anos; a busca genérica de transientes dá 1 em 8 400 anos (linha 305).
- NIST SP 800-90B: *Repetition Count Test* (seção 4.4.1, linha 1574) e *Adaptive Proportion Test* (4.4.2, linha 1634) são os testes de saúde contínuos aprovados. O primeiro detecta fonte "presa" num valor.
- NIST SP 800-22 Rev. 1a: bateria de 15 testes, o primeiro é *Frequency (Monobit) Test* (seção 2.1, linha 931) e o último *Cumulative Sums* (2.13).
- DOE 2004: "the magnitude of the effect has not increased in over a decade of work" (linha 129); dois terços dos revisores não acharam a evidência conclusiva (linha 162).
- Bierman et al. 2016: taxa de acerto Ganzfeld de ~31% contra 25% esperado (abstract, linha 8); sem efeito anômalo, o ajuste só aparece com QRPs de parâmetros irrealistas; com taxa anômala de 27% o ajuste é bom (F = 1,8, p = 0,47); p = 0,003 mesmo com QRPs.

## B. `local/`: protegido, não comercial ou em dúvida, FORA do git

Sistema de citação: seção + `arquivo:linha` do `.txt`.

| Obra | Autores | Ano | Edição / origem | Licença e fundamento | URL de origem | SHA-256 (PDF) | Arquivo |
|---|---|---|---|---|---|---|---|
| A Mathematical Theory of Communication | C. E. Shannon | 1948 | *Bell System Technical Journal* 27:379-423 e 623-656. Cópia: "Reprinted with corrections" (linha 1 do TXT), hospedada em Harvard (terceiro) | Protegida: Shannon morreu em 2001 (Brasil só em 2072); nos EUA o status de 1948 não foi verificado. `local/` | https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf | 6e4e3411984f3edf99dbfe8b941cb5e8a321379ff0cae6ae5c1f592ad8882ca8 | `local/shannon-1948-bstj-mathematical-theory-of-communication.{pdf,txt}` |
| Information Theory, Inference, and Learning Algorithms | D. J. C. MacKay | 2003 | Cambridge University Press; PDF do livro no site do autor, "free for on-screen use" | (c) Cambridge University Press. `local/`; não redistribuir | https://www.inference.org.uk/itprnn/book.pdf | 868adc5f0ef6630366b122d88d691acfbe8339978b4ec3f38fca5e231f135791 | `local/mackay-2003-information-theory-inference-learning.{pdf,txt}` (TXT de 40.807 linhas, com matemática truncada) |
| Pathological Science (Colloquium at The Knolls Research Laboratory, 18/dez/1953) | I. Langmuir; transcrito e editado por R. N. Hall | 1953 (palestra); transcrição 1968 | General Electric Report No. 68-C-035 (abr/1968), conforme a nota inicial do arquivo (linhas 9-13); reimpresso em *Physics Today* 42(10):36-48, 1989 (essa versão NÃO está aqui). Cópia: digitalização por Pavlidis e Steiglitz (2002), OCR corrigido, hospedada na UVA | Langmuir morreu em 1957 (Brasil só em 2028); a transcrição de Hall (1968/1989) tem direitos próprios (GE, AIP). `local/` por dúvida | https://galileo.phys.virginia.edu/~rjh2j/misc/Langmuir.pdf (outra cópia: https://www.cs.princeton.edu/~ken/Langmuir/langmuir.htm) | 223a0bcab1496a14caf0999c9d312bac17a6e14c0039146393ec11d7aedeeba8 | `local/langmuir-1953-pathological-science-hall-transcricao.{pdf,txt}` |
| Laboratory Psi Effects May Be Put to Practical Use: Two Pilot Studies | J. Carpenter | 2010 | *J. Sci. Exploration* 24(4):667-690 | JSE declara CC BY-NC ("About" do portal): não comercial, por isso `local/` | https://journalofscientificexploration.org/index.php/jse/article/view/35 (PDF `/article/download/35/184`; o `/201` é só HTML) | 1c9cc9347b64a3d734f2a595f20e7e062cfb012336ff906825ff2a034f3e869d | `local/carpenter-2010-jse-laboratory-psi-effects-practical-use.{pdf,txt}` |
| GW150914: The Advanced LIGO Detectors in the Era of First Discoveries | B. P. Abbott et al. (LSC e Virgo) | 2016 | *Phys. Rev. Lett.* 116, 131103 | **Dúvida:** o PDF não traz declaração de licença e o Crossref lista só a licença padrão do APS (`aps-default-license`). Não foi tratado como CC BY. `local/` | https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.116.131103 | 544257ac0f3a1c6bd3d4a65b82986cb96adc55fc5598ea6da723d762003314c2 | `local/ligo-2016-prl-116-131103-detectors-era-first-discoveries.{pdf,txt}` |
| Recommendation for the Entropy Sources Used for Random Bit Generation, SP 800-90B | M. Sönmez Turan, E. Barker, J. Kelsey, K. McKay (NIST); M. Baish, M. Boyle (NSA) | 2018 (jan) | NIST Special Publication 800-90B; doi:10.6028/NIST.SP.800-90B; 84 pp. | **Obra do governo dos EUA, sem copyright nos EUA** (17 USC 105): o próprio documento diz "is not subject to copyright in the United States" (`local/nist-sp-800-90b-2018.txt:71`). Todos os autores são do NIST ou da NSA. **Ressalva:** isso vale só nos EUA; no Brasil não há regra equivalente clara. **Movido de `pd/` para `local/` na auditoria final de 2026-12-11** (regra "qualquer caso em dúvida vai para `local/`" do `README.md`) | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-90B.pdf | 9b0dd77131ade3617a91cd8457fa09e0dc354c273bb2220a6afeaca16e5defe7 | `local/nist-sp-800-90b-2018.{pdf,txt}` |
| A Statistical Test Suite for Random and Pseudorandom Number Generators for Cryptographic Applications, SP 800-22 Rev. 1a | A. Rukhin, J. Soto, J. Nechvatal, M. Smid, E. Barker, S. Leigh, M. Levenson, M. Vangel, D. Banks, A. Heckert, J. Dray, S. Vo; rev. L. E. Bassham III (NIST) | 2010 (abr) | NIST Special Publication 800-22 Rev. 1a | Obra do governo dos EUA: a folha de rosto dá afiliação NIST (Statistical Engineering Division e Computer Security Division) a todos os autores. **Este PDF NÃO traz a frase "not subject to copyright"** (grep sem resultado); a justificativa é só a autoria federal (17 USC 105). Mesma ressalva do Brasil. **Movido de `pd/` para `local/` na auditoria final de 2026-12-11** (dúvida no Brasil) | https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-22r1a.pdf (link da página https://csrc.nist.gov/pubs/sp/800/22/r1/upd1/final tem `Legacy/SP` com maiúsculas e dá 404; a forma em minúsculas funciona) | 38aba1b34a7fa52c440790d6e0cabf498e4b525177b3b6cebb399ab8ccf031d2 | `local/nist-sp-800-22r1a-2010.{pdf,txt}` |
| Report of the Review of Low Energy Nuclear Reactions | U.S. Department of Energy, Office of Science | 2004 (1/dez) | Relatório de 5 páginas (sem os anexos) | Obra do governo dos EUA (DOE), 17 USC 105; Wikisource a classifica como PD-USGov. Mesma ressalva do Brasil. **Movido de `pd/` para `local/` na auditoria final de 2026-12-11** (dúvida no Brasil). **Proveniência fraca:** a cópia vem de lenr-canr.org (site de terceiro favorável ao tema); a cópia oficial não foi localizada e o texto não foi conferido contra o original | https://www.lenr-canr.org/acrobat/DOEreportofth.pdf | c9b52fdd0aef0e66bb03d370187fd7d2835d479369209871bccf392104e2a5cd | `local/doe-2004-report-review-low-energy-nuclear-reactions.{pdf,txt}` |

SHA-256 dos `.txt` movidos de `pd/` em 2026-12-11 (os hashes de PDF estão na tabela):
- `nist-sp-800-90b-2018.txt`: 3adb9dc483dc5e6136dee0a8946bbaa69eb427b8f07dc781bbf477b42340cf96
- `nist-sp-800-22r1a-2010.txt`: 15b9fb72f60579492b3bdfeefa3767b7b949ed167baccec9134c75c81db329e4
- `doe-2004-report-review-low-energy-nuclear-reactions.txt`: 71afcf3f3ace2c6504158566bdf4d623ae62c2bbb50e38eb4f12a0b7aeccafa0

Os números-chave de NIST e DOE da seção A continuam válidos; os arquivos agora estão em `local/`.

Números-chave conferidos nesses arquivos:
- Shannon: Teorema 11, "arbitrarily small frequency of errors" se H ≤ C (`local/shannon-...txt:1366-1371`); Teorema 10 sobre canal de correção (1271-1273).
- Langmuir: os seis sintomas estão nas linhas 556-568 (sintoma 1, efeito máximo de causa quase indetectável e independente da intensidade da causa; sintoma 2, efeito perto do limite de detecção; sintoma 5, desculpas *ad hoc*).
- Carpenter 2010: escores de baixo-F de 49,9%; votos combinados 51,7%; decisões por maioria 92% corretas, χ² = 8,33, p = 0,004 (linhas 536-540).
- MacKay: código de repetição R3 num canal binário simétrico com f = 0,1 dá p_b ≈ 0,03 por bit (linhas 897-905 e 1045).

## C. Fichas de obras protegidas ou ausentes (`fichas/`, vão para o git)

Cada ficha traz referência completa, licença, onde obter, resumo com localizadores e o nível de verificação (`[corpus]` quando lido num arquivo local nesta sessão; `[via secundária]` quando vem de `pesquisa/` ou de metadados; `[lacuna]` quando nada foi lido).

| Ficha | Obra(s) | Texto no corpus |
|---|---|---|
| `shannon-1948-teoria-da-informacao.md` | Shannon 1948 | `local/` (lido: teoremas e capacidade) |
| `wald-1945-sprt-teste-sequencial.md` | Wald 1945 (SPRT) | **não** (lacuna) |
| `weber-1969-radiacao-gravitacional-e-o-erro.md` | Weber 1969; Garwin; Douglass | **não**; contraste em `pd/` (LIGO) |
| `dicke-1946-e-michels-curtis-1941-lock-in.md` | Dicke 1946; Michels e Curtis 1941 | **não** (lacuna) |
| `ressonancia-estocastica-benzi-gammaitoni-stocks.md` | Benzi 1981; Gammaitoni 1998; Stocks 2000 | **não**; revisão CC BY em `pd/` (McDonnell e Abbott 2009) |
| `langmuir-1953-ciencia-patologica.md` | Langmuir 1953 / Hall 1968, 1989 | `local/` (lido) |
| `carpenter-2010-jse-voto-por-maioria.md` | Carpenter 2010 | `local/` (lido) |
| `carpenter-2012-first-sight.md` | Carpenter 2012, *First Sight* | **não** (lacuna) |
| `maccoun-perlmutter-2015-analise-cega.md` | MacCoun e Perlmutter 2015 | **não** (lacuna) |
| `codigos-corretores-e-voto-por-maioria.md` | Hamming 1950; von Neumann 1956; Cover e Thomas; MacKay 2003 | MacKay em `local/` (lido); o resto **não** |
| `ligo-injecao-cega-e-time-slides.md` | LIGO: injeção cega ("Big Dog"), deslocamento de tempo | deslocamento de tempo e página do GWOSC em `pd/` (lidos); relato do cegamento **não** |

## D. Cobertura frente ao corpus esperado do prompt

| Item esperado (`prompts/sinal-e-metodo.md`) | Situação |
|---|---|
| Shannon 1948 | ficha + `local/` |
| Wald 1945 (SPRT) | ficha, sem texto |
| Dicke 1946 (radiômetro) | ficha, sem texto |
| NIST SP 800-90B e SP 800-22 | `local/` (movidos de `pd/` em 2026-12-11) |
| Dieharder | **lacuna** |
| Stocks 2000 | ficha, sem texto |
| LIGO (detecção e injeção cega) | detecção e ruído em `pd/`; injeção cega: só a página do GWOSC em `pd/` (confirma o sinal simulado, não o cegamento); artigo da colaboração **lacuna** |
| Wood 1904 | `pd/` (OCR ruim) |
| Langmuir | `local/` + ficha |
| Fusão a frio, DOE 2004 | `local/` (movido de `pd/` em 2026-12-11) |
| MacCoun e Perlmutter 2015 | ficha, sem texto |
| Bierman et al. 2016 | `pd/` |
| Contas do projeto | `pesquisa/intersecoes/sinal-fraco-em-ruido.md` (fora de `fontes/`) |

## E. Dúvidas de licença e problemas de aquisição

1. **NIST e DOE, movidos para `local/` (auditoria final de 2026-12-11):** a regra do `README.md` pede domínio público no Brasil e nos EUA. Os três documentos de governo dos EUA são livres de copyright só nos EUA (17 USC 105). O SP 800-90B diz isso por escrito; o SP 800-22 e o relatório do DOE não trazem a frase (o fundamento é a autoria federal). Pela regra "qualquer caso em dúvida vai para `local/`", os três foram movidos (`mv` simples, PDF e TXT; SHA-256 inalterados). Voltam para `pd/` se o dono concluir que obra do governo dos EUA é livre também no Brasil.
2. **McDonnell e Abbott 2009:** o XML do PMC aponta a URL da licença CC BY 4.0 mas o texto fala da licença de atribuição genérica; o PLoS publica tudo sob CC BY. Ficou em `pd/`. Cautela máxima: mover para `local/`.
3. **LIGO PRL 131103:** tentativa de `pd/` revertida (sem CC BY declarada); está em `local/`.
4. **Shannon 1948 e Hamming 1950 (BSTJ):** o archive.org hospeda os scans (`bstj27-3-379`, `bstj27-4-623`, `bstj29-2-147`), mas o status de copyright nos EUA não foi verificado e, no Brasil, ambos são protegidos (Shannon até 2072; Hamming morreu em 1998). O scan de Hamming não tem camada de texto (0 linhas no `pdftotext`) e foi descartado. Só ficha.
5. **Wald 1945:** o Project Euclid devolve uma página de 1,1 KB (não o PDF) ao `curl`. Não contornei. O artigo é da Institute of Mathematical Statistics; só ficha.
6. **Weber 1969 e Stocks 2000:** APS, licença padrão (Crossref); não baixados.
7. **Wood 1904:** a camada OCR do Zenodo é ruim e a cópia da SMU (https://www.physics.smu.edu/pseudo/Threshold/Wood1904.pdf) é só imagem (0 caracteres). Precisa de OCR melhor antes de qualquer aspa.
8. **DOE 2004:** só a cópia de terceiro (lenr-canr.org); a página `science.osti.gov/-/media/bes/pdf/Reports/LENR.pdf` e `osti.gov/servlets/purl/20114187` deram 404.
9. **PRD 93, 122003** (primeiros resultados da busca de buraco negro binário, com o método de fundo): o APS devolveu HTML ao `curl`; não baixado. É CC BY 3.0 pelo padrão da série, mas isso não foi conferido.
10. A busca na web (Brave) tem limite de 1 requisição por segundo; nenhuma URL foi inventada: as que aparecem acima foram abertas com `curl -I` ou baixadas.

## F. Lacunas (obras importantes não obtidas)

- **Injeção cega do LIGO ("Big Dog", 2010) e a análise cega do LIGO:** o artigo da colaboração com o relato do cegamento (quem sabia, quando foi aberta a caixa) não foi obtido; só a página do GWOSC. Não localizei o artigo de colaboração com licença livre e DOI confirmado. Procurar na lista de publicações da LIGO (dcc.ligo.org) e no arXiv.
- **Wald 1945**, **Dicke 1946**, **Michels e Curtis 1941**, **Hamming 1950**, **Benzi 1981**, **Gammaitoni 1998**, **Stocks 2000**, **Weber 1969**, **MacCoun e Perlmutter 2015**, **Carpenter 2012**, **Cover e Thomas 1991**: protegidos, só ficha.
- **Dieharder** (R. G. Brown, Duke, GPL): documentação não baixada; a página citada em `pesquisa/intersecoes/fonte-de-aleatoriedade-e-sensores.md` é https://webhome.phy.duke.edu/~rgb/General/dieharder.php (não aberta nesta sessão).
- **Langmuir em *Physics Today* 1989:** só PDF pago; a transcrição de 1968 está em `local/`.
- **Relatório ERAB/DOE de 1989 sobre fusão a frio:** não buscado; seria obra do governo dos EUA.
- **Revisão de ressonância estocástica de Gammaitoni et al. 1998 em acesso aberto:** não localizada; a revisão CC BY disponível é a de McDonnell e Abbott 2009.
- **Weber, erro de programa (Douglass):** só fonte secundária (Wikipedia, Collins). Falta artigo primário sobre o erro.
- **Verificação dos números do canal do projeto** (1,35 × 10⁸ bits, 3,5 × 10⁷, etc.): vêm de `sinal-fraco-em-ruido.md`; os teoremas de base (Shannon 11, MacKay cap. 1) estão no corpus, mas as contas não foram refeitas nesta tarefa.

## G. Auditoria de licença (2026-12-11)

Critério (igual ao do `README.md`): `pd/` só leva obra livre no Brasil **e** nos EUA, ou com licença CC0/CC BY explícita. Na dúvida, `local/`.

- **Licença livre explícita (5):** LIGO PRL 116, 061102 e CQG 33, 134001 (CC BY 3.0, rodapé do PDF e Crossref); Bierman et al. 2016 e McDonnell e Abbott 2009 (CC BY, XML do PMC); página do GWOSC (CC BY 4.0, metadado factual de catálogo).
- **Domínio público (1):** Wood 1904 (EUA: publicado antes de 1931; Brasil: Wood morreu em 1955, livre desde 1/jan/2026).
- **Movidos de `pd/` para `local/` na auditoria final:** NIST SP 800-90B, NIST SP 800-22 Rev. 1a e DOE 2004. Obra do governo dos EUA é livre nos EUA (17 USC 105), mas o fundamento no Brasil está em dúvida; o próprio cabeçalho dos arquivos registra a ressalva. Ver B e E.1.
- **Fichas:** só paráfrase e citações curtas com localizador; a maior citação das 11 fichas tem 13 palavras.
- **Tamanho:** nenhum arquivo de `pd/` passa de 20 MB (o maior, o PDF do CQG, tem 3,8 MB e fica fora do git pelo `*.pdf` da raiz).
- **`.gitignore`:** `local/` coberto por `fontes/.gitignore` (`*/local/`), conferido com `git check-ignore -v` nos arquivos movidos.
