# Stage Delivery Document — DEE 01 (Gate 1) — Output O4

_The agent computes and exposes; the person decides. A clean gate means no detectable defect was found, nothing more._

Input: `upstream/problem-baseline.json`, built by an adapter from the approved `define-problem/output/problem-definition.md` (declared deviation, decision V2-04). This output answers the feedback F3 (themes T-01 to T-03); the improvement plan is `rounds/O3/improvement-plan.md`. No new question is raised in this output. Baseline hash: `752a1dc6cba1eec790f2f8955ce394af8a94de1bc74d01dcddf7d78a9faa8f68`. Candidate requirements-baseline hash: `f915b548228e1389d068adc2b6de81dc0f014e048813b034d426bb60d273e980`.

## 1. Summary
- REQ by subtype: funcional=54, no-funcional=9, restriction=11
- LIM: 10   AC: 74   DFR: 5   OQ open: 0
- DFR by responsible stage: Ctx02=2, implementation=3
- Gates: G01-1=pass G01-2=pass G01-3=pass G01-4=pass G01-5=pass NZC-1=pass NZC-2=pass

## 2. Content
- REQ-01 (funcional) [<= 10 s]: The system shall complete a full-band scan of all channels of the FM Technical Plan with a scan period of at most 10 s. (declarado <- STM-235)
- REQ-02 (funcional, limit LIM-02) [<= 107.9 MHz]: The system shall evaluate, in every full-band scan, every channel of the FM Technical Plan, from channel 1 at 88.1 MHz to channel 199 at 107.9 MHz, spaced 100 kHz apart. (derivado <- SRC-01)
- REQ-03 (funcional): The system shall release, for each channel in each full-band scan, an occupancy state of Occupied, Free or Uncertain. (declarado <- STM-173)
- REQ-04 (funcional) [>= 95 %]: When the signal-to-noise ratio of an occupied channel is at least 0 dB, the system shall report the channel as occupied with a detection probability of at least 95%. (declarado <- STM-235)
- REQ-05 (funcional) [<= 5 %]: The system shall report a vacant channel as occupied with a false-alarm probability of at most 5%. (declarado <- STM-235)
- REQ-06 (funcional) [>= 10 dB]: The system shall release a channel as Free only when a signal at the required received power would lie at least 10 dB above the verified noise level and above the active detection threshold. (declarado <- STM-372)
- REQ-07 (funcional): If a channel cannot be released as Free, or its occupancy validity is not valid, then the system shall release its state as Uncertain. (derivado <- STM-373)
- REQ-08 (funcional): The system shall report, for each channel over a declared reporting interval, the duty cycle together with the fraction of Uncertain scans. (declarado <- STM-165)
- REQ-09 (funcional): The system shall record, for each channel in each full-band scan, a calibrated received channel power in dBm at the receiver reference plane. (declarado <- STM-172)
- REQ-10 (funcional) [<= 3 dB]: The system shall report calibrated channel power with an absolute error of at most 3 dB after calibration. (declarado <- STM-235)
- REQ-11 (funcional): The system shall report with each power value its uncertainty as a half-width in dB, together with the basis of that uncertainty. (declarado <- STM-207)
- REQ-12 (funcional): The system shall deliver each required output with its value, its uncertainty, the limit that applies or the recorded absence of one, and the comparison with that limit. (declarado <- STM-179)
- REQ-13 (funcional): If no limit applies to the received channel power, then the system shall record the absence of the limit and shall not present the comparison as within the limit. (derivado <- STM-191)
- REQ-14 (funcional): The system shall not convert an indeterminate, not-configured or assessment-unavailable comparison state into a within-limit or outside-limit state by averaging, rounding, a small interval or a default. (derivado <- STM-215)
- REQ-15 (funcional): The system shall compare, in each scan, the released occupancy state of each channel with the station-assignment reference of the site and record the result as consistent, unassigned-occupied, assigned-free or indeterminate. (declarado <- STM-218)
- REQ-16 (funcional): The system shall accept a site-specific station-assignment reference and shall use it for the occupancy comparison. (derivado <- STM-025)
- REQ-17 (funcional): The system shall apply to every power measurement an amplitude correction established against a reference source whose level is traceable to a national or international standard. (derivado <- STM-254)
- REQ-18 (funcional): The system shall retain, for every calibration, its record identifier, the applicable hardware and firmware configuration, the reference plane, the reference source and its validity state. (declarado <- STM-253)
- REQ-19 (funcional): The system shall support a periodic verification of the amplitude correction at intervals not exceeding a declared interval. (derivado <- STM-258)
- REQ-20 (restriction): The reference used to verify the absolute power accuracy shall be an instrument different from, and with traceability independent of, the reference used to establish the amplitude correction. (declarado <- STM-255)
- REQ-21 (funcional): If the active amplitude correction can no longer be demonstrated, then the system shall flag the affected records and shall not release their power values. (derivado <- STM-439)
- REQ-22 (restriction): The system shall not use automatic gain control. (derivado <- STM-239)
- REQ-23 (funcional): The system shall record the individual gain settings and the amplifier state with each acquisition. (declarado <- STM-238)
- REQ-24 (funcional): If any retained raw sample of a capture is at converter full scale, then the system shall flag the affected records as clipped and shall not release their power values. (derivado <- STM-308)
- REQ-25 (funcional): If a receive overflow or a dropped frame occurs during a full-band scan, then the system shall flag the records of that scan, shall not release their power values and shall release their occupancy states as Uncertain. (derivado <- STM-450)
- REQ-26 (funcional): The system shall detect and count the frames of the acquisition stream that are lost. (derivado <- STM-449)
- REQ-27 (funcional): The system shall emit a health record for every full-band scan that includes the receive-overflow count, the dropped-frame count and the number of records published. (derivado <- STM-447)
- REQ-28 (funcional) [<= 1 ms]: The system shall timestamp each full-band scan in UTC with a resolution of at most 1 ms. (derivado <- STM-177)
- REQ-29 (funcional): The system shall retain with each calibrated power value in the saved screening report, in addition to the content of REQ-62, the gain state used and the identifier of the applicable calibration record, so that provenance can be reconstructed from the report. (derivado <- STM-435)
- REQ-30 (funcional): The system shall retain in the saved screening report, in addition to the content of REQ-62, the inputs of each released occupancy state, so that every released Free state in the report can be re-checked. (derivado <- STM-438)
- REQ-31 (restriction): The system shall not save the real-time monitoring records to disk. (declarado <- rounds/O1/response-form.md:5)
- REQ-32 (funcional): The system shall identify every record, report and dashboard as screening evidence and not as a compliance determination. (derivado <- STM-441)
- REQ-33 (restriction): The system shall not independently establish formal regulatory compliance or non-compliance in any alert, record or report. (declarado <- STM-153)
- REQ-34 (funcional) [> 90 %]: If the occupancy comparison of a station that was previously above 90% duty cycle is assigned-free for a declared number of on-air hours, then the system shall raise a channel-silent alert. (derivado <- STM-463)
- REQ-35 (funcional): The system shall not count Uncertain observations toward the silence of a channel. (declarado <- STM-464)
- REQ-36 (funcional): If a monitored FM channel is occupied and not assigned in the station-assignment reference, then the system shall raise an unexpected-occupancy alert. (derivado <- STM-465)
- REQ-37 (funcional) [>= 3 count]: If no health record is received for three scan periods, then the system shall raise a sensor-offline alert. (derivado <- STM-466)
- REQ-38 (funcional): If the calibration cannot be demonstrated in any capture of a scan, or the verification interval expires within a declared margin, then the system shall raise a calibration-not-demonstrated alert. (derivado <- STM-467)
- REQ-39 (funcional) [> 6 dB]: If the median noise floor shifts by more than 6 dB over 24 h, then the system shall raise a noise-floor-drift alert. (derivado <- STM-468)
- REQ-40 (funcional): While no limit is configured for the received channel power, the system shall not raise an alert from that power. (declarado <- STM-462)
- REQ-41 (funcional): The system shall provide a web view of channel power by frequency and time. (declarado <- STM-452)
- REQ-42 (funcional): The system shall provide a web view of the current power spectrum with channel markers. (declarado <- STM-454)
- REQ-43 (funcional) [= 24 h]: The system shall provide a web view of the power and duty cycle of selected stations over the last 24 h. (declarado <- STM-455)
- REQ-44 (funcional): The system shall provide a web view of node status that shows online status, last scan age, noise-floor drift, receive-overflow count and dropped-frame count. (declarado <- STM-456)
- REQ-45 (funcional): The system shall draw only released outputs in the power and occupancy views and, for a retained power value that is not released, shall show the validity states and flags of the channel instead. (declarado <- STM-457)
- REQ-46 (funcional): The system shall present the raised alerts to personnel in the web view. (propuesto)
- REQ-47 (funcional): The system shall provide personnel with calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts and other technical evidence for review. (derivado <- STM-152)
- REQ-48 (no-funcional) [>= 95 %]: The system shall be available for at least 95% of a continuous 30-day run. (declarado <- STM-235)
- REQ-49 (no-funcional) [<= 3 count]: The system shall be counted as available at a time when a complete full-band scan record exists within the preceding three scan periods. (derivado <- STM-505)
- REQ-50 (no-funcional) [<= 5 kHz]: By default, the system shall map spectral content to channel frequency with an error of at most 5 kHz at 100 MHz. (declarado <- STM-235)
- REQ-51 (no-funcional): The measurement, the screening and the evidence reports shall be reproducible when repeated at another site. (declarado <- FB-1/OQ-03)
- REQ-52 (no-funcional): The software of the system shall allow another node to be added and configured without rewriting code. (declarado <- FB-3/OQ-10)
- REQ-53 (restriction) [<= 3200 USD]: The cost of one complete monitoring node shall not exceed 3200 dollars, not counting calibration references or licences. (derivado <- FB-1/OQ-02)
- REQ-54 (restriction): The monitoring node shall use the HackRF One as its receiver. (declarado <- FB-1/OQ-01)
- REQ-55 (funcional): The system shall characterize the usable dynamic range and compression behaviour of the receiver for the deployed gain configuration. (declarado <- STM-243)
- REQ-56 (funcional): The system shall record, per device, the state of its frequency reference and any correction needed to preserve the mapping of spectrum to channel frequency. (derivado <- STM-246)
- REQ-57 (no-funcional): The system shall sustain acquisition at the deployed sample rate without receive overflow and without dropped frames. (derivado <- STM-325)
- REQ-58 (restriction): The measurement configuration shall be the configuration used to establish the active calibration. (declarado <- STM-329)
- REQ-59 (funcional) [>= 10 dB]: The system shall show in the saved screening report, in addition to the content of REQ-62, for every channel released as Free, that no detection occurred, that the occupancy validity was valid, that the release margin was at least 10 dB, and that the detection threshold did not exceed the declared minimum received power. (derivado <- STM-503)
- REQ-60 (funcional): The validation record shall identify the independent reference used to verify power accuracy and its applicable uncertainty. (declarado <- STM-425)
- REQ-61 (funcional) [>= 72 h]: The monitoring capability shall be field-validated by a continuous run of 72 h at a site with a published FM station list. (derivado <- STM-470)
- REQ-62 (funcional): The system shall save to disk a screening report of the screening service that contains the results of the screening, the date and time records, the execution time and the location information, for the user to review. (declarado <- rounds/O2/response-form.md:5)
- REQ-63 (restriction) [= 120 V]: The node shall operate connected to the electrical mains supply at 120 V. (declarado <- rounds/O2/response-form.md:6)
- REQ-64 (no-funcional): The node shall operate both indoors and outdoors. (declarado <- rounds/O1/response-form.md:6)
- REQ-65 (no-funcional): The node shall be enclosed so that dust and rain do not enter it. (declarado <- rounds/O1/response-form.md:6)
- REQ-66 (no-funcional, limit LIM-10) [<= 40 degC]: The node shall operate at ambient temperatures up to 40 degC. (derivado <- rounds/O1/response-form.md:6)
- REQ-67 (restriction): The system shall give every user access to the web view and to the saved screening reports and shall not restrict that access by role or by any other means. (declarado <- rounds/O1/response-form.md:7)
- REQ-69 (funcional, limit LIM-08) [= 256 kHz]: The system shall integrate the received power of each channel over a bandwidth of 256 kHz. (derivado <- rounds/O1/response-form.md:8)
- REQ-70 (funcional): The system shall let the user enter the location information of the node: country, city, and place name or address. (declarado <- rounds/O2/response-form.md:5)
- REQ-71 (restriction): The node shall not include a GPS receiver. (declarado <- rounds/O2/response-form.md:5)
- REQ-72 (restriction) [= 60 Hz]: The node shall operate connected to the electrical mains supply at 60 Hz. (declarado <- rounds/O2/response-form.md:6)
- REQ-73 (funcional): While a screening run is in progress, the system shall save its results to disk as they are produced, so that a record of what was done remains if the node stops. (declarado <- rounds/O2/response-form.md:6)
- REQ-74 (funcional) [>= 10 min]: The system shall let the user configure the time during which the records are taken, with a minimum of 10 minutes. (declarado <- rounds/O2/response-form.md:9)
- REQ-75 (funcional) [<= 20 kHz]: The system shall let the user adjust the limit of the channel-mapping error, up to a maximum of 20 kHz. (declarado <- rounds/O3/response-form.md:8)
- LIM-01: receiver tuning range, lower edge >= 1 MHz, sense=piso (declarado <- SRC-11)
- LIM-02: receiver tuning range, upper edge <= 6000 MHz, sense=techo (derivado <- SRC-11)
- LIM-03: receiver supported sample rate <= 20 Msps, sense=techo (derivado <- SRC-11)
- LIM-04: receiver converter resolution <= 8 count, sense=techo (derivado <- SRC-11)
- LIM-05: relative frequency tolerance of the stock reference crystal <= 20 dimensionless, sense=techo (derivado <- STM-245)
- LIM-06: receiver LNA gain, upper edge <= 40 dB, sense=techo (derivado <- STM-236)
- LIM-07: receiver RF amplifier gain <= 14 dB, sense=techo (derivado <- STM-236)
- LIM-08: necessary bandwidth of a stereophonic FM emission <= 256 kHz, sense=techo (declarado <- SRC-01)
- LIM-09: slow variation of received power of a fixed link over a day <= 10 dB, sense=techo (derivado <- STM-481)
- LIM-10: ambient temperature at the site <= 40 degC, sense=techo (derivado <- rounds/O1/response-form.md:6)
- AC-01 for REQ-01: interval between consecutive full-band scan start timestamps (maximum over the run) <= 10 s, method=test, when: over a declared run in the deployment configuration; an interval interrupted by a recorded watchdog restart is excluded (declarado)
- AC-02 for REQ-02: share of full-band scans that carry a record for every channel of the FM Technical Plan >= 100 %, method=inspection, when: capture and scan plan declared for the deployment configuration; channels 1 to 199 (derivado)
- AC-03 for REQ-03: share of channel-scan records that carry a released state of Occupied, Free or Uncertain >= 100 %, method=inspection, when: saved screening reports of the validation set and of the field run (derivado)
- AC-04 for REQ-04: detection probability on ground-truth-occupied observations with SNR at least 0 dB >= 95 %, method=test, when: acceptance set only, at least 20 observations from at least 10 distinct channels, no channel above 20% of the denominator, independent reference (declarado)
- AC-05 for REQ-05: false-alarm probability on ground-truth-vacant observations <= 5 %, method=test, when: same acceptance set; vacancy confirmed by an independent reference (declarado)
- AC-06 for REQ-06: smallest margin between the required received power and the verified noise level in records released as Free >= 10 dB, method=inspection, when: saved screening reports of the validation set and of the field run; one violating record fails (declarado)
- AC-07 for REQ-07: share of channel-scan records without a valid occupancy validity or without a Free-release that are released as Free <= 0 %, method=inspection, when: saved screening reports of the validation set and of the field run (derivado)
- AC-08 for REQ-08: share of channels with a duty cycle and an Uncertain fraction reported for each reporting interval >= 100 %, method=inspection, when: intervals in which at least one scan is Occupied or Free (derivado)
- AC-09 for REQ-09: share of channel-scan records carrying a calibrated power in dBm at the receiver reference plane >= 100 %, method=inspection, when: saved screening reports; integration bandwidth as in REQ-69 (derivado)
- AC-10 for REQ-10: absolute difference between the reported channel power and a qualified independent reference <= 3 dB, method=test, when: at least 10 distinct channels; each difference with its expanded uncertainty subtracted from the limit; an inconclusive channel prevents acceptance (declarado)
- AC-11 for REQ-11: share of power values reported with a half-width uncertainty in dB and its basis >= 100 %, method=inspection, when: saved screening reports (declarado)
- AC-12 for REQ-12: share of outputs delivered with value, uncertainty, limit or recorded absence, and comparison >= 100 %, method=inspection, when: saved screening reports (declarado)
- AC-13 for REQ-13: share of records without a limit that present the comparison as within the limit <= 0 %, method=inspection, when: saved screening reports while no limit is configured (derivado)
- AC-14 for REQ-14: number of comparison states converted from indeterminate, not configured or unavailable to within or outside the limit <= 0 count, method=inspection, when: saved screening reports over the validation set and field run (derivado)
- AC-15 for REQ-15: share of channel-scan records carrying an occupancy comparison result >= 100 %, method=inspection, when: site with a station-assignment reference loaded (declarado)
- AC-16 for REQ-16: a station-assignment reference of the site is loaded and used by the comparison >= 1 count, method=demonstration, when: site configuration with at least one loaded reference (derivado)
- AC-17 for REQ-17: share of power measurements carrying a correction established against a traceable reference >= 100 %, method=inspection, when: calibration record names the source, its calibration date and its uncertainty (derivado)
- AC-18 for REQ-18: share of calibrations whose record holds the identifier, configuration, reference plane, reference source and validity state >= 100 %, method=inspection, when: calibration records (declarado)
- AC-19 for REQ-19: longest time between two passing verifications of the amplitude correction <= deferred through DFR-02, bracket sin cota s, method=test, when: bound is the declared verification interval, deferred through DFR-02 (propuesto)
- AC-20 for REQ-20: number of verifications in which the verification reference coincides with the reference that established the correction <= 0 count, method=inspection, when: calibration and validation records (declarado)
- AC-21 for REQ-21: number of power values released while the active correction cannot be demonstrated <= 0 count, method=test, when: fault injection: expired verification, drifted correction (derivado)
- AC-22 for REQ-22: number of acquisitions made with automatic gain control enabled <= 0 count, method=inspection, when: configuration record of each acquisition (derivado)
- AC-23 for REQ-23: share of acquisitions whose record holds the gain settings and the amplifier state >= 100 %, method=inspection, when: saved screening reports (declarado)
- AC-24 for REQ-24: number of power values released from a capture with a full-scale sample <= 0 count, method=test, when: fault injection with a full-scale signal (derivado)
- AC-25 for REQ-25: number of power values released, and of occupancy states released other than Uncertain, in scans with an overflow or a dropped frame <= 0 count, method=test, when: fault injection: throttled host, paused subscriber (derivado)
- AC-26 for REQ-26: share of injected frame losses counted as dropped frames >= 100 %, method=test, when: fault injection: paused subscriber (derivado)
- AC-27 for REQ-27: share of full-band scans with a health record holding the three counts >= 100 %, method=inspection, when: saved screening reports over the field run (derivado)
- AC-28 for REQ-28: resolution of the scan timestamp <= 1 ms, method=inspection, when: saved screening reports, UTC (derivado)
- AC-29 for REQ-29: share of calibrated power records that name the gain state and the calibration record >= 100 %, method=inspection, when: saved screening reports; calibration record resolvable from persistent data (declarado)
- AC-30 for REQ-30: share of released Free states that can be re-checked from the stored inputs >= 100 %, method=inspection, when: saved screening reports of the validation set and of the field run (declarado)
- AC-31 for REQ-31: real-time monitoring records saved to disk outside the screening report <= 0 count, method=inspection, when: disk of the node after a field run (declarado)
- AC-32 for REQ-32: share of records, reports and dashboards identified as screening evidence >= 100 %, method=inspection, when: dashboard panels and exported reports (derivado)
- AC-33 for REQ-33: number of alerts, records or reports stating compliance or non-compliance <= 0 count, method=inspection, when: all alert texts and report templates (declarado)
- AC-34 for REQ-34: number of channel-silent alerts not raised when the silence condition holds <= deferred through DFR-03, bracket sin cota count, method=test, when: replayed or simulated assignment-free station; threshold hours deferred through DFR-03 (propuesto)
- AC-35 for REQ-35: number of Uncertain observations counted toward silence <= 0 count, method=test, when: simulated Uncertain observations (declarado)
- AC-36 for REQ-36: number of unexpected-occupancy alerts not raised for an occupied unassigned channel <= 0 count, method=test, when: replayed signal on an unassigned channel (derivado)
- AC-37 for REQ-37: number of sensor-offline alerts not raised when no health record arrives for three scan periods <= 0 count, method=test, when: node stopped for more than three scan periods (derivado)
- AC-38 for REQ-38: number of calibration-not-demonstrated alerts not raised when the condition holds <= 0 count, method=test, when: expired verification interval (derivado)
- AC-39 for REQ-39: number of noise-floor-drift alerts not raised when the median shifts by more than 6 dB over 24 h <= 0 count, method=test, when: simulated noise-floor shift (derivado)
- AC-40 for REQ-40: number of alerts raised from received channel power while no limit is configured <= 0 count, method=inspection, when: alert rule set (declarado)
- AC-41 for REQ-41: the web view of channel power by frequency and time is available >= 1 count, method=demonstration, when: field run data (declarado)
- AC-42 for REQ-42: the web view of the current power spectrum with channel markers is available >= 1 count, method=demonstration, when: field run data (declarado)
- AC-43 for REQ-43: the web view of power and duty cycle of selected stations over 24 h is available >= 1 count, method=demonstration, when: field run data (declarado)
- AC-44 for REQ-44: the web view of node status shows the five listed quantities >= 5 count, method=demonstration, when: field run data (declarado)
- AC-45 for REQ-45: number of unreleased power values drawn in the power and occupancy views <= 0 count, method=inspection, when: records with a power value retained and not released (declarado)
- AC-46 for REQ-46: the web view shows the raised alerts >= 1 count, method=demonstration, when: a raised alert (propuesto)
- AC-47 for REQ-47: share of the listed evidence items available to personnel >= 100 %, method=demonstration, when: measurements, records, quality indicators, uncertainty, alerts (derivado)
- AC-48 for REQ-48: available time over a continuous run >= 95 %, method=test, when: 30-day run; the 72 h field run does not verify availability; mains supply continuous, as guaranteed by the user (AS-01) (declarado)
- AC-49 for REQ-49: share of time points counted as available using the definition of the requirement >= 95 %, method=analysis, when: 30-day window; share of records in each validity state reported with the result (derivado)
- AC-50 for REQ-50: channel-mapping error plus the expanded uncertainty of the source frequency <= 5 kHz, method=test, when: continuous-wave tones at the centre of at least five channels, including the lowest and the highest, with at least one channel for each capture; default configuration (declarado)
- AC-51 for REQ-51: agreement of measurement and screening results between the first site and another site >= deferred through DFR-04, bracket sin cota %, method=test, when: procedure and agreement rule deferred through DFR-04 (propuesto)
- AC-52 for REQ-52: lines of code rewritten to add and configure another node <= 0 count, method=demonstration, when: another node added and configured by configuration only (declarado)
- AC-53 for REQ-53: cost of one complete monitoring node, without calibration references or licences <= 3200 USD, method=inspection, when: prices at the date of the acceptance review; dollars read as US dollars (derivado)
- AC-54 for REQ-54: monitoring nodes whose receiver is not a HackRF One <= 0 count, method=inspection, when: delivered node (declarado)
- AC-55 for REQ-55: number of deployed gain configurations with a documented dynamic range and compression characterization >= 1 count, method=test, when: bench characterization at the deployed gain configuration (derivado)
- AC-56 for REQ-56: share of devices with a recorded frequency-reference state >= 100 %, method=inspection, when: device records (derivado)
- AC-57 for REQ-57: sample loss and host-buffer overrun events in a continuous run at the deployed sample rate <= 0 count, method=test, when: 60 s bench run and the field run, as in the bench bring-up (derivado)
- AC-58 for REQ-58: number of scans run with a configuration different from the one of the active calibration record <= 0 count, method=inspection, when: configuration record of each scan (declarado)
- AC-59 for REQ-59: share of Free records showing the release conditions >= 100 %, method=inspection, when: saved screening reports of the validation set and of the 72 h field run (declarado)
- AC-60 for REQ-60: share of validation records that identify the independent reference and its uncertainty >= 100 %, method=inspection, when: validation records (declarado)
- AC-61 for REQ-61: duration of the continuous field run >= 72 h, method=test, when: site with a published FM station list and at least the minimum vacant channels per capture; independent reference logging for at least 6 h of it (derivado)
- AC-62 for REQ-62: share of the four content items (screening results, date and time records, execution time, location information) present in the saved screening report >= 100 %, method=inspection, when: screening report saved after a run (derivado)
- AC-63 for REQ-63: share of acceptance runs in which the node is powered from the mains supply >= 100 %, method=demonstration, when: acceptance runs in the field on a 120 V and 60 Hz supply (derivado)
- AC-64 for REQ-64: installation types (indoor, outdoor) in which the node meets its requirements >= 2 count, method=demonstration, when: one field run in each installation type (derivado)
- AC-65 for REQ-65: dust and water ingress into the enclosure <= 0 count, method=test, when: dust and rain exposure whose severity is set by DFR-05 (derivado)
- AC-66 for REQ-66: highest ambient temperature at which the node meets all its requirements >= 40 degC, method=test, when: node running at the stated ambient temperature (derivado)
- AC-67 for REQ-67: users or roles denied access to the web view or to the saved screening reports <= 0 count, method=demonstration, when: users of the network to which the node is connected (derivado)
- AC-69 for REQ-69: integration bandwidth used for the channel power >= 256 kHz, method=inspection, when: configuration record of the calibration and of each scan (derivado)
- AC-70 for REQ-70: share of saved screening reports that carry the location entered by the user >= 100 %, method=inspection, when: location entered before the run (derivado)
- AC-71 for REQ-71: GPS receivers in the node <= 0 count, method=inspection, when: delivered node (declarado)
- AC-72 for REQ-72: share of acceptance runs in which the node is powered from a 60 Hz mains supply >= 100 %, method=demonstration, when: acceptance runs in the field (derivado)
- AC-73 for REQ-73: share of the results produced before an interruption that are in the saved screening report >= 100 %, method=test, when: power removed from the node in the middle of a run (derivado)
- AC-74 for REQ-74: shortest time for taking records that the system accepts when the user configures it >= 10 min, method=test, when: attempt to configure a shorter time is rejected (declarado)
- AC-75 for REQ-75: highest mapping-error limit that the system accepts from the user <= 20 kHz, method=test, when: attempt to set a larger limit is rejected (declarado)
- DFR-01: governs REQ-06, stage implementation, bracket sin cota, material=true, closure: A value of the declared minimum received power per channel is set in the site configuration and recorded with it.
- DFR-02: governs REQ-19, stage implementation, bracket sin cota, material=false, closure: A verification interval and an expiry margin are declared in the calibration record and recorded with it.
- DFR-03: governs REQ-34, stage implementation, bracket sin cota, material=false, closure: The number of on-air hours that defines a silent channel is declared in the alert configuration.
- DFR-04: governs REQ-51, stage Ctx02, bracket sin cota, material=true, closure: The procedure for repeating the measurement and the screening at another site, and the agreement rule between the two sites, are defined and approved by the person.
- DFR-05: governs REQ-65, stage Ctx02, bracket sin cota, material=false, closure: A test severity for dust and rain exposure is defined, as a protection rating or an equivalent exposure condition.

