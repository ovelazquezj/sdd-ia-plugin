---
id: ANEXO-01
tipo: ANEXO
titulo: Agentes de código viables y archivo de instrucciones que lee cada uno
estado: aprobado
version: 1.0
autor: Omar Francisco Velazquez Juarez
fecha: 2026-11-16
depende_de: [STD-00]
trazabilidad:
  origen: [CR-003]
  afecta: [GUIA-03, participante/plantillas/AGENTS.md, auditoria/verificar_trazabilidad.py]
---

# Agentes de código viables (fases 5 a 7)

La **ruta de referencia** del taller es **GitHub Codespaces con Copilot Free**: corre en el navegador y no requiere instalar nada (CR-003 D5, PA-C17).
Quien ya tenga otro agente puede usarlo. El chat socrático (GUIA-03) entrega el archivo de instrucciones con el nombre que ese agente lee.
**Nombre por omisión: `AGENTS.md`.** El script de trazabilidad acepta, en este orden: `AGENTS.md`, `.github/copilot-instructions.md`, `CLAUDE.md`, `GEMINI.md` (CR-003 PA-C12).

Verificado el 2026-11-16. "Verificado" = leído en la documentación oficial; "[NV]" = no verificado en fuente primaria, no se usa como base.

| Agente | Corre en navegador | Archivo de instrucciones | Estado | Fuente |
|---|---|---|---|---|
| **Codespaces con Copilot** (referencia) | Sí | `.github/copilot-instructions.md` o `AGENTS.md`. **No lee `CLAUDE.md`.** | Verificado | GitHub Docs, *Using GitHub Copilot in GitHub Codespaces* (Copilot "in any codespace that you open in the VS Code web client"); VS Code Docs, *Use custom instructions* (arnés Copilot: "`.github/copilot-instructions.md` or `AGENTS.md`"); GitHub Docs, *Plans for GitHub Copilot* (modo agente incluido en Free) |
| Copilot CLI | No (terminal) | `.github/copilot-instructions.md`, `.instructions.md` por ruta, `AGENTS.md`, `CLAUDE.md` o `GEMINI.md` | Verificado | GitHub Docs, *Custom instructions support* |
| Copilot cloud agent (en github.com) | Sí | `.github/copilot-instructions.md`, `.instructions.md`, `AGENTS.md`, `CLAUDE.md` o `GEMINI.md` | Verificado; no se incluye en Copilot Free ("Copilot in the cloud") | GitHub Docs, *Custom instructions support* y *Plans* |
| Claude Code | Terminal (sesiones en la nube con plan de pago) | `CLAUDE.md`. Lee `AGENTS.md` si no hay `CLAUDE.md`, `.claude/CLAUDE.md` ni `CLAUDE.local.md` en el directorio de trabajo o arriba de él. | Verificado | Claude Code Docs, *How Claude remembers your project*, sección *AGENTS.md* |
| OpenAI Codex, Jules, Cursor, Gemini CLI, opencode, Zed, Windsurf, Aider y otros | Varía | `AGENTS.md` | Lista de compatibilidad del formato; no se verificó cada herramienta | agents.md (formato abierto, custodiado por la Agentic AI Foundation de la Linux Foundation) |
| Google Antigravity | No (IDE de escritorio) | `AGENTS.md` o `GEMINI.md` | [NV] | Solo fuentes secundarias |
| Kiro | No (IDE de escritorio) | Steering propio; lectura de `AGENTS.md` no verificada | [NV] | — |
| Google AI Studio (Build) | Sí | No verificado | [NV] | — |

## Cuotas de la ruta de referencia
| Recurso | Cuota | Fuente |
|---|---|---|
| Copilot Free | 2,000 completions al mes y "an allowance of GitHub AI Credits" **sin monto publicado**. Modelos solo por selección automática. | GitHub Docs, *Plans for GitHub Copilot* |
| Codespaces (cuenta personal gratuita) | 120 h de cómputo y 15 GB-mes al mes. El costo es proporcional a los núcleos de la máquina. | GitHub Docs, *Billing for GitHub Codespaces* |

La asignación de Copilot Free se mide antes del taller (CR-003 PA-C04; `demos/prueba-carga/PRUEBA-CARGA-V2.md`, tramo b).

## Advertencia para el taller
El chat de Copilot ofrece **"Generate Agent Instructions"**. No se usa: el archivo de instrucciones recoge las decisiones de la pareja y sale del chat socrático (CR-003 D4).

---
<sub>© 2026 Omar Francisco Velazquez Juarez · CC BY 4.0 · Taller SDD con IA · incluido en el plugin sdd-ia</sub>
