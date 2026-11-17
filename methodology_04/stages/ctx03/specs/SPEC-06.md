# SPEC-06 — Site configuration as declarative data
Kind: interface · Class: storage · Status: done
Depends on: SPEC-02 (configuration files live on the board storage medium) · Ctx 02 refs: DEC-21, CMP-17

## 1. What this module must satisfy
- DFR-01: governing REQ-06; responsible stage implementation; closure criterion "A value of the declared minimum received power per channel is set in the site configuration and recorded with it."; window sin cota
- DFR-03: governing REQ-34; responsible stage implementation; closure criterion "The number of on-air hours that defines a silent channel is declared in the alert configuration."; window sin cota
- REQ-16 (funcional): "The system shall accept a site-specific station-assignment reference and shall use it for the occupancy comparison." —   
  - AC-16: metric "a station-assignment reference of the site is loaded and used by the comparison"; >= 1 count; method demonstration; condition "site configuration with at least one loaded reference"
- REQ-52 (no-funcional): "The software of the system shall allow another node to be added and configured without rewriting code." —   
  - AC-52: metric "lines of code rewritten to add and configure another node"; <= 0 count; method demonstration; condition "another node added and configured by configuration only"
- REQ-70 (funcional): "The system shall let the user enter the location information of the node: country, city, and place name or address." —   
  - AC-70: metric "share of saved screening reports that carry the location entered by the user"; >= 100 %; method inspection; condition "location entered before the run"
- REQ-74 (funcional): "The system shall let the user configure the time during which the records are taken, with a minimum of 10 minutes." — >= 10 min
  - AC-74: metric "shortest time for taking records that the system accepts when the user configures it"; >= 10 min; method test; condition "attempt to configure a shorter time is rejected"
- REQ-75 (funcional): "The system shall let the user adjust the limit of the channel-mapping error, up to a maximum of 20 kHz." — <= 20 kHz
  - AC-75: metric "highest mapping-error limit that the system accepts from the user"; <= 20 kHz; method test; condition "attempt to set a larger limit is rejected"
- CMP-17 "Site configuration" (software, Ctx 02): hold node configuration as data: location, station-assignment reference, run time, mapping-error limit, alert settings; lets another node be configured without code changes; characteristics: hold node configuration as data: location, station-assignment reference, run time, mapping-error limit, alert settings; lets another node be configured without code changes; closure criterion: "Parameters, schema and tests are specified in Ctx 03."

## 2. Inputs, outputs and boundaries
- Inputs: the file `site-config.json` and the station-assignment reference file, both on the storage medium HW-08 of the board HW-02; the time status SCH-01 (SPEC-07) for the load stamp.
- Outputs: SCH-02 `site_config` (the active configuration, read by CMP-07 acquisition, CMP-11 comparator, CMP-14 report writer and CMP-15 alert engine); SCH-03 `station_assignment_reference` (read by CMP-11); SCH-04 `config_status` (read by the record builder CMP-12, which writes it into the health record and the report header).
- What this module does not do: it does not provide a web editor or a login (REQ-67 gives access without restriction, so no configuration is changed through the web service; the file is edited on the node); it does not hold the gains, sample rate or other measurement settings (SPEC-08), the calibration record (SPEC-10) or the alert rules (SPEC-17); it does not decide what a channel is assigned to (the reference is data supplied by the site).

## 3. Method
The node configuration is data, not code (REQ-52). Two files are read: `site-config.json` (SCH-02) and the station-assignment reference named inside it (SCH-03). A new node differs from another only by these files (PRC-02); the installed software is identical and its hash is compared before and after configuration, which shows 0 lines of code rewritten (AC-52).

Loading (PRC-01). At service start, at a reload request and every PAR-24 while the file is missing, the service checks the file size (PAR-19), parses it, checks every field against the ranges of SCH-02 and the reference against SCH-03, computes the sha256 and publishes SCH-04. The whole file is accepted or rejected; a partial configuration is never applied. A rejected file leaves the previous valid configuration active.

