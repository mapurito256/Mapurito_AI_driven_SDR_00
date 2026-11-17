# gate-report-s02.md — the shape of the gate-2 report

The `gate` command prints, and `freeze` re-prints, a readable gate-2 report.
It **calculates and exposes; it does not decide** — gate 2 is a person.

## What it shows

1. **Hard gates**, one line each with `[GREEN]`/`[RED]` and its ID:
   SCHEMA, G02-1, CITES, G02-2, G02-3, RM-25/26, G02-4, G02-5. A red gate lists
   its errors beneath it. (Order is a checklist first; detail follows.)
2. **Notice — decisions for the person**: every non-robust `DEC`, with the
   winner that flips under tolerance. These do **not** block; the person chooses
   at gate 2. Robustness is a notice, never a gate — blocking here would push
   someone to fake robustness or rig the weights, which is exactly what G02-2
   exists to prevent.
3. **Implementation Plan**: the topological order of the CMP/DEP graph. The
   plan is **calculated**, never written by hand.

## What it deliberately does not show (deferred, out of MVP scope)

- `G02-6` (model/data branch harvest) and `G02-7` (physical realization: dB
  budget, commercial reference) — the branch 02.4b is not triggered by this
  seed, so neither gate runs.
- The full six-section DEE, event-log cost figures, and the blind probe (RM-22,
  manual). These are noted in `SUMMARY.md` as cuts.

## How a person reads it

First pass: the gate checklist — all green is a necessary, not sufficient,
condition. Second pass: the notice list — the non-robust decisions are the real
judgement left to the person, together with the question the stage cannot
answer by code: *can Ctx 03 register this architecture without inventing?*
