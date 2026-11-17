# SPEC-16 — Volatile history store
Kind: interface · Class: storage · Status: done
Depends on: SPEC-02 (memory capacity); SPEC-14 (stores records of this schema) · Ctx 02 refs: DEC-21, CMP-13

## 1. What this module must satisfy
- REQ-31 (restriction): "The system shall not save the real-time monitoring records to disk." —   
  - AC-31: metric "real-time monitoring records saved to disk outside the screening report"; <= 0 count; method inspection; condition "disk of the node after a field run"
- REQ-39 (funcional): "If the median noise floor shifts by more than 6 dB over 24 h, then the system shall raise a noise-floor-drift alert." — > 6 dB
  - AC-39: metric "number of noise-floor-drift alerts not raised when the median shifts by more than 6 dB over 24 h"; <= 0 count; method test; condition "simulated noise-floor shift"
- REQ-41 (funcional): "The system shall provide a web view of channel power by frequency and time." —   
  - AC-41: metric "the web view of channel power by frequency and time is available"; >= 1 count; method demonstration; condition "field run data"
- REQ-43 (funcional): "The system shall provide a web view of the power and duty cycle of selected stations over the last 24 h." — = 24 h
  - AC-43: metric "the web view of power and duty cycle of selected stations over 24 h is available"; >= 1 count; method demonstration; condition "field run data"
- CMP-13 "History store (volatile)" (software, Ctx 02): keep recent records in memory for the views and the drift alert; never written to disk; characteristics: keep recent records in memory for the views and the drift alert; never written to disk; closure criterion: "Parameters, schema and tests are specified in Ctx 03."
- OP-11 (open): History in volatile memory is lost on restart (Ctx02 warning W5): the views and the drift alert restart empty; the supervisor restart behaviour and the 24 h window must state this

## 2. Inputs, outputs and boundaries
- Inputs: SCH-18 `scan_header`, SCH-19 `channel_record` (199) and SCH-20 `health_record` of SPEC-14 for each scan; the spectrum SCH-12 of SPEC-10 for the latest scan; SCH-01 for the clock.
- Outputs (read only): SCH-21 `history_bins_response` to the web service CMP-16 (SPEC-18); SCH-22 `history_series_response` (per-scan series and latest scan) to the alert engine CMP-15 (SPEC-17) and to the web service.
- What this module does not do: it never writes a monitoring record to disk (REQ-31; the screening report is written by SPEC-15); it does not keep calibration or validation records (SPEC-10, SPEC-11 files); it does not decide alerts or draw views; it does not rebuild its content after a restart (the history is lost, OP-11).

## 3. Method
Family (Ctx 02 DEC-21, option ST2): volatile in-memory history, report and calibration records as files, configuration as data.

What is kept. Not every record is kept for 31 days: no view or alert needs that. The store keeps, per channel, one-minute bins (PAR-152 = 60 s, about 10 scans) over the window PAR-151 = 744 h, one entry per scan in a series, and the latest complete scan:
- Bin (PAR-154 = 24 bytes): scans, released, occupied, free, uncertain, assigned-free and unassigned-occupied counts (seven counters of 2 bytes), mean and maximum released power (float32 each), the most frequent withheld reason (1 byte) and 1 pad byte. Power enters a bin only when released (REQ-45); a bin with no released value holds null and the reason.
- Series entry (PAR-155 = 28 bytes): UTC stamp, median noise floor, overflow count, dropped-frame count, records published, state flags: input of the noise-floor-drift alert (REQ-39) and of the node status view (REQ-44).
- Latest scan: header, 199 records, spectrum, health (0.22 MB): the current spectrum with channel markers (REQ-42) and the node status.
Window length: 744 h = 720 h (the largest 'silent on-air hours', PAR-23 of SPEC-06) + 24 h of earlier duty cycle for 'previously above 90 %' (REQ-34); it also covers the 24 h views (PAR-161, REQ-43) and the 24 h drift comparison (REQ-39). Bins per channel PAR-153 = 744 x 3600 / 60 = 44,640; series length PAR-156 = 744 x 3600 / 6 = 446,400.

