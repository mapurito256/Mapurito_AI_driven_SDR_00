# G0 — Análisis de Brechas GT vs Plantillas

> **Generado:** 2026-11-12  
> **Ciclo:** `01_hackrf_fm_peaks_v4`  
> **Estado del validador:** `exit 1` — 37 errores, 1 advertencia  
> **Archivo StRS:** `.codeanvil/GT/StRS.md`  
> **Archivo SyRS:** `.codeanvil/GT/SyRS.md`

Este documento no forma parte del ciclo V-SIL. Es una referencia de lectura para
decidir qué corregir antes de continuar el draft G0. Los errores se dividen en tres
grupos: metadatos, cobertura de trazabilidad cruzada, y contenido omitido (missing
list de S0, no bloqueante para el validador).

---

## 1. Errores bloqueantes — G0 exit 1

### 1.1 Metadatos vacíos (4 errores, ambos documentos)

El validador (Phase 2) requiere que `Organization` sea un valor concreto y que
`Classification` sea exactamente `PUBLIC`, `INTERNAL` o `CONFIDENTIAL`. Ambos
documentos llevan el marcador `_Not supplied by the Build Package._` en esos dos
campos, que el validador rechaza explícitamente.

| Campo | Archivo | Línea | Error |
|---|---|---|---|
| `Organization` | StRS.md | 20 | Placeholder rechazado — se requiere valor concreto |
| `Classification` | StRS.md | 22 | Placeholder rechazado — debe ser `PUBLIC \| INTERNAL \| CONFIDENTIAL` |
| `Organization` | SyRS.md | 20 | Ídem |
| `Classification` | SyRS.md | 22 | Ídem |

**Causa:** El Build Package (`ESPECIFICACION-DESARROLLO.md`) no declara organización
propietaria ni nivel de clasificación. S0 dejó los campos con el marcador de faltante,
que es correcto para el contenido de bloques, pero el validador rechaza ese marcador
en la tabla de metadatos porque esos campos son informativos del documento, no parte
de los requisitos.

**Qué se necesita:**
- `Organization`: el nombre de la entidad que posee el documento (ej. la universidad,
  la ANE, o ambas).
- `Classification`: el nivel de distribución del documento.

---

### 1.2 Regla G0-X — cobertura STK (33 errores)

La regla cruzada de G0 dice: **cada bloque STK- del StRS debe aparecer en el campo
`Traces to` de al menos un bloque SYS- del SyRS.** El SyRS producido por S0 tiene
23 bloques SYS que cubren la cadena de medición (adquisición → estimación espectral →
calibración → verificación → detección → asignación → reporte → web → supervisión),
pero omite cobertura para 7 grupos temáticos.

#### Resumen de cobertura actual

| Subsección SyRS | Bloques SYS existentes | STK cubiertos |
|---|---|---|
| Adquisición y escaneo | SYS-ACQ-001 a 004 | STK-ACQ-001–004, 006–008 |
| Estimación espectral | SYS-EST-001 a 004 | STK-ACQ-001–003, STK-PWR-001 |
| Calibración de amplitud | SYS-CAL-001 a 004 | STK-CAL-001, 003, 006, 008, 009 |
| Verificación periódica | SYS-VER-001 a 002 | STK-CAL-003, 004, 005 |
| Detección de ocupación | SYS-DET-001 a 005 | STK-DET-001–008, STK-QUA-002 |
| Comparación de asignación | SYS-ASN-001 | STK-ASN-001, 002 |
| Escritura de reporte | SYS-RPT-001 | STK-RPT-001, 003, 005 |
| Servicio web | SYS-WEB-001 | STK-WEB-001–008 |
| Supervisión | SYS-SUP-001 | STK-AVL-001, STK-QUA-002 |

**Total cubierto:** 41 de 74 bloques STK. **Sin cubrir: 33.**

#### Detalle de los 33 STK sin cobertura

---

