# decision-class-catalog.md — the classes Ctx 02 must resolve

A **decision class** (`DCL`) is a hole the stage must fill with a `DEC`, or
declare not applicable with a code citing a `SCP-OUT`. The catalog is derived
**backward from the Ctx 03 element types** (every `PAR`, algorithm `CTR`,
`IF`/`SCH` and `ERR` Ctx 03 freezes must trace to a Ctx 02 decision) plus the
Ctx 02 box itself. Coverage K2 checks that each applicable class is resolved.

**MVP note.** In this MVP the catalog is provided in `record.json` as `DCL`
items and the engine verifies K2 over them; the backward-derivation from a
machine-readable Ctx 03 inventory is conceptual here (deferred, see `C02-01`).

## The classes exercised by the seed

| DCL | What it decides | Critical | Produces in Ctx 03 |
|---|---|---|---|
| `DCL-01` spectral estimation | How the spectrum is estimated | yes (≥2 ALT) | algorithm `CTR`, `PAR` (fft, window, overlap) |
| `DCL-02` detection method | How occupancy is decided | yes (≥2 ALT) | algorithm `CTR`, `PAR` |
| `DCL-03` representation | What each block produces/consumes | yes (≥2 ALT) | `SCH` versioned schema |
| `DCL-04` error handling | Behaviour on sample loss / saturation / tuning delay | no | `ERR` per obligatory state |
| `DCL-05` compute partition | Where processing runs | no | `CTR` partition field |

## Rules the engine enforces

- **K2**: every applicable `DCL` has a `DEC`; a non-applicable one carries an
  exclusion code.
- **Maturity policy (RM-26)**: a **critical** class carries **≥2 alternatives**.
  Where a learned/emergent block competes, the classical baseline is one of
  them (in the seed, `DCL-02` carries energy detection as the classical
  baseline next to the CNN).
- A learned alternative that fails the **dataset-feasibility eliminatory**
  criterion is filtered out before scoring. In the seed the CNN fails it, so
  the classical detector wins and the conditional model/data branch (02.4b,
  out of MVP scope) does not fire.
