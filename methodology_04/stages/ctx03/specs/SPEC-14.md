# SPEC-14 — Channel-scan record, health record and screening-evidence labelling
Kind: interface · Class: inter-block-representation · Status: done
Depends on: SPEC-07 (UTC stamp field); SPEC-08 (gain state, loss counts, flags); SPEC-09 (channel power, frequency-mapping fields); SPEC-10 (uncertainty, calibration record id, validity); SPEC-12 (released state and its inputs); SPEC-13 (comparison result field) · Ctx 02 refs: DEC-19, CMP-12

## 1. What this module must satisfy
- REQ-11 (funcional): "The system shall report with each power value its uncertainty as a half-width in dB, together with the basis of that uncertainty." —   
  - AC-11: metric "share of power values reported with a half-width uncertainty in dB and its basis"; >= 100 %; method inspection; condition "saved screening reports"
- REQ-12 (funcional): "The system shall deliver each required output with its value, its uncertainty, the limit that applies or the recorded absence of one, and the comparison with that limit." —   
  - AC-12: metric "share of outputs delivered with value, uncertainty, limit or recorded absence, and comparison"; >= 100 %; method inspection; condition "saved screening reports"
- REQ-13 (funcional): "If no limit applies to the received channel power, then the system shall record the absence of the limit and shall not present the comparison as within the limit." —   
  - AC-13: metric "share of records without a limit that present the comparison as within the limit"; <= 0 %; method inspection; condition "saved screening reports while no limit is configured"
- REQ-14 (funcional): "The system shall not convert an indeterminate, not-configured or assessment-unavailable comparison state into a within-limit or outside-limit state by averaging, rounding, a small interval or a default." —   
  - AC-14: metric "number of comparison states converted from indeterminate, not configured or unavailable to within or outside the limit"; <= 0 count; method inspection; condition "saved screening reports over the validation set and field run"
- REQ-23 (funcional): "The system shall record the individual gain settings and the amplifier state with each acquisition." —   
  - AC-23: metric "share of acquisitions whose record holds the gain settings and the amplifier state"; >= 100 %; method inspection; condition "saved screening reports"
- REQ-27 (funcional): "The system shall emit a health record for every full-band scan that includes the receive-overflow count, the dropped-frame count and the number of records published." —   
  - AC-27: metric "share of full-band scans with a health record holding the three counts"; >= 100 %; method inspection; condition "saved screening reports over the field run"
- REQ-29 (funcional): "The system shall retain with each calibrated power value in the saved screening report, in addition to the content of REQ-62, the gain state used and the identifier of the applicable calibration record, so that provenance can be reconstructed from the report." —   
  - AC-29: metric "share of calibrated power records that name the gain state and the calibration record"; >= 100 %; method inspection; condition "saved screening reports; calibration record resolvable from persistent data"
- REQ-30 (funcional): "The system shall retain in the saved screening report, in addition to the content of REQ-62, the inputs of each released occupancy state, so that every released Free state in the report can be re-checked." —   
  - AC-30: metric "share of released Free states that can be re-checked from the stored inputs"; >= 100 %; method inspection; condition "saved screening reports of the validation set and of the field run"
- REQ-32 (funcional): "The system shall identify every record, report and dashboard as screening evidence and not as a compliance determination." —   
  - AC-32: metric "share of records, reports and dashboards identified as screening evidence"; >= 100 %; method inspection; condition "dashboard panels and exported reports"
- REQ-33 (restriction): "The system shall not independently establish formal regulatory compliance or non-compliance in any alert, record or report." —   
  - AC-33: metric "number of alerts, records or reports stating compliance or non-compliance"; <= 0 count; method inspection; condition "all alert texts and report templates"
- REQ-59 (funcional): "The system shall show in the saved screening report, in addition to the content of REQ-62, for every channel released as Free, that no detection occurred, that the occupancy validity was valid, that the release margin was at least 10 dB, and that the detection threshold did not exceed the declared minimum received power." — >= 10 dB
  - AC-59: metric "share of Free records showing the release conditions"; >= 100 %; method inspection; condition "saved screening reports of the validation set and of the 72 h field run"
- CMP-12 "Record builder" (software, Ctx 02): build the channel-scan record and the health record per scan with value, uncertainty, limit or its absence, comparison and provenance fields; characteristics: build the channel-scan record and the health record per scan with value, uncertainty, limit or its absence, comparison and provenance fields; closure criterion: "Parameters, schema and tests are specified in Ctx 03."

