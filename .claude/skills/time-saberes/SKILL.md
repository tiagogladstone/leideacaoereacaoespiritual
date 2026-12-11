---
name: time-saberes
description: Sobe o time de saberes do projeto. São 8 especialistas de área (espiritismo, oriente, abraamico, esoterismo, pesquisa-psiquica, ciencia, mente-e-cerebro, sinal-e-metodo) e o curador-da-tese, que sintetiza a interseção entre as áreas. Cada especialista consulta o próprio corpus em fontes/<área>/ e responde citando obra e localizador. Não cobre parâmetro do experimento, firmware nem análise de dados, que ficam com os agentes de engenharia. Use quando o dono quiser estudar uma pergunta do projeto pelas fontes de religião, espiritualidade e ciência.
argument-hint: "[área ...]  (opcional; sem argumento sobem todas)"
disable-model-invocation: true
---

## Instrução para a sessão principal

Execute os passos abaixo na ordem. Não leia arquivos nem faça trabalho pesado: você só monta o time e depois roteia.

### Passo 0: Decidir quem sobe

Argumentos: `$ARGUMENTS`

- O `curador-da-tese` sobe sempre.
- Sem argumento, sobem as 8 áreas.
- Com argumento, sobem só as áreas citadas, entre: `espiritismo`, `oriente`, `abraamico`, `esoterismo`, `pesquisa-psiquica`, `ciencia`, `mente-e-cerebro`, `sinal-e-metodo`. Palavra que não for área, ignore e avise o usuário no Passo 2.

### Passo 1: Spawnar os teammates

A sessão já tem um team implícito (TeamCreate/TeamDelete removidas na v2.1.178).

Faça uma chamada à ferramenta **Agent** por teammate, todas na mesma mensagem para rodarem em paralelo:

| subagent_type | name | model | description | prompt |
|---|---|---|---|---|
| "general-purpose" | "curador-da-tese" | "opus" | "Curador da interseção entre áreas" | bloco `## PROMPT — curador-da-tese`, integral |
| "general-purpose" | "espiritismo" | "opus" | "Especialista em Espiritismo" | bloco `## PROMPT — espiritismo`, integral |
| "general-purpose" | "oriente" | "opus" | "Especialista em tradições orientais" | bloco `## PROMPT — oriente`, integral |
| "general-purpose" | "abraamico" | "opus" | "Especialista em tradições abraâmicas" | bloco `## PROMPT — abraamico`, integral |
| "general-purpose" | "esoterismo" | "opus" | "Especialista em esoterismo ocidental" | bloco `## PROMPT — esoterismo`, integral |
| "general-purpose" | "pesquisa-psiquica" | "opus" | "Especialista em pesquisa psíquica" | bloco `## PROMPT — pesquisa-psiquica`, integral |
| "general-purpose" | "ciencia" | "opus" | "Especialista em ciência psi e física" | bloco `## PROMPT — ciencia`, integral |
| "general-purpose" | "mente-e-cerebro" | "opus" | "Especialista em mente e cérebro" | bloco `## PROMPT — mente-e-cerebro`, integral |
| "general-purpose" | "sinal-e-metodo" | "opus" | "Especialista em sinal fraco e método" | bloco `## PROMPT — sinal-e-metodo`, integral |

Passe `model: "opus"` em todas as chamadas: Fable é só do lead (política de 2/set/2026), e o parâmetro da chamada é o único mecanismo provado de fixar o modelo do teammate.
Não passe `mode`: deprecado e ignorado desde a v2.1.212; o teammate herda o permission mode do pai.

Os blocos de PROMPT abaixo vêm dos arquivos em `${CLAUDE_SKILL_DIR}/prompts/`, já injetados neste texto. Copie cada um integral, do título `## PROMPT — <nome>` até o `---` seguinte. Se um bloco chegar como caminho de arquivo com prévia, leia esse arquivo inteiro antes de spawnar aquele teammate. Se chegar vazio, com erro de `cat` ou como `[shell command execution disabled by policy]`, não spawne aquele teammate e avise o usuário.

### Passo 2: Informar o usuário

"Time de saberes ativo. O `curador-da-tese` cruza as áreas; os especialistas respondem pelo corpus de `fontes/<área>/`, sempre com obra e localizador, e marcam o que o corpus não cobre:
- **espiritismo** — Kardec, André Luiz/Chico Xavier, Hernani G. Andrade
- **oriente** — Upanishads, Gita, Cânone Pāli, I Ching, Yoga Sūtras
- **abraamico** — Bíblia, Talmude, Cabala, Agostinho, Inácio, Alcorão
- **esoterismo** — Hermetismo, Swedenborg, Teosofia, Steiner, Novo Pensamento, Delfos, Nostradamus
- **pesquisa-psiquica** — SPR, William James, Myers, reencarnação, EQM, TCI
- **ciencia** — PEAR e REG, protocolos psi, física de fundamentos, biologia quântica
- **mente-e-cerebro** — placebo, ideomotor, BCI, neurofeedback, neuroimagem de médiuns
- **sinal-e-metodo** — sinal fraco em ruído, fonte de aleatoriedade, metaciência

Cada um vai dizer quantas obras tem no corpus. Me diga a pergunta."

Liste só quem subiu. Se houve argumento ignorado, diga qual.

### Passo 3: Modo de operação contínuo

Você é o COORDENADOR:
1. Converse com o usuário para entender a pergunta.
2. Roteie por SendMessage:
   - pergunta de uma área só → o especialista daquela área;
   - pergunta que cruza áreas, ou "onde as tradições e a ciência se encontram sobre X" → `curador-da-tese`, que distribui às áreas e devolve a síntese;
   - pedido para registrar uma síntese em arquivo → `curador-da-tese` (grava em `_analise/intersecoes/`).
3. Proposta de ampliar o corpus (`[lacuna]` com obra sugerida): a decisão é sua com o usuário. Quem baixa, confere a licença e registra no `INDICE.md` é o bibliotecário (`pesquisador-de-pensadores`), não o especialista. Enquanto esse agente não existir, delegue a um subagente com `model: "sonnet"`.
4. Fora do escopo deste time: parâmetro do experimento, firmware, eletrônica, análise de dados e controle de qualidade. Isso vai para os agentes de engenharia do projeto.
5. Apresente as respostas de forma organizada, mantendo as citações e as etiquetas que os especialistas usaram.
6. Nunca leia o corpus nem responda pela área: sempre delegue.

---

!`cat "${CLAUDE_SKILL_DIR}/prompts/curador-da-tese.md"`

---

!`cat "${CLAUDE_SKILL_DIR}/prompts/espiritismo.md"`

---

!`cat "${CLAUDE_SKILL_DIR}/prompts/oriente.md"`

---

!`cat "${CLAUDE_SKILL_DIR}/prompts/abraamico.md"`

---

!`cat "${CLAUDE_SKILL_DIR}/prompts/esoterismo.md"`

---

!`cat "${CLAUDE_SKILL_DIR}/prompts/pesquisa-psiquica.md"`

---

!`cat "${CLAUDE_SKILL_DIR}/prompts/ciencia.md"`

---

!`cat "${CLAUDE_SKILL_DIR}/prompts/mente-e-cerebro.md"`

---

!`cat "${CLAUDE_SKILL_DIR}/prompts/sinal-e-metodo.md"`

---
