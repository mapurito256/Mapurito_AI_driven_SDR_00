# Contexto y estado de la metodología — generar y validar una especificación para software SDR

> **Para qué sirve este documento.** Poner al día sobre la metodología que estamos construyendo: qué se quiere, cómo está diseñada (dos etapas), qué cajones ya están planteados y qué avance real tiene cada uno. Es la puerta de entrada del trabajo; léelo antes de tocar nada.
>
> **Estado verificado en el workspace al 2 de noviembre de 2026.** Todo lo marcado como «implementado» está respaldado por archivos y pruebas corridas; lo demás es diseño o andamio. Donde lo declarado y el repositorio difieren, manda el repositorio (ver §5).
>
> **Convención de idioma:** planificación y organización en español; artefactos de skill (`SKILL.md`, código, referencias, calibración) en inglés.
>
> **Fuentes de verdad:** `02_contexto/zz_Workflow.md` (metodología de referencia) · `03_metodologia-trabajo/planificacion/plan_implementacion.md` (especificación de implementación del motor) · `02_contexto/CONTEXTO-pipeline-prd.md` (pipeline de validación) · `01_referencia/Restricciones_pipeline.md` (restricciones 1–18 con evidencia).

---

## Ruta rápida

1. §1 — qué se quiere lograr (el `Build Package` para el rol de desarrollo).
2. §2 — la metodología de referencia y su filosofía.
3. §3 — el diseño en dos etapas: el motor / la validación del resultado.
4. §4 — los cajones ya planteados (mapa caja → carpeta → estado).
5. §5 — avance verificado del desarrollo (con evidencia).
6. §6 — convenciones e invariantes; §7 — cómo continuar.

---

## 1. Qué se quiere

Construir una **metodología asistida por IA para generar y validar un PRD / documento de especificaciones** de un software basado en SDR (sensor de spectrum-sensing), de modo que el rol de **desarrollador/constructor** reciba como entrada un **`Build Package`**: las reglas y especificaciones de diseño, completas, trazables y verificadas, sin re-discutir decisiones.

El alcance de este desarrollo es **la primera parte de la metodología de referencia** (`02_contexto/zz_Workflow.md`): del problema al `Build Package`. La construcción del prototipo y su verificación están especificadas en el plan (macro-fase b) y sus cajas quedan reservadas.

Filosofía compartida por las dos etapas:

> **La IA genera propuestas con evidencia; el humano valida, pide cambios y decide si continuar o repetir el ciclo.** El modelo nunca aprueba su propia salida.

---

## 2. La metodología de referencia (`zz_Workflow`)

Desarrollada por un doctor investigador; aquí está como `02_contexto/zz_Workflow.md` (texto) y `.pdf`. **Nota de trabajo:** los agentes no pueden leer el PDF; el `.md` es el texto equivalente y la fuente operativa.

Núcleo del flujo de referencia:

- **Etapas acotadas por contexto (Ctx 00–03).** Cada etapa trabaja desde un paquete de contexto y termina en una **salida con nombre**: `Project Definition Baseline` → `Requirements Baseline` → `Architecture & Design Resolution` → `Build Package`.
- **Gates de readiness.** Dos transiciones (01→02 y 02→03) con gate explícito; **toda transición la decide una persona**. La aceptación se decide con criterios predeclarados aplicados a mediciones registradas, nunca por juicio del modelo.
- **Enrutamiento de defectos R0–R3.** R0 alcance · R1 requisitos · R2 diseño · R3 construcción. El alcance congelado solo se reabre por R0, como cambio controlado.
- **Conector A.** El `Build Package` sale de Ctx 03 hacia la fase de construcción/verificación.
- **Seis artefactos transversales:** mapa de arquitectura de prompts, contexto/RAG, suites de evaluación, guardrails, telemetría y gobernanza/privacidad.

Reparto de responsabilidades, replicado en cada etapa: el **modelo** extrae y redacta; el **motor** (código) verifica, calcula y clasifica; el **humano** emite el veredicto de cada gate y decide la salida de cada corrida.

---

## 3. El diseño en dos etapas