Update (PRC-12). Each scan adds 199 bin updates (the floor of the scan UTC time over the bin length selects the bin) and one series entry; ring buffers overwrite the oldest slot, so memory is constant.

Reads. The views ask for bins of selected channels, a span and a resolution (a multiple of 60 s); the response is capped at 2000 bins per channel and 40,000 in all, so a 24 h map of all 199 channels is asked at 10 min (144 bins x 199 = 28,656 bins); at 5 min it would be 57,312 and is refused. Duty cycle of a selected station over 24 h = 100 x sum n_occupied / (sum n_occupied + sum n_free) over its bins (REQ-43).

No disk writes (REQ-31, AC-31). The store keeps data in memory only. To make sure the operating system does not write memory to the card: swap space PAR-157 = 0 (no swap file, partition or compressed device backed by the card) and core dumps off, PAR-158 = 0; both are checked at start (ERR-43 refuses to start monitoring otherwise); logs hold counts and codes, never record content; temporary files are in memory-backed storage. The files the package writes are only the screening report (SPEC-15), the calibration and validation records (SPEC-10, SPEC-11) and the configuration the operator edits (SPEC-06).

History after a restart (OP-11, warning W5). The history is empty at each start (ERR-42); `history_start_utc_us` tells the views and alerts from when data exist. The silence alert and the drift alert report insufficient history until their window has filled; this follows the answer to Q-02-02 (history in volatile memory, only the report persisted).

Edges: allocation failure shortens the window by halves down to 48 h (ERR-40); a clock step clears the history (ERR-41).

State table:
| State | Event | Action | Next state |
|---|---|---|---|
| stopped | start, guard passes | allocate, start empty | running (history-empty-start) |
| stopped | start, swap or core dump found | refuse (ERR-43) | disk-guard-failed |
| running | scan published | update bins and series | running |
| running | clock step | clear (ERR-41) | running (restarted) |

### Items of this module
- **PRC-12 update_history** (software) — add each published scan to the minute bins and the per-scan series in memory and keep the latest scan, never writing monitoring records to disk. Trigger: each scan, when SCH-18, SCH-19 and SCH-20 of the scan are published. Duration: 0.02 s. Acceptance: 0 monitoring records written to disk (AC-31). Outputs: SCH-21, SCH-22. Failure exits: ERR-40, ERR-41, ERR-42, ERR-43. Reproducibility: n/a: not site-dependent.
  1. at service start check that swap space is PAR-157 = 0 and the core dump limit is PAR-158 = 0; otherwise refuse to start the history and the monitoring (ERR-43) [pars: PAR-157, PAR-158] — expected: guard passed
  2. allocate the bins (PAR-153 per channel of PAR-154 bytes) and the series (PAR-156 of PAR-155 bytes) within PAR-159; on failure shorten the window by halves until it fits (ERR-40) [pars: PAR-153, PAR-154, PAR-155, PAR-156, PAR-159] — expected: memory allocated
  3. for each channel record find the bin of its scan start (floor(utc / PAR-152)); add 1 to n_scans and to n_occupied, n_free or n_uncertain, to n_assigned_free or n_unassigned_occupied by the comparison, and, when the power is released, to n_released and to the running mean and maximum of the released power; remember the most frequent withheld reason [pars: PAR-152] — expected: bins updated
  4. append the entry of the series (stamp, median noise floor, counts from the health record, states) and replace the latest scan [pars: PAR-155] — expected: series and latest scan updated
  5. drop the bins and series entries older than PAR-151 (ring buffers: the oldest slot is overwritten) [pars: PAR-151] — expected: memory constant
  6. if the UTC stamp moves back by more than one bin or forward by more than the window, clear the history, set history_start_utc_us to the new time and record it (ERR-41) [pars: PAR-152, PAR-151] — expected: history continuous or restarted
