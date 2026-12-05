#!/usr/bin/env python3
# Copyright (c) 2026 Omar Francisco Velazquez Juarez — MIT License (ver LICENSE)
"""Hook PreToolUse del plugin sdd-ia (STD-00 §6).

Si el agente va a editar o sobrescribir un documento cuyo encabezado YAML dice `estado: aprobado`,
pide confirmación humana: un documento aprobado no se edita directamente, el cambio entra por un CR.
La BITACORA y los propios CR quedan fuera porque su ciclo de vida exige actualizarlos.
Nunca bloquea por error propio: ante cualquier fallo sale con 0 y sin salida.
"""
import io
import json
import re
import sys
from pathlib import Path

RE_FRONT = re.compile(r"^﻿?---\s*\n(.*?)\n---", re.S)
LIBRES = {"BITACORA", "CR"}


def campo(front, nombre):
    m = re.search(rf"^{nombre}:\s*([^#\n]*)", front, re.M)
    return m.group(1).strip() if m else ""


def main():
    try:
        evento = json.load(sys.stdin)
        ruta = Path((evento.get("tool_input") or {}).get("file_path", ""))
        if ruta.suffix.lower() != ".md" or not ruta.is_file():
            return
        m = RE_FRONT.match(io.open(ruta, encoding="utf-8", errors="replace").read(4096))
        if not m:
            return
        front = m.group(1)
        if campo(front, "estado").lower() != "aprobado" or campo(front, "tipo").upper() in LIBRES:
            return
        doc = campo(front, "id") or ruta.name
        razon = (f"sdd-ia: {doc} está aprobado (v{campo(front, 'version') or '?'}). Según STD-00 §6, un documento aprobado "
                 f"no se edita directamente: el cambio entra por un CR aprobado que lo justifique. "
                 f"Confirma solo si este cambio aplica un CR aprobado o es una corrección que el humano autorizó.")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                                 "permissionDecision": "ask",
                                                 "permissionDecisionReason": razon}}))
    except Exception:
        return


if __name__ == "__main__":
    main()
    sys.exit(0)