Field rules that close requirements:
- REQ-70 location: country, city and place are required text of at most PAR-21 bytes; they go to every saved report (SPEC-15).
- REQ-74 record time: `record_time_min` is accepted from PAR-10 = 10 min to PAR-11 = 43200 min; a smaller value is rejected by ERR-05, so the shortest accepted time is exactly 10 min (AC-74).
- REQ-75 and REQ-50 mapping limit: `mapping_error_limit_khz` defaults to PAR-12 = 5 kHz and is accepted from PAR-14 = 1 kHz to PAR-13 = 20 kHz; a larger value is rejected (AC-75).
- DFR-01 declared minimum received power per channel: the field `declared_min_power_dbm` (default value and per-channel overrides) accepts values from PAR-15 = -130 dBm to PAR-16 = -5 dBm. No value is written in this package: the DFR window is implementation (DFR-01 travels intact). The field is recorded with its configuration because the sha256 of the file travels in SCH-04 and in every report. When absent, the state is "not configured" and SPEC-12 cannot release Free (REQ-07, REQ-14).
- DFR-03 silent on-air hours: the field `alert.silent_on_air_hours` accepts 0.1 h (PAR-22) to 720 h (PAR-23); no value is written here (DFR-03 travels intact). When absent the silence alert of SPEC-17 is not evaluated and the alert state is "not configured".
- Window check of the travelling DFR: DFR-01 and DFR-03 close when a value is present in the configuration file of a node; this package leaves both fields absent by design, so their windows are still open.
- REQ-16: the reference is loaded from `station_reference_file`; a channel with no entry is unassigned.
- REQ-12, REQ-13, REQ-40 received-power limit (added when SPEC-14 needed it): the optional field `received_power_limit_dbm` (default value and per-channel overrides) accepts values from PAR-15 to PAR-16 (-130 to -5 dBm). No normative source sets such a limit (Ctx 00 section 6: none identified), so no value is written here; when absent the limit state is "not configured" (SPEC-14 records the absence, SPEC-17 raises no alert from power).

Operator interface: the operator steps of this module are run with the local command-line program described in SPEC-10 (not from the web service, OP-10); candidate C-34.

State table of the module:
| State | Event | Action | Next state |
|---|---|---|---|
| start | file found and valid | publish SCH-04 valid | valid |
| start | file missing | defaults, retry every PAR-24 (ERR-04) | missing |
| start or valid | file invalid | reject, keep previous or defaults (ERR-05, ERR-07) | rejected |
| missing or rejected | reload request or retry with valid file | load (PRC-01) | valid |
| valid | reference invalid | reject the reference only (ERR-06) | valid with reference invalid |

Candidate software (Ctx 00 SOL-05, SOL-08): not decided here; the format and the checks are the specification.

### Items of this module
- **PRC-01 load_and_validate_site_config** (software) — read site-config.json and the station reference, check every field, publish the active configuration and its status. Trigger: service start; reload request; retry every PAR-24 while the file is missing. Duration: 1 s. Acceptance: all checks of steps 1 to 5 pass; otherwise the previous valid configuration stays active. Outputs: SCH-02, SCH-04. Failure exits: ERR-04, ERR-05, ERR-06, ERR-07. Reproducibility: n/a: not site-dependent.
  1. check that the file exists and read its size [pars: PAR-19, PAR-24] — expected: file exists and size <= 1048576 bytes, else ERR-04 or ERR-07
  2. parse the file as JSON object [pars: ] — expected: valid JSON, else ERR-05
  3. check schema_version major equals 1 and every required field of SCH-02 is present [pars: ] — expected: all required fields present, else ERR-05
  4. check each field range of SCH-02 (location text <= 256 bytes, record_time_min >= 10 and <= 43200, mapping_error_limit_khz >= 1 and <= 20, declared power between -130 and -5 dBm, silent hours between 0.1 and 720, time sources between 1 and 4); the optional received power limit between -130 and -5 dBm [pars: PAR-10, PAR-11, PAR-13, PAR-14, PAR-15, PAR-16, PAR-21, PAR-22, PAR-23, PAR-18] — expected: every field inside its range, else ERR-05
  5. if station_reference_file is present, read and check it against SCH-03: channels unique, 1 to 199, at most 199 entries [pars: PAR-20, PAR-21] — expected: reference valid, else ERR-06 (the reference alone is rejected)
  6. compute sha256 of the configuration file and fill SCH-04 [pars: ] — expected: config_sha256 filled
  7. publish the new configuration as active and keep the previous valid one [pars: ] — expected: config_state valid