- **SCH-21 history_bins_response** v1.0 (CMP-13 to CMP-16); format: JSON object, UTF-8; the answer to a query with channels (1 to 199), from_utc_us, to_utc_us and resolution_s (a multiple of PAR-152); read only; compat: Minor: add an optional field. Major: change a unit, the meaning of a count or the bin definition.; limits: response at most 40000 bins; 1 query at a time per client; retention: {"value":744,"unit":"h"}
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | history_start_utc_us | int64 | us | as SCH-01 | true | time the history started (process start or clear): earlier time is not available (OP-11) |
  | bin_s | int | s | 60 to 3600 | true | length of the returned bins |
  | channels[].channel | int | none | 1 to 199 | true | channel |
  | channels[].bins[] | array of {start_utc_us, mean_power_dbm or null, max_power_dbm or null, n_scans, n_released, n_occupied, n_free, n_uncertain, n_assigned_free, n_unassigned_occupied, withheld_reason} | mixed | at most 2000 bins per channel and 40000 in all | true | aggregated history; power only from released values (REQ-45); a bin with no released value shows null and the most frequent withheld reason |
- **SCH-22 history_series_response** v1.1 (CMP-13 to CMP-15); format: JSON object, UTF-8; the per-scan series or the latest scan; read only; an optional time-range request (from_utc_us, to_utc_us) selects the series entries returned; compat: Minor: add an optional field. Major: change a unit or the meaning of a field.; limits: at most 446400 series entries without a range request and at most 20000 entries with one; one latest scan of about 0.23 MB; retention: {"value":744,"unit":"h"}
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | request.from_utc_us | int64 | us | as SCH-01 | false | added in v1.1: first UTC stamp wanted; absent means the start of the history |
  | request.to_utc_us | int64 | us | as SCH-01, not before from_utc_us | false | added in v1.1: last UTC stamp wanted; absent means the latest scan; a range request returns at most 20000 entries (33.3 h of scans at 6 s) and the oldest are dropped first |
  | history_start_utc_us | int64 | us | as SCH-01 | true | time the history started |
  | series[] | array of {utc_us, noise_floor_median_dbm or null, overflow_count, dropped_frame_count, records_published, calibration_state, sync_state} | mixed | at most 446400 entries | true | per-scan series for the drift alert, the node status and the sensor-offline alert |
  | latest_scan | object | mixed | SCH-18 header, 199 SCH-19 records, SCH-12 spectrum, SCH-20 health of the latest scan, or null | true | latest complete scan for the spectrum and status views (REQ-42, REQ-44) |

