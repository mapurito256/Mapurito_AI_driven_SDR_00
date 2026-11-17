# SPEC-08 — Sweep strategy and acquisition service (stepped captures, gains, loss detection)
Kind: algorithm · Class: sweep-strategy · Status: done
Depends on: SPEC-01 (sample-rate limits, gain stages, retune time); SPEC-02 (USB throughput and CPU); SPEC-03 (antenna port and received level range); SPEC-06 (channel list and run time come from configuration); SPEC-07 (each scan is stamped in UTC) · Ctx 02 refs: DEC-18, DEC-20, CMP-07

## 1. What this module must satisfy
- LIM-03 (sdr): receiver supported sample rate <= 20 Msps (techo, derivado) — cita "supported sample rates: 2 Msps to 20 Msps (quadrature)" [SRC-11]
- LIM-06 (sdr): receiver LNA gain, upper edge <= 40 dB (techo, derivado) — cita "LNA (0-40 dB, 8 dB steps)" [STM-236]
- LIM-07 (sdr): receiver RF amplifier gain <= 14 dB (techo, derivado) — cita "RF amplifier (AMP, 0/14 dB, fixed step)" [STM-236]
- REQ-01 (funcional): "The system shall complete a full-band scan of all channels of the FM Technical Plan with a scan period of at most 10 s." — <= 10 s
  - AC-01: metric "interval between consecutive full-band scan start timestamps (maximum over the run)"; <= 10 s; method test; condition "over a declared run in the deployment configuration; an interval interrupted by a recorded watchdog restart is excluded"
- REQ-02 (funcional): "The system shall evaluate, in every full-band scan, every channel of the FM Technical Plan, from channel 1 at 88.1 MHz to channel 199 at 107.9 MHz, spaced 100 kHz apart." — <= 107.9 MHz
  - AC-02: metric "share of full-band scans that carry a record for every channel of the FM Technical Plan"; >= 100 %; method inspection; condition "capture and scan plan declared for the deployment configuration; channels 1 to 199"
- REQ-22 (restriction): "The system shall not use automatic gain control." —   
  - AC-22: metric "number of acquisitions made with automatic gain control enabled"; <= 0 count; method inspection; condition "configuration record of each acquisition"
- REQ-23 (funcional): "The system shall record the individual gain settings and the amplifier state with each acquisition." —   
  - AC-23: metric "share of acquisitions whose record holds the gain settings and the amplifier state"; >= 100 %; method inspection; condition "saved screening reports"
- REQ-24 (funcional): "If any retained raw sample of a capture is at converter full scale, then the system shall flag the affected records as clipped and shall not release their power values." —   
  - AC-24: metric "number of power values released from a capture with a full-scale sample"; <= 0 count; method test; condition "fault injection with a full-scale signal"
- REQ-25 (funcional): "If a receive overflow or a dropped frame occurs during a full-band scan, then the system shall flag the records of that scan, shall not release their power values and shall release their occupancy states as Uncertain." —   
  - AC-25: metric "number of power values released, and of occupancy states released other than Uncertain, in scans with an overflow or a dropped frame"; <= 0 count; method test; condition "fault injection: throttled host, paused subscriber"
- REQ-26 (funcional): "The system shall detect and count the frames of the acquisition stream that are lost." —   
  - AC-26: metric "share of injected frame losses counted as dropped frames"; >= 100 %; method test; condition "fault injection: paused subscriber"
- REQ-57 (no-funcional): "The system shall sustain acquisition at the deployed sample rate without receive overflow and without dropped frames." —   
  - AC-57: metric "sample loss and host-buffer overrun events in a continuous run at the deployed sample rate"; <= 0 count; method test; condition "60 s bench run and the field run, as in the bench bring-up"
- CMP-07 "Acquisition service" (software, Ctx 02): stream I/Q from the SDR in stepped captures, detect and count lost frames, overflow and full-scale samples, record gain settings; characteristics: stream I/Q from the SDR in stepped captures, detect and count lost frames, overflow and full-scale samples, record gain settings; closure criterion: "Parameters, schema and tests are specified in Ctx 03."
- OP-13 (open): HackRF gain stages are not in any snapshot (SRC-03-08: 'not stated'): the step sizes and the range of the baseband gain are unverified; the gain values of SPEC-08 are multiples of 8 dB (LNA) and 2 dB (baseband) as a starting assumption, to be confirmed by the dynamic-range characterization of SPEC-10

