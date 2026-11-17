# V1 — Hardware references — presentation R1
_The agent proposes; the person decides. A gate PASS means no defect was found._

## 1. Open questions (all states; those with gate V1 block approval)
- **Q-03-01** [decision, G-HW, gate V1] **BLOCKING** — Where does the mains power supply (CMP-03) sit relative to the sealed enclosure (CMP-04)? The only supply read that gives 5.1 V / 5 A on USB-C with Power Delivery is a plug-in wall adapter (SRC-03-02): it cannot be housed in a sealed IP65/IP66 box and still be plugged into the mains. The Ctx 02 integration note of CMP-04 says it houses the power supply.
  - Impact: Changes HW-05 and HW-06 (cable entry, thermal load inside the box, DC cable length 1.2 m from the outlet), the thermal row RB-06 and possibly SPEC-05.
  - State: open — provisional used while open: O1 (SPEC ids: SPEC-04, SPEC-05, SPEC-22)
  - Option O1: Supply outside the enclosure at a dry mains outlet; its 1.2 m DC cable enters the enclosure through a gland (the 5.1 V / 5 A supply stays a catalogue product) — effect: 0 extra parts; node must stay within 1.2 m of a dry outlet; heat of the supply is outside the box (up to 27 W x (1 - efficiency), efficiency not cited), which lowers RB-06; the Ctx 02 integration note of CMP-04 is not met
  - Option O2: Supply inside the enclosure: you name or accept a catalogue enclosed mains supply with USB-C PD at 5 V / 5 A (none was read in 03.2) — effect: 1 extra part; price not known; mains cord enters the box; adds up to 27 W x (1 - efficiency) of heat inside the box (RB-06)
  - Option O3: Keep the Ctx 02 note as a requirement and return to Ctx 02 (escalate R2) to change the supply or the enclosure integration — effect: 0 parts now; Ctx 03 stops; Ctx 02 is reopened
- No forced closure, no `by-limit` need.
- Question run 1 of 2 for V1 (input pass: no gap; design pass: Q-03-01). Independent pass: `inline`.

## 2. Hardware by component (one option each, no dominance statement: see the note)
**Note on the search.** Several datasheets could not be read (HTTP 403, timeout, PDF without text). Every component below has a single option and each has cells marked `unverified`; none claims dominance. If you want a second option per component, answer AJUSTAR with the theme "second search round".

Criteria file: `stages/ctx03/substages/03.2-criteria.md` sha256 `30364e4fda5a6d84b56a15ee55375fcfb9caea062172c1d967ca223e0baf8f15` (eliminatory first, then ordinal with three levels, no weights).

| Component | Reference (snapshot) | Eliminatory cells (pass / fail / unverified) | Ordinal levels |
|---|---|---|---|
| antenna and cable | Sirio SD 1300 N discone with 3 m LMR-195 N-male to SMA-male cable (SRC-03-03, SRC-03-04) | 4 / 0 / 3 | A-O1=1, A-O2=2, A-O3=1 |
| power supply | Raspberry Pi 27W USB-C Power Supply, US plug (SRC-03-02) | 1 / 1 / 3 | B-O1=1, B-O2=3, B-O3=1 |
| enclosure | Fibox ARCA-304021, 300 x 400 x 210 mm, IP66, polycarbonate (SRC-03-05) | 3 / 0 / 3 | C-O1=1, C-O2=2, C-O3=3 |
| cooling | Raspberry Pi Active Cooler (SRC-03-06) | 1 / 0 / 2 | D-O1=1, D-O2=2 |
| storage medium | Kingston Industrial microSD SDCIT2/64GBSP (SRC-03-07) | 3 / 0 / 1 | E-O1=2, E-O2=2, E-O3=3 |

Cell-by-cell eliminatory matrix with both values in one unit and the datasheet quotation: `stages/ctx03/substages/03.2.md` section 2. The cells that are not `pass`:

