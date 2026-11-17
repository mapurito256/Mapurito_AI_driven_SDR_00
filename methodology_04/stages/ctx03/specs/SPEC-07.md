# SPEC-07 — Time service: UTC stamping from network time
Kind: nfr · Class: nfr-performance · Status: done
Depends on: SPEC-02 (uses the board network interface and clock) · Ctx 02 refs: DEC-12, CMP-18

## 1. What this module must satisfy
- REQ-28 (funcional): "The system shall timestamp each full-band scan in UTC with a resolution of at most 1 ms." — <= 1 ms
  - AC-28: metric "resolution of the scan timestamp"; <= 1 ms; method inspection; condition "saved screening reports, UTC"
- REQ-71 (restriction): "The node shall not include a GPS receiver." —   
  - AC-71: metric "GPS receivers in the node"; <= 0 count; method inspection; condition "delivered node"
- CMP-18 "Time service" (software, Ctx 02): keep the node clock adjusted from a network time source and stamp each scan in UTC; characteristics: keep the node clock adjusted from a network time source and stamp each scan in UTC; closure criterion: "Parameters, schema and tests are specified in Ctx 03."

## 2. Inputs, outputs and boundaries
- Inputs: the board clock and Gigabit Ethernet interface of HW-02 (SRC-03-01); the list of network time sources from the site configuration (SPEC-06, field `time_sources`, at least PAR-09 entries).
- Outputs: SCH-01 `time_status`, one message every PAR-08, consumed by the record builder CMP-12 (SPEC-14) which copies `utc_us`, `resolution_us` and `sync_state` into every scan record.
- What this module does not do: it does not use a GPS receiver, a GPS PPS signal or a frequency reference (REQ-71, DEC-12); it does not design a fallback clock or add a real-time-clock battery (beyond-MVP of Ctx 02); it does not claim an accuracy figure, only a resolution (REQ-28 requires a resolution); it does not choose the software package of the time client (a coding detail left to the builder, candidate SOL-09).

## 3. Method
This module is a non-functional allocation (class `nfr-performance`): the end-to-end quantity of AC-28 is the resolution of the scan timestamp, and it is allocated to one stage, the representation of the stamp.

Stamp. At the start of the first capture of a full-band scan (the instant that AC-01 uses as the scan start) the acquisition service reads the node clock once and stores `utc_us = floor(realtime_ns / 1000)` as a 64-bit integer, UTC, microseconds since 1970-01-01T00:00:00Z. Resolution `resolution_us` = PAR-01 = 1 us. Leap seconds follow the node clock convention (the clock does not display second 60); this is stated, not designed.

Allocation of AC-28: threshold 1 ms = 1000 us; stage budget: representation 1 us; margin 1 - 1/1000 = 99.9 %, far above the 30 % time margin of the planning rules. No other stage adds resolution error: transport of the stamp is an integer copy.

Synchronisation state. A network time client (candidate SOL-09, choice below the type level) keeps the clock adjusted from the sources of the site configuration. Every PAR-08 the service reads the estimated offset and the age of the last exchange and publishes SCH-01 with `sync_state`:
```text
if a step larger than PAR-07 was seen since the last status: sync_state = stepped
else if age <= PAR-05 and |offset| <= PAR-04:         sync_state = synced
else:                                                  sync_state = unsynced
```
Start-up. The service waits up to PAR-06 for the first successful exchange; if none arrives the first scan is released with `unsynced` (ERR-03). After start-up the clock is only slewed, never stepped by this service. Polling interval of the client: PAR-02 at the shortest, PAR-03 at the longest.

Loss of the time source. With no fallback clock designed (Q-02-01, DEC-12), the node keeps measuring and flags the stamps; it does not stop (ERR-01).

REQ-71. No GPS receiver is part of the node and no module uses one: the requirement is already closed by Ctx 02 (DEC-12 `net`); this module only states that no GPS signal is an input.

