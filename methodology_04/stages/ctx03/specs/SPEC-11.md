# SPEC-11 — Periodic verification of the amplitude correction with an independent reference
Kind: procedure · Class: verification · Status: done
Depends on: SPEC-10 (verifies the correction and the calibration record that SPEC-10 produces) · Ctx 02 refs: DEC-17

## 1. What this module must satisfy
- DFR-02: governing REQ-19; responsible stage implementation; closure criterion "A verification interval and an expiry margin are declared in the calibration record and recorded with it."; window sin cota
- REQ-19 (funcional): "The system shall support a periodic verification of the amplitude correction at intervals not exceeding a declared interval." —   
  - AC-19: metric "longest time between two passing verifications of the amplitude correction"; <= {deferred to DFR-02} s; method test; condition "bound is the declared verification interval, deferred through DFR-02"
- REQ-20 (restriction): "The reference used to verify the absolute power accuracy shall be an instrument different from, and with traceability independent of, the reference used to establish the amplitude correction." —   
  - AC-20: metric "number of verifications in which the verification reference coincides with the reference that established the correction"; <= 0 count; method inspection; condition "calibration and validation records"
- REQ-60 (funcional): "The validation record shall identify the independent reference used to verify power accuracy and its applicable uncertainty." —   
  - AC-60: metric "share of validation records that identify the independent reference and its uncertainty"; >= 100 %; method inspection; condition "validation records"

## 2. Inputs, outputs and boundaries
- Inputs: the active calibration record SCH-10 and the calibrated power SCH-11 of SPEC-10; the frequency estimator of SPEC-09; an independent reference source (external, outside the node cost, REQ-53), a 50 ohm termination, a cable with measured loss; SCH-01 for the time.
- Outputs: SCH-15 `validation_record` (file, one per verification, never deleted); SCH-16 `calibration_validity` (the active validity state, `calibration/active.json`) read by the alert engine CMP-15 and the record builder CMP-12; the new frequency correction to SPEC-09 (SCH-09).
- What this module does not do: it does not establish the calibration (SPEC-10); it does not set the verification interval value, which is declared in the calibration record at implementation (DFR-02 travels intact; this module publishes only the bounds); it does not raise the alert (SPEC-17 reads the `expiring` and `expired` states); it does not compare two sites (SPEC-20).

## 3. Method
Family (Ctx 02 DEC-17): periodic verification of the correction against an independent reference.

Guarantee. A passing verification shows that, at 6 channels and 2 levels, the calibrated power agrees with an independent traceable reference within PAR-128 = 1.0 dB, the drift allowance of the uncertainty budget (PAR-94), so the budget of SPEC-10 (1.28 dB) stays valid until the next verification (REQ-19). The reference must be a different instrument with independent traceability (REQ-20): serial, certificate id and traceability chain id must all differ from those of the establishing source and the operator attests that no calibration standard is common; the validation record names it and its uncertainty (REQ-60).

Interval and margin (DFR-02 bounds). The value of the interval is declared in the calibration record (travels intact to implementation). Bounds:
- minimum PAR-132 = 4 days = 345600 s: verifications may use at most PAR-136 = 25 % of the 36 h (2160 min) that REQ-48 allows for unavailability in 30 days = 540 min, and the time margin of 30 % applies to it: 540 x 0.7 = 378 min; one verification takes PAR-131 = 39 min (10 set-up + 12 x 2 + 5 record), so at most floor(378 / 39) = 9 per 30 days, an interval of at least 30 / 9 = 3.33 days, rounded up to whole days = 4 days;
- maximum PAR-133 = 30 days = 3456000 s: the length of the continuous run of REQ-48; no gain-drift figure exists in a source, so a longer interval would rest on no evidence;
- expiry margin between PAR-134 = 1 h and PAR-135 = 7 days and always below the interval (REQ-38: the alert is raised when the interval expires within the declared margin).
The justification of any declared value inside these bounds is the operator's and is written in the record.

