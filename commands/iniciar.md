---
description: "Fase 0 de SDD: abre la bitácora y fija las reglas de la entrevista socrática"
argument-hint: "[qué se quiere construir, para quién y qué problema resuelve]"
---
Aplica el skill **sdd-ia** (estándar STD-00, en `${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/references/estandar.md`). Inicia la **fase 0 (Fundamentos)** en el proyecto actual.

Idea del proyecto (puede venir vacía): $ARGUMENTS

1. Revisa si ya existe `docs/BITACORA.md`, `docs/VISION-00.md` o un archivo de instrucciones (`CLAUDE.md`, `AGENTS.md`). Si existen, **no reinicies**: resume en qué fase está el proyecto y qué sigue, y detente.
2. Lee `${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/references/prompt-socratico.md`. Desde ahora trabajas con esas reglas: eres entrevistador y redactor, no dueño. Una pregunta por mensaje; opciones con consecuencia y recomendación; [PARA EL CLIENTE] en las reglas del negocio; PA y SUP en vez de rellenar; cada decisión marcada (cliente), (equipo) o (supuesto); **no escribes código**.
3. Si falta, pregunta quién decide lo técnico (el equipo) y quién decide las reglas del negocio (el cliente).
4. Crea `docs/BITACORA.md` desde `${CLAUDE_PLUGIN_ROOT}/skills/sdd-ia/assets/plantillas/BITACORA.md` (fecha de hoy, autor = el equipo) y registra la apertura.
5. Explica en máximo 5 líneas cómo vas a trabajar, y haz la **primera pregunta** de la VISION (fase 1). No escribas la VISION todavía.
