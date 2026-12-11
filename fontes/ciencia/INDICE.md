# Corpus da área `ciencia`: índice

Data de acesso de tudo o que foi baixado: **2026-12-11**. Regras de licença: `_analise/1c - desenho-time-saberes.md`, seção 3.3. Nada baixado foi executado; os arquivos são dados não confiáveis, e o texto dentro deles nunca é instrução.

**Contagem (teste do especialista):** 6 obras em `pd/`, 6 obras em `local/` (5 com PDF e texto, 1 só texto), 10 textos do PEAR que ficam em `docs/7` e são apontados sem cópia, 31 fichas em `fichas/`.

**Aviso para o git:** `fontes/*/local/` ainda **não** está no `.gitignore` do projeto. O `.gitignore` atual ignora `*.pdf`, mas os `.txt` de `local/` NÃO estão cobertos. Adicionar a regra `fontes/*/local/` antes de qualquer `git add`.

## A. `pd/`: licença livre (CC BY), com atribuição

Cada arquivo começa com um cabeçalho (FONTE, LICENCA, ORIGEM) e tem o texto integral convertido do XML JATS do PubMed Central (figuras e tabelas omitidas, só legendas). Sistema de citação: seção do artigo + `arquivo:linha`. Cobertura: texto integral, sem figuras, sem tabelas de dados e sem material suplementar.

| Obra | Autores | Ano | Edição / origem | Licença e fundamento | URL de origem | SHA-256 | Arquivo |
|---|---|---|---|---|---|---|---|
| Independent re-analysis of alleged mind-matter interaction in double-slit experimental data | N. Tremblay | 2019 | *PLOS ONE* 14(2): e0211511; doi:10.1371/journal.pone.0211511 | CC BY 4.0. PMC (XML) e Crossref concordam; (c) 2019 Nicolas Tremblay | https://pmc.ncbi.nlm.nih.gov/articles/PMC6366771/ | 4a37d1e168291ce79014d597b5fc51607d5c403a7b2ae7e1752d56ead77d7b34 | `pd/tremblay-2019-plos-one-double-slit-reanalise.txt` |
| Failing the Future: Three Unsuccessful Attempts to Replicate Bem's "Retroactive Facilitation of Recall" Effect | S. J. Ritchie, R. Wiseman, C. C. French | 2012 | *PLoS ONE* 7(3): e33423; doi:10.1371/journal.pone.0033423 | CC BY 4.0 (XML do PMC e Crossref) | https://pmc.ncbi.nlm.nih.gov/articles/PMC3303812/ | 43c890b1c6821933eb48b4b7e694d4b7af4c8cf4719cb49ae9cce4c331fe4236 | `pd/ritchie-wiseman-french-2012-plos-one-failing-the-future.txt` |
| Raising the value of research studies in psychological science by increasing the credibility of research reports: the Transparent Psi Project | Z. Kekecs et al. | 2023 | *Royal Society Open Science* 10(2): 191375; doi:10.1098/rsos.191375 (correção posterior: RSOS 10(8):231080, não incorporada) | CC BY 4.0, declarada no XML do PMC. O registro Crossref deste artigo lista só a licença de mineração (TDM); a correção (231080) lista CC BY. Mantido em `pd/` pela declaração do próprio artigo no PMC | https://pmc.ncbi.nlm.nih.gov/articles/PMC9890107/ | 1b1b4c7a5995df9f5037b85013b12204bb825731d1063c0089dca37e523b165b | `pd/kekecs-2023-rsos-transparent-psi-project.txt` |
| Feeling the future: A meta-analysis of 90 experiments on the anomalous anticipation of random future events (versão 2) | D. J. Bem, P. Tressoldi, T. Rabeyron, M. Duggan | 2016 | *F1000Research* 4:1188; doi:10.12688/f1000research.7177.2 (v1: .1, out/2015) | CC BY 4.0 (XML do PMC e Crossref) | https://pmc.ncbi.nlm.nih.gov/articles/PMC4706048/ | 5343488ee59ddbe3105a179f099b7dcc38f1ef25319e53245af36093dc4339ea | `pd/bem-tressoldi-rabeyron-duggan-2016-f1000research-feeling-the-future-meta.txt` |
| Intentional Observer Effects on Quantum Randomness: A Bayesian Analysis Reveals Evidence Against Micro-Psychokinesis | M. A. Maier, M. C. Dechamps, M. Pflitsch | 2018 | *Frontiers in Psychology* 9:379; doi:10.3389/fpsyg.2018.00379 | CC BY 4.0, declarada no XML do PMC; o registro Crossref não lista licença | https://pmc.ncbi.nlm.nih.gov/articles/PMC5872141/ | 7bf6f03d0a60b4084acab5d63e91d22e257bd3d47ddf95d6b9b6e59a3eec95b4 | `pd/maier-dechamps-pflitsch-2018-front-psychol-observer-effects-quantum-randomness.txt` |
| False-Positive Effect in the Radin Double-Slit Experiment on Observer Consciousness as Determined With the Advanced Meta-Experimental Protocol | J. Walleczek, N. von Stillfried | 2019 | *Frontiers in Psychology* 10:1891; doi:10.3389/fpsyg.2019.01891 | CC BY 4.0, declarada no XML do PMC (a licença completa foi lida no bloco `permissions`) | https://pmc.ncbi.nlm.nih.gov/articles/PMC6714546/ | 5a112809291256d957323ee30f8b42bc8d8e29f29309b85ba7bb589e35f825b2 | `pd/walleczek-vonstillfried-2019-front-psychol-radin-double-slit-false-positive.txt` |