**Grupo A — Calidad de datos de adquisición (1 bloque)**

| STK | Título | Qué pide | Por qué no está en SyRS |
|---|---|---|---|
| `STK-ACQ-005` (línea 278) | Zero Overflow / Lost Frames | El sistema SHALL sostener adquisición a la tasa desplegada sin overflows ni tramas perdidas | SYS-ACQ-003 cubre detección de overflow (lo que hace el sistema cuando detecta uno), pero su `Traces to` no incluye STK-ACQ-005 que trata la condición operativa de no tener ninguno |

---

**Grupo B — Modelo de datos de potencia (6 bloques, STK-PWR-002 a 007)**

El SyRS especifica cómo se calcula la potencia calibrada (SYS-CAL-001), pero no tiene
ningún bloque SYS que especifique los requisitos sobre los valores de salida de potencia:
exactitud, campos obligatorios en el registro, gestión de límites ausentes, ni procedencia.

| STK | Título | Qué pide |
|---|---|---|
| `STK-PWR-002` (línea 559) | Power Accuracy | Error absoluto ≤ 3 dB después de calibración |
| `STK-PWR-003` (línea 580) | Uncertainty Reporting | Reportar media-anchura de incertidumbre + base junto a cada valor |
| `STK-PWR-004` (línea 601) | Required Output Fields | Cada salida con: valor + incertidumbre + límite-o-registro-de-ausencia + comparación |
| `STK-PWR-005` (línea 622) | No-Limit Recording | Si no hay límite configurado, NO presentar como "dentro del límite" |
| `STK-PWR-006` (línea 643) | No Indeterminate Conversion | No convertir estado indeterminado en "dentro" o "fuera" del límite |
| `STK-PWR-007` (línea 664) | Power Provenance Recording | Guardar con cada valor el estado de ganancia y el ID del registro de calibración |

**Bloque SYS que falta:** Un bloque `SYS-PWR-001` que agrupe estas restricciones sobre
el modelo de dato de potencia de salida.

---

**Grupo C — Contenido del registro de calibración (2 bloques)**

SYS-CAL-002 cubre estados de validez y el SHA-256 de configuración, pero su `Traces to`
no incluye los dos STK que describen qué debe contener el registro y cuándo se realiza la
comparación de configuración.

| STK | Título | Qué pide |
|---|---|---|
| `STK-CAL-002` (línea 710) | Calibration Record Contents | 5 campos obligatorios: ID, configuración HW/FW, plano de referencia, fuente de referencia, estado de validez |
| `STK-CAL-007` (línea 815) | Measurement Configuration Match | La configuración en medición debe ser idéntica a la usada en la calibración activa |

**Acción más simple:** Agregar `STK-CAL-002` y `STK-CAL-007` al campo `Traces to`
de `SYS-CAL-002` (cuyos criterios de aceptación ya cubren ambas condiciones).

---

**Grupo D — Motor de alertas (7 bloques, STK-ALR-001 a 007)**

El SyRS no tiene ningún bloque SYS para el subsistema de alertas. Los 7 STK del grupo
ALR quedan completamente sin cobertura.

| STK | Título | Qué pide |
|---|---|---|
| `STK-ALR-001` (línea 1016) | Channel-Silent Alert | Alerta `channel_silent` si una estación asignada lleva N horas de silencio (N configurable, 0.1–720 h) |
| `STK-ALR-002` (línea 1037) | Uncertain Observations Do Not Count | Las observaciones Uncertain NO cuentan como silencio |
| `STK-ALR-003` (línea 1058) | Unexpected-Occupancy Alert | Alerta `unexpected_occupancy` si un canal está Occupied y no está asignado |
| `STK-ALR-004` (línea 1079) | Sensor-Offline Alert | Alerta `sensor_offline` si no llega health record en 3 períodos de escaneo |
| `STK-ALR-005` (línea 1100) | Calibration-Not-Demonstrated Alert | Alerta `calibration_not_demonstrated` si la calibración no puede demostrarse o el intervalo expira |
| `STK-ALR-006` (línea 1121) | Noise-Floor-Drift Alert | Alerta `noise_floor_drift` si el piso de ruido mediano se desplaza > 6 dB en 24 h |
| `STK-ALR-007` (línea 1142) | No Alert From Power Without Limit | Si no hay límite configurado para potencia, NOT generar alertas basadas en esa potencia |

