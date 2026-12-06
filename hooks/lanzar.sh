#!/usr/bin/env bash
# Copyright (c) 2026 Omar Francisco Velazquez Juarez — MIT License (ver LICENSE)
# Lanzador portable del hook de sdd-ia. Busca un intérprete de Python real y nunca usa el
# alias vacío de la Microsoft Store (WindowsApps), que en Windows imprime un error en cada evento.
# Si no hay Python, sale con 0 y sin salida: el hook se omite y Claude Code sigue sin errores.
script="$(dirname "$0")/guardia_aprobados.py"
entrada="$(cat)"
for cand in python3 python py; do
  ruta="$(command -v "$cand" 2>/dev/null)" || continue
  case "$ruta" in *WindowsApps*) continue ;; esac
  args=""; [ "$cand" = "py" ] && args="-3"
  if "$ruta" $args -c "import sys" >/dev/null 2>&1; then
    printf '%s' "$entrada" | "$ruta" $args "$script"
    exit 0
  fi
done
exit 0
