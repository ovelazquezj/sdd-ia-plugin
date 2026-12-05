---
id: AUD-00
tipo: GUIA
titulo: Guía de auditoría de proyectos construidos con agentes de IA
estado: aprobado
version: 1.4
autor: Omar Francisco Velazquez Juarez
fecha: 2026-11-16
---

# Guía de auditoría de proyectos construidos con agentes de IA

> Historial: v1.0 (2026-10-13) aprobada · v1.1 (2026-10-21) CR-001 del taller: el paso 6 pasa de comparar con la carpeta `vibe/` del alumno a las tres preguntas del auditor ajeno; la tabla §C se llena con las demos · v1.2 (2026-11-16) CR-003 y CR-004 del taller: decisiones marcadas por autor, historial de Git y relevo, revisión de seguridad; la tabla §C deja de comparar contra vibe coding y pasa a ser la madurez del producto · v1.3 (2026-11-30) CR-005 del taller: uso en sala de 20 minutos (abajo); el tablero de madurez es opcional en proyectos hechos en el taller · v1.4 (2026-12-01) CR-006: en sala, autoauditoría con GUIA-04.

> Cuando un agente escribe el código, el trabajo del ingeniero se desplaza hacia la **planeación,
> la arquitectura, las decisiones y la verificación**. Una auditoría revisa justamente eso, con evidencia.

Esta guía sirve para tres usos con el mismo procedimiento:

| Uso | Quién audita | Para qué |
|---|---|---|
| **Autoauditoría** | El propio alumno | Encontrar huecos antes de entregar |
| **Auditoría entre pares** | Un compañero | Revisión cruzada, como en un equipo profesional |
| **Auditoría docente** | El profesor | Evaluar con evidencia el trabajo de arquitecto (rúbrica) |

**En el taller (CR-006 PA-F02):** cada pareja se autoaudita con `participante/guia-autoauditoria.md` (GUIA-04), en el bloque 11. Ya no hay
auditoría cruzada en sala. El procedimiento completo, de 25 a 40 minutos por proyecto, es para la evaluación docente después del taller.
En los proyectos hechos en el taller el tablero de madurez (BITACORA §5) puede venir vacío: no se llena en sala (CR-005 PA-E04).

## Principio: auditar el proceso, no adivinar quién escribió el código
Preguntarse "¿esto lo escribió la IA?" no lleva a nada. Las preguntas útiles son:
1. ¿El autor **decidió** qué construir y lo dejó escrito de forma verificable?
2. ¿El autor **dirigió** al chat y al agente: respondió las preguntas, aprobó e instruyó? ¿Se distingue lo que decidió de lo que redactó la IA?
3. ¿El autor **comprobó** que el resultado cumple lo que decidió?
4. ¿Los **cambios** quedaron controlados (CR) o se sobrescribió la historia? ¿Otra persona pudo continuar el trabajo solo con el repositorio?

## Procedimiento (25–40 min por proyecto)

### Paso 1 — Auditoría automática (2 min)
```bash
python3 auditoria/verificar_trazabilidad.py <carpeta_del_proyecto> --md reporte.md
```
En el Codespace del proyecto, la carpeta es `.`. El script revisa la cadena **SRS → SDD → código → BITACORA**, el historial de CR y, si es un repositorio Git, los commits. Detecta:
- documentos faltantes o sin aprobar;
- requisitos sin diseño, sin código o sin verificación;
- código que cita requisitos que no existen (alcance no autorizado);
- PA abiertas;
- CR sin cerrar o sin reflejo en el SRS y el SDD;
- commits que no citan ningún ID, y el reparto de commits por autor (evidencia del relevo).

> El script comprueba **forma**, no **calidad**. Que un requisito tenga un ID no significa que esté bien escrito.
> Por eso los pasos 2 a 5 los hace una persona.

### Paso 2 — Calidad de la especificación (10 min)
Revisa una muestra de 5 FR y todos los NFR con el checklist (§A).

### Paso 3 — Evidencia de dirección del agente (5–10 min)
Lee la BITACORA §1 y §4, y las marcas de autor en los documentos. Busca:
- decisiones marcadas `(cliente)`, `(pareja)` o `(supuesto)`: que las reglas del negocio vengan del cliente y que la pareja haya tomado decisiones propias;
- PA que el chat o el agente levantó y que el autor **respondió**, en lugar de dejar que la IA las resolviera sola;
- propuestas del agente **rechazadas** con argumento ("fuera de alcance, VISION §5");
- instrucciones acotadas con IDs ("Implementa T-03"), no pedidos vagos ("arréglalo").

### Paso 4 — Verificación real (5–10 min)
- Corre `node pruebas.js`: debe terminar sin fallas.
- Comprueba **3 CA marcados PASS**, elegidos al azar, en la pantalla o con la función. **Léelos contra el producto, no contra la bitácora.**
- Revisa la **revisión de seguridad** (BITACORA §3) y búscalo tú: `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write` o `eval` con datos del usuario (OWASP ASVS 1.2.1, 1.3.2).
- Revisa que los `PENDIENTE-HUMANO` no se hayan quedado sin verificar al cierre.

