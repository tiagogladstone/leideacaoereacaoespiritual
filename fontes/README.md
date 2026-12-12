# fontes/: corpus do time de saberes

Textos primários que os especialistas consultam com Grep e citam com `arquivo:linha`. Desenho completo: `historico/diagnostico-2026-12/1c - desenho-time-saberes.md`, seção 3. Regras de evidência e de interseção: `REGRAS.md`.

## Estrutura

```
fontes/
  README.md      este arquivo
  REGRAS.md      regras de evidência e de interseção
  .gitignore     */local/  (tudo em local/ fica fora do git)
  <área>/
    INDICE.md    uma linha por obra: autor, ano, tradutor, sistema de citação,
                 licença e fundamento, URL, data de acesso, SHA-256, cobertura
    pd/          domínio público ou CC0/CC BY: vai para o git
    local/       protegido, não comercial ou em dúvida: fica só no disco
    fichas/      obra protegida: paráfrase + citação curta com localizador: vai para o git
```

## Áreas e contagem (auditoria final de 2026-12-11)

São 8 áreas. Contagem em arquivos de texto: em `pd/`, os `.txt` (os PDFs de `sinal-e-metodo/pd/` ficam fora do git pelo `*.pdf` da raiz e não entram na conta); em `local/`, cada obra conta uma vez, mesmo quando há PDF e TXT. Peso de `pd/` = soma do tamanho dos arquivos de texto, em MB decimais.

| Área | Conteúdo principal | `pd/` | `local/` | `fichas/` | Peso de `pd/` |
|---|---|---|---|---|---|
| `espiritismo` | Kardec em francês (LE, LM, ESE, CI, Gênese, *Revue Spirite*); traduções FEB em `local/` | 14 | 23 | 9 | 11,8 MB |
| `oriente` | Upanishads (Müller, Paramananda), Gita (Arnold, Telang), Yoga Sutras (Johnston), Dhammapada (Müller), Cânone Pāli em tradução antiga (Rhys Davids, Chalmers, Woodward em `pd/`; Woodward/Hare no Aṅguttara em `local/`); Sujato removido a pedido do tradutor | 11 | 12 | 11 | 7,4 MB |
| `abraamico` | Bíblia (KJV, Almeida 1819, Portuguesa Mundial), Pirkei Avot, Mishná Sotá 1, Dt 18 em hebraico | 9 | 5 | 4 | 14,8 MB |
| `esoterismo` | *Kybalion*, Blavatsky, Mead (*Thrice-Greatest Hermes*), Atkinson, Steiner em alemão, Kant, Nostradamus (Garencières; mais `nostradamus/FONTES.md`, que não conta como obra) | 14 | 8 | 7 | 14,6 MB |
| `pesquisa-psiquica` | James, Myers, *Phantasms of the Living*, *Proceedings* da SPR (7 vols.), Bergson, Peres et al. 2012 | 19 | 2 | 16 | 25,9 MB |
| `ciencia` | 6 artigos CC BY (Tremblay, Ritchie, Kekecs, Bem, Maier, Walleczek); JSE e arXiv em `local/`. Os 10 TXT e 10 PDF do PEAR ficam em `local/pear/` (fora do git) | 6 | 6 | 31 | 0,4 MB |
| `mente-e-cerebro` | 11 artigos CC0/CC BY do PMC (placebo aberto, neurofeedback, BCI, neuroprótese de fala, médiuns no EEG); Faraday 1859 e Carpenter 1852/1888 (mesas girantes, ação ideomotora); James 1890 (2 vols.). Pfungst/Rahn (*Clever Hans*) e artigos CC BY-NC ou sem CC BY em `local/`. Peres et al. 2012 fica em `pesquisa-psiquica` | 16 | 6 | 18 | 8,7 MB |
| `sinal-e-metodo` | LIGO GW150914 (PRL e CQG, CC BY 3.0), Wood 1904 (raios N), Bierman et al. 2016, McDonnell e Abbott 2009, página GWOSC da injeção cega. Em `local/`: Shannon 1948, MacKay 2003, Langmuir 1953, Carpenter 2010 e os documentos do governo dos EUA (NIST SP 800-90B e 800-22, DOE 2004), livres só nos EUA | 6 | 8 | 11 | 0,3 MB (5,1 MB com os PDFs) |
| **Total** | | **95** | **70** | **107** | **84,1 MB** (88,9 MB com os PDFs de `sinal-e-metodo/pd/`) |

Nenhum arquivo de `*/pd/` passa de 20 MB; o maior é `abraamico/pd/biblia-portuguesa-mundial-ebible-vpl.txt` (5,4 MB). Arquivo de texto acima de 20 MB não entra no git: vai para o `local/` da área, com a URL para baixar de novo no `INDICE.md`.

Detalhe de cada obra, lacunas e dúvidas: o `INDICE.md` da área. Cada um tem a seção "Auditoria de licença (2026-12-11)".

## O que vai e o que não vai para o git

O repositório é **público** e hospedado nos EUA. Por isso `pd/` só recebe obra livre **nos dois países**:

- **Brasil:** 70 anos contados de 1º de janeiro do ano seguinte à morte do autor (Lei 9.610/98, art. 41). Em tradução ou edição organizada, conta também a morte do **tradutor** ou do organizador. Obra anônima ou pseudônima: 70 anos da primeira publicação (art. 43).
- **EUA:** em 2026, publicação até 1930.
- **Licença livre explícita** (CC0, CC BY) também vale, com a atribuição no `INDICE.md` e no cabeçalho do arquivo.
- **Não vale para `pd/`:** CC BY-NC, CC BY-SA (inclusive transcrições do Wikisource de obra PD), "distribuição gratuita" sem licença clara, PDF escaneado (pesa e não é pesquisável), obra do governo dos EUA (livre só nos EUA, 17 USC 105; fundamento no Brasil em dúvida) e qualquer caso em dúvida. Tudo isso vai para `local/`.
- **Pedido do autor ou tradutor contra uso em IA** (mesmo em obra CC0): é respeitado. O texto não entra no corpus, nem em `local/`. Caso de 2026-12-11: traduções de Bhikkhu Sujato (SuttaCentral), apagadas; ver `oriente/INDICE.md`.
- **Obra protegida** entra no git só como **ficha**: paráfrase e citação curta com autor, origem e localizador, para estudo e crítica (Lei 9.610/98, art. 46, III). Transcrição extensa não entra.

| Vai para o git | Fica só no disco |
|---|---|
| `README.md`, `REGRAS.md`, `.gitignore` | `*/local/` (por `fontes/.gitignore`) |
| `<área>/INDICE.md` | `*.pdf` em qualquer lugar (pelo `.gitignore` da raiz) |
| `<área>/pd/` | `ciencia/local/pear/` (TXT e PDF do PEAR, pelo mesmo `*/local/`) |
| `<área>/fichas/` | `espiritismo/local/` tem ainda um `.gitignore` próprio com `*` |

Antes de qualquer `git add`, conferir com `git check-ignore -v <arquivo>` que nada de `local/` aparece em `git status`.

## Como citar

Obra + localizador canônico (LE q. 964; BG 2.47; AN 6.63; *Heaven and Hell* n. 509; Mt 26:52), que vale em qualquer edição, e depois `arquivo:linha` do corpus. O sistema de citação de cada obra está na coluna própria do `INDICE.md`.

## Quem amplia o corpus

O especialista **propõe** (`[lacuna]` com autor, ano e licença provável) e não baixa. O lead aprova; o bibliotecário baixa, confere a licença por esta regra, decide entre `pd/` e `local/`, calcula o SHA-256 e escreve a linha no `INDICE.md`.
