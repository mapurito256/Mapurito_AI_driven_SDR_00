# Plan: corrección de la auditoría de entradas/salidas entre etapas

**Origen:** auditoría de coherencia ctx00–ctx03 (hallazgos 1–9).
**Principio:** cambios aditivos y de documentación; documentar el contrato que el
runtime (`.agents/mapurito/runtime/policy.mjs`) ya aplica, sin modificar el runtime
ni el flujo sustantivo de las etapas. Nada se inventa: lo que es decisión humana
(contenido de `guardrails.md`) se deja visible, no se rellena.

## Decisión de diseño

El runtime ya exige: ctx00 `approved.{by,at,decision}` + `status: frozen`;
ctx01–ctx03 `status` (`frozen` en ctx01, `approved` en ctx02/03) + `decision` +
`signer` planos. Se **documenta esa forma** (no se unifica a `approved{}`, porque
rompería runtime y pruebas).

## Pasos

| # | Hallazgo | Archivo | Cambio |
|---|---|---|---|
| 1 | H1 baseline ctx01 sin esquema | `specify-requirements/references/records.md` | Sección `requirements-baseline.json`: claves, `status`, `decision`, `signer`, `date`, `upstream_baseline_hash`, `items`, listas; comando jq de verificación. |
| 2 | H5 baseline ctx02 sin esquema | `resolve-architecture-v2/references/records.md` | Sección `architecture-baseline.json`: `status: approved`, `decision`, `signer`, `date`, `inputs`, `items`, `dispositions`, `dfr`, `beyond_mvp`, `plan`. |
| 3 | H4 ctx03 sin `date` ya definido; alinear | `compile-build-package-v2/references/records.md` | Sin cambio de forma; solo referencia cruzada a la tabla central. |
| 4 | H3 hash ctx00 no verificado en ctx02/03 | `ra-admit-inputs`, `cb-admit-analyze`, `ra-gate-check` (G02-1), `cb-gate-check` (G03-1), ambos `records.md` (`inputs`) | Añadir `sha256sum -c` del baseline ctx00, igualdad `document.sha256` ↔ hash del `.md`, e igualdad `upstream_baseline_hash` de ctx01 ↔ hash ctx00. |
| 5 | H2 catálogo de guardrails vacío | `specify-requirements/SKILL.md`, `records.md` (evento 1) | Contar filas `GRD-`; si 0, `admission_checked` lo declara `empty-catalog` y se presenta a la persona. No se inventan guardrails. |
| 6 | H6 layout incompleto, H7 vocabulario de estados, H8 nombres en español | `pipeline-layout/SKILL.md` | Añadir los `.md` de lectura y subcarpetas; tabla central de estados/aprobación por etapa; nota de que los nombres de campo son identificadores. |
| 7 | H7 CONTEXT ctx01 sin `Status` | `specify-requirements/references/templates.md` | Línea `Stage: Ctx01 · Status: frozen`. |
| 8 | H9 lectura declarada no usada | `resolve-architecture-v2/references/records.md` | Quitar `results/ctx01/state.json` de la lista de entradas (el baseline ya lleva los DFR abiertos). |
| 9 | Contrato del arnés | `.agents/mapurito/contracts/handoff.md` | Tabla de campos de aprobación por etapa. |
| 10 | Verificación | — | `node --test .agents/mapurito/tests/runtime.test.mjs`; grep de coherencia. |

## Limitación conocida

Los pasos 1–9 editan archivos que `.claude/settings.json` deniega al ejecutor
(`Edit` sobre etapas, `pipeline-layout`, `.agents`). Es una protección intencional;
no se elude con shell.