## 2. Inputs, outputs and boundaries
- Inputs: the SDR HW-01 over the USB cable HW-09 into the board HW-02; the channel plan (channels 1 to 199, centres 88.1 + 0.1 (k - 1) MHz, REQ-02, ENV-05); the integration width 256 kHz (LIM-08, REQ-69); SCH-01 `time_status` of SPEC-07; the active configuration SCH-02 of SPEC-06 (only its validity state: no measurement setting is read from it).
- Outputs: SCH-05 `capture_block` (three per scan, to the estimator CMP-08 of SPEC-09); SCH-06 `acquisition_counters` (one per scan, to the record builder CMP-12 of SPEC-14).
- What this module does not do: it does not estimate spectra or power (SPEC-09), apply the calibration (SPEC-10), decide occupancy (SPEC-12) or restart processes (SPEC-19 owns the supervisor and the state table; the codes E-ACQ-001 to E-ACQ-005 below belong to this module's capture boundary and are listed in that table); it does not use automatic gain control (REQ-22); it does not use a firmware-driven continuous sweep (beyond-MVP of Ctx 02, DEC-18 chose stepped captures).

## 3. Method
Family (Ctx 02 DEC-18, W2): stepped captures of contiguous spans, each processed by the estimator.

Span to cover. The lowest channel window starts at 88.1 - 0.128 = 87.972 MHz and the highest ends at 107.9 + 0.128 = 108.028 MHz (window half-width 256 kHz / 2 = 0.128 MHz): span = 108.028 - 87.972 = 20.056 MHz.

Choice of sample rate (PAR-25), candidates by `parameter-rules.md` section 2 (metric: AC-57 zero losses, AC-01 scan interval at most 10 s):
| Sample rate | Usable band (x 0.8) | Steps | USB payload | Estimator load (4096-point, 50 % overlap) | Verdict |
|---|---|---|---|---|---|
| 20 Msps (LIM-03 limit) | 16 MHz | 2 | 40 MB/s | 2.4 Gflop/s | meets AC-01; highest load, unverified on this board (RB-01) |
| 16 Msps | 12.8 MHz | 2 | 32 MB/s | 1.9 Gflop/s | meets AC-01; no gain over 10 Msps in steps |
| 10 Msps | 8 MHz | 3 | 20 MB/s | 1.2 Gflop/s | meets AC-01 (scan time 1.83 s of 6 s); lowest load; chosen |
Both 20 and 10 Msps meet the AC; the cheapest that meets them with margin is 10 Msps.

Steps. Usable band per step PAR-27 = 10 x 0.8 = 8 MHz; the advance between steps is 8 - PAR-29 (0.5) = 7.5 MHz, where the overlap 0.5 MHz is at least window (0.256) plus two guards of PAR-28 (0.1): 0.456 MHz. Step count PAR-30 = ceil((20.056 + 0.5)/7.5) = 3. Centres PAR-31 90.25, PAR-32 97.75, PAR-33 105.25 MHz, so the usable bands are [86.25, 94.25], [93.75, 101.75], [101.25, 109.25] MHz. Every window lies inside a band with the guard; the coverage margin is 87.972 - 86.25 = 1.722 MHz below and 109.25 - 108.028 = 1.222 MHz above.

Channel to step map. Step 1 measures channels 1 to PAR-34 = 60 (88.1 to 94.0 MHz), step 2 channels 61 to PAR-35 = 135 (94.1 to 101.5 MHz), step 3 channels 136 to 199 (101.6 to 107.9 MHz): 60 + 75 + 64 = 199 channels, each exactly once. The condition is: centre + 0.128 <= upper band edge - 0.1 and centre - 0.128 >= lower band edge + 0.1, derived in PAR-34 and PAR-35. The LO of each step sits between two channel centres so the DC spike of the SDR (zero-IF) falls in two channel windows: channels 22 and 23 (90.2 and 90.3 MHz) in step 1, channels 77 and 78 (97.7 and 97.8 MHz) in step 2, channels 172 and 173 (105.2 and 105.3 MHz) in step 3; SPEC-09 treats them.

Timing. Each step: settle PAR-36 = 0.1 s, then PAR-38 = 39 frames of PAR-37 = 131072 samples, a dwell of 39 x 131072 / 10e6 = 0.5112 s (frame period PAR-52 = 13.1072 ms). Active time per scan = 3 x (0.1 + 0.5112) = 1.8336 s. The scan starts every PAR-40 = 6 s on the monotonic clock. If a scan overruns, the next starts at once (no catch-up); a scan above PAR-41 = 7 s is flagged late.

Gains (REQ-22, REQ-23). Fixed: front-end amplifier PAR-42 = 0 dB, first stage PAR-43 = 16 dB, baseband PAR-44 = 16 dB; there is no gain loop. Each capture records the gains and `agc_enabled = false`. The gain step sizes are not in a snapshot (OP-13); the values are multiples of 8 dB and 2 dB as an assumption confirmed in SPEC-10.

Data format. Frames are interleaved signed 8-bit I then Q (LIM-04, 8 bit). Full scale is the code -128 or +127 after conversion to signed form; the format convention of the driver is not in a snapshot and is checked by the hardware-qualification test (a deliberately overdriven input must give clip_count above 0).

Loss detection (REQ-25, REQ-26). Two independent checks per capture: (1) every overflow or transfer error reported by the transfer layer or the ring buffer is counted in `overflow_events`; (2) the frames received are counted and `dropped_frames = PAR-38 - frames received`. Any non-zero count flags the whole scan (REQ-25 reads 'the records of that scan'): all 199 channel records carry the flag, power values are withheld and occupancy is Uncertain. Losses inside the SDR before the host cannot be seen by the host and are bounded by the qualification test of AC-57.

Scan loop in pseudocode:
```text
every PAR-40 seconds (monotonic):
  scan_start = read SCH-01
  for step in 1..3:
    tune(centre[step]); wait PAR-36   (retry PAR-47 times at PAR-48 on failure)
    receive PAR-38 frames into the ring buffer (PAR-46 frames)
    clip_count = number of samples equal to -128 or +127
    dropped_frames = PAR-38 - frames_received
    publish SCH-05
  publish SCH-06
```

Per-sample operations. Clipping check: 2 comparisons per complex sample x 10e6 = 0.02 Gop/s (RB-13, `unverified` as every compute row on this board until the qualification test). The estimator load is in SPEC-09.

### Items of this module
- **PRC-03 scan_cycle** (software) — run one full-band scan of three stepped captures and publish the capture blocks and counters. Trigger: every PAR-40 (6 s) measured on the monotonic clock; the next scan starts at once when the previous one overran. Duration: 1.8335 s. Acceptance: scan interval between starts at most PAR-40 + lateness, never above 10 s (AC-01). Outputs: SCH-05, SCH-06. Failure exits: ERR-08, ERR-09, ERR-10, ERR-11, ERR-12. Reproducibility: the same PAR-25, PAR-31 to PAR-33 and PAR-42 to PAR-44 on every node; compared by the configuration listing of the calibration record (SPEC-10).
  1. read SCH-01 once and keep utc_us and sync_state as scan_start [pars: PAR-40] — expected: scan start stamped
  2. apply the fixed gains and confirm AGC is off [pars: PAR-42, PAR-43, PAR-44] — expected: agc_enabled false, gains recorded
  3. for step s of 1 to 3: set the centre frequency (PAR-31, PAR-32, PAR-33) and wait PAR-36; retry up to PAR-47 times at PAR-48 if the command fails [pars: PAR-31, PAR-32, PAR-33, PAR-36, PAR-47, PAR-48] — expected: tuned, or retune_failed true after the last retry
  4. receive PAR-38 frames of PAR-37 samples into the ring buffer of PAR-46 frames, counting overflow events and frames received [pars: PAR-37, PAR-38, PAR-46] — expected: 39 frames received
  5. count samples at full scale (-128 or +127) over the whole block and set clipped when the count reaches PAR-45 [pars: PAR-45] — expected: clip_count and clipped set
  6. set dropped_frames = PAR-38 - frames received and publish the block as SCH-05 to CMP-08 [pars: PAR-38] — expected: block published
  7. after step 3 publish SCH-06 with the counts and scan_late when the scan lasted more than PAR-41 [pars: PAR-41] — expected: counters published
- **SCH-05 capture_block** v1.0 (CMP-07 to CMP-08); format: in-memory block: a fixed header followed by PAR-38 frames of interleaved signed 8-bit I then Q samples (one byte each, no byte order); the header is a JSON-compatible record of the fields below; compat: Minor: add an optional header field. Major: change sample format, scaling, order of frames or the meaning or unit of a field.; limits: one block at most 39 x 262144 B = 10223616 B; 3 blocks per scan period; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | scan_id | int64 | count | 0 to 9223372036854775807, increments by 1 per scan | true | scan counter since service start |
  | step | int | count | 1 to 3 | true | step of the scan (PAR-30) |
  | centre_frequency_hz | float64 | Hz | 90250000, 97750000 or 105250000 | true | LO frequency requested (PAR-31 to PAR-33) |
  | sample_rate_sps | float64 | sps | PAR-25 (10000000) | true | complex sample rate |
  | frames | int | count | PAR-38 (39) | true | number of frames in the block |
  | scan_start_utc_us | int64 | us | as SCH-01 utc_us | true | UTC stamp of the scan start, read once at the start of step 1 from SCH-01 |
  | scan_start_sync_state | enum | none | synced | unsynced | stepped | true | sync_state of SCH-01 at that read |
  | rf_amp_db | float | dB | 0 to 14 | true | front-end amplifier gain applied (REQ-23) |
  | lna_db | float | dB | 0 to 40 | true | first-stage gain applied (REQ-23) |
  | baseband_db | float | dB | 0 to 40 | true | baseband gain applied (REQ-23) |
  | agc_enabled | bool | none | always false | true | automatic gain control state (REQ-22, AC-22) |
  | clip_count | int | count | 0 to 2 x 39 x 131072 | true | number of I or Q samples at full scale (-128 or +127) |
  | clipped | bool | none | true when clip_count >= PAR-45 | true | capture flagged clipped (REQ-24) |
  | dropped_frames | int | count | 0 to 39 | true | frames missing from the block (REQ-26) |
  | overflow_events | int | count | 0 to 1000000 | true | host buffer overflow or transfer error events during the capture (REQ-25) |
  | retune_failed | bool | none | true when PAR-47 attempts failed | true | the step was not measured |
  | monotonic_ns | int64 | ns | 0 to 9223372036854775807 | true | monotonic clock at the start of the first used sample |
- **SCH-06 acquisition_counters** v1.0 (CMP-07 to CMP-12); format: JSON object, UTF-8, one per scan; compat: Minor: add an optional field. Major: remove or change the meaning of a field.; limits: at most 512 bytes per message; 1 per scan period; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | scan_id | int64 | count | as SCH-05 | true | scan counter |
  | overflow_count | int | count | 0 to 1000000 | true | sum of overflow_events of the scan (REQ-27) |
  | dropped_frame_count | int | count | 0 to 117 | true | sum of dropped_frames of the scan (REQ-27) |
  | clipped_captures | int | count | 0 to 3 | true | number of captures flagged clipped |
  | retune_failures | int | count | 0 to 3 | true | number of steps not measured |
  | scan_late | bool | none | true when the scan lasted more than PAR-41 | true | scan flagged late |
  | scan_duration_s | float | s | 0 to 60 | true | wall time from scan start to the last capture end |
  | records_flag_scan | bool | none | true when overflow_count or dropped_frame_count is above 0 | true | every channel record of this scan is flagged and its power value withheld (REQ-25) |

## 4. Parameters
| PAR | Name | Value | Unit | Range | Provenance | Critical | Rationale and sensitivity |
|---|---|---|---|---|---|---|---|
| PAR-25 | sample_rate | 10 | Msps | 10 to 20 Msps | propuesto | true | Cheapest rate that meets the AC: 20, 16 and 10 Msps all cover the band and the 10 s scan with margin; 10 Msps needs 3 steps but halves the USB payload (20 MB/s) and the estimator load (1.2 Gflop/s) of 20 Msps (40 MB/s, 2.4 Gflop/s), and both are unverified on this board. LIM-03 caps the rate at 20 Msps. Sensitivity: At 20 Msps two steps suffice (usable band 16 MHz) but USB payload doubles and AC-57 gets harder; below 10 Msps more than 3 steps are needed and the scan time grows by 0.6 s per step. (serves REQ-57, REQ-01, REQ-02, LIM-03; hw_check RB-10) |
| PAR-26 | usable_bandwidth_fraction | 0.8 | dimensionless | 0.7 to 0.9 dimensionless | propuesto | false | Share of the complex sample rate assumed flat and free of alias; the analog filter roll-off of the SDR is not in any snapshot, so 0.8 is a conventional assumption checked by the calibration sweep of SPEC-10. Sensitivity: At 0.7 the usable band is 7 MHz and 3 steps still cover 20.056 MHz (21 MHz, margin 0.9 MHz); at 0.9 the band is 9 MHz. (serves REQ-02; hw_check n/a: a ratio used to derive PAR-27) |
| PAR-27 | usable_bandwidth | 8 | MHz | 7 to 9 MHz | derivado: PAR-25 x PAR-26 = 10 Msps x 0.8 = 8 MHz | false | Usable band of one step. Sensitivity: Follows PAR-26 and PAR-25. (serves REQ-02; hw_check n/a: derived width) |
| PAR-28 | band_edge_guard | 0.1 | MHz | 0.05 to 0.3 MHz | propuesto | false | Distance kept between the edge of a channel integration window and the edge of the usable band, so the roll-off does not enter the 256 kHz window. Sensitivity: A smaller guard puts the window nearer the roll-off; a larger one needs a larger overlap and may need a fourth step. (serves REQ-02, REQ-69; hw_check n/a: a frequency distance) |
| PAR-29 | step_overlap | 0.5 | MHz | 0.3 to 1 MHz | derivado: 256 kHz window + 2 x 0.1 MHz guard = 0.456 MHz, rounded up to 0.5 MHz | true | Overlap of the usable bands of two adjacent steps: at least the 256 kHz window plus the two guards (0.256 + 2 x 0.1 = 0.456 MHz), rounded up to 0.5 MHz, so every channel window fits wholly in one step. Sensitivity: Below 0.456 MHz a channel at a step boundary has no step in which its whole window is inside the guarded band. (serves REQ-02, REQ-69; hw_check n/a: a frequency distance) |
| PAR-30 | step_count | 3 | count | 3 to 3 count | derivado: span 107.9 + 0.128 - (88.1 - 0.128) = 20.056 MHz; step width PAR-27 less overlap gives advance 8 - 0.5 = 7.5 MHz; ceil((20.056 + 0.5)/7.5) = ceil(2.74) = 3 | true | Number of stepped captures per scan that cover every channel window. Sensitivity: Fewer than 3 leaves channels unmeasured at 10 Msps (AC-02); a fourth step only adds scan time. (serves REQ-02, REQ-01; hw_check RB-11) |
| PAR-31 | step1_centre_frequency | 90.25 | MHz | 90.25 to 90.25 MHz | propuesto | true | Centre of step 1: lower band edge 90.25 - 4 = 86.25 MHz, 1.722 MHz below the lowest window edge 87.972 MHz; placed between channel centres (90.2 and 90.3) so the DC spike of the SDR lies in only two windows instead of three. Sensitivity: A centre on a channel centre puts the DC spike in three windows. (serves REQ-02, REQ-09; hw_check n/a: a frequency) |
| PAR-32 | step2_centre_frequency | 97.75 | MHz | 97.75 to 97.75 MHz | derivado: 90.25 + (8 - 0.5) = 97.75 MHz | true | Centre of step 2 = step 1 centre + 7.5 MHz advance (PAR-27 - PAR-29); between channel centres 97.7 and 97.8. Sensitivity: As PAR-31. (serves REQ-02, REQ-09; hw_check n/a: a frequency) |
| PAR-33 | step3_centre_frequency | 105.25 | MHz | 105.25 to 105.25 MHz | derivado: 97.75 + 7.5 = 105.25 MHz | true | Centre of step 3 = step 2 centre + 7.5 MHz; upper band edge 109.25 MHz, 1.222 MHz above the highest window edge 108.028 MHz; between channel centres 105.2 and 105.3. Sensitivity: As PAR-31. (serves REQ-02, REQ-09; hw_check n/a: a frequency) |
| PAR-34 | step1_last_channel | 60 | count | 60 to 60 count | derivado: channel k centre 88.1 + 0.1 (k - 1); upper window edge centre + 0.128 <= step 1 upper edge 94.25 - guard 0.1 = 94.15 gives centre <= 94.022, k <= 60.2, k = 60 | true | Last channel measured in step 1: channel 60 (94.0 MHz) has its window upper edge 94.128 MHz <= 94.25 - 0.1 = 94.15 MHz; channel 61 (94.228 MHz upper edge) does not. Sensitivity: A larger value puts a window inside the guard of step 1. (serves REQ-02; hw_check n/a: a channel number) |
| PAR-35 | step2_last_channel | 135 | count | 135 to 135 count | derivado: centre + 0.128 <= 101.75 - 0.1 = 101.65 gives centre <= 101.522, k <= 135.2, k = 135 | true | Last channel measured in step 2: channel 135 (101.5 MHz) has upper window edge 101.628 <= 101.75 - 0.1 = 101.65 MHz; channel 136 does not and goes to step 3 (lower edge 101.472 >= 101.25 + 0.1 = 101.35 MHz). Sensitivity: As PAR-34. (serves REQ-02; hw_check n/a: a channel number) |
| PAR-36 | retune_settle | 0.1 | s | 0.05 to 0.5 s | propuesto | false | Time from the retune command until the first sample used; covers synthesizer lock and filter transient. The retune time of the SDR is not in any snapshot (SRC-03-08), so 0.1 s is an assumption confirmed by the transient measurement of the qualification test. Sensitivity: Too short includes a settling transient in the first samples (power error); too long wastes 0.1 s of each scan per extra 0.1 s. (serves REQ-01, REQ-09; hw_check RB-11) |
| PAR-37 | frame_samples | 131072 | count | 16384 to 524288 count | propuesto | false | Complex samples in one frame (one transfer block of 262144 bytes): a multiple of 2048 (half the transform length of SPEC-09) so the estimator never splits a segment across frames. Sensitivity: Larger frames delay loss detection granularity; smaller frames raise per-frame overhead. (serves REQ-26, REQ-57; hw_check RB-12) |
| PAR-38 | frames_per_dwell | 39 | count | 20 to 78 count | derivado: ceil(0.5 s x 10e6 sps / 131072) = ceil(38.15) = 39 frames | true | Whole number of frames in one capture: ceil(0.5 s x 10 Msps / 131072) = ceil(38.15) = 39, so a capture holds an integer number of frames and a loss is a whole number of frames. Sensitivity: Fewer frames shorten the averaging time of SPEC-09; more frames lengthen the scan time by 13.1 ms each. (serves REQ-26, REQ-01; hw_check RB-12) |
| PAR-39 | dwell | 0.5112 | s | 0.25 to 1.02 s | derivado: PAR-38 x PAR-37 / PAR-25 = 39 x 131072 / 10e6 = 0.51118 s | false | Duration of one capture. Sensitivity: Follows PAR-38 and PAR-25. (serves REQ-01; hw_check RB-11) |
| PAR-40 | scan_period | 6 | s | 3 to 7 s | propuesto | true | Interval between scan starts: 40 % below the 10 s of REQ-01 (margin rule 30 % allows up to 7 s); the active capture time is 1.8335 s so about 4.2 s remain for processing and the rest of the chain. Sensitivity: 7 s leaves the minimum margin; below 3 s the active time and processing no longer fit; the memory and report volume grow as the period shrinks (SPEC-15, SPEC-16). (serves REQ-01; hw_check RB-11) |
| PAR-41 | scan_late_threshold | 7 | s | 7 to 7 s | derivado: 10 s x (1 - 0.30 time margin) = 7 s | false | A scan that takes longer than 70 % of the REQ-01 limit is flagged late. Sensitivity: A larger threshold lets a scan approach the 10 s limit unflagged. (serves REQ-01; hw_check n/a: a comparison) |
| PAR-42 | rf_amp_gain | 0 | dB | 0 to 14 dB | propuesto | true | The front-end amplifier is off: strong FM transmitters near the site overload the front end (ENV-06) and the 8-bit converter (LIM-04) has little headroom. LIM-07 caps it at 14 dB. Sensitivity: 14 dB raises sensitivity by about 14 dB but makes clipping likely near transmitters. (serves REQ-22, REQ-23, LIM-07; hw_check n/a: a fixed setting) |
| PAR-43 | lna_gain | 16 | dB | 0 to 40 dB | propuesto | true | Fixed first-stage gain, a starting value (Ctx 00 SOL-02 keeps gain values as suggestions), a multiple of 8 dB as assumed step (OP-13); confirmed or changed by the dynamic-range characterization of SPEC-10. LIM-06 caps it at 40 dB. Sensitivity: Each 8 dB raises the converter level by 8 dB: clipping rate up, noise floor relative to the converter down. (serves REQ-22, REQ-23, LIM-06; hw_check n/a: a fixed setting) |
| PAR-44 | baseband_gain | 16 | dB | 0 to 40 dB | propuesto | true | Fixed baseband gain, a starting value and a multiple of 2 dB as assumed step (OP-13); total gain 0 + 16 + 16 = 32 dB; range ceiling 40 dB is an assumption, the device range is not in a snapshot. Sensitivity: As PAR-43 in steps of 2 dB. (serves REQ-22, REQ-23; hw_check n/a: a fixed setting) |
| PAR-45 | clip_sample_count_threshold | 1 | count | 1 to 1 count | derivado: REQ-24 'any retained raw sample' = at least 1 sample | true | REQ-24 flags a capture when any retained raw sample is at converter full scale: one sample is enough. Sensitivity: A higher count lets a clipped capture release power values, which AC-24 forbids. (serves REQ-24; hw_check RB-13) |
| PAR-46 | ring_buffer_frames | 64 | count | 16 to 256 count | propuesto | true | Frames the host ring buffer holds between the transfer thread and the estimator: 64 x 13.1 ms = 0.839 s of data, enough to ride out a processing stall of under 0.8 s without an overflow. Sensitivity: A smaller buffer overflows on a short stall (AC-25, AC-57); a larger one costs 262144 B per frame. (serves REQ-25, REQ-57; hw_check RB-12) |
| PAR-47 | retune_retry_max | 3 | count | 1 to 5 count | propuesto | false | Attempts to retune before a step is declared failed: 3 attempts at 0.1 s add at most 0.3 s to a scan. Sensitivity: More attempts delay the scan; fewer give up on a transient glitch. (serves REQ-02, REQ-01; hw_check RB-11) |
| PAR-48 | retune_retry_interval | 0.1 | s | 0.05 to 0.5 s | propuesto | false | Wait between retune attempts, equal to the settle time. Sensitivity: As PAR-47. (serves REQ-02, REQ-01; hw_check RB-11) |
| PAR-49 | device_reopen_max | 10 | count | 3 to 30 count | propuesto | false | Attempts to reopen the SDR after a USB error before the acquisition process stops and the supervisor restarts it (SPEC-19): 10 attempts at 1 s are 10 s, about 2 scan periods. Sensitivity: Fewer attempts hand over to the supervisor sooner; more delay the restart. (serves REQ-48, REQ-25; hw_check n/a: a retry count) |
| PAR-50 | device_reopen_interval | 1 | s | 0.5 to 5 s | propuesto | false | Wait between reopen attempts. Sensitivity: As PAR-49. (serves REQ-48; hw_check n/a: a wait) |
| PAR-51 | consecutive_flagged_scan_limit | 3 | count | 2 to 10 count | propuesto | false | After 3 consecutive scans flagged for overflow, dropped frames or retune failure the acquisition process is restarted by the supervisor: 3 scan periods (18 s), the same count as the sensor-offline rule of REQ-37. Sensitivity: A smaller limit restarts on isolated glitches; a larger one measures longer through a persistent fault. (serves REQ-25, REQ-48; hw_check n/a: a count) |
| PAR-52 | frame_period | 13.1072 | ms | 13.1072 to 13.1072 ms | derivado: PAR-37 / PAR-25 = 131072 / 10e6 = 13.1072 ms | false | Time one frame of PAR-37 samples takes at PAR-25. Sensitivity: Follows PAR-37 and PAR-25. (serves REQ-26; hw_check n/a: derived time) |

## 5. Hardware and resource fit
| RB | Resource | Demand (operation written out) | Capacity (HW, SRC) | Margin | Verdict |
|---|---|---|---|---|---|
| RB-10 | io-throughput (final) | PAR-25 sample rate x 2 bytes per complex sample = 10 Msps x 2 B = 20 MB/s | 60 MB/s (480 Mbit/s signalling rate of the USB 2.0 High Speed cable HW-09 (SRC-03-13) = 60 MB/s; the sustained bulk throughput of the SDR link is not cited (OP-03)) | 66.7 % | unverified |
| RB-11 | time (final) | scan period PAR-40 (the interval between scan starts that AC-01 measures) = 6 s | 10 s (REQ-01 / AC-01 threshold 10 s) | 40 % | fits |
| RB-12 | memory (final) | ring buffer + one capture window = PAR-46 x 262144 B + PAR-38 x 262144 B = 64 x 262144 + 39 x 262144 = 27 MB | 8000 MB (8 GB option of HW-02 (SRC-03-01)) | 99.7 % | fits |
| RB-13 | compute (final) | full-scale check, 2 comparisons per complex sample x PAR-25 = 2 x 10e6 = 0.02 Gop/s | not cited Gop/s (no throughput figure is cited for HW-02 (4 cores at 2.4 GHz only)) | n/a | unverified |

## 6. Behaviour on errors
| ERR | Code | Condition | Response | Retries and limits | Final state |
|---|---|---|---|---|---|
| ERR-08 | E-ACQ-001 | a capture holds at least PAR-45 samples at converter full scale | set clipped on the capture; the channel records of that step carry the flag clipped and their power values are withheld; the scan continues | retries none; limit: per capture; the next scan is measured normally | scan-flagged (clipped step) |
| ERR-09 | E-ACQ-002 | a receive overflow, a transfer error or at least one dropped frame occurs in any capture of the scan | flag the whole scan: all 199 channel records carry the flag, their power values are withheld and their occupancy is released as Uncertain; counters go to SCH-06 | retries none; limit: after PAR-51 (3) consecutive flagged scans request a restart of the acquisition process from the supervisor (SPEC-19) | scan-flagged (overflow or dropped) |
| ERR-10 | E-ACQ-003 | the retune command fails or the step cannot be tuned after PAR-47 attempts | set retune_failed; the channels of that step are not measured and their records are released as Uncertain with the flag; continue with the next step | retries 3 every 0.1 s, none; limit: after PAR-51 (3) consecutive scans with a retune failure request a restart from the supervisor | scan-flagged (step not measured) |
| ERR-11 | E-ACQ-004 | the SDR is not found or a USB error closes the stream | close the stream and reopen; while it is closed no scan is produced and the health record shows zero records published | retries 10 every 1 s, none; limit: after PAR-49 (10) failed attempts the acquisition process stops and the supervisor restarts it (SPEC-19) | acquisition-stopped |
| ERR-12 | E-ACQ-005 | a scan lasts more than PAR-41 (7 s) from start to the last capture end | set scan_late; the next scan starts at once without catching up missed scans | retries none; limit: per scan; counted in the health record | scan-late (scan completed) |

## 7. Verification hooks
- AC-01 (maximum interval between scan starts <= 10 s, test), AC-02 (every channel has a record in every scan, inspection), AC-22 (no AGC, inspection), AC-23 (gains recorded, inspection), AC-24 (no power value from a clipped capture, test), AC-25 (no power value and no non-Uncertain state in a flagged scan, test), AC-26 (injected frame losses counted, test), AC-57 (no loss in a continuous run, test): defined in the test spec (SPEC-24); AC-26 injects frame losses into the ring buffer and expects 100 % counted.
- hardware-qualification: sustained capture at 10 Msps for 1 h with zero overflow and zero dropped frames (RB-10); retune transient measurement for PAR-36; full-scale code check with an overdriven input; band flatness over the usable bandwidth for PAR-26 (with SPEC-10).

## 8. Worked check
- Span: 108.028 - 87.972 = 20.056 MHz; coverage of 3 steps: bands 86.25 to 109.25 = 23.0 MHz >= 20.056 + 2 x 0.1 = 20.256 MHz.
- Overlap: 0.5 MHz >= 0.256 + 2 x 0.1 = 0.456 MHz.
- Assignment: 60 + 75 + 64 = 199 channels (AC-02: every channel once per scan).
- Dwell: 39 x 131072 = 5,111,808 samples; / 10e6 = 0.5112 s >= 0.5 s.
- Active scan time: 3 x (0.1 + 0.5112) = 1.8336 s; scan period 6 s; margin to AC-01: 1 - 6/10 = 40 % >= 30 % (RB-11).
- Worst interval between scan starts with one overrun: bounded by the late threshold 7 s <= 10 s.
- USB payload: 10e6 x 2 B = 20 MB/s = 160 Mbit/s; 160/480 = 33 % of the signalling rate (RB-10, `unverified`).
- Memory: 64 x 262144 B + 39 x 262144 B = 27.0 MB of 8000 MB (RB-12).
- LIM-03: 10 Msps <= 20 Msps; LIM-06: 16 dB <= 40 dB; LIM-07: 0 dB <= 14 dB.

## 9. Decisions, provisional values and questions
- Sample rate 10 Msps and scan period 6 s are `propuesto`; both are `critical`. The candidate table above is the decision record (no `DEC` of class design-choice: the three candidates all meet the AC and the choice trades no cost the person owns).
- Provisional values logged as candidates for the V2 presentation: gains PAR-42, PAR-43, PAR-44 (the starting values depend on the site signal level, OP-13); retune settle PAR-36 and usable band fraction PAR-26 (to be confirmed by the qualification tests).
- Open point OP-13 (gain step sizes not in a snapshot) is added and assigned to this module and SPEC-10.

## 10. Digest (read by dependants)
- Published parameters: PAR-25 sample_rate 10 Msps; PAR-30 step_count 3; PAR-31/32/33 step centres 90.25, 97.75, 105.25 MHz; PAR-34/35 last channel of step 1 and 2: 60 and 135; PAR-37 frame_samples 131072; PAR-38 frames_per_dwell 39; PAR-39 dwell 0.5112 s; PAR-40 scan_period 6 s; PAR-42/43/44 gains 0, 16, 16 dB; PAR-45 clip threshold 1 sample; PAR-52 frame_period 13.1072 ms.
- Published schemas: SCH-05 capture_block v1.0; SCH-06 acquisition_counters v1.0.
- Constraints the dependants must respect: samples are signed 8-bit I/Q at 10 Msps, 3 blocks of 39 frames per scan of 6 s; DC spike channels are 22, 23 (step 1), 77, 78 (step 2), 172, 173 (step 3); a flagged scan (overflow or dropped frames) has all 199 records flagged, power withheld, occupancy Uncertain; a clipped capture flags only the channels of its step; the gains and agc_enabled travel with every block; step 2 is measured 0.611 s after step 1 and step 3 1.222 s after step 1; the estimator must consume a block within the ring buffer time of 0.839 s.
