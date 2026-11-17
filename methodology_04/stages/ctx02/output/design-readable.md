# Diseño de Ctx 02, legible (derivado del baseline congelado)

> Este documento **no es una fuente nueva**: se generó leyendo `architecture-baseline.json` (sha256 `c01bcc54…`). Si difiere del JSON, manda el JSON. Para cada bloque dice qué se decidió, por qué, qué requisitos cubre y qué queda para Ctx 03.

## Visión general
Un nodo: **antena → HackRF One → Raspberry Pi 5**. En la placa corre la cadena: adquisición → estimación espectral → potencia calibrada → decisión de ocupación con indicadores de validez → comparación con la asignación de estaciones → registros (informe en disco + historial en memoria) → alertas → vista web. Entradas laterales: hora por red, referencia de asignaciones, configuración del sitio, referencias externas de calibración. Orden de implementación calculado: CMP-01 → CMP-03 → CMP-04 → CMP-17 → CMP-05 → CMP-06 → CMP-18 → CMP-07 → CMP-19 → CMP-08 → CMP-09 → CMP-10 → CMP-11 → CMP-12 → CMP-14 → CMP-13 → CMP-15 → CMP-16

---
## 1. Antena y ruta RF
Qué entra entre el aire y el receptor. El diseño mínimo es solo una antena conectada directamente al SDR; ningún elemento adicional (interruptor, protección contra sobretensión, filtro, LNA, atenuador) está respaldado por un requisito, así que se descartaron a beyond-MVP.

### Decisiones
**DEC-03 (rf-element) — Is antenna needed in the RF path?**
- Decisión: **needed**
- Razón: REQ-02 requires evaluating every FM channel from received RF; without an antenna there is no signal. One antenna: no REQ asks for direction or geolocation (OUT-04), so an array fails E3.
- Alternativas:
- *needed-array* — antenna array. Descartada: E3 fail: array used for direction finding or geolocation.
- *not-needed* — no antenna. Descartada: E1 fail: antennas = 0 < 1.
- Procedencia: derivado. Sensibilidad: Not sensitive: the not-needed alternative fails E1 and the array fails E3.

**DEC-04 (rf-element) — Is switch needed in the RF path?**
- Decisión: **not-needed**
- Razón: No REQ needs an in-node injection path: STK-04 says verification is done 'on the bench or in place' and REQ-53 excludes calibration references from the cost, so references are external. A switch would add a part and a loss in the RF path.
- Alternativas:
- *needed* — switch present. Descartada: E1 fail: REQ citing a switch = 0.
- Procedencia: derivado. Sensibilidad: Would not change if O1 were ignored: E1 already fails 'needed'. beyond-MVP: built-in calibration switch.

**DEC-05 (rf-element) — Is RF protection needed in the RF path?**
- Decisión: **not-needed**
- Razón: No REQ or LIM cannot be met without it: REQ-48 (availability >= 95 % over 30 days) and REQ-64 (outdoor) do not require a surge element, and SRC-02-01 states no surge or ESD tolerance of the input, so a need cannot be shown. Surge protection goes to beyond-MVP with the trigger 'long or exposed outdoor antenna cable'.
- Alternativas:
- *needed* — RF protection present. Descartada: E1 fail: REQ citing a protection element = 0; surge tolerance of the SDR input not stated (SRC-02-01).
- Procedencia: derivado. Sensibilidad: If the availability argument were weighed as a need the result would flip to needed; the person may re-add it at V1 (AJUSTAR). Not a REQ-backed element.

**DEC-06 (rf-element) — Is filter needed in the RF path?**
- Decisión: **not-needed**
- Razón: ENV-06 states overload by strong FM transmitters, which a band filter on 88-108 MHz does not remove; out-of-band overload is not stated anywhere. Clipping is detected and flagged by REQ-24 instead of prevented. beyond-MVP: band-pass filter if field overload out of band appears.
- Alternativas:
- *needed* — filter present. Descartada: E1 fail: REQ citing a filter = 0.
- Procedencia: propuesto. Sensibilidad: Ignoring O1 does not change the result because 'needed' fails E1.

**DEC-07 (rf-element) — Is low-noise amplifier needed in the RF path?**
- Decisión: **not-needed**
- Razón: The SDR already has an LNA stage up to 40 dB (LIM-06) and an RF amplifier of 14 dB (LIM-07); strong signals (ENV-06) make more gain a risk for the 8-bit converter (LIM-04). No REQ asks for more gain.
- Alternativas:
- *needed* — low-noise amplifier present. Descartada: E1 fail: REQ citing an external LNA = 0.
- Procedencia: derivado. Sensibilidad: Not sensitive: 'needed' fails E1.

**DEC-08 (rf-element) — Is attenuator needed in the RF path?**
- Decisión: **not-needed**
- Razón: The SDR has adjustable gain stages with upper edges 40 dB and 14 dB (LIM-06, LIM-07, REQ-23) but how far they go down is not stated in SRC-02-01, and clipping is flagged (REQ-24); no REQ requires external attenuation. Whether site signals exceed what internal settings can handle is unknown; listed as propuesto, with a fixed external attenuator in beyond-MVP.
- Alternativas:
- *needed* — attenuator present. Descartada: E1 fail: REQ citing an attenuator = 0; no need shown.
- Procedencia: propuesto. Sensibilidad: If ENV-06 strong signals were read as a firm requirement the result would flip to needed; the person may overrule at V1.