## 4. Parameters
| PAR | Name | Value | Unit | Range | Provenance | Critical | Rationale and sensitivity |
|---|---|---|---|---|---|---|---|
| PAR-151 | history_window | 744 | h | 48 to 744 h | derivado: 720 h (PAR-23) + 24 h = 744 h | true | Length of the volatile history: the longest value of 'silent on-air hours' the configuration accepts (720 h, PAR-23 of SPEC-06) plus 24 h of earlier duty cycle that the silence alert needs ('previously above 90 %'), which also covers the 24 h views and the 24 h drift check. Sensitivity: A shorter window cuts the largest silent hours the alert can evaluate; at 48 h the 24 h views and drift still work. (serves REQ-31, REQ-34, REQ-39, REQ-41, REQ-43; hw_check RB-28) |
| PAR-152 | bin_length | 60 | s | 10 to 300 s | propuesto | false | Time resolution of the stored history: one-minute bins of 10 scans; the views of REQ-41 and REQ-43 need no finer resolution and the memory stays small. Sensitivity: A longer bin shrinks the memory but blurs the time axis; a shorter one (6 s = one scan) multiplies the memory by 10. (serves REQ-41, REQ-43; hw_check RB-28) |
| PAR-153 | bins_per_channel | 44640 | count | 44640 to 44640 count | derivado: 744 h x 3600 s / 60 s = 44640 | false | Bins held per channel: the window divided by the bin length. Sensitivity: Follows PAR-151 and PAR-152. (serves REQ-31, REQ-43; hw_check RB-28) |
| PAR-154 | bin_record_size | 24 | bytes | 24 to 24 bytes | derivado: 7 x 2 + 2 x 4 + 1 + 1 = 24 bytes | false | Size of one bin: seven counters of 2 bytes (scans, released, occupied, free, uncertain, assigned-free, unassigned-occupied), mean and maximum released power as float32, one byte for the most frequent withheld reason and one pad byte: 14 + 8 + 2 = 24. Sensitivity: A larger bin raises the memory in proportion. (serves REQ-31, REQ-45; hw_check RB-28) |
| PAR-155 | scan_series_entry_size | 28 | bytes | 28 to 28 bytes | derivado: 8 + 4 + 4 + 4 + 4 + 4 = 28 bytes | false | Size of one entry of the per-scan series (UTC stamp 8, median noise floor 4, overflow count 4, dropped-frame count 4, records published 4, state flags 4). Sensitivity: Follows the fields kept for the drift alert and the node-status view. (serves REQ-39, REQ-44; hw_check RB-28) |
| PAR-156 | series_length | 446400 | count | 446400 to 446400 count | derivado: 744 h x 3600 s / 6 s = 446400 | false | Entries of the per-scan series: one per scan over the window at the scan period of 6 s. Sensitivity: Follows PAR-151 and PAR-40. (serves REQ-39, REQ-44; hw_check RB-28) |
| PAR-157 | swap_space | 0 | MB | 0 to 0 MB | derivado: REQ-31 forbids saving real-time monitoring records to disk; a swap area on disk would do so: size 0 | true | No swap area (file, partition or compressed device backed by the storage medium) may exist, so memory pages holding history are never written to the disk (REQ-31). Sensitivity: Any swap on the card could hold monitoring records and breaks AC-31. (serves REQ-31; hw_check n/a: a system setting) |
| PAR-158 | core_dump_limit | 0 | bytes | 0 to 0 bytes | derivado: REQ-31: no monitoring record on disk; a core file would hold the history: limit 0 | true | Core dumps are disabled so a crash does not write the memory (and the history) to disk. Sensitivity: A core dump would write records to disk. (serves REQ-31; hw_check n/a: a system setting) |
| PAR-159 | history_memory_cap | 512 | MB | 256 to 1024 MB | propuesto | false | Upper bound of the memory the history may take: 512 MB, 2.3 times the 225.9 MB of the full window and 6.4 % of the 8 GB board. Sensitivity: Below 226 MB the window must be shortened (E-HIS-001); above 1024 MB the other modules lose memory margin. (serves REQ-31; hw_check RB-28) |
| PAR-160 | history_update_time | 0.02 | s | 0.005 to 0.2 s | propuesto | false | Time given to add a scan to the bins and the series (199 bin updates and one series entry). Sensitivity: Above 0.2 s the margin of the scan period shrinks. (serves REQ-01; hw_check RB-29) |
| PAR-161 | view_span_default | 24 | h | 24 to 24 h | declarado | true | Span of the time views: the last 24 hours. Sensitivity: A shorter default would fail AC-43. (serves REQ-43, REQ-41; hw_check n/a: a view span) |

## 5. Hardware and resource fit
| RB | Resource | Demand (operation written out) | Capacity (HW, SRC) | Margin | Verdict |
|---|---|---|---|---|---|
| RB-28 | memory (final) | minute bins + per-scan series + latest scan = 199 x 44640 x 24 B + 446400 x 28 B + (208896 + 9828) B = 225.9 MB | 8000 MB (8 GB option of HW-02 (SRC-03-01); the cap of PAR-159 is 512 MB) | 97.2 % | fits |
| RB-29 | time (final) | history update time allocation PAR-160 = 0.02 s | 1.3065 s (scan period 6 s less captures 1.8335 s, estimator 2.5 s, detector 0.2 s, comparator 0.01 s and record builder 0.15 s) | 98.5 % | fits |

