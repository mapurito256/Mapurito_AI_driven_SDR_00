# sufficiency-checklist-s00.md — 10 intention dimensions (RM-14)

Sufficiency is **advisory (N1)** in this MVP: `rules_engine.py sufficiency`
prints notices and always exits 0. It never blocks the freeze. It is the
cheapest omission detector — comparing the record against closed catalogs — and
it is where the stage says out loud what it cannot yet guarantee, because Ctx 00
has no upstream baseline to measure coverage against.

Each dimension below, if empty, raises a notice. Per the elicitation rule
(`elicitation-guide.md`), an empty dimension should become an `OQ`, not an
invented item.

| # | Intention dimension | Covered when |
|---|---|---|
| 1 | Problem stated | at least one `PRB` |
| 2 | Objectives | at least one `OBJ` |
| 3 | Success measures | at least one `MOE` |
| 4 | Users | a `STK` of type `user` |
| 5 | Affected non-users | a `STK` of type `affected` |
| 6 | Operating environment | at least one `ENV` |
| 7 | Boundary | at least one `BND` or `EXT` |
| 8 | Scope in | a `SCP` with `side: in` |
| 9 | Scope out | a `SCP` with `side: out` |
| 10 | Authoritative sources | at least one `SRC` |

The command also reports two further advisory catalogs:

- **Common-card field completeness** (G00-H2, advisory here): which of the nine
  `STM.field` values have no statement — the absent-fields map.
- **Stakeholder-category completeness**: which of the seven `stk_type` values are
  absent, so each is either present with a citation or consciously left out.

**Known limit, declared.** None of these mechanisms catches what the user never
said and no catalog contemplates. That residual omission is only found later,
as an R0 defect. Interview-assisted elicitation recovers on the order of
three-quarters of present requirements in controlled studies; the design assumes
a substantial fraction is lost, which is why the catalogs and forced elicitation
are necessary, not optional.
