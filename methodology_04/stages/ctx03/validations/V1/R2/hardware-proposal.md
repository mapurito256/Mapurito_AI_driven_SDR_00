# V1 — Hardware references — presentation R2
_The agent proposes; the person decides. A gate PASS means no defect was found._

## 1. Open questions (all states; those with gate V1 block approval)
- **No question is open.**
- **Q-03-01** [decision, G-HW, gate V1] — state **closed-forced** · **FORCED CLOSURE (highlighted)**: closed by your directive "da respuesta a la pregunta segun tu criterio y cierra la pregunta". Value chosen: **O1, the 27 W supply sits outside the enclosure at a dry mains outlet, its 1.2 m DC cable enters through a gland.** Criterion step: `mvp-criteria.md` step 1 (O2 has no read product that shows REQ-63/REQ-72 and 5 V / 5 A on USB-C; O3 stops the stage without need), then 3 (O1 adds no part) and 4 (catalogue product). Consequence: the Ctx 02 integration note of CMP-04 ("houses the power supply") is not met; the node must stay within 1.2 m of a dry mains outlet. `propuesto`, `forced: true`.
- Question run 2 of 2 for V1: no new gap (candidates C-14 and C-15 discarded as derivable). Independent pass: `inline`. Presentation R2 raises no question; R3 and R4 cannot.

## 2. Hardware by component
**What changed since R1 (your AJUSTAR "second search round"):** antenna second option read (R&S HK033) and now recommended; catalogue cable assembly named; USB cable selected with a dominance statement; supply input frequency cited (50-60 Hz); enclosure second option read (Hammond PCJ). Still one option, no dominance: **supply, cooler, storage card** (their second datasheets timed out or were the wrong form factor).

Criteria file: `stages/ctx03/substages/03.2-criteria.md` sha256 `30364e4fda5a6d84b56a15ee55375fcfb9caea062172c1d967ca223e0baf8f15` (unchanged; eliminatory first, then ordinal with three levels, no weights).

| Component | Chosen (propuesto) | Other option / dominance | Eliminatory of the chosen option (pass / fail / unverified) | Ordinal levels of the chosen option |
|---|---|---|---|---|
| antenna and cable | Rohde & Schwarz HK033 vertical coaxial dipole 80 MHz to 2 GHz, N-female, with cable assembly HW-04 (SRC-03-09, SRC-03-10) | option A: Sirio SD 1300 N discone, N-female, with cable assembly HW-04 | 5 / 0 / 2 | A-O1=3, A-O2=1, A-O3=1 |
| power supply | Raspberry Pi 27W USB-C Power Supply, US plug (SRC-03-02) | none: single option | 2 / 1 / 2 | B-O1=1, B-O2=3, B-O3=1 |
| enclosure | Fibox ARCA-304021, 300 x 400 x 210 mm, IP66, polycarbonate (SRC-03-05) | option B: Hammond PCJ series (PCJ12106 as sized example), IP66, polycarbonate, user-drilled entries | 3 / 0 / 3 | C-O1=1, C-O2=2, C-O3=3 |
| cooling | Raspberry Pi Active Cooler (SRC-03-06) | none: single option | 1 / 0 / 2 | D-O1=1, D-O2=2 |
| storage medium | Kingston Industrial microSD SDCIT2/64GBSP (SRC-03-07) | none: single option | 3 / 0 / 1 | E-O1=2, E-O2=2, E-O3=3 |
| USB cable (USB) | single option with dominance | dominance statement (see 03.2.md) | 4 / 0 / 0 | F-O1=1 |

Cell-by-cell matrices with both values in one unit and the datasheet quotation: `stages/ctx03/substages/03.2.md` section 2. The eliminatory cells of the chosen options that are not `pass`:

