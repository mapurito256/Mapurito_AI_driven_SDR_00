# SPEC-21 — Performance allocation: scan period and processing time budget
Kind: nfr · Class: nfr-performance · Status: done
Depends on: SPEC-08 (capture timing, scan period, ring buffer); SPEC-09 (estimator time); SPEC-12 (detector time); SPEC-14 (record build time); SPEC-18 (web response and refresh) · Ctx 02 refs: DEC-18

## 1. What this module must satisfy
- REQ-01 (funcional): "The system shall complete a full-band scan of all channels of the FM Technical Plan with a scan period of at most 10 s." — <= 10 s
  - AC-01: metric "interval between consecutive full-band scan start timestamps (maximum over the run)"; <= 10 s; method test; condition "over a declared run in the deployment configuration; an interval interrupted by a recorded watchdog restart is excluded"
- REQ-37 (funcional): "If no health record is received for three scan periods, then the system shall raise a sensor-offline alert." — >= 3 count
  - AC-37: metric "number of sensor-offline alerts not raised when no health record arrives for three scan periods"; <= 0 count; method test; condition "node stopped for more than three scan periods"
- REQ-57 (restriction): "The system shall sustain acquisition at the deployed sample rate without receive overflow and without dropped frames."
  - AC-57: metric "sample loss and host-buffer overrun events in a continuous run at the deployed sample rate"; <= 0 count; method test; condition "60 s bench run and the field run, as in the bench bring-up"
- DEC-18 (Ctx 02, sweep strategy, option W2): the band is covered by stepped captures of the SDR in one scan.
- Context carried: REQ-02 (every channel 1 to 199 in every scan; AC-02 100 %), which fixes that a scan is complete only with the three steps.

## 2. Inputs, outputs and boundaries
- Inputs: the time allocations already published: captures RB-11 (1.8335 s of active capture, scan period PAR-40 = 6 s, late threshold PAR-41 = 7 s), estimator PAR-69 = 2.5 s, detector PAR-122 = 0.2 s, comparator PAR-140 = 0.01 s, record builder PAR-150 = 0.15 s, history PAR-160 = 0.02 s, report writer PAR-171 = 0.05 s, alert engine RB-35 (0.22 s), web response RB-39 (0.078 s) and refresh PAR-212 = 6 s; ring buffer PAR-46 = 64 frames of PAR-52 = 13.1072 ms; dwell PAR-39 = 0.5112 s; sensor-offline timeout PAR-185 = 18 s and check PAR-186 = 1 s.
- Outputs: the final time rows RB-50 to RB-53 and the derived figures PAR-304 to PAR-313 that the tests of AC-01, AC-37 and AC-57 use.
- What this module does not do: it does not change the allocation of any module (each stage keeps its own budget; this module sums and checks them); it does not weaken any threshold; it introduces no schema, procedure or error code (the late and overflow responses are those of the owning modules, listed in section 6).

## 3. Method
Three checks, each written as a sum with its margin.

Scan cadence (REQ-01, AC-01; RB-50). The start of each scan is scheduled on the monotonic clock every PAR-40 = 6 s; if a scan overran, the next starts at once (SPEC-08). The acquisition part of a scan lasts 1.8335 s (three captures of 0.5112 s with a retune settle of 0.1 s each) and, with every handled retune failure (3 steps x 3 retries x 0.1 s = 0.9 s) at most 2.73 s, so it never overruns the 6 s period and the start-to-start interval is 6 s. A scan is flagged late when it lasts more than PAR-41 = 7 s, which is the longest interval the design plans (PAR-313 = 7 s): 30 % below the 10 s of the requirement, exactly the planning margin of the package. Longer intervals come only from a stop of the acquisition (a USB reopen takes up to 10 attempts x 1 s, E-ACQ-004) which the supervisor ends with a restart; AC-01 excludes an interval interrupted by a recorded watchdog restart, and the supervisor log (SCH-32) is that record.

Processing chain (REQ-01, REQ-57; RB-51). The stages of one scan, in the worst case one after the other: captures 1.8335 s, estimator 2.5 s, detector 0.2 s, comparator 0.01 s, record builder 0.15 s, history update 0.02 s, report write 0.05 s, alert engine 0.22 s (0.02 s per scan plus 0.2 s in the minute that carries the per-minute work): 4.9835 s (PAR-304), 83.1 % of the 6 s period (PAR-306), a slack of 1.0165 s (PAR-305). The web service is a separate unit and takes no part of this chain (SPEC-18, PAR-220). The margin to the period is 16.9 %, below the 30 % of the time rule, so the row is `tight` with this reasoning: the sum is a sequential ceiling; the estimator starts when the first block arrives and overlaps the capture by up to 1.5 s, so the real chain is about 3.5 s; a chain longer than the period only flags scans late (E-ACQ-005, E-EST-003) before any sample is lost; the compute qualification test (RB-47 of SPEC-22) measures it, and if it exceeds 6 s the remedy ladder applies, a non-critical allocation inside its range first.

