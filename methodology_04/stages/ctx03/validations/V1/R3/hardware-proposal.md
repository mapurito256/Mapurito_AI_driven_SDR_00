# V1 — Hardware references — presentation R3
_The agent proposes; the person decides. A gate PASS means no defect was found._

## 1. Open questions (all states; those with gate V1 block approval)
- **No question is open.**
- **Q-03-01** [decision, G-HW, gate V1] — state **closed-forced** · **FORCED CLOSURE (highlighted)**: closed by your directive "da respuesta a la pregunta segun tu criterio y cierra la pregunta". Value chosen: **O1, the supply sits outside the enclosure at a dry mains outlet, its DC cable enters through a gland.** Criterion step: `mvp-criteria.md` step 1 (O2 has no read product that shows REQ-63/REQ-72 and 5 V / 5 A on USB-C; O3 stops the stage without need), then 3 and 4. Consequence: the Ctx 02 integration note of CMP-04 ("houses the power supply") is not met. With the supply of this presentation the DC cable is 5 ft (1.52 m) and a separate AC cord set is needed. `propuesto`, `forced: true`.
- Presentation R3 raises no new question (round table). Independent pass of the question runs: `inline`.

## 2. Hardware by component
**What changed since R2 (your "sigue el camino 1"):** a second option was read for each of the three single-option decisions. Supply: Inventus XWA0650PDA-USB-C (recommended now). Cooler: a passive heatsink (the fan cooler stays recommended). Storage: Swissbit S-50u microSD (the Kingston card stays recommended). Every hardware decision now has two options or a dominance statement.

Criteria file: `stages/ctx03/substages/03.2-criteria.md` sha256 `30364e4fda5a6d84b56a15ee55375fcfb9caea062172c1d967ca223e0baf8f15` (unchanged; eliminatory first, then ordinal with three levels, no weights).

| Component | Chosen (propuesto) | Other option / dominance | Eliminatory of the chosen option (pass / fail / unverified) | Ordinal levels of the chosen option |
|---|---|---|---|---|
| antenna and cable | Rohde & Schwarz HK033 vertical coaxial dipole 80 MHz to 2 GHz, N-female, with cable assembly HW-04 (SRC-03-09, SRC-03-10) | option A: Sirio SD 1300 N discone, N-female, with cable assembly HW-04 | 5 / 0 / 2 | A-O1=3, A-O2=1, A-O3=1 |
| power supply | Inventus ELPAC XWA0650PDA-USB-C (5A version), 65 W desktop supply, IEC C6 inlet, 5 ft DC cable (SRC-03-15) | option A: Raspberry Pi 27W USB-C Power Supply, US plug (type A), 1.2 m DC cable | 4 / 1 / 0 | B-O1=3, B-O2=2, B-O3=2 |
| enclosure | Fibox ARCA-304021, 300 x 400 x 210 mm, IP66, polycarbonate (SRC-03-05) | option B: Hammond PCJ series (PCJ12106 as sized example), IP66, polycarbonate, user-drilled entries | 3 / 0 / 3 | C-O1=1, C-O2=2, C-O3=3 |
| cooling | Raspberry Pi Active Cooler (heatsink with temperature-controlled fan) (SRC-03-06) | option B: Waveshare Pi5-Active-Cooler-C: passive aluminium heatsink with thermal pads and spring-loaded push pins (no fan listed) | 1 / 0 / 2 | D-O1=1, D-O2=2 |
| storage medium | Kingston Industrial microSD SDCIT2/64GBSP (SRC-03-07) | option B: Swissbit S-50u industrial microSD, 64 GB industrial grade (part number string SFSD064GN1AM1TB-I-CE-211-STD seen in a listing title) | 3 / 0 / 1 | E-O1=2, E-O2=2, E-O3=3 |
| USB cable (USB) | single option with dominance | dominance statement (see 03.2.md) | 4 / 0 / 0 | F-O1=1 |

Cell-by-cell matrices with both values in one unit and the datasheet quotation: `stages/ctx03/substages/03.2.md` section 2. The eliminatory cells of the chosen options that are not `pass`:

