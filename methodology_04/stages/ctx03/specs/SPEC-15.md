# SPEC-15 — Screening report writer and calibration-record files on disk
Kind: interface · Class: storage · Status: done
Depends on: SPEC-02 (storage medium capacity and endurance); SPEC-06 (location and run time come from configuration); SPEC-14 (the report content is the record schema) · Ctx 02 refs: DEC-21, CMP-14

## 1. What this module must satisfy
- REQ-18 (funcional): "The system shall retain, for every calibration, its record identifier, the applicable hardware and firmware configuration, the reference plane, the reference source and its validity state." —   
  - AC-18: metric "share of calibrations whose record holds the identifier, configuration, reference plane, reference source and validity state"; >= 100 %; method inspection; condition "calibration records"
- REQ-31 (restriction): "The system shall not save the real-time monitoring records to disk." —   
  - AC-31: metric "real-time monitoring records saved to disk outside the screening report"; <= 0 count; method inspection; condition "disk of the node after a field run"
- REQ-62 (funcional): "The system shall save to disk a screening report of the screening service that contains the results of the screening, the date and time records, the execution time and the location information, for the user to review." —   
  - AC-62: metric "share of the four content items (screening results, date and time records, execution time, location information) present in the saved screening report"; >= 100 %; method inspection; condition "screening report saved after a run"
- REQ-70 (funcional): "The system shall let the user enter the location information of the node: country, city, and place name or address." —   
  - AC-70: metric "share of saved screening reports that carry the location entered by the user"; >= 100 %; method inspection; condition "location entered before the run"
- REQ-73 (funcional): "While a screening run is in progress, the system shall save its results to disk as they are produced, so that a record of what was done remains if the node stops." —   
  - AC-73: metric "share of the results produced before an interruption that are in the saved screening report"; >= 100 %; method test; condition "power removed from the node in the middle of a run"
- REQ-74 (funcional): "The system shall let the user configure the time during which the records are taken, with a minimum of 10 minutes." — >= 10 min
  - AC-74: metric "shortest time for taking records that the system accepts when the user configures it"; >= 10 min; method test; condition "attempt to configure a shorter time is rejected"
- CMP-14 "Report writer" (software, Ctx 02): save the screening report to disk as results are produced, with date and time, execution time and location; characteristics: save the screening report to disk as results are produced, with date and time, execution time and location; closure criterion: "Parameters, schema and tests are specified in Ctx 03."

## 2. Inputs, outputs and boundaries
- Inputs: SCH-18, SCH-19 and SCH-20 of each scan (SPEC-14), SCH-14 duty-cycle reports (SPEC-12), the configuration SCH-02 and its status SCH-04 (SPEC-06), SCH-01 for the time, the storage medium HW-08 of the board HW-02.
- Outputs: the screening report on disk (SCH-23 header, SCH-24 lines, intervals file, progress file), SCH-25 `report_listing` for the web service CMP-16 (SPEC-18), which offers the files for download (REQ-67). The calibration and validation record files of SPEC-10 and SPEC-11 live in `calibration/` and `validation/` on the same medium and are never deleted by this module.
- What this module does not do: it does not write anything else to disk (no monitoring record outside the report, REQ-31); it does not build records (SPEC-14); it does not read the report back into the history (SPEC-16); it does not compress, encrypt or send the report elsewhere; it does not create the files the operator edits (SPEC-06).

## 3. Method
Family (Ctx 02 DEC-21): the screening report and the calibration records are files on disk; everything else monitoring-related is volatile.

Report content (REQ-62). A run is one screening run: its folder `reports/<run_id>/` holds `header.json` (SCH-23: the location information, the date and time records, the execution time, run mode, configuration and calibration identifiers, the segment manifest), segment files `scans-<time>.csv` (SCH-24: the results of the screening), `intervals.csv` (duty cycle per interval) and `progress.json`. The four content items of AC-62 are: the results (S, C, H lines), the date and time records (stamps in every scan line and the start and end in the header), the execution time (header) and the location information (header). Each channel row carries all the inputs of its occupancy state so that every released Free state can be re-checked from the report (REQ-30), and the scan line carries the gains of each step and the calibration record of the scan, so each calibrated power value names them (REQ-29).

