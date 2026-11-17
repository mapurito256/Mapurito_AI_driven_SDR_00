# Integration — V1 R1
| Row | Source (feedback.md) | Change | Affected items | Re-entry | Disposition |
|---|---|---|---|---|---|
| 1 | Q-02-01, line 5: "El nodo debe contar con una red con la que pueda ajustar la fuente de tiempo." | time source = network time with the board RTC as fallback; Q-02-01 `answered` | DEC-12, CMP-06 | 02.3 | apply |
| 2 | Q-02-02, line 6: "Si, Puede el historial vivir solo en memoria volátil y persistirse solo el informe de cribado" | history store kept in volatile memory only; screening report on disk; Q-02-02 `answered` (gate V2) | DEC-02 | 02.2 | apply |
| 3 | Option, line 8: "Opcion A" | board = Raspberry Pi 5 8 GB; E4 of A remains `unverified`, accepted by the person | DEC-14, CMP-06, CMP-03 (output 5 V / 5 A), CMP-04 closure | 02.4 | apply |
| 4 | Decision, line 2: "APROBAR" and "Aprovar el resto" | approval of V1 requested; accepted only if no V1 question is open and no gate is FAIL after the full gate rerun | state | gate recheck | apply (conditional on the gate rerun) |
No theme was submitted. Nothing is `defer`, `reject`, `escalate` or `not-locatable`.