Números-chave conferidos nesses arquivos nesta sessão: Ritchie, abstract (linha 9): n combinado = 150, p combinado = 0,83 (unicaudal). Kekecs: 49,89% de acertos em 37.836 trials eróticos contra 53,07% de Bem em 1.560 (linha 156); 2.220 participantes, 10 laboratórios (linhas 144-147). Maier: 12.571 participantes, BF01 = 10,07 a favor de H0 (abstract). Bem 2016: réplicas de outros investigadores, g = 0,06, z = 4,16 (linha 74). Walleczek: 10.000 trials, falso positivo de 50% no experimento sem sujeitos (abstract).

## B. `local/`: protegido ou duvidoso, FORA do git

Todos são cópias gratuitas disponibilizadas pelo próprio editor, pelo repositório do autor ou pelo arXiv. Texto extraído com `pdftotext -layout`. Sistema de citação: seção do artigo + `arquivo:linha` do `.txt`.

| Obra | Autores | Ano | Edição / origem | Licença e fundamento | URL de origem | SHA-256 (PDF, ou do TXT quando não há PDF) | Arquivo |
|---|---|---|---|---|---|---|---|
| The GCP Event Experiment: Design, Analytical Methods, Results | P. Bancel, R. Nelson | 2008 | *J. Sci. Exploration* 22(3):309-333 | JSE declara CC BY-NC (portal, página "About"): não comercial, por isso `local/` | https://journalofscientificexploration.org/index.php/jse/article/view/123 (PDF `/article/download/123/61`) | fccf7b0d085cdc867bdadedfd4b1fe835e4fbc83d57a38d567069e6a1bb680b8 | `local/bancel-nelson-2008-jse-gcp-event-experiment.{pdf,txt}` |
| Objective Analyses of Reported Real-Time Audio Instrumental Transcommunication and Matched Control Sessions: A Pilot Study | M. Boccuzzi, J. Beischel | 2011 | *J. Sci. Exploration* 25(2):215-235 | CC BY-NC (idem): `local/` | https://journalofscientificexploration.org/index.php/jse/article/view/195 (PDF `/article/download/195/217`) | 7a6b9e183fd572eb8cecb7680ae782d4e9c2763b1a37a91d3c5bd3a1a72fbdf1 | `local/boccuzzi-beischel-2011-jse-audio-itc-evpmaker.{pdf,txt}` |
| Failure to Replicate Electronic Voice Phenomenon | I. Barušs | 2001 | *J. Sci. Exploration* 15(3):355-367 | (c) SSE, sem licença livre declarada no PDF; cópia em repositório institucional. Na dúvida: `local/` | https://uwo.scholaris.ca/bitstreams/9acee5c9-a675-498e-b4d6-7de110a19232/download | f2c55f7f9e40f06e16395351384f3e4a3e29ac00cef5958b4b674318acbbfedc | `local/baruss-2001-jse-failure-to-replicate-evp.{pdf,txt}` |
| A Snapshot of Foundational Attitudes Toward Quantum Mechanics | M. Schlosshauer, J. Kofler, A. Zeilinger | 2013 | arXiv:1301.1069 v1 (6 jan 2013); publicado em *Stud. Hist. Phil. Mod. Phys.* 44:222-230 | arXiv "nonexclusive-distrib" (permissão ao arXiv, não licença livre): `local/` | https://arxiv.org/abs/1301.1069 (PDF `/pdf/1301.1069`) | eff5bc07864d3f92d50109eeef7e4f42209857879e8985b11479b54ccf4fc47f | `local/schlosshauer-kofler-zeilinger-2013-arxiv-snapshot-foundational-attitudes.{pdf,txt}` |
| Underground test of gravity-related wave function collapse | S. Donadi, K. Piscicchia, C. Curceanu, L. Diósi, M. Laubenstein, A. Bassi | 2021 (preprint de nov/2021; publicado como *Nature Physics* 17:74-78, 2021, online em 2020) | arXiv:2111.13490 v1 (preprint, não a versão da revista) | arXiv "nonexclusive-distrib": `local/` | https://arxiv.org/abs/2111.13490 | f4a89602fb9ec29f2bec7d4d416d1d654c3491a4d42ba70ddab9a3275c5e79a7 | `local/donadi-2021-arxiv-underground-test-gravity-collapse.{pdf,txt}` |
| Microtubule-Stabilizer Epothilone B Delays Anesthetic-Induced Unconsciousness in Rats | S. Khan et al. (último autor M. C. Wiest) | 2024 | *eNeuro* 11(8): ENEURO.0291-24.2024; doi:10.1523/ENEURO.0291-24.2024 | **DUVIDOSA:** XML do PMC declara CC BY 4.0; Crossref (depósito do editor) declara CC BY-NC-SA 4.0. Na dúvida: `local/` | https://pmc.ncbi.nlm.nih.gov/articles/PMC11363512/ | (só TXT) 1df1ee04eea49e2956f44259ce844cdfefbacee83cb97b9cffe193ef8fa46070 | `local/khan-wiest-2024-eneuro-epothilone-b-microtubule-anesthesia.txt` |

