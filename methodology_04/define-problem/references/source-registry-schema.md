# source-registry-schema.md — SRC with resolvable id + local snapshot (RM-13)

No authoritative source enters Ctx 00 from the model's memory. A `SRC` exists
only with a **local snapshot** on disk and a **literal, verified citation**.
This is the stage's most severe control, because regulatory-citation
fabrication is measured highest exactly in the law+regulation+resolution chains
this engine is meant to serve. The model's confidence is never used anywhere.

## The `SRC` item

| Field | Meaning |
|---|---|
| `id` | `SRC-01`, `SRC-02`, … Referenced by `APP.src` and by any `derives_from.location`. |
| `text` | What the source is, in one line. |
| `issuer` | Who issued it. |
| `identifier` | A resolvable id (document number, title slug). |
| `version` | Version or snapshot tag. |
| `date` | Snapshot date. |
| `snapshot_file` | File name under the case's `sources/` directory. |
| `snapshot_sha256` | SHA-256 of the snapshot file's bytes. The engine recomputes it and rejects a mismatch. |

## What the engine checks (G00-H6, RM-13)

1. Every `SRC` has a readable snapshot file under `--sources`.
2. The declared `snapshot_sha256` matches the file's actual hash.
3. Every citation whose `location` is a `SRC` id (`quotes` / G00-H3) appears
   **literally** in that snapshot, after normalizing whitespace, quote and dash
   variants and markdown emphasis.
4. Every applicability trigger in the closed catalog is addressed by exactly one
   `APP`, resolved either to a `SRC` or to `not_applicable` with a cited reason.

## How to make a snapshot

Save the governing passage as a plain-text/markdown file in `sources/`, compute
its SHA-256, and put the hash in the `SRC` item. A value that a person merely
declares (in the intake or in an adjustment) does **not** satisfy this box: a
`SRC` needs a snapshot, not a spoken number. A declared value without a snapshot
becomes an `ASM` or an `OQ`, never a `SRC`.

> Seed-case note: the two snapshots under `calibration/case-seed/sources/` are
> illustrative local copies, not real legal instruments. They exist to exercise
> the literal-citation mechanism, not to state the law.
