# V2 — Final specification — presentation R1
_The agent proposes; the person decides. A gate PASS means no defect was found. Generated 2026-11-12T16:22:05Z._

## 1. Open questions (all states; those with gate V2 block approval)
- **Q-03-02** [decision, G-PROC, gate V2] BLOCKING — Which numbers complete the reproducibility rule that you approved in Ctx 02 (DFR-04): how many of the 12 comparison points must agree, and how many vacant observations each site needs? — state open; provisional: O1 (used in SPEC-20, SPEC-24). Options: O1 Coverage factor k = 2; at least 10 of 12 points with En <= 1 and none above 6 dB; at least 60 vacant observations from 10 channels (the values written in SPEC-20) (effect: a good pair of nodes is accepted in 98.5 % of repetitions; a 3 dB bias between sites is accepted with probability below 1e-6; 0 extra cost) / O2 Same, but at least 11 of 12 points (effect: a good pair is rejected in 10 % of repetitions; the same bias detection; a repeat may need to be run twice) / O3 Same, but all 12 points (effect: a good pair is rejected in 43 % of repetitions; not workable with k = 2)
- **Q-03-03** [decision, G-RESOURCE, gate V2] BLOCKING — How should the web service protect the acquisition without restricting access (REQ-67 against REQ-57)? — state open; provisional: O1 (used in SPEC-18, SPEC-22). Options: O1 At most 8 requests processed at once, 64 waiting up to 30 s, a busy answer only beyond that, downloads at 20 MB/s in all; nobody refused by who they are (effect: acquisition protected (web unit capped at one core); a very large burst may get a busy answer and retry; 197 MB of memory) / O2 No limit on clients or download speed (effect: no client ever gets a busy answer; a burst or a large download can take processor and card time and cause receive overflows or a late report write) / O3 At most 2 requests at once and 8 waiting (effect: less memory (about 60 MB) and less load; a team of 8 readers waits for each other and sees busy answers sooner)
- **Q-03-04** [decision, G-PARAM, gate V2] BLOCKING — Must the sensor-offline alert also fire when the node keeps sending health records but every scan fails (for example the radio is unplugged)? — state open; provisional: O1 (used in SPEC-17, SPEC-19, SPEC-21). Options: O1 Yes: a health record counts only if it reports at least one published record; the alert fires 18 s after the last such record (effect: a disconnected radio is reported offline after 18 s; 0 extra parts; reads REQ-37 by its intent) / O2 No: the alert fires only when no health record at all arrives for three scan periods (the literal wording) (effect: a disconnected radio sends failed-scan health records and raises no alert; the failure shows only in the records and the node status)
- **Q-03-05** [decision, G-PARAM, gate V2] BLOCKING — What do the 'on-air hours' of the channel-silent alert mean, given that the station reference holds no broadcast schedule? — state open; provisional: O1 (used in SPEC-17, SPEC-24). Options: O1 Every hour in which the assigned channel is observed assigned-free counts as an on-air hour (no schedule) (effect: no new field; a station that is legitimately off at night is reported after the declared hours of continuous silence; 0 extra cost) / O2 Add a broadcast schedule per station to the reference and count only scheduled hours (effect: a new field in the reference file and in SPEC-06, one more test; the person must keep the schedules; fewer false silence alerts for stations that sign off)
- **Q-03-06** [decision, G-PARAM, gate V2] BLOCKING — What should the node do when the card is full of reports and no old segment may be deleted yet? — state open; provisional: O1 (used in SPEC-15). Options: O1 Delete the oldest closed segments beyond 30 days; if none is old enough, stop writing the report and keep monitoring (flagged) (effect: monitoring and availability continue; results after that point are not saved until space is freed; 30 days are guaranteed) / O2 Stop monitoring so that no result is produced without being saved (effect: every produced result is saved; the node is unavailable until space is freed (counts against the 95 % of REQ-48))
- **Q-03-07** [decision, G-TEST, gate V2] BLOCKING — How is 'all results produced before an interruption are in the report' (AC-73) read for the scan that is being written at the instant the power is cut? — state open; provisional: O1 (used in SPEC-15, SPEC-23, SPEC-24). Options: O1 A result is produced when its write to the report has completed; the scan being written is not yet produced; at most 1 scan is at risk and a cut falls inside the write 0.83 % of the time (effect: 0 extra parts; flush after every scan (already in SPEC-15)) / O2 The scan being written must also survive: write a part of each scan earlier or add a battery-backed supply (effect: a second write path or one extra part (cost not known); the 3,200 USD of REQ-53 may be at risk)
- **Q-03-08** [gap, G-INPUT, gate V2] BLOCKING — Which outputs are 'each required output' of REQ-12 (value, uncertainty, limit or its absence, comparison)? — state open; provisional: O1 (used in SPEC-14, SPEC-24). Options: O1 The calibrated channel power, the occupancy state and the duty cycle (with the limit fields where a limit applies) (effect: the report line already carries them; AC-12 is inspected on those three) / O2 Also every health value and every alert (effect: more fields in each record and in the alert events; larger reports (about 10 % more volume))
- **Q-03-09** [gap, G-HW, gate V2] BLOCKING — Do you have, or will you obtain, the two reference instruments that the calibration needs: a traceable signal source and a separate independent reference, each with an expanded level uncertainty of at most 0.5 dB (k = 2)? — state open; provisional: O1 (used in SPEC-10, SPEC-11, SPEC-20). Options: O1 Yes, both instruments meet 0.5 dB (k = 2) and are traceable; the package asks for exactly that class (effect: calibration (PRC-05) and verification (PRC-09) run as written; their cost is outside the 3,200 USD of REQ-53) / O2 Only instruments with a larger uncertainty (say 1.0 dB) are available (effect: the total uncertainty rises from 1.28 dB to about 1.6 dB (still below the 2.5 dB limit of PAR-95) but the AC-10 margin shrinks from 1.72 dB to about 1.4 dB, and PAR-87 and PAR-137 must be changed) / O3 No instruments are available (effect: the node cannot be calibrated and AC-10, AC-17 and AC-60 cannot be met; the stage cannot close the calibration)
- **Q-03-01** [decision, G-HW, gate V1] Where does the mains power supply (CMP-03) sit relative to the sealed enclosure (CMP-04)? The only supply read that gives 5.1 V / 5 A on USB-C with Power Delivery is a plug-in wall adapter (SRC-03-02) — state closed-forced; **FORCED (true): value O1**; criterion step: mvp-criteria 1: O2 has no read product that shows REQ-63/REQ-72 and 5 V / 5 A on USB-C; O3 stops the stage without need; O1 meets REQ-63, REQ-72 and the CMP-03 range with a catalogue product. Then 3 (fewest parts: O1 adds none) and 4 (catalogue product)
- Not asked (cap of 8 per run): C-20 — whether a new calibration may run its first verification interval before an independent verification; provisional yes, used in SPEC-10 and SPEC-11.
- Changes touching approved hardware (escalate:V1 rows): none. The hardware hash is unchanged.