Save as produced (REQ-73). After every scan (PAR-164 = 1) the lines are appended to the open segment and flushed to the card, so a power loss costs at most the scan being built. At the next start the open run is closed from `progress.json` (updated every PAR-165 = 60 s): end = last scan time, `interrupted` true (ERR-48). Segments are closed every PAR-163 = 3600 s with a sha256 in the manifest; an unfinished or corrupt segment is marked, never repaired (ERR-47).

Location (REQ-70). The header takes the location from SCH-02; when 'not configured' it is written so (ERR-49).

Run time (REQ-74). A timed run lasts the record time configured in SPEC-06 (at least 10 min); at its end the run is closed with its execution time and the acquisition stops taking records; a continuous run is closed only by a stop or an interruption.

Sizing (derived, written out): channel row PAR-162 = 200 B; per scan 199 x 200 + 1800 = 41,600 B; per day (14,400 scans of 6 s) 599.04 MB (PAR-170); a segment of 600 scans = 24.96 MB; 30 days = 17.97 GB. Card use (RB-30): 17.97 + 10 (system, PAR-176) + 0.48 (calibration and validation records of RB-18 and RB-23) = 28.45 GB of 64 GB, margin 55.5 %. The free-space floor is PAR-167 = 0.20 x 64 = 12.8 GB; the report can stay 68 days before rotation: (64 - 10 - 0.478 - 12.8) / 0.599 = 68.0 days; the package guarantees PAR-168 = 30 days. Write endurance: 0.599 GB per day x 365 x 10 (write amplification, assumed) = 2.19 TB per year against 1920 TBW derived for the card (RB-32).

Free space (ERR-45, ERR-46). Checked every PAR-175 = 60 s: below the floor the oldest closed segments of the oldest runs are deleted (header and manifest keep them as deleted) but never the last 30 days; if that is not enough the report stops while monitoring continues, reported as `report_state` stopped in SCH-26 (the person may prefer to stop monitoring; see candidate C-26).

Atomicity. The header and progress files are written to a temporary name and renamed; lines are appended to one open segment by one writer. File permissions: the report writer writes, the web service only reads (REQ-67 gives every user read access to the reports through the web service).

State table:
| State | Event | Action | Next state |
|---|---|---|---|
| stopped | start, open run found | close it interrupted (ERR-48) | idle |
| idle | first scan | open run, header, segment | writing |
| writing | scan published | append and flush | writing |
| writing | segment time | close with sha256, open next | writing |
| writing | free space below floor | rotate (ERR-45) | writing |
| writing | no space after rotation | stop writing (ERR-46) | stopped-writing |
| writing | timed run end | close run | closed |

### Items of this module
- **PRC-13 report_run_lifecycle** (software) — open, close and recover screening runs and manage the segment files of the report. Trigger: service start, first scan of a run, end of a timed run, segment change every PAR-163, free-space check every PAR-175. Duration: 0.05 s. Acceptance: none: housekeeping; checked by the interruption test of AC-73 and the report inspection of AC-62. Outputs: SCH-23, SCH-25. Failure exits: ERR-45, ERR-46, ERR-47, ERR-48, ERR-49. Reproducibility: n/a: not site-dependent.
  1. at start look for a run with no end time: close it with the end taken from progress.json, interrupted true, mark an unfinished segment incomplete and keep it (ERR-48, ERR-47) [pars: PAR-165] — expected: previous run closed
  2. check the manifests: the sha256 of each closed segment must match; mark a mismatch corrupt (ERR-47) [pars: ] — expected: manifests verified
  3. open a new run: run_id, header with the location (or 'not configured', ERR-49), run mode, planned duration, start stamp of the first scan, configuration and calibration identifiers, evidence label; write header.json atomically [pars: PAR-177] — expected: header written
  4. every PAR-163 close the open segment: compute its sha256, write its manifest entry and open the next segment with the # column line [pars: PAR-163] — expected: segment closed, next opened
  5. every PAR-175 compare the free space with PAR-167; if lower delete the oldest closed segments of the oldest runs until free space is PAR-167 plus one segment, keeping header and manifest with state deleted (ERR-45); if no closed segment remains stop writing (ERR-46) [pars: PAR-167, PAR-175, PAR-168] — expected: free space at or above the floor
  6. for a timed run, when the run has lasted record_time_min from its start, close the run: end stamp, execution time, last segment closed, header rewritten; the acquisition then stops taking records [pars: PAR-165] — expected: run closed with execution time