- DEC-03-01 A-E4 **unverified**: 'especially for use on board ships', wind speed 240 km/h, lightning protection; no IP rating — outdoor construction is evident but no ingress rating is stated
- DEC-03-01 A-E7 **unverified**: same assembly as option A: band maximum 1.8 dB for 0 to 3000 MHz; cable alone at 100 MHz at most 0.43 dB (derived) — loss at FM alone is not stated
- DEC-03-02 B-E3 **unverified**: no operating temperature stated — not stated
- DEC-03-02 B-E4 **fail**: plug-in wall adapter with 1.2 m DC cable; no enclosure or IP rating stated — cannot be housed in a sealed enclosure and still be plugged into the mains; see Q-03-01
- DEC-03-02 B-E5 **unverified**: approvals referred to another site — list not in the datasheet
- DEC-03-03 C-E2 **unverified**: external 300 x 400 x 210 mm; mounting plate supplied; internal size and component sizes (HackRF, cooler) not in snapshots — clearance cannot be computed
- DEC-03-03 C-E3 **unverified**: no entries stated — datasheet is silent about knockouts and glands
- DEC-03-03 C-E6 **unverified**: board 0 to 70 degC less 10 degC margin = 60 degC internal at 40 degC ambient; dissipation and box thermal data not cited — see RB-06
- DEC-03-04 D-E2 **unverified**: operating temperature not stated — not stated
- DEC-03-04 D-E3 **unverified**: 5 V from the fan header: stated; fan lifetime: not stated — lifetime missing
- DEC-03-05 E-E1 **unverified**: UHS-I stated; the word SDR104 is not in the datasheet — board supports SDR104; card mode not stated literally

- Agent recommendation (propuesto): antenna B (HK033), cable assembly HW-04, supply as proposed with Q-03-01 O1, enclosure A (ARCA), cooler, card, USB cable as shown.
- Fixed by Ctx 02: HackRF One (HW-01) and Raspberry Pi 5 8 GB (HW-02). The board brief of November 2026 states "Operating temperature 0°C to 70°C" (SRC-03-01; ambient or board not stated) and "if used inside a case, the case should not be covered".
- Costs: only the HackRF (349.95 USD, undated listing) and the Pi 5 8 GB (175 USD list, SRC-03-01) have a cited price; the other parts have none (OP-05).

## 3. Integration and provisional budgets
- Compatibility between neighbours (full table in `03.2.md`): antenna-cable, cable-SDR, supply-board, cooler-board, USB cable-SDR/board compatible by connector and impedance; card-board compatible by form (SDR104 word absent from the card datasheet); enclosure contents unverified; supply-enclosure: closed by Q-03-01 (supply outside).
- Provisional resource budget (planning margins `propuesto`: compute 30 %, memory 20 %, storage 20 %, interface throughput 25 %, time 30 %, thermal 10 degC below the cited limit; you can change them):

| RB | Resource | Demand | Capacity | Margin | Verdict |
|---|---|---|---|---|---|
| RB-01 | io-throughput | 40 MB/s | not cited MB/s | n/a | unverified |
| RB-02 | time | 2.2 s | 7.0 s | 68.6 % | fits |
| RB-03 | compute | 2.4 Gflop/s | not cited Gflop/s | n/a | unverified |
| RB-04 | memory | 1480 MB | 8000 MB | 81.5 % | fits |
| RB-05 | storage | 36.4 GB | 64 GB | 43.1 % | fits |
| RB-06 | thermal | 25.5 W | not cited W/K | n/a | unverified |
| RB-07 | power | not cited W | 25.5 W | n/a | unverified |
| RB-08 | rf-level | not cited dBm | -5 dBm | n/a | unverified |

  Five rows stay `unverified` (USB sustained throughput, CPU throughput, thermal, supply draw of the SDR, field level at the SDR port); each has a hardware-qualification test named, to be written at 03.4. None `exceeds`.
- Ctx 02 open points: closed — OP-01. Open — OP-02 to OP-12 (OP-12 narrowed: the USB cable and the cable assembly are now selected; still missing: enclosure entries, antenna mast and adapter, assembly loss at FM alone). Each is assigned to a SPEC.