- DEC-03-01 A-E2 **unverified**: antenna 50 ohm, N female; SDR SMA female 50 ohm; cable cited is 50 ohm — impedance matches; no N-male to SMA-male assembly datasheet read
- DEC-03-01 A-E4 **unverified**: no outdoor, IP or weather statement; materials aluminium, chromed brass, stainless steel, nylon; wind load stated — construction suggests outdoor use but the datasheet does not state it
- DEC-03-01 A-E5 **unverified**: operating temperature not stated; cable maximum 85 degC — no upper limit for the antenna
- DEC-03-02 B-E1 **unverified**: input 100 to 240 V AC contains 120 V; input frequency not stated — 60 Hz (REQ-72) is not in the datasheet
- DEC-03-02 B-E3 **unverified**: no operating temperature stated — not stated
- DEC-03-02 B-E4 **fail**: plug-in wall adapter with 1.2 m DC cable; no enclosure or IP rating stated — cannot be housed in a sealed enclosure and still be plugged into the mains; see Q-03-01
- DEC-03-02 B-E5 **unverified**: approvals referred to another site — list not in the datasheet
- DEC-03-03 C-E2 **unverified**: external 300 x 400 x 210 mm; mounting plate supplied; internal size and component sizes (HackRF, cooler) not in snapshots — clearance cannot be computed
- DEC-03-03 C-E3 **unverified**: no entries stated — datasheet is silent about knockouts and glands
- DEC-03-03 C-E6 **unverified**: board 0 to 70 degC less 10 degC margin = 60 degC internal at 40 degC ambient; dissipation and box thermal data not cited — see RB-06
- DEC-03-04 D-E2 **unverified**: operating temperature not stated — not stated
- DEC-03-04 D-E3 **unverified**: 5 V from the fan header: stated; fan lifetime: not stated — lifetime missing
- DEC-03-05 E-E1 **unverified**: UHS-I stated; the word SDR104 is not in the datasheet — board supports SDR104; card mode not stated literally

- Agent recommendation (propuesto): the five single options as shown, and for Q-03-01 option O1.
- Fixed by Ctx 02: HackRF One (HW-01) and Raspberry Pi 5 8 GB (HW-02), copied with their characteristics. **New fact:** the board brief of November 2026 states "Operating temperature 0°C to 70°C" (SRC-03-01) — it does not say ambient or board. The same brief says "if used inside a case, the case should not be covered" (relevant to the sealed enclosure).
- Costs read: HackRF 349.95 USD (undated retail listing), Pi 5 8 GB list price 175 USD (SRC-03-01, the Ctx 02 snapshot had 80 USD). The other parts have no cited price (OP-05); against the 3200 USD ceiling 524.95 USD are cited.

## 3. Integration and provisional budgets
- Compatibility between neighbours (full table in `03.2.md`): antenna-cable and cable-SDR compatible by connector and 50 ohm (assembly part number not read); supply-board compatible; cooler-board compatible; card-board compatible by form (SDR104 word absent from the card datasheet); SDR-board USB cable **not selected**; supply-enclosure **fail** (Q-03-01).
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

  Five rows are `unverified` because the hardware capacity is not in a datasheet (USB link rate, CPU throughput, thermal resistance, supply draw of the SDR, field level); each has a hardware-qualification test named, to be written at 03.4. None `exceeds`. RB-05 uses the 64 GB card (32 GB would exceed for a 30-day run).
- Ctx 02 open points: closed here — OP-01 (board temperature stated, with the ambient-or-board caveat). Still open: OP-02 compute load, OP-03 USB link rate, OP-04 sealed-enclosure heating, OP-05 prices, OP-06 sensitivity without an LNA, OP-07 crystal drift, OP-08 IP meaning, OP-09 adjacent-channel overlap, OP-10 no-login exposure, OP-11 volatile history, OP-12 parts without a read datasheet. Each is assigned to a SPEC in the register.