## 2. Specification
| SPEC | Kind | Closes | File | Critical parameters (value, unit) | Procedures, schemas, errors, tests |
|---|---|---|---|---|---|
| SPEC-01 | hardware | CMP-05, LIM-01, LIM-02, LIM-03, LIM-04, LIM-05 … (9 ids) | stages/ctx03/substages/03.2.md |  | - |
| SPEC-03 | hardware | CMP-01, OP-12, REQ-02, REQ-64, REQ-65, REQ-66 | stages/ctx03/substages/03.2.md |  | - |
| SPEC-02 | hardware | CMP-06, LIM-10, OP-01, OP-02, OP-05, REQ-53 … (7 ids) | stages/ctx03/substages/03.2.md |  | - |
| SPEC-07 | nfr | CMP-18, REQ-28, REQ-71 | stages/ctx03/specs/SPEC-07.md | PAR-01=1 us | SCH-01, ERR-01, ERR-02, ERR-03 |
| SPEC-06 | interface | CMP-17, DFR-01, DFR-03, REQ-16, REQ-52, REQ-70 … (8 ids) | stages/ctx03/specs/SPEC-06.md | PAR-10=10 min; PAR-12=5 kHz; PAR-13=20 kHz | SCH-02, SCH-03, SCH-04, PRC-01, PRC-02, ERR-04, ERR-05, ERR-06, ERR-07 |
| SPEC-04 | hardware | CMP-03, REQ-63, REQ-72 | stages/ctx03/substages/03.2.md |  | - |
| SPEC-08 | algorithm | CMP-07, LIM-03, LIM-06, LIM-07, REQ-01, REQ-02 … (13 ids) | stages/ctx03/specs/SPEC-08.md | PAR-25=10 Msps; PAR-29=0.5 MHz; PAR-30=3 count; PAR-31=90.25 MHz; PAR-32=97.75 MHz; PAR-33=105.25 MHz; … (15 critical) | SCH-05, SCH-06, PRC-03, ERR-08, ERR-09, ERR-10, ERR-11, ERR-12 |
| SPEC-05 | hardware | CMP-04, DFR-05, LIM-10, OP-01, OP-04, OP-08 … (10 ids) | stages/ctx03/substages/03.2.md |  | - |
| SPEC-09 | algorithm | CMP-08, LIM-08, OP-07, OP-09, REQ-09, REQ-50 … (8 ids) | stages/ctx03/specs/SPEC-09.md | PAR-53=4096 count; PAR-54=Hann dimensionless; PAR-59=105 count; PAR-60=256.347 kHz; PAR-65=244.14 Hz; PAR-66=2.0 kHz; … (8 critical) | SCH-07, SCH-08, SCH-09, PRC-04, ERR-13, ERR-14, ERR-15, ERR-16 |
| SPEC-10 | procedure | CMP-09, REQ-09, REQ-10, REQ-11, REQ-17, REQ-18 … (10 ids) | stages/ctx03/specs/SPEC-10.md | PAR-74=24 count; PAR-78=-20 dBm; PAR-81=1 dB; PAR-82=3 dB; PAR-87=0.5 dB; PAR-91=0.5 dB; … (10 critical) | SCH-10 … ERR-22 (11 items) |
| SPEC-12 | algorithm | CMP-10, DFR-01, LIM-09, OP-06, OP-09, REQ-03 … (12 ids) | stages/ctx03/specs/SPEC-12.md | PAR-104=1.5 dB; PAR-105=1.0 dB; PAR-108=0.10 dimensionless; PAR-112=0.5 dB; PAR-113=0.50 dB; PAR-116=10 dB; … (10 critical) | SCH-13, SCH-14, PRC-07, PRC-08, ERR-23, ERR-24, ERR-25, ERR-26 |
| SPEC-11 | procedure | DFR-02, REQ-19, REQ-20, REQ-60 | stages/ctx03/specs/SPEC-11.md | PAR-125=6 count; PAR-128=1.0 dB; PAR-129=0.59 dB; PAR-132=345600 s; PAR-133=3456000 s; PAR-137=0.5 dB | SCH-15 … ERR-33 (10 items) |
| SPEC-13 | algorithm | CMP-11, REQ-15, REQ-16 | stages/ctx03/specs/SPEC-13.md | PAR-141=4 count | SCH-17, PRC-10, ERR-34, ERR-35 |
| SPEC-14 | interface | CMP-12, REQ-11, REQ-12, REQ-13, REQ-14, REQ-23 … (12 ids) | stages/ctx03/specs/SPEC-14.md | PAR-142=Screening evidence only: not a complianc none; PAR-144=199 count; PAR-145=compliant, non-compliant, noncompliant,  none; PAR-146=within_limit when P + U <= L; outside_li none | SCH-18, SCH-19, SCH-20, PRC-11, ERR-36, ERR-37, ERR-38, ERR-39 |
| SPEC-16 | interface | CMP-13, OP-11, REQ-31, REQ-39, REQ-41, REQ-43 | stages/ctx03/specs/SPEC-16.md | PAR-151=744 h; PAR-157=0 MB; PAR-158=0 bytes; PAR-161=24 h | SCH-21, SCH-22, PRC-12, ERR-40, ERR-41, ERR-42, ERR-43 |
| SPEC-15 | interface | CMP-14, REQ-18, REQ-31, REQ-62, REQ-70, REQ-73 … (7 ids) | stages/ctx03/specs/SPEC-15.md | PAR-164=1 count; PAR-168=30 d | SCH-23 … SCH-26 (12 items) |
| SPEC-17 | interface | CMP-15, DFR-03, REQ-34, REQ-35, REQ-36, REQ-37 … (9 ids) | stages/ctx03/specs/SPEC-17.md | PAR-178=90 %; PAR-179=24 h; PAR-180=6 s; PAR-181=3 count; PAR-182=50 %; PAR-183=3 count; … (12 critical) | SCH-27 … PRC-17 (15 items) |
| SPEC-20 | procedure | DFR-04, REQ-51 | stages/ctx03/specs/SPEC-20.md | PAR-256=12 count; PAR-257=2 dimensionless; PAR-258=1 dimensionless; PAR-259=10 count; PAR-260=83.3 %; PAR-261=6 dB; … (12 critical) | SCH-33, ERR-79, ERR-80, ERR-81, ERR-82, ERR-83, ERR-84, PRC-24, PRC-25 |
| SPEC-19 | interface | CMP-19, REQ-21, REQ-24, REQ-25, REQ-26, REQ-27 … (8 ids) | stages/ctx03/specs/SPEC-19.md | PAR-230=12 s; PAR-250=25 %; PAR-253=18 s; PAR-255=10 count | SCH-31 … PRC-23 (14 items) |
| SPEC-18 | interface | CMP-16, OP-10, REQ-32, REQ-41, REQ-42, REQ-43 … (11 ids) | stages/ctx03/specs/SPEC-18.md | PAR-202=GET, HEAD none; PAR-203=0 count; PAR-205=64 count; PAR-220=100 %; PAR-221=10 dimensionless | SCH-29 … PRC-20 (15 items) |
| SPEC-22 | nfr | OP-01, OP-02, OP-04, REQ-31, REQ-57, REQ-62 … (7 ids) | stages/ctx03/specs/SPEC-22.md | PAR-274=40 degC; PAR-275=70 degC; PAR-277=60 degC; PAR-278=20 degC; PAR-279=25 W; PAR-280=1.25 W/K; … (17 critical) | ERR-85, ERR-86, ERR-87, ERR-88, PRC-26, PRC-27 |
| SPEC-21 | nfr | REQ-01, REQ-37, REQ-57 | stages/ctx03/specs/SPEC-21.md | PAR-304=4.9835 s; PAR-305=1.0165 s; PAR-307=0.3221 s; PAR-308=38.4 %; PAR-309=7 s; PAR-310=19 s; … (8 critical) | - |
| SPEC-23 | nfr | OP-11, REQ-48, REQ-49, REQ-61, REQ-73 | stages/ctx03/specs/SPEC-23.md | PAR-314=2160 min; PAR-315=95 %; PAR-320=585 min; PAR-321=98.6 %; PAR-324=21600 count; PAR-325=72 h; … (9 critical) | PRC-28, PRC-29 |
| SPEC-24 | test | AC-01, AC-02, AC-03, AC-04, AC-05, AC-06 … (74 ids) | stages/ctx03/specs/SPEC-24.md |  | TST-001 to TST-156 |
- Hardware as approved at V1: HW-01 to HW-09 and DEC-03-01 to DEC-03-06, locked; v1_locked_sha256 a3ff42cac5f81b9f2b52d1064cc77561686d7f9d53c605d47bb31c1ba3e32cc9 (recomputed: equal).
- Items in items.json: 333 PAR, 29 PRC, 33 SCH, 88 ERR, 156 TST, 9 HW, 6 DEC; budget rows 54.

