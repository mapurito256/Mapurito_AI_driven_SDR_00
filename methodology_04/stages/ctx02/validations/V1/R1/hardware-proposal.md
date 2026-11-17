# V1 — Hardware proposal — presentation R1
_The agent proposes; the person decides. A gate PASS means no defect was found._

## 1. Open questions (all states; those with gate V1 block approval)
- **Q-02-01** [decision, G-INTERFACE, gate V1, **BLOCKING**] The node has no GPS (REQ-71) and must stamp each scan in UTC with 1 ms resolution (REQ-28). Is a network path to an NTP time source available at every installation, or must the node keep time without network (battery-backed clock, no external sync)? — state **open**
- Q-02-02 [decision, G-CONFLICT, gate V2, not blocking V1] REQ-31 forbids saving real-time monitoring records to disk, while REQ-41, REQ-43 and REQ-39 need history (up to 24 h). May the history live only in volatile memory (lost on restart) with only the screening report persisted (REQ-62, REQ-73), or is a bounded on-disk rolling store an accepted reading of REQ-31? — state open (will block V2)

## 2. Hardware options (3)
- **Option A**: SDR HackRF One (SRC-02-01) + board Raspberry Pi 5 8 GB (SRC-02-02) + RF path: antenna, power supply, enclosure (no other element)
- **Option B**: HackRF One + Shuttle Edge PC SPCEL03 barebone, RAM and extended-temperature SSD to add (SRC-02-03) + same RF path
- **Option C**: HackRF One + AAEON UP Squared 7100 Edge, N97, 8 GB, 64 GB eMMC (SRC-02-04, secondary source) + same RF path
- SDR (DEC-13) is dominance: HackRF One is mandatory (REQ-54, ENV-08); any other SDR fails E2.
- Criteria file: `substages/02.4-criteria.md` sha256 `337ebffbd3c9bde024b7cfe718fef7c3b60ed38ae2e565e3c47ea53b7f97f7f0` (written before any alternative was searched).
- Eliminatory matrix (details and quotes in `substages/02.4.md` and DEC-14):

| | A Pi 5 | B SPCEL03 | C UP Squared |
|---|---|---|---|
| E1 tuning covers 88.1-107.9 MHz | pass | pass | pass |
| E2 HackRF One | pass | pass | pass |
| E3 board USB port >= 40 MB/s (20e6 x 2 x 1 B) | pass 625 MB/s (5 Gbps) | pass 1250 MB/s (10 Gbps, SRC-02-06) | pass 1250 MB/s |
| E4 upper ambient limit >= 40 degC | **unverified** (no number in any document read) | pass 60 degC (RAM and SSD must be -40..+85 degC above 40 degC) | **unverified** (60 degC only with 0.5 m/s airflow; secondary source) |
| E5 wired network | pass | pass | pass |
| E6 persistent storage | pass microSD | pass M.2 SSD slot | pass eMMC |
| E7 SDR + board < 3200 USD (necessary check) | pass 429.95 | pass 789.90 (lower bound) | pass 701.95 |
| E8 DC input, no GPS | pass 5 V/5 A | pass 12-24 V (table row says 12-20 V) | pass 12 V/5 A |

- Ordinal comparison (1 worst, 3 best; no weights, no sums; level boundaries are agent-defined, `propuesto`):

| | A | B | C |
|---|---|---|---|
| O1 USB headroom | 3 | 3 | 3 |
| O2 temperature margin | no level (E4 unverified) | 3 | no level |
| O3 catalogue / fewest parts | 1 | 1 | 3 |
| O4 board cost | 3 (80 USD) | 1 (439.95 USD) | 2 (352 USD) |
| O5 RTC (information only) | 2 | no level (not stated) | 3 |