- **PRC-14 write_scan_to_report** (software) — append the records of a scan to the open segment and flush it to the card. Trigger: each scan, when SCH-18, SCH-19 and SCH-20 of the scan are published. Duration: 0.05 s. Acceptance: every scan published before an interruption is in the file (AC-73). Outputs: SCH-24. Failure exits: ERR-44. Reproducibility: n/a: not site-dependent.
  1. build the S line, the 199 C lines and the H line of the scan in the format SCH-24; replace commas and line breaks in texts by a space [pars: PAR-162, PAR-169] — expected: about 41.6 KB of lines
  2. append the lines to the open segment and flush to the card (PAR-164 = after every scan) [pars: PAR-164, PAR-171] — expected: scan on the card
  3. on a write error retry PAR-172 times at PAR-173; if it still fails keep the scan in the pending buffer of PAR-174 scans and try again after the next scan (ERR-44) [pars: PAR-172, PAR-173, PAR-174] — expected: written or pending
  4. append the interval lines of SCH-14 to intervals.csv when an interval closes and rewrite progress.json every PAR-165 [pars: PAR-165] — expected: intervals and progress written
- **SCH-23 report_header** v1.0 (CMP-14 to CMP-16); format: JSON object in reports/<run_id>/header.json, UTF-8, written atomically (temporary file then rename); rewritten at the start and at the close of the run; compat: Minor: add an optional field. Major: remove or rename a field, or change the meaning of a time or the unit of a field.; limits: at most PAR-177 (8192 bytes); retention: {"value":30,"unit":"d"}
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | run_id | string | none | RUN-YYYYMMDD-hhmmss-nn | true | identifier of the screening run |
  | schema_version | string | none | MAJOR.MINOR, major 1 | true | version of the report format |
  | evidence_label | string | none | PAR-142 | true | screening-evidence label (REQ-32) |
  | node_id | string | none | as SCH-02 | true | node |
  | location | object | none | country, city, place (text) or 'not configured' | true | location information entered by the user (REQ-62, REQ-70) |
  | location_state | enum | none | entered | not_configured | true | whether the user entered a location |
  | run_mode | enum | none | timed | continuous | true | run mode from SCH-02 |
  | planned_duration_min | int | min | 10 to 43200 or null | true | configured record time (REQ-74) |
  | run_start_utc_us | int64 | us | as SCH-01 | true | UTC stamp of the first scan (date and time record, REQ-62) |
  | run_end_utc_us | int64 | us | as SCH-01 or null while the run is open | true | UTC stamp of the end of the run |
  | execution_time_s | float | s | 0 to 2592000 or null while open | true | execution time of the run (REQ-62) |
  | interrupted | bool | none | true when the run was closed after a power loss or crash | true | run closed by recovery (end taken from the progress file) |
  | scans_saved | int | count | 0 to 432000 | true | scans written |
  | software_version | string | none | 1 to 128 bytes | true | software package version |
  | configuration | object | none | config_sha256, reference_id, calibration_record_id | true | configuration and calibration in force at the start |
  | segments | array of {file, first_scan_id, last_scan_id, rows, sha256, state closed | open | incomplete | corrupt | deleted} | mixed | at most 432 segments per run | true | manifest of the segment files with their checksums |