| Etapa | Qué es | Salida | Estado |
|---|---|---|---|
| **1 · Motor de desarrollo de prototipos** | Implementar la metodología de referencia etapa por etapa (Ctx 00–03 → `Build Package`; y, especificado, Build/Verificación) con contratos compartidos, calibración y regresión | `Build Package` (reglas y especificaciones de diseño) | Especificación completa (plan v0.1); skills sin implementar |
| **2 · Validación del resultado del motor** | Pipeline de auditoría del documento generado: **Evaluar → Validar → Decidir** con orquestador de rondas | Decisión: aprobar / iterar / parar / escalar | 1 de 4 cajas implementada (Evaluar) |

**Por qué dos etapas.** Generar y auditar fallan distinto: la generación falla por omisión y ambigüedad; la auditoría por complacencia y variabilidad. Separarlas permite que la validación corra con **otro modelo y contexto aislado** y que la decisión sea un **script de reglas fijas**.

**El ciclo humano** (ambas etapas): la IA produce propuestas + evidencia verificable → el humano revisa → corrige o pide cambios → decide continuar, repetir o escalar. Nada avanza por aprobación tácita.

---

## 4. Los cajones ya planteados

El workspace está organizado en seis secciones ([`README.md` raíz](../README.md)); los cajones del flujo viven en [`06_etapas/`](../06_etapas/). Leyenda: ✅ implementado · 🟡 andamio/diseño · ⬜ vacío.

### Etapa 1 · Motor (plan `plan_implementacion.md`, §§3–10)

| Caja del flujo | Carpeta | Skill prevista | Estado |
|---|---|---|---|
| Motor de reglas compartido + orquestador | `06_etapas/etapa-1-motor/proto-engine/` | (script) | ⬜ |
| Ctx 00 · Definición del proyecto | `…/define-problem/` | `define-problem` | ⬜ |
| Ctx 01 · Requisitos + gate 1 | `…/specify-requirements/` | `specify-requirements` | ⬜ |
| Ctx 02 · Arquitectura + gate 2 | `…/resolve-architecture/` | `resolve-architecture` | ⬜ |
| Ctx 03 · Build package (conector A) | `…/compile-build-package/` | `compile-build-package` | ⬜ |
| Build e integración | `…/build-prototype/` | `build-prototype` | ⬜ |
| Verificación y reflexión | `…/verify-prototype/`, `…/classify-failure/`, `…/reflect-prototype/` | `verify-prototype`, `classify-failure`, `reflect-prototype` | ⬜ |
| Calibración y pruebas | `…/calibration/`, `…/tests/` | — | ⬜ |

### Etapa 2 · Validación (`02_contexto/General_workflow.md`)

| Caja del flujo | Carpeta | Salida nombrada | Estado |
|---|---|---|---|
| Evaluar (modelo A) | `06_etapas/etapa-2-validacion/evaluate-prd_v4.1/` | `evaluation.json` (hallazgos candidatos + claims) | ✅ implementada |
| Validar (modelo B, contexto aislado) | `…/validate-findings/` | Hallazgos validados + puntajes recalculados | 🟡 andamio + diseño |
| Decidir (script) | `…/decide-cycle/` | APPROVE · ITERATE · STOP_* · ESCALATE_HUMAN | 🟡 reglas, sin script |
| Orquestador | `…/orchestrator/` | Rondas · historial · mejor versión · informe | ⬜ pendiente |

### Dónde está cada cosa

| Fuente | Qué define |
|---|---|
| `03_metodologia-trabajo/planificacion/plan_implementacion.md` | Especificación de implementación del motor: modelo de datos, patrón interno, defensa contra la omisión, gates, calibración, mapa restricción→etapa→artefacto |
| `02_contexto/zz_Workflow.md` | Metodología de referencia (fuente de verdad) |
| `02_contexto/CONTEXTO-pipeline-prd.md` | Diseño del pipeline de validación (V0–V3, reglas de decisión) |
| `02_contexto/General_workflow.md` · `02_contexto/flujo-evaluate-prd.md` | Flujo de validación · contrato de Evaluar |
| `01_referencia/Restricciones_pipeline.md` · `01_referencia/problemas-abiertos-desarrollo-con-ia.md` | Restricciones 1–18 con evidencia · 20 problemáticas abiertas |
| `05_especificaciones-implementacion/README.md` | Restricciones para probar la metodología completa (aislamiento de modelos, entornos e información) |

