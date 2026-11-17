# Build package baseline — reading copy
Approved 2026-11-12 by the person responsible for the project (APROBAR at V2). JSON: output/build-package-baseline.json sha256 f59acdb3e381cf4af06372061f201b6985538fafd5692f4a8f58ff6aa6e506d2. Final document: output/final-spec.md sha256 68a81c250b75baec18b971639a0e2e5661664be0a00ae40c4edb3f160bd90221.

## Modules in order
| SPEC | Kind | Title | File |
|---|---|---|---|
| SPEC-01 | hardware | SDR receiver: fixed reference HackRF One, operating limits | stages/ctx03/substages/03.2.md |
| SPEC-03 | hardware | Antenna and RF cabling | stages/ctx03/substages/03.2.md |
| SPEC-02 | hardware | Compute board: fixed reference Raspberry Pi 5 8 GB, storage medium, operating limits | stages/ctx03/substages/03.2.md |
| SPEC-07 | nfr | Time service: UTC stamping from network time | stages/ctx03/specs/SPEC-07.md |
| SPEC-06 | interface | Site configuration as declarative data | stages/ctx03/specs/SPEC-06.md |
| SPEC-04 | hardware | Mains power supply 120 V / 60 Hz to 5 V / 5 A | stages/ctx03/substages/03.2.md |
| SPEC-08 | algorithm | Sweep strategy and acquisition service (stepped captures, gains, loss detection) | stages/ctx03/specs/SPEC-08.md |
| SPEC-05 | hardware | Enclosure, cooling and cable entries | stages/ctx03/substages/03.2.md |
| SPEC-09 | algorithm | Spectral estimator and channel power over 256 kHz | stages/ctx03/specs/SPEC-09.md |
| SPEC-10 | procedure | On-site amplitude calibration, uncertainty and dynamic-range characterization | stages/ctx03/specs/SPEC-10.md |
| SPEC-12 | algorithm | Occupancy detector: energy detection, noise-floor reference, Uncertain band | stages/ctx03/specs/SPEC-12.md |
| SPEC-11 | procedure | Periodic verification of the amplitude correction with an independent reference | stages/ctx03/specs/SPEC-11.md |
| SPEC-13 | algorithm | Assignment comparator: occupancy against the station-assignment reference | stages/ctx03/specs/SPEC-13.md |
| SPEC-14 | interface | Channel-scan record, health record and screening-evidence labelling | stages/ctx03/specs/SPEC-14.md |
| SPEC-16 | interface | Volatile history store | stages/ctx03/specs/SPEC-16.md |
| SPEC-15 | interface | Screening report writer and calibration-record files on disk | stages/ctx03/specs/SPEC-15.md |
| SPEC-17 | interface | Alert engine: rules, thresholds, configuration | stages/ctx03/specs/SPEC-17.md |
| SPEC-20 | procedure | Cross-site reproducibility procedure and agreement rule | stages/ctx03/specs/SPEC-20.md |
| SPEC-19 | interface | Error handling and supervision: state table, error codes, restart | stages/ctx03/specs/SPEC-19.md |
| SPEC-18 | interface | Web service: four views, alert presentation, report download, no login | stages/ctx03/specs/SPEC-18.md |
| SPEC-22 | nfr | Resource allocation: memory, storage, thermal and power limits; final compute load | stages/ctx03/specs/SPEC-22.md |
| SPEC-21 | nfr | Performance allocation: scan period and processing time budget | stages/ctx03/specs/SPEC-21.md |
| SPEC-23 | nfr | Reliability allocation: availability, watchdog and recovery values | stages/ctx03/specs/SPEC-23.md |
| SPEC-24 | test | Acceptance, qualification and procedure tests | stages/ctx03/specs/SPEC-24.md |

## Counts
333 parameters, 29 procedures, 33 schemas, 88 error codes, 156 tests (74 acceptance), 9 hardware cards, 54 budget rows, 5 deferrals, 13 open points.

## Answers of the person at V2
- Q-03-02: O1 — k = 2; al menos 10 de 12 puntos con En ≤ 1, ninguno con diferencia superior a 6 dB y al menos 60 observaciones vacantes de 10 canales por sitio.
- Q-03-03: O1 — Hasta 8 solicitudes simultáneas, 64 en espera durante hasta 30 s y 20 MB/s de descarga total; se admite una respuesta de ocupación ante saturación.
- Q-03-04: O1 — Alertar también cuando los escaneos fallan y no se publican registros, aunque sigan llegando registros de salud; plazo de 18 s desde el último registro válido.
- Q-03-05: O1 — Contar las horas en que el canal asignado se observa libre, sin añadir horarios de emisión. Se aceptan alertas por estaciones que cesan emisiones legítimamente.
- Q-03-06: O1 — Eliminar primero los segmentos cerrados de más de 30 días; si no es suficiente, detener la escritura del informe y continuar el monitoreo con el estado señalado. Se acepta que los resultados posteriores no se guarden hasta recuperar espacio.
- Q-03-07: O1 — Para AC-73, considerar producido el resultado cuando se completa su escritura en el informe; el escaneo en escritura al interrumpirse no se considera producido.
- Q-03-08: O1 — Considerar la potencia calibrada del canal, el estado de ocupación y el ciclo de trabajo, con los campos de límite cuando corresponda.
- Q-03-09: O1 — Se adoptan como requisito una fuente trazable y una referencia independiente, ambas con incertidumbre expandida de nivel ≤ 0,5 dB (k = 2). Se prevé obtener acceso a ellas para calibración y verificación; su disponibilidad efectiva aún debe confirmarse y su costo queda fuera de los 3.200 USD del nodo.
- T-01: approval to continue with the implementation; it does not mean that the qualification tests ran or passed, nor that the instruments are confirmed.

## What travels open
- Travels open to the build stage: DFR-01 (declared minimum received power, bounds -130 to -5 dBm), DFR-02 (verification interval and expiry margin, 345,600 to 3,456,000 s and 3,600 to 604,800 s) and DFR-03 (silent hours, 0.1 to 720 h), all with their windows open; open points with a named qualification test: OP-02, OP-03, OP-04, OP-05, OP-06, OP-07, OP-08, OP-09, OP-12, OP-13; final budget rows unverified or tight: RB-08, RB-10, RB-13, RB-14, RB-19, RB-31, RB-34, RB-37, RB-39, RB-43, RB-47, RB-48, RB-49, RB-51 (each with its hardware-qualification test, no result claimed); defer:build themes: programming language, web framework and charting library, line format of unit logs, layout of the local command-line program.
- To confirm (from the person's approval, theme T-01): the effective availability of the traceable source and of the independent reference of 0.5 dB (k = 2), whose cost is outside the 3,200 USD of REQ-53; the approval does not mean that the qualification tests were run or passed.