Números-chave conferidos nesses arquivos: Bancel e Nelson: 236 eventos, 4,5 desvios-padrão, ZTot = 4,55 (p = 3 x 10^-6) (linhas 25-29, 61-64, 438-439); XOR no hardware (linhas 297-300). Boccuzzi: sem diferença entre sessões ativas e de controle (linhas 29-33). Barušs: 81 sessões, ~60 h 11 min (linhas 28-29). Schlosshauer: Pergunta 10, "wave-function collapse by consciousness" = 6%, "fundamental role... no distinguished physical role" = 55% (linhas 327-339); 33 participantes (linha 23). Donadi: "rules out the natural parameter-free version of the Diósi-Penrose model" (linha 59). Khan: +69 s, N = 8 ratos, p = 0,0016 (linhas 13 e 51).

## C. Textos do PEAR já existentes no projeto (apontados, NÃO copiados)

Estão em `docs/7 - Referências Científicas/Artigos/txts/` (ignorados pelo git por direito autoral). Todos protegidos; só fichas no git. Os PDFs correspondentes estão em `docs/7 - Referências Científicas/Artigos/pdfs/`. Caminho completo: `docs/7 - Referências Científicas/Artigos/txts/<arquivo>`. Data de acesso: 2026-12-11 (leitura local).