**Bloque SYS que falta:** Un bloque `SYS-ALR-001` que especifique las reglas del motor
de alertas: 5 tipos de alerta, condiciones de disparo, condiciones de cierre y la
restricción de no alertar sin límite.

---

**Grupo E — Etiquetas de evidencia de tamizaje (2 bloques)**

SYS-WEB-001 lleva en sus criterios de aceptación la restricción de evidencia de tamizaje
y la prohibición de determinar cumplimiento, pero su `Traces to` lista solo STK-WEB-001
a 008, dejando fuera los dos STK que formalizan esas restricciones.

| STK | Título | Qué pide |
|---|---|---|
| `STK-WEB-009` (línea 1335) | Screening Evidence Label | TODA salida (registro, reporte, dashboard) debe identificarse como evidencia de tamizaje, NO como determinación de cumplimiento |
| `STK-WEB-010` (línea 1356) | No Compliance Determination | El sistema NOT establecerá cumplimiento ni incumplimiento regulatorio por sí mismo |

**Acción más simple:** Agregar `STK-WEB-009` y `STK-WEB-010` al `Traces to` de
`SYS-WEB-001` (el contenido ya los cubre).

---

**Grupo F — Configuración del nodo y del reporte (4 bloques)**

SYS-RPT-001 cubre la estructura del reporte (STK-RPT-001, 003, 005) pero su `Traces to`
no incluye los STK de configuración de ubicación, tiempo de registro, límite de error de
asignación, ni despliegue multi-nodo.

| STK | Título | Qué pide |
|---|---|---|
| `STK-RPT-002` (línea 1402) | Node Location Configuration | El usuario puede ingresar país, ciudad y nombre/dirección del nodo |
| `STK-RPT-004` (línea 1444) | Configurable Record Time | El usuario puede configurar el tiempo de registro; mínimo 10 min |
| `STK-RPT-006` (línea 1486) | Configurable Channel Assignment Error Limit | El usuario puede ajustar el límite de error de asignación; máximo 20 kHz |
| `STK-RPT-007` (línea 1507) | Multi-Node Deployment Without Code Modification | Agregar y configurar otro nodo sin reescribir código |

**Opciones:** Extender el `Traces to` de SYS-RPT-001 con STK-RPT-002 y STK-RPT-004
(el contenido del bloque ya los implica), y crear un bloque `SYS-CFG-001` para los
parámetros de configuración del sitio (STK-RPT-006, STK-RPT-007).

---

**Grupo G — Plataforma física y entorno (8 bloques, STK-PHY-001 a 008)**

No existe ningún bloque SYS en el SyRS para los requisitos físicos, de despliegue,
de costo y de entorno. Estos son requisitos MUST de alta prioridad del Build Package.

| STK | Título | Qué pide |
|---|---|---|
| `STK-PHY-001` (línea 1532) | HackRF One as Mandatory Receiver | El receptor SHALL ser el HackRF One |
| `STK-PHY-002` (línea 1553) | Node Cost Limit | Costo ≤ 3 200 USD (sin referencias de calibración ni licencias) |
| `STK-PHY-003` (línea 1574) | Mains Voltage 120 V | El nodo SHALL operar con red eléctrica 120 V |
| `STK-PHY-004` (línea 1595) | Mains Frequency 60 Hz | El nodo SHALL operar a 60 Hz |
| `STK-PHY-005` (línea 1616) | Indoor and Outdoor Operation | El nodo SHALL operar en interior y exterior |
| `STK-PHY-006` (línea 1637) | Dust and Rain Sealing (IP65) | El nodo SHALL estar encerrado con protección IP65 |
| `STK-PHY-007` (línea 1658) | Ambient Temperature 40 °C | El nodo SHALL operar hasta 40 °C de temperatura ambiente |
| `STK-PHY-008` (línea 1679) | No GPS Receiver | El nodo NOT incluirá receptor GPS |