## 2. Inputs, outputs and boundaries
- Inputs (all of one scan, joined by scan_id): SCH-01 (time), SCH-04 (configuration status), SCH-05 and SCH-06 (acquisitions and counters), SCH-07 (channel power and mapping), SCH-11 and SCH-12 (calibrated power, uncertainty, withheld reasons), SCH-13 (occupancy with inputs), SCH-17 (comparison with the station reference, carrying the occupancy entry).
- Outputs: SCH-18 `scan_header` (once per scan), SCH-19 `channel_record` (199 per scan) to the history store CMP-13 (SPEC-16) and to the report writer CMP-14 (SPEC-15); SCH-20 `health_record` (one per scan) to the alert engine CMP-15 (SPEC-17) and the stores.
- What this module does not do: it does not store anything (SPEC-15 and SPEC-16 serialize and keep the records); it does not decide states or values (it copies and compares); it does not raise alerts; it does not make a regulatory finding (REQ-33).

## 3. Method
Family (Ctx 02 DEC-19): a record per channel per scan plus a health record per scan.

Structure. The content that is constant within a scan goes into the scan header (SCH-18): node, scan and UTC stamp with resolution and sync state, the three acquisitions with gain settings, amplifier state and flags (REQ-23: gains and amplifier state are recorded with each acquisition), calibration record in force, frequency-reference state, estimator configuration including the integration bandwidth, site configuration with the location (REQ-70), detector thresholds and the evidence label. Each channel record (SCH-19) carries what varies per channel; both together hold every field the requirements name.

Requirement to field map:
- REQ-11: `power.value_dbm`, `power.uncertainty_db` (expanded half-width) and `power.uncertainty_basis`.
- REQ-12, REQ-13, REQ-14: `limit` {state, limit_dbm, comparison}. The required outputs are the calibrated channel power (value, uncertainty, limit or absence of it, comparison), the occupancy state (value = state; uncertainty = reason and validity; limit and comparison `not applicable` because no limit applies to a state) and the duty cycle (value, uncertainty = the Uncertain fraction and the scan count; limit and comparison not applicable). This reading of 'each required output' is the package's interpretation (`propuesto`, candidate C-24).
- REQ-23: `acquisitions[].rf_amp_db`, `lna_db`, `baseband_db`, `agc_enabled` of the header, and the gain triple in each channel record.
- REQ-27: the health record: `overflow_count`, `dropped_frame_count`, `records_published`.
- REQ-29: `power.calibration_record_id` and the gain triple in each channel record.
- REQ-30, REQ-59: `occupancy` holds, for every channel, the inputs of the decision (power, noise reference, excess, threshold, declared minimum power, release margin, threshold_not_above_declared, detected, validity), so each Free state can be re-checked and shows that no detection occurred, the validity was valid, the margin was at least 10 dB and the threshold did not exceed the declared minimum.
- REQ-32, REQ-33: every header, record and health record carries `screening_evidence` true and the header the label PAR-142; no generated text contains a word of PAR-145.

Limit comparison (PAR-146), made on the unrounded values: with a configured limit L (SCH-02, per channel or default) and calibrated power P with expanded uncertainty U: within_limit when P + U <= L; outside_limit when P - U > L; indeterminate when the interval P +/- U contains L. No configured limit: `limit.state` not_configured, `limit_dbm` null and `comparison` not_configured; this is the recorded absence (REQ-13) and the comparison is never within_limit. Power withheld (calibration not demonstrated, clipped, flagged scan, no data): `comparison` unavailable. The words 'within' and 'outside' refer to a configured numeric limit, not to a regulation (REQ-33). Rounding to PAR-143 = 0.01 dB happens after the comparison and never changes it (REQ-14).

Edges. Missing or inconsistent inputs: no channel record is invented; the health record is published with records_published 0 (ERR-36, ERR-37). Oversized text fields are shortened (ERR-38). A forbidden word is replaced (ERR-39). The records keep the order of channels; a scan whose power is withheld still publishes 199 records with their reasons, so AC-02, AC-03 and AC-15 hold.

State table:
| State | Event | Action | Next state |
|---|---|---|---|
| idle | SCH-17 of a scan arrives, inputs consistent | build header, 199 records, health | published |
| idle | input missing or scan_id mismatch | health record only (ERR-36, ERR-37) | discarded |
| published | next scan | none | idle |

Sizes: one scan is 199 x 1024 + 4096 + 1024 = 208,896 B at most (RB-27); build time PAR-150 = 0.15 s (RB-26).

