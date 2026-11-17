# SPEC-13 — Assignment comparator: occupancy against the station-assignment reference
Kind: algorithm · Class: detector · Status: done
Depends on: SPEC-06 (the station-assignment reference is a configuration input); SPEC-12 (consumes the released occupancy states) · Ctx 02 refs: DEC-19, CMP-11

## 1. What this module must satisfy
- REQ-15 (funcional): "The system shall compare, in each scan, the released occupancy state of each channel with the station-assignment reference of the site and record the result as consistent, unassigned-occupied, assigned-free or indeterminate." —   
  - AC-15: metric "share of channel-scan records carrying an occupancy comparison result"; >= 100 %; method inspection; condition "site with a station-assignment reference loaded"
- REQ-16 (funcional): "The system shall accept a site-specific station-assignment reference and shall use it for the occupancy comparison." —   
  - AC-16: metric "a station-assignment reference of the site is loaded and used by the comparison"; >= 1 count; method demonstration; condition "site configuration with at least one loaded reference"
- CMP-11 "Assignment comparator" (software, Ctx 02): compare each released occupancy state with the site station-assignment reference; characteristics: compare each released occupancy state with the site station-assignment reference; closure criterion: "Parameters, schema and tests are specified in Ctx 03."

## 2. Inputs, outputs and boundaries
- Inputs: SCH-13 `occupancy_scan` of SPEC-12; the station-assignment reference SCH-03 and its state in SCH-04 (SPEC-06, `reference_state`, `reference_id`).
- Outputs: SCH-17 `assignment_comparison_scan` (199 channels per scan, each with the occupancy entry, the assigned flag, the station name and the comparison result) to the record builder CMP-12 (SPEC-14).
- What this module does not do: it does not decide occupancy (SPEC-12) or raise the unexpected-occupancy and channel-silent alerts (SPEC-17 reads the comparison from the records); it does not convert Uncertain into an assignment verdict; it does not edit or validate the reference file (SPEC-06 does); it does not identify stations by demodulation or RDS (beyond-MVP of Ctx 02, SOL-11).

## 3. Method
The comparison is a decision rule over two inputs per channel k: the reference R_k (assigned when the file holds an entry for channel k, unassigned when it holds none; a missing or invalid file gives no R_k) and the released occupancy state S_k from SPEC-12.

Decision table (REQ-15), applied to every channel at every scan:
| Reference | Occupancy state | Comparison result |
|---|---|---|
| valid, assigned | Occupied | consistent |
| valid, unassigned | Free | consistent |
| valid, unassigned | Occupied | unassigned-occupied |
| valid, assigned | Free | assigned-free |
| valid | Uncertain | indeterminate |
| missing or invalid | any | indeterminate |
The result is one of PAR-141 = 4 values (the four values of REQ-15). Uncertain is never turned into a verdict: an indeterminate comparison stays indeterminate, which keeps the rule of REQ-14 (no conversion of an indeterminate or unavailable state by a default).

Use of the reference (REQ-16, AC-16). The reference loaded by SPEC-06 is the only source of R_k; its identifier is copied into every scan result and `reference_used` shows that it was used. Time allocation PAR-140 = 0.01 s per scan (RB-24); memory 0.1 MB (RB-25).

Edges: reference missing or invalid at a scan (ERR-34: all indeterminate, no alert from the comparison); occupancy result missing (ERR-35); a reload of the reference replaces the table at the next scan boundary, never inside a scan.

### Items of this module
- **PRC-10 compare_with_reference** (software) — compare the released occupancy state of each channel with the station-assignment reference and record the result. Trigger: each scan, when SCH-13 of the scan is available. Duration: 0.01 s. Acceptance: none: a pure computation; checked by the vector tests of the test spec. Outputs: SCH-17. Failure exits: ERR-34, ERR-35. Reproducibility: n/a: not site-dependent (the reference is site data).
  1. check that SCH-13 holds 199 channels and that the reference_state of SCH-04 is valid; if SCH-13 is invalid set every comparison to indeterminate (ERR-35); if the reference is missing or invalid set every comparison to indeterminate with assigned null (ERR-34) [pars: PAR-20] — expected: valid inputs or all indeterminate
  2. for each channel look up the entry of the reference: assigned true with the station name when an entry exists, otherwise assigned false [pars: PAR-20] — expected: assigned flag and station
  3. if the occupancy state is Uncertain the comparison is indeterminate; otherwise apply the table: assigned and Occupied -> consistent; unassigned and Free -> consistent; unassigned and Occupied -> unassigned-occupied; assigned and Free -> assigned-free [pars: PAR-141] — expected: one of four values
  4. copy the occupancy entry of SCH-13 into each channel and publish SCH-17 with the reference id and reference_used [pars: ] — expected: SCH-17 published
