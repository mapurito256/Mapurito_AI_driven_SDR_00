---
name: define-problem
description: Ctx 00 — turn a heterogeneous intake (an idea, a proposal, objectives, a requirements document) into an approved problem-definition document, before any requirement or architecture exists. Use when starting the build-package process on a new problem. This is the only entry point; it loads the dp-* skills in order.
---

# define-problem — Ctx 00 (define the problem)

Ctx 00 turns a heterogeneous intake into an approved, readable problem
definition: the agreed, stable problem, before any requirement or architecture.
No program validates or decides here — the agent writes the document and checks
it by following the skills below. The only output is
`output/problem-definition.md`; there is no intermediate JSON and nothing is
frozen by a program.

This skill orchestrates. It holds the flow order, where state lives, and the
stop rules, and it loads one sub-stage or cross-cutting skill at a time. It does
not hold the detail of any sub-stage; each skill does.

## Three general rules

1. **The person decides.** Purpose, scope, functionality and priorities are the person's decisions, never the agent's. The agent extracts, states, measures and asks; it does not choose what the project is for.
2. **Human validation only at the end.** There is no human review between sub-stages. Open questions found in steps 1 to 5 accumulate without stopping the flow and are presented together in the final document.
3. **Never invent.** Where the material does not reach, raise an open question; never fill a gap from the agent's own knowledge. A value, unit or sense absent from a cited quote is never marked declared.

## Working files

The stage reads and writes only these, defined under **Working files** in
`references/record-schema.md`: `output/intake.md` (the numbered, immutable
statements), `output/sources/SRC-nn.md` (one copy per normative source), and
`output/problem-definition.md` (the final document).

## The skills

Load each from its folder under `skills/` (`skills/<name>/SKILL.md`); each
folder name equals its skill `name`. The sub-stage and cross-cutting skills are
not entry points — only this
orchestrator loads them.

| Skill | Role |
|---|---|
| `dp-order-material` | Sub-stage 1: flatten, number and classify the material. |
| `dp-problem-objectives` | Sub-stage 2: problem, objectives and success measures. |
| `dp-stakeholders-environment` | Sub-stage 3: stakeholders and environment. |
| `dp-boundary-scope` | Sub-stage 4: boundary and scope. |
| `dp-normative-sources` | Sub-stage 5: normative sources and obligations. |
| `dp-close-feedback` | Sub-stage 6: consolidate, check structure, lead the feedback. |
| `dp-gap-search` | Cross-cutting: the criteria and the re-runnable gap pass. |
| `dp-verify-citations` | Cross-cutting: literal citation verification. |
| `dp-verify-consistency` | Cross-cutting: classification, magnitude and contradiction audit. |

Formats shared across skills live in `references/record-schema.md`.

## Base flow

Run the six steps in order. Each step writes its section, then runs the
verifications named. In steps 1 to 5 verification covers only what was just
written; only step 6 and each feedback round verify the whole document, so the
cost does not multiply.

| Step | Skill that writes | Verification | Exit condition |
|---|---|---|---|
| 1 | `dp-order-material` | `dp-verify-consistency` part A, on section 1 | Count equals N; section 1 without duplicates |
| 2 | `dp-problem-objectives` | `dp-verify-citations` on sections 2 and 3; `dp-gap-search` section mode | Problem, at least one objective with a measure, no solution or threshold |
| 3 | `dp-stakeholders-environment` | `dp-gap-search` section mode | At least one stakeholder and one environment condition, with citation |
| 4 | `dp-boundary-scope` | `dp-verify-consistency` parts A and B on section 5; `dp-gap-search` section mode | At least one item inside and one exclusion with a reason; nothing both inside and outside |
| 5 | `dp-normative-sources` | `dp-verify-citations` on section 6, with the source copies; `dp-gap-search` section mode | Each source named, verified, or marked unverified with a question |
| 6 | `dp-close-feedback` | `dp-verify-citations` and `dp-verify-consistency` (A, B and C) complete; structural checklist; `dp-gap-search` full mode | Reports `GREEN`, structure complete, document presented |

## Feedback

`dp-close-feedback` leads the feedback. The person answers every open question
with a content answer or a forced closure; both count as closed, and the
document cannot be approved while any question is open. There are at most three
feedback rounds, and `dp-gap-search` re-runs at most twice — after rounds 1 and
2, never after round 3. If the document is not clean after round 3, the stage is
declared not approved and restarted with a corrected input.

## Stop rules

1. Do not move to the next step while a verification is `FAIL`. Correct it and repeat the same verification.
2. Never relax a rule to make a verification pass, and never edit `output/intake.md`.
3. Three correction attempts per verification. If it still fails, present the document with the unresolved failure stated in a box at the top, and the person decides.
4. Each verification leaves its verdict in section 10. A step is not finished while its report is missing.
5. Run the two verification skills in an independent context when the environment offers subagents; otherwise run them in the same context with the evidence table.

## Where state lives

All stage state lives in the document itself, in section 10: the feedback log
(one entry per round) and the two counters — feedback rounds used (n of 3) and
gap search re-runs used (n of 2). There is no event log and no separate state
file.

## Hand-off to Ctx 01

The approved `output/problem-definition.md` is the input to Ctx 01. It carries
the problem; the objectives with their success measures (no thresholds — a
threshold is Ctx 01's work); the stakeholders and environment; the boundary and
scope (in, out, exclusions); the verified sources and obligations; the open
assumptions with their owner and closure criterion; the person's answers,
incorporated into their sections; and the feedback log of section 10, which
records every force-closed question.
