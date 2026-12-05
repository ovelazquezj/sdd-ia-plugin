---
description: "Fase 3 de SDD: entrevista y redacta SDD-01 §1–§5 (arquitectura y decisiones DD con alternativa descartada) y ADR si hacen falta"
argument-hint: "[cierra | componente o decisión]"
---
Aplica el skill **sdd-ia**. Fase 3 (Diseñar). Argumentos: $ARGUMENTS

- Requisito previo: `docs/SRS-01.md` aprobado. Plantillas: `${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/assets/plantillas/SDD-01.md` y `${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/assets/plantillas/ADR-0001.md`. Reglas: STD-00 §5.
- El SDD declara `implementa: [FR-…]`. Cada `DD-nnn` cita los FR/NFR que satisface, la alternativa descartada y por qué, y quién decidió.
- Ofrece 2–3 alternativas por decisión importante con su consecuencia; recomienda una; el humano elige. Decisiones de arquitectura con peso propio → `docs/ADR-nnnn.md`.
- Toda desviación del SRS es un ADR (si es decisión) o un CR (si cambia un requisito): no la resuelvas en el diseño.
- Sin código. Al cerrar: §1–§5 en `docs/SDD-01.md` (`en-revision`), bitácora, pide aprobación del diseño y sugiere `/sdd-ia:tareas`.