## 4. What will be specified (input analysis)
- Register unchanged since R1: 24 specifications — hardware 5, algorithm 4, procedure 3, interface 7, nfr 4, test 1; order SPEC-01 SPEC-03 SPEC-02 SPEC-07 SPEC-06 SPEC-04 SPEC-08 SPEC-05 SPEC-09 SPEC-10 SPEC-12 SPEC-11 SPEC-13 SPEC-14 SPEC-16 SPEC-15 SPEC-17 SPEC-20 SPEC-19 SPEC-18 SPEC-22 SPEC-21 SPEC-23 SPEC-24 (`substages/03.1.md`).
- Dispositions: 148 `specify`, 13 `hardware`, 2 `already-closed`, 0 `not-applicable`. DFR-01, DFR-02, DFR-03 travel intact.

## 5. What the agent decided
- Proposed (not declared): HW-03 to HW-09, DEC-03-01 to DEC-03-06, planning margins, cable length 3 m, the 20 degC internal-rise allowance, the 64 GB card, every demand term of RB-02 to RB-05.
- Derived figures: 0.43 dB cable loss (HW-04, cable only), 1920 TBW (HW-08).
- Forced closures: **Q-03-01 (O1)**. Beyond-MVP: weather-rated mast kit, surge protection, passive heatsink, second microSD vendor.

## 6. Gate result (V1)
| ID | Verdict | Evidence |
|---|---|---|
| G03-1 | PASS | Ctx 02 baseline c01bcc54…, Ctx 01 baseline f9a753c6…, Ctx 00 63f807ee… equal the recorded hashes; statuses `approved` and `frozen`; Ctx 00 has 0 open questions (`sha256sum -c` cannot run: no `.sha256` files upstream; equivalent comparison). |
| G03-2 | PASS | criteria hash 30364e4f… equals `state.json`; criteria file older than `03.2.md`. |
| G03-3 | **FAIL** | DEC-03-02 (supply), DEC-03-04 (cooler) and DEC-03-05 (storage card) keep one option and no dominance statement. Chosen options: 18 of 29 eliminatory cells pass, 1 `fail` (B-E4 of the supply, closed by you in Q-03-01), 10 `unverified`. |
| G03-4 | PASS | no question open with gate V1 (Q-03-01 closed-forced). |
| G03-5 | PASS | 0 items without disposition; 0 `specify` items outside every SPEC; 17 of 17 `TBD-Ctx03` components and 12 of 12 open points in a `closes`. |
| G03-7 | PASS (provisional) | no row `exceeds`; RB-02 2 x (0.1 + 1.0) = 2.2 s vs 7.0 s; RB-04 440 + 40 + 1000 = 1480 MB vs 8000 MB; RB-05 26.4 + 10 = 36.4 GB vs 64 GB; 5 `unverified` rows each with a qualification test. |
| G03-9 | PASS (partial) | no code in the package; figures cited or derived with their operation; Ctx 00, 01 and 02 files unchanged (G03-1 hashes); locked hash NOT_EVALUABLE at V1. The forced Q-03-01 choice departs from the Ctx 02 integration note of CMP-04 and is shown above. |
| G03-10 | PASS | `order` equals the `tsort` of `depends_on`, no cycle. |

Independent recheck of G03-3, G03-7 and G03-9: `inline` (shared context, weaker).
Warnings (never blocking): 5 `unverified` budget rows; planning margins and demand terms `propuesto`; ordinal cells with missing datasheet values; the Pi 5 temperature statement does not say ambient or board; the brief says the case should not be covered; the assembly loss at FM alone is not stated (A-E7 unverified); Ctx 02 warnings W1 to W10 still apply (W2 partly cleared by SRC-03-01).

## 7. Pending decision
Computed verdict: **FAIL on G03-3**. `APROBAR` is not accepted while G03-3 is FAIL. Options:
- **AJUSTAR** (feedback 2 of 3): a further search aimed at the three single options (supply, cooler, storage). Presentation R3 raises no new question.
- **DETENER**: closes the stage with no baseline.
Fill `stages/ctx03/validations/V1/R2/feedback.md`. Presentation R2 accepts: answers, themes and a decision.