Acquisition without loss (REQ-57, AC-57; RB-52). The estimator takes 2.5 s per scan, a third per capture: 0.8333 s of work for each dwell of 0.5112 s, so at the end of a capture 0.8333 - 0.5112 = 0.3221 s of frames are waiting (24.6 of 64 frames). The ring buffer holds 64 x 13.1072 ms = 0.8389 s, so the backlog uses 38.4 % of it, a margin of 61.6 %; the backlog is worked off in the 4 s before the next capture of the same step. A stall of the estimator longer than 0.5168 s on top of the backlog (0.8389 - 0.3221) would overflow the buffer, which the flag of E-ACQ-002 reports and the records withhold (REQ-25).

Sensor-offline timing (REQ-37, AC-37; RB-53). In normal operation the gap between two health records is at most 7 s (the late threshold), against the 18 s of three scan periods: a margin of 61.1 %, so the alert never fires on normal jitter. When no health record arrives, the alert is raised at most 19 s after the last one (timeout 18 s plus a check every 1 s, SPEC-17) and is on the screen at most 25.1 s after it (19 s + one page refresh of 6 s + one answer of 0.078 s, SPEC-18). The supervisor starts the restart of a silent measure unit at 12 s (SPEC-19), before the alert.

State table:
| State | Event | Action | Next state |
|---|---|---|---|
| on time | scan chain within 7 s | nothing | on time |
| late | scan lasts more than 7 s | flag scan_late (E-ACQ-005), the scan is completed | on time or late |
| estimator behind | the estimator exceeds its allocation | flag estimator_late (E-EST-003) | on time |
| overflow | a frame is lost | flag the scan (E-ACQ-002), power withheld, occupancy Uncertain | on time |
| silent | no health point for 12 s | restart of the measure unit (E-SUP-002) | restarting |
| silent | no health point for 18 s | sensor-offline alert (SPEC-17) | restarting |

### Items of this module
This module adds no schema, procedure or error code; its items are the parameters and budget rows below.

