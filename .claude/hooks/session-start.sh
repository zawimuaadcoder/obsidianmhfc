#!/bin/bash
# Al empezar cada sesión: trae lo último de GitHub y muestra el contexto del vault.
set -uo pipefail
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
git pull --rebase --autostash -q >/dev/null 2>&1 || true
mkdir -p .claude/state
echo "# Memoria del vault de Obsidian (leída al empezar)"
echo "Reglas en CLAUDE.md: registra los avances en Diario y en la nota del proyecto, y haz commit + push."
echo
cat "Índice de proyectos.md" 2>/dev/null
echo
echo "## Últimos días del Diario"
for f in $(ls -1 Diario/????-??-??.md 2>/dev/null | sort | tail -2); do
  echo; echo "### ${f#Diario/}"; cat "$f"
done
exit 0
