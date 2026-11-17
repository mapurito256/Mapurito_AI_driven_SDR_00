# RUNBOOK — one full pass of Ctx 02

This runs one complete pass of Ctx 02 on the seed case and ends in a frozen
Selected Architecture + Implementation Plan. Follow it top to bottom; you do not
need to read the engine code. Every step says what the **model** writes, what
**command** the engine runs, and the **exit condition** that must hold.

Rigor profile = MVP (N0 main line). Gates are fail-closed: if a command prints
`FAIL-CLOSED`, fix the record and re-run the same command. Never edit a gate to
make a step pass — correct the record, never the rule.

> **Input note.** Ctx 01 (`specify-requirements`) is not implemented in this
> project. `requirements-baseline.json` is a **synthesized frozen Requirements
> Baseline** for the FM spectrum-sensing seed, standing in as this stage's
> input. When Ctx 01 exists, replace that file with its real frozen output.

## Setup

```
cd resolve-architecture
CASE=calibration/case-seed
ENG="python3 -I scripts/rules_engine.py"
```

---

## P · 02.1 Admission & decision-class catalog

**Model:** nothing to write (no model content in 02.1). The record already
carries the `DCL` catalog and the items.

**Engine:**

```
$ENG admit $CASE/record.json --baseline $CASE/requirements-baseline.json
```

**Exit (G02-1):** `admit` prints `GREEN`. The Requirements Baseline is frozen
and its hash matches; the record pins that hash; every applicable `DCL` is in
the catalog.

---

## D · 02.2 Classes & alternatives

**Model:** for each `DCL`, the `ALT` alternatives with a cited source (≥2 in
every critical class; the classical baseline present where a learned block
competes), each with its provenance. (In the seed these are already in
`record.json`.)

**Engine:** verified at close by `gate` (RM-26, citations).

**Exit:** each critical class has ≥2 alternatives; every declared alternative
cites a known id.

---

## D · 02.3 Criteria & scales · FREEZE  — **HUMAN STOP 1**

**Model:** one `CRT` per dimension, each citing the `REQ` it derives from,
marked eliminatory or weighted, with an anchored 0–3 scale for qualitative ones.

**Person (stop 1):** fixes the **weights** of the weighted criteria and approves
the **anchored scales**. This is an input, not a gate signature.

**Engine — freeze the criteria before any scoring:**

```
$ENG freeze-criteria $CASE/record.json --at 1000 --out $CASE/record.json
```

(The seed ships with the freeze block already set at `t=1000`, before the
`scored_at=2000` of every `DEC`; this command re-affirms it.)

**Exit (G02-2 setup):** the criteria/weights/scales hash and timestamp are
recorded. Scoring must happen **after** this timestamp.

---

## D · 02.4 Trade study

**Model:** the evidence per cell `(ALT, CRT)` — a passed/failed mark for
eliminatory criteria, an anchored level for weighted ones — plus the rationale
citing matrix rows. **The model does not compute or propose the winner.**

**Engine:**

```
$ENG trade-study $CASE/record.json
```

The engine runs the eliminatory filter first, the weighted sum over survivors,
and the sensitivity analysis; it **computes the winner** and checks the model's
`chosen` equals it.

**Exit (G02-2, G02-3):** `trade-study` prints `GREEN`. Every winner passes all
eliminatory criteria; non-robust decisions are listed (in the seed, `DEC-05`).

---

## D · 02.5 Components, partition & plan

**Model:** the `CMP` each decision implies (with realization and, if acquired,
commercial reference), their `DEP` edges, and the assignment of each `REQ`.

**Engine:**

```
$ENG graph $CASE/record.json
```

**Exit (G02-5):** the graph is acyclic and the engine prints the Implementation
Plan as its topological order.

---

## X · 02.6 Contrast: coverage

**Engine:**

```
$ENG coverage $CASE/record.json --baseline $CASE/requirements-baseline.json
```

**Exit (G02-4):** K1a (each assignable REQ covered), K1b (each CMP justified),
K2 (each DCL resolved), K3 (each CRT derives from a REQ) all at 100%.

---

## C · 02.7 Close & gate 2  — **HUMAN STOP 2**

**Engine — re-run all hard gates and show the report:**

```
$ENG gate $CASE/record.json --baseline $CASE/requirements-baseline.json
```

**Person (stop 2):** reads the gate-2 report, **chooses the winner of each
non-robust decision** (here `DEC-05`), and signs gate 2. The green checklist is
necessary, not sufficient; the person's question is *can Ctx 03 register this
without inventing?*

**Engine — freeze (after the human's decision):**

```
$ENG freeze $CASE/record.json --baseline $CASE/requirements-baseline.json \
    --out $CASE/architecture.frozen.json
```

**Exit (all gates + RM-16):** all hard gates green; the frozen Selected
Architecture + Implementation Plan is written. It matches
`expected-baseline.json` (content sha256 begins `41ac4448`, frozen `5eca8d2d`).
That file is this stage's output and the input to Ctx 03.

---

## Expected result on the seed

- `admit` GREEN — baseline frozen & matching; 5 applicable DCL.
- `trade-study` GREEN — 5 winners computed; `DEC-05` non-robust → person.
- `graph` GREEN — plan `CMP-01 → CMP-02 → CMP-03 → CMP-04 → CMP-05`.
- `coverage` GREEN — K1a/K1b/K2/K3 at 100%.
- `gate` / `freeze` GREEN — architecture frozen.

## Tests

```
python3 -m unittest discover -s tests -v
```

Nine fail-closed tests, including the four required rejections: a DEC with no
REQ (RM-25), weights fixed after scoring (G02-2), a winner violating an
eliminatory criterion (G02-3), and a cyclic graph (G02-5).