Points. Channels 16, 46, 76, 126, 146, 186 (two per step, none a calibration point so the interpolation is tested); levels L_ref (the calibration reference level) and L_ref - PAR-127 = 20 dB, the lower one not below range_low + 10 dB. At each point: wait PAR-76 = 30 s, take PAR-75 = 5 scans, median calibrated power, difference = power - level at the plane (source level less cable loss).

Judgement. U_meas = PAR-129 = sqrt(0.5^2 + 0.1^2 + 0.3^2) = 0.592 dB. Pass: all 12 |difference| <= 1.0 dB and |frequency correction| <= 20 ppm (PAR-97). Fail: any |difference| - 0.592 > 1.0 dB (the difference exceeds the tolerance even allowing for the measurement) or the frequency error is beyond 20 ppm. Inconclusive: otherwise; repeated once (PAR-130), a second inconclusive counts as fail. A pass writes verified_until = now + interval and sets the state valid; a fail sets the state invalid so power values are withheld (REQ-21) until a new calibration.

Frequency. The tone frequency at each point is estimated by SPEC-09; the median ppm error is the new correction c (REQ-56), sent in SCH-09; if beyond 20 ppm the state is out_of_limit and the verification fails.

Validity states: see the state table of SPEC-10; this module sets valid (after a pass) and invalid (after a fail) and holds verified_until in `calibration/active.json`; expiring and expired are computed from verified_until, the margin and the synced clock by SPEC-10.

Operator interface: the operator steps of this module are run with the local command-line program described in SPEC-10 (not from the web service, OP-10); candidate C-34.

State table of the module:
| State | Event | Action | Next state |
|---|---|---|---|
| any | PRC-09 pass | verified_until = now + interval | valid |
| any | PRC-09 fail | state invalid, power withheld | invalid |
| any | PRC-09 inconclusive | repeat once | unchanged |
| valid | verified_until minus margin | publish expiring | expiring |
| expiring | verified_until | publish expired | expired |

### Items of this module
- **PRC-09 verify_amplitude_correction** (operator) — check the active amplitude correction against an independent reference, extend or end its validity, and write the validation record. Trigger: at intervals not above the declared verification interval (DFR-02), at the latest before verified_until; also after a hardware replacement and after a drift alert. Duration: 39 min. Acceptance: all 12 differences within PAR-128 (1.0 dB) and the frequency correction within PAR-97 (20 ppm). Outputs: SCH-15, SCH-16. Failure exits: ERR-27, ERR-28, ERR-29, ERR-30, ERR-31, ERR-32, ERR-33. Reproducibility: the same channels, levels, tolerance and judgement at every site; what is compared is the differences table and the frequency correction (SPEC-20).
  1. record the identity of the independent reference (name, model, serial, calibration date, certificate id, traceability body, traceability chain id, uncertainty) and compare serial, certificate id and chain id with those of the establishing source; the operator attests that no calibration standard is common; refuse if any item is missing or equal [pars: PAR-137] — expected: serial, certificate and chain all differ (else ERR-27, ERR-30)
  2. read the calibration reference level and the usable range from the active record and set the two verification levels: L_ref and L_ref - PAR-127, the lower not below range_low + PAR-83 [pars: PAR-126, PAR-127] — expected: two levels inside the usable range
  3. connect the independent reference through the cable and, for each of the PAR-125 = 6 channels (16, 46, 76, 126, 146, 186) and each level, set the channel centre frequency and level at the plane, wait PAR-76 and take PAR-75 scans; take the median calibrated power and compute difference = power - level at the plane [pars: PAR-125, PAR-126, PAR-75, PAR-76] — expected: 12 differences
  4. measure the tone frequency at each point with the estimator of SPEC-09 and compute the ppm error; the median is the new correction [pars: PAR-65] — expected: correction in ppm
  5. judge: pass if every |difference| <= PAR-128 and |correction| <= PAR-97; fail if any |difference| - PAR-129 > PAR-128 or |correction| > PAR-97; otherwise inconclusive [pars: PAR-128, PAR-129, PAR-97] — expected: pass, fail or inconclusive
  6. on inconclusive repeat steps 3 to 5 at most PAR-130 times; a second inconclusive counts as fail [pars: PAR-130] — expected: final verdict
  7. write the validation record SCH-15 with its sha256; on pass set verified_until = now + verification_interval_s, state valid, and send the new correction to SPEC-09 (SCH-09); on fail set state invalid; update calibration/active.json (SCH-16) [pars: PAR-139] — expected: record and active state written