**Bloque SYS que falta:** Un bloque `SYS-PHY-001` que liste los requisitos de la
plataforma física: receptor obligatorio, límite de costo, alimentación eléctrica,
temperatura operativa, estanqueidad y exclusión de GPS.

---

**Grupo H — Disponibilidad, reproducibilidad y validación en campo (3 bloques)**

SYS-SUP-001 traza a STK-AVL-001 (disponibilidad ≥ 95 %) y STK-QUA-002, pero no a los
otros tres STK del grupo AVL.

| STK | Título | Qué pide |
|---|---|---|
| `STK-AVL-002` (línea 1725) | Availability Instant Definition | Un instante se cuenta como disponible si existe un registro de escaneo completo en los tres períodos previos |
| `STK-AVL-003` (línea 1746) | Reproducibility at Another Site | Medición, tamizaje y reportes reproducibles en otro sitio (≥ 10 de 12 puntos) |
| `STK-AVL-004` (línea 1767) | 72-Hour Field Validation | Validación continua de 72 h en campo con lista de estaciones publicada |

**Opciones:** Agregar `STK-AVL-002` al `Traces to` de SYS-SUP-001 y crear un bloque
`SYS-AVL-001` para reproducibilidad y validación en campo (STK-AVL-003, STK-AVL-004).

---

## 2. Advertencia no bloqueante

| Advertencia | Archivo | Línea | Descripción |
|---|---|---|---|
| W001 | StRS.md | 1963 | `HWC-ENV-001` — el campo `Source ref` contiene `Build Package §3.12`, que no comienza con un ID de referencia del §1.4 (REF-001…REF-009). El validador espera que sea `REF-NNN` |

**Causa:** HWC-ENV-001 es un valor *derivado* del Build Package, no de una hoja de datos.
La solución es agregar al §1.4 de StRS una referencia `REF-010` que apunte al
Build Package mismo, o cambiar el `Source ref` a `REF-001` si se considera que el
parámetro viene del datasheet del HackRF (lo que sería incorrecto; viene del §3.12 de la
especificación). La advertencia no bloquea el exit code, pero debe decidirse.

---

## 3. Missing list de S0 — contenido omitido (no bloquea al validador)

Estos campos quedaron con marcadores de faltante porque el Build Package no los
suministra. El validador de G0 **no** los rechaza (son campos de texto libre, no
metadatos de tabla), pero representan lagunas de contenido a decidir.

| Archivo | Campo / Sección | Situación |
|---|---|---|
| StRS + SyRS | `Author(s)`, `Reviewer(s)`, `Approver(s)` | No indicados en el Build Package |
| StRS + SyRS | `REF-001`–`REF-009` Version / Date | No suministrado por el Build Package |
| StRS | §6 Traceability — columna Business Objective (OBJ-NNN) | No hay objetivos de negocio formalizados en el Build Package |
| StRS | §3.1 NRM blocks | El Build Package no cita ninguna norma regulatoria (ITU, GUM, ISO, ANE) |
| SyRS | §2.3 Normative-to-Method Mapping | Sin fuentes normativas → aplica "Not applicable" |
| SyRS | SYS-VER-002 — intervalo máximo de verificación | Build Package dice 40 días (3 456 000 s) pero la justificación interna apunta a 30 días (2 592 000 s); discrepancia anotada, pendiente de aclaración con el autor |

---

## 4. Resumen de acciones para cerrar el draft G0