### Componentes
**CMP-01 Antenna** (acquired-spec) — receive FM broadcast signals.
  - Características: covers 88 MHz to 108 MHz; suited to outdoor and indoor use, dust and rain tolerant, operates up to 40 degC; single antenna, no array; connector mates with the SDR antenna port (from the SDR snapshot)
  - Conexión: feeds the SDR antenna port directly
  - Pendiente para Ctx 03: Antenna type, gain, polarization and mounting are fixed at implementation and recorded with the reference plane (REQ-09, REQ-18).

### Requisitos que cubre
- **REQ-02**: The system shall evaluate, in every full-band scan, every channel of the FM Technical Plan, from channel 1 at 88.1 MHz to channel 199 at 107.9 MHz, spaced 100 kHz apart.
- **REQ-04**: When the signal-to-noise ratio of an occupied channel is at least 0 dB, the system shall report the channel as occupied with a detection probability of at least 95%.
- **REQ-64**: The node shall operate both indoors and outdoors.
- **REQ-65**: The node shall be enclosed so that dust and rain do not enter it.
- **REQ-66**: The node shall operate at ambient temperatures up to 40 degC.
- **REQ-17**: The system shall apply to every power measurement an amplitude correction established against a reference source whose level is traceable to a national or international standard.
- **REQ-53**: The cost of one complete monitoring node shall not exceed 3200 dollars, not counting calibration references or licences.
- **REQ-58**: The measurement configuration shall be the configuration used to establish the active calibration.
- **REQ-48**: The system shall be available for at least 95% of a continuous 30-day run.
- ENV-06 (condición de entorno de Ctx 00)
- **REQ-24**: If any retained raw sample of a capture is at converter full scale, then the system shall flag the affected records as clipped and shall not release their power values.
- **LIM-06** (límite): receiver LNA gain, upper edge <= 40 dB
- **LIM-07** (límite): receiver RF amplifier gain <= 14 dB
- **REQ-22**: The system shall not use automatic gain control.
- **LIM-04** (límite): receiver converter resolution <= 8 count

---
## 2. Receptor SDR y placa de cómputo
El receptor es obligatorio (HackRF One). La placa se eligió por ti: Raspberry Pi 5 sobre la recomendación Shuttle SPCEL03. Su temperatura máxima de operación no consta en ningún documento leído.

### Decisiones
**DEC-13 (sdr-reference) — Which SDR reference?**
- Decisión: **HackRF One**
- Razón: HackRF One is mandatory (REQ-54, ENV-08) and passes E1 (1 MHz to 6 GHz covers 88.1-107.9 MHz: SRC-02-01). Any other SDR fails E2 and is not compared; no ordinal criterion distinguishes a single option. Discarded: other SDRs (fail E2, REQ-54).
- Procedencia: declarado. Sensibilidad: No ordinal criteria; result fixed by REQ-54.

**DEC-14 (board-reference) — Which compute-board reference?**
- Decisión: **A**
- Qué es: HackRF One + Raspberry Pi 5 (8 GB) + RF path of 02.3
- Alternativas:
- *B* — HackRF One + Shuttle Edge PC SPCEL03 barebone (RAM and extended-temperature SSD added) + RF path of 02.3. Descartada: queda por detrás en la comparación ordinal.
- *C* — HackRF One + AAEON UP Squared 7100 Edge (N97, 8 GB, 64 GB eMMC) + RF path of 02.3. Descartada: E4 unverified: upper limit 60 degC >= 40 degC only 'with 0.5m/s airflow'.
- Procedencia: declarado. Sensibilidad: If E4 were ignored the result would flip to A (cheapest, O4 level 3) or C; E4 is eliminatory by REQ-66 and is the debatable one because option A could not be verified, not shown to fail. The person chose A knowing that E4 (upper ambient limit >= 40 degC) is unverified for the Raspberry Pi 5.

### Componentes
**CMP-05 SDR receiver** (acquired-ref) — receive RF and deliver 8-bit I/Q samples to the host.
  - Características: tuning 1 MHz to 6 GHz; sample rate 2 Msps to 20 Msps, 8-bit I/Q; High Speed USB, USB bus power, SMA female 50 ohm; maximum input power -5 dBm
  - Conexión: antenna port fed by CMP-01; USB to the host board
  - Referencia: HackRF One (SRC-02-01)
  - Pendiente para Ctx 03: Gains, sample rate and source parameters are fixed in Ctx 03.

