# Integration — V2 presentation R1
Decision APROBAR (feedback.md line 2). All eight blocking questions are answered with option O1, the value the modules already use; no module is reopened.
| Id | Person's text (line) | Change | Affected items | Re-entry | Disposition |
|---|---|---|---|---|---|
| Q-03-02 | O1: k = 2, 10 of 12 points with En <= 1, none above 6 dB, 60 vacant observations from 10 channels (line 4) | the provisional value becomes the answer; DFR-04 thresholds approved | PAR-256 to PAR-262, PAR-266; SPEC-20; TST of AC-51 | none | no-op-confirmed |
| Q-03-03 | O1: 8 at once, 64 waiting for 30 s, 20 MB/s of download, a busy answer on saturation (line 5) | none | PAR-204 to PAR-206, PAR-222, PAR-223; SPEC-18 | none | no-op-confirmed |
| Q-03-04 | O1: alert also when scans fail and no records are published, 18 s from the last valid record (line 6) | none | PAR-184, PAR-185; SPEC-17, SPEC-19 | none | no-op-confirmed |
| Q-03-05 | O1: count the hours the assigned channel is observed free, no broadcast schedule; alerts for stations that legitimately cease are accepted (line 7) | none | SPEC-17 silence rule | none | no-op-confirmed |
| Q-03-06 | O1: delete closed segments older than 30 days first, then stop writing the report and keep monitoring flagged; later results are not saved until space returns (line 8) | none | SPEC-15 E-RPT-003 | none | no-op-confirmed |
| Q-03-07 | O1: a result is produced when its write completes; the scan being written at the cut is not produced (line 9) | none | PAR-330, PAR-331; SPEC-23; TST of AC-73 | none | no-op-confirmed |
| Q-03-08 | O1: calibrated power, occupancy state and duty cycle with the limit fields where they apply (line 10) | none | SCH-19; TST of AC-12 | none | no-op-confirmed |
| Q-03-09 | O1: a traceable source and an independent reference, both <= 0.5 dB (k = 2) adopted as a requirement; their effective availability still has to be confirmed and their cost is outside the 3,200 USD (line 11) | none; the availability stays a point to confirm | PAR-87, PAR-95, PAR-137; SPEC-10, SPEC-11 | none | no-op-confirmed |
| T-01 | approval to continue with the implementation; the approval does not mean that the qualification tests were run or passed, nor that the instruments are confirmed (line 13) | recorded in CONTEXT-ctx03.md as what travels open to the build stage | none | none | no-op-confirmed |
