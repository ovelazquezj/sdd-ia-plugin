# sdd-ia — Spec-Driven Development con agentes de IA (plugin para Claude Code)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25401954.svg)](https://doi.org/10.5281/zenodo.25401954)

Empaqueta el **estándar STD-00** del [Taller SDD con IA](https://github.com/ovelazquezj/spec-driven-development-ai-workshop)
para usarlo en cualquier proyecto: el ingeniero **especifica, decide, verifica y deja evidencia auditable**; el agente ejecuta.

- **8 fases y 7 documentos:** VISION-00, SRS-01, SDD-01, ADR, CR, instrucciones del agente (AGENTS.md / CLAUDE.md) y BITACORA.
- **IDs trazables:** `FR-AA-nnn`, `CAn`, `NFR`, `BR`, `PA`, `SUP`, `DD`, `T-nn`, `ADR`, `CR`.
- **Plantillas** con pregunta detonadora (❓) y pista (💡), generalizadas para cualquier proyecto.
- **Auditoría de trazabilidad** SRS → SDD → código → bitácora → CR → commits, para cualquier lenguaje (C/ESP-IDF, Python, JS…).
- **Hook de protección:** pide confirmación humana antes de editar un documento con `estado: aprobado`; los cambios entran por CR.

## Instalación
Dentro de Claude Code:
```
/plugin marketplace add ovelazquezj/sdd-ia-plugin
/plugin install sdd-ia@sdd-ia
```
Requisitos: Git, bash (en Windows lo trae Git for Windows) y Python 3 para el hook y el script de auditoría. Si no hay Python, el hook se omite sin errores.

## Comandos
| Comando | Fase | Qué hace |
|---|---|---|
| `/sdd-ia:iniciar [idea]` | 0 | Abre la bitácora y arranca la entrevista socrática |
| `/sdd-ia:vision` | 1 | Entrevista y redacta VISION-00; luego el archivo de instrucciones del agente |
| `/sdd-ia:srs` | 2 | Requisitos verificables con CA Dado/Cuando/Entonces, NFR, seguridad, SUP y PA |
| `/sdd-ia:disenar` | 3 | SDD-01 §1–§5 y ADR: decisiones con alternativa descartada |
| `/sdd-ia:tareas` | 4 | Tareas `T-nn` por hitos, trazables a FR y CA |
| `/sdd-ia:implementar T-nn` | 5 | Una tarea: confirmar → validar → ejecutar, pruebas, bitácora, commit con IDs |
| `/sdd-ia:verificar` | 6 | CA uno por uno, NFR y seguridad (OWASP ASVS 5.0 N1) en la bitácora |
| `/sdd-ia:cr` | 7 | Abre, analiza o aplica un Change Request |
| `/sdd-ia:relevo` | — | Entregar o retomar el proyecto solo desde el repositorio |
| `/sdd-ia:auditar` | — | Reporte de trazabilidad y, opcional, evaluación con la rúbrica |

Además, el skill `sdd-ia` se activa solo cuando el proyecto ya tiene `docs/VISION-00.md`, `SRS-01.md`, `BITACORA.md` o `CR-*.md`.

## Auditoría sin Claude Code
```
python scripts/verificar_trazabilidad.py <proyecto> [--ext .c,.h,.py] [--entrada main/main.c] [--md reporte.md]
```
Sale con código 1 si hay hallazgos críticos; sirve en CI.

## Relación con el taller
El taller es independiente de la herramienta (chat para especificar, Copilot en Codespaces para construir) y **no requiere este plugin**.
El plugin es un complemento opcional para quien trabaja con Claude Code. El método es una síntesis del autor a partir de Spec Kit, Kiro,
OpenSpec y BMAD; no tiene validación empírica propia (STD-00 §1).

## Licencia y cita
Código (`scripts/`, `hooks/`): MIT, ver `LICENSE`. Estándar, plantillas y documentación: CC BY 4.0, ver `LICENSE-CC-BY-4.0.md`.
Cita: ver `CITATION.cff`.

---
<sub>© 2026 Omar Francisco Velazquez Juarez · Código MIT · Documentación CC BY 4.0</sub>
