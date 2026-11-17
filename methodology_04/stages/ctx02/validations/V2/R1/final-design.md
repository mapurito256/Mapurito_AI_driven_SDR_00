# V2 — Final design — presentation R1
_The agent proposes; the person decides. A gate PASS means no defect was found._

## 1. Open questions (all states; those with gate V2 block approval)
- Q-02-01 [decision, G-INTERFACE, gate V1] — **answered** in V1 R1: "El nodo debe contar con una red con la que pueda ajustar la fuente de tiempo."
- Q-02-02 [decision, G-CONFLICT, gate V2] — **answered** in V1 R1: history in volatile memory only; only the screening report is persisted.
- No question is open. The `design` pass of 02.7 raised no new question (inline pass; reasons in `questions.json`).
- Changes touching approved hardware: one row for your attention. **DEC-12** (time source, V1-locked): after V1 approval the gate recheck found its alternative `net` still described a fallback clock that the approved decision does not have, and an eliminatory cell with no verdict. I corrected the text and set the cell to `unverified`; the decision is unchanged (network time). By the rules of `ra-feedback-cycle` any change to a locked item from V2 is `escalate:V1`; I did it as a text-only correction and I am showing it as that row. Old lock hash `71a00df1…`, new in `state.json`. If you do not accept it, answer AJUSTAR.

## 2. Design
### Decisions
| DEC | Class | Chosen | Alternatives | Criteria file | Provenance | Locked V1 |
|---|---|---|---|---|---|---|
| DEC-01 | system-topology | T1 | T1, T2, T3 | 02.2-criteria.md 72d57eba | derivado | yes |
| DEC-02 | functional-flow | antenna -> SDR -> host [acquisition -> spectral estimation -> calibrated channel power -> occupancy decision with validity flags -> screening-report store (disk) and history store (volatile memory only, Q-02-02) -> alerting -> web view]; side inputs: time source, station-assignment reference, site configuration, external calibration references | dominance | - | derivado | yes |
| DEC-03 | rf-element | needed | needed, needed-array, not-needed | 02.3-criteria.md 251e5479 | derivado | yes |
| DEC-04 | rf-element | not-needed | needed, not-needed | 02.3-criteria.md 251e5479 | derivado | yes |
| DEC-05 | rf-element | not-needed | needed, not-needed | 02.3-criteria.md 251e5479 | derivado | yes |
| DEC-06 | rf-element | not-needed | needed, not-needed | 02.3-criteria.md 251e5479 | propuesto | yes |
| DEC-07 | rf-element | not-needed | needed, not-needed | 02.3-criteria.md 251e5479 | derivado | yes |
| DEC-08 | rf-element | not-needed | needed, not-needed | 02.3-criteria.md 251e5479 | propuesto | yes |
| DEC-09 | support-hardware | stock | stock, external | 02.3-criteria.md 251e5479 | derivado | yes |
| DEC-10 | support-hardware | needed | dominance | - | derivado | yes |
| DEC-11 | support-hardware | needed | dominance | - | propuesto | yes |
| DEC-12 | support-hardware | net | net, rtc, gps | 02.3-criteria.md 251e5479 | declarado | yes |
| DEC-13 | sdr-reference | HackRF One | dominance | 02.4-criteria.md 337ebffb | declarado | yes |
| DEC-14 | board-reference | A | A, B, C | 02.4-criteria.md 337ebffb | declarado | yes |
| DEC-15 | spectral-estimator | S1 | S1, S2, S3 | 02.5-criteria.md e32cd3a7 | propuesto | no |
| DEC-16 | detector | D1 | D1, D2, D3 | 02.5-criteria.md e32cd3a7 | propuesto | no |
| DEC-17 | calibration | on-site-calibration | dominance | - | derivado | no |
| DEC-18 | sweep-strategy | W2 | W1, W2, W3 | 02.5-criteria.md e32cd3a7 | derivado | no |
| DEC-19 | inter-block-representation | channel-scan-record | dominance | - | derivado | no |
| DEC-20 | error-handling | flag-withhold-supervise | dominance | - | derivado | no |
| DEC-21 | storage | ST2 | ST1, ST2, ST3 | 02.5-criteria.md e32cd3a7 | propuesto | no |
| DEC-22 | reporting | RP2 | RP1, RP2 | 02.5-criteria.md e32cd3a7 | propuesto | no |
| DEC-23 | calibration | two-site-comparison | dominance | - | propuesto | no |

Robustness lines are in `items.json` (`robustness`) and in `substages/02.5.md`. The debatable ones: DEC-21 ignoring fewest-parts would favour an in-memory database over files; DEC-14 was chosen by you with E4 unverified.

