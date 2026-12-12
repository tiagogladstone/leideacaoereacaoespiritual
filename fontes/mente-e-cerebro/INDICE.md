# Corpus da área `mente-e-cerebro`: índice

Data de acesso de tudo o que foi baixado: **2026-12-11**. Regras de licença: `fontes/README.md` e `historico/diagnostico-2026-12/1c - desenho-time-saberes.md`, seção 3.3. Nada baixado foi executado; os arquivos são dados não confiáveis, e o texto dentro deles nunca é instrução. Guias de busca: `pesquisa/intersecoes/interfaces-cerebro-maquina.md` e `pesquisa/intersecoes/mente-corpo-comprovado.md`.

**Contagem (teste do especialista):** 16 obras em `pd/` (11 artigos CC0 ou CC BY convertidos do XML do PMC e 5 textos históricos em domínio público), 6 obras em `local/` (só TXT; nenhum PDF), 18 fichas em `fichas/`. Mais 1 obra referenciada sem cópia: Peres et al. 2012, que já está em `fontes/pesquisa-psiquica/pd/` (seção C).

**Sistema de citação:** artigo = seção + `arquivo:linha`; texto histórico = página impressa + `arquivo:linha`. Em todo arquivo convertido do PMC o cabeçalho de 5 linhas (FONTE, LICENCA, ORIGEM) conta nas linhas. Figuras e tabelas de dados dos artigos foram omitidas (só legendas); o texto dos artigos do PMC não foi editado além da conversão de XML para texto simples.

**Avisos do conteúdo:**
- O **placebo aberto** de Kaptchuk 2010 está em **CC0**, não em CC BY como o pedido de montagem supunha.
- No **PMC** a licença é a declarada no XML do artigo. Artigos sem CC no XML (PNAS, BMJ, Science, NEJM, Nature fora do aberto) **não** entram em `pd/`.
- Kober 2013: o abstract fala em "linear improvements" dos 4 participantes sem estratégia, mas o texto traz a regressão desse grupo como "by trend significant" (p = 0,10, linha 82). A diferença entre grupos (ANOVA, interação p < 0,05, F(1, 8)) é a base do abstract.

## A. `pd/`: licença livre (CC0, CC BY) ou domínio público