- **SCH-24 report_lines** v1.0 (CMP-14 to CMP-16); format: text file reports/<run_id>/scans-<YYYYMMDDThhmmZ>.csv, UTF-8, one line per record, comma separated, '.' decimal point, no quoting characters inside text (commas and line breaks in text are replaced by a space); the first line of a segment starts with # and names the columns of each line type; line types S (scan), C (channel), H (health); compat: Minor: add a column at the end of a line type. Major: reorder or remove a column, or change a unit.; limits: segment of 3600 s: 600 scans, about 25 MB; line at most 4096 bytes; retention: {"value":30,"unit":"d"}
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | S line | scan_id, utc_us, resolution_us, sync_state, calibration_record_id, calibration_state, rf_amp_db, lna_db, baseband_db for steps 1 to 3 (9 values), agc_enabled, clipped flags (3), clip counts (3), dropped frames (3), overflow events (3), config_sha256, reference_id, thresholds, evidence flag | mixed | about 1500 bytes | true | constant data of the scan; the gain state and calibration record of each channel row are resolved through its step and scan_id (REQ-29) |
  | C line | scan_id, channel, step, power_dbm, uncertainty_db, withheld_reason, near_noise_floor, dc_adjacent, limit_state, limit_dbm, limit_comparison, state, reason, validity, detected, excess_db, noise_dbm, threshold_dbm, declared_min_dbm, release_margin_db, threshold_not_above_declared, assigned, station_index, assignment_comparison, mapping_bound_khz, mapping_exceeded, evidence flag | mixed | about 200 bytes, 199 per scan | true | one channel record (SCH-19) with every input of the occupancy state (REQ-30, REQ-59); station names are in the station table of the header |
  | H line | scan_id, overflow_count, dropped_frame_count, records_published, clipped_captures, retune_failures, scan_late, estimator_late, calibration_state, config_state, sync_state, noise_floor_median_dbm, inconsistent, evidence flag | mixed | about 300 bytes | true | health record of the scan (REQ-27) |
  | duty-cycle file | reports/<run_id>/intervals.csv, one line per channel and closed interval with the fields of SCH-14 | mixed | 199 lines per interval | true | duty cycle and Uncertain fraction per interval (REQ-08) |
- **SCH-25 report_listing** v1.0 (CMP-14 to CMP-16); format: JSON object, UTF-8, built on request from the headers and manifests; read only; compat: Minor: add an optional field. Major: change the meaning of a field.; limits: at most 10000 file entries; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | runs[].run_id | string | none | RUN-... | true | run |
  | runs[].run_start_utc_us | int64 | us | as SCH-01 | true | start of the run |
  | runs[].run_end_utc_us | int64 | us | as SCH-01 or null | true | end of the run, null while open |
  | runs[].files[] | array of {path, bytes, sha256, state} | mixed | at most 10000 entries in all | true | files available for download with their size and checksum |
- **SCH-26 storage_status** v1.0 (CMP-14 to CMP-15 and CMP-19); format: JSON object, UTF-8, sent on every change of state and once per scan; compat: Minor: add an optional field or an enum value at the end. Major: change the meaning of a state or a unit.; limits: at most 512 bytes; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | report_state | enum | none | saving | degraded | stopped | closed | idle | true | state of the report writer: degraded after a write failure, stopped when no space remains (ERR-44, ERR-46) |
  | history_state | enum | none | running | reduced | restarted | empty_start | disk_guard_failed | true | state of the history store reported by SPEC-16 (ERR-40 to ERR-43) |
  | pending_scans | int | count | 0 to 10 (PAR-174) | true | scans held in the pending buffer |
  | free_space_gb | float | GB | 0 to 64 | true | free space on the card at the last check |
  | last_flush_utc_us | int64 | us | as SCH-01 or null | true | UTC stamp of the last flushed scan |