- **SCH-15 validation_record** v1.0 (CMP-09 to CMP-12); format: JSON object in the file validation/<validation_id>.json, UTF-8; a companion file <validation_id>.sha256 holds its sha256; never overwritten or deleted by the node; compat: Minor: add an optional field. Major: change the meaning of a result or the sign of a difference.; limits: file at most PAR-139 (65536 bytes); retention: {"value":"all records kept, none deleted by the node","unit":"unbounded"}
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | validation_id | string | none | VAL-YYYYMMDD-hhmmss-nn, 1 to 64 bytes | true | identifier of the verification |
  | created_utc_us | int64 | us | as SCH-01 | true | UTC stamp of the verification |
  | operator | string | none | 1 to 256 bytes | true | person who carried it out |
  | calibration_record_id | string | none | 1 to 64 bytes | true | calibration verified |
  | independent_reference | object | none | name, model, serial, calibration_date, certificate_id, traceability_body, traceability_chain_id, level_uncertainty_db_k2 (at most PAR-137) | true | independent reference and its uncertainty (REQ-60, AC-60) |
  | independence | object | none | serial_differs, certificate_differs, chain_differs, operator_attests_no_common_standard (all bool, all must be true) | true | proof that the reference differs from the establishing reference (REQ-20, AC-20) |
  | measurements | array of {channel int, level_dbm float, power_dbm float, difference_db float} | dB | PAR-125 x PAR-126 = 12 entries | true | calibrated power minus the reference level at the plane |
  | measurement_uncertainty_db | float | dB | 0 to 2, PAR-129 | true | expanded uncertainty of one difference |
  | frequency | object | ppm | correction_ppm_now -100 to 100, within PAR-97 or out_of_limit | true | crystal frequency error measured at the verification (REQ-56) |
  | result | enum | none | pass | fail | inconclusive | true | verdict of PRC-09 |
  | validity_update | object | mixed | state valid | invalid, verified_until_utc_us or null | true | new validity written to SCH-16 |
- **SCH-16 calibration_validity** v1.0 (CMP-09 to CMP-15); format: JSON object in the file calibration/active.json, UTF-8, written atomically; one writer (CMP-09); compat: Minor: add an optional field. Major: change the meaning of a state or a time.; limits: at most 1024 bytes; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | record_id | string | none | 1 to 64 bytes | true | active calibration record |
  | state | enum | none | valid | expiring | expired | invalid | none | true | as SCH-11 calibration_state |
  | verified_until_utc_us | int64 | us | as SCH-01 or null | true | last passing verification (or the establishment) plus verification_interval_s |
  | verification_interval_s | int | s | PAR-132 (345600) to PAR-133 (3456000) | true | declared verification interval (DFR-02) |
  | expiry_margin_s | int | s | PAR-134 (3600) to PAR-135 (604800) and below the interval | true | declared expiry margin (DFR-02, REQ-38) |
  | last_verification_id | string | none | 0 to 64 bytes | true | last verification |