**CMP-06 Compute board** (acquired-ref) — host: acquisition, DSP, stores, alerting, web view.
  - Características: 2 x USB 3.0 at 5 Gbps and 2 x USB 2.0; Gigabit Ethernet; microSD slot; PCIe 2.0 x1 for storage via adapter; 5 V / 5 A DC via USB-C; operating temperature upper limit not stated in SRC-02-02; REQ-66 requires 40 degC
  - Conexión: USB to CMP-05; 5 V / 5 A from CMP-03; housed in CMP-04
  - Referencia: Raspberry Pi 5 8 GB (chosen by the person, option A) (SRC-02-02)
  - Pendiente para Ctx 03: RAM size, storage medium, cooling, operating system and runtime are chosen in Ctx 03; the upper operating temperature must be verified against REQ-66 (40 degC ambient) before implementation, because no document read states it.

### Requisitos que cubre
- **REQ-54**: The monitoring node shall use the HackRF One as its receiver.
- **REQ-02**: The system shall evaluate, in every full-band scan, every channel of the FM Technical Plan, from channel 1 at 88.1 MHz to channel 199 at 107.9 MHz, spaced 100 kHz apart.
- **LIM-01** (límite): receiver tuning range, lower edge >= 1 MHz
- **LIM-02** (límite): receiver tuning range, upper edge <= 6000 MHz
- **LIM-03** (límite): receiver supported sample rate <= 20 Msps
- **LIM-04** (límite): receiver converter resolution <= 8 count
- **REQ-57**: The system shall sustain acquisition at the deployed sample rate without receive overflow and without dropped frames.
- **REQ-66**: The node shall operate at ambient temperatures up to 40 degC.
- **LIM-10** (límite): ambient temperature at the site <= 40 degC
- **REQ-53**: The cost of one complete monitoring node shall not exceed 3200 dollars, not counting calibration references or licences.
- **REQ-62**: The system shall save to disk a screening report of the screening service that contains the results of the screening, the date and time records, the execution time and the location information, for the user to review.
- **REQ-63**: The node shall operate connected to the electrical mains supply at 120 V.
- **REQ-72**: The node shall operate connected to the electrical mains supply at 60 Hz.

---
## 3. Alimentación, gabinete, hora y referencia de frecuencia
Soporte físico y temporal del nodo.

### Decisiones
**DEC-09 (support-hardware) — Is an external frequency reference needed for the channel mapping error?**
- Decisión: **stock**
- Razón: stock crystal meets REQ-50 by derivation; external reference goes to beyond-MVP
- Alternativas:
- *external* — external TCXO/GPSDO reference. Descartada: E1 unverified: external reference tolerance not read from any datasheet.
- Procedencia: derivado. Sensibilidad: Not sensitive to ordinal criteria: stock passes E1. Caveat: LIM-05 is the tolerance of the stock crystal, not its drift over temperature up to 40 degC; REQ-56 requires the state and correction to be recorded, which Ctx 03 specifies.

**DEC-10 (support-hardware) — Is a mains power supply needed, and what is its input?**
- Decisión: **needed**
- Razón: REQ-63 (120 V) and REQ-72 (60 Hz) state that the node operates on mains; the host and SDR need DC; a mains-to-DC supply is the only purchasable element that links them. No alternative (battery, PoE, solar) satisfies the stated mains input and AS-01 states continuous mains supply is guaranteed. Discarded: battery/UPS (AS-01 puts outages out of scope).
- Procedencia: derivado. Sensibilidad: No ordinal criteria.