- DEC-03-01 A-E4 **unverified**: 'especially for use on board ships', wind speed 240 km/h, lightning protection; no IP rating — outdoor construction is evident but no ingress rating is stated
- DEC-03-01 A-E7 **unverified**: same assembly as option A: band maximum 1.8 dB for 0 to 3000 MHz; cable alone at 100 MHz at most 0.43 dB (derived) — loss at FM alone is not stated
- DEC-03-02 B-E4 **fail**: desktop adapter, IP22, not enclosed and not IP65 — same placement result as option A: supply outside the enclosure, accepted by the person in Q-03-01
- DEC-03-03 C-E2 **unverified**: external 300 x 400 x 210 mm; mounting plate supplied; internal size and component sizes (HackRF, cooler) not in snapshots — clearance cannot be computed
- DEC-03-03 C-E3 **unverified**: no entries stated — datasheet is silent about knockouts and glands
- DEC-03-03 C-E6 **unverified**: board 0 to 70 degC less 10 degC margin = 60 degC internal at 40 degC ambient; dissipation and box thermal data not cited — see RB-06
- DEC-03-04 D-E2 **unverified**: operating temperature not stated — not stated
- DEC-03-04 D-E3 **unverified**: 5 V from the fan header: stated; fan lifetime: not stated — lifetime missing
- DEC-03-05 E-E1 **unverified**: UHS-I stated; the word SDR104 is not in the datasheet — board supports SDR104; card mode not stated literally

- Agent recommendation (propuesto): antenna B (R&S HK033) with cable assembly HW-04; supply B (Inventus) outside the enclosure; enclosure A (ARCA); cooler A (Raspberry Pi Active Cooler); card A (Kingston 64 GB); USB cable HW-09.
- Fixed by Ctx 02: HackRF One (HW-01) and Raspberry Pi 5 8 GB (HW-02). The board brief of November 2026 states "Operating temperature 0°C to 70°C" (SRC-03-01; ambient or board not stated) and "if used inside a case, the case should not be covered".
- Costs: only the HackRF (349.95 USD, undated listing) and the Pi 5 8 GB (175 USD list, SRC-03-01) have a cited price; the other parts have none (OP-05).

## 3. Integration and provisional budgets
- Compatibility between neighbours (full table in `03.2.md`): connectors and impedance compatible along the RF chain; USB cable, supply, cooler and card compatible by form and rating; the supply regulation is plus or minus 5 % including its cable; enclosure contents unverified; supply-enclosure closed by Q-03-01.
- Provisional resource budget (planning margins `propuesto`: compute 30 %, memory 20 %, storage 20 %, interface throughput 25 %, time 30 %, thermal 10 degC below the cited limit; you can change them):

| RB | Resource | Demand | Capacity | Margin | Verdict |
|---|---|---|---|---|---|
| RB-01 | io-throughput | 40 MB/s | not cited MB/s | n/a | unverified |
| RB-02 | time | 2.2 s | 7.0 s | 68.6 % | fits |
| RB-03 | compute | 2.4 Gflop/s | not cited Gflop/s | n/a | unverified |
| RB-04 | memory | 1480 MB | 8000 MB | 81.5 % | fits |
| RB-05 | storage | 36.4 GB | 64 GB | 43.1 % | fits |
| RB-06 | thermal | 25.0 W | not cited W/K | n/a | unverified |
| RB-07 | power | not cited W | 25.0 W | n/a | unverified |
| RB-08 | rf-level | not cited dBm | -5 dBm | n/a | unverified |

  Five rows are `unverified` (USB sustained throughput, CPU throughput, thermal, supply draw of the SDR, field level at the SDR port); each has a hardware-qualification test named, to be written at 03.4. None `exceeds`.
- Ctx 02 open points: closed — OP-01. Open — OP-02 to OP-12, each assigned to a SPEC (OP-12: enclosure entries, antenna mast and adapter, assembly loss at FM alone, AC cord plug type).

