# record-schema.md — shared formats for Ctx 00 (define-problem)

The single place where the formats of the stage are defined: the working
files, the identifiers, the classification categories, the provenance marks,
the citation grammar and matching rule, and the open-question block. Every
define-problem skill refers here by heading title instead of restating a
format. If a skill and this file disagree, this file is correct.

No program validates the stage. The agent writes and checks everything by
following the skills; this file only fixes the shapes they share.

## Working files

| File | What it holds |
|---|---|
| `output/intake.md` | The input material, flattened into one numbered statement per line (`STM-nn`), with a `Total statements:` line first. Immutable once numbered. |
| `output/sources/SRC-nn.md` | One plain-text/Markdown copy per normative source, named with that source's identifier. Citations to a source are checked against its own file. |
| `output/problem-definition.md` | The final readable document. It is the stage's only output; there is no intermediate JSON. |

## Identifiers

| Identifier | Names | Where it is assigned |
|---|---|---|
| `STM-nn` | One statement of the input material. | `output/intake.md`, in order of appearance, no gaps. Three digits past 99. |
| `SRC-nn` | One normative source and its snapshot file `output/sources/SRC-nn.md`. | Section 6 of the document. |
| `OQ-nn` | One open question. | Section 8 of the document. |
| `FB-n/OQ-nn` | The person's answer to `OQ-nn` in feedback round `n`. | Section 10 of the document. |

## Final document layout

`output/problem-definition.md` has these eleven sections, in this order:

1. **Input material** — the numbered statements with their category; discarded statements with their reason.
2. **Problem** — the problem in one sentence, cited.
3. **Objectives and success measures** — each objective with its operational decision and a success measure (what is measured, operational definition, unit, reference point, sense); no threshold.
4. **Stakeholders and environment** — typed stakeholders and environment conditions, cited.
5. **Boundary and scope** — in scope (each tracing to an objective), out of scope (each with a reason), external entities with flow direction.
6. **Normative sources and obligations** — verified sources, unverified sources with an open question, suggested obligations.
7. **Registered solution suggestions** — solutions named in the material, kept for a later stage; not part of the problem definition.
8. **Open questions** — one block per question (see **Open-question block**).
9. **Assumptions** — each with an owner and a closure criterion.
10. **Feedback log** — one entry per feedback round and the two counters (see the feedback skill).
11. **Pending decision** — the approve/adjust request.

## Classification categories (section 1)

Orienting, not a closed schema: `problem`, `objectives`, `scope`,
`constraints`, `expected results`, `environment`, `assumptions`. A statement
that fits none is kept with a short descriptive category of its own — never
dropped for not fitting.

A statement is either classified into one category or discarded with a reason,
exactly once. Reasons are a short open list: `solution`, `duplicate`, `noise`,
`out of stage`. A statement discarded as `solution` is not deleted: it goes to
section 7 (Registered solution suggestions) with its citation. A contiguous
block with no substantive content may be discarded as a range, written as one
line: `STM-120 to STM-135 · discard: noise`.

## Stakeholder types (section 4)

A guide, not a closed list: `user`, `affected`, `operator`, `maintainer`,
`regulator`, `data provider`, `payer`. A stakeholder that fits none is kept
with its own descriptive type. Users declare their `use`; the `affected`
(but not a user) type is easy to omit and omitting it omits obligations.

## Environment types (section 4)

A guide, not a closed list: `physical`, `electromagnetic`, `network`,
`temporal`, `access`. A hardware fact is an environment fact, never a design
limit.

## Provenance marks

Every element of the document carries one visible mark:

- `[D]` — **declared**: it is in the input material, cited literally.
- `[R]` — **derived**: the agent computed it from cited material, choosing nothing.
- `[P]` — **proposed**: the agent chose it because nothing determined it. It needs explicit human approval.

A value, unit or sense that is not in the cited quote is never `[D]`, whoever
said it.

## Citation grammar

Four forms, nothing else:

- `"<text>" [cite: STM-nn]` — a literal quote of a statement.
- `[cite: STM-nn]` — an anchor with no text: the statement exists.
- `"<text>" [cite: SRC-nn]` — a literal quote of a source, checked against `output/sources/SRC-nn.md`.
- `[cite: FB-n/OQ-nn]` — a citation of the person's answer, checked against section 10.

## Matching rule

A quote matches the cited text only if it appears there after:

- equalizing quote marks and dash variants,
- stripping `*`, `_` and backticks,
- collapsing runs of whitespace to one space.

Case is respected. Nothing else may differ: no synonyms, no reordering, no
ellipsis inside a quote. Two separated fragments are two quotes, not one.

## Open-question block

Every open question is written exactly like this, with all four fields plus a
state; a question missing any field is not included:

```markdown
### OQ-nn: <question in one sentence>

- **Affected section:** <the document section the answer belongs in>
- **Origin:** <STM-nn cited, or "absence: no statements about X">
- **Impact:** <what the next stage cannot produce without this answer>
- **Type:** information | precision | normative | contradiction
- **State:** open | closed (answered) | closed (forced)

<brief context if needed, at most two sentences>
```

Types: `information` (the datum is absent), `precision` (the datum is present
but its wording is ambiguous), `normative` (a source not provided is needed),
`contradiction` (two statements cannot both be true; the person chooses one
version). The criteria for raising a question live in the gap-search skill.