- **PRC-02 add_and_configure_another_node** (operator) — show that another node is added and configured by data only (REQ-52, AC-52). Trigger: when another node is installed. Duration: 30 min. Acceptance: config_state valid and installed files unchanged (0 lines rewritten, AC-52). Outputs: SCH-04. Failure exits: ERR-05, ERR-06. Reproducibility: the same package hash and the same configuration schema on every node; compared by the package hash.
  1. install the software package and compare the hash of the installed files with the package hash [pars: ] — expected: hashes equal
  2. copy site-config.json from the package template and edit node_id, location, run_mode, time_sources and, if available, the declared minimum power and the silent hours [pars: PAR-10, PAR-18] — expected: file saved, no source file modified
  3. provide the station-assignment reference file for the site and name it in station_reference_file [pars: PAR-20] — expected: file saved
  4. start the service and read config_status [pars: ] — expected: config_state valid and station_reference_state valid
  5. compare the hash of the installed files with the package hash again [pars: ] — expected: hashes equal: 0 lines of code rewritten
- **SCH-02 site_config** v1.1 (CMP-17 to CMP-07); format: JSON object in the file site-config.json, UTF-8, no byte-order mark, numbers in decimal; the station reference is a separate file (SCH-03) named by `station_reference_file`; compat: Minor: add an optional field. Major: remove or rename a field, change a unit, a range or the meaning of a field, or make an optional field required.; limits: file size at most PAR-19 (1048576 bytes); at most PAR-18 time sources; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | schema_version | string | none | MAJOR.MINOR, major 1 | true | version of this schema |
  | node_id | string | none | 1 to 64 characters in A-Z a-z 0-9 _ - | true | identifier of the node; a new node uses a new value (REQ-52) |
  | location.country | string | none | 1 to 256 bytes (PAR-21) | true | country entered by the user (REQ-70) |
  | location.city | string | none | 1 to 256 bytes (PAR-21) | true | city entered by the user (REQ-70) |
  | location.place | string | none | 1 to 256 bytes (PAR-21) | true | place name or address entered by the user (REQ-70) |
  | run_mode | enum | none | timed | continuous | true | timed: records are taken for record_time_min then the run stops; continuous: until stopped |
  | record_time_min | int | min | PAR-10 (10) to PAR-11 (43200); required when run_mode is timed | false | time during which the records are taken (REQ-74) |
  | mapping_error_limit_khz | float | kHz | PAR-14 (1) to PAR-13 (20); default PAR-12 (5) | false | limit of the channel-mapping error the user accepts (REQ-50, REQ-75) |
  | time_sources | array of string | none | PAR-09 (1) to PAR-18 (4) entries, each 1 to 255 bytes | true | network time sources of SPEC-07 |
  | declared_min_power_dbm.default | float | dBm | PAR-15 (-130) to PAR-16 (-5) | false | declared minimum received power per channel, same for every channel without an override (DFR-01); absent means not configured |
  | declared_min_power_dbm.channels | map channel number to float | dBm | keys 1 to 199; values PAR-15 to PAR-16 | false | per-channel overrides of the declared minimum received power (DFR-01) |
  | duty_cycle_interval_min | int | min | 1 to 1440; default PAR-17 (60) | false | declared reporting interval of the duty cycle and the Uncertain fraction (REQ-08) |
  | alert.silent_on_air_hours | float | h | PAR-22 (0.1) to PAR-23 (720) | false | on-air hours that define a silent channel (DFR-03); absent means not configured |
  | station_reference_file | string | none | path of 1 to 255 bytes | false | file holding the station-assignment reference (SCH-03); absent means not configured |
  | received_power_limit_dbm.default | float | dBm | PAR-15 (-130) to PAR-16 (-5) | false | limit that applies to the received channel power, same for every channel without an override (REQ-12, REQ-13); absent means no limit is configured |
  | received_power_limit_dbm.channels | map channel number to float | dBm | keys 1 to 199; values PAR-15 to PAR-16 | false | per-channel overrides of the received-power limit |
- **SCH-03 station_assignment_reference** v1.0 (SPEC-06 to CMP-11); format: JSON object in the file named by station_reference_file, UTF-8; compat: Minor: add an optional field. Major: change the meaning of channel or remove a required field.; limits: at most PAR-20 (199) entries; file size at most PAR-19; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | schema_version | string | none | MAJOR.MINOR, major 1 | true | version of this schema |
  | reference_id | string | none | 1 to 64 bytes | true | identifier of the reference, recorded in every report |
  | reference_date | string | none | ISO 8601 date YYYY-MM-DD | true | date of the reference |
  | source | string | none | 1 to 256 bytes (PAR-21) | true | document or list the reference comes from |
  | entries[].channel | int | none | 1 to 199, unique within the file | true | channel number of the FM Technical Plan (centre 88.1 + 0.1 x (channel - 1) MHz) |
  | entries[].station | string | none | 1 to 256 bytes (PAR-21) | true | name of the station assigned to the channel; a channel with no entry is unassigned |