- **SCH-17 assignment_comparison_scan** v1.0 (CMP-11 to CMP-12); format: JSON object per scan, UTF-8, header plus an array of 199 channel entries ordered by channel; it carries the whole content of SCH-13 for each channel so the record builder needs one input per channel; compat: Minor: add an optional field. Major: change the meaning of a comparison value or the mapping table.; limits: 199 entries, about 90 KB per scan; 1 per scan period; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | scan_id | int64 | count | as SCH-05 | true | scan counter |
  | scan_start_utc_us | int64 | us | as SCH-01 | true | scan stamp |
  | reference_state | enum | none | valid | missing | invalid | true | state of the station-assignment reference from SCH-04 |
  | reference_id | string | none | 0 to 64 bytes | true | identifier of the reference used; recorded in every report (REQ-16, AC-16) |
  | reference_used | bool | none | true when reference_state is valid | true | the reference was used for this scan |
  | channels[].channel | int | none | 1 to 199 | true | channel |
  | channels[].occupancy | object | mixed | the entry of SCH-13 of the channel (state, reason, validity, power, excess, noise, threshold, declared minimum, margin, flags) | true | released occupancy state with its inputs |
  | channels[].assigned | bool | none | true, false, null when the reference is not valid | true | the channel has an entry in the reference |
  | channels[].station | string | none | 0 to 256 bytes, empty when unassigned or not valid | true | station name of the entry |
  | channels[].comparison | enum | none | consistent | unassigned-occupied | assigned-free | indeterminate | true | result of the comparison (REQ-15) |

## 4. Parameters
| PAR | Name | Value | Unit | Range | Provenance | Critical | Rationale and sensitivity |
|---|---|---|---|---|---|---|---|
| PAR-140 | comparison_time_allocation | 0.01 | s | 0.001 to 0.1 s | propuesto | false | Time given to the comparison of 199 channels with the reference: table lookups and a four-way decision per channel, a few thousand operations. Sensitivity: Above 0.1 s it would take notable time from the 1.47 s left in the scan period. (serves REQ-01, REQ-15; hw_check RB-24) |
| PAR-141 | comparison_result_count | 4 | count | 4 to 4 count | declarado | true | The comparison result takes one of four values: consistent, unassigned-occupied, assigned-free, indeterminate. Sensitivity: A fifth value would break REQ-15. (serves REQ-15; hw_check n/a: a count of values) |

## 5. Hardware and resource fit
| RB | Resource | Demand (operation written out) | Capacity (HW, SRC) | Margin | Verdict |
|---|---|---|---|---|---|
| RB-24 | time (final) | comparator time allocation PAR-140 = 0.01 s | 1.4665 s (scan period 6 s less captures 1.8335 s, estimator 2.5 s and detector 0.2 s) | 99.3 % | fits |
| RB-25 | memory (final) | reference table 199 entries x 300 B + one scan of results 199 x 200 B = 0.1 MB | 8000 MB (8 GB option of HW-02 (SRC-03-01)) | 99.99 % | fits |

## 6. Behaviour on errors
| ERR | Code | Condition | Response | Retries and limits | Final state |
|---|---|---|---|---|---|
| ERR-34 | E-CMP-001 | the station-assignment reference is missing or invalid when a scan is compared | every channel is released with comparison indeterminate, assigned null, reference_used false; no alert of SPEC-17 is raised from the comparison | retries none; limit: until a valid reference is loaded (E-CFG-003) | comparison-indeterminate |
| ERR-35 | E-CMP-002 | the occupancy result of a scan is missing or does not hold 199 channels | every channel is released with comparison indeterminate | retries none; limit: per scan | comparison-indeterminate |

## 7. Verification hooks
- AC-15 (every channel-scan record carries an occupancy comparison result, inspection), AC-16 (a reference is loaded and used by the comparison, demonstration): defined in the test spec (SPEC-24).
- Vector tests (unit level): the six rows of the table with one channel each; a missing reference gives 199 indeterminate; an Uncertain state with an assigned channel gives indeterminate.
- hardware-qualification: none for this module (its load is inside the compute qualification of RB-03).

## 8. Worked check
- Table coverage: 3 reference cases x 3 states = 9 combinations, each with exactly one result: assigned gives consistent (Occupied), assigned-free (Free), indeterminate (Uncertain); unassigned gives unassigned-occupied (Occupied), consistent (Free), indeterminate (Uncertain); no valid reference gives indeterminate for all three. That is 4 definite results and 5 indeterminate cases.
- Time: 0.01 s of 1.4665 s (RB-24): margin 99.3 %.
- Memory: 199 x 300 B + 199 x 200 B = 99,500 B = 0.1 MB (RB-25).

## 9. Decisions, provisional values and questions
- No parameter here trades anything the person owns; PAR-140 is `propuesto`, PAR-141 is `declarado`.
- The age of the reference is not judged (no requirement); the reference date is copied to the report by SPEC-14 for the reviewer.

## 10. Digest (read by dependants)
- Published parameters: PAR-141 comparison_result_count 4 (consistent, unassigned-occupied, assigned-free, indeterminate); PAR-140 comparison time 0.01 s.
- Published schemas: SCH-17 assignment_comparison_scan v1.0.
- Constraints the dependants must respect: each channel-scan carries exactly one of the four comparison values; Uncertain occupancy and a missing or invalid reference always give indeterminate; unassigned-occupied is the input of the unexpected-occupancy alert and assigned-free (with Free states only, never Uncertain) the input of the channel-silent alert; SCH-17 contains the full occupancy entry so SPEC-14 builds the record from it; reference_id and reference_used go into every report.