### Items of this module
- **PRC-11 build_records** (software) — build the scan header, the 199 channel records and the health record of a scan from the outputs of the earlier modules and publish them. Trigger: each scan, when SCH-17 of the scan is available. Duration: 0.15 s. Acceptance: none: a pure construction; checked by the schema tests of the test spec. Outputs: SCH-18, SCH-19, SCH-20. Failure exits: ERR-36, ERR-37, ERR-38, ERR-39. Reproducibility: n/a: not site-dependent.
  1. check that scan_id is the same in all inputs and that SCH-17 holds 199 channels; on failure publish only the health record with records_published 0 (ERR-36, ERR-37) [pars: PAR-144] — expected: consistent inputs
  2. fill the scan header: node and scan identifiers, UTC stamp with resolution and sync state, the three acquisitions with gains, flags and counts, calibration record and state, frequency-reference state, estimator configuration, site configuration with location, thresholds and the evidence label [pars: PAR-142, PAR-148] — expected: header within its size limit
  3. for each channel fill the power object from SCH-11 with the gain triple and calibration record id, the occupancy object from SCH-13 with its inputs, the assignment object from SCH-17, the mapping object from SCH-07 and screening_evidence true [pars: PAR-147] — expected: record within its size limit
  4. compute the limit comparison on the unrounded values: no configured limit gives not_configured with limit_dbm null; withheld power gives unavailable; otherwise within_limit when P + U <= L, outside_limit when P - U > L, indeterminate otherwise; then round stored values to PAR-143 [pars: PAR-143, PAR-146] — expected: limit object with a comparison
  5. check every generated text against PAR-145 (except the exact label); on a hit replace the text by a neutral one (ERR-39) [pars: PAR-145] — expected: no forbidden word
  6. fill the health record with the overflow, dropped-frame and published-record counts and the other fields of SCH-20 [pars: PAR-149] — expected: health record
  7. publish header, channel records and health record to CMP-13, CMP-14 and CMP-15 [pars: PAR-150] — expected: 199 records, 1 header, 1 health record published
- **SCH-18 scan_header** v1.0 (CMP-12 to CMP-13); format: JSON object per scan, UTF-8; the content that is constant for all channels of a scan, so channel records stay small; compat: Minor: add an optional field. Major: remove or rename a field, change a unit or the meaning of a field.; limits: at most PAR-148 (4096 bytes) per message; 1 per scan; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | schema_version | string | none | MAJOR.MINOR, major 1 | true | version of this schema |
  | node_id | string | none | as SCH-02 | true | identifier of the node |
  | scan_id | int64 | count | as SCH-05 | true | scan counter |
  | scan_start_utc_us | int64 | us | as SCH-01 | true | UTC stamp of the scan start |
  | resolution_us | int | us | 1 | true | resolution of the stamp (PAR-01), recorded with every scan (AC-28) |
  | sync_state | enum | none | synced | unsynced | stepped | true | time quality of the stamp |
  | evidence_label | string | none | PAR-142 | true | screening-evidence label (REQ-32) |
  | acquisitions | array of 3 objects {step, centre_frequency_hz, sample_rate_sps, rf_amp_db, lna_db, baseband_db, agc_enabled, clipped, clip_count, dropped_frames, overflow_events, retune_failed} | mixed | as SCH-05 | true | gain settings and amplifier state of each acquisition with its flags (REQ-23, REQ-24, REQ-25) |
  | calibration | object | mixed | record_id, state valid | expiring | expired | invalid | none, verified_until_utc_us | true | calibration record in force (REQ-18, REQ-29) |
  | frequency_reference | object | mixed | state stock_uncorrected | stock_corrected | out_of_limit, correction_ppm | true | frequency-reference state of the device (REQ-56) |
  | estimator | object | mixed | fft_length 4096, window Hann, bin_spacing_hz 2441.40625, integration_bandwidth_hz 256347, segments 2495 | true | estimator configuration, including the integration bandwidth (AC-69) |
  | configuration | object | mixed | config_sha256, config_state, reference_id, reference_state, location {country, city, place}, received_power_limit_state configured | not_configured | true | site configuration in force and the location entered by the user (REQ-70) |
  | thresholds | object | dB | occupied_excess_db, free_excess_db, hysteresis_db, release_margin_db | true | detector values in force |
