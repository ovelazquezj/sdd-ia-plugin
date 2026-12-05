---
description: "Fase 5 de SDD: implementa UNA tarea aprobada (T-nn) con el protocolo confirmar → validar → ejecutar, pruebas, bitácora y commit con IDs"
argument-hint: "T-nn"
---
Aplica el skill **sdd-ia**. Fase 5 (Implementar). Tarea: **$ARGUMENTS**

1. Si no se indicó una tarea `T-nn`, pide cuál y detente.
2. Lee el archivo de instrucciones del agente, `docs/SDD-01.md` (la fila de la tarea y las DD que toca), los FR/CA del SRS que cita, y la bitácora. Verifica que SRS y SDD estén **aprobados** y que las tareas anteriores estén cerradas.
3. **Confirmar:** resume qué vas a tocar y con qué criterio terminarás. **Validar:** lista supuestos y huecos como PA; separa "lo exige el SRS" de "lo recomiendo yo". Si hay PA, **detente y espera** respuesta.
4. Con luz verde del humano, implementa **solo** esa tarea. Cita los IDs en el código (`// FR-02-003`, o el comentario del lenguaje). Nada fuera de la tarea: lo que falte es PA o CR.
5. Corre **todas** las pruebas (no solo las nuevas) y la revisión de seguridad (OWASP ASVS 5.0 nivel 1). Registra cada CA en la bitácora §2 (PASS, FAIL o PENDIENTE-HUMANO, con evidencia concreta) y la seguridad en §3.
6. Línea de estado en la bitácora y **un commit** que cite IDs: `T-nn: FR-AA-nnn..nnn`. No hagas push sin que te lo pidan. No avances a la siguiente tarea.
