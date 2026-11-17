# elicitation-guide.md — empty category ⇒ OQ; nothing is invented (RM-15)

Elicitation is **advisory (N1)** in this MVP: it is guidance for the model, not
a hard gate. The one rule that matters: **nothing is invented.** Where the
intake does not reach, the model opens an open question (`OQ`); it never fills
the gap from its own knowledge.

## The loop

1. The model drafts typed items from the intake, each with a citation.
2. For every empty catalog category (an absent common-card field, a missing
   stakeholder type, an unresolved applicability trigger, an objective with no
   measure), the model writes an `OQ` instead of guessing.
3. The user answers. **An answer re-enters as a new `STM`** and is classified in
   00.1 like any other statement, then flows into the sub-stage it belongs to.
4. At close, every `OQ` is either `closed` (answered) or `converted` into an
   `ASM` with an owner and a closure criterion. Zero `OQ` may stay `open`
   (G00-H7).

## What becomes an OQ, not an item

| Situation | Do | Not |
|---|---|---|
| A stakeholder category is empty | `OQ`: "who is the …?" | invent a plausible stakeholder |
| An objective has no success measure | `OQ`: "how is success measured for OBJ-nn?" | assign a unit from domain memory |
| An applicability trigger fires but the corpus has no governing source | `OQ`, or an `ASM` with owner + criterion | cite a regulation from memory |
| The intake names a solution | `ASM` / Ctx 02 candidate, with its citation | write it into `PRB` or `OBJ` |
| A number is needed but the intake gives none | `OQ` | write a `proposed` number as if `declared` |

## Provenance discipline

- `declared` — the value is in a cited quote, verbatim.
- `derived` — the model computed it from cited material, choosing nothing.
- `proposed` — the model chose it because nothing determined it. It is marked,
  and a human must approve it at the freeze.

A value, unit or sense absent from the quote is never `declared`, no matter who
said it.