- **SCH-04 config_status** v1.0 (CMP-17 to CMP-12); format: JSON object, UTF-8, one object per change of state and one per scan request; compat: Minor: add an optional field or an enum value at the end. Major: remove or change the meaning of a field.; limits: at most 1024 bytes per message; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | config_state | enum | none | valid | missing | rejected_kept_previous | rejected_defaults | true | result of the last load of site-config.json |
  | config_sha256 | string | none | 64 lowercase hex characters, empty when no file was read | true | sha256 of the active configuration file; recorded with every report so the declared values (DFR-01, DFR-03) are recorded with their configuration |
  | loaded_utc_us | int64 | us | 0 to 9223372036854775807 | true | UTC stamp of the last load, same epoch as SCH-01 |
  | station_reference_state | enum | none | valid | missing | invalid | true | state of the station-assignment reference |
  | reference_id | string | none | 0 to 64 bytes | true | reference_id of the loaded station reference, empty when none |
  | rejected_code | string | none | empty or one of E-CFG-001 to E-CFG-004 | true | code of the error that rejected the last load |

## 4. Parameters
| PAR | Name | Value | Unit | Range | Provenance | Critical | Rationale and sensitivity |
|---|---|---|---|---|---|---|---|
| PAR-10 | record_time_minimum | 10 | min | 10 to 10 min | declarado | true | REQ-74 requires that the user can configure the record-taking time with a minimum of 10 minutes; the configuration rejects a smaller value. Sensitivity: Below 10 min AC-74 fails; above it the user loses short runs. (serves REQ-74; hw_check n/a: a bound on a configuration field) |
| PAR-11 | record_time_maximum | 43200 | min | 4320 to 129600 min | derivado: 30 days x 24 h x 60 min = 43200 min (30-day run of REQ-48) | false | Longest configurable timed run: the 30-day continuous run of REQ-48. Sensitivity: Below 4320 min (72 h, REQ-61) the field run could not be configured as a timed run; the continuous mode (run_mode continuous) covers longer runs. (serves REQ-74, REQ-48, REQ-61; hw_check n/a: a bound on a configuration field) |
| PAR-12 | mapping_error_limit_default | 5 | kHz | 1 to 20 kHz | declarado | true | Default limit of the channel-mapping error: the value of REQ-50. Sensitivity: A larger default lets a mapping error pass that REQ-50 forbids by default. (serves REQ-50, REQ-75; hw_check n/a: a configuration default) |
| PAR-13 | mapping_error_limit_maximum | 20 | kHz | 20 to 20 kHz | declarado | true | REQ-75: the user may adjust the limit of the channel-mapping error up to a maximum of 20 kHz; the configuration rejects a larger value. Sensitivity: Above 20 kHz AC-75 fails. (serves REQ-75; hw_check n/a: a bound on a configuration field) |
| PAR-14 | mapping_error_limit_minimum | 1 | kHz | 0.5 to 5 kHz | propuesto | false | Smallest limit a user may set: below about 1 kHz the limit is finer than the resolution of the frequency check of SPEC-09 and every scan would exceed it. Sensitivity: A smaller minimum lets the user set a limit that always fails; a larger one removes useful tight limits. (serves REQ-75; hw_check n/a: a bound on a configuration field) |
| PAR-15 | declared_min_power_floor | -130 | dBm | -140 to -110 dBm | propuesto | false | Lowest declared minimum received power per channel the configuration accepts (closes the field of DFR-01); about 10 dB below the thermal noise power in 256 kHz of roughly -120 dBm, so no realistic value is refused. The same bound applies to the optional received-power limit of SCH-02 v1.1. Sensitivity: A higher floor refuses valid low declared values; a lower floor accepts values below the receiver noise, which can never be met. (serves REQ-06, REQ-59, REQ-12, REQ-13, REQ-40; hw_check n/a: a bound on a configuration field) |
| PAR-16 | declared_min_power_ceiling | -5 | dBm | -5 to -5 dBm | declarado | false | Highest declared minimum received power per channel: the maximum input power of the SDR. The same bound applies to the optional received-power limit of SCH-02 v1.1. Sensitivity: A higher ceiling would allow a value above what the SDR can take without damage. (serves REQ-06, REQ-59, REQ-12, REQ-13, REQ-40; hw_check n/a: a bound on a configuration field) |
| PAR-17 | duty_cycle_interval_default | 60 | min | 1 to 1440 min | propuesto | false | Default declared reporting interval of the duty cycle and Uncertain fraction (REQ-08 says 'declared', no value): one hour; used by SPEC-12. Sensitivity: Shorter intervals give noisier duty cycles; longer ones hide short outages; no AC threshold depends on it. (serves REQ-08; hw_check n/a: a configuration default) |
| PAR-18 | time_sources_max | 4 | count | 1 to 8 count | propuesto | false | Most network time sources the configuration lists; four allow one fault and one outlier without a listing the board must poll too often. Sensitivity: More sources add network queries; fewer lose fault tolerance. (serves REQ-28; hw_check n/a: a list length) |
| PAR-19 | config_file_max_size | 1048576 | bytes | 65536 to 4194304 bytes | propuesto | false | Largest configuration file accepted: 1 MiB, about 13 times the largest expected file (199 station entries x 400 bytes = 79600 bytes plus about 4 KiB of other fields). Sensitivity: A smaller limit could refuse a full station list; a larger one allows a bad file to occupy memory. (serves REQ-16, REQ-52; hw_check RB-09) |
| PAR-20 | station_entries_max | 199 | count | 199 to 199 count | declarado | false | One station-assignment entry per channel of the FM Technical Plan, channels 1 to 199 (REQ-02). Sensitivity: Fewer entries cannot describe the whole band; more would repeat a channel. (serves REQ-16, REQ-02; hw_check n/a: a list length) |
| PAR-21 | text_field_max_bytes | 256 | bytes | 64 to 1024 bytes | propuesto | false | Longest free-text field (place name or address of REQ-70, station name): 256 bytes of UTF-8. Sensitivity: Shorter limits refuse long addresses; longer limits grow the report. (serves REQ-70, REQ-16; hw_check n/a: a text length) |
| PAR-22 | silent_hours_field_min | 0.1 | h | 0.1 to 1 h | propuesto | false | Lowest value the alert configuration field 'silent on-air hours' (DFR-03) accepts: 6 minutes, above one scan period. The value itself is declared at implementation (DFR window open). Sensitivity: A lower bound lets a single missed scan count as silence. (serves REQ-34; hw_check n/a: a bound on a configuration field) |
| PAR-23 | silent_hours_field_max | 720 | h | 24 to 720 h | derivado: 30 days x 24 h = 720 h | false | Highest value of the 'silent on-air hours' field: 30 days, the longest run of REQ-48. Sensitivity: A value longer than the run could never trigger. (serves REQ-34, REQ-48; hw_check n/a: a bound on a configuration field) |
| PAR-24 | config_retry_interval | 30 | s | 10 to 300 s | propuesto | false | Interval between attempts to read a missing configuration file; 30 s is far below a scan period of minutes for the first valid scan to pick it up. Sensitivity: Shorter intervals add disk reads; longer ones delay recovery. (serves REQ-52; hw_check n/a: one file existence check per interval) |