## 4. Parameters
| PAR | Name | Value | Unit | Range | Provenance | Critical | Rationale and sensitivity |
|---|---|---|---|---|---|---|---|
| PAR-162 | report_row_size | 200 | bytes | 150 to 300 bytes | propuesto | false | Average size of one channel row of the report in the comma-separated line format of SCH-24 (28 columns of about 7 characters); far below the 650 bytes of the JSON record, because the constant fields go in the scan line. Sensitivity: At 300 bytes the daily volume is 53 % larger (about 0.9 GB). (serves REQ-62, REQ-30; hw_check RB-30) |
| PAR-163 | segment_length | 3600 | s | 900 to 21600 s | propuesto | false | A new report segment file is opened every hour (600 scans, 25 MB): short enough that one corrupt file loses little, long enough to keep the number of files per 30 days at 720. Sensitivity: Longer segments lose more on a corrupt file; shorter ones multiply the files and the manifest. (serves REQ-62, REQ-73; hw_check RB-30) |
| PAR-164 | flush_every_scans | 1 | count | 1 to 1 count | derivado: REQ-73 'save its results to disk as they are produced': one scan is one result set, flush after each: 1 scan | true | The report is flushed to the card after every scan, so a power loss costs at most the scan that was being built: all results produced before the interruption are in the file (REQ-73, AC-73). Sensitivity: Flushing every 10 scans would lose up to 10 scans (60 s) on a power loss and fail AC-73. (serves REQ-73; hw_check RB-31) |
| PAR-165 | progress_update_interval | 60 | s | 10 to 300 s | propuesto | false | The progress file (last scan time and scan count) is rewritten every minute, so an interrupted run can be closed with an end time within one minute of the interruption. Sensitivity: A longer interval makes the execution time of an interrupted run less exact. (serves REQ-62, REQ-73; hw_check n/a: one small atomic file write per interval) |
| PAR-166 | free_space_floor_fraction | 0.20 | dimensionless | 0.10 to 0.30 dimensionless | derivado: storage planning margin 20 % of parameter-rules section 4 | false | Share of the card kept free: the 20 % storage planning margin. Sensitivity: A smaller floor leaves less room for wear levelling and for a rotation to act. (serves REQ-62; hw_check RB-30) |
| PAR-167 | free_space_floor | 12.8 | GB | 6.4 to 19.2 GB | derivado: PAR-166 x 64 GB = 0.20 x 64 = 12.8 GB | false | Free space below which the oldest closed report segments are deleted. Sensitivity: Follows PAR-166 and the card size. (serves REQ-62; hw_check RB-30) |
| PAR-168 | report_retention_target | 30 | d | 30 to 68 d | derivado: 30 days = REQ-48 run; capacity (64 - 10 - 0.478 - 12.8) GB / 0.599 GB per day = 68.0 days | true | The package guarantees that at least the last 30 days of report are on the card before any rotation: the length of the continuous run of REQ-48; the card holds 68 days. Sensitivity: Below 30 days a 30-day run could not be reviewed whole; above 68 days rotation starts. (serves REQ-62, REQ-48; hw_check RB-30) |
| PAR-169 | scan_and_health_line_size | 1800 | bytes | 1000 to 3000 bytes | propuesto | false | Size of the scan line (stamp, gains and flags of three acquisitions, calibration, configuration hash) and the health line per scan: 1500 + 300 bytes. Sensitivity: A larger line adds to every scan. (serves REQ-62, REQ-29; hw_check RB-30) |
| PAR-170 | report_volume_per_day | 599.04 | MB | 599.04 to 599.04 MB | derivado: 86400 / 6 = 14400 scans; 199 x 200 + 1800 = 41600 B; 14400 x 41600 = 599,040,000 B = 599.04 MB | false | Report data written per day at the scan period of 6 s: 14,400 scans x (199 x 200 + 1800) bytes. Sensitivity: Follows PAR-40, PAR-162 and PAR-169. (serves REQ-62; hw_check RB-30) |
| PAR-171 | report_write_time_allocation | 0.05 | s | 0.01 to 0.5 s | propuesto | false | Time given to write and flush about 41.6 KB per scan. Sensitivity: Above 0.5 s the margin of the scan period is lost. (serves REQ-73; hw_check RB-31) |
| PAR-172 | write_retry_count | 3 | count | 1 to 5 count | propuesto | false | Attempts to write a scan before it is held in the pending buffer. Sensitivity: More attempts delay the next scan. (serves REQ-73; hw_check n/a: a retry count) |
| PAR-173 | write_retry_interval | 1 | s | 0.5 to 5 s | propuesto | false | Wait between write attempts. Sensitivity: As PAR-172. (serves REQ-73; hw_check n/a: a wait) |
| PAR-174 | pending_scans_max | 10 | count | 2 to 60 count | propuesto | false | Scans held in memory when writing fails: 10 scans (60 s, 0.42 MB); this is report data not yet saved, not a second copy of the history, and it is dropped, never written elsewhere. Sensitivity: A larger buffer rides out a longer card stall but holds more unsaved data. (serves REQ-73, REQ-31; hw_check n/a: 10 x 41.6 KB = 0.42 MB of memory) |
| PAR-175 | free_space_check_interval | 60 | s | 10 to 600 s | propuesto | false | Free space is checked once a minute and at each segment change. Sensitivity: At 600 s about 62 MB are written between checks, which is far below the floor. (serves REQ-62; hw_check n/a: one file-system query per interval) |
| PAR-176 | os_and_software_size | 10 | GB | 6 to 16 GB | propuesto | false | Space taken by the operating system, the runtime and the package: an assumption (no figure in a snapshot); the free-space floor protects the report if it is larger. Sensitivity: A larger value shortens the retention before rotation (each GB less is 1.7 days). (serves REQ-62; hw_check RB-30) |
| PAR-177 | report_header_max_size | 8192 | bytes | 4096 to 16384 bytes | propuesto | false | Largest size of the report header file (run identity, location text, configuration, calibration and reference identifiers, execution time): 8 KiB. Sensitivity: A smaller limit could refuse a header with long location texts. (serves REQ-62, REQ-70; hw_check n/a: a size bound) |