## 4. Parameters
| PAR | Name | Value | Unit | Range | Provenance | Critical | Rationale and sensitivity |
|---|---|---|---|---|---|---|---|
| PAR-304 | chain_time_sum | 4.9835 | s | 4.9835 to 4.9835 s | derivado: 1.8335 + 2.5 + 0.2 + 0.01 + 0.15 + 0.02 + 0.05 + 0.22 = 4.9835 s | true | Sequential worst-case sum of the processing stages of one scan, taken from the allocations of the modules: captures 1.8335 s (RB-11), estimator 2.5 s (PAR-69), detector 0.2 s (PAR-122), comparator 0.01 s (PAR-140), record builder 0.15 s (PAR-150), history update 0.02 s (PAR-160), report write 0.05 s (PAR-171), alert engine 0.22 s (RB-35: 0.02 s per scan and 0.2 s in the minute that carries the per-minute work). The stages overlap in practice (the estimator works while the next blocks arrive), so the sum is a ceiling. Sensitivity: Follows each stage allocation; a stage that grows takes its excess from the slack of PAR-305. (serves REQ-01, REQ-57; hw_check RB-51) |
| PAR-305 | chain_slack | 1.0165 | s | 1.0165 to 1.0165 s | derivado: PAR-40 - PAR-304 = 6 - 4.9835 = 1.0165 s | true | Time left in one scan period after the sequential sum of the stages: the period less the sum. Sensitivity: At zero the chain is as long as the period and any stall begins to build a backlog in the ring buffer. (serves REQ-01, REQ-57; hw_check RB-51) |
| PAR-306 | chain_share_of_period | 83.1 | % | 83.1 to 83.1 % | derivado: 100 x PAR-304 / PAR-40 = 100 x 4.9835 / 6 = 83.1 % | false | Share of the scan period used by the sequential sum of the stages. Above 100 % the chain would not keep up with the scan rate. Sensitivity: Above 100 % scans are late and the ring buffer overflows (AC-57). (serves REQ-01, REQ-57; hw_check RB-51) |
| PAR-307 | estimator_backlog_max | 0.3221 | s | 0.3221 to 0.3221 s | derivado: PAR-69 / PAR-30 - PAR-39 = 2.5 / 3 - 0.5112 = 0.8333 - 0.5112 = 0.3221 s | true | Largest lag between the estimator and the incoming stream at the end of one capture: the estimator takes a third of its allocation per capture (2.5 / 3 = 0.8333 s) while one dwell lasts 0.5112 s, so 0.3221 s of frames wait in the ring buffer; the backlog is worked off before the next capture (the period leaves 4 s between captures of the same step). Sensitivity: A slower estimator raises the backlog in proportion; at 0.839 s the ring buffer overflows. (serves REQ-57, AC-57; hw_check RB-52) |
| PAR-308 | backlog_share_of_ring | 38.4 | % | 38.4 to 38.4 % | derivado: 100 x PAR-307 / (PAR-46 x PAR-52) = 100 x 0.3221 / 0.8389 = 38.4 % | true | Share of the ring buffer time (64 frames = 0.839 s, PAR-46) that the largest estimator backlog uses: 24.6 of the 64 frames. Sensitivity: Above 100 % an overflow occurs; the margin rule for time asks for at most 70 %. (serves REQ-57, AC-57; hw_check RB-52) |
| PAR-309 | health_gap_max_normal | 7 | s | 6 to 7 s | derivado: scan_late threshold PAR-41 = 7 s | true | Longest gap between two consecutive health records while the node works normally: scans start every 6 s and a scan that lasts more than 7 s is flagged late (PAR-41), so the health record of a scan appears within 7 s of its start and the gap stays at 7 s. Sensitivity: At 18 s the sensor-offline alert fires; a gap beyond 7 s means scans are late. (serves REQ-37, AC-37; hw_check RB-53) |
| PAR-310 | offline_alert_latency_max | 19 | s | 19 to 19 s | derivado: PAR-185 + PAR-186 = 18 + 1 = 19 s | true | Longest time from the last health point to the sensor-offline alert: the timeout plus one check interval. Sensitivity: A coarser check interval raises it. (serves REQ-37, AC-37; hw_check RB-53) |
| PAR-311 | alert_on_screen_latency_max | 25.1 | s | 25.1 to 25.1 s | derivado: PAR-310 + PAR-212 + RB-39 = 19 + 6 + 0.078 = 25.08, rounded up to 25.1 s | false | Longest time from the condition of a sensor-offline alert to its presence on the screen: the alert latency, one refresh of the page and one answer. Sensitivity: A longer refresh interval of the page raises it. (serves REQ-37, REQ-46; hw_check RB-53) |
| PAR-312 | interval_limit | 10 | s | 10 to 10 s | declarado: "a scan period of at most 10 s" (REQ-01) | true | Longest interval between consecutive full-band scan start timestamps over a run. Sensitivity: A longer interval would fail AC-01. (serves REQ-01, AC-01; hw_check RB-50) |
| PAR-313 | interval_planned_max | 7 | s | 6 to 7 s | derivado: PAR-40 + (PAR-41 - PAR-40) = 6 + 1 = 7 s; margin 1 - 7 / 10 = 30 % | true | Longest interval between scan starts that the design allows without a flag: the scan period of 6 s plus 1 s of lateness, the point at which a scan is flagged late (PAR-41). It keeps 30 % of the 10 s of REQ-01 as margin (1 - 7 / 10). The start of each scan is scheduled on the monotonic clock every 6 s, so retune retries (at most 3 steps x 3 retries x 0.1 s = 0.9 s) happen inside the period and do not move the next start. Sensitivity: Above 7 s the margin of the package rule is lost; an outage of the acquisition longer than that (a USB reopen of up to 10 s, E-ACQ-004) is handled by the supervisor and the interval it interrupts is excluded by AC-01 when a watchdog restart is recorded. (serves REQ-01, AC-01; hw_check RB-50) |

Values inherited, not owned: PAR-40, PAR-41, PAR-46, PAR-47, PAR-48, PAR-52, PAR-39, PAR-30 (SPEC-08); PAR-69 (SPEC-09); PAR-122 (SPEC-12); PAR-140 (SPEC-13); PAR-150 (SPEC-14); PAR-160 (SPEC-16); PAR-171 (SPEC-15); PAR-185, PAR-186 (SPEC-17); PAR-212 (SPEC-18).

## 5. Hardware and resource fit
| RB | Resource | Demand (operation written out) | Capacity (HW, SRC) | Margin | Verdict |
|---|---|---|---|---|---|
| RB-50 | time (final) | planned maximum interval between scan starts = scan period + lateness allowed before the late flag = PAR-40 + (PAR-41 - PAR-40) = 6 + 1 = 7 s | 10 s (REQ-01 and AC-01: scan period of at most 10 s) | 30.0 % | fits |
| RB-51 | time (final) | sequential sum of the stages of one scan = 1.8335 + 2.5 + 0.2 + 0.01 + 0.15 + 0.02 + 0.05 + 0.22 = 4.9835 s | 6 s (scan period PAR-40 (SPEC-08)) | 16.9 % | tight |
| RB-52 | time (final) | largest estimator backlog at the end of a capture = estimator share per capture - dwell = 2.5 / 3 - 0.5112 = 0.8333 - 0.5112 = 0.3221 s | 0.8389 s (ring buffer of PAR-46 = 64 frames x PAR-52 = 13.1072 ms (SPEC-08)) | 61.6 % | fits |
| RB-53 | time (final) | longest gap between health records in normal operation = scan_late threshold PAR-41 = 7 s | 18 s (REQ-37: three scan periods without a health record, 3 x 6 s (PAR-185)) | 61.1 % | fits |

