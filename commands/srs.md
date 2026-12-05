---
description: "Fase 2 de SDD: entrevista y redacta SRS-01 (FR con CA Dado/Cuando/Entonces, NFR con métrica, BR, seguridad, SUP y PA)"
argument-hint: "[cierra | área o requisito a trabajar]"
---
Aplica el skill **sdd-ia**. Fase 2 (Especificar). Argumentos: $ARGUMENTS

- Requisito previo: `docs/VISION-00.md` aprobada. Si no lo está, dilo y detente.
- Plantilla: `${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/assets/plantillas/SRS-01.md`. Reglas de redacción: STD-00 §4 (`${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/references/estandar.md`).
- Qué y por qué, **sin tecnología**. Cada FR: una idea observable, presente indicativo, MoSCoW alineado con los hitos, ≥ 2 CA Dado/Cuando/Entonces (camino feliz + error o borde), números como números. NFR con métrica, umbral y cómo se verifica. Incluye NFR de seguridad (OWASP ASVS 5.0 nivel 1: 2.2.1, 1.2.1, 1.3.2).
- Las reglas del negocio las decide el cliente: márcalas [PARA EL CLIENTE] y espera. Lo que nadie sabe → PA abierta en la tabla. Una pregunta por mensaje; bitácora al día; sin código.
- Al "cierra la fase": escribe `docs/SRS-01.md` (`en-revision`), haz una **validación** final listando supuestos, huecos y PA abiertas, y pide aprobación. Con aprobación explícita y sin PA abiertas: `aprobado`, `1.0`, bitácora. Sugiere `/sdd-ia:disenar`.
