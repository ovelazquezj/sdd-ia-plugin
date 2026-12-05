---
description: "Relevo SDD: entregar el proyecto (pruebas en verde, bitácora, commit) o retomarlo solo desde el repositorio"
argument-hint: "[entregar | recibir]"
---
Aplica el skill **sdd-ia**. Protocolo de relevo, STD-00 §7.1. Modo: $ARGUMENTS

- **entregar**: corre todas las pruebas y confirma que están en verde; deja la bitácora al día (estado y qué sigue); commit citando IDs. Pregunta antes de hacer push.
- **recibir** (o vacío): haz pull si el humano lo autoriza. Lee en orden: instrucciones del agente → VISION → SRS → SDD → BITACORA → CR. **No le preguntes a quien entregó**: todo debe estar en el repositorio; lo que falte es una PA (hueco de documentación). Antes de cambiar nada, registra en la bitácora §1 quién retoma, desde qué commit (`git log -1 --format=%h`) y qué leyó. Después resume el estado y propone el siguiente paso.