## 5. Hardware and resource fit
| RB | Resource | Demand (operation written out) | Capacity (HW, SRC) | Margin | Verdict |
|---|---|---|---|---|---|
| RB-09 | storage (final) | 2 copies (active and previous valid) x PAR-19 file limit 1048576 B, held in memory and on disk = 2 x 1048576 B = 2.1 MB | 64000 MB (SRC-03-07 capacity 64 GB (HW-08); RAM 8000 MB (HW-02)) | 99.9 % | fits |

## 6. Behaviour on errors
| ERR | Code | Condition | Response | Retries and limits | Final state |
|---|---|---|---|---|---|
| ERR-04 | E-CFG-001 | site-config.json is missing or unreadable | run with the built-in defaults (PAR-12, PAR-17, run_mode continuous, no declared minimum power, no silent hours, station reference missing); location fields are written as 'not configured'; publish config_state missing | retries unbounded every 30 s, none, interval PAR-24; limit: no limit; the state ends at the first valid load | config-missing (running with defaults) |
| ERR-05 | E-CFG-002 | the file is not valid JSON, lacks a required field or has a field outside its range (including record_time_min below 10, a mapping limit above 20 kHz) | reject the whole file; keep the previous valid configuration, or the defaults of E-CFG-001 when none; publish rejected_kept_previous or rejected_defaults with rejected_code | retries none; limit: a corrected file is read at the next start or reload request | config-rejected (running with the previous valid or default configuration) |
| ERR-06 | E-CFG-003 | the station-assignment reference is missing, malformed or has a duplicate or out-of-range channel | reject the reference only; station_reference_state invalid or missing; the comparison of SPEC-13 gives indeterminate for every channel until a valid reference is loaded | retries none; limit: until the next valid load | reference-invalid (comparison indeterminate) |
| ERR-07 | E-CFG-004 | a configuration or reference file is larger than PAR-19 | reject the file without reading it; same behaviour as E-CFG-002 | retries none; limit: file size above 1048576 bytes | config-rejected (running with the previous valid or default configuration) |

