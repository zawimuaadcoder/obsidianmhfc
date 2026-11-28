#!/bin/bash
# Al terminar cada respuesta: si hubo trabajo desde el último registro, pide a Claude
# que lo registre en el vault y lo suba a GitHub. Nunca bloquea dos veces seguidas.
set -uo pipefail
input="$(cat)"
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
field() { python3 -c "import json,sys; d=json.loads(sys.argv[1]); print(d.get(sys.argv[2],''))" "$input" "$1" 2>/dev/null; }
sid="$(field session_id)"; tp="$(field transcript_path)"
mkdir -p .claude/state; state=".claude/state/${sid:-sesion}"
if [ "$(field stop_hook_active)" = "True" ]; then
  # Ya se pidió el registro en esta respuesta: rearmar el contador y dejar terminar
  l=0; [ -f "$tp" ] && l=$(wc -l < "$tp"); echo "$l $(git rev-parse HEAD 2>/dev/null || echo none)" > "$state"; exit 0
fi
block() { python3 -c "import json,sys; print(json.dumps({'decision':'block','reason':sys.argv[1]}))" "$1"; exit 0; }

# 1) Cambios sin guardar o sin subir
if [ -n "$(git status --porcelain 2>/dev/null)" ]; then
  block "Hay cambios en el vault sin guardar. Haz commit y push según CLAUDE.md (git add -A, commit, pull --rebase, push)."
fi
if git rev-parse '@{u}' >/dev/null 2>&1 && [ -n "$(git log '@{u}..HEAD' --oneline 2>/dev/null)" ]; then
  block "Hay commits del vault sin subir. Ejecuta: git pull --rebase --autostash && git push"
fi

# 2) Trabajo sin registrar desde el último commit
lines=0; [ -f "$tp" ] && lines=$(wc -l < "$tp")
head="$(git rev-parse HEAD 2>/dev/null || echo none)"
if [ -f "$state" ]; then read -r last_lines last_head < "$state"; else last_lines=$lines; last_head=$head; echo "$lines $head" > "$state"; fi
if [ "$head" != "$last_head" ]; then echo "$lines $head" > "$state"; exit 0; fi
if [ $((lines - last_lines)) -ge ${VAULT_LOG_THRESHOLD:-60} ]; then
  block "Antes de terminar, registra en el vault lo hecho desde el último registro, según CLAUDE.md: añade al Diario de hoy (con índice y [[proyecto]]), actualiza la nota del proyecto (estado, decisiones, próximos pasos) o crea el proyecto si es nuevo, y haz commit + push. Si en este tramo no hubo nada que valga la pena registrar, responde solo «Sin cambios que registrar»."
fi
exit 0
