---
name: dp-boundary-scope
description: Draws the boundary between what the system does and what is excluded, with external entities and scope; loaded by define-problem, not invoked directly.
---

# dp-boundary-scope

## Purpose

Draw the line between what the system does and what is left out. The exclusion
list is never empty: a scope with no explicit exclusions has not been examined.

## Inputs

- Sections 1 to 4 of `output/problem-definition.md` and `output/intake.md`.
- `../../references/record-schema.md` for **Citation grammar** and **Provenance marks**.

## Procedure

1. Define what is inside the system (the boundary elements).
2. Identify the external entities the system interacts with and the direction of each flow.
3. List what is explicitly in scope; each in-scope item traces to an objective in section 3.
4. List what is explicitly out of scope; each exclusion carries the reason it is excluded, citing the material or an objective.
5. If an element of the material fits neither clearly inside nor clearly outside, raise it as an open question through `dp-gap-search` rather than forcing a side.
6. Write section 5 with provenance marks.
7. Run `dp-verify-consistency` parts A and B over section 5.
8. Run `dp-gap-search` in section mode over section 5.

Do not invent exclusions to fill the list. If you cannot state an exclusion's
reason by citing the material or the objectives, do not include it.

## Output

Section 5 written: in scope (each tracing to an objective), out of scope (each
with a reason), and external entities with flow direction, all provenance-marked.

## Exit condition

At least one in-scope item and at least one exclusion with a reason, nothing
both inside and outside, and `dp-verify-consistency` part A over section 5 is
`GREEN`.

## If it fails

If part A reports an item on both sides of the scope, correct the document as
`dp-verify-consistency` directs. If the exclusion list would be empty, examine
the objectives again for what the system deliberately does not do; do not leave
it empty and do not pad it with unfounded exclusions.