### Items of this module
- **SCH-01 time_status** v1.0 (CMP-18 to CMP-12); format: JSON object, UTF-8, one object per message; integers in decimal; text rendering of a stamp is ISO 8601 'YYYY-MM-DDThh:mm:ss.ffffffZ' (UTC, 6 fractional digits); compat: Minor: add an optional field or a new enum value at the end. Major: remove, rename or change the unit or meaning of a field, or the epoch.; limits: at most 512 bytes per message; at most 1 message per PAR-08 (1 s); retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | utc_us | int64 | us | 0 to 9223372036854775807 | true | UTC time since 1970-01-01T00:00:00Z in microseconds, read from the node clock |
  | resolution_us | int | us | 1 | true | resolution of utc_us, equal to PAR-01 |
  | sync_state | enum | none | synced | unsynced | stepped | true | synced: offset <= PAR-04 and age <= PAR-05; unsynced: otherwise; stepped: a clock step above PAR-07 was seen since the last status |
  | offset_est_ms | float | ms | -1000000 to 1000000, null when no source was ever reached | true | estimated offset of the node clock against the network time source, signed |
  | last_sync_age_s | float | s | 0 to 86400, null when never synced | true | time since the last successful exchange |
  | source_id | string | none | 0 to 255 bytes | true | identifier of the network time source in use, empty when none |

## 4. Parameters
| PAR | Name | Value | Unit | Range | Provenance | Critical | Rationale and sensitivity |
|---|---|---|---|---|---|---|---|
| PAR-01 | timestamp_resolution | 1 | us | 1 to 1000 us | propuesto | true | AC-28 requires a scan timestamp resolution of at most 1 ms = 1000 us; the timestamp is an integer count of microseconds, 1000 times finer than the limit. Sensitivity: At the top of the range (1000 us) AC-28 is met exactly with no margin; below 1 us the host clock of the board adds no information. (serves REQ-28; hw_check n/a: a 64-bit integer field, no resource demand) |
| PAR-02 | time_sync_poll_min | 64 | s | 16 to 1024 s | propuesto | false | Shortest interval between network time queries; a value of 64 s is a conventional lower poll for a stable client and costs one small packet per interval on the board Gigabit Ethernet. Sensitivity: Shorter values raise network traffic for no gain in the 1 ms resolution; longer values slow the detection of a lost source. (serves REQ-28; hw_check n/a: one small network packet per interval) |
| PAR-03 | time_sync_poll_max | 1024 | s | 64 to 2048 s | propuesto | false | Longest interval between network time queries once the offset is stable; it bounds how long a lost source stays unseen to under PAR-05. Sensitivity: Values above PAR-05 (3600 s) could hide a lost source longer than the allowed age. (serves REQ-28; hw_check n/a: one small network packet per interval) |
| PAR-04 | max_clock_offset | 50 | ms | 10 to 200 ms | propuesto | false | Estimated offset above which the clock is declared unsynced. REQ-28 states a resolution, not an accuracy, so this is the recorded quality of the stamp, not an acceptance threshold; 50 ms is far below the 10 s scan period limit of REQ-01. Sensitivity: A lower limit flags more scans as unsynced on a poor network; a higher limit lets a worse stamp be called synced. (serves REQ-28; hw_check n/a: comparison once per status refresh) |
| PAR-05 | max_sync_age | 3600 | s | 600 to 7200 s | propuesto | false | Longest time since the last successful network time exchange before the clock is declared unsynced; no fallback clock exists (DEC-12 chose network time, Q-02-01), so a lost source must become visible within one hour. Sensitivity: A larger age leaves a drifting free-running clock called synced for longer; a smaller age flags short network outages. (serves REQ-28; hw_check n/a: comparison once per status refresh) |
| PAR-06 | startup_sync_wait | 120 | s | 30 to 600 s | propuesto | false | The board real-time clock needs an external battery that is not in the bill of materials (SRC-03-01, beyond-MVP of Ctx 02), so after a power cycle the time is wrong until the first exchange; the first scan waits at most this long. Sensitivity: Shorter values start scans with an unsynced stamp more often; longer values delay the first scan after a restart. (serves REQ-28; hw_check n/a: a wait) |
| PAR-07 | clock_step_alarm_threshold | 1000 | ms | 100 to 5000 ms | propuesto | false | A jump of the real-time clock against the monotonic clock larger than this between two status refreshes is a clock step, which breaks the order of scan stamps. Sensitivity: A low threshold raises false step alarms on a normal slew; a high one lets a step of a few hundred ms pass unnoticed. (serves REQ-28; hw_check n/a: comparison once per status refresh) |
| PAR-08 | time_status_refresh | 1 | s | 0.5 to 5 s | propuesto | false | The time status message is refreshed once per second so that every scan (period of at most 10 s, REQ-01) reads a status at most 1 s old. Sensitivity: Above 5 s a scan could carry a status older than its own period. (serves REQ-28; hw_check n/a: one message of under 512 bytes per second) |
| PAR-09 | time_sources_min | 1 | count | 1 to 4 count | propuesto | false | The site configuration (SPEC-06) must list at least one network time source; no default source is written here because none is cited by the inputs (Q-02-01 gave no source). Sensitivity: With 1 source a single failure makes the clock unsynced; 2 or more tolerate one failure. (serves REQ-28; hw_check n/a: configuration count) |