## 5. Hardware and resource fit
| RB | Resource | Demand (operation written out) | Capacity (HW, SRC) | Margin | Verdict |
|---|---|---|---|---|---|
| RB-30 | storage (final) | 30 days of report + operating system and software + calibration and validation records = 30 x 599.04 MB + 10 GB + 0.239 GB + 0.239 GB = 28.45 GB | 64 GB (64 GB card HW-08 (SRC-03-07)) | 55.5 % | fits |
| RB-31 | time (final) | report write time allocation PAR-171 (write and flush of about 41.6 KB) = 0.05 s | 1.2865 s (scan period 6 s less captures 1.8335 s, estimator 2.5 s, detector 0.2 s, comparator 0.01 s, record builder 0.15 s and history 0.02 s) | 96.1 % | unverified |
| RB-32 | storage (final) | data written per year x write amplification 10 = 0.599 GB x 365 x 10 = 2.19 TB | 1920 TB (derived endurance of the 64 GB card, 3840 TBW x 64 / 128 (HW-08, SRC-03-07)) | 99.9 % | fits |

## 6. Behaviour on errors
| ERR | Code | Condition | Response | Retries and limits | Final state |
|---|---|---|---|---|---|
| ERR-44 | E-RPT-001 | writing a scan to the report fails (write error, device busy) | retry; then keep the scan in the pending buffer; when the buffer holds PAR-174 scans drop the oldest and write a gap line (G, first and last scan_id lost) when writing resumes; set report_state degraded in SCH-26 | retries 3 every 1 s, none; limit: pending buffer of 10 scans (60 s) | report-degraded (monitoring continues) |
| ERR-45 | E-RPT-002 | free space on the card is below PAR-167 (12.8 GB) | delete the oldest closed segments of the oldest runs, never the open segment, until free space reaches the floor plus one segment; headers and manifests stay with state deleted | retries none; limit: never deletes the last PAR-168 = 30 days of report; if that would be needed see E-RPT-003 | rotating |
| ERR-46 | E-RPT-003 | free space is below the floor and no closed segment older than PAR-168 can be deleted | stop writing the report, keep measuring and the history; set report_state stopped in SCH-26; retry the check every PAR-175 | retries unbounded every 60 s, none; limit: until space is free | report-stopped (monitoring continues) |
| ERR-47 | E-RPT-004 | a closed segment fails its sha256 check, or the last line of a segment is cut | mark the segment corrupt or incomplete in the manifest, keep the file, never repair it; the new run starts a new segment | retries none; limit: per segment | segment-marked |
| ERR-48 | E-RPT-005 | a run is found open at start (power loss or crash) | close it: end = last_scan_utc_us of progress.json, execution_time from start to end, interrupted true; start a new run with a new run_id | retries none; limit: per start | previous-run-closed-interrupted |
| ERR-49 | E-RPT-006 | the location fields of the configuration are 'not configured' | write location 'not configured' and location_state not_configured; the report is saved | retries none; limit: until the user enters the location and starts a new run | report-without-location |