## 6. Behaviour on errors
| ERR | Code | Condition | Response | Retries and limits | Final state |
|---|---|---|---|---|---|
| ERR-40 | E-HIS-001 | the memory for the full window cannot be allocated within PAR-159 | halve the window until it fits and publish the actual window in history_start_utc_us and series length; the alerts that need a longer history report insufficient history | retries none; limit: minimum window 48 h (range of PAR-151); below it the history does not start | history-reduced |
| ERR-41 | E-HIS-002 | the UTC stamp of a scan is more than one bin earlier than the previous scan, or more than the window later | clear the bins and the series, set history_start_utc_us to the new time | retries none; limit: per event | history-restarted |
| ERR-42 | E-HIS-003 | the process starts or restarts: the history is empty (volatile memory only, OP-11) | start empty; publish history_start_utc_us; the views show the start time and the alerts that need a longer history (silence beyond the elapsed hours, drift before 24 h) report insufficient history instead of an answer | retries none; limit: until the window has filled | history-empty-start |
| ERR-43 | E-HIS-004 | a swap area is active or core dumps are enabled at start (REQ-31 could be broken) | do not start the monitoring and the history; publish the health record with the flag disk_guard_failed through the supervisor; the operator fixes the system setting | retries none; limit: until the guard passes | disk-guard-failed (not monitoring) |

## 7. Verification hooks
- AC-31 (monitoring records saved to disk outside the screening report <= 0, inspection of the disk after a field run, including swap, core files and logs), AC-39 (drift alert test, series input, shared with SPEC-17), AC-41 and AC-43 (views available, demonstration, shared with SPEC-18): defined in the test spec (SPEC-24).
- Procedure test: start the node with a swap area active and check that ERR-43 refuses; restart the node and check that history_start_utc_us is the new start and the series has no earlier entry.
- hardware-qualification: memory use of the process after 24 h of scans against RB-28, and absence of any record content on the card (file system scan) after the 72 h field run.

## 8. Worked check
- Bins: 44,640 per channel x 199 = 8,883,360 bins x 24 B = 213,200,640 B = 213.2 MB.
- Series: 446,400 x 28 B = 12,499,200 B = 12.5 MB.
- Latest scan: 208,896 + 9,828 = 218,724 B = 0.22 MB.
- Total: 213,200,640 + 12,499,200 + 218,724 = 225,918,564 B = 225.9 MB, 2.8 % of 8000 MB (margin 97.2 %) and 44 % of the 512 MB cap (margin 55.9 %); the provisional row RB-04 (1480 MB) is replaced by this design.
- Time: 0.02 s of 1.3065 s (RB-29): margin 98.5 %.
- Window: 720 + 24 = 744 h; 744 x 60 = 44,640 bins; 744 x 600 = 446,400 scans.

## 9. Decisions, provisional values and questions
- The store keeps aggregates, not raw records: a design choice with one alternative (keep 25 h of compact raw records, 74.5 MB), rejected because the silence alert needs up to 744 h and no view needs raw records.
- Critical values: PAR-151 (derived), PAR-157 and PAR-158 (derived from REQ-31). Logged candidate for the V2 presentation: C-25 a warm start that rebuilds the history from the saved screening report after a restart (provisional: no, following the accepted warning W5 and Q-02-02; it would be possible only if SPEC-15 keeps the needed records in the report).
- OP-11 is closed by the explicit start state and the insufficient-history reports (ERR-42).
- Reopened once while SPEC-17 was in progress: SCH-22 v1.0 returned the whole series, so the alert engine could not read the two 60-minute windows of the drift check (REQ-39) without a copy of up to 446,400 entries each minute. v1.1 adds an optional time-range request (minor change: additive optional field). No parameter, budget row or error code of this module changed; the series memory (RB-28) is the same. Dependants done at the time: none read SCH-22 (no-op-confirmed).

## 10. Digest (read by dependants)
- Published parameters: PAR-151 history window 744 h; PAR-152 bin length 60 s; PAR-153 44,640 bins per channel; PAR-156 series length 446,400; PAR-157 swap 0 MB; PAR-158 core dumps 0; PAR-161 default view span 24 h.
- Published schemas: SCH-21 history_bins_response v1.0; SCH-22 history_series_response v1.1 (adds the optional time-range request from_utc_us, to_utc_us, at most 20000 entries per range request).
- Constraints the dependants must respect: the store is read only for them and never writes to disk; the history starts empty at each restart and exposes `history_start_utc_us`; data older than 744 h do not exist; a view or alert asking for more history than exists must say 'insufficient history'; power in a bin comes only from released values; a query returns at most 2000 bins per channel and 40,000 in all; the operating system must have no swap and no core dumps; SPEC-15 does not read the report back into the history.
