---
name: resolve-architecture
description: Ctx 02 - Architecture and Design Resolution. Turn a frozen Versioned Requirements Baseline into a frozen Selected Architecture + Implementation Plan by comparing bounded alternatives with a trade study. Use after Ctx 01 (specify-requirements) and before Ctx 03 (compile-build-package).
---

# resolve-architecture — Ctx 02 (Architecture and Design Resolution)

Ctx 02 takes the frozen **Versioned Requirements Baseline** and turns it into a
**Selected Architecture + Implementation Plan**: decisions resolved by a trade
study with criteria derived from requirements and frozen before scoring; the
components they imply; an acyclic dependency graph whose topological order is
the plan. It is the first stage where the agent **compares and chooses** — the
hardest place for a model's free judgement — so the split is drawn so the model
never chooses.

This is the MVP build (rigor profile = MVP, N0 main line). What runs is one pass
over one seed case, end to end, with fail-closed gates.

## The model / engine split

- **The model** proposes alternatives, situates evidence per cell, and assigns
  an anchored-scale level. **It never chooses.**
- **The engine** (`scripts/rules_engine.py`, pure stdlib) runs the eliminatory
  filter, the weighted sum, the sensitivity analysis, cycle detection and the
  topological order, and the hard gates. It is **fail-closed**: on any
  inconsistency it accumulates errors and does **not** freeze. No model approves
  its own output; **gate 2 is a person.**

## Invariants (non-negotiable)

1. **Ctx 02 decides; it does not record the executable contract (Ctx 03) nor
   invent requirements (Ctx 01).** A `CRT` with no `REQ` of origin does not
   exist; every `DEC` cites a `REQ`.
2. **No Ctx 00/01 item is modified here.** The engine refuses to write over
   frozen items.
3. **The freeze is BEFORE scoring**: the control is of order, not content
   (G02-2, hash + timestamp).
4. **The plan is CALCULATED** as the topological order; it is never written.
5. **Six types only**: DCL, ALT, CRT, DEC, CMP, DEP. Partition and commercial
   reference are fields of CMP, not new types.

## The seven sub-stages

| Sub-stage | Produces | Command |
|---|---|---|
| **02.1** Admission & decision-class catalog | integrity verdict · DCL catalog · coverage lists | `admit` |
| **02.2** Classes & alternatives | `DCL`, `ALT` with citation (≥2 in critical) | *(model writes record)* |
| **02.3** Criteria & scales · **freeze** | `CRT` eliminatory/weighted · frozen hash | `freeze-criteria` |
| **02.4** Trade study | `DEC` with matrix, robustness, rationale | `trade-study` |
| **02.5** Components, partition & plan | `CMP`, `DEP`, topological order | `graph` |
| **02.6** Contrast: coverage | K1a/K1b/K2/K3 | `coverage` |
| **02.7** Close & gate 2 | frozen architecture + plan · gate report | `gate`, `freeze` |

**02.4b (model & data branch) and gates G02-6 / G02-7 are OUT of MVP scope** and
are not triggered by this seed (the classical detector wins DCL-02). See
`SUMMARY.md`.

## Two human stop points (the RUNBOOK marks them explicit)

1. **02.3 — the person enters the weights and the anchored scales** before
   scoring. The engine hashes and timestamps them; this is an input, not a gate.
2. **02.7 — gate 2** is the person's decision, including the choice of any
   non-robust decision.

## Commands

Run from this skill's root. Pass `-I` to Python (isolated mode).

```
python3 -I scripts/rules_engine.py admit           <record.json> --baseline <req-baseline.json>
python3 -I scripts/rules_engine.py freeze-criteria  <record.json> --at <timestamp> --out <record.json>
python3 -I scripts/rules_engine.py trade-study      <record.json>
python3 -I scripts/rules_engine.py graph            <record.json>
python3 -I scripts/rules_engine.py coverage         <record.json> --baseline <req-baseline.json>
python3 -I scripts/rules_engine.py gate             <record.json> --baseline <req-baseline.json>
python3 -I scripts/rules_engine.py freeze           <record.json> --baseline <req-baseline.json> --out <architecture.json>
```

The exact sequence with exit conditions is in `RUNBOOK.md`.

## Hard gates (fail-closed)

SCHEMA; G02-1 input integrity; CITES (literal citation); G02-2 freeze before
scoring; G02-3 eliminatory filter first + engine-computed winner; RM-25/26
(every DEC cites a REQ, CRT derive from REQ, ≥2 ALT in critical); G02-4 coverage
K1a/K1b/K2/K3; G02-5 acyclic graph + topological order = plan.

Sensitivity marks robust / non-robust: a non-robust decision is **listed** for
the person, not blocked.

## Files

```
resolve-architecture/
  SKILL.md                  this file
  references/
    decision-class-catalog.md   classes derived backward from Ctx 03 (K2)
    criteria-scales-guide.md    eliminatory vs weighted; the frozen 0-3 scale
    gate-report-s02.md          the shape of the gate-2 report
  scripts/
    rules_engine.py             the engine (stdlib only)
  calibration/case-seed/        FM spectrum-sensing seed case
    requirements-baseline.json  SYNTHESIZED frozen Ctx 01 input (stand-in)
    record.json                 the model's Ctx 02 items + freeze block
    expected-baseline.json      the frozen Selected Architecture + Plan
    expected-gate-report.md     the gate-2 report
  tests/
    test_s02.py                 fail-closed tests
  RUNBOOK.md                    the exact run sequence (two human stops marked)
  SUMMARY.md                    one-page delivery summary + what was cut
```