## 3. Resource closure
### Final budget (every row settled)
| RB | Spec | Resource | Demand | Capacity | Margin | Verdict | Test |
|---|---|---|---|---|---|---|---|
| RB-08 |  | rf-level | not cited dBm | -5 dBm | n/a | unverified | TST-088 |
| RB-09 | SPEC-06 | storage | 2.1 MB | 64000 MB | 99.9 | fits |  |
| RB-10 | SPEC-08 | io-throughput | 20 MB/s | 60 MB/s | 66.7 | unverified | TST-075 |
| RB-11 | SPEC-08 | time | 6 s | 10 s | 40 | fits |  |
| RB-12 | SPEC-08 | memory | 27 MB | 8000 MB | 99.7 | fits |  |
| RB-13 | SPEC-08 | compute | 0.02 Gop/s | not cited Gop/s | n/a | unverified | TST-076 |
| RB-14 | SPEC-09 | compute | 0.809 Gflop/s | not cited Gflop/s | n/a | unverified | TST-077 |
| RB-15 | SPEC-09 | memory | 30.8 MB | 8000 MB | 99.6 | fits |  |
| RB-16 | SPEC-09 | time | 2.5 s | 4.1665 s | 40 | fits |  |
| RB-17 | SPEC-10 | time | 118 min | 2160 min | 94.5 | fits |  |
| RB-18 | SPEC-10 | storage | 239 MB | 64000 MB | 99.6 | fits |  |
| RB-19 | SPEC-12 | compute | 0.000007 Gop/s | not cited Gop/s | n/a | unverified | TST-078 |
| RB-20 | SPEC-12 | memory | 0.07 MB | 8000 MB | 99.99 | fits |  |
| RB-21 | SPEC-12 | time | 0.2 s | 1.6665 s | 88 | fits |  |
| RB-22 | SPEC-11 | time | 312 min | 540 min | 42.2 | fits |  |
| RB-23 | SPEC-11 | storage | 239 MB | 64000 MB | 99.6 | fits |  |
| RB-24 | SPEC-13 | time | 0.01 s | 1.4665 s | 99.3 | fits |  |
| RB-25 | SPEC-13 | memory | 0.1 MB | 8000 MB | 99.99 | fits |  |
| RB-26 | SPEC-14 | time | 0.15 s | 1.4565 s | 89.7 | fits |  |
| RB-27 | SPEC-14 | memory | 0.21 MB | 8000 MB | 99.99 | fits |  |
| RB-28 | SPEC-16 | memory | 225.9 MB | 8000 MB | 97.2 | fits |  |
| RB-29 | SPEC-16 | time | 0.02 s | 1.3065 s | 98.5 | fits |  |
| RB-30 | SPEC-15 | storage | 28.45 GB | 64 GB | 55.5 | fits |  |
| RB-31 | SPEC-15 | time | 0.05 s | 1.2865 s | 96.1 | unverified | TST-079 |
| RB-32 | SPEC-15 | storage | 2.19 TB | 1920 TB | 99.9 | fits |  |
| RB-33 | SPEC-17 | memory | 0.53 MB | 8000 MB | 99.99 | fits |  |
| RB-34 | SPEC-17 | compute | 0.0000012 Gop/s | not cited Gop/s | n/a | unverified | TST-080 |
| RB-35 | SPEC-17 | time | 0.22 s | 1.2365 s | 82.2 | fits |  |
| RB-36 | SPEC-18 | memory | 197 MB | 8000 MB | 97.5 | fits |  |
| RB-37 | SPEC-18 | compute | 0.00094 Gop/s | not cited Gop/s | n/a | unverified | TST-081 |
| RB-38 | SPEC-18 | io-throughput | 21.2 MB/s | 125 MB/s | 83.0 | fits |  |
| RB-39 | SPEC-18 | time | 0.078 s | 2 s | 96.1 | unverified | TST-082 |
| RB-40 | SPEC-19 | memory | 30.2 MB | 8000 MB | 99.6 | fits |  |
| RB-41 | SPEC-19 | time | 155 min | 540 min | 71.3 | fits |  |
| RB-42 | SPEC-19 | storage | 0.05 GB | 35.55 GB | 99.9 | fits |  |
| RB-43 | SPEC-19 | compute | 3E-7 Gop/s | not cited Gop/s | n/a | unverified | TST-083 |
| RB-44 | SPEC-20 | storage | 0.0000655 GB | 35.55 GB | 99.9998 | fits |  |
| RB-45 | SPEC-22 | memory | 1737.9 MB | 8000 MB | 78.3 | fits |  |
| RB-46 | SPEC-22 | storage | 28.5 GB | 64 GB | 55.5 | fits |  |
| RB-47 | SPEC-22 | compute | 0.833 Gop/s | not cited Gop/s | n/a | unverified | TST-084 |
| RB-48 | SPEC-22 | thermal | 5.2 degC | 20 degC | 74.0 | unverified | TST-085 |
| RB-49 | SPEC-22 | power | not cited W | 20 W | n/a | unverified | TST-086 |
| RB-50 | SPEC-21 | time | 7 s | 10 s | 30.0 | fits |  |
| RB-51 | SPEC-21 | time | 4.9835 s | 6 s | 16.9 | tight | TST-087 |
| RB-52 | SPEC-21 | time | 0.3221 s | 0.8389 s | 61.6 | fits |  |
| RB-53 | SPEC-21 | time | 7 s | 18 s | 61.1 | fits |  |
| RB-54 | SPEC-23 | time | 585 min | 2160 min | 72.9 | fits |  |
Provisional rows RB-01 to RB-07 are superseded by RB-10, RB-11, RB-47, RB-45, RB-46, RB-48, RB-49. No row exceeds. 13 final rows are unverified (capacity not cited) and 1 is tight (RB-51); each has a hardware-qualification test with its threshold; no figure is claimed as a result.

### RF level (RB-08), one line per stage
| Stage | Figure | Source |
|---|---|---|
| antenna gain | +2 dBi typical | SRC-03-09 (HK033) |
| cable and jumper loss | up to -1.8 dB | SRC-03-10 |
| SDR maximum input | -5 dBm (damage above) | SRC-02-01 |
| field level at the site | not in any input | measured by TST-088 before the 72 h run |
The maximum expected input cannot be computed without a field level, so RB-08 stays unverified with its test; the minimum detectable level and noise figure are measured with the calibration source (OP-06, TST-089).

### Ctx 02 Open points
| OP | State | Closed by or test | Note |
|---|---|---|---|
| OP-01 | closed | SPEC-02, SPEC-05, SPEC-22, SRC-03-01 | SRC-03-01 states 'Operating temperature 0°C to 70°C'; it does not say ambient or board. Residual risk moves to OP-04 and RB-06. |
| OP-02 | open | SPEC-02, SPEC-22 | final compute load RB-47 = 0.833 Gop/s (34.7 % of the cores under an assumed 4 cycles per operation, limit 70 %); capacity not cited; closed by the co |
| OP-03 | open | SPEC-01 | RB-01 unverified; qualification test |
| OP-04 | open | SPEC-05, SPEC-22 | thermal budget RB-48: rise 5.2 degC of an allowed 20 degC on an estimated conductance; closed by the chamber test at 40 degC |
| OP-05 | open | SPEC-02 | Only HackRF (SRC-02-05) and Pi 5 8 GB ($175, SRC-03-01) have a cited price; antenna, supply, enclosure, cooler, card and cable prices were not read |
| OP-06 | open | SPEC-01, SPEC-12 | HK033 states gain 2 dBi typ. and VSWR < 2 typ. over 80 MHz to 2 GHz (SRC-03-09); HackRF noise figure still not stated |
| OP-07 | open | SPEC-09 | Stock crystal tolerance (LIM-05) is not its drift over temperature up to 40 degC; the channel-mapping error REQ-50 must be shown with that drift and R |
| OP-08 | open | SPEC-05 | IEC 60529 meaning of IP65 (DEC-11 propuesto, DFR-05) is not snapshotted |
| OP-09 | open | SPEC-09, SPEC-12 | addressed by the own-carrier rule of SPEC-12; its effect is measured by the test |
| OP-10 | closed | SPEC-18 | closed by PAR-202 (GET and HEAD only), E-WEB-001 and the absence of any route that writes; the exposure on the site network stays as warning W4 |
| OP-11 | closed | SPEC-16, SPEC-17, SPEC-18, SPEC-23 | closed by the empty-start rules (E-HIS-003, E-ALR-009), the refill times of 24 h and 25 h (PAR-332, PAR-333) and the supervisor behaviour (SPEC-19) |
| OP-12 | open | SPEC-03, SPEC-05 | third round 2026-11-12 |
| OP-13 | open | SPEC-08, SPEC-10 | HackRF gain stages are not in any snapshot (SRC-03-08: 'not stated'): the step sizes and the range of the baseband gain are unverified; the gain value |