## 4. What will be specified (input analysis)
- Register unchanged: 24 specifications — hardware 5, algorithm 4, procedure 3, interface 7, nfr 4, test 1; order SPEC-01 SPEC-03 SPEC-02 SPEC-07 SPEC-06 SPEC-04 SPEC-08 SPEC-05 SPEC-09 SPEC-10 SPEC-12 SPEC-11 SPEC-13 SPEC-14 SPEC-16 SPEC-15 SPEC-17 SPEC-20 SPEC-19 SPEC-18 SPEC-22 SPEC-21 SPEC-23 SPEC-24 (`substages/03.1.md`).
- Dispositions: 148 `specify`, 13 `hardware`, 2 `already-closed`, 0 `not-applicable`. DFR-01, DFR-02, DFR-03 travel intact.

## 5. What the agent decided
- Proposed (not declared): HW-03 to HW-09, DEC-03-01 to DEC-03-06, planning margins, cable length 3 m, the 20 degC internal-rise allowance, the 64 GB card, every demand term of RB-02 to RB-05.
- Derived figures: 0.43 dB cable loss (HW-04, cable only), 1920 TBW (HW-08), 5.9 W supply loss (HW-05).
- Forced closures: **Q-03-01 (O1)**. Beyond-MVP: weather-rated mast kit, surge protection, a second microSD vendor.

## 6. Gate result (V1)
| ID | Verdict | Evidence |
|---|---|---|
| G03-1 | PASS | Ctx 02 baseline c01bcc54…, Ctx 01 baseline f9a753c6…, Ctx 00 63f807ee… equal the recorded hashes; statuses `approved` and `frozen`; Ctx 00 has 0 open questions (`sha256sum -c` cannot run: no `.sha256` files upstream; equivalent comparison). |
| G03-2 | PASS | criteria hash 30364e4f… equals `state.json`; criteria file older than `03.2.md`. |
| G03-3 | PASS | no hardware decision with fewer than two options and no dominance, none with more than two; chosen options: 20 of 29 eliminatory cells pass, 1 `fail` (supply B-E4, closed by you in Q-03-01), 8 `unverified`; every reference serves a CMP; nothing is manufactured. |
| G03-4 | PASS | no question open with gate V1. |
| G03-5 | PASS | 0 items without disposition; 0 `specify` items outside every SPEC; 17 of 17 `TBD-Ctx03` components and 12 of 12 open points in a `closes`. |
| G03-7 | PASS (provisional) | no row `exceeds`; RB-02 2 x (0.1 + 1.0) = 2.2 s vs 7.0 s; RB-04 440 + 40 + 1000 = 1480 MB vs 8000 MB; RB-05 26.4 + 10 = 36.4 GB vs 64 GB; 5 `unverified` rows each with a qualification test. |
| G03-9 | PASS (partial) | no code in the package; figures cited or derived with their operation; Ctx 00, 01 and 02 files unchanged (G03-1 hashes); locked hash NOT_EVALUABLE at V1. The forced Q-03-01 choice departs from the Ctx 02 integration note of CMP-04 and is shown above. |
| G03-10 | PASS | `order` equals the `tsort` of `depends_on`, no cycle. |

Independent recheck of G03-3, G03-7 and G03-9: `inline` (shared context, weaker).
Warnings (never blocking): 8 chosen eliminatory cells `unverified` (antenna IP rating and assembly loss at FM, enclosure internal size, entries and thermal, cooler temperature, card SDR104); the enclosure entries (C-E3) may need drilling by the installer, which the hardware rule treats as an adaptation; the supply has no temperature margin (0 to 40 degC against 40 degC ambient) and its regulation is plus or minus 5 %; 5 `unverified` budget rows; planning margins and demand terms `propuesto`; ordinal cells with missing datasheet values; the Pi 5 temperature statement does not say ambient or board; Ctx 02 warnings W1 to W10 still apply (W2 partly cleared by SRC-03-01).

## 7. Pending decision
Computed verdict: **all eight V1 gates PASS**. `APROBAR` is accepted. Approving locks HW-01 to HW-09 and the hardware decisions (`locked_v1`), stores the lock hash, sets phase B and starts 03.3 (the module loop, 24 specifications in `order`). A third AJUSTAR is possible (feedback 3 of 3) but R4 would accept only APROBAR or DETENER.
Fill `stages/ctx03/validations/V1/R3/feedback.md`. Presentation R3 accepts: answers, themes and a decision (no new question).