## 3. What the agent decided
- Proposed thresholds without a declared anchor: AC-19, AC-34, AC-46, AC-51 (each carries a deferral or is a whole proposed item; no number was invented)
- Whole proposed items: REQ-46, AC-46
- Transfer discards: STM-006[not-a-requirement], STM-231[not-a-requirement], STM-232[not-a-requirement], STM-301[not-a-requirement], STM-304[not-a-requirement], STM-404[not-a-requirement], STM-405[not-a-requirement], STM-415[not-a-requirement], STM-424[not-a-requirement], STM-475[not-a-requirement], STM-509[out-of-scope], STM-510[out-of-scope], STM-513[not-a-requirement]
- Downgrades: none
- Relaxations: confirmed by the person (theme T-03, line rounds/O3/response-form.md:10): REQ-31, REQ-29, REQ-30, REQ-21, REQ-25, AC-48, and the removal of the proposed REQ-68 and AC-68. The proposed REQ-46 is approved by the same line
- Omission candidates rejected: OMC-01 (not-a-gap: ENV-07). Attended by adding the anchor to an existing REQ: 
_No prose justification. The decision is judged on the result._

## 4. What remains open
- DFR-01: governs REQ-06 | stage implementation | closure A value of the declared minimum received power per channel is set in the site configuration and recorded with it. | bracket sin cota | material=true
- DFR-02: governs REQ-19 | stage implementation | closure A verification interval and an expiry margin are declared in the calibration record and recorded with it. | bracket sin cota | material=false
- DFR-03: governs REQ-34 | stage implementation | closure The number of on-air hours that defines a silent channel is declared in the alert configuration. | bracket sin cota | material=false
- DFR-04: governs REQ-51 | stage Ctx02 | closure The procedure for repeating the measurement and the screening at another site, and the agreement rule between the two sites, are defined and approved by the person. | bracket sin cota | material=true
- DFR-05: governs REQ-65 | stage Ctx02 | closure A test severity for dust and rain exposure is defined, as a protection rating or an equivalent exposure condition. | bracket sin cota | material=false
- Open questions: none. Assumption recorded from the feedback: AS-01 — the user guarantees a continuous mains supply (owner: the user (ANE); closure: the user confirms the continuity of supply at each installation before the acceptance run)
- Not acceptable until closure (computed): AC-06, AC-19, AC-34, AC-38, AC-51, AC-65, REQ-06, REQ-19, REQ-34, REQ-38, REQ-51, REQ-65

