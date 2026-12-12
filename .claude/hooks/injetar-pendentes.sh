#!/bin/bash
# H3 - SessionStart
# Injeta no contexto o topo de memory/pendentes.md, para toda sessão começar
# sabendo o próximo passo. Lê só as primeiras 60 linhas (teto da doc: 10.000 caracteres).

raiz="${CLAUDE_PROJECT_DIR:-$(pwd)}"
arquivo="$raiz/memory/pendentes.md"
[ -f "$arquivo" ] || exit 0

texto=$(head -n 60 "$arquivo" | cut -c1-400)
texto="Pendentes do projeto (topo de memory/pendentes.md, injetado pelo hook SessionStart):

${texto}"

jq -n --arg c "${texto:0:9500}" \
  '{hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: $c}}'
