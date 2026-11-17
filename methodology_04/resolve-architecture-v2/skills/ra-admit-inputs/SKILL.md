---
name: ra-admit-inputs
description: Reads the Ctx 00 and Ctx 01 outputs in order, runs the mechanical admission checks with shell commands, and records a disposition for every REQ, LIM and DFR; loaded by resolve-architecture-v2 at 02.1, not invoked directly.
---

# ra-admit-inputs

## Objective

Admit the upstream results read-only, prove with shell that they are the approved
ones, and decide for every `REQ`, `LIM` and `DFR` what it means for architecture.
Nothing upstream is modified (invariant 4) or dropped silently (invariant 5).

## Steps

1. **Read in this order**: `CONTEXT-ctx01.md`; `stages/ctx01/baseline/requirements-baseline.json`;
   `stages/ctx01/items.json` and `questions.json` (provenance of values and the
   human answers; consultation only); `output/problem-definition.md` of Ctx 00
   (scope section 5, environment section 4, registered solution suggestions
   section 7, assumptions section 9) and `output/sources/SRC-nn.md`.
2. **Shell checks** (record each result; no script):
   ```
   jq 'keys' stages/ctx01/baseline/requirements-baseline.json     # learn the shape first
   jq -r '.status' stages/ctx01/baseline/requirements-baseline.json
   jq -r '.approved' stages/ctx01/state.json
   sha256sum stages/ctx01/baseline/requirements-baseline.json
   jq -r '.approved.baseline_sha256' stages/ctx01/state.json
   test -s output/problem-definition.md && sha256sum output/problem-definition.md
   grep -n -i 'open question' output/problem-definition.md        # read section 8 by eye
   jq -r '.items[] | select(.type=="REQ" or .type=="LIM" or .type=="DFR") | .id' stages/ctx01/baseline/requirements-baseline.json
   ```
   If the baseline shape differs from `.items[]`, adapt the `jq` path and record
   the shape found. The baseline status must be `frozen` or `approved`; the two
   hashes must be equal; section 8 of the Ctx 00 document must hold no open
   question. A check that cannot be evaluated is `NOT_EVALUABLE`, never a pass.
3. **On failure** do not start. A Ctx 01 baseline that is not approved or whose
   hash differs is a defect upstream: emit `ESCALATION` `R1` with the reason. An
   open question in Ctx 00 is `ESCALATION` `R0`. Set `status: returned_upstream`
   and hand to `ra-feedback-cycle` for `CONTEXT-ctx02.md`.
4. **On success** create `stages/ctx02/` as in `references/records.md`, write
   `state.json` with the input hashes, and emit `STAGE_START`.
5. **Disposition.** For each `REQ` and `LIM` write, into `dispositions` of
   `items.json`, one code from `item-schema.md` (`architectural`,
   `detail-for-Ctx03`, `not-architectural`) and a one-line reason that quotes the
   statement. Ctx 01 v2 carries no architecture-relevance mark, so this judgement
   is made here. `architectural` means it changes a decision, a component or the
   hardware selection; `detail-for-Ctx03` means it fixes a value or procedure
   that Ctx 03 specifies.
6. **DFR.** For each `DFR` list its `etapa_responsable`. A `DFR` whose stage is
   `Ctx02` must be closed in this stage; leave `action` null until a `DEC`
   closes it, then write the `DEC` id. The others are `travels-intact`.
7. **Candidates.** List each solution named in Ctx 00 section 7 as a candidate
   alternative, not a decision, with its `SRC-nn`.
8. Write `substages/02.1.md`: input summary, check results, the disposition table,
   the `DFR` table, the candidates. Then hand to `ra-gap-questions` (`input`).

## Output format

`stages/ctx02/state.json`, `items.json` (`dispositions`, `dfr`),
`substages/02.1.md`, event `STAGE_START` (or `ESCALATION`).

## Do not

- Do not modify any Ctx 00 or Ctx 01 file or item.
- Do not judge whether the frozen content is complete; a content defect returns
  upstream.
- Do not leave a `REQ`, `LIM` or `DFR` without a disposition.
- Do not treat a Ctx 00 suggested solution as decided.
- Do not load any fixture or example dataset.