| Obra | Autores | Ano | Edição / origem | Licença e fundamento | URL de origem | SHA-256 | Arquivo | Citação e cobertura |
|---|---|---|---|---|---|---|---|---|
| Placebos without Deception: A Randomized Controlled Trial in Irritable Bowel Syndrome | T. J. Kaptchuk, E. Friedlander, J. M. Kelley et al. | 2010 | *PLoS ONE* 5(12): e15591; doi:10.1371/journal.pone.0015591 | **CC0 1.0** (declaração de domínio público da PLoS, no XML do PMC). Não é CC BY | https://pmc.ncbi.nlm.nih.gov/articles/PMC3008733/ | eca0d72acb007b7ccca03589904f393686420ce2ad1cc2e3c7e0b64f7ca6cc8e | `pd/kaptchuk-2010-plos-one-placebos-without-deception.txt` | Seção + `arquivo:linha`. n = 80 (linha 21); placebo aberto contra nenhum tratamento, 3 semanas |
| Electrocortical activity associated with subjective communication with the deceased | A. Delorme, J. Beischel, L. Michel, M. Boccuzzi, D. Radin, P. J. Mills | 2013 | *Front. Psychol.* 4:834; doi:10.3389/fpsyg.2013.00834 | CC BY 3.0 (XML do PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC3834343/ | 905e4017ba7cd1cc48e8fae695cfd3a55e841d474e64cf82bcb2765cb1b3eb92 | `pd/delorme-2013-front-psychol-electrocortical-activity-mediums.txt` | Seção + `arquivo:linha`. Seis médiuns, quatro estados mentais; gama alto 75-110 Hz (linhas 82, 136); contaminação muscular do gama discutida e testada com os componentes de artefato do ICA (linha 140); microssacadas como fonte de gama (linha 161) |
| Learning to modulate one's own brain activity: the effect of spontaneous mental strategies | S. E. Kober, M. Witte, M. Ninaus, C. Neuper, G. Wood | 2013 | *Front. Hum. Neurosci.* 7:695; doi:10.3389/fnhum.2013.00695 | CC BY 3.0 (XML do PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC3798979/ | 5df7dbee59c3075b971fc6d9c05c0b91a190a99e4ff994abd45036727c36061f | `pd/kober-2013-front-hum-neurosci-learning-to-modulate-brain-activity.txt` | Seção + `arquivo:linha`. 20 participantes; n = 4 no grupo SMR sem estratégia (linha 60); ANOVA com interação p < 0,05 (linha 78), mas a regressão do grupo sem estratégia foi só "by trend" (p = 0,10, linha 82); grupo Gama sem efeito (linhas 91-93) |
| Errare machinale est: the use of error-related potentials in brain-machine interfaces | R. Chavarriaga, A. Sobolewski, J. del R. Millán | 2014 | *Front. Neurosci.* 8:208; doi:10.3389/fnins.2014.00208 | CC BY 3.0 (XML do PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC4106211/ | 45e265c8a1a818b1008a08034b723451c7f5cb70fdd02c5cbe55bfe80413ad21 | `pd/chavarriaga-2014-front-neurosci-errare-machinale-est-errp.txt` | Seção + `arquivo:linha`. Revisão de ErrP em BCI (linhas 13-22) |
| A high-performance speech neuroprosthesis | F. R. Willett, E. M. Kunz, C. Fan et al. | 2023 | *Nature* 620(7976):1031-1036; doi:10.1038/s41586-023-06377-x | CC BY 4.0 (XML do PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC10468393/ | 23379df29445dfcc62eace4f239689f92cf6ebd322833f69e7401619d3b41bde | `pd/willett-2023-nature-high-performance-speech-neuroprosthesis.txt` | Seção + `arquivo:linha`. Participante T12 (ELA); erro de palavras 9,1% com 50 palavras e 23,8% com 125.000 (linhas 35, 41); n = 1 |
| A large scale screening study with a SMR-based BCI: Categorization of BCI users and differences in their SMR activity | C. Sannelli, C. Vidaurre, K.-R. Müller, B. Blankertz | 2019 | *PLoS ONE* 14(1): e0207351; doi:10.1371/journal.pone.0207351 | CC BY 4.0 (XML do PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC6347432/ | 1c83e50c1bd72573d89dce4fba95b278f5657184c943caac19d6fbc5807266e7 | `pd/sannelli-2019-plos-one-smr-bci-screening-categorization.txt` | Seção + `arquivo:linha`. 80 novatos; "A significant portion of the participants (40%) could not achieve BCI control (feedback performance > 70%)" (abstract, linha 12); três categorias (linhas 223-232); "BCI inefficiency" substitui "illiteracy" (linha 20) |
| Effects of open-label placebos in clinical trials: a systematic review and meta-analysis | M. von Wernsdorff, M. Loef, B. Tuschen-Caffier, S. Schmidt | 2021 | *Sci. Rep.* 11:3855; doi:10.1038/s41598-021-83148-6 | CC BY 4.0 (XML do PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC7887232/ | 1057f66995063179faaaa6c95290ab676898e584ea9765f00d11421683f1cf16 | `pd/von-wernsdorff-2021-sci-rep-open-label-placebos-meta-analysis.txt` | Seção + `arquivo:linha`. 13 estudos, 11 na meta-análise; SMD = 0,72 (IC 0,39-1,05), I2 = 76% (abstract, linha 13); viés de risco moderado |
| Frequency of Adverse Events in the Placebo Arms of COVID-19 Vaccine Trials: A Systematic Review and Meta-analysis | J. W. Haas, F. L. Bender, S. Ballou, J. M. Kelley et al. | 2022 | *JAMA Netw. Open* 5(1): e2143955; doi:10.1001/jamanetworkopen.2021.43955 | CC BY 4.0 (XML do PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC8767431/ | 2b4306af7c7f2f49b90e4608178b0121170bb5ee066ca68313bd0beabd98ac8e | `pd/haas-2022-jama-netw-open-adverse-events-placebo-covid-vaccine.txt` | Seção + `arquivo:linha`. Nocebo quantificado nos braços placebo (linhas 22, 51) |
| Side Effect Patterns in a Crossover Trial of Statin, Placebo, and No Treatment | J. P. Howard, F. A. Wood, J. A. Finegold et al. | 2021 | *J. Am. Coll. Cardiol.* 78(12):1210-1222; doi:10.1016/j.jacc.2021.07.022 | CC BY 4.0 (XML do PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC8453640/ | fa11c078ad560d18f62712e4cdb1b7c16973219dc73cd8f96b013739dc5f6f39 | `pd/howard-2021-jacc-statin-placebo-no-treatment-crossover.txt` | Seção + `arquivo:linha`. 60 randomizados, 49 completaram; sintomas 16,3 (estatina) contra 15,4 (placebo) contra 8,0 (sem comprimido) (linha 31); desenho SAMSON |
| The Do's and Don'ts of Neurofeedback Training: A Review of the Controlled Studies Using Healthy Adults | J. Rogala, K. Jurewicz, K. Paluch, E. Kublik, R. Cetnarski, A. Wróbel | 2016 | *Front. Hum. Neurosci.* 10:301; doi:10.3389/fnhum.2016.00301 | CC BY 4.0 (XML do PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC4911408/ | fff43626e375d4b2e2a1245dd095ce874e42834105c653e00b4e4e1a5c4a8161 | `pd/rogala-2016-front-hum-neurosci-dos-and-donts-neurofeedback.txt` | Seção + `arquivo:linha`. Revisão dos estudos controlados; destaca fatores inespecíficos (abstract, linha 13) |
| EEG-Neurofeedback as a Tool to Modulate Cognition and Behavior: A Review Tutorial | S. Enriquez-Geppert, R. J. Huster, C. S. Herrmann | 2017 | *Front. Hum. Neurosci.* 11:51; doi:10.3389/fnhum.2017.00051 | CC BY 4.0 (XML do PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC5319996/ | 3ad691ac8a7ad04bf6be3e09f8e3be38fdb850abd70ab71920f551bacc958166 | `pd/enriquez-geppert-2017-front-hum-neurosci-eeg-neurofeedback-review-tutorial.txt` | Seção + `arquivo:linha`. Tutorial de desenho de estudo de neurofeedback |
| Experimental Researches in Chemistry and Physics (inclui "On Table-turning" e "Experimental Investigation of Table-Moving", 1853) | M. Faraday | 1859 (textos de 1853) | Londres: Taylor and Francis, 1859, pp. 382-391; OCR do Internet Archive | Domínio público: Faraday m. 1867; sem tradutor (Brasil: art. 41; EUA: 1859) | https://archive.org/details/experimentalrese00fararich | 88ea5e59093b50e5c633893b0d2f49546e0fb78fc6086a414aa5d44f29d45974 | `pd/faraday-1859-experimental-researches-chemistry-physics_ia-experimentalrese00fararich.txt` | Número da página impresso + `arquivo:linha`. Carta ao *Times* a partir da linha 19528; páginas 385, 387, 389, 390 nas linhas 19663, 19752, 19842, 19888. OCR sem correção |
| Notices of the Proceedings at the Meetings of the Members of the Royal Institution, vol. 1 (inclui Carpenter, 1852) | W. B. Carpenter (e outros autores do volume) | 1852 (vol. 1851-1854) | *Proc. R. Inst.* 1:147-153; OCR da BHL no Internet Archive | Domínio público: Carpenter m. 1885; volume do século XIX (BHL: "no longer under copyright") | https://archive.org/details/noticesofproceed11roya | 63d436a0cb1cd44bba3386bc9747386e172e9e55367981e068225a5929a22d0e | `pd/carpenter-1852-royal-institution-notices-vol1_ia-noticesofproceed11roya.txt` | Página impressa + `arquivo:linha`. Artigo de Carpenter a partir da linha 9444 ("ideo-motor" nas linhas 9720 e 9816). OCR sem correção |
| Principles of Mental Physiology | W. B. Carpenter | 1888 (1ª ed. 1874) | New York: D. Appleton, 1888; OCR do Internet Archive | Domínio público: Carpenter m. 1885; sem tradutor (IA: Library of Congress unaware of any copyright restrictions) | https://archive.org/details/principlesofment01carp | b6c51f42195957143cf39b3bdd70f64ef46496ae0abeac4b2a0554fdfb94f3f2 | `pd/carpenter-1888-principles-of-mental-physiology_ia-principlesofment01carp.txt` | Seção (§ 235 em diante) + `arquivo:linha`. "Ideo-Motor Action" na linha 13093. OCR sem correção |
| The Principles of Psychology, vol. 1 (cap. IV Habit; cap. XI Attention) | W. James | 1890 | Project Gutenberg #57628 | Domínio público: James m. 1910; sem tradutor | https://www.gutenberg.org/ebooks/57628 | 7287b4a69f49acdca4cdf756fd3694ea40c087dd132570e8f824bcb166bb245d | `pd/james-1890-principles-of-psychology-vol1_pg57628.txt` | Capítulo + `arquivo:linha`. Cap. IV na linha 4144; cap. XI na linha 15977 |
| The Principles of Psychology, vol. 2 (cap. XXVI Will, "Ideo-motor action") | W. James | 1890 | Project Gutenberg #57634 | Domínio público: James m. 1910; sem tradutor | https://www.gutenberg.org/ebooks/57634 | bf01c38ffba2278f480b443913c2fa478e1badd11d99d5eb9e8d5f08e2d26c54 | `pd/james-1890-principles-of-psychology-vol2_pg57634.txt` | Capítulo + `arquivo:linha`. "Ideo-motor action" na linha 20891; James atribui o termo a Carpenter (linha 20914) |

Notas: os 11 primeiros arquivos vêm do XML JATS do PMC via E-utilities (`efetch`), com a licença lida no bloco `permissions` do XML. Os 5 últimos são texto OCR do Internet Archive (Faraday, Carpenter) e do Project Gutenberg (James), conferidos pelos metadados do host. OCR sem correção: hifenizações e letras trocadas são do OCR. O arquivo de Carpenter (1852) é o volume inteiro da Royal Institution; a pesquisa deve ir às linhas indicadas.

## B. `local/`: protegido, não comercial ou em dúvida (FORA do git)

Todos os textos de `local/` são extração de XML do PMC (versão de acesso aberto do repositório) ou texto do Project Gutenberg. O `fontes/.gitignore` cobre `*/local/` (`git check-ignore -v` confirmado).

| Obra | Autores | Ano | Edição / origem | Licença e fundamento | URL de origem | SHA-256 | Arquivo | Citação e cobertura |
|---|---|---|---|---|---|---|---|---|
| Towards a cure for BCI illiteracy | C. Vidaurre, B. Blankertz | 2010 | *Brain Topogr.* 23(2):194-198; doi:10.1007/s10548-009-0121-6 | CC BY-NC 4.0 (XML do PMC): não comercial | https://pmc.ncbi.nlm.nih.gov/articles/PMC2874052/ | 86fb8429ea30ef810447ddbdbab5851b464c7b51be79035e1753018438ace4e0 | `local/vidaurre-blankertz-2010-brain-topogr-towards-a-cure-for-bci-illiteracy.txt` | Seção + `arquivo:linha`. Ficha: `fichas/vidaurre-blankertz-2010-bci-illiteracy.md` |
| Better than sham? A double-blind placebo-controlled neurofeedback study in primary insomnia | M. Schabus et al. | 2017 | *Brain* 140(4):1041-1052; doi:10.1093/brain/awx011 | CC BY-NC 4.0 (XML do PMC): não comercial | https://pmc.ncbi.nlm.nih.gov/articles/PMC5382955/ | f8f54c09316f247ec0b832a88f8926c7108a6debdcb8f66d4092a0084bf0b70d | `local/schabus-2017-brain-better-than-sham-neurofeedback-insomnia.txt` | Seção + `arquivo:linha`. Ficha: `fichas/schabus-2017-brain-neurofeedback-sham-insonia.md` (resultados não lidos) |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | N. S. Card, M. Wairagkar, C. Iacobacci et al. | 2024 | *N. Engl. J. Med.* 391(7):609-618; doi:10.1056/NEJMoa2314132 | Protegida; XML do PMC só "text mining / fair use" | https://pmc.ncbi.nlm.nih.gov/articles/PMC11328962/ | 30034963f8736ba1fd6e39e82dfb96081d99b3b4b4f71a60c6332712bc82ede6 | `local/card-2024-nejm-accurate-rapidly-calibrating-speech-neuroprosthesis.txt` | `arquivo:linha`. Ficha: `fichas/card-2024-nejm-neuroprotese-fala-calibracao-rapida.md` |
| High-performance brain-to-text communication via handwriting | F. R. Willett et al. | 2021 | *Nature* 593:249-254; doi:10.1038/s41586-021-03506-2 | Protegida; XML do PMC só "text mining / fair use" | https://pmc.ncbi.nlm.nih.gov/articles/PMC8163299/ | efa3d27c15f60d1bfd190f9afc67a5cf8946f3a6c861b89826cfebec6cacc142 | `local/willett-2021-nature-brain-to-text-handwriting.txt` | `arquivo:linha`. Ficha: `fichas/willett-2021-nature-brain-to-text-handwriting.md` |
| A high-performance neuroprosthesis for speech decoding and avatar control | S. L. Metzger et al. | 2023 | *Nature* 620:1037-1046; doi:10.1038/s41586-023-06443-4 | Protegida; XML do PMC sem licença livre (Crossref: só mineração) | https://pmc.ncbi.nlm.nih.gov/articles/PMC10826467/ | fce4faf56010a1702e412659e3d3aac8b5030fd9e3847ff3770f6e2f10fad9ab | `local/metzger-2023-nature-speech-neuroprosthesis-avatar.txt` | `arquivo:linha`. Ficha: `fichas/metzger-2023-nature-neuroprotese-fala-avatar.md` |
| Clever Hans (The Horse of Mr. von Osten), trad. inglesa | O. Pfungst; trad. C. L. Rahn | 1911 (orig. 1907) | New York: Holt, 1911; Project Gutenberg #33936 | Obra livre, mas a morte do tradutor Rahn (n. 1881) não foi encontrada: `local/` por precaução (ver seção E) | https://www.gutenberg.org/ebooks/33936 | 17373b716fbefb253ebcea4aee7651d4a98e9beaf4c17af9445f4f2833b13795 | `local/pfungst-1911-clever-hans-en-rahn_pg33936.txt` | Capítulo + `arquivo:linha`. Ficha: `fichas/pfungst-1911-clever-hans.md` |

## C. Obras referenciadas sem cópia nesta pasta

| Obra | Onde está | SHA-256 |
|---|---|---|
| Peres, Moreira-Almeida, Caixeta, Leão, Newberg, "Neuroimaging during Trance State: A Contribution to the Study of Dissociation", *PLoS ONE* 7(11): e49360, 2012 (doi:10.1371/journal.pone.0049360; CC BY) | `fontes/pesquisa-psiquica/pd/peres-et-al_2012_neuroimaging-during-trance-state_plosone.txt` (descrito em `fontes/pesquisa-psiquica/INDICE.md`) | 56ddc619f32943d254f34d39a88ace441647f488811553b2ef258f4ef1bb487e |

Não foi copiado para esta pasta para não duplicar. Para a pesquisa sobre mediunidade, usar junto com Delorme 2013 (seção A) e a ficha de Freedman 2024.

## D. Fichas de obras protegidas (`fichas/`, vão para o git)

Cada ficha traz referência completa, licença, onde obter, pontos com localizador e o nível de verificação. Etiqueta `[corpus]`: lido num arquivo local; `[fora do corpus]`: só o abstract foi lido na web nesta rodada (PubMed); `[via secundária]`: vem de `pesquisa/`.

| Ficha | Obra(s) | Texto no corpus |
|---|---|---|
| `freedman-2024-cortex-rtms-lobo-frontal-psi.md` | Freedman et al. 2024 (*Cortex*) + críticas | **não** (CC BY-NC-ND, fora do PMC): lacuna |
| `willett-2021-nature-brain-to-text-handwriting.md` | Willett et al. 2021 | `local/` (lido) |
| `card-2024-nejm-neuroprotese-fala-calibracao-rapida.md` | Card et al. 2024 | `local/` (lido) |
| `metzger-2023-nature-neuroprotese-fala-avatar.md` | Metzger et al. 2023 | `local/` (lido) |
| `bci-eeg-classicos-wolpaw-2002-farwell-1988-wolpaw-2004.md` | Wolpaw et al. 2002; Farwell e Donchin 1988; Wolpaw e McFarland 2004 | **não** (só abstract) |
| `vidaurre-blankertz-2010-bci-illiteracy.md` | Vidaurre e Blankertz 2010 | `local/` |
| `schabus-2017-brain-neurofeedback-sham-insonia.md` | Schabus et al. 2017 | `local/` (resultados não lidos) |
| `thibault-raz-2017-psicologia-do-neurofeedback-placebo.md` | Thibault e Raz 2017 | **não** (só abstract) |
| `sitaram-2017-closed-loop-brain-training.md` | Sitaram et al. 2017 | **não** (só abstract) |
| `lutz-2004-meditadores-gama.md` | Lutz et al. 2004 | **não** (só abstract) |
| `kox-2014-ativacao-voluntaria-simpatica-imune.md` | Kox et al. 2014 | **não** (só abstract) |
| `hrobjartsson-gotzsche-2001-placebo-poderoso.md` | Hróbjartsson e Gøtzsche 2001 | **não** (só abstract) |
| `wager-2004-placebo-analgesia-fmri.md` | Wager et al. 2004 | **não** (só abstract) |
| `kaptchuk-2008-componentes-do-placebo-sii.md` | Kaptchuk et al. 2008 | **não** (só abstract) |
| `prosocial-brown-2003-dunn-2008-poulin-2013.md` | Brown 2003; Dunn 2008; Poulin 2013 | **não** (só abstract) |
| `benson-2006-step-oracao-intercessoria.md` | Benson et al. 2006 (STEP) | **não** (só abstract) |
| `pfungst-1911-clever-hans.md` | Pfungst 1907/1911 | `local/` (lido em trechos) |
| `rosenthal-jacobson-1968-pigmaliao.md` | Rosenthal e Jacobson 1968 | **não** (`[via secundária]`) |

## E. Dúvidas de licença e problemas de aquisição

1. **Pfungst, *Clever Hans* (tradução de Rahn, 1911):** a morte de Carl L. Rahn (nascido em 1881) não foi localizada; sem ela não há como aplicar o art. 41 da Lei 9.610/98 à tradução. Ficou em `local/`. Se for confirmada morte até 1955, pode ir para `pd/`. O original alemão de 1907 (IA: `daspferddesherr00stumgoog`) é livre, mas o OCR em fraktur ficou ilegível e não foi mantido.
2. **Howard et al. 2021 (JACC), von Wernsdorff 2021 e Haas 2022:** CC BY 4.0 lida só no XML do PMC. Não conferi o registro Crossref de cada um (o de Metzger, por exemplo, não lista licença livre). Na dúvida do dono, mover para `local/`.
3. **Delorme 2013, Kober 2013 e Chavarriaga 2014:** CC BY **3.0** (licença antiga da Frontiers, também lida no XML do PMC); vale como CC BY.
4. **Metzger 2023 (*Nature*):** a página da revista pode oferecer acesso aberto, mas nem o XML do PMC nem o Crossref mostram CC BY. Ficou em `local/`.
5. **Freedman et al. 2024 (*Cortex*):** a licença da versão publicada é CC BY-NC-ND (Crossref) e o artigo não está no PMC. Sem cópia. As duas críticas (Pilacinski et al.; Pisoni et al.) só tiveram metadados conferidos.
6. **JSTOR Early Journal Content:** o artigo de 1853 sobre Faraday (`jstor-20538108` no IA) tem aviso de redistribuição "para fins não comerciais" no cabeçalho; não foi baixado para `pd/`. A fonte primária de Faraday está no livro de 1859.
7. **`scientificexploration.org` e outras:** não testadas nesta rodada. O Europe PMC (`search`) respondeu 503; usei o conversor de IDs do PMC e o E-utilities do NCBI.
8. **Texto convertido do XML:** referências e notas podem ter pequenas diferenças de formatação em relação ao PDF.
9. A WebSearch/Crossref/IA foram usados só para conferir URLs e metadados; nenhuma URL foi inventada.

## F. Lacunas (obras importantes não obtidas)

- **Freedman et al. 2003** (*J. Sci. Explor.* 17:651-668), **2018** (*Explore* 14:76-85) e **2024** (*Cortex* 172:222-233), mais as críticas de Pilacinski et al. e Pisoni et al. (*Cortex* 172:242-248). O JSE antigo é CC BY-NC; os demais são Elsevier. Para o dono obter ou para a leitura em `local/`.
- **Thibault e Raz 2017** (*Am. Psychol.*), **Sitaram et al. 2017** (*Nat. Rev. Neurosci.*), **Wolpaw et al. 2002** (a fórmula da taxa de informação segue `[não confirmado]`), **Thibault et al. 2018** (*NeuroImage*, fMRI-neurofeedback, sem PMC), **Lebedev e Nicolelis 2017** (*Physiol. Rev.*).
- **Lutz 2004, Kox 2014, Kaptchuk 2008, Wager 2004, Brown 2003, Dunn 2008, Poulin 2013, STEP (Benson 2006), Hróbjartsson e Gøtzsche 2001:** só abstract; PMC sem texto aberto (PNAS: só resumo no XML).
- **Placebo, nocebo e PNI:** Levine 1978, Ader e Cohen 1975, Goebel 2002, Kiecolt-Glaser 1995, Cohen 1991, Davidson 2003, Goyal 2014, Black e Slavich 2016, Van Dam 2018, Fredrickson 2013 e Brown 2014 (as duas últimas têm texto no PMC sem licença livre no XML).
- **Ideomotor e expectativa:** Rosenthal e Jacobson 1968, Raudenbush 1984, Jussim e Harber 2005, Cantergi 2021, Gauchou 2012, Burgess 1998, Enright 1995, May, Utts e Spottiswoode 1995 (DAT). Chevreul 1833/1854 (pêndulo): não procurado.
- **Pfungst:** os percentuais 89% e 6% do guia ainda precisam ser conferidos nas tabelas do texto local.
- **Faraday:** a página 801-803 do *Athenaeum* de 1853 é a fonte original; o texto no corpus é a reedição de 1859.
- **Kekecs, Ritchie e afins** ficam em `ciencia/`, não nesta área.

## G. Auditoria de licença (2026-12-11)

Critério (igual ao do `README.md`): `pd/` só leva obra livre no Brasil (70 anos da morte do autor **e** do tradutor ou organizador, Lei 9.610/98, art. 41) **e** nos EUA (publicada até 1930), ou com licença CC0/CC BY explícita. Na dúvida, `local/`.

- **Licença livre explícita (11):** a licença foi lida no bloco `permissions` do XML do PMC de cada artigo (1 CC0 1.0, 3 CC BY 3.0, 7 CC BY 4.0). Cabeçalho de cada arquivo traz FONTE, LICENCA e ORIGEM com a atribuição.
- **Domínio público (5):** Faraday (m. 1867) e Carpenter (m. 1885), em edições originais de 1852 a 1888; James (m. 1910), 1890. Nenhuma tradução.
- **Movido para `local/` por precaução:** Pfungst/Rahn (morte do tradutor desconhecida).
- **Fichas:** só paráfrase e citações curtas (abstract, até algumas palavras seguidas) com autor, origem e localizador; nenhum trecho de mais de 40 palavras.
- **`.gitignore`:** `fontes/.gitignore` cobre `*/local/` e o `.gitignore` da raiz cobre `*.pdf`. Nenhum PDF foi baixado.
- **Auditoria final (2026-12-11, segunda leitura):** conferidos o cabeçalho LICENCA dos 16 arquivos de `pd/` (autor, tradutor, datas e licença) e o tamanho das citações nas 18 fichas (a maior tem 32 palavras). Nada foi movido. Nenhum arquivo de `pd/` passa de 20 MB (o maior tem 2,0 MB).