## 4. Parameters
| PAR | Name | Value | Unit | Range | Provenance | Critical | Rationale and sensitivity |
|---|---|---|---|---|---|---|---|
| PAR-125 | verification_channel_count | 6 | count | 6 to 12 count | propuesto | true | Channels measured at each verification: channels 16 and 46 (step 1), 76 and 126 (step 2), 146 and 186 (step 3), none of them a calibration point, so the check also tests the interpolation; two per step cover the three steps. Sensitivity: Fewer than 6 leave a step unchecked; each added channel costs 4 min. (serves REQ-19, REQ-10; hw_check RB-22) |
| PAR-126 | verification_levels_per_channel | 2 | count | 1 to 3 count | propuesto | false | Two levels per channel: the reference level of the calibration and a lower level, so a gain error and a level-dependent error both show; 6 channels x 2 levels = 12 measurements. Sensitivity: One level misses a level-dependent drift; a third adds 12 min. (serves REQ-19, REQ-10; hw_check RB-22) |
| PAR-127 | verification_level_offset | 20 | dB | 10 to 30 dB | propuesto | false | The lower verification level is the calibration reference level minus 20 dB, but not below the lower end of the usable range plus PAR-83 (10 dB). Sensitivity: A smaller offset gives two nearly equal levels; a larger one may fall under the usable range. (serves REQ-19; hw_check n/a: a level offset) |
| PAR-128 | verification_tolerance | 1.0 | dB | 0.5 to 2.0 dB | propuesto | true | Largest difference accepted between the calibrated power and the independent reference at a verification point: equal to the drift allowance PAR-94 of the uncertainty budget, so a passing verification keeps the budget valid; the combined uncertainty then stays at 1.28 dB, under the 2.5 dB limit. Sensitivity: At 2.0 dB the combined budget is 2.15 dB (still under 2.5 dB) but the AC-10 room for the observed difference falls; at 0.5 dB more verifications are inconclusive. (serves REQ-19, REQ-10; hw_check n/a: an acceptance tolerance) |
| PAR-129 | verification_measurement_uncertainty | 0.59 | dB | 0.2 to 1.0 dB | derivado: sqrt(0.25 + 0.01 + 0.09) = sqrt(0.35) = 0.5916 dB | true | Expanded uncertainty (k = 2) of one verification difference from the independent reference, cable and mismatch: sqrt(0.5^2 + 0.1^2 + 0.3^2) = 0.592 dB, using PAR-137, PAR-90 and PAR-89. Sensitivity: A worse independent reference raises it and makes more verifications inconclusive. (serves REQ-19, REQ-60; hw_check n/a: a derived uncertainty) |
| PAR-130 | verification_repeat_limit | 1 | count | 0 to 2 count | propuesto | false | An inconclusive verification (a difference above the tolerance that is not above tolerance plus the measurement uncertainty) is repeated once; a second inconclusive result counts as failed. Sensitivity: More repeats lengthen the downtime by 39 min each. (serves REQ-19, REQ-21; hw_check RB-22) |
| PAR-131 | verification_duration | 39 | min | 39 to 78 min | derivado: 10 + 12 x 2 + 5 = 39 min | false | Duration of one verification: set-up 10 min + 12 measurements x 2 min (60 s operator, 30 s settle, 5 scans of 6 s) + record 5 min. Sensitivity: Follows PAR-125 and PAR-126; a repeat doubles it. (serves REQ-19, REQ-48; hw_check RB-22) |
| PAR-132 | verification_interval_min | 345600 | s | 345600 to 345600 s | derivado: floor(540 x 0.7 / 39) = floor(9.69) = 9 verifications per 30 d; 30 d / 9 = 3.33 d, rounded up to 4 d = 4 x 86400 s = 345600 s | true | Shortest verification interval the calibration record may declare (DFR-02 bound, the value is declared at implementation): verifications may use at most 25 % (PAR-136) of the 36 h unavailability that REQ-48 allows in 30 days = 540 min, with the 30 % time margin: 378 min; 378 / 39 min = 9.7, so at most 9 per 30 days, an interval of at least 30 / 9 = 3.33 days, rounded up to whole days = 4 days = 345600 s. Sensitivity: A shorter interval would take more than 25 % of the unavailability allowance. (serves REQ-19, REQ-48; hw_check RB-22) |
| PAR-133 | verification_interval_max | 3456000 | s | 3456000 to 3456000 s | derivado: 30 d x 86400 s = 3456000 s | true | Longest verification interval the record may declare (DFR-02 bound): 30 days, the length of the continuous run of REQ-48, so a run is never longer than one interval; no drift figure for the gain exists in a source, so a longer interval would rest on no evidence. Sensitivity: A longer interval leaves the drift allowance PAR-94 unsupported for more than a 30-day run. (serves REQ-19, REQ-48; hw_check n/a: a bound) |
| PAR-134 | expiry_margin_min | 3600 | s | 3600 to 3600 s | propuesto | false | Shortest expiry margin the record may declare (DFR-02 bound): 1 hour, so the calibration-not-demonstrated alert (REQ-38) is raised at least one hour before power values are withheld. Sensitivity: A shorter margin leaves no time to act before power is withheld. (serves REQ-38, REQ-19; hw_check n/a: a bound) |
| PAR-135 | expiry_margin_max | 604800 | s | 604800 to 604800 s | propuesto | false | Longest expiry margin: 7 days, and always shorter than the declared interval; a longer margin would keep the node in 'expiring' for most of a short interval. Sensitivity: A larger margin keeps the alert on for longer. (serves REQ-38, REQ-19; hw_check n/a: a bound) |
| PAR-136 | verification_downtime_share_max | 25 | % | 10 to 50 % | propuesto | false | Share of the 36 h unavailability allowed by REQ-48 that verifications may use: 25 %; the rest is left to calibration, restarts and failures. Sensitivity: A larger share allows shorter intervals but leaves less for faults. (serves REQ-48, REQ-19; hw_check RB-22) |
| PAR-137 | independent_reference_uncertainty_max | 0.5 | dB | 0.1 to 1.0 dB | propuesto | true | Largest expanded uncertainty (k = 2) of the independent reference accepted; a requirement on the external instrument, as PAR-87; the 0.5 dB is the one PAR-95 already assumes. Sensitivity: At 1.0 dB PAR-129 becomes 1.1 dB and the room for AC-10 falls. (serves REQ-20, REQ-60, REQ-10; hw_check n/a: a requirement on an instrument) |
| PAR-139 | validation_record_max_size | 65536 | bytes | 16384 to 262144 bytes | propuesto | false | Largest size of one validation record file (12 measurements, identities, results): 64 KiB, about 20 times the expected record. Sensitivity: A smaller limit could refuse a record with a long attestation text. (serves REQ-60; hw_check RB-23) |

