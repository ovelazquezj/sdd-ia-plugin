---
description: "Fase 7 de SDD: abre, analiza o aplica un Change Request sobre documentos aprobados (CR-nnn)"
argument-hint: "[nuevo <qué cambia> | analizar CR-nnn | aplicar CR-nnn]"
---
Aplica el skill **sdd-ia**. Fase 7 (Consolidar), STD-00 §6. Argumentos: $ARGUMENTS

Un documento aprobado **no se edita directamente**. Según el argumento:

- **nuevo**: crea `docs/CR-nnn.md` desde `${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/assets/plantillas/CR-001.md` (siguiente número libre), `estado: propuesto`. Lo que se pide y por qué lo escribe el humano: entrevístalo una pregunta a la vez. §1 (lo que hay hoy) **verificado en el código**, no de memoria.
- **analizar**: análisis de impacto: qué FR, CA, NFR, BR, DD, T y archivos de código toca; cómo interactúa con las reglas vigentes; qué CA hay que volver a probar. Lo dudoso como PA. `estado: analizado`. Espera las decisiones D1…Dn y la aprobación del humano.
- **aplicar** (solo con el CR `aprobado`): primero compara el CR con el código y avisa si algo no cuadra. Luego publica nuevas versiones de SRS y SDD (`version` sube; requisitos nuevos con `origen: CR-nnn`; los reemplazados pasan a `obsoleto`, sin reutilizar IDs; historial del documento cita el CR). Implementa, corre **todas** las pruebas y la revisión de seguridad, registra en la bitácora, commit con IDs, y `estado: implementado` → `verificado` cuando todo pase.

El hook de sdd-ia pedirá confirmación al editar documentos aprobados: es esperado al aplicar un CR aprobado.