**DEC-11 (support-hardware) — Is an enclosure needed and what exposure severity applies (closes DFR-05)?**
- Decisión: **needed**
- Razón: REQ-65 states the node is enclosed so that dust and rain do not enter; REQ-64 indoor and outdoor; an enclosure is the only way. Discarded: open mounting (fails REQ-65). Test severity for DFR-05 is proposed as IP65 (dust-tight, protected against water jets, IEC 60529 designation, not yet snapshotted); no REQ gives a level, so the value is propuesto and the person approves it at V2. Thermal check (internal temperature against the board's rated upper limit at 40 degC ambient) is left to Ctx 03; closure criterion in CMP-04.
- Procedencia: propuesto. Sensibilidad: Rating is the debatable part: a lower rating would also meet REQ-65 literally; the person decides.

**DEC-12 (support-hardware) — Which time source gives UTC without GPS (depends on Q-02-01)?**
- Decisión: **net**
- Razón: REQ-28 needs UTC timestamps with no GPS (REQ-71). Chosen by the person: network time (Q-02-01, feedback.md line 5), so the node keeps its clock adjusted from a network time source. No fallback clock is designed: a fallback on the board's real-time clock needs a backup battery, which no REQ requires, so it is beyond-MVP.
- Alternativas:
- *rtc* — host real-time clock only. Descartada: E2 unverified: RTC with external battery not required by any REQ.
- *gps* — GPS PPS or GPSDO. Descartada: E1 fail: GPS = 1 > 0.
- Procedencia: declarado. Sensibilidad: The answer to Q-02-01 changes which of net or rtc is chosen; gps is excluded regardless.

### Componentes
**CMP-03 Power supply** (acquired-spec) — convert 120 V, 60 Hz mains to the DC needed by host and SDR.
  - Características: input 120 V; input frequency 60 Hz; output 5 V DC at 5 A, USB-C Power Delivery capable
  - Conexión: feeds host board; SDR is powered through its link to the host
  - Pendiente para Ctx 03: valores ya fijados desde la hoja de datos

**CMP-04 Enclosure** (acquired-spec) — keep dust and rain out of the node, indoors and outdoors, up to 40 degC.
  - Características: dust and rain do not enter; suitable for indoor and outdoor placement; internal temperature stays inside the board's rated range at 40 degC ambient; exposure severity IP65 (propuesto, closes DFR-05)
  - Conexión: houses host, SDR and power supply
  - Pendiente para Ctx 03: Enclosure size, thermal solution and cable entries are chosen at implementation and checked against the board's rated range; the Raspberry Pi 5 upper operating temperature is not stated, so the check needs a source (see CMP-06).

**CMP-18 Time service** (software) — keep the node clock adjusted from a network time source and stamp each scan in UTC.
  - Características: keep the node clock adjusted from a network time source and stamp each scan in UTC
  - Conexión: stamps CMP-12 records; uses the board network interface
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

### Requisitos que cubre
- **REQ-50**: By default, the system shall map spectral content to channel frequency with an error of at most 5 kHz at 100 MHz.
- **REQ-56**: The system shall record, per device, the state of its frequency reference and any correction needed to preserve the mapping of spectrum to channel frequency.
- **LIM-05** (límite): relative frequency tolerance of the stock reference crystal <= 20 dimensionless
- **REQ-75**: The system shall let the user adjust the limit of the channel-mapping error, up to a maximum of 20 kHz.
- **REQ-63**: The node shall operate connected to the electrical mains supply at 120 V.
- **REQ-72**: The node shall operate connected to the electrical mains supply at 60 Hz.
- **REQ-64**: The node shall operate both indoors and outdoors.
- **REQ-65**: The node shall be enclosed so that dust and rain do not enter it.
- **REQ-66**: The node shall operate at ambient temperatures up to 40 degC.
- **LIM-10** (límite): ambient temperature at the site <= 40 degC
- **REQ-28**: The system shall timestamp each full-band scan in UTC with a resolution of at most 1 ms.
- **REQ-71**: The node shall not include a GPS receiver.

---
## 4. Barrido y adquisición
Cómo se recorre la banda y cómo se tratan las pérdidas de muestras. Un solo captura no cubre 20,056 MHz con 20 Msps, por eso el barrido es por pasos.

### Decisiones
**DEC-18 (sweep-strategy) — What type of channel-visiting strategy covers the band?**
- Decisión: **W2**
- Qué es: stepped captures of contiguous spans, each processed by the estimator
- Alternativas:
- *W1* — single wideband capture of the whole band. Descartada: E1 fail: span needed = (107.9 MHz + 128 kHz) - (88.1 MHz - 128 kHz) = 20.056 MHz > 20 Msps.
- *W3* — continuous firmware-driven sweep. Descartada: E1 unverified: firmware sweep not described in SRC-02-01; E3 unverified: firmware sweep on the Raspberry Pi 5 not described.
- Procedencia: derivado. Sensibilidad: W1 fails E1 by derivation; W3 unverified. Only W2 passes without an unverified cell on E1.

**DEC-20 (error-handling) — What is the strategy for failures at each boundary?**
- Decisión: **flag-withhold-supervise**
- Razón: Failures are made visible and never hidden: at acquisition a receive overflow, dropped frame or full-scale sample flags the affected records, withholds their power values and releases their occupancy as Uncertain (REQ-24, REQ-25, REQ-26); at calibration, a correction that cannot be demonstrated flags and withholds (REQ-21) and raises the alert of REQ-38; a health record per scan feeds the offline alert (REQ-27, REQ-37); a supervisor restarts a stopped process so that availability reaches REQ-48. Discarded: silent retry or interpolation of lost data (contradicts REQ-25 and REQ-14).
- Procedencia: derivado. Sensibilidad: No ordinal criteria.

### Componentes
**CMP-07 Acquisition service** (software) — stream I/Q from the SDR in stepped captures, detect and count lost frames, overflow and full-scale samples, record gain settings.
  - Características: stream I/Q from the SDR in stepped captures, detect and count lost frames, overflow and full-scale samples, record gain settings
  - Conexión: reads CMP-05 over USB; feeds CMP-08
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

**CMP-19 Supervisor** (software) — restart a stopped process and publish liveness so that a missing health record can be seen.
  - Características: restart a stopped process and publish liveness so that a missing health record can be seen
  - Conexión: watches CMP-07 (the acquisition process); which other processes it restarts is a Ctx 03 detail
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

### Requisitos que cubre
- **REQ-01**: The system shall complete a full-band scan of all channels of the FM Technical Plan with a scan period of at most 10 s.
- **REQ-02**: The system shall evaluate, in every full-band scan, every channel of the FM Technical Plan, from channel 1 at 88.1 MHz to channel 199 at 107.9 MHz, spaced 100 kHz apart.
- **LIM-03** (límite): receiver supported sample rate <= 20 Msps
- **LIM-08** (límite): necessary bandwidth of a stereophonic FM emission <= 256 kHz
- **REQ-69**: The system shall integrate the received power of each channel over a bandwidth of 256 kHz.
- **REQ-21**: If the active amplitude correction can no longer be demonstrated, then the system shall flag the affected records and shall not release their power values.
- **REQ-24**: If any retained raw sample of a capture is at converter full scale, then the system shall flag the affected records as clipped and shall not release their power values.
- **REQ-25**: If a receive overflow or a dropped frame occurs during a full-band scan, then the system shall flag the records of that scan, shall not release their power values and shall release their occupancy states as Uncertain.
- **REQ-26**: The system shall detect and count the frames of the acquisition stream that are lost.
- **REQ-27**: The system shall emit a health record for every full-band scan that includes the receive-overflow count, the dropped-frame count and the number of records published.
- **REQ-37**: If no health record is received for three scan periods, then the system shall raise a sensor-offline alert.
- **REQ-38**: If the calibration cannot be demonstrated in any capture of a scan, or the verification interval expires within a declared margin, then the system shall raise a calibration-not-demonstrated alert.
- **REQ-48**: The system shall be available for at least 95% of a continuous 30-day run.
- **REQ-22**: The system shall not use automatic gain control.
- **REQ-23**: The system shall record the individual gain settings and the amplifier state with each acquisition.
- **REQ-57**: The system shall sustain acquisition at the deployed sample rate without receive overflow and without dropped frames.

---
## 5. Estimación espectral
Cómo se pasa de muestras I/Q a potencia por canal.

### Decisiones
**DEC-15 (spectral-estimator) — Which family of spectral estimator gives calibrated channel power?**
- Decisión: **S1**
- Qué es: averaged FFT power spectrum (periodogram family), channel power by integrating over each channel bandwidth
- Alternativas:
- *S2* — per-channel digital filter bank with power detectors. Descartada: E1 unverified: 199 channels x filter; no power spectrum for REQ-42 without an extra block; E3 unverified: compute load not shown.
- *S3* — narrowband single-channel tuning, one measurement per channel. Descartada: E1 unverified: 199 channels (REQ-02) retuned within a 10 s scan period (REQ-01); retune and settle time not stated; E3 unverified: retuning 199 channels on the Raspberry Pi 5 + HackRF not described.
- Procedencia: propuesto. Sensibilidad: S3 is unverified on E1 and S2 is unverified on E1 where S1 passes; ignoring the ordinal criteria changes nothing.

### Componentes
**CMP-08 Spectral estimation and channel power** (software) — turn I/Q into a power spectrum and integrated channel power, map spectrum to channel frequency.
  - Características: turn I/Q into a power spectrum and integrated channel power, map spectrum to channel frequency
  - Conexión: consumes CMP-07; produces uncalibrated channel power and the current spectrum
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

### Requisitos que cubre
- **REQ-09**: The system shall record, for each channel in each full-band scan, a calibrated received channel power in dBm at the receiver reference plane.
- **REQ-69**: The system shall integrate the received power of each channel over a bandwidth of 256 kHz.
- **REQ-42**: The system shall provide a web view of the current power spectrum with channel markers.
- **REQ-50**: By default, the system shall map spectral content to channel frequency with an error of at most 5 kHz at 100 MHz.
- **REQ-01**: The system shall complete a full-band scan of all channels of the FM Technical Plan with a scan period of at most 10 s.
- **LIM-08** (límite): necessary bandwidth of a stereophonic FM emission <= 256 kHz
- **REQ-02**: The system shall evaluate, in every full-band scan, every channel of the FM Technical Plan, from channel 1 at 88.1 MHz to channel 199 at 107.9 MHz, spaced 100 kHz apart.
- **REQ-56**: The system shall record, per device, the state of its frequency reference and any correction needed to preserve the mapping of spectrum to channel frequency.

---
## 6. Calibración
Cómo se garantiza que los dBm son trazables.

### Decisiones
**DEC-17 (calibration) — Does a calibration exist, what does it calibrate and when does it run?**
- Decisión: **on-site-calibration**
- Razón: REQ-17 requires an amplitude correction established against a reference source traceable to a national or international standard, REQ-20 a different independent instrument to verify, REQ-19 periodic verification, REQ-21 withholding power when it cannot be demonstrated. A calibration therefore exists: it calibrates received channel power at the receiver reference plane (REQ-09) with the deployed measurement configuration (REQ-58); it runs at commissioning, at every interval of REQ-19 (value DFR-02, Ctx 03), and after any configuration change (REQ-58). Discarded: no calibration (fails REQ-17); calibration by manufacturer data only (not traceable per REQ-17).
- Procedencia: derivado. Sensibilidad: No ordinal criteria.

### Componentes
**CMP-09 Calibration manager** (software) — hold the amplitude correction, its record, validity and verification state; apply the correction; withhold power values when not demonstrated.
  - Características: hold the amplitude correction, its record, validity and verification state; apply the correction; withhold power values when not demonstrated
  - Conexión: consumes CMP-08 output; keeps calibration records as files (DEC-21)
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

### Requisitos que cubre
- **REQ-09**: The system shall record, for each channel in each full-band scan, a calibrated received channel power in dBm at the receiver reference plane.
- **REQ-10**: The system shall report calibrated channel power with an absolute error of at most 3 dB after calibration.
- **REQ-17**: The system shall apply to every power measurement an amplitude correction established against a reference source whose level is traceable to a national or international standard.
- **REQ-18**: The system shall retain, for every calibration, its record identifier, the applicable hardware and firmware configuration, the reference plane, the reference source and its validity state.
- **REQ-19**: The system shall support a periodic verification of the amplitude correction at intervals not exceeding a declared interval.
- **REQ-20**: The reference used to verify the absolute power accuracy shall be an instrument different from, and with traceability independent of, the reference used to establish the amplitude correction.
- **REQ-21**: If the active amplitude correction can no longer be demonstrated, then the system shall flag the affected records and shall not release their power values.
- **REQ-38**: If the calibration cannot be demonstrated in any capture of a scan, or the verification interval expires within a declared margin, then the system shall raise a calibration-not-demonstrated alert.
- **REQ-58**: The measurement configuration shall be the configuration used to establish the active calibration.

---
## 7. Decisión de ocupación y registros
De la potencia calibrada a Ocupado / Libre / Incierto y al registro que viaja por el sistema.

### Decisiones
**DEC-16 (detector) — Which family of detector produces Occupied, Free or Uncertain?**
- Decisión: **D1**
- Qué es: energy detector against a verified noise-floor reference, with an Uncertain band
- Alternativas:
- *D2* — cyclostationary detection. Descartada: E3 unverified: higher compute load, not shown.
- *D3* — FM-specific detection by demodulation (pilot or RDS). Descartada: E2 fail: demodulation of audio-bearing signal.
- Procedencia: propuesto. Sensibilidad: D3 fails E2 and D2 is below D1 on O1 and O2; ignoring O1 and O2 would leave D1 and D2 tied. D2 stays in beyond-MVP as the upgrade path of SOL-11.

**DEC-19 (inter-block-representation) — What representation passes between blocks?**
- Decisión: **channel-scan-record**
- Razón: Downstream of the estimator the chain passes one record per channel per scan: calibrated power (dBm at the reference plane), its uncertainty and basis, validity states and flags (clipping, overflow, dropped frame, calibration state), gain state and calibration identifier, occupancy state with its inputs, and the comparison with the station-assignment reference; plus one health record per scan and the spectrum of the current scan for REQ-42. Raw I/Q stays inside the acquisition and estimation blocks. Discarded: passing raw samples across every block (adds load and no REQ needs raw data downstream).
- Procedencia: derivado. Sensibilidad: No ordinal criteria.

### Componentes
**CMP-10 Occupancy detector** (software) — release Occupied, Free or Uncertain per channel per scan with validity flags, duty cycle and Uncertain fraction.
  - Características: release Occupied, Free or Uncertain per channel per scan with validity flags, duty cycle and Uncertain fraction
  - Conexión: consumes calibrated power from CMP-09 and flags from CMP-07
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

**CMP-11 Assignment comparator** (software) — compare each released occupancy state with the site station-assignment reference.
  - Características: compare each released occupancy state with the site station-assignment reference
  - Conexión: consumes CMP-10 and the reference from CMP-17; feeds CMP-12
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

**CMP-12 Record builder** (software) — build the channel-scan record and the health record per scan with value, uncertainty, limit or its absence, comparison and provenance fields.
  - Características: build the channel-scan record and the health record per scan with value, uncertainty, limit or its absence, comparison and provenance fields
  - Conexión: consumes CMP-09 (calibration data), CMP-10 (released states), CMP-11 (comparison) and the UTC stamp of CMP-18; feeds CMP-13, CMP-14, CMP-15
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

### Requisitos que cubre
- **REQ-03**: The system shall release, for each channel in each full-band scan, an occupancy state of Occupied, Free or Uncertain.
- **REQ-04**: When the signal-to-noise ratio of an occupied channel is at least 0 dB, the system shall report the channel as occupied with a detection probability of at least 95%.
- **REQ-05**: The system shall report a vacant channel as occupied with a false-alarm probability of at most 5%.
- **REQ-06**: The system shall release a channel as Free only when a signal at the required received power would lie at least 10 dB above the verified noise level and above the active detection threshold.
- **REQ-07**: If a channel cannot be released as Free, or its occupancy validity is not valid, then the system shall release its state as Uncertain.
- **REQ-08**: The system shall report, for each channel over a declared reporting interval, the duty cycle together with the fraction of Uncertain scans.
- **REQ-12**: The system shall deliver each required output with its value, its uncertainty, the limit that applies or the recorded absence of one, and the comparison with that limit.
- **REQ-27**: The system shall emit a health record for every full-band scan that includes the receive-overflow count, the dropped-frame count and the number of records published.
- **REQ-29**: The system shall retain with each calibrated power value in the saved screening report, in addition to the content of REQ-62, the gain state used and the identifier of the applicable calibration record, so that provenance can be reconstructed from the report.
- **REQ-30**: The system shall retain in the saved screening report, in addition to the content of REQ-62, the inputs of each released occupancy state, so that every released Free state in the report can be re-checked.
- **REQ-45**: The system shall draw only released outputs in the power and occupancy views and, for a retained power value that is not released, shall show the validity states and flags of the channel instead.
- **REQ-59**: The system shall show in the saved screening report, in addition to the content of REQ-62, for every channel released as Free, that no detection occurred, that the occupancy validity was valid, that the release margin was at least 10 dB, and that the detection threshold did not exceed the declared minimum received power.
- **REQ-14**: The system shall not convert an indeterminate, not-configured or assessment-unavailable comparison state into a within-limit or outside-limit state by averaging, rounding, a small interval or a default.
- **REQ-15**: The system shall compare, in each scan, the released occupancy state of each channel with the station-assignment reference of the site and record the result as consistent, unassigned-occupied, assigned-free or indeterminate.
- **REQ-16**: The system shall accept a site-specific station-assignment reference and shall use it for the occupancy comparison.
- **REQ-13**: If no limit applies to the received channel power, then the system shall record the absence of the limit and shall not present the comparison as within the limit.

---
## 8. Almacenamiento y configuración
Qué va a disco y qué vive solo en memoria (respuesta tuya a Q-02-02).

### Decisiones
**DEC-21 (storage) — What is stored, at what level and where?**
- Decisión: **ST2**
- Qué es: volatile in-memory history; screening report and calibration records as files on disk; node configuration as declarative data files
- Alternativas:
- *ST1* — time-series database on disk for all records. Descartada: E2 fail: real-time monitoring records saved to disk > 0.
- *ST3* — in-memory time-series database. Descartada: E3 unverified: memory for 24 h history on the board RAM not shown.
- Procedencia: propuesto. Sensibilidad: ST1 fails E2 regardless of ordinals; between ST2 and ST3 ignoring O1 would favour ST3 on O2, so O1 (fewest parts) is the debatable criterion.

### Componentes
**CMP-13 History store (volatile)** (software) — keep recent records in memory for the views and the drift alert; never written to disk.
  - Características: keep recent records in memory for the views and the drift alert; never written to disk
  - Conexión: fed by CMP-12; read by CMP-15 and CMP-16
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

**CMP-14 Report writer** (software) — save the screening report to disk as results are produced, with date and time, execution time and location.
  - Características: save the screening report to disk as results are produced, with date and time, execution time and location
  - Conexión: fed by CMP-12; read by CMP-16 for download
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

**CMP-17 Site configuration** (software) — hold node configuration as data: location, station-assignment reference, run time, mapping-error limit, alert settings; lets another node be configured without code changes.
  - Características: hold node configuration as data: location, station-assignment reference, run time, mapping-error limit, alert settings; lets another node be configured without code changes
  - Conexión: read by CMP-07, CMP-11, CMP-14, CMP-15
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

### Requisitos que cubre
- **REQ-31**: The system shall not save the real-time monitoring records to disk.
- **REQ-62**: The system shall save to disk a screening report of the screening service that contains the results of the screening, the date and time records, the execution time and the location information, for the user to review.
- **REQ-73**: While a screening run is in progress, the system shall save its results to disk as they are produced, so that a record of what was done remains if the node stops.
- **REQ-18**: The system shall retain, for every calibration, its record identifier, the applicable hardware and firmware configuration, the reference plane, the reference source and its validity state.
- **REQ-52**: The software of the system shall allow another node to be added and configured without rewriting code.
- **REQ-16**: The system shall accept a site-specific station-assignment reference and shall use it for the occupancy comparison.
- **REQ-70**: The system shall let the user enter the location information of the node: country, city, and place name or address.
- **REQ-43**: The system shall provide a web view of the power and duty cycle of selected stations over the last 24 h.
- **REQ-39**: If the median noise floor shifts by more than 6 dB over 24 h, then the system shall raise a noise-floor-drift alert.
- **REQ-41**: The system shall provide a web view of channel power by frequency and time.
- **REQ-74**: The system shall let the user configure the time during which the records are taken, with a minimum of 10 minutes.
- **REQ-75**: The system shall let the user adjust the limit of the channel-mapping error, up to a maximum of 20 kHz.

---
## 9. Alertas y web
Qué se muestra y cómo se avisa.

### Decisiones
**DEC-22 (reporting) — What is reported, to whom, and through what?**
- Decisión: **RP2**
- Qué es: lightweight web service on the node: views from the in-memory history, alert presentation, report download, rule-based alert engine, no login
- Alternativas:
- *RP1* — stock dashboard product fed by an on-disk time-series database. Descartada: E2 fail: needs on-disk records (DEC-21 ST1 fails REQ-31).
- Procedencia: propuesto. Sensibilidad: RP1 is eliminated by DEC-21 regardless of ordinals.

### Componentes
**CMP-15 Alert engine** (software) — raise channel-silent, unexpected-occupancy, sensor-offline, calibration-not-demonstrated and noise-floor-drift alerts by rules over the records.
  - Características: raise channel-silent, unexpected-occupancy, sensor-offline, calibration-not-demonstrated and noise-floor-drift alerts by rules over the records
  - Conexión: reads CMP-12 and CMP-13; feeds CMP-16 web service
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

**CMP-16 Web service** (software) — serve the four web views, present alerts, offer report download, with no access restriction.
  - Características: serve the four web views, present alerts, offer report download, with no access restriction
  - Conexión: reads CMP-13, CMP-14, CMP-15
  - Pendiente para Ctx 03: Parameters, schema and tests are specified in Ctx 03.

### Requisitos que cubre
- **REQ-41**: The system shall provide a web view of channel power by frequency and time.
- **REQ-42**: The system shall provide a web view of the current power spectrum with channel markers.
- **REQ-43**: The system shall provide a web view of the power and duty cycle of selected stations over the last 24 h.
- **REQ-44**: The system shall provide a web view of node status that shows online status, last scan age, noise-floor drift, receive-overflow count and dropped-frame count.
- **REQ-46**: The system shall present the raised alerts to personnel in the web view.
- **REQ-62**: The system shall save to disk a screening report of the screening service that contains the results of the screening, the date and time records, the execution time and the location information, for the user to review.
- **REQ-67**: The system shall give every user access to the web view and to the saved screening reports and shall not restrict that access by role or by any other means.
- **REQ-34**: If the occupancy comparison of a station that was previously above 90% duty cycle is assigned-free for a declared number of on-air hours, then the system shall raise a channel-silent alert.
- **REQ-36**: If a monitored FM channel is occupied and not assigned in the station-assignment reference, then the system shall raise an unexpected-occupancy alert.
- **REQ-37**: If no health record is received for three scan periods, then the system shall raise a sensor-offline alert.
- **REQ-38**: If the calibration cannot be demonstrated in any capture of a scan, or the verification interval expires within a declared margin, then the system shall raise a calibration-not-demonstrated alert.
- **REQ-39**: If the median noise floor shifts by more than 6 dB over 24 h, then the system shall raise a noise-floor-drift alert.
- **REQ-35**: The system shall not count Uncertain observations toward the silence of a channel.
- **REQ-40**: While no limit is configured for the received channel power, the system shall not raise an alert from that power.
- **REQ-45**: The system shall draw only released outputs in the power and occupancy views and, for a retained power value that is not released, shall show the validity states and flags of the channel instead.

---
## 10. Reproducibilidad en otro sitio
Cierra DFR-04; la regla de acuerdo fue aprobada por ti.

### Decisiones
**DEC-23 (calibration) — How is reproducibility at another site shown (closes DFR-04)?**
- Decisión: **two-site-comparison**
- Razón: REQ-51 requires the measurement, the screening and the evidence reports to be reproducible at another site; ASM-07 (confirmed by the person in Ctx 00 round 3) says it is judged by comparing the results of the repeat at another site with the first site quantity by quantity. Procedure type: repeat the same configuration, built from the same characteristic cards, at another site with its own calibration and independent reference. Agreement rule (propuesto, for the person to approve at V2): (1) calibrated power: the two sites' values for a channel agree if their difference is within the combination of their reported uncertainties (REQ-11); (2) occupancy: each site independently meets REQ-04 (>= 95 % detection at SNR >= 0 dB) and REQ-05 (<= 5 % false alarm); (3) reports: both carry all fields of REQ-12. Steps, sample sizes and the choice of coverage factor go to Ctx 03. Discarded: agreement by identical numbers (ignores the stated uncertainty).
- Procedencia: propuesto. Sensibilidad: The agreement rule is the debatable part; it is shown for approval at V2.

### Requisitos que cubre
- **REQ-51**: The measurement, the screening and the evidence reports shall be reproducible when repeated at another site.
- **REQ-10**: The system shall report calibrated channel power with an absolute error of at most 3 dB after calibration.
- **REQ-04**: When the signal-to-noise ratio of an occupied channel is at least 0 dB, the system shall report the channel as occupied with a detection probability of at least 95%.
- **REQ-05**: The system shall report a vacant channel as occupied with a false-alarm probability of at most 5%.
- **REQ-11**: The system shall report with each power value its uncertainty as a half-width in dB, together with the basis of that uncertainty.

---
## Pendiente para Ctx 03 y riesgos
- DFR que viajan intactos: DFR-01, DFR-02, DFR-03
- Sin verificar: Raspberry Pi 5 upper operating temperature vs REQ-66 (DEC-14 E4); compute load of the board for estimator, detector and web service (DEC-15, 16, 21, 22 E3); HackRF Hi-Speed USB link rate vs 40 MB/s at the deployed sample rate; sealed IP65 enclosure heating
- Componentes con rango `TBD-Ctx03`: CMP-01, CMP-04, CMP-05, CMP-06, CMP-07, CMP-08, CMP-09, CMP-10, CMP-11, CMP-12, CMP-13, CMP-14, CMP-15, CMP-16, CMP-17, CMP-18, CMP-19
- Elementos en beyond-MVP: built-in calibration switch / injection port; band-pass filter 88-108 MHz; external low-noise amplifier; fixed external attenuator; external TCXO/GPSDO frequency reference; antenna array; cyclostationary detection and RDS station identification; battery or UPS; board with a documented wider operating temperature range; RF surge/ESD protection element at the antenna port; real-time-clock fallback with backup battery; stock dashboard product with on-disk time-series database; firmware-driven continuous sweep
