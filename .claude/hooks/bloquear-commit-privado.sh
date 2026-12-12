#!/bin/bash
# H1 - PreToolUse (Bash: git add / git commit)
# Repositório PÚBLICO: barra o commit quando o stage tem arquivo privado ou protegido,
# e barra `git add -f`, o único jeito de colocar no stage o que o .gitignore exclui.
# Lista do que nunca vai para o git: .gitignore e memory/movimentacoes.md.

negar() {
  jq -n --arg r "$1" '{hookSpecificOutput: {hookEventName: "PreToolUse",
    permissionDecision: "deny", permissionDecisionReason: $r}}'
  exit 0
}

entrada=$(cat) || negar "H1: o hook não conseguiu ler a entrada."
cmd=$(printf '%s' "$entrada" | jq -r '.tool_input.command // empty') \
  || negar "H1: o hook não conseguiu interpretar a entrada."
dir=$(printf '%s' "$entrada" | jq -r '.cwd // empty')
[ -n "$dir" ] && cd "$dir" 2>/dev/null

# 1. git add forçado (-f / --force) passa por cima do .gitignore
if printf '%s' "$cmd" | grep -Eq 'git[[:space:]]+add([[:space:]]+[^;&|]*)?[[:space:]](-f|--force|-[a-zA-Z]*f[a-zA-Z]*)([[:space:]]|$)'; then
  negar "H1: 'git add -f' bloqueado neste projeto. O repositório é público e o .gitignore exclui de propósito contatos, PDFs, textos integrais, .env e .DS_Store. Se o arquivo precisa mesmo entrar, ajuste o .gitignore e registre o motivo em memory/movimentacoes.md."
fi

# 2. git commit: confere o que já está no stage (adicionado, copiado, modificado ou renomeado)
if printf '%s' "$cmd" | grep -Eq 'git[[:space:]]+([^;&|]*[[:space:]])?commit([[:space:]]|$)'; then
  proibidos=$(git -c core.quotepath=off diff --cached --name-only --diff-filter=ACMR 2>/dev/null \
    | grep -E '(^|/)\.DS_Store$|(^|/)\.env(\..+)?$|email_contacts|\.pdf$|^_privado/|^docs/7[^/]*/Artigos/txts/|(^|/)local/' \
    | grep -Ev '(^|/)\.env\.example$')
  if [ -n "$proibidos" ]; then
    negar "H1: commit bloqueado. O stage tem arquivo que não pode ir para o repositório público: $(printf '%s' "$proibidos" | tr '\n' ';' ) Tire com 'git restore --staged <arquivo>'."
  fi
fi

exit 0