## 5. Hardware and resource fit
| RB | Resource | Demand (operation written out) | Capacity (HW, SRC) | Margin | Verdict |
|---|---|---|---|---|---|
| RB-22 | time (final) | verifications per 30 days at the shortest interval x duration = ceil(30 d / 4 d) x 39 min = 8 x 39 min = 312 min | 540 min (REQ-48: 5 % of 30 days = 2160 min unavailability; PAR-136 allots 25 % of it to verification = 540 min) | 42.2 % | fits |
| RB-23 | storage (final) | all validation records kept, one per day for 10 years at most PAR-139 = 65536 B: 3650 x 65536 B = 239 MB | 64000 MB (64 GB card HW-08 (SRC-03-07)) | 99.6 % | fits |

## 6. Behaviour on errors
| ERR | Code | Condition | Response | Retries and limits | Final state |
|---|---|---|---|---|---|
| ERR-27 | E-VER-001 | independence of the verification reference is not shown: same serial, same certificate id, same traceability chain, or no operator attestation | refuse the verification and write no validity extension; the previous validity state is unchanged (it expires normally) | retries none; limit: until an independent reference is supplied | validity-unchanged |
| ERR-28 | E-VER-002 | the verification failed: a difference above the tolerance by more than the measurement uncertainty, or a frequency correction beyond PAR-97 | write the record with result fail; set the calibration state invalid so power values are withheld (E-CAL-002); the operator must re-run the calibration PRC-05 and then verify | retries none; limit: until a new calibration is established | calibration-invalid (power withheld) |
| ERR-29 | E-VER-003 | the verification is inconclusive: a difference above the tolerance that is not above tolerance plus the measurement uncertainty | repeat the verification; after PAR-130 repeats an inconclusive result is treated as E-VER-002 | retries 1 every 39 min, none, a full repeat of steps 3 to 5; limit: one repeat | validity-unchanged until the repeat ends |
| ERR-30 | E-VER-004 | data of the independent reference are incomplete or its expanded uncertainty is above PAR-137 | refuse the verification and write no record | retries none; limit: until a suitable reference is supplied | validity-unchanged |
| ERR-31 | E-VER-005 | the validation record or the active state cannot be written, or exceeds PAR-139 | the verification does not count: validity is not extended | retries 3 every 1 s, none; limit: after 3 failed writes the operator is told the verification failed to be recorded | validity-unchanged |
| ERR-32 | E-VER-006 | the declared verification interval or expiry margin is outside PAR-132 to PAR-135, or the margin is not below the interval | refuse to activate the record; the previous calibration stays active | retries none; limit: until a value inside the bounds is declared (DFR-02 closure) | previous-calibration-kept |
| ERR-33 | E-VER-007 | the node clock is not synced when the verification is recorded | write the record with a time flag but do not extend validity; the verification is repeated after the clock is synced | retries none; limit: until sync_state is synced | validity-unchanged |