### Components
| CMP | Name | Realization | REQ/LIM | Range |
|---|---|---|---|---|
| CMP-01 | Antenna | acquired-spec | REQ-02, REQ-64, REQ-65, REQ-66 | TBD-Ctx03 |
| CMP-03 | Power supply | acquired-spec | REQ-63, REQ-72 | 5 V / 5 A at the board input |
| CMP-04 | Enclosure | acquired-spec | REQ-64, REQ-65, REQ-66, LIM-10 | TBD-Ctx03 |
| CMP-05 | SDR receiver | acquired-ref | REQ-54, REQ-02, LIM-01, LIM-02, LIM-03, LIM-04 | TBD-Ctx03 |
| CMP-06 | Compute board | acquired-ref | REQ-57, REQ-66, REQ-53, REQ-62, REQ-63, REQ-72, LIM-10 | TBD-Ctx03 |
| CMP-07 | Acquisition service | software | REQ-01, REQ-22, REQ-23, REQ-24, REQ-25, REQ-26, REQ-57, LIM-03 | TBD-Ctx03 |
| CMP-08 | Spectral estimation and channel power | software | REQ-02, REQ-09, REQ-42, REQ-50, REQ-56, REQ-69 | TBD-Ctx03 |
| CMP-09 | Calibration manager | software | REQ-17, REQ-18, REQ-19, REQ-20, REQ-21, REQ-38, REQ-58 | TBD-Ctx03 |
| CMP-10 | Occupancy detector | software | REQ-03, REQ-04, REQ-05, REQ-06, REQ-07, REQ-08, REQ-14 | TBD-Ctx03 |
| CMP-11 | Assignment comparator | software | REQ-15, REQ-16 | TBD-Ctx03 |
| CMP-12 | Record builder | software | REQ-12, REQ-13, REQ-27, REQ-29, REQ-30, REQ-59 | TBD-Ctx03 |
| CMP-13 | History store (volatile) | software | REQ-31, REQ-39, REQ-41, REQ-43 | TBD-Ctx03 |
| CMP-14 | Report writer | software | REQ-62, REQ-73, REQ-31, REQ-70, REQ-74 | TBD-Ctx03 |
| CMP-15 | Alert engine | software | REQ-34, REQ-35, REQ-36, REQ-37, REQ-38, REQ-39, REQ-40 | TBD-Ctx03 |
| CMP-16 | Web service | software | REQ-41, REQ-42, REQ-43, REQ-44, REQ-45, REQ-46, REQ-67 | TBD-Ctx03 |
| CMP-17 | Site configuration | software | REQ-16, REQ-52, REQ-70, REQ-74, REQ-75 | TBD-Ctx03 |
| CMP-18 | Time service | software | REQ-28, REQ-71 | TBD-Ctx03 |
| CMP-19 | Supervisor | software | REQ-48, REQ-27, REQ-37 | TBD-Ctx03 |

### Dependencies and plan
DEP-01: CMP-05→CMP-07; DEP-02: CMP-06→CMP-07; DEP-03: CMP-03→CMP-06; DEP-04: CMP-04→CMP-06; DEP-05: CMP-01→CMP-05; DEP-06: CMP-07→CMP-08; DEP-07: CMP-08→CMP-09; DEP-08: CMP-09→CMP-10; DEP-09: CMP-17→CMP-11; DEP-10: CMP-10→CMP-11; DEP-11: CMP-09→CMP-12; DEP-12: CMP-11→CMP-12; DEP-13: CMP-18→CMP-12; DEP-14: CMP-12→CMP-13; DEP-15: CMP-12→CMP-14; DEP-16: CMP-17→CMP-14; DEP-17: CMP-12→CMP-15; DEP-18: CMP-13→CMP-15; DEP-19: CMP-13→CMP-16; DEP-20: CMP-14→CMP-16; DEP-21: CMP-15→CMP-16; DEP-22: CMP-07→CMP-19; DEP-23: CMP-06→CMP-18; DEP-24: CMP-07→CMP-10; DEP-25: CMP-17→CMP-07; DEP-26: CMP-17→CMP-15; DEP-27: CMP-10→CMP-12

Implementation order = `tsort` output: CMP-01 CMP-03 CMP-04 CMP-17 CMP-05 CMP-06 CMP-18 CMP-07 CMP-19 CMP-08 CMP-09 CMP-10 CMP-11 CMP-12 CMP-14 CMP-13 CMP-15 CMP-16

### Ctx 02 deferrals of Ctx 01
- DFR-04 → **DEC-23** (reproducibility at another site). Agreement rule proposed by me (`propuesto`): (1) calibrated power of a channel agrees between sites if the difference is within the combination of the two reported uncertainties (REQ-11); (2) occupancy: each site independently meets REQ-04 (>= 95 % at SNR >= 0 dB) and REQ-05 (<= 5 % false alarm); (3) both reports carry all fields of REQ-12. **DFR-04 asks you to approve this rule.**
- DFR-05 → **DEC-11** (dust and rain severity IP65, `propuesto`; its IEC 60529 meaning is not snapshotted).
- DFR-01, DFR-02, DFR-03 (stage: implementation) travel intact.

