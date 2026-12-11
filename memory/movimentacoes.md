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

## 11/dez/2026: reorganização das pastas (branch `reestruturacao`)

**Por quê:** o dono perguntou se a pasta estava "organizada e reordenada", e não estava. `docs/` seguia a numeração de jan/2026 (1 a 9), misturando teoria vigente com transcrições superadas. `_analise/` tinha virado depósito: plano vivo, diagnósticos, testes e pesquisa juntos. Critérios: legível para quem abre o GitHub, o que é vivo separado do que é registro, e um caminho previsível para cada agente.

**Operação:** 70 arquivos com `git mv`, um por um (`git mv` de pasta leva junto os TXT ignorados e os expõe), num commit só de renomeação. Os caminhos e links foram corrigidos no commit seguinte. Nada foi apagado. Dez arquivos mudaram de nome; os outros mantêm o nome e só trocam de pasta.

**De-para por pasta:**

| Antes | Depois |
|---|---|
| `docs/2 - Lei de Ação e Reação.md` | `docs/1-teoria/lei-de-acao-e-reacao.md` |
| `docs/2.1 - Melhoria.md` (revisão 1.1 do doc 2) | `docs/1-teoria/lei-de-acao-e-reacao-melhoria.md` |
| `docs/3 - Teoria da Ressonância Intencional.md` | `docs/1-teoria/teoria-da-ressonancia-intencional.md` |
| `docs/4 - Experimento.md` | `docs/2-experimento/protocolo-tripolar-reg-v1.md` |
| `docs/5 - Equipamento.md` | `docs/3-aparelho-reg-v1/otimizacao-do-fator-f.md` |
| `docs/6 - Projeto Tecnico/` (9 arquivos, nomes iguais) | `docs/3-aparelho-reg-v1/` |
| `docs/6 - Projeto Tecnico/scripts/reg_server.py` | `docs/3-aparelho-reg-v1/scripts/reg_server.py` |
| `docs/6 - Projeto Tecnico/scripts/validar_aleatoriedade.py` | `analises/validar_aleatoriedade.py` |
| `docs/6 - Projeto Tecnico/scripts/analise_dados.py`, `gerar_prova.py` | `historico/codigo-aposentado/` |
| `docs/7 - Referências Científicas/` (17 `.md`, nomes iguais) | `docs/4-referencias/` |
| `docs/1`, `8`, `9` (nomes iguais) | `historico/documentos-originais/` |
| `docs/email_templates.md` | `plano/divulgacao/modelos-de-email.md` |
| `_analise/02 - Plano Mestre.md` | `plano/plano-mestre.md` |
| `_analise/03 - Backlog.md` | `plano/backlog.md` |
| `_analise/agentes-casos-de-teste.md` | `testes/agentes/casos-de-teste.md` |
| `_analise/casos-de-teste/` (A3, S3) | `testes/agentes/insumos/` |
| `_analise/testes-agentes-resultado.md` | `testes/agentes/resultado-2026-12-11.md` |
| `_analise/00 - Mapa do Projeto.md`, `1b - …` (3), `1c - …` (nomes iguais) | `historico/diagnostico-2026-12/` |
| `_analise/movimentacoes.md` | `memory/movimentacoes.md` |
| `_analise/pensadores/`, `intersecoes/`, `ideias-ia/`, `pesquisa-*.md` (nomes iguais) | `pesquisa/` (mesma estrutura) |
| `_analise/pareceres/` (ainda não existia) | `plano/pareceres/` |
| `data/`, `data/raw/` (ainda não existiam) | `dados/`, `dados/brutos/` |

**Só no disco (fora do git), a mover pelo dono:** `docs/7 - Referências Científicas/Artigos/txts/` e `pdfs/` (10 + 10) vão para `fontes/ciencia/local/pear/txts/` e `pdfs/`, cobertos por `**/local/` (`fontes/.gitignore`) e `*.pdf`; `docs/email_contacts.md` vai para `_privado/email_contacts.md`, coberto por `_privado/`. Os textos do projeto já apontam para o lugar novo. As regras antigas do `.gitignore` e os dois `deny` de edição em `docs/7` ficam como rede de segurança até o dono mover; o `settings.json` ganhou o `deny` de edição em `fontes/ciencia/local/pear/**`. O hook H1 passou a barrar qualquer caminho com `local/` no stage.

**Caminhos antigos em registros:** `memory/decisoes.md`, `memory/sessoes.md`, este arquivo, tudo em `historico/` e `testes/agentes/resultado-2026-12-11.md` citam os caminhos da época e não foram reescritos. Use a tabela acima como dicionário. Exceção: no Mapa, só os alvos dos links foram atualizados, e uma nota no topo avisa. `historico/codigo-aposentado/gerar_prova.py` L5 ainda cita `_analise/02 - Plano Mestre.md`: é código aposentado e fica como está. `analises/poder/regra_decisao_f1.py` não mudou (o SHA-256 dele está citado em `testes/agentes/insumos/S3-preregistro-bom.md`).