## 7. Verification hooks
- AC-18 (calibration records hold identifier, configuration, plane, source and validity, inspection, shared with SPEC-10), AC-62 (the four content items present in the saved report, inspection after a run), AC-70 (location in saved reports, inspection with the location entered before the run), AC-73 (all results produced before an interruption are in the report, test with power removed in the middle of a run), AC-74 (shortest accepted time, test, shared with SPEC-06): defined in the test spec (SPEC-24).
- Procedure tests: PRC-13 with a forced power cut (ERR-48), a deliberately corrupted segment (ERR-47), a card filled to the floor (ERR-45, ERR-46).
- hardware-qualification: latency of a 41.6 KB write with flush on the deployed card over 72 h (RB-31) and the free-space behaviour on the real card.

## 8. Worked check
- Per scan: 199 x 200 = 39,800; + 1800 = 41,600 B. Per day: 14,400 x 41,600 = 599,040,000 B = 599.04 MB. Per segment: 600 x 41,600 = 24,960,000 B = 24.96 MB. 30 days: 30 x 599.04 MB = 17.97 GB.
- Card: 17.97 + 10 + 0.478 = 28.45 GB; 1 - 28.45/64 = 55.5 % margin (>= 20 %).
- Retention before rotation: (64 - 10 - 0.478 - 12.8) = 40.72 GB; 40.72 / 0.599 = 68.0 days >= 30 days.
- Endurance: 0.599 x 365 = 218.6 GB per year; x 10 = 2.19 TB; against 1920 TB: 0.11 % per year.
- Time: 0.05 s of 1.2865 s (RB-31): margin 96.1 %, `unverified` until the latency test.
- Flush: 1 scan lost at most = 6 s of data on a power loss.

## 9. Decisions, provisional values and questions
- The report line format is a compact comma-separated format (a standard text format, readable by any spreadsheet) instead of the 650-byte JSON record: it cuts the daily volume from 2.9 GB to 0.6 GB.
- Logged candidates for the V2 presentation: C-26 what to do when the card is full (provisional: rotate the oldest report segments beyond 30 days, then stop writing while monitoring continues; the alternative is to stop monitoring so no result is lost); C-27 whether segments should be compressed after closing (provisional: no, fewest parts).
- Critical value PAR-164 (flush after every scan) is derived from REQ-73; PAR-168 (30 days) from REQ-48.

## 10. Digest (read by dependants)
- Published parameters: PAR-163 segment 3600 s; PAR-164 flush after every scan; PAR-167 free-space floor 12.8 GB; PAR-168 retention 30 days guaranteed; PAR-170 report volume 599.04 MB per day.
- Published schemas: SCH-23 report_header v1.0; SCH-24 report_lines v1.0 (S, C, H lines, intervals file); SCH-25 report_listing v1.0; SCH-26 storage_status v1.0 (report and history states).
- Constraints the dependants must respect: the report is the only monitoring data on disk; SPEC-18 reads it only through SCH-25 and offers it for download without a login; the history store never reads it back; the calibration and validation files are never deleted by this module; a run closed by recovery is marked interrupted; `report_state` and `history_state` of SCH-26 are the flags that SPEC-17, SPEC-18 and SPEC-19 may show.