### Paso 5 — Control de cambios (5 min)
Para cada `CR-nnn`:
- ¿§1 describe lo que había, **verificado en el código**?
- ¿§4 tiene análisis de impacto, incluidos los CA que había que volver a probar?
- ¿Hay decisiones D1…Dn con justificación y aprobación con fecha?
- ¿El SRS y el SDD subieron de versión y su historial cita el CR?
- ¿Los requisitos reemplazados quedaron `obsoleto`, sin borrar ni reutilizar sus IDs?
- ¿Se volvieron a correr **todas** las pruebas al cerrar el CR?
- **Relevo:** ¿quien aplicó el CR registró el relevo en BITACORA §1 y lo hizo solo con lo que había en el repositorio? El historial de Git muestra quién hizo qué.

### Paso 6 — Las tres preguntas del auditor ajeno (5 min)
Sin hablar con el dueño del proyecto, y con solo los documentos, el código, el historial de Git y el reporte del script, responde por escrito:
1. ¿Qué CA están verificados y con qué evidencia?
2. ¿Qué cambió con el CR-001, quién lo hizo y qué quedó obsoleto?
3. ¿Qué sigue, y podrías continuarlo tú mañana?
Si las tres se pueden contestar, el proyecto es auditable. Si no, anota qué documento faltó. Resume el resultado en la tabla §C.

---

## A. Checklist de calidad

### Requisitos (SRS)
- [ ] Cada FR expresa **una** idea observable.
- [ ] Cada FR tiene ≥ 2 CA en **Dado / Cuando / Entonces**, con al menos uno de error o de borde.
- [ ] Hay números concretos donde hacen falta: velocidades, costos, tiempos, umbrales.
- [ ] Ningún requisito usa palabras no verificables ("divertido", "rápido", "bonito", "intuitivo") sin una métrica.
- [ ] Cada NFR tiene **métrica, umbral y forma de verificación**.
- [ ] Las reglas que nunca se rompen están como BR.
- [ ] Los supuestos están etiquetados: `[evidencia]` (con fuente), `[supuesto]` o `[sin soporte]`.
- [ ] No quedan PA abiertas. Las respuestas son decisiones del dueño, no del agente.
- [ ] La prioridad MoSCoW está alineada con los hitos de la VISION.
- [ ] Hay NFR de seguridad verificables (validación de entradas, salida codificada).
- [ ] Cada decisión dice quién la tomó: `(cliente)`, `(pareja)` o `(supuesto)`.

### Diseño (SDD)
- [ ] El encabezado declara `implementa: [FR-…]` y la versión del SRS de origen.
- [ ] Cada módulo dice qué FR satisface.
- [ ] Hay un diagrama de estados u operaciones y el flujo de una operación.
- [ ] Todos los valores numéricos están en `CONFIG`.
- [ ] Cada DD cita los FR o NFR que satisface y la alternativa que se descartó.
- [ ] El plan de tareas T-nn va por hitos, y cada tarea lista los FR que implementa y los CA con que se verifica.

### Código
- [ ] Las funciones llevan comentarios `// FR-xx-nnn`.
- [ ] No hay funciones fuera del alcance (el script reporta las referencias huérfanas; revisa también lo que no tiene ID).
- [ ] No hay dependencias externas, si así lo exige el NFR.
- [ ] Hay un commit por tarea y cada commit cita IDs.

### Bitácora
- [ ] Las decisiones tienen fecha y referencia.
- [ ] Hay una fila de verificación por CA, con evidencia concreta (no solo "funciona").
- [ ] Hay evidencia de interacción: correcciones al agente y propuestas rechazadas.
- [ ] Está registrada la revisión de seguridad (§3), el relevo (§1) y el tablero de madurez (§5).
- [ ] Es breve: menos de ~150 líneas, o resumida.

### Change Requests
- [ ] Ver Paso 5.

---

## B. Señales de alerta
| Señal | Qué suele indicar |
|---|---|
| Todos los CA en PASS, pero el producto falla al probar 3 al azar | El agente se autoaprobó y nadie verificó |
| SRS escrito *después* del código (fechas, estilo idéntico al código) | Especificación de fachada |
| PA "respondidas" con el texto exacto que propuso el agente, sin ningún rechazo en todo el proyecto | Aprobación sin criterio |
| Requisitos editados sin CR ni historial | Historia reescrita; el cambio no es auditable |
| Archivo de instrucciones (`AGENTS.md`) o bitácora de cientos de líneas | Documentos convertidos en diario; ya no ahorran contexto |
| Código con funciones sin ID que no están en el SRS | Alcance no autorizado (el agente "mejoró" por su cuenta) |

## C. Madurez del producto auditado
Se llena con el proyecto auditado. Compárala con el tablero de madurez de su BITACORA §5: las diferencias son hallazgos.

| Pregunta del auditor | Respuesta | Evidencia (archivo, ID o commit) |
|---|---|---|
| ¿Qué debía hacer el software y quién decidió cada regla? | | |
| ¿Cómo sé que funciona? ¿Se vuelven a correr todas las pruebas? | | |
| ¿Qué se revisó de seguridad? | | |
| ¿Qué cambió, por qué y quién lo aplicó? | | |
| ¿Qué se pudo romper con el cambio y cómo se descartó? | | |
| ¿Otra persona (u otro agente) puede continuar el trabajo mañana? | | |

---
<sub>© 2026 Omar Francisco Velazquez Juarez · CC BY 4.0 · Taller SDD con IA · incluido en el plugin sdd-ia</sub>
