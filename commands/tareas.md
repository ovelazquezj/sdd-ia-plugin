---
description: "Fase 4 de SDD: descompone el diseño en tareas T-nn pequeñas, ordenadas por hitos y trazables a FR y CA (SDD-01 §6)"
---
Aplica el skill **sdd-ia**. Fase 4 (Descomponer).

- Lee `docs/SRS-01.md` y `docs/SDD-01.md` §1–§5. Llena §6 con la tabla de la plantilla `${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/assets/plantillas/SDD-01.md`.
- Primero el **hito mínimo completo**. Una tarea = una instrucción al agente = un commit. Cada `T-nn` lista los FR que implementa y los CA con que se verifica; termina cuando sus CA están en PASS y **todas** las pruebas anteriores siguen pasando.
- Comprueba que todo FR Must quede cubierto por alguna tarea; reporta los que no.
- Al cerrar: `docs/SDD-01.md` completo en `en-revision`, bitácora, y pide aprobación. Con aprobación: `aprobado`, `1.0`; completa el archivo de instrucciones del agente si quedó algo pendiente de la fase 4. Indica que la siguiente instrucción es `/sdd-ia:implementar T-01`.