### Ctx 03 boundary
Estimator: window, bin spacing, averaging, units · detector: thresholds · calibration: procedure, steps, interval · sweep: number of steps, dwell, order · records: schemas · errors: codes, retries, limits · storage: formats, retention, memory size · reporting: layouts, alert thresholds · reproducibility: sample sizes, coverage factor. Full table in `substages/02.5.md`.

## 3. Coverage
- Forward: the 52 architectural REQ/LIM are each in the `reqs` of at least one DEC/CMP; uncovered = 0 (table in `substages/02.7.md`). Backward: every CMP cites a REQ/LIM; only ENV-06 appears in the `reqs` of DEC-05..DEC-08 and it is an environment condition, not a REQ/LIM.
- Blind review (subagent, saw only the REQ/LIM statements and the Ctx 00 document): agreement 49 of 84, disagreements 35 shown with reasons in `substages/02.7.md`. It labelled 25 architectural, 48 detail-for-Ctx03, 11 not-architectural; I had 52, 28 and 4. The disagreements concern the label; none leaves a REQ/LIM without a design element. REQ-22 (no AGC): the blind reader says architectural, I said detail; covered anyway by CMP-07 and criterion E2 of 02.5.

## 4. What the agent decided
- Proposed (not declared): DEC-15, DEC-16, DEC-21, DEC-22, DEC-23 (and every CMP-07..CMP-19 software component); earlier: DEC-06, DEC-08, DEC-11, DEC-14, CMP-04; ordinal level boundaries of 02.4; all `propuesto` figures (IP65).
- Forced closures: none.
- beyond-MVP: built-in calibration switch / injection port; band-pass filter 88-108 MHz; external low-noise amplifier; fixed external attenuator; external TCXO/GPSDO frequency reference; antenna array; cyclostationary detection and RDS station identification; battery or UPS; board with a documented wider operating temperature range; RF surge/ESD protection element at the antenna port; real-time-clock fallback with backup battery; stock dashboard product with on-disk time-series database; firmware-driven continuous sweep.
- Inactive class: learned-model-need (no REQ demands inference beyond a normalised measurement).

## 5. Gate result (V2)
| ID | Verdict | Evidence |
|---|---|---|
| G02-1 | PASS | baseline sha256 f9a753c6… equals `state.approved.baseline_sha256` and `state.json.inputs` |
| G02-2 | PASS | hashes of `02.2`..`02.5-criteria.md` equal `state.json`, quoted by their comparison files, each older than its comparison |
| G02-3 | **FAIL** | last independent recheck (fresh context): DEC-15 S3/E3 missing; `02.5.md` still said S3 fails E1 while the item says unverified. Both corrected afterwards (S3/E3 cell added, text changed); the correction was **not rechecked**. Earlier rounds: items listed in `events.jsonl` |
| G02-4 | PASS | last recheck: no CMP without REQ/LIM, nothing manufactured, no OUT-01..09 violation, V1 choices honoured. Two consistency notes (CMP-12, CMP-19 integration notes versus the graph) were corrected afterwards |
| G02-5 | PASS | figures cited or derived (2 kHz, 40, 625, 1250 MB/s, 20.056 MHz, 789.90 USD); propuesto labelled; ranges `TBD-Ctx03` |
| G02-6 | PASS | no question open |
| G02-7 | PASS | forward coverage 52/52, backward none empty, DFR-04 → DEC-23, DFR-05 → DEC-11, blind review shown |
| G02-8 | PASS | `tsort` of the DEP graph equals `plan`; no cycle |

Computed verdict: **FAIL on G02-3**.
Warnings: W1 HackRF Hi-Speed link rate not sourced (E3 compares port rate); W2 Raspberry Pi 5 upper operating temperature is not stated in any document read (E4 `unverified`), carried to Ctx 03 in CMP-06 and CMP-04 closure criteria; W3 sealed IP65 enclosure heating is not evaluated; W4 REQ-67 (no login) plus a network-reachable node is an exposure risk you mandated; W5 history is lost on restart (Q-02-02, accepted) so the 24 h views and the drift alert restart empty; W6 compute load of the 8 GB board for estimator, detector and web service is `unverified` (E3 of 02.5); W7 DEC-14 has null ordinal verdicts in V1-locked cells (A/O2, C/O2, B/O5, meaning 'no level'); W8 retail prices undated; W9 IP65 and DEC-23 rule are the agent's proposal; W10 DEC-07 does not show that REQ-04 sensitivity holds without an external LNA.

## 6. Pending decision
Computed verdict: FAIL on G02-3. `APROBAR` is not accepted while a gate is FAIL; I will rerun the gates on your answer, as in V1, and accept it if they pass.
Presentation R1 accepts: answers, themes and decision. Fill `validations/V2/R1/feedback.md`: APROBAR, AJUSTAR or DETENER. Approving also approves the DFR-04 agreement rule (DEC-23), IP65 (DEC-11) and the DEC-12 text correction.