## 5. Gate result
- **G01-1** — pass. Evidence: upstream status frozen; stored hash 752a1dc6cba1… equals the recomputed hash; record.upstream_baseline_hash equals it; 0 open inherited OQ; 11 of 11 sources have a snapshot; 0 seeded requirements in the baseline, so none is missing.
- **G01-2** — pass. Evidence: no quantitative REQ lacks value, unit or operator (none); no LIM is propuesto; units outside the closed list: Hz (USD is a currency, compared with nothing; Msps is a frequency-dimension sample rate).
- **G01-3** — pass. Evidence: REQ-02 107.9 MHz <= against LIM-02 <= 6000 MHz; REQ-66 40 degC <= against LIM-10 <= 40 degC; REQ-69 256 kHz <= against LIM-08 <= 256 kHz. The lowest channel, 88.1 MHz, is also above LIM-01 (1 MHz)..
- **G01-4** — pass. Evidence: 74 REQ and 74 AC; every REQ has at least one AC (missing: none); every AC has the five elements or a bracket and DFR (incomplete: none); methods in the closed set (outside: none).
- **G01-5** — pass. Evidence: K1: 7 of 7 objectives and K2: 7 of 7 in-scope elements covered by a requirement; K3: 0 active obligations in the baseline (Ctx 00 found none for this system), so nothing to dispose.
- **NZC-1** — pass. Evidence: 50 statements transferred: 37 adopted by a REQ naming them in deriva_de, 13 discarded with a code; undisposed: none; both: none.
- **NZC-2** — pass. Evidence: 5 DFR, each with the four fields, a declared materiality and the explicit sin cota; missing field: none.