---

## 5. Avance verificado del desarrollo

### Lo que está implementado (con evidencia)

| Componente | Evidencia |
|---|---|
| **Evaluar** (`evaluate-prd_v4.1/`) | Skill completa (SKILL.md, esquemas, catálogo generado, motor, caso A). **31/31 pruebas en verde**. Caso A end-to-end idéntico a `expected-evaluation.json`: **71/100, 19 hallazgos, 20 claims** |

### Lo que está en diseño o andamio

| Componente | Qué hay exactamente |
|---|---|
| **Motor (etapa 1)** | Especificación completa en `plan_implementacion.md` v0.1 (996 líneas: modelo de datos con `record.json` + `trace.json`, patrón interno de 7 pasos, defensa contra la omisión M1–M5, gates 1–3, ciclo R0–R3, calibración L-A…L-E, mapa restricción→artefacto). Borradores de skills fuera del repo (`iot_research_context/02_agents_methodology/`). Sin implementar |
| **Validar** (`validate-findings/`) | Andamio creado 2026-11-02: carpetas vacías + motor compartido enlazado. Sin SKILL.md ni código propio. Diseño en `02_contexto/CONTEXTO-pipeline-prd.md` §5 |
| **Decidir** | Reglas escritas (compuertas duras, umbral ≥75, política de ciclo); umbrales provisionales; sin script |
| **Orquestador** | Definido por función; sin archivos |

### Hallazgos al verificar el estado declarado

1. **Lo declarado como «dos sub-etapas implementadas» no coincide con el workspace:** solo `evaluate-prd_v4.1/` tiene implementación completa; `validate-findings/` es un andamio de carpetas vacío.
2. **Referencias huérfanas en `02_contexto/CONTEXTO-pipeline-prd.md` §3:** se citan `validator-calibration.md` y `orchestrator-drafts/report-template.md`; ninguno existe.
3. **Los borradores de skills del motor están fuera del repo** (`iot_research_context/02_agents_methodology/`), no en las carpetas de `06_etapas/`.
4. **`plan_implementacion.md` fue reescrito** (v0.1, 2026-11-02) y ahora especifica las ocho skills del motor (`define-problem` … `reflect-prototype`) y el layout de artefactos; el andamio de `06_etapas/` sigue ese layout.
5. La presentación HTML de la metodología ya no está en el workspace (retirada).

---

## 6. Convenciones e invariantes

- **Idioma:** planificación en español; artefactos de skill en inglés.
- **Regla de los tres sitios:** toda regla vive en `SKILL.md`, `engine-rules.md` y el código; los tres coinciden.
- **Calibración congelada:** cada etapa con `expected-*.json`; cambiar una regla exige actualizar la calibración en la misma versión.
- **Motor de reglas único** y fail-closed, compartido entre etapas.
- **Modelos nunca auto-aprueban;** el revisor humano decide todo transition.
- **Aceptación por mediciones:** criterios predeclarados sobre mediciones registradas.
- **Citas verificadas literalmente** contra la entrada antes de admitirse.
- **Alcance congelado** (Ctx 00): solo se reabre por R0.
- **Prueba de regresión del pipeline de validación:** caso A = 71/100 con 19 hallazgos; las 31 pruebas pasan.

---

## 7. Cómo continuar desde aquí

1. **Siguiente paso inmediato (decidido):** diseñar la **metodología de trabajo con el agente** — sus documentos de descripción ([`03_metodologia-trabajo/`](../03_metodologia-trabajo/)) y las **skills** ([`04_skills/`](../04_skills/), skill madre + hijas).
2. Después: seguir con el diseño de la metodología para generar el `Build Package`, implementando las skills del motor según `plan_implementacion.md` (orden en §10.5).
3. En paralelo o después: formalizar las 20 problemáticas de [`01_referencia/problemas-abiertos-desarrollo-con-ia.md`](../01_referencia/problemas-abiertos-desarrollo-con-ia.md) como restricciones de implementación, y consolidar [`05_especificaciones-implementacion/`](../05_especificaciones-implementacion/).
