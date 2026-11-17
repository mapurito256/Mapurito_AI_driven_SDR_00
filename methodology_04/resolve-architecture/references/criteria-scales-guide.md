# criteria-scales-guide.md — eliminatory vs weighted, and the frozen scale

A criterion (`CRT`) is either **eliminatory** or **weighted**, and every `CRT`
**derives from a `REQ`** (K3 / RM-26). Ctx 02 invents no requirement: a `CRT`
with no `REQ` of origin does not exist.

## Eliminatory vs weighted

- **Eliminatory** — derived from an obligatory `REQ` or a restriction. An
  alternative that fails it is **removed before scoring**; no good score on
  other criteria rescues it. In the matrix an eliminatory cell is `1` (pass) or
  `0` (fail). This is the non-compensatory filter and it runs **first** (G02-3).
- **Weighted** — contributes to a compensatory weighted sum over the survivors.
  Carries a `weight` and, when qualitative, an **anchored 0–3 scale**.

## The anchored 0–3 scale

A qualitative criterion (compute cost, adequacy, simplicity…) carries a written
0–3 scale describing what each level means. The level the model assigns to a
cell is the only free judgement it makes; it is anchored and listed apart in the
gate report. The scale is written **before** the alternatives are scored and is
part of what 02.3 freezes.

## What 02.3 freezes, and why order matters

`freeze-criteria` hashes the set **criteria + weights + scales** and stamps a
time. The engine then refuses any `DEC` scored before that time, and refuses a
criteria set whose hash no longer matches (G02-2). **The control is of order,
not of content**: the engine does not judge whether the weights are good — that
belongs to the problem owner — only that they were fixed before the first score.
Changing a weight after scoring is retrospective rationalization and is caught
by the hash comparison.

## Sensitivity (robust / non-robust)

After the weighted sum produces an order, the engine perturbs each weight by
±0.10 and each qualitative cell by ±1 level. If the winner flips under any
single perturbation, the decision is **non-robust** and is **listed for the
person** — it does not block. In the seed, `DEC-05` is non-robust by design.