Coverage by upstream item (sufficiency is NOT judged by the gate):
- OBJ-01: REQ-01, REQ-02, REQ-25, REQ-26, REQ-27, REQ-28, REQ-31, REQ-57, REQ-37, REQ-44, REQ-48, REQ-49, REQ-54, REQ-62, REQ-63, REQ-64, REQ-65, REQ-66, REQ-72, REQ-73
- OBJ-02: REQ-02, REQ-09, REQ-10, REQ-11, REQ-17, REQ-18, REQ-19, REQ-20, REQ-60, REQ-21, REQ-22, REQ-23, REQ-24, REQ-29, REQ-55, REQ-56, REQ-58, REQ-38, REQ-50, REQ-61, REQ-69, REQ-75
- OBJ-03: REQ-01, REQ-02, REQ-03, REQ-04, REQ-05, REQ-06, REQ-07, REQ-08, REQ-59, REQ-15, REQ-24, REQ-25, REQ-30, REQ-50, REQ-61, REQ-75
- OBJ-04: REQ-52 <- single requirement
- OBJ-05: REQ-53 <- single requirement
- OBJ-06: REQ-29, REQ-30, REQ-58, REQ-51
- OBJ-07: REQ-11, REQ-12, REQ-13, REQ-14, REQ-15, REQ-16, REQ-32, REQ-33, REQ-47, REQ-34, REQ-35, REQ-36, REQ-37, REQ-38, REQ-39, REQ-40, REQ-41, REQ-42, REQ-43, REQ-44, REQ-45, REQ-46, REQ-62, REQ-67, REQ-70, REQ-73, REQ-74
- IN-01: REQ-01, REQ-02, REQ-03, REQ-09, REQ-15, REQ-31, REQ-62, REQ-69, REQ-73, REQ-74, REQ-75
- IN-02: REQ-17, REQ-18, REQ-19, REQ-20
- IN-03: REQ-41, REQ-42, REQ-43, REQ-44, REQ-45, REQ-46, REQ-67
- IN-04: REQ-52 <- single requirement
- IN-05: REQ-12, REQ-32, REQ-47, REQ-62, REQ-70
- IN-06: REQ-60, REQ-61
- IN-07: REQ-53, REQ-54, REQ-63, REQ-64, REQ-65, REQ-66, REQ-72, REQ-71
- Active obligations: none in the baseline
- Independent review mode: `inline` (no subagent was launched because none was requested; the context is shared with the author, so the review is less reliable). It returned 18 tuples; 1 were unmatched and attended as listed in section 3.