## 5. Hardware and resource fit
| RB | Resource | Demand (operation written out) | Capacity (HW, SRC) | Margin | Verdict |
|---|---|---|---|---|---|
| none | n/a | this module has no compute, memory, storage, throughput, thermal, power, RF level or time demand | n/a | n/a | n/a |

## 6. Behaviour on errors
| ERR | Code | Condition | Response | Retries and limits | Final state |
|---|---|---|---|---|---|
| ERR-01 | E-TIME-001 | the clock is not synced: estimated offset above PAR-04 or last sync age above PAR-05 | publish sync_state unsynced in SCH-01; every scan record built while unsynced carries the time flag unsynced; scans continue; keep querying the sources | retries unbounded every 64 s, none, query at PAR-02; limit: the flag stays until the offset is back under PAR-04 and the age under PAR-05; no scan is withheld because of time | time-unsynced (degraded, measuring) |
| ERR-02 | E-TIME-002 | the real-time clock moved against the monotonic clock by more than PAR-07 between two status refreshes (a clock step) | publish sync_state stepped in SCH-01 once; the scan running and the next one carry the flag stepped; then evaluate synced or unsynced by ERR-01 rules | retries none; limit: one status message per step; the flag lasts two scans | time-synced or time-unsynced after the next refresh |
| ERR-03 | E-TIME-003 | no successful time exchange within PAR-06 after the service starts | release the first scan with sync_state unsynced and the unsynced flag; keep querying | retries unbounded every 64 s, none, query at PAR-02; limit: one wait of PAR-06 per start | time-unsynced (degraded, measuring) |

## 7. Verification hooks
- AC-28 (resolution of the scan timestamp <= 1 ms, inspection): verified by the acceptance test of the test spec (SPEC-24) by reading `resolution_us` and the finest difference between two consecutive stamps in saved reports.
- REQ-71 (no GPS receiver, AC-71 inspection): defined in the test spec as an inspection of the bill of materials.
- hardware-qualification: a test that measures the offset of the node clock against the network source over 24 h and records the share of time with `sync_state` synced, defined in the test spec.

## 8. Worked check
- Resolution: PAR-01 = 1 us <= 1000 us (AC-28 = 1 ms) -> margin 99.9 %.
- Stamp size: int64 = 8 bytes; SCH-01 message at most 512 bytes at 1 per second = 512 B/s on a Gigabit Ethernet link: negligible against 125 MB/s.
- Maximum unseen loss: PAR-03 = 1024 s < PAR-05 = 3600 s, so a lost source becomes unsynced within 3600 s plus one refresh (1 s).
- Start-up: PAR-06 = 120 s; the first scan after a power cycle is delayed by at most 120 s, once per start.

## 9. Decisions, provisional values and questions
- Values chosen here are `propuesto` (no source anchors them): the poll interval, the 50 ms offset limit, the 3600 s age, the 120 s start-up wait, the 1000 ms step threshold.
- No default time source is named: the site configuration must hold at least one (PAR-09); a missing source blocks the configuration check of SPEC-06, not this module.
- Logged candidate for the V2 presentation: whether the person wants a battery for the board clock (beyond-MVP of Ctx 02) to avoid the start-up wait after a power cycle; provisional value: none, as decided.

## 10. Digest (read by dependants)
- Published parameters: PAR-01 timestamp_resolution 1 us; PAR-04 max_clock_offset 50 ms; PAR-05 max_sync_age 3600 s; PAR-06 startup_sync_wait 120 s; PAR-08 time_status_refresh 1 s; PAR-09 time_sources_min 1 count.
- Published schemas: SCH-01 time_status v1.0.
- Constraints the dependants must respect: every scan record carries `utc_us` (scan start), `resolution_us` and `sync_state`; a scan is never withheld because of time; the site configuration must hold at least 1 time source; no module reads a GPS signal; the stamp is taken once, at the start of the first capture of the scan.