| # | Qué hay que hacer | Bloquea al validador | Ruta |
|---|---|---|---|
| 1 | Suministrar `Organization` y `Classification` en ambos documentos | **Sí** (4 errores) | Decisión del autor → editar StRS.md y SyRS.md líneas 20/22 |
| 2 | Agregar `STK-ACQ-005` a `SYS-ACQ-003.Traces to` | **Sí** (1 error) | Edición mínima en SyRS.md |
| 3 | Agregar `STK-CAL-002` y `STK-CAL-007` a `SYS-CAL-002.Traces to` | **Sí** (2 errores) | Edición mínima en SyRS.md |
| 4 | Agregar `STK-WEB-009` y `STK-WEB-010` a `SYS-WEB-001.Traces to` | **Sí** (2 errores) | Edición mínima en SyRS.md |
| 5 | Agregar `STK-RPT-002` y `STK-RPT-004` a `SYS-RPT-001.Traces to` | **Sí** (2 errores) | Edición mínima en SyRS.md |
| 6 | Agregar `STK-AVL-002` a `SYS-SUP-001.Traces to` | **Sí** (1 error) | Edición mínima en SyRS.md |
| 7 | Agregar `STK-PWR-002` a algún bloque SYS existente, o crear `SYS-PWR-001` | **Sí** (1 error) | Decisión de contenido — ¿va en SYS-CAL-001 o bloque nuevo? |
| 8 | Crear `SYS-PWR-001` para STK-PWR-003 a 007 (modelo de dato de potencia) | **Sí** (5 errores) | Bloque SYS nuevo en SyRS.md §3 |
| 9 | Crear `SYS-ALR-001` para STK-ALR-001 a 007 (motor de alertas) | **Sí** (7 errores) | Bloque SYS nuevo en SyRS.md §3 |
| 10 | Crear `SYS-CFG-001` para STK-RPT-006, STK-RPT-007 (configuración del sitio) | **Sí** (2 errores) | Bloque SYS nuevo en SyRS.md §3 |
| 11 | Crear `SYS-PHY-001` para STK-PHY-001 a 008 (plataforma física) | **Sí** (8 errores) | Bloque SYS nuevo en SyRS.md §3 |
| 12 | Crear `SYS-AVL-001` para STK-AVL-003, STK-AVL-004 (reproducibilidad y validación) | **Sí** (2 errores) | Bloque SYS nuevo en SyRS.md §3 |
| 13 | Corregir `HWC-ENV-001.Source ref` al formato REF-NNN | No (advertencia) | Editar StRS.md línea 1963 o agregar REF-010 |
| 14 | Suministrar Author / Reviewer / Approver | No | Decisión del autor |
| 15 | Suministrar versiones / fechas de REF-001–009 | No | Búsqueda de datasheets |
| 16 | Aclarar intervalo máximo de verificación (40 vs 30 días) | No | Decisión del autor del Build Package |

**Acciones 2–6 y 13:** ediciones mecánicas de una línea en SyRS.md / StRS.md, sin crear
contenido nuevo.  
**Acciones 7–12:** requieren escribir bloques SYS con criterios de aceptación derivables
del Build Package.  
**Acciones 1 y 14–16:** requieren decisión o información del autor.

Cuando todas las acciones 1–13 estén aplicadas el validador debería retornar `exit 0`.

---

## 5. Contexto: por qué ocurrió la brecha en SyRS

S0 interpretó el SyRS como una especificación técnica de la **cadena de medición**
(la parte metrológica: adquisición → estimación → calibración → detección → reporte →
web → supervisión). Esta interpretación cubre muy bien los requisitos de señal y
procesamiento pero omite los requisitos **de sistema** que no son parte de la cadena
de medición: alertas, modelo de dato de salida, configuración del sitio, plataforma
física, disponibilidad y validación en campo.

La regla G0-X no distingue entre "requisito metrológico" y "requisito de sistema":
exige cobertura de **todos** los STK. El SyRS necesita ampliar su §3 con los grupos
temáticos faltantes para satisfacer esa regla.
