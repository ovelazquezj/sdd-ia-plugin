---
description: "Fase 6 de SDD: contrasta lo construido con la spec (todas las pruebas, CA uno por uno, seguridad) y lo registra en la bitácora"
argument-hint: "[T-nn | FR-AA-nnn | todo]"
---
Aplica el skill **sdd-ia**. Fase 6 (Verificar). Alcance: $ARGUMENTS (vacío = todo lo construido).

- Corre todas las pruebas del proyecto. Para cada CA en alcance, contrasta el resultado con su Dado/Cuando/Entonces y escribe en `docs/BITACORA.md` §2: `FR-AA-nnn/CAn | resultado | evidencia` (PASS, FAIL o PENDIENTE-HUMANO cuando requiere observación humana). Evidencia = lo observado (salida, valor, captura), nunca "funciona".
- NFR: mide contra su umbral y regístralo. Seguridad en §3: entradas validadas según el negocio (2.2.1), salida codificada según contexto (1.2.1), sin ejecución dinámica de código (1.3.2).
- **No marques PASS lo que no verificaste.** Un FAIL no se corrige aquí sin instrucción: repórtalo con su ID.
- Al final, ejecuta la auditoría (`python "${CLAUDE_PLUGIN_ROOT}/scripts/verificar_trazabilidad.py" .`) y resume los hallazgos críticos y mayores.
