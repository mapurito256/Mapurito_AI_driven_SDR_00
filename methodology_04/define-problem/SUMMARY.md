# Ctx 00 — one-page delivery summary

**What this is.** The Ctx 00 (Project Definition) stage of the build-package
engine, organized and executable end to end on one seed case. Rigor profile:
MVP (N0). Pure Python, standard library only, zero dependencies.

## Files created

| File | Role |
|---|---|
| `SKILL.md` | Stage instructions: model/engine split, three invariants, six sub-stages, commands. |
| `references/record-schema.md` | Closed fields per item (RM-12) + all closed catalogs. |
| `references/source-registry-schema.md` | SRC with resolvable id + local snapshot (RM-13). |
| `references/sufficiency-checklist-s00.md` | 10 intention dimensions (RM-14, advisory). |
| `references/elicitation-guide.md` | Empty category ⇒ OQ; nothing invented (RM-15). |
| `scripts/rules_engine.py` | The engine: `segment check quotes sufficiency build freeze`. Fail-closed. |
| `calibration/case-seed/input.md` | Seed intake: FM spectrum-sensing sensor. |
| `calibration/case-seed/record.json` | The model's typed, cited items for the seed. |
| `calibration/case-seed/sources/*.md` | Two local source snapshots (illustrative). |
| `calibration/case-seed/expected-baseline.json` | The frozen baseline the seed must produce. |
| `tests/test_s00.py` | 10 fail-closed tests. |
| `RUNBOOK.md` | The exact P/D/X/C run sequence with commands and exit conditions. |

## Commands (run from the skill root)

```
python3 -I scripts/rules_engine.py segment     calibration/case-seed/input.md --out /tmp/lock.json
python3 -I scripts/rules_engine.py check        calibration/case-seed/record.json --intake calibration/case-seed/input.md
python3 -I scripts/rules_engine.py quotes       calibration/case-seed/record.json --intake calibration/case-seed/input.md --sources calibration/case-seed/sources
python3 -I scripts/rules_engine.py sufficiency  calibration/case-seed/record.json
python3 -I scripts/rules_engine.py build        calibration/case-seed/record.json --intake calibration/case-seed/input.md --sources calibration/case-seed/sources --out /tmp/candidate.json
python3 -I scripts/rules_engine.py freeze       /tmp/candidate.json --intake calibration/case-seed/input.md --sources calibration/case-seed/sources --out /tmp/baseline.json
python3 -m unittest discover -s tests
```

## Definition of done — met

1. The seed runs start-to-finish and produces a frozen Project Definition
   Baseline (content sha256 `7cf56b4c…`, frozen sha256 `d831dde9…`).
2. The tests pass (10/10), including the three required rejections: a
   nonexistent citation (G00-H3), unclassified material (G00-H1), an empty
   exclusion list (G00-H5).
3. The RUNBOOK reproduces the pass without reading the code.
4. This summary.

## Hard gates implemented (fail-closed, N0)

SCHEMA (RM-12), G00-H1 intake coverage, G00-H3 literal citations, G00-H4
objective+measure (no threshold), G00-H5 scope (non-empty exclusions), G00-H6
sources with snapshot + triggers resolved (RM-13), G00-H7 OQ closed + ASM
complete, G00-H8 no-solution lexicon, and the freeze (RM-16).

## What was cut for viability (deferred, noted)

- **N1/N2 as hard gates.** G00-H2 (catalog completeness), G00-H9 (blind probe)
  and the 10 intention dimensions (RM-14) run as **advisory** notices in the
  `sufficiency` command, never blocking — per the MVP profile.
- **Blind probe (00.6) automation.** Not run; its candidates would be advisory
  only (its power in Ctx 00 is unmeasured — `C00-11`).
- **Execution environment** (`proceso-build-package.md` §10): event log /
  telemetry, the adjust-stage cycle, strict hash versioning, n≥3 runs, and the
  full six-section DEE. `freeze` emits a minimal frozen baseline, not a DEE.
- **Deterministic segmentation** is bullet-based (`- ` lines) rather than a
  general NLP segmenter — the simplest thing that numbers statements stably
  (`C00-04` granularity left open).
- **Single seed case, fixed paths.** No case bank, no config system, no CLI
  abstraction layer — direct JSON-in / JSON-out commands.
- **Catalog contents** (fields, stakeholder types, triggers, solution lexicon)
  live as constants in the engine and are mirrored in the reference docs, rather
  than in separate editable catalog files.

## Open design decisions carried (not resolved here)

`C00-01` MOE threshold boundary with Ctx 01 (implemented as: no threshold in
Ctx 00); `C00-02` objective-count range (not gated); `C00-03` solution-lexicon
contents (a starter domain list); `C00-10` trigger with no governing source
(implemented as: becomes an ASM/OQ, does not hard-block); `C00-11` blind-probe
power (advisory only).
