#!/bin/bash
# H2 - PreToolUse (Bash: git push)
# Acordo do projeto: o Claude só faz push em branch de trabalho (ex.: reestruturacao).
# Quem leva para a main é o dono, fazendo o merge no GitHub.
# Barra: push que cita main/master, --all/--mirror, ou `git push` sem refspec estando na main.

negar() {
  jq -n --arg r "$1" '{hookSpecificOutput: {hookEventName: "PreToolUse",
    permissionDecision: "deny", permissionDecisionReason: $r}}'
  exit 0
}

entrada=$(cat) || negar "H2: o hook não conseguiu ler a entrada."
cmd=$(printf '%s' "$entrada" | jq -r '.tool_input.command // empty') \
  || negar "H2: o hook não conseguiu interpretar a entrada."
dir=$(printf '%s' "$entrada" | jq -r '.cwd // empty')
[ -n "$dir" ] && cd "$dir" 2>/dev/null

# só olha o trecho a partir de "git push" (o comando pode ser composto)
push=$(printf '%s' "$cmd" | grep -Eo 'git[[:space:]]+([^;&|]*[[:space:]])?push([[:space:]][^;&|]*)?')
[ -z "$push" ] && exit 0

motivo="H2: push para a main bloqueado. O combinado é push só na branch de trabalho (ex.: 'git push -u origin reestruturacao'); o dono faz o merge na main pelo GitHub."

if printf '%s' "$push" | grep -Eq '(^|[[:space:]:/+])(main|master)([[:space:]]|$)|--all|--mirror'; then
  negar "$motivo"
fi

atual=$(git branch --show-current 2>/dev/null)
if [ "$atual" = "main" ] || [ "$atual" = "master" ]; then
  # sem refspec explícito (só "git push" ou "git push <remote>"), o push sai da branch atual
  args=$(printf '%s' "$push" | sed -E 's/.*push//' | tr -s ' \t' '\n' | grep -Ev '^$|^-')
  # "HEAD" sozinho também empurra a branch atual
  if [ "$(printf '%s\n' "$args" | grep -c .)" -le 1 ] || printf '%s\n' "$args" | grep -Eq '^\+?HEAD$'; then
    negar "$motivo (a branch atual é $atual)"
  fi
fi

exit 0