- **SCH-19 channel_record** v1.0 (CMP-12 to CMP-13); format: JSON object per channel per scan, UTF-8; 199 per scan; serialized in memory by SPEC-16 and in the report file by SPEC-15; compat: Minor: add an optional field. Major: remove, rename or change the unit or meaning of a field, or the meaning of an enum value.; limits: at most PAR-147 (1024 bytes) per record; 199 per scan; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | scan_id | int64 | count | as SCH-05 | true | scan counter, joins the record to its scan header |
  | channel | int | none | 1 to 199 | true | channel number |
  | frequency_hz | float64 | Hz | 88100000 to 107900000 | true | channel centre 88.1 MHz + 0.1 MHz x (channel - 1) |
  | step | int | none | 1 to 3 | true | step of the acquisition, names the entry of acquisitions in the header (gain state, REQ-23) |
  | power | object | mixed | value_dbm (-140 to 0 or null), uncertainty_db (0 to 2.5), uncertainty_basis (text), withheld_reason (as SCH-11), near_noise_floor, dc_adjacent, calibration_record_id, gain {rf_amp_db, lna_db, baseband_db} | true | calibrated power at the SDR antenna port with its half-width uncertainty and basis (REQ-09, REQ-11) and the gain state and calibration record that produced it (REQ-29) |
  | limit | object | mixed | state configured | not_configured, limit_dbm (-130 to -5 or null), comparison within_limit | outside_limit | indeterminate | not_configured | unavailable | true | limit that applies or the recorded absence of one, and the comparison (REQ-12, REQ-13, REQ-14) |
  | occupancy | object | mixed | state, reason, validity (as SCH-13), detected bool, power_dbm, noise_dbm, excess_db, threshold_dbm, declared_min_power_dbm or null, release_margin_db or null, threshold_not_above_declared | true | released occupancy state with every input of the decision (REQ-03, REQ-30, REQ-59) |
  | assignment | object | mixed | assigned bool or null, station text, comparison consistent | unassigned-occupied | assigned-free | indeterminate, reference_id | true | comparison with the station-assignment reference (REQ-15) |
  | mapping | object | kHz | error_bound_khz, limit_exceeded bool | true | channel-mapping error bound and flag (REQ-50) |
  | screening_evidence | bool | none | always true | true | the record is screening evidence, not a compliance determination (REQ-32) |
- **SCH-20 health_record** v1.0 (CMP-12 to CMP-15 and CMP-19); format: JSON object, one per full-band scan, UTF-8; also sent as a liveness message when no scan runs; compat: Minor: add an optional field. Major: remove or change the meaning of a count.; limits: at most PAR-149 (1024 bytes); 1 per scan period; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | scan_id | int64 | count | as SCH-05, null when no scan ran | true | scan counter |
  | utc_us | int64 | us | as SCH-01 | true | UTC stamp of the record |
  | node_id | string | none | as SCH-02 | true | node |
  | overflow_count | int | count | 0 to 1000000 | true | receive-overflow count of the scan (REQ-27) |
  | dropped_frame_count | int | count | 0 to 117 | true | dropped-frame count of the scan (REQ-27) |
  | records_published | int | count | 0 to 199 | true | number of channel records published for the scan (REQ-27) |
  | clipped_captures | int | count | 0 to 3 | true | captures flagged clipped |
  | retune_failures | int | count | 0 to 3 | true | steps not measured |
  | scan_late | bool | none | true when the scan lasted more than 7 s | true | scan flagged late |
  | estimator_late | bool | none | true when the estimator exceeded its allocation | true | estimator flagged late |
  | calibration_state | enum | none | valid | expiring | expired | invalid | none | true | state of the active calibration |
  | config_state | enum | none | valid | missing | rejected_kept_previous | rejected_defaults | true | state of the site configuration |
  | sync_state | enum | none | synced | unsynced | stepped | true | time quality |
  | noise_floor_median_dbm | float | dBm | -140 to -40 or null | true | median noise floor of the scan (input of the drift alert) |
  | inconsistent | bool | none | true when the inputs of the scan disagree | true | scan discarded (E-REC-002) |
  | screening_evidence | bool | none | always true | true | screening evidence label flag |

