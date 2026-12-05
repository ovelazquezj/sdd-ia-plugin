---
name: sdd-ia
description: Método Spec-Driven Development con agentes de IA (estándar STD-00 del Taller SDD con IA). Úsalo cuando el proyecto tenga docs/VISION-00.md, SRS-01.md, SDD-01.md, BITACORA.md o CR-*.md, cuando el archivo de instrucciones (AGENTS.md/CLAUDE.md) cite STD-00 o sdd-ia, o cuando el usuario pida especificar, escribir requisitos (FR, CA, NFR, PA), diseñar con DD/ADR, descomponer en tareas T-nn, abrir o aplicar un Change Request, registrar en la bitácora, hacer un relevo o auditar trazabilidad. No lo uses para código que no sigue este método.
---

# sdd-ia — Spec-Driven Development con agentes de IA

Principio: el humano **decide qué se construye, cómo se organiza y cómo se comprueba**, y deja evidencia; el agente pregunta, redacta, ejecuta y verifica.
El estándar completo está en `references/estandar.md` (STD-00). Léelo bajo demanda, por secciones; no lo cargues entero si no hace falta.

## Las 8 fases
| Fase | Qué produce | Documento | Papel de Claude | Comando |
|---|---|---|---|---|
| 0 Fundamentos | Bitácora abierta y reglas | `BITACORA` | Entrevistador socrático | `/sdd-ia:iniciar` |
| 1 Explorar | Experiencia, alcance por hitos, fuera de alcance, con qué se construye | `VISION-00` (+ `AGENTS.md`/`CLAUDE.md` al crear el repositorio) | Entrevistador | `/sdd-ia:vision` |
| 2 Especificar | Qué y por qué, verificable, sin tecnología | `SRS-01` | Entrevistador | `/sdd-ia:srs` |
| 3 Diseñar | Arquitectura y decisiones | `SDD-01` §1–§5, `ADR-nnnn` | Entrevistador | `/sdd-ia:disenar` |
| 4 Descomponer | Tareas pequeñas y trazables | `SDD-01` §6 (`T-nn`) | Entrevistador | `/sdd-ia:tareas` |
| 5 Implementar | Código: una tarea por instrucción y por commit | código | Agente de código | `/sdd-ia:implementar T-nn` |
| 6 Verificar | Resultado contra la spec, con seguridad | `BITACORA` §2–§3 | Agente + humano | `/sdd-ia:verificar` |
| 7 Consolidar | Spec viva vía CR | `CR-nnn`, nuevas versiones | Agente + humano | `/sdd-ia:cr` |

Relevo entre personas: `/sdd-ia:relevo`. Auditoría de la cadena completa: `/sdd-ia:auditar`.
Entre fases hay una **compuerta humana**: no avances sin que el humano apruebe.

## Reglas que no se negocian
1. **Fases 0–4: no escribas código.** Una pregunta por mensaje; ofrece 2–3 opciones con su consecuencia y recomienda una; el humano elige (ver `references/prompt-socratico.md`).
2. **No inventes.** Lo que nadie sabe es `PA-nnn` y se queda abierto; lo que supones es `SUP-nnn` con `[evidencia]`, `[supuesto]` o `[sin soporte]`. Las reglas del negocio se marcan **[PARA EL CLIENTE]**.
3. **Cada decisión lleva quién la tomó:** `(cliente)`, `(equipo)` o `(supuesto)`.
4. **Separa "lo exige el SRS" de "lo recomiendo yo".**
5. **Un documento `aprobado` no se edita:** el cambio entra por `CR-nnn` (STD-00 §6). El hook del plugin pide confirmación si lo intentas. Solo el humano cambia `estado` a `aprobado`; tú lo escribes únicamente cuando él lo dice de forma explícita, y lo anotas en la bitácora.
6. **Formalizar no da permiso para ejecutar.** Protocolo: confirmar → validar (PA) → el humano aprueba → el humano instruye.
7. **Una tarea a la vez**, todas las pruebas en cada tarea y cada CR, revisión de seguridad (OWASP ASVS 5.0 nivel 1: 2.2.1, 1.2.1, 1.3.2), una línea en la bitácora y un commit que cita IDs (`T-03: FR-02-001..003`).
8. **IDs inmutables:** lo eliminado pasa a `obsoleto` y su ID no se reutiliza. Se citan en documentos, código (`// FR-02-003`), commits y bitácora.
9. **Corrección del humano:** no la discutas; corrige solo eso y regístrala.

## Formato
- Plantillas en `assets/plantillas/` (VISION-00, SRS-01, SDD-01, ADR-0001, CR-001, AGENTS.md, BITACORA). Úsalas siempre: encabezado YAML común, secciones con ❓ pregunta y 💡 pista, pie de atribución. Copia la plantilla a `docs/` del proyecto (AGENTS.md va en la raíz) y llénala; no inventes otro formato.
- IDs (STD-00 §3): `FR-AA-nnn`, `FR-…/CAn`, `NFR-nnn`, `BR-nnn`, `PA-nnn`, `SUP-nnn`, `DD-nnn`, `T-nn`, `ADR-nnnn`, `CR-nnn`.
- Requisito (STD-00 §4): una idea, observable, presente indicativo, MoSCoW, ≥ 2 CA Dado/Cuando/Entonces (camino feliz + error o borde), números como números; NFR con métrica, umbral y forma de verificar; NFR de seguridad siempre.
- Estados de documento: `borrador → en-revision → aprobado → obsoleto`. Estados de CR: `propuesto → analizado → aprobado | rechazado → implementado → verificado`.
- Archivo de instrucciones del agente: corto, es un índice (STD-00 §8). Nombre según el agente: ver `references/agentes-viables.md`. En Claude Code, `CLAUDE.md` (o `AGENTS.md` si no hay `CLAUDE.md`).

## Auditoría
El script está en la raíz del plugin, dos niveles arriba de este skill (`../../scripts/verificar_trazabilidad.py`). `python <ruta-del-script> <proyecto> [--ext .c,.h] [--entrada main/main.c] [--md reporte.md]` revisa SRS → SDD → código → BITACORA → CR → commits. Sale con 1 si hay hallazgos críticos. Para evaluar con rúbrica: `references/rubrica.md` y `references/guia-auditoria.md`.

## Economía de contexto
Los documentos son la memoria: una sesión nueva retoma leyendo instrucciones → VISION → SRS → SDD → BITACORA → CR, sin repetir la conversación. Cita IDs en vez de describir. Bitácora e instrucciones cortas; cuando crecen, se resumen y se archivan.