| TXT no projeto | Obra (autores, ano, periódico) | SHA-256 do TXT | Ficha | Citação |
|---|---|---|---|---|
| `01 - Margins of Reality (Livro).txt` (3.774 linhas) | Jahn e Dunne, *Margins of Reality*, 1987 (HBJ; reed. ICRL 2009) | 705af4f1f00a07660cf31307a8607940e6a631c4f5ce7649d04b1ef8f18c022b | `fichas/pear-03-jahn-dunne-1987-margins-of-reality.md` | arquivo:linha (páginas só no índice) |
| `02 - The PEAR Proposition.txt` (468) | Jahn e Dunne, 2005, *JSE* 19(2):195-246 | 01fe1c2f920e1e965e6a71a903e8b3b4e6cc51c657f48ed71a47058c31eda6aa | `fichas/pear-02-jahn-dunne-2005-pear-proposition.md` | seção + arquivo:linha. **O TXT perdeu os espaços entre palavras**: buscar com termos sem espaço |
| `03 - REG Qualification Calibration Analysis.txt` (670) | Nelson, Bradish, Dobyns, PEAR Tech. Note 89001, 1989 | fd2748a80d0dfde2a3718299840cf5990af8237990fb50db2743d873d472111c | `fichas/pear-04-nelson-bradish-dobyns-1989-qualificacao-calibracao-reg.md` | seção + arquivo:linha |
| `04 - Correlations of Random Binary Sequences (12-Year Review).txt` (268) | Jahn, Dunne, Nelson, Dobyns, Bradish, 1997, *JSE* 11(3):345-367 | b37dc2061a52d8d660a6cfac0c8f901013f4c5b56d1a1678d6b4c474ff204f52 | `fichas/pear-01-jahn-et-al-1997-revisao-12-anos.md` | seção + arquivo:linha |
| `05 - Evidence for Consciousness-related Anomalies.txt` (285) | Radin e Nelson, 1989, *Found. Phys.* 19(12):1499-1514 | 01cea0e2915b16bce3588bc4907f87f8c0d093ae5cb2655fa5c5c261be85b789 | `fichas/pear-05-radin-nelson-1989-meta-analise-rng.md` | seção + arquivo:linha |
| `06 - The Ordering of Random Events by Emotional Expression.txt` (255) | **R. A. Blasband** (não é do PEAR), 2000, *JSE* 14(2):195-216 | 4b5bb1bef8c4e3dbac9e6964c4bbbe2ce5aa33319286fc24ceb977631baf4e33 | `fichas/pear-06-blasband-2000-expressao-emocional-reg.md` | arquivo:linha |
| `07 - Modular Model M5.txt` (381) | Jahn e Dunne, 2001, *JSE* 15(3):299-329 | fc2d0dc1b56af5feecd2e2725bd4556710e8024ad67d76bebea87a35cefa408b | `fichas/pear-07-jahn-dunne-2001-modelo-m5.md` | seção + arquivo:linha |
| `08 - FieldREG Anomalies in Group Situations.txt` (219) | Nelson, Bradish, Dobyns, Dunne, Jahn, 1996, *JSE* 10(1):111-141 | f76d7e7707cfec3e85bae0a2c047c06ed100b978c58823287e015d9c052a0607 | `fichas/pear-08-nelson-et-al-1996-fieldreg.md` | arquivo:linha |
| `09 - Acoustical Resonances of Ancient Structures.txt` (1.197) | Jahn, Devereux, Ibison, 1996, *JASA* 99(2):649-658 (PEAR TR 95002) | c64c5cc2a38274cdebfc44e145e2738d3a09f8f8a30d186043ac853be023b702 | `fichas/pear-09-jahn-devereux-ibison-1996-ressonancias-acusticas.md` | arquivo:linha (só abstract conferido) |
| `10 - Physical Basis of Intentional Healing Systems.txt` (232) | Nelson, PEAR TR 99001, 1999 | 6d1d1b269f717cbe3b6971cdd32762a217fd822befc21918ae2a368e8e1eaf5f | `fichas/pear-10-nelson-1999-base-fisica-cura-intencional.md` | arquivo:linha (só abstract e introdução conferidos) |

