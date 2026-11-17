# records.md — folder structure, state and event log for Ctx 01

Everything the stage produces is written to files, so the next stage reads the
result without depending on context memory. This file fixes the folder layout,
the shape of `state.json`, and the **nine** events of `events.jsonl`. A skill
emits only the events named here, with these exact names.

## Folder layout

```
ctx01/
  upstream/
    problem-baseline.json      frozen Ctx 00 baseline (input), with its hash
  record.json                  working items: REQ/LIM/AC/DFR/OQ + lists below
  state.json                   counters, current round, decision, open DFR
  events.jsonl                 append-only; one event per line (nine types)
  rounds/
    O<n>/
      dee.md                   the DEE for output O<n>
      response-form.md         the person's answers and themes for round n
      improvement-plan.md      the plan built from round n feedback
  output/
    requirements-baseline.json frozen on approval
    CONTEXT-ctx01.md           hand-off context for Ctx 02
```

## record.json

Top-level keys: `stage` (`Ctx01`), `upstream_baseline_hash`, `items` (the
`REQ`/`LIM`/`AC`/`DFR`/`OQ` objects of `item-schema.md`), `exclusions`
(`{upstream_id, code, cita}`), `discards` (`{stm, code, cita, detail}`),
`downgrades` (`{item, field, from, to}`), `omission_candidates`
(`{id, anchor_id, category, cita, disposition}`), `not_asked`
(question candidates not raised this run, with their discard note).

## state.json

| Field | Meaning |
|---|---|
| `stage` | `Ctx01` |
| `upstream_baseline_hash` | the admitted Ctx 00 hash |
| `round` | current output index `O<n>`, 1..6 |
| `question_runs_used` | new-question runs used, of 2 |
| `decision` | `pending` · `SEGUIR` · `APROBAR_CON_APLAZAMIENTO` · `DETENER` |
| `open_dfr` | list of open `DFR` ids |
| `not_acceptable_until_closure` | computed list reaching every open `DFR` |

## events.jsonl — the nine events (closed)

One JSON object per line. Every event carries `ts`, `event`, `round`. No other
event name is emitted; the token/model-call event of v1 is removed because the
agent cannot measure its own tokens reliably (a run may record `tokens:
not-measured`).

| # | `event` | Emitted by | Carries |
|---|---|---|---|
| 1 | `admission_checked` | orchestrator (01.1) | hash/frozen/seeded/inherited-OQ verdict |
| 2 | `items_drafted` | `sr-draft-items` | ids written or edited, with provenance |
| 3 | `questions_raised` | `sr-gap-questions` | `OQ` ids asked; count in `not_asked` |
| 4 | `coverage_contrasted` | `sr-coverage-contrast` | coverage table; independent-pass mode |
| 5 | `gate_evaluated` | `sr-gate-check` | per-gate verdict and evidence |
| 6 | `dee_emitted` | `sr-dee-report` | DEE path; candidate baseline hash |
| 7 | `feedback_received` | `sr-feedback-cycle` | round index; answers/themes read |
| 8 | `improvement_planned` | `sr-improvement-plan` | plan path; rows by disposition |
| 9 | `baseline_frozen` | orchestrator (01.7) | signer; decision; frozen hash |

## Hand-off: CONTEXT-ctx01.md

Written on freeze. Carries the frozen requirements and limits, the acceptance
criteria, the open deferrals with their brackets and the "not acceptable until
closure" set, the discards and downgrades, and the gate-1 decision with its
signer. This file, not context memory, is what Ctx 02 reads.