## 4. What will be specified (input analysis)
- Register: 24 specifications — hardware 5, algorithm 4, procedure 3, interface 7, nfr 4, test 1; order: SPEC-01 SPEC-03 SPEC-02 SPEC-07 SPEC-06 SPEC-04 SPEC-08 SPEC-05 SPEC-09 SPEC-10 SPEC-12 SPEC-11 SPEC-13 SPEC-14 SPEC-16 SPEC-15 SPEC-17 SPEC-20 SPEC-19 SPEC-18 SPEC-22 SPEC-21 SPEC-23 SPEC-24. Table with titles, closed ids and dependencies: `substages/03.1.md`.
- Dispositions: 148 `specify`, 13 `hardware`, 2 `already-closed` (REQ-71 no GPS; DFR-05 IP rating fixed by Ctx 02, IP65, met by the IP66 enclosure), 0 `not-applicable`. DFR-01, DFR-02 and DFR-03 travel intact to implementation (their configuration field and window check are specified). Class learned-model-need is inactive. (Register edit at 03.2: open-point ids were added to the `closes` of their SPEC.)

## 5. What the agent decided
- Proposed (not declared): HW-03 to HW-08, DEC-03-01 to DEC-03-05, all planning margins, the cable length 3 m, the 20 degC internal rise allowance, the 64 GB card, every demand term of RB-02 to RB-05 (listed in each row).
- Derived figures: 0.43 dB cable loss (HW-04), 1920 TBW (HW-08).
- Forced closures: none. Beyond-MVP: second options per component (not required), weather-rated mast kit, surge protection (already in Ctx 02 list).

## 6. Gate result (V1)
| ID | Verdict | Evidence |
|---|---|---|
| G03-1 | PASS | Ctx 02 baseline c01bcc54…, Ctx 01 baseline f9a753c6…, Ctx 00 63f807ee… equal the hashes recorded in CONTEXT-ctx02.md and in the Ctx 02 baseline inputs; statuses `approved` and `frozen`; Ctx 00 has 0 open questions. (`sha256sum -c` cannot run: no `.sha256` files upstream; equivalent comparison used.) |
| G03-2 | PASS | criteria hash 30364e4f… equals `state.json`; criteria file is older than `03.2.md`. |
| G03-3 | **FAIL** | DEC-03-01 to DEC-03-05 have one option and no dominance statement; B-E4 is `fail` for HW-05; 12 of 25 eliminatory cells are `unverified`; the SDR-board USB cable is not selected. |
| G03-4 | **FAIL** | Q-03-01 is open with gate V1. |
| G03-5 | PASS | 0 items without disposition; 0 `specify` items outside every SPEC; 17 of 17 `TBD-Ctx03` components and 12 of 12 open points are in a `closes`. |
| G03-7 | PASS (provisional) | no row `exceeds`; RB-02 2 x (0.1 + 1.0) = 2.2 s vs 7.0 s; RB-04 440 + 40 + 1000 = 1480 MB vs 8000 MB; RB-05 26.4 + 10 = 36.4 GB vs 64 GB; 5 `unverified` rows each with a qualification test. |
| G03-9 | PASS (partial) | no code block in the package; figures cited or derived with their operation; Ctx 00, 01 and 02 files unchanged (hashes in G03-1); locked hash NOT_EVALUABLE at V1 (nothing locked yet). |
| G03-10 | PASS | `order` equals the `tsort` of `depends_on`, no cycle. |

Independent recheck of G03-3, G03-7 and G03-9: `inline` (shared context, weaker).
Warnings (never blocking): 5 `unverified` budget rows; planning margins and demand terms are `propuesto`; ordinal cells rely on missing datasheet values (A-O1, B-O3, D-O1); single options everywhere; the Raspberry Pi 5 temperature statement does not say ambient or board; the brief says the case should not be covered; Ctx 02 warnings W1 to W10 still apply (W2 partly cleared by SRC-03-01).

## 7. Pending decision
Computed verdict: **FAIL on G03-3 and G03-4**. `APROBAR` is not accepted until Q-03-01 is answered and G03-3 passes; use AJUSTAR to answer Q-03-01, ask for a second search round, or change margins. Fill `stages/ctx03/validations/V1/R1/feedback.md`: APROBAR, AJUSTAR or DETENER.
Presentation R1 accepts: answers, themes and a decision (3 adjustment feedbacks and 2 question runs in V1; this is run 1 of 2).