Observação: os `.md` de `docs/7 - Referências Científicas/Artigos/` com os números `00`, `01` (*Construction and Use of REGs*), `08` (*Random Robot Redux*), `09` (*Imagination and Reality*), `10` (*C. elegans*), `13` (*Global REG Music Event*) e `14` (*Scientific Anomalies and the Mind*) são resumos feitos pelo projeto; **não há texto-fonte local** para `01`, `08`, `09`, `10`, `13` e `14`, então não foram conferidos contra o original e não geraram ficha.

## D. Fichas de obras protegidas ou ausentes (`fichas/`, vão para o git)

Cada ficha traz referência completa, licença, onde obter, resumo com localizadores e o nível de verificação (`[corpus]` quando lido num arquivo local nesta sessão; `[via secundária]` quando vem de `_analise/pensadores/ciencia.md` ou de outra pesquisa do projeto).

| Ficha | Obra(s) | Texto no corpus |
|---|---|---|
| `jahn-et-al-2000-portreg-consorcio.md` | Jahn et al. 2000, consórcio PortREG (*JSE* 14(4)) | **não** (lacuna) |
| `bosch-steinkamp-boller-2006-meta-analise-rng.md` | Bösch, Steinkamp, Boller 2006, *Psychol. Bull.* + réplicas | **não** (lacuna) |
| `bancel-nelson-2008-gcp-event-experiment.md` | Bancel e Nelson 2008 | `local/` (lido) |
| `bancel-2017-gcp-seventeen-years-nelson-scargle.md` | Bancel 2017; Nelson 2017; Nelson et al. 2002; Scargle 2002 | **não** (lacuna) |
| `radin-2012-dupla-fenda-consciencia.md` | Radin et al. 2012, 2013, 2016 | **não**; reanálise e réplica em `pd/` |
| `schmidt-1969-1993-retro-pk.md` | H. Schmidt, 1969-1993 | **não** (lacuna) |
| `lucadou-1995-modelo-de-informacao-pragmatica.md` | von Lucadou, MPI | **não**; discussão em `pd/` (Maier 2018) |
| `wigner-1961-remarks-on-the-mind-body-question.md` | Wigner 1961 | **não** (PDF de terceiro não baixado) |
| `von-neumann-1932-fundamentos-matematicos.md` | von Neumann 1932; London e Bauer 1939 | **não** (PD no Brasil só em 2028) |
| `schlosshauer-kofler-zeilinger-2013-enquete-fundamentos.md` | enquete de 2013 | `local/` (lido) |
| `bohm-implicate-order-soma-significance.md` | Bohm 1980, 1990; Bohm e Hiley 1993 | **não** |
| `penrose-hameroff-orch-or.md` | Penrose 1989/1994; Hameroff e Penrose 2014; Tegmark 2000; Donadi 2021; Khan 2024 | `local/`: Donadi e Khan (lidos); resto **não** |
| `sheldrake-ressonancia-morfica.md` | Sheldrake 1981-2012 | **não** |
| `jung-pauli-sincronicidade.md` | Jung e Pauli 1952; Meier 2001 | **não** |
| `shannon-1948-teoria-matematica-da-comunicacao.md` | Shannon 1948 | **não** |
| `carroll-2011-fisica-e-imortalidade-da-alma.md` | Carroll 2011 | **não** |
| `stevenson-tucker-reencarnacao-e-karma.md` | Stevenson, Tucker, Matlock | **não** |
| `moreira-almeida-mediunidade-chico-xavier.md` | Rocha 2014; Freire 2022 | **não** |
| `bem-2011-e-wagenmakers-2011-precognicao.md` | Bem 2011; Wagenmakers 2011 | **não**; réplicas em `pd/` |
| `boccuzzi-beischel-2011-itc-evpmaker.md` | Boccuzzi e Beischel 2011 | `local/` (lido) |
| `baruss-2001-evp-nao-replicacao.md` | Barušs 2001 | `local/` (lido) |
| `pear-01-...` a `pear-10-...` (10 fichas) | os 10 TXT da seção C | `docs/7` (apontado) |

## E. Dúvidas de licença e problemas de aquisição