## 4. Parameters
| PAR | Name | Value | Unit | Range | Provenance | Critical | Rationale and sensitivity |
|---|---|---|---|---|---|---|---|
| PAR-142 | evidence_label | Screening evidence only: not a compliance determination | none | as stated to as stated none | propuesto | true | Fixed text carried by every scan header, health record, report and web view (REQ-32); the word 'compliance' appears only in this label, which denies a determination (REQ-33). Sensitivity: A different text could read as a finding; an absent text fails AC-32. (serves REQ-32, REQ-33; hw_check n/a: a fixed text) |
| PAR-143 | stored_power_resolution | 0.01 | dB | 0.001 to 0.1 dB | propuesto | false | Power, excess and uncertainty are stored in dB with 2 decimals: finer than the 0.015 dB statistical term, so storage adds no visible error. The comparison with a limit is made on the unrounded values before storage and its result is stored; rounding never changes a state (REQ-14). Sensitivity: Coarser storage would hide the smallest uncertainty terms. (serves REQ-11, REQ-14; hw_check n/a: a storage resolution) |
| PAR-144 | records_per_scan | 199 | count | 199 to 199 count | declarado | true | One channel record per channel of the FM Technical Plan in every full-band scan (REQ-02, AC-02, AC-15). Sensitivity: Fewer records fail AC-02. (serves REQ-02, REQ-12, REQ-27; hw_check n/a: a count) |
| PAR-145 | forbidden_wording | compliant, non-compliant, noncompliant, compliance, non-compliance, violation, infringement, breach, illegal, unlawful, authorised, unauthorised | none | as stated to as stated none | propuesto | true | Words that no generated text (alert, record, report, view) may contain, except the exact label PAR-142; used by the inspection of AC-33 and by the self-check of the record builder. Sensitivity: A shorter list lets a finding slip into a text; a longer one only forbids more words. (serves REQ-33; hw_check n/a: a word list) |
| PAR-146 | limit_comparison_rule | within_limit when P + U <= L; outside_limit when P - U > L; indeterminate otherwise | none | as stated to as stated none | propuesto | true | Comparison of the calibrated power P with the configured limit L using the expanded uncertainty U (k = 2): a power whose uncertainty interval straddles the limit is indeterminate, never rounded into one side (REQ-14). Sensitivity: Using P alone would turn a straddling case into a verdict; widening U makes more cases indeterminate. (serves REQ-12, REQ-14; hw_check n/a: a decision rule) |
| PAR-147 | channel_record_max_size | 1024 | bytes | 512 to 2048 bytes | propuesto | false | Largest size of one serialized channel record: 1 KiB, about 1.5 times the expected 650 bytes of JSON with the fields of SCH-19. Sensitivity: A smaller limit would refuse a record with a 256-byte station name. (serves REQ-12, REQ-30; hw_check RB-27) |
| PAR-148 | scan_header_max_size | 4096 | bytes | 2048 to 8192 bytes | propuesto | false | Largest size of one serialized scan header (3 acquisitions, location text up to 3 x 256 bytes, identifiers): 4 KiB. Sensitivity: A smaller limit could refuse long location texts. (serves REQ-23, REQ-70; hw_check RB-27) |
| PAR-149 | health_record_max_size | 1024 | bytes | 512 to 2048 bytes | propuesto | false | Largest size of one serialized health record: 1 KiB. Sensitivity: A smaller limit could refuse a record with all flags. (serves REQ-27; hw_check RB-27) |
| PAR-150 | record_build_time_allocation | 0.15 | s | 0.05 to 0.5 s | propuesto | false | Time given to build and serialize 199 channel records, the header and the health record (about 0.2 MB of JSON). Sensitivity: Above 1.0 s the margin of the scan period is lost. (serves REQ-01; hw_check RB-26) |

## 5. Hardware and resource fit
| RB | Resource | Demand (operation written out) | Capacity (HW, SRC) | Margin | Verdict |
|---|---|---|---|---|---|
| RB-26 | time (final) | record build time allocation PAR-150 = 0.15 s | 1.4565 s (scan period 6 s less captures 1.8335 s, estimator 2.5 s, detector 0.2 s and comparator 0.01 s) | 89.7 % | fits |
| RB-27 | memory (final) | one scan in flight = 199 records x PAR-147 + header PAR-148 + health PAR-149 = 199 x 1024 + 4096 + 1024 = 0.21 MB | 8000 MB (8 GB option of HW-02 (SRC-03-01)) | 99.99 % | fits |

