---
description: "Fase 1 de SDD: entrevista y redacta VISION-00 (experiencia, alcance por hitos, fuera de alcance, con qué se construye)"
argument-hint: "[cierra | notas]"
---
Aplica el skill **sdd-ia**. Fase 1 (Explorar). Argumentos: $ARGUMENTS

- Lee la bitácora y lo ya decidido. Usa la plantilla `${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/assets/plantillas/VISION-00.md` y su orden de secciones.
- Entrevista **una pregunta por mensaje**: qué hace el usuario paso a paso, lo mínimo que ya sirve (hito mínimo), qué pasa cuando sale mal, qué queda fuera, y **con qué se construye** (lenguaje, dónde corre, cómo se prueba, forma general de la solución).
- Cada decisión con su autor; lo desconocido como PA, lo supuesto como SUP. Una línea en la bitácora por decisión. No escribas código.
- Solo cuando el humano diga "cierra la fase" (o el argumento sea `cierra`): escribe `docs/VISION-00.md` completa con `estado: en-revision`, una línea de estado en la bitácora, y pide revisión y aprobación.
- Tras la aprobación explícita: cambia `estado: aprobado`, `version: 1.0`, anótalo, y propone crear el archivo de instrucciones del agente desde `${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/assets/plantillas/AGENTS.md` (en Claude Code: `CLAUDE.md` en la raíz, o `AGENTS.md` si el equipo usa varios agentes). Llénalo **solo** con lo que decidió la VISION; es un índice corto. Luego sugiere `/sdd-ia:srs`.