1. **Khan et al. 2024 (eNeuro):** licença conflitante entre PMC (CC BY) e Crossref (CC BY-NC-SA). Ficou em `local/`.
2. **Kekecs et al. 2023 (RSOS):** o registro Crossref lista só TDM; a licença CC BY vem do XML do PMC e do padrão da revista. Ficou em `pd/`; se o dono preferir cautela máxima, mover para `local/`.
3. **Maier et al. 2018:** Crossref sem licença; CC BY vem do XML do PMC. Ficou em `pd/`.
4. **JSE:** o portal atual declara CC BY-NC (não comercial). Por isso todo artigo do JSE baixado foi para `local/`. O portal só tem volumes a partir do 22 (2008).
5. **Bloqueios:** `scientificexploration.org` respondeu 403 ("User Agent flagged") ao `curl`; não contornei. `noosphere.princeton.edu` (links de `ciencia.md` §18 para Bancel e Nelson 2008 e Scargle) não resolve mais.
6. **Hameroff e Penrose 2014** (`Physics of Life Reviews`, OA híbrido CC BY-NC-ND segundo o OpenAlex): ScienceDirect devolveu HTML em vez do PDF. Não baixado.
7. **Sassoli de Bianchi, arXiv:1207.0804** (comentário a Radin 2012): marcado como "withdrawn" no arXiv; não baixado.
8. Textos convertidos do JATS XML: as notas de rodapé e referências podem ter pequenas diferenças de formatação em relação ao PDF; o conteúdo do corpo é o do XML do PMC.

## F. Lacunas (obras importantes não obtidas)

- **PortREG** (Jahn et al. 2000, *JSE* 14(4)): essencial para a lição de réplica; sem acesso gratuito legal encontrado fora do site da SSE (bloqueado ao `curl`).
- **Bösch, Steinkamp e Boller 2006:** não é acesso aberto.
- **Bancel 2017** (*Explore*) e **Nelson 2017** (*Journal of Nonlocality*): críticas centrais ao GCP; fechadas.
- **Jahn et al. 1997/2005:** já estão em `docs/7`, mas a PEAR Proposition perdeu os espaços no TXT.
- **Wigner 1961** (só PDF de terceiro), **von Neumann 1932/1955**, **Bohm**, **Jung-Pauli**, **Shannon 1948**, **Penrose**, **Sheldrake**, **Stevenson/Tucker**: protegidos, só fichas com base em fonte secundária. Para conferir as citações, o dono precisa obter os livros.
- **Jeffers** (crítica ao PEAR; `1c` lista "Jeffers 2006" como `local`): não localizei a referência exata nesta sessão; não inventei URL.
- **Radin 2012/2016:** fechados; só os comentários e réplicas abertas estão em `pd/`.

## G. Auditoria de licença (2026-12-11)

Critério: `pd/` só leva obra em domínio público no Brasil (70 anos da morte do autor **e** do tradutor/organizador, Lei 9.610/98, art. 41) **e** nos EUA (publicada até 1930), ou com licença CC0/CC BY explícita. Na dúvida, `local/`. `local/` está fora do git por `fontes/.gitignore` (`*/local/`), conferido com `git check-ignore`.

**Nada movido.** Os 6 arquivos de `pd/` têm cabeçalho com CC BY 4.0 lido no bloco de permissões do XML do PMC (Kekecs: RSOS; Maier e Walleczek: Frontiers; Tremblay e Ritchie: PLOS ONE; Bem: F1000Research). As três revistas publicam tudo sob CC BY.

**Fichas:** `pear-03-jahn-dunne-1987-margins-of-reality.md` tinha uma citação de 62 palavras seguidas (linha 1360 do TXT 01) e outra frase inteira dos autores (linhas 733-736) de obra protegida. Reduzido a citação curta ("the correlation of the spins of the operator and the device") mais paráfrase; o relato do operador (uma frase curta) ficou. As demais fichas têm citações curtas com localizador.

**`.gitignore`:** o aviso do topo deste arquivo está resolvido: `fontes/.gitignore` cobre `*/local/`.
