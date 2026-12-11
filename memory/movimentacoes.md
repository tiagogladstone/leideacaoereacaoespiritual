# Movimentações de arquivos

Registro de tudo que sai do índice do git, muda de lugar ou é renomeado. Cada entrada diz o que foi feito e por quê.

## 11/dez/2026: saem do índice do git (branch `reestruturacao`)

**Operação:** `git rm --cached` + regra no `.gitignore`. **Nenhum arquivo foi apagado do disco nem mudou de lugar**: os agentes continuam lendo tudo localmente. O que muda é só que esses arquivos deixam de ir para o GitHub a partir deste commit.

**Atenção:** como o repositório é público e os arquivos já foram publicados em commits anteriores, eles continuam no histórico do GitHub. Tirar do histórico exige reescrevê-lo (`git filter-repo`) e forçar o push na `main`. Essa é uma decisão do dono, ainda pendente, e só ele pode executá-la.

### Arquivos de sistema (1)

| Arquivo | Motivo |
|---|---|
| `.DS_Store` | Lixo do macOS (Finder). Não tem conteúdo do projeto e reaparece sempre porque a pasta fica no Google Drive. |

### Dados de terceiros (1)

| Arquivo | Motivo |
|---|---|
| `docs/email_contacts.md` | Nomes e e-mails de pesquisadores e instituições que não autorizaram a publicação. Privacidade. |

### PDFs protegidos por direito autoral (10), em `docs/7 - Referências Científicas/Artigos/pdfs/`

Motivo comum: são artigos e um livro de terceiros redistribuídos na íntegra num repositório público. Nas próximas etapas, o repositório vai citá-los e apontar links para as fontes oficiais.

1. `Acoustical Resonances of Assorted Ancient Structures.pdf`
2. `Correlations of Random Binary Sequences.pdf`
3. `Evidence for Consciousness-related anomalies in random physical systems.pdf`
4. `FieldREG Anomalies in Group Situations.pdf`
5. `MARGINS-of-REALITY-the-Role-of-Consciousness-in-the-Physical-World.pdf` (livro inteiro)
6. `Modular Model M5.pdf`
7. `The Ordering of Random Events by Emotional Expression.pdf`
8. `The PEAR Proposition.pdf`
9. `The Physical Basis of Intentional Healing Systems.pdf`
10. `random-event-generator-qualification-calibration-and-analysis.pdf`

### Textos integrais (10), em `docs/7 - Referências Científicas/Artigos/txts/`

Motivo: são o texto completo dos mesmos PDFs, copiado. Pelo direito autoral, valem o mesmo que os PDFs.

1. `01 - Margins of Reality (Livro).txt`
2. `02 - The PEAR Proposition.txt`
3. `03 - REG Qualification Calibration Analysis.txt`
4. `04 - Correlations of Random Binary Sequences (12-Year Review).txt`
5. `05 - Evidence for Consciousness-related Anomalies.txt`
6. `06 - The Ordering of Random Events by Emotional Expression.txt`
7. `07 - Modular Model M5.txt`
8. `08 - FieldREG Anomalies in Group Situations.txt`
9. `09 - Acoustical Resonances of Ancient Structures.txt`
10. `10 - Physical Basis of Intentional Healing Systems.txt`

**Total:** 22 arquivos saem do índice.

### O que ENTRA no git

- `_analise/` inteira. Os textos de Nostradamus saíram de `_analise/fontes/nostradamus/`: Garencières (1672, Project Gutenberg, domínio público) está em `fontes/esoterismo/pd/nostradamus/`; Le Pelletier (1867, transcrição Wikisource em CC BY-SA) está em `fontes/esoterismo/local/nostradamus/`, fora do git.
- Os resumos `.md` de `docs/7` continuam versionados: são texto autoral do projeto.
