---
description: "Audita la trazabilidad SDD del proyecto (SRS → SDD → código → bitácora → CR → commits) y opcionalmente lo evalúa con la rúbrica"
argument-hint: "[carpeta] [--ext .c,.h,.py] [--entrada archivo] [rubrica]"
---
Aplica el skill **sdd-ia**. Argumentos: $ARGUMENTS

1. Ejecuta `python "${CLAUDE_PLUGIN_ROOT}/scripts/verificar_trazabilidad.py" <carpeta> [--ext …] [--entrada …] --md reporte-trazabilidad.md` (carpeta por omisión: la actual; si `python` no existe, usa `python3`). Guarda el reporte fuera de `docs/` salvo que el humano pida otra cosa.
2. Resume: requisitos vigentes, cobertura en SDD y en código, CA por resultado, PA abiertas, CR no cerrados y hallazgos CRÍTICO/MAYOR con su ID.
3. Si los argumentos incluyen `rubrica`, evalúa además con `${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/references/rubrica.md` siguiendo `guia-auditoria.md`: puntúa la **evidencia**, comprueba 3 CA PASS al azar y separa lo que viste de lo que infieres.
4. No corrijas nada: propone acciones con IDs y espera instrucción.