## 7. Verification hooks
- AC-16 (a station-assignment reference is loaded and used, demonstration), AC-70 (location in saved reports, inspection), AC-74 (shortest accepted record time >= 10 min, test), AC-75 (highest accepted mapping limit <= 20 kHz, test), AC-52 (0 lines rewritten, demonstration): defined in the test spec (SPEC-24); the tests of AC-74 and AC-75 submit a value below and above each bound and a value on the bound and read SCH-04.
- Procedure test: PRC-02 executed on a second node (hash before and after).
- hardware-qualification: none for this module.

## 8. Worked check
- AC-74: accepted minimum = PAR-10 = 10 min >= 10 min (equal, threshold met exactly).
- AC-75: accepted maximum = PAR-13 = 20 kHz <= 20 kHz; default PAR-12 = 5 kHz = REQ-50 value.
- Station file size: 199 entries x 400 bytes = 79600 bytes; limit 1048576 bytes -> 13.2 times margin.
- Storage: RB-09: 2 x 1048576 B = 2.1 MB against 64000 MB -> margin 99.9 %.
- DFR-01 range: width = -5 - (-130) = 125 dB; the thermal noise power in 256 kHz is about -120 dBm, so the floor of -130 dBm is 10 dB below it.

## 9. Decisions, provisional values and questions
- Values chosen here are `propuesto`: PAR-14, PAR-15, PAR-17, PAR-18, PAR-19, PAR-21, PAR-22, PAR-24. Declared: PAR-10, PAR-12, PAR-13, PAR-16, PAR-20. Derived: PAR-11, PAR-23.
- Configuration is a file edited on the node, not a web form: logged candidate for the V2 presentation (decision with a provisional value): whether the person wants a web form to enter the location and the record time; provisional value: file only, because the web service has no login (REQ-67) and a form would let anyone change the configuration.
- The 60 min default of PAR-17 and the closed DFR bounds do not touch an AC threshold.
- Reopened once inside 03.3: SPEC-14 found that REQ-12, REQ-13 and REQ-40 need a configurable received-power limit. The change is additive and optional (SCH-02 version 1.0 to 1.1: two optional fields, PRC-01 step 4 checks them, PAR-15 and PAR-16 also bound them); no value, schema or error code that SPEC-07 to SPEC-13 read changed, so those modules are closed `no-op-confirmed`.

## 10. Digest (read by dependants)
- Published parameters: PAR-10 record_time_minimum 10 min; PAR-11 record_time_maximum 43200 min; PAR-12 mapping_error_limit_default 5 kHz; PAR-13 mapping_error_limit_maximum 20 kHz; PAR-15/PAR-16 declared power bounds -130 and -5 dBm; PAR-17 duty_cycle_interval_default 60 min; PAR-20 station_entries_max 199 count; PAR-22/PAR-23 silent hours bounds 0.1 and 720 h.
- Published schemas: SCH-02 site_config v1.1 (adds the optional `received_power_limit_dbm`); SCH-03 station_assignment_reference v1.0; SCH-04 config_status v1.0.
- Constraints the dependants must respect: read the configuration only through SCH-02 and the status only through SCH-04; when `declared_min_power_dbm` is absent, no channel can be released Free; when `alert.silent_on_air_hours` is absent, no silence alert is evaluated; when the station reference is missing or invalid the comparison result is indeterminate for every channel; every report and health record carries `config_sha256`, `config_state`, `reference_id` and the location text; a rejected file never replaces the active configuration.