Warnings (non-blocking):
- Vagueness lexicon: none
- Uncited limit: none (every LIM carries a citation)
- Single-requirement anchors: OBJ-04, OBJ-05, IN-04
- Provisional target: the power-accuracy target of REQ-10 is marked provisional by the source ([cite STM-235], item DI-08 of the input register); it is carried as declared and not deferred
- Superseded input values: the 87.5 MHz band edge, the 200 kHz channel width and the five-sensor scalability target of the input are replaced by the Ctx 00 decisions (ASM-05, ASM-06); they were not carried into any REQ
- Possible boundary effect: the answer to OQ-01 changes how OBJ-01 (recording over time) and IN-01 (logging) are met, by the saved screening report and not by saved real-time records; Ctx 00 text is unchanged and the row is classified R1; tell me if it must go to Ctx 00 (R0)
- Adjacent-channel overlap: channels are 100 kHz apart and the integration bandwidth is 256 kHz (REQ-69), so the integration windows of neighbouring channels overlap; Ctx 02 must take this into account
- Left as written by the approval of T-03: REQ-48 (continuous 30-day run) next to the configurable run time of REQ-74; REQ-43 and REQ-39 (24 h) next to REQ-74 with no maximum; REQ-29, REQ-30 and REQ-59 (report content beyond REQ-62). Not applied, clarification requested (see section 6): the minimum of 200 kHz in T-01 and the ">= 5 dB" of T-02
- Units outside the closed list: V and degC (and USD) are compared with nothing; min is a time

## 6. Pending decision (human judgement, not a gate)
1. Is each requirement necessary and correct?
2. Is coverage sufficient? (see the per-upstream table in section 5)
3. Is each deferral immaterial? (brackets in section 4; DFR-01 and DFR-04 are declared material)
4. Can Ctx 02 compare alternatives without inventing?
5. T-01: you wrote a limit of 20 kHz and a minimum of 200 kHz; the minimum is larger than the limit, so I applied only the limit (REQ-75). What minimum did you mean (for example 200 Hz)?
6. T-02: ">= 5 dB" does not fit REQ-05 (false-alarm probability in %). Did you mean REQ-06, the Free-release margin, now >= 10 dB?
Computed verdict: APROBAR_CON_APLAZAMIENTO. No question is open; items 5 and 6 of section 6 are clarifications of the feedback, not new questions. The approval of T-03 covers the rest of the document.
ACTION REQUIRED: a person signs -> APROBAR or AJUSTAR. The agent does not sign.