- Robustness: if E4 were ignored, A (cheapest) or C would win. E4 comes from REQ-66.
- Independent recheck of the eliminatory cells disagreed with me on E3 (it read the HackRF's own Hi-Speed link as the real limit, with no sourced rate); I kept the criterion as written (board port) and recorded that reading as warning W1. Details in `substages/02.4.md`.
- **Agent recommendation (propuesto): Option B**, the only one whose every eliminatory cell is `pass` with a citation. A is cheaper, but its operating temperature is not stated anywhere I could read; you may choose A or C.

## 3. Flow and RF path
- Topology (DEC-01): one host with one SDR (T1). Rejected: always-present intermediate RF chain (adds parts no REQ requires), several nodes (OUT-09).
- Flow (DEC-02): antenna → SDR → host [acquisition → spectral estimation → calibrated channel power → occupancy decision with validity flags → comparison with station-assignment reference → screening-report store (disk) + history store (see Q-02-02) → alerting → web view]. Side inputs: time source, station-assignment reference, site configuration, external calibration references.
- RF elements: antenna **needed** (DEC-03, one antenna, array rejected by OUT-04); switch not needed (DEC-04); **RF protection not needed** (DEC-05); filter not needed (DEC-06); LNA not needed (DEC-07); attenuator not needed (DEC-08); frequency reference: stock crystal, 20 ppm x 100 MHz = 2 kHz <= 5 kHz (DEC-09); power supply needed (DEC-10); enclosure needed (DEC-11); time source pending Q-02-01 (DEC-12).
- Characteristic cards: CMP-01 antenna, CMP-03 power supply, CMP-04 enclosure. References: CMP-05 HackRF One, CMP-06 board (proposed: B).

## 4. What the agent decided
- Proposed (not declared): DEC-06, DEC-08, DEC-11 (IP65, closes DFR-05), DEC-12, DEC-14; CMP-04, CMP-06; ordinal level boundaries of 02.4.
- Forced closures: none.
- beyond-MVP: built-in calibration switch; RF surge protection at the antenna port; band-pass filter; external LNA; fixed attenuator; external TCXO/GPSDO; antenna array; cyclostationary detection and RDS; battery or UPS; wider-temperature industrial board.
- Judgement calls you may overturn with AJUSTAR: RF protection as beyond-MVP (outdoor cable surges are a real risk, but no REQ requires it and SRC-02-01 states no surge tolerance); attenuator not needed (lower reach of the SDR gain is not stated in SRC-02-01).

## 5. Gate result (V1)
| ID | Verdict | Evidence |
|---|---|---|
| G02-1 | PASS | baseline sha256 f9a753c6… equals `state.approved.baseline_sha256` and `state.json.inputs`; status `frozen`; Ctx 00 section 8 has no open question |
| G02-2 | PASS | hashes of `02.2/02.3/02.4-criteria.md` equal `state.json`; each criteria file is older than its comparison file |
| G02-3 | **FAIL** | second independent recheck (fresh context) found cell defects: DEC-03 array E3 text contradicting its verdict, DEC-08 needed/E1 resting on an unverified claim, DEC-09 external E1 not numeric, DEC-14 criteria list missing E1/E2, DEC-12 rtc E2 not tied to a board RTC, DEC-01 T2 count, non-schema ordinal verdict. I corrected these in `items.json` after that recheck; the corrections were **not rechecked** |
| G02-4 | **FAIL** | same recheck: CMP-05 chain position still named the withdrawn RF protection. Corrected after the recheck, not rechecked. The first recheck had also asked to move RF protection to beyond-MVP, which I did |
| G02-5 | PASS | figures show their operation (2 kHz, 40, 625, 1250 MB/s, 789.90 USD); propuesto items labelled; ranges `TBD-Ctx03` |
| G02-6 | **FAIL** | Q-02-01 (gate V1) is open |

Computed verdict: **FAIL on G02-3, G02-4, G02-6**.
Warnings: W1 the HackRF Hi-Speed USB link rate was not retrieved from a source (E3 compares board port rate with the 40 MB/s payload); W2 E4 is not applied to the enclosure: B inside a sealed IP65 enclosure may heat above 60 degC, left to Ctx 03 (CMP-04 closure criterion); W3 E8's GPS leg rests on absence in the datasheets, not a quote; W4 retail prices are undated and exclude tax and shipping (SRC-02-05); W5 IP65 and its meaning are the agent's choice and not snapshotted; W6 figures 60 degC, 54 dB and 40 degC appear in text but not in `figures`; W7 DEC-07 does not show that REQ-04 sensitivity holds without an external LNA; W8 DEC-14 is `propuesto` as a whole.

## 6. Pending decision
Computed verdict: FAIL on G02-3, G02-4, G02-6. `APROBAR` is not accepted until Q-02-01 is answered and the gates are clear; you can still answer and send `AJUSTAR`.
Presentation R1 accepts: answers, themes and decision. Fill `validations/V1/R1/feedback.md` with APROBAR, AJUSTAR or DETENER.