## 7. Verification hooks
- AC-19 (longest time between two passing verifications <= the declared interval, test; the threshold is the DFR-02 value, in the test spec replaced by the closed bounds PAR-132 to PAR-133 and the declared value), AC-20 (no verification whose reference coincides with the establishing reference, inspection of the calibration and validation records), AC-60 (every validation record identifies the independent reference and its uncertainty, inspection): defined in the test spec (SPEC-24).
- Procedure test: PRC-09 executed with an independent reference and a deliberately detuned correction (a 3 dB error) to check the fail path; with the same instrument as the establishing source to check E-VER-001.
- hardware-qualification: gain drift against temperature between two verifications at the deployed gains (supports PAR-94 and PAR-128).

## 8. Worked check
- U_meas: 0.25 + 0.01 + 0.09 = 0.35; sqrt = 0.5916 dB.
- Fail threshold: |difference| > 1.0 + 0.592 = 1.592 dB.
- Duration: 10 + 12 x 2 + 5 = 39 min.
- Minimum interval: 0.25 x 2160 = 540 min; 540 x 0.7 = 378 min; 378 / 39 = 9.69, 9 verifications; 30 / 9 = 3.33 d, rounded up to 4 d = 345,600 s (RB-22: ceil(30 / 4) = 8 verifications x 39 = 312 min of 540 min, margin 42.2 %, `fits`; at a 7 d interval 5 x 39 = 195 min, margin 63.9 %).
- Maximum interval: 30 x 86400 = 2,592,000 s.
- Storage: 3650 x 65536 B = 239 MB of 64 GB (RB-23).
- AC-20 check: serial, certificate id and chain id must differ: three comparisons plus the attestation.

## 9. Decisions, provisional values and questions
- The interval and the margin values are not set here (DFR-02 travels intact); only the bounds are, with the derivations above. RB-22 fits at the lowest bound (margin 42.2 %).
- Critical `propuesto` values: PAR-125, PAR-128, PAR-137.
- Logged candidate for the V2 presentation: the verification interval the person intends to declare at implementation (provisional: none declared; bounds 4 to 30 days).

## 10. Digest (read by dependants)
- Published parameters: PAR-128 verification_tolerance 1.0 dB; PAR-129 measurement uncertainty 0.59 dB; PAR-131 duration 39 min; PAR-132/133 interval bounds 345600 s and 3456000 s; PAR-134/135 expiry margin bounds 3600 s and 604800 s; PAR-137 independent reference uncertainty at most 0.5 dB.
- Published schemas: SCH-15 validation_record v1.0; SCH-16 calibration_validity v1.0.
- Constraints the dependants must respect: the state `expiring` (alert, REQ-38) starts at verified_until minus the declared margin and `expired` at verified_until; power is withheld when the state is expired or invalid; the interval and margin are declared in the calibration record inside the bounds above (DFR-02); the verification reference differs from the establishing source in serial, certificate and traceability chain; SPEC-17 reads SCH-16 for the calibration-not-demonstrated alert; SPEC-20 compares the differences table and the frequency correction between sites.
