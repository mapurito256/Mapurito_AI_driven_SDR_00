# Ctx 02 — one-page delivery summary

**What this is.** The Ctx 02 (Architecture and Design Resolution) stage of the
build-package engine, organized and executable end to end on one seed case.
Rigor profile: MVP (N0 main line). Pure Python, standard library only, zero
dependencies.

## Files created

| File | Role |
|---|---|
| `SKILL.md` | Stage instructions: model/engine split, five invariants, seven sub-stages, commands, two human stops. |
| `references/decision-class-catalog.md` | Classes derived backward from Ctx 03 (K2). |
| `references/criteria-scales-guide.md` | Eliminatory vs weighted; the frozen 0–3 scale; sensitivity. |
| `references/gate-report-s02.md` | The shape of the gate-2 report. |
| `scripts/rules_engine.py` | The engine: `admit freeze-criteria trade-study graph coverage gate freeze`. Fail-closed. |
| `calibration/case-seed/requirements-baseline.json` | **Synthesized** frozen Ctx 01 input (FM sensor). |
| `calibration/case-seed/record.json` | The model's Ctx 02 items + freeze block. |
| `calibration/case-seed/expected-baseline.json` | The frozen Selected Architecture + Plan. |
| `calibration/case-seed/expected-gate-report.md` | The gate-2 report. |
| `tests/test_s02.py` | 9 fail-closed tests. |
| `RUNBOOK.md` | The exact P/D/X/C run sequence with the two human stops marked. |

## Commands (run from the skill root)

```
python3 -I scripts/rules_engine.py admit          calibration/case-seed/record.json --baseline calibration/case-seed/requirements-baseline.json
python3 -I scripts/rules_engine.py freeze-criteria calibration/case-seed/record.json --at 1000 --out /tmp/rec.json
python3 -I scripts/rules_engine.py trade-study     calibration/case-seed/record.json
python3 -I scripts/rules_engine.py graph           calibration/case-seed/record.json
python3 -I scripts/rules_engine.py coverage        calibration/case-seed/record.json --baseline calibration/case-seed/requirements-baseline.json
python3 -I scripts/rules_engine.py gate            calibration/case-seed/record.json --baseline calibration/case-seed/requirements-baseline.json
python3 -I scripts/rules_engine.py freeze          calibration/case-seed/record.json --baseline calibration/case-seed/requirements-baseline.json --out /tmp/arch.json
python3 -m unittest discover -s tests
```

## Definition of done — met

1. The seed runs start-to-finish, consuming the (synthesized) Ctx 01
   Requirements Baseline, and produces a frozen **Selected Architecture +
   Implementation Plan** (content sha256 `41ac4448…`, frozen `5eca8d2d…`) plus a
   readable gate-2 report.
2. The tests pass (9/9), including the four required rejections: a DEC with no
   REQ (RM-25), weights fixed after scoring (G02-2), a winner violating an
   eliminatory criterion (G02-3), a cyclic graph (G02-5).
3. The RUNBOOK reproduces the pass without reading the code, with the two human
   stop points explicit (weights/scales at 02.3; gate 2 at 02.7).
4. This summary.

## What was cut for viability (deferred, noted)

- **Ctx 01 is not implemented in this project.** The stage input is a
  **synthesized** frozen Requirements Baseline for the FM sensor, derived from
  the Ctx 00 seed. Replace it with the real Ctx 01 output when that stage exists.
- **Branch 02.4b (model & data) and gates G02-6 / G02-7** (branch harvest; dB
  budget and commercial-module selection) — not implemented. The seed is built
  so the classical detector wins DCL-02, so the branch never fires, as intended
  by the MVP scope.
- **Blind probe (RM-22)** — manual, not automated here.
- **Event log / telemetry, adjust-stage cycle, strict hash versioning, n≥3 runs,
  and the full six-section DEE** — deferred; a minimal readable gate report
  stands in.
- **Shared engine**: for viability the engine is a self-contained script (shared
  helpers duplicated from Ctx 00 rather than imported from a common package).
- **The decision-class catalog** is provided in the record and verified for K2
  coverage; machine backward-derivation from a Ctx 03 inventory is deferred
  (`C02-01`).