## 6. Behaviour on errors
No new code. A scan longer than 7 s is E-ACQ-005 (SPEC-08, scan-late); an estimator beyond its allocation is E-EST-003 (SPEC-09, estimator-late); a lost frame or an overflow is E-ACQ-002 (SPEC-08, scan flagged, power withheld, occupancy Uncertain); a silent measure unit is E-SUP-002 (SPEC-19, restart at 12 s); a missing health record is the sensor-offline alert (SPEC-17, 18 s).

## 7. Verification hooks
- AC-01 (scan start intervals over a declared run in the deployment configuration, maximum <= 10 s, intervals interrupted by a recorded watchdog restart excluded; the planned maximum is 7 s), AC-37 (node stopped for more than three scan periods: the alert is raised, at most 19 s after the last health point), AC-57 (60 s bench run and the field run: overflow and dropped-frame counts 0): defined in the test spec (SPEC-24).
- Procedure tests: delay the estimator by 0.3 s per capture and check that no overflow occurs (backlog 0.62 s of 0.84 s), then by 0.6 s per capture and check that the overflow is flagged and counted; make a scan last 7.5 s and check scan_late; stop the node and measure the time to the alert and to the screen (at most 19 s and 25.1 s).
- hardware-qualification: the real duration of each stage and of the chain on the board over a 72 h run against RB-51 (chain at most 6 s, the nominal about 3.5 s), the largest estimator backlog against RB-52, and the largest scan start interval against RB-50.

## 8. Worked check
- Chain: 1.8335 + 2.5 = 4.3335; + 0.2 = 4.5335; + 0.01 = 4.5435; + 0.15 = 4.6935; + 0.02 = 4.7135; + 0.05 = 4.7635; + 0.22 = 4.9835 s. Slack 6 - 4.9835 = 1.0165 s. Share 4.9835 / 6 = 83.1 %; margin 16.9 %.
- Capacity left for a stage before the chain reaches the 30 % margin: 6 x 0.70 = 4.2 s; the sum is 0.78 s above it, hence `tight`; with the overlap of 1.5 s the real chain is 4.9835 - 1.5 = 3.48 s, 58 % of the period.
- Acquisition: 3 x 0.5112 + 3 x 0.1 = 1.5336 + 0.3 = 1.8336 s (RB-11 1.8335 s); with all retries 1.8336 + 9 x 0.1 = 2.73 s < 6 s.
- Interval: planned maximum 6 + 1 = 7 s; margin 1 - 7 / 10 = 30 %; nominal 6 s, margin 40 %.
- Ring buffer: 64 x 13.1072 ms = 838.9 ms = 0.8389 s; backlog 2.5 / 3 - 0.5112 = 0.3221 s = 24.6 frames (0.3221 / 0.0131072); 0.3221 / 0.8389 = 38.4 %; spare 0.5168 s.
- Offline: normal gap 7 s of 18 s (61.1 % margin); alert 18 + 1 = 19 s; screen 19 + 6 + 0.078 = 25.08 s.


## 9. Decisions, provisional values and questions
- All the numbers of this module are derived or declared; no `propuesto` value is introduced and no question is logged. The stage allocations remain those of their modules.
- RB-51 is `tight` by 13.1 points of margin; the reasoning is written in section 3 and the qualification test replaces the ceiling by a measurement. It is carried to the V2 document as a warning.
- The chain is taken as sequential although it overlaps: a design choice with one alternative (a pipeline model with overlap), rejected because the overlap depends on the measured scheduling of the four cores and cannot be derived from the cited figures.

## 10. Digest (read by dependants)
- Published parameters: PAR-304 chain sum 4.9835 s; PAR-305 slack 1.0165 s; PAR-307 estimator backlog 0.3221 s (38.4 % of the ring buffer); PAR-309 normal health gap 7 s; PAR-310 offline alert latency 19 s; PAR-311 alert on screen 25.1 s; PAR-312 interval limit 10 s; PAR-313 planned interval 7 s.
- Published schemas: none.
- Constraints the dependants must respect: SPEC-23 uses the 12 s restart, the 19 s alert and the 7 s planned interval when it allocates availability; no module may enlarge its time allocation without reducing the slack of 1.0165 s (the chain must stay below 6 s); SPEC-24 tests AC-01, AC-37 and AC-57 with the vectors of section 7 and records the measured chain against RB-51; the V2 document shows RB-51 as `tight`.