## 6. Behaviour on errors
| ERR | Code | Condition | Response | Retries and limits | Final state |
|---|---|---|---|---|---|
| ERR-36 | E-REC-001 | the comparison result of a scan (SCH-17) or another input is missing | no channel record is built for the scan (none is invented); a health record is published with records_published 0 and the counters that exist, so the missing scan is visible | retries none; limit: per scan; after 3 scan periods without a health record the sensor-offline alert fires (SPEC-17) | scan-missing (health record only) |
| ERR-37 | E-REC-002 | the inputs of a scan carry different scan_id values or SCH-17 does not hold 199 channels | discard the scan: no channel record; health record with inconsistent true and records_published 0 | retries none; limit: per scan | scan-discarded (health record only) |
| ERR-38 | E-REC-003 | a serialized record, header or health record exceeds its size limit (PAR-147, PAR-148, PAR-149) | shorten the free text fields (station, location, basis) to PAR-21 = 256 bytes and set a truncated flag in the text; if still too large the record is replaced by the same record with the free texts empty | retries none; limit: per record | record-truncated |
| ERR-39 | E-REC-004 | a generated text contains a word of PAR-145 outside the exact evidence label | replace the text by 'not stated' and log the event; the record is published | retries none; limit: per text | text-replaced |

## 7. Verification hooks
- AC-11 (power values reported with uncertainty and basis, inspection), AC-12 (every required output with value, uncertainty, limit or absence, comparison, inspection), AC-13 (no record without a limit presents the comparison as within the limit, inspection while no limit is configured), AC-14 (no state converted by averaging, rounding, a small interval or a default, inspection, plus the vector test below), AC-23 (gain settings and amplifier state in every acquisition record, inspection), AC-27 (a health record with the three counts for each scan, inspection), AC-29 (power records name the gain state and the calibration record, inspection), AC-30 (every released Free state can be re-checked from the stored inputs, inspection), AC-32 (records, reports and dashboards identified as screening evidence, inspection), AC-33 (no alert, record or report states compliance or non-compliance, inspection of all texts and templates against PAR-145), AC-59 (Free records show the release conditions, inspection): defined in the test spec (SPEC-24).
- Vector tests (unit level): P = -70, U = 1.28, L = -60 gives within_limit; P = -58, U = 1.28, L = -60 gives outside_limit; P = -61, U = 1.28, L = -60 gives indeterminate (P + U = -59.72 > L and P - U = -62.28 <= L); no limit gives not_configured; withheld power gives unavailable; a text with a word of PAR-145 is replaced.
- hardware-qualification: none for this module.

## 8. Worked check
- Limit examples: -70 + 1.28 = -68.72 <= -60 within; -58 - 1.28 = -59.28 > -60 outside; -61: interval -62.28 to -59.72 contains -60 indeterminate.
- Size: 199 x 1024 = 203,776; + 4096 + 1024 = 208,896 B = 0.21 MB; at 1 scan per 6 s the produced data are 34.8 kB/s of JSON.
- Time: 0.15 s of 1.4565 s (RB-26): margin 89.7 %.
- Coverage: the eleven requirement ids closed here (REQ-11, 12, 13, 14, 23, 27, 29, 30, 32, 33, 59) each map to at least one field in the requirement-to-field list of section 3.

## 9. Decisions, provisional values and questions
- The storage format of the records is not chosen here: SPEC-16 keeps them in memory and SPEC-15 writes a compact line format; this module fixes the content and the names.
- Logged candidate for the V2 presentation: C-24 the reading of 'each required output' of REQ-12 (provisional: calibrated power, occupancy state and duty cycle, the last two with the limit and comparison marked not applicable).
- The limit itself is configuration data (SPEC-06 v1.1, optional); no value is written here because no normative source sets one.

## 10. Digest (read by dependants)
- Published parameters: PAR-142 evidence label text; PAR-143 stored resolution 0.01 dB; PAR-144 records per scan 199; PAR-145 forbidden wording list; PAR-146 limit comparison rule; PAR-147 channel record at most 1024 bytes; PAR-148 header at most 4096 bytes; PAR-149 health record at most 1024 bytes.
- Published schemas: SCH-18 scan_header v1.0; SCH-19 channel_record v1.0; SCH-20 health_record v1.0.
- Constraints the dependants must respect: every scan yields 1 header, 199 channel records and 1 health record (or only a health record on failure); every record is screening evidence; the limit comparison is one of within_limit, outside_limit, indeterminate, not_configured, unavailable; a value is shown only when `power.withheld_reason` is none; free text is at most 256 bytes; SPEC-15 and SPEC-16 must keep or write every field of SCH-19 needed to re-check a Free state; SPEC-17 reads `assignment.comparison`, `limit`, the health record and the calibration state; SPEC-18 shows the evidence label on every view.