### Closure of Ctx 02 ranges (tbd_closure)
| CMP | Closed by | How |
|---|---|---|
| CMP-01 | HW-03, HW-04 | closed by the hardware reference card (datasheet snapshot) and, for CMP-05 and CMP-06, by the parameters of the modules  |
| CMP-04 | HW-06 | closed by the hardware reference card (datasheet snapshot) and, for CMP-05 and CMP-06, by the parameters of the modules  |
| CMP-05 | HW-01 | closed by the hardware reference card (datasheet snapshot) and, for CMP-05 and CMP-06, by the parameters of the modules  |
| CMP-06 | HW-02, HW-07, HW-08 | closed by the hardware reference card (datasheet snapshot) and, for CMP-05 and CMP-06, by the parameters of the modules  |
| CMP-07 | PAR-25, PAR-26, PAR-27 … (28 items) | range closed by the parameters, schemas, error codes and tests of SPEC-08 (closure criterion of the component: parameter |
| CMP-08 | PAR-53, PAR-54, PAR-55 … (19 items) | range closed by the parameters, schemas, error codes and tests of SPEC-09 (closure criterion of the component: parameter |
| CMP-09 | PAR-72, PAR-73, PAR-74 … (46 items) | range closed by the parameters, schemas, error codes and tests of SPEC-10, SPEC-11 (closure criterion of the component:  |
| CMP-10 | PAR-104, PAR-105, PAR-106 … (21 items) | range closed by the parameters, schemas, error codes and tests of SPEC-12 (closure criterion of the component: parameter |
| CMP-11 | PAR-140, PAR-141 | range closed by the parameters, schemas, error codes and tests of SPEC-13 (closure criterion of the component: parameter |
| CMP-12 | PAR-142, PAR-143, PAR-144 … (9 items) | range closed by the parameters, schemas, error codes and tests of SPEC-14 (closure criterion of the component: parameter |
| CMP-13 | PAR-151, PAR-152, PAR-153 … (11 items) | range closed by the parameters, schemas, error codes and tests of SPEC-16 (closure criterion of the component: parameter |
| CMP-14 | PAR-162, PAR-163, PAR-164 … (16 items) | range closed by the parameters, schemas, error codes and tests of SPEC-15 (closure criterion of the component: parameter |
| CMP-15 | PAR-178, PAR-179, PAR-180 … (23 items) | range closed by the parameters, schemas, error codes and tests of SPEC-17 (closure criterion of the component: parameter |
| CMP-16 | PAR-201, PAR-202, PAR-203 … (27 items) | range closed by the parameters, schemas, error codes and tests of SPEC-18 (closure criterion of the component: parameter |
| CMP-17 | PAR-10, PAR-11, PAR-12 … (15 items) | range closed by the parameters, schemas, error codes and tests of SPEC-06 (closure criterion of the component: parameter |
| CMP-18 | PAR-01, PAR-02, PAR-03 … (9 items) | range closed by the parameters, schemas, error codes and tests of SPEC-07 (closure criterion of the component: parameter |
| CMP-19 | PAR-228, PAR-229, PAR-230 … (28 items) | range closed by the parameters, schemas, error codes and tests of SPEC-19 (closure criterion of the component: parameter |

### Closure of Ctx 01 deferrals (dfr)
| DFR | Responsible | Action | Note |
|---|---|---|---|
| DFR-01 | implementation | travels-intact | field and use specified in SPEC-12 and SPEC-06; bounds PAR-15 (-130 dBm) to PAR-16 (-5 dBm); the value is declared at implementation; window still open |
| DFR-02 | implementation | travels-intact | bounds PAR-132 (345,600 s) to PAR-133 (3,456,000 s) and margin PAR-134 to PAR-135 specified in SPEC-11; declared in the calibration record at implementation; window still open |
| DFR-03 | implementation | travels-intact | key alert.silent_on_air_hours of SCH-02, bounds PAR-22 (0.1 h) to PAR-23 (720 h), no default, used by SPEC-17; declared at implementation; window still open |
| DFR-04 | Ctx02 | PAR-259, PAR-260 (procedure PRC-24 and PRC-25) | closed in Ctx 02 by DEC-23 and approved by the person; the Ctx 03 steps, sample sizes, coverage factor k = 2 and the threshold 83.3 % (10 of 12 points) are propuesto and shown for approval (C-32); value 83.3 % is inside the horquilla (no bound) |
| DFR-05 | Ctx02 | closed-in-Ctx02: DEC-11 (IP65), met by HW-06 (IP66) | test severity defined as the IP65 class; verified by TST-065 (AC-65) and TST-095 (OP-08, the IEC 60529 definition); the cable entries are unverified (OP-12, TST-093) |


## 4. Tests
| AC | TST | AC: operator threshold unit | TST: operator threshold unit | Method |
|---|---|---|---|---|
| AC-01 | TST-001 | <= 10 s | <= 10 s | test |
| AC-02 | TST-002 | >= 100 % | >= 100 % | inspection |
| AC-03 | TST-003 | >= 100 % | >= 100 % | inspection |
| AC-04 | TST-004 | >= 95 % | >= 95 % | test |
| AC-05 | TST-005 | <= 5 % | <= 5 % | test |
| AC-06 | TST-006 | >= 10 dB | >= 10 dB | inspection |
| AC-07 | TST-007 | <= 0 % | <= 0 % | inspection |
| AC-08 | TST-008 | >= 100 % | >= 100 % | inspection |
| AC-59 | TST-009 | >= 100 % | >= 100 % | inspection |
| AC-09 | TST-010 | >= 100 % | >= 100 % | inspection |
| AC-10 | TST-011 | <= 3 dB | <= 3 dB | test |
| AC-11 | TST-012 | >= 100 % | >= 100 % | inspection |
| AC-12 | TST-013 | >= 100 % | >= 100 % | inspection |
| AC-13 | TST-014 | <= 0 % | <= 0 % | inspection |
| AC-14 | TST-015 | <= 0 count | <= 0 count | inspection |
| AC-15 | TST-016 | >= 100 % | >= 100 % | inspection |
| AC-16 | TST-017 | >= 1 count | >= 1 count | demonstration |
| AC-17 | TST-018 | >= 100 % | >= 100 % | inspection |
| AC-18 | TST-019 | >= 100 % | >= 100 % | inspection |
| AC-19 | TST-020 | <= {"dfr":"DFR-02","horquilla":"sin cota"} s | <= {"dfr":"DFR-02","par":"PAR-133","value":3456000,"unit":"s","horquilla":"sin cota"} s | test |
| AC-20 | TST-021 | <= 0 count | <= 0 count | inspection |
| AC-60 | TST-022 | >= 100 % | >= 100 % | inspection |
| AC-21 | TST-023 | <= 0 count | <= 0 count | test |
| AC-22 | TST-024 | <= 0 count | <= 0 count | inspection |
| AC-23 | TST-025 | >= 100 % | >= 100 % | inspection |
| AC-24 | TST-026 | <= 0 count | <= 0 count | test |
| AC-25 | TST-027 | <= 0 count | <= 0 count | test |
| AC-26 | TST-028 | >= 100 % | >= 100 % | test |
| AC-27 | TST-029 | >= 100 % | >= 100 % | inspection |
| AC-28 | TST-030 | <= 1 ms | <= 1 ms | inspection |
| AC-29 | TST-031 | >= 100 % | >= 100 % | inspection |
| AC-30 | TST-032 | >= 100 % | >= 100 % | inspection |
| AC-31 | TST-033 | <= 0 count | <= 0 count | inspection |
| AC-55 | TST-034 | >= 1 count | >= 1 count | test |
| AC-56 | TST-035 | >= 100 % | >= 100 % | inspection |
| AC-57 | TST-036 | <= 0 count | <= 0 count | test |
| AC-58 | TST-037 | <= 0 count | <= 0 count | inspection |
| AC-32 | TST-038 | >= 100 % | >= 100 % | inspection |
| AC-33 | TST-039 | <= 0 count | <= 0 count | inspection |
| AC-47 | TST-040 | >= 100 % | >= 100 % | demonstration |
| AC-34 | TST-041 | <= {"dfr":"DFR-03","horquilla":"sin cota"} count | <= {"dfr":"DFR-03","par":"PAR-22/PAR-23","value":"declared hours H between 0.1 h and 720 h","horquilla":"sin cota"} count | test |
| AC-35 | TST-042 | <= 0 count | <= 0 count | test |
| AC-36 | TST-043 | <= 0 count | <= 0 count | test |
| AC-37 | TST-044 | <= 0 count | <= 0 count | test |
| AC-38 | TST-045 | <= 0 count | <= 0 count | test |
| AC-39 | TST-046 | <= 0 count | <= 0 count | test |
| AC-40 | TST-047 | <= 0 count | <= 0 count | inspection |
| AC-41 | TST-048 | >= 1 count | >= 1 count | demonstration |
| AC-42 | TST-049 | >= 1 count | >= 1 count | demonstration |
| AC-43 | TST-050 | >= 1 count | >= 1 count | demonstration |
| AC-44 | TST-051 | >= 5 count | >= 5 count | demonstration |
| AC-45 | TST-052 | <= 0 count | <= 0 count | inspection |
| AC-46 | TST-053 | >= 1 count | >= 1 count | demonstration |
| AC-48 | TST-054 | >= 95 % | >= 95 % | test |
| AC-49 | TST-055 | >= 95 % | >= 95 % | analysis |
| AC-50 | TST-056 | <= 5 kHz | <= 5 kHz | test |
| AC-51 | TST-057 | >= {"dfr":"DFR-04","horquilla":"sin cota"} % | >= {"dfr":"DFR-04","par":"PAR-260","value":83.3,"unit":"%","horquilla":"sin cota"} % | test |
| AC-52 | TST-058 | <= 0 count | <= 0 count | demonstration |
| AC-53 | TST-059 | <= 3200 USD | <= 3200 USD | inspection |
| AC-54 | TST-060 | <= 0 count | <= 0 count | inspection |
| AC-61 | TST-061 | >= 72 h | >= 72 h | test |
| AC-62 | TST-062 | >= 100 % | >= 100 % | inspection |
| AC-63 | TST-063 | >= 100 % | >= 100 % | demonstration |
| AC-64 | TST-064 | >= 2 count | >= 2 count | demonstration |
| AC-65 | TST-065 | <= 0 count | <= 0 count | test |
| AC-66 | TST-066 | >= 40 degC | >= 40 degC | test |
| AC-67 | TST-067 | <= 0 count | <= 0 count | demonstration |
| AC-69 | TST-068 | >= 256 kHz | >= 256 kHz | inspection |
| AC-72 | TST-069 | >= 100 % | >= 100 % | demonstration |
| AC-70 | TST-070 | >= 100 % | >= 100 % | inspection |
| AC-71 | TST-071 | <= 0 count | <= 0 count | inspection |
| AC-73 | TST-072 | >= 100 % | >= 100 % | test |
| AC-74 | TST-073 | >= 10 min | >= 10 min | test |
| AC-75 | TST-074 | <= 20 kHz | <= 20 kHz | test |
- Hardware-qualification tests: TST-075 to TST-095 (21), each with its threshold and no result claimed.
- Procedure tests: TST-096, TST-097, TST-098, TST-099, TST-100, TST-101; unit tests: TST-102 to TST-156; integration tests: TST-120 to TST-152.
- The three deferred thresholds differ from the criterion by design: AC-19 (DFR-02, PAR-132 to PAR-133), AC-34 (DFR-03, PAR-22 to PAR-23), AC-51 (DFR-04, PAR-260 = 83.3 %); each lies inside its window (no bound).

## 5. Coverage and independent review
| Id | Disposition | Closed by SPEC |
|---|---|---|
| LIM-01 | hardware | SPEC-01 |
| LIM-02 | hardware | SPEC-01 |
| LIM-03 | hardware | SPEC-01, SPEC-08 |
| LIM-04 | hardware | SPEC-01 |
| LIM-05 | hardware | SPEC-01 |
| LIM-06 | specify | SPEC-08 |
| LIM-07 | specify | SPEC-08 |
| LIM-08 | specify | SPEC-09 |
| LIM-09 | specify | SPEC-12 |
| REQ-01 | specify | SPEC-08, SPEC-21 |
| REQ-02 | specify | SPEC-03, SPEC-08 |
| REQ-03 | specify | SPEC-12 |
| REQ-04 | specify | SPEC-12 |
| REQ-05 | specify | SPEC-12 |
| REQ-06 | specify | SPEC-12 |
| REQ-07 | specify | SPEC-12 |
| REQ-08 | specify | SPEC-12 |
| REQ-59 | specify | SPEC-14 |
| REQ-09 | specify | SPEC-09, SPEC-10 |
| REQ-10 | specify | SPEC-10 |
| REQ-11 | specify | SPEC-10, SPEC-14 |
| REQ-12 | specify | SPEC-14 |
| REQ-13 | specify | SPEC-14 |
| REQ-14 | specify | SPEC-12, SPEC-14 |
| REQ-15 | specify | SPEC-13 |
| REQ-16 | specify | SPEC-06, SPEC-13 |
| REQ-17 | specify | SPEC-10 |
| REQ-18 | specify | SPEC-10, SPEC-15 |
| REQ-19 | specify | SPEC-11 |
| REQ-20 | specify | SPEC-11 |
| REQ-60 | specify | SPEC-11 |
| REQ-21 | specify | SPEC-10, SPEC-19 |
| REQ-22 | specify | SPEC-08 |
| REQ-23 | specify | SPEC-08, SPEC-14 |
| REQ-24 | specify | SPEC-08, SPEC-19 |
| REQ-25 | specify | SPEC-08, SPEC-19 |
| REQ-26 | specify | SPEC-08, SPEC-19 |
| REQ-27 | specify | SPEC-14, SPEC-19 |
| REQ-28 | specify | SPEC-07 |
| REQ-29 | specify | SPEC-14 |
| REQ-30 | specify | SPEC-14 |
| REQ-31 | specify | SPEC-15, SPEC-16, SPEC-22 |
| REQ-55 | specify | SPEC-10 |
| REQ-56 | specify | SPEC-09 |
| REQ-57 | specify | SPEC-08, SPEC-21, SPEC-22 |
| REQ-58 | specify | SPEC-10 |
| REQ-32 | specify | SPEC-14, SPEC-18 |
| REQ-33 | specify | SPEC-14 |
| REQ-47 | specify | SPEC-18 |
| REQ-34 | specify | SPEC-17 |
| REQ-35 | specify | SPEC-17 |
| REQ-36 | specify | SPEC-17 |
| REQ-37 | specify | SPEC-17, SPEC-19, SPEC-21 |
| REQ-38 | specify | SPEC-17 |
| REQ-39 | specify | SPEC-16, SPEC-17 |
| REQ-40 | specify | SPEC-17 |
| REQ-41 | specify | SPEC-16, SPEC-18 |
| REQ-42 | specify | SPEC-18 |
| REQ-43 | specify | SPEC-16, SPEC-18 |
| REQ-44 | specify | SPEC-18 |
| REQ-45 | specify | SPEC-18 |
| REQ-46 | specify | SPEC-18 |
| REQ-48 | specify | SPEC-19, SPEC-23 |
| REQ-49 | specify | SPEC-23 |
| REQ-50 | specify | SPEC-09 |
| REQ-51 | specify | SPEC-20 |
| REQ-52 | specify | SPEC-06 |
| REQ-53 | hardware | SPEC-02 |
| REQ-54 | hardware | SPEC-01 |
| REQ-61 | specify | SPEC-23 |
| DFR-01 | specify | SPEC-06, SPEC-12 |
| DFR-02 | specify | SPEC-11 |
| DFR-03 | specify | SPEC-06, SPEC-17 |
| DFR-04 | specify | SPEC-20 |
| AC-01 | specify | SPEC-24 |
| AC-02 | specify | SPEC-24 |
| AC-03 | specify | SPEC-24 |
| AC-04 | specify | SPEC-24 |
| AC-05 | specify | SPEC-24 |
| AC-06 | specify | SPEC-24 |
| AC-07 | specify | SPEC-24 |
| AC-08 | specify | SPEC-24 |
| AC-59 | specify | SPEC-24 |
| AC-09 | specify | SPEC-24 |
| AC-10 | specify | SPEC-24 |
| AC-11 | specify | SPEC-24 |
| AC-12 | specify | SPEC-24 |
| AC-13 | specify | SPEC-24 |
| AC-14 | specify | SPEC-24 |
| AC-15 | specify | SPEC-24 |
| AC-16 | specify | SPEC-24 |
| AC-17 | specify | SPEC-24 |
| AC-18 | specify | SPEC-24 |
| AC-19 | specify | SPEC-24 |
| AC-20 | specify | SPEC-24 |
| AC-60 | specify | SPEC-24 |
| AC-21 | specify | SPEC-24 |
| AC-22 | specify | SPEC-24 |
| AC-23 | specify | SPEC-24 |
| AC-24 | specify | SPEC-24 |
| AC-25 | specify | SPEC-24 |
| AC-26 | specify | SPEC-24 |
| AC-27 | specify | SPEC-24 |
| AC-28 | specify | SPEC-24 |
| AC-29 | specify | SPEC-24 |
| AC-30 | specify | SPEC-24 |
| AC-31 | specify | SPEC-24 |
| AC-55 | specify | SPEC-24 |
| AC-56 | specify | SPEC-24 |
| AC-57 | specify | SPEC-24 |
| AC-58 | specify | SPEC-24 |
| AC-32 | specify | SPEC-24 |
| AC-33 | specify | SPEC-24 |
| AC-47 | specify | SPEC-24 |
| AC-34 | specify | SPEC-24 |
| AC-35 | specify | SPEC-24 |
| AC-36 | specify | SPEC-24 |
| AC-37 | specify | SPEC-24 |
| AC-38 | specify | SPEC-24 |
| AC-39 | specify | SPEC-24 |
| AC-40 | specify | SPEC-24 |
| AC-41 | specify | SPEC-24 |
| AC-42 | specify | SPEC-24 |
| AC-43 | specify | SPEC-24 |
| AC-44 | specify | SPEC-24 |
| AC-45 | specify | SPEC-24 |
| AC-46 | specify | SPEC-24 |
| AC-48 | specify | SPEC-24 |
| AC-49 | specify | SPEC-24 |
| AC-50 | specify | SPEC-24 |
| AC-51 | specify | SPEC-24 |
| AC-52 | specify | SPEC-24 |
| AC-53 | specify | SPEC-24 |
| AC-54 | specify | SPEC-24 |
| AC-61 | specify | SPEC-24 |
| LIM-10 | hardware | SPEC-02, SPEC-05 |
| REQ-62 | specify | SPEC-15, SPEC-22 |
| AC-62 | specify | SPEC-24 |
| REQ-63 | hardware | SPEC-04 |
| AC-63 | specify | SPEC-24 |
| REQ-64 | hardware | SPEC-03, SPEC-05 |
| AC-64 | specify | SPEC-24 |
| REQ-65 | hardware | SPEC-03, SPEC-05 |
| AC-65 | specify | SPEC-24 |
| REQ-66 | hardware | SPEC-02, SPEC-03, SPEC-05, SPEC-22 |
| AC-66 | specify | SPEC-24 |
| REQ-67 | specify | SPEC-18 |
| AC-67 | specify | SPEC-24 |
| REQ-69 | specify | SPEC-09 |
| AC-69 | specify | SPEC-24 |
| DFR-05 | already-closed | SPEC-05 |
| REQ-72 | hardware | SPEC-04 |
| AC-72 | specify | SPEC-24 |
| REQ-70 | specify | SPEC-06, SPEC-15 |
| AC-70 | specify | SPEC-24 |
| REQ-71 | already-closed | SPEC-07 |
| AC-71 | specify | SPEC-24 |
| REQ-73 | specify | SPEC-15, SPEC-23 |
| AC-73 | specify | SPEC-24 |
| REQ-74 | specify | SPEC-06, SPEC-15 |
| AC-74 | specify | SPEC-24 |
| REQ-75 | specify | SPEC-06 |
| AC-75 | specify | SPEC-24 |
- Each element to its requirements: every PAR, PRC, SCH, ERR and TST carries its REQ, LIM, AC or DFR ids (field reqs or for_req in items.json); no element is without one.
- Blind-review disagreements (inline):
163 ids reviewed from the requirement text alone; 159 agree; 4 differ:
| Id | Proposed | Ours | Resolution |
|---|---|---|---|
| LIM-06 | hardware | specify | kept as specify: the limit caps a parameter that the package chooses (PAR-43 LNA gain, PAR-42 RF amplifier gain, inside 0 to 40 dB and 0 to 14 dB); the SDR itself is the card HW-01; both views are consistent and tested (TST-153, TST-154) |
| LIM-07 | hardware | specify | kept as specify: the limit caps a parameter that the package chooses (PAR-43 LNA gain, PAR-42 RF amplifier gain, inside 0 to 40 dB and 0 to 14 dB); the SDR itself is the card HW-01; both views are consistent and tested (TST-153, TST-154) |
| DFR-05 | specify | already-closed | kept as already-closed: closed in Ctx 02 by DEC-11 (IP65) and met by HW-06 (IP66); the blind reader did not see the Ctx 02 design; verified by the test of AC-65 |
| REQ-71 | hardware | already-closed | kept as already-closed: network time (DEC-12) leaves no GPS and SPEC-07 states that no module reads a GPS signal; the bill of materials is checked by the test of AC-71 |

- Consumer-test questions and their resolution (inline):
| Question | Needs a design decision | Resolution |
|---|---|---|
| Which programming language, web framework and charting library to use? | false | coding detail left to the builder: SPEC-18 section 9 and SPEC-22 section 3; no value, schema or rule depends on it |
| How does the operator run the calibration, the verification and the configuration edit, and enter certificate data? | true | local command-line program on the node with a session file, not reachable from the web (SPEC-10 section 3, notes in SPEC-11 and SPEC-06; candidate C-34) |
| How does the supervisor obtain the health record, the storage status and the progress of each unit? | true | SCH-20 and SCH-26 now name CMP-19 as consumer and each unit writes a progress file in the memory-backed file system once per second (SPEC-19 section 3, SPEC-14, SPEC-15) |
| Which operating system and runtime does the node run (HW-02 left them to Ctx 03)? | true | PAR-334 of SPEC-22: required system functions with a reference candidate; candidate C-35 |
| Which NTP client and which default time sources? | false | a standard NTP client (PAR-334); the sources are configuration fields of SCH-02 (1 to 4, PAR-18), no default |
| Which browsers are supported? | false | any current browser that shows the JSON-driven pages; the pages make no request outside the node (PAR-225) |
| What format do the logs of the units other than the supervisor have? | false | counts and codes only, never record content (SPEC-16, SPEC-19); the line format is a coding detail |
| Which cable entries and mounting parts does the enclosure need? | false | unverified parts listed in OP-12 with the ingress test TST-093; a purchase fact, not a design decision |
| What are the directory names on the card? | false | named in the modules: reports/, calibration/, validation/, supervisor/ and the configuration files |
| How are the external reference instruments driven during calibration? | false | outside the node: instruments of the operator whose data go into the session file |
| What are the starting values of the declared minimum power and of the silent hours? | false | none by design: DFR-01 and DFR-03 travel intact; until declared, no channel is released Free and no silence alert is evaluated |
Three questions needed a design decision (operator interface, supervisor inputs, operating system); all three were resolved in the modules and logged as candidates C-34 and C-35 (discarded as derivable) or as a text and consumer correction. A second, independent blind reader was not run.

## 6. What the agent decided
- Critical parameters proposed (propuesto, `critical` true): 46
  - PAR-01 timestamp_resolution = 1 us: AC-28 requires a scan timestamp resolution of at most 1 ms = 1000 us; the timestamp is an integer count of microseconds, 1000 times finer than the limit.
  - PAR-25 sample_rate = 10 Msps: Cheapest rate that meets the AC: 20, 16 and 10 Msps all cover the band and the 10 s scan with margin; 10 Msps needs 3 steps but halves the USB payload (20 MB/s) and the e
  - PAR-31 step1_centre_frequency = 90.25 MHz: Centre of step 1: lower band edge 90.25 - 4 = 86.25 MHz, 1.722 MHz below the lowest window edge 87.972 MHz; placed between channel centres (90.2 and 90.3) so the DC spike
  - PAR-40 scan_period = 6 s: Interval between scan starts: 40 % below the 10 s of REQ-01 (margin rule 30 % allows up to 7 s); the active capture time is 1.8335 s so about 4.2 s remain for processing 
  - PAR-42 rf_amp_gain = 0 dB: The front-end amplifier is off: strong FM transmitters near the site overload the front end (ENV-06) and the 8-bit converter (LIM-04) has little headroom
  - PAR-43 lna_gain = 16 dB: Fixed first-stage gain, a starting value (Ctx 00 SOL-02 keeps gain values as suggestions), a multiple of 8 dB as assumed step (OP-13); confirmed or changed by the dynamic
  - PAR-44 baseband_gain = 16 dB: Fixed baseband gain, a starting value and a multiple of 2 dB as assumed step (OP-13); total gain 0 + 16 + 16 = 32 dB; range ceiling 40 dB is an assumption, the device ran
  - PAR-46 ring_buffer_frames = 64 count: Frames the host ring buffer holds between the transfer thread and the estimator: 64 x 13.1 ms = 0.839 s of data, enough to ride out a processing stall of under 0.8 s with
  - PAR-53 fft_length = 4096 count: Candidates by parameter-rules: 2048 (bin 4.88 kHz: mapping bound 2.44 + 0.49 + 2.0 = 4.93 kHz, 1.4 % margin to 5 kHz), 4096 (bin 2.44 kHz: 3.46 kHz, 30.7 % margin), 8192 
  - PAR-54 window_family = Hann dimensionless: w[n] = 0.5 (1 - cos(2 pi n / N)), n = 0..N-1
  - PAR-65 frequency_estimate_error_bound = 244.14 Hz: Error bound of the tone frequency found by parabolic interpolation on the logarithm of three bins: 0.1 bin = 244.14 Hz, an assumption verified with the synthetic tone vec
  - PAR-81 compression_criterion = 1 dB: A level is compressed when the measured power is lower than the input power plus the linear offset by this amount: the 1 dB compression convention.
  - PAR-82 range_high_headroom = 3 dB: Margin below the first level that is compressed or clipped; the upper end of the usable range is that level minus this margin.
  - PAR-87 reference_source_level_uncertainty_max = 0.5 dB: Largest expanded uncertainty (k = 2) of the traceable source level the calibration accepts; it is a requirement on the external instrument, not a purchased item (calibrat
  - PAR-91 interpolation_residual_max = 0.5 dB: Largest difference accepted between the offset measured at an interior point and the offset interpolated from its two neighbours (leave-one-out); also the interpolation t
  - PAR-94 drift_allowance = 1 dB: Expanded uncertainty allowed for the change of the receiver gain between the calibration and the next verification; it equals the verification tolerance of SPEC-11, which
  - PAR-104 occupied_threshold_excess = 1.5 dB: A channel is a candidate for Occupied when its power is at least this much above its noise reference
  - PAR-105 free_threshold_excess = 1.0 dB: A channel can be released Free only when its power is at most this much above its noise reference: 1.0 dB leaves 0.5 dB of Uncertain band below the occupied threshold (wi
  - PAR-108 noise_quantile_fraction = 0.10 dimensionless: The noise reference of a step is the mean power of the lowest 10 % of the points of its calibrated spectrum, which are the points least affected by stations; the FM band 
  - PAR-112 noise_shape_sigma = 0.5 dB: Assumed standard deviation of the true vacant-channel power around the step noise reference caused by non-flat external noise and receiver response across the step; this 
  - PAR-121 own_carrier_ratio_min = 0 dB: When a neighbour within PAR-117 channels looks occupied, a channel is Occupied only if the mean power density of its inner band is at least this much above that of its fl
  - PAR-125 verification_channel_count = 6 count: Channels measured at each verification: channels 16 and 46 (step 1), 76 and 126 (step 2), 146 and 186 (step 3), none of them a calibration point, so the check also tests 
  - PAR-128 verification_tolerance = 1.0 dB: Largest difference accepted between the calibrated power and the independent reference at a verification point: equal to the drift allowance PAR-94 of the uncertainty bud
  - PAR-137 independent_reference_uncertainty_max = 0.5 dB: Largest expanded uncertainty (k = 2) of the independent reference accepted; a requirement on the external instrument, as PAR-87; the 0.5 dB is the one PAR-95 already assu
  - PAR-142 evidence_label = Screening evidence only: not a compliance determination none: Fixed text carried by every scan header, health record, report and web view (REQ-32); the word 'compliance' appears only in this label, which denies a determination (REQ-
  - PAR-145 forbidden_wording = compliant, non-compliant, noncompliant, compliance, non-comp none: Words that no generated text (alert, record, report, view) may contain, except the exact label PAR-142; used by the inspection of AC-33 and by the self-check of the recor
  - PAR-146 limit_comparison_rule = within_limit when P + U <= L; outside_limit when P - U > L;  none: Comparison of the calibrated power P with the configured limit L using the expanded uncertainty U (k = 2): a power whose uncertainty interval straddles the limit is indet
  - PAR-179 prior_duty_window = 24 h: REQ-34 says 'previously' without a span
  - PAR-181 active_scans_to_break_silence = 3 count: Occupied scans inside one 60 s bin (10 scans) needed to end a silent run
  - PAR-182 prior_duty_min_observation_share = 50 %: Share of the scans of the prior window that must be Occupied or Free (Uncertain are excluded from the duty cycle, as in SPEC-12) for the prior duty cycle to be shown: 50 
  - PAR-183 unexpected_persistence_scans = 3 count: Consecutive scans a channel must be Occupied and unassigned before the alert is raised
  - PAR-190 drift_window = 60 min: Length of each of the two windows whose median noise floor is compared: 600 scans (60 x 60 / 6), long enough to average out the scan-to-scan variation so that the 6 dB th
  - PAR-205 web_request_queue_length = 64 count: Requests that may wait for a worker
  - PAR-220 web_cpu_cap_one_core = 100 %: The web process may use at most one of the four cores of the board (100 % of one core)
  - PAR-221 web_scheduling_priority = 10 dimensionless: Scheduling niceness of the web process (a higher number gets the processor later): 10 puts it behind the acquisition, the estimator and the detector.
  - PAR-250 fault_downtime_share_max = 25 %: Share of the 5 % unavailability that REQ-48 allows that is given to faults and their recovery (540 min of 2,160 min), the same share that SPEC-11 gives to verification (P
  - PAR-259 power_agreement_min_points = 10 count: Points of PAR-256 that must agree
  - PAR-266 vacant_observations_min = 60 count: Ground-truth-vacant observations (vacancy confirmed by an independent reference) that each site's acceptance set must hold: 5 % of 60 is 3, so up to 3 false alarms keep t
  - PAR-271 identical_items = package sha256 and software_version; schema versions of SCH- none: What must be identical at both sites so that a difference can only come from the site, the unit or the calibration: the package and its configuration schema, the acquisit
  - PAR-281 enclosure_conductance_estimate = 4.8 W/K: Estimate, not a datasheet value (none is given, SRC-03-05): outer surface of the 300 x 400 x 210 mm box = 2 x (0.3 x 0.4 + 0.3 x 0.21 + 0.4 x 0.21) = 0.534 m2, times a co
  - PAR-291 measure_memory_cap = 256 MB: Memory limit of the measure unit: 2.4 times its demand of 108.2 MB, so a leak stops this unit and not the node.
  - PAR-292 store_alert_memory_cap = 768 MB: Memory limit of the store_alert unit: the history takes up to its own cap PAR-159 = 512 MB, the alert engine 0.53 MB and the runtime 50 MB: 563 MB, with 205 MB of margin.
  - PAR-296 tmpfs_size = 64 MB: Size of the memory-backed file system that holds every temporary file of the units, so no temporary file goes to the card (REQ-31); the logs there hold counts and codes o
  - PAR-298 measure_cpu_quota = 300 %: Processor time the measure unit may take: three of the four cores; the web unit keeps at most one (PAR-220) and the rest share what is left.
  - PAR-303 unit_scheduling_priorities = measure 0, supervisor 0, time 0, store_alert 5, report 5, we dimensionless: Niceness of each unit (a higher number gets the processor later): acquisition first, the supervisor and the time service on the same level so they are never starved, then
  - PAR-334 operating_system_requirements = 64-bit Arm Linux with a service manager (systemd), control g none: The software of the package relies on these system functions: unit restart, caps and priorities (PRC-27), temporary files in memory (REQ-31), network time (SPEC-07) and t
- Provisional values used by the modules and now questions: Q-03-02 to Q-03-09 (candidates C-32, C-31, C-29, C-28, C-26, C-33, C-24, C-19); provisional and not asked: C-20.
- Provisional values discarded as derivable or already stated (the agent decided, marked propuesto): C-16, C-17, C-18, C-21, C-22, C-23, C-25, C-27, C-30, C-34, C-35 (reasons in questions.json); among them C-34 (operator interface: a local command-line program, not the web) and C-35 (operating system: required functions with the vendor 64-bit Raspberry Pi OS Lite as reference candidate, PAR-334; its page was not read).
- Forced closures: Q-03-01 (force true, value O1, supply outside the enclosure; mvp-criteria steps 1, 3 and 4).
- Beyond-MVP elements kept out of the package:
  - alert from the received channel power when a limit is configured
  - per-station on-air schedule in the station-assignment reference, so silence counts only scheduled hours
  - delivery of alerts outside the web view (e-mail, message, remote notification, alert when the whole node is down)
  - encrypted access (HTTPS) and any credential or token
  - power map spans longer than 24 h (up to the 744 h of the history) and export of a view as image or table
  - download of a whole run as one archive, and of the calibration and validation record files
  - monitoring of the board temperature and of memory pressure with protective actions, and a remote supervisor that restarts a node that is off
  - a second watchdog path (external hardware timer or smart power switch)
  - agreement judged on more than two sites, on field signals received at the same time at both sites, or by a statistical test over the whole run
  - runtime measurement of the node power draw and of the fan speed, solar-load shielding of the enclosure, and a fan-failure alert
  - per-directory disk quotas and a second storage device
  - live availability counter and its display in the node status view
- Routine proposed parameters (not critical): the list is in stages/ctx03/items.json: `jq '.items[]|select(.type=="PAR" and .critical==false)'`.
- Reopenings of finished modules (each once, additive): SPEC-16, SPEC-17, SPEC-18, SPEC-19 (three times; one for a defect found by SPEC-23: the 24 h reboot limit was kept in memory and is now restored from the supervisor log), SPEC-10, SPEC-14, SPEC-15, SPEC-22 (consumer-test findings).
- Order note: SPEC-18 and SPEC-19 were run before SPEC-20 although the register order lists SPEC-20 first; their dependencies were done and no content is affected; the register order was updated and equals the tsort.

## 7. Gate result (V2)
| ID | Verdict | Ids | Evidence |
|---|---|---|---|
| G03-1 | PASS | Ctx 02, Ctx 01, Ctx 00 | the three hashes equal those admitted (c01bcc54…, f9a753c6…, 63f807ee…); Ctx 02 approved; no .sha256 files exist upstream, the comparison is with state.json |
| G03-2 | PASS | criteria file 03.2 | sha256 30364e4f… equals the recorded one; the file is older than 03.2.md |
| G03-3 | PASS | DEC-03-01 to DEC-03-06 | no hardware decision with more than two alternatives or one without dominance; the hardware is locked at V1 and unchanged |
| G03-4 | **FAIL** | Q-03-02 to Q-03-09 | eight questions with gate V2 are open: they block APROBAR until answered or force-closed |
| G03-5 | PASS | 163 ids | every upstream id has a disposition; every specify id is closed by a SPEC; 24 of 24 SPEC done; 17 TBD ranges closed; every open point is closed or open with a named qualification test |
| G03-6 | PASS | 332 + 1 PAR | no PAR with a missing field; no TBD, TODO or to-be-defined in the modules; units consistent; no DFR is owned by Ctx 03 (DFR-01, 02, 03 travel intact with their window open; DFR-04 and DFR-05 closed in Ctx 02, detail in SPEC-20 and SPEC-05) |
| G03-7 | PASS | RB-10 to RB-54 | no row exceeds; 33 fit, 1 tight (RB-51), 13 unverified, each with a qualification test; arithmetic of every row recomputed inline; open points OP-02 to OP-09, OP-12, OP-13 stay open with named tests |
| G03-8 | PASS | TST-001 to TST-156 | one acceptance test per AC (74 of 74); thresholds equal the criteria except the three deferred ones (AC-19, AC-34, AC-51), replaced by their closed value inside the window; three cases and fails_if in all; every REQ and LIM with disposition specify is covered |
| G03-9 | PASS | all | locked hash unchanged; no executable code; no Ctx 00, 01 or 02 item modified; no new requirement; figures cited or derived, the assumed ones marked propuesto (conductance 9 W per m2 K, 4 cycles per operation, fault rates, 50 MB runtime base) |
| G03-10 | PASS | register | tsort has no cycle and equals the register order |
| G03-11 | NOT_EVALUABLE | consumer test | the blind implementer was not run; the inline pass found 3 questions needing a design decision, all resolved; no independent reader confirmed that none remains |

Passes run inline (shared context, weaker than a fresh reader): the blind review of dispositions, the consumer test, the independent recheck of G03-3, G03-6, G03-7 and G03-9, and the independent pass of the question run.

Warnings (never blocking):
- Tight budget row: RB-51 (the sequential chain of 4.9835 s is 83.1 % of the 6 s period; margin 16.9 % against 30 %), accepted with the reasoning in SPEC-21.
- Unverified rows with their tests: RB-08, RB-10, RB-13, RB-14, RB-19, RB-31, RB-34, RB-37, RB-39, RB-43, RB-47, RB-48, RB-49.
- Planning margins and assumed figures are propuesto and shown for you to change: memory and storage 20 %, compute 30 %, thermal headroom 10 degC, power ceiling 80 %, fault rates 120 restarts and 10 reboots per 30 days, 50 MB runtime base per unit.
- The hardware watchdog of the board is not stated in the datasheet snapshot (E-SUP-007 protection unverified until TST of PAR-239).
- Parts without a read datasheet value: cable entries and mast adapter (OP-12); retail prices are undated (OP-05).
- The sensor-offline reading (Q-03-04), the silence reading (Q-03-05) and the REQ-12 outputs (Q-03-08) are interpretations of the requirements shown with their provisional value.

## 8. Pending decision
Computed verdict: **FAIL on G03-4** (eight open V2 questions) and G03-11 NOT_EVALUABLE; the other nine gates PASS.
Fill `feedback.md`: APROBAR, AJUSTAR or DETENER. **APROBAR is not accepted until the eight blocking questions are answered or force-closed (CERRAR_FORZADO: Q-03-nn).** Feedbacks used: V2 0 of 3.
Presentation R1 accepts: answers, themes and a decision.
