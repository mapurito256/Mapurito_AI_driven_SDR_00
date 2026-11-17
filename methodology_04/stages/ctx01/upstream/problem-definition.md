# Problem Definition — Continuous Calibrated Monitoring of FM Broadcast for ANE (Colombia)

**Stage:** Ctx 00 (define the problem) · **Input:** `inputs/input_latex.md` (597 numbered statements in `output/intake.md`) · **Status:** feedback rounds 1 to 3 incorporated, **approved** — no open question remains (sections 8 and 10).

**How to read the marks.** `[D]` declared (quoted from the material) · `[R]` derived (computed from cited material, nothing chosen) · `[P]` proposed (chosen by the agent because nothing determined it; needs the person's explicit approval). Every `[P]` needs the person's explicit approval and is listed in section 9 or marked in place.

**Scope of this document.** The input is a consolidated design document: besides the problem it carries requirement targets, architecture, design, verification procedures and a milestone plan. Those parts belong to later stages and are discarded here as `out of stage` (section 1); they are not lost — the original input still holds them. This document carries only the agreed problem, objectives and success measures (no thresholds), stakeholders and environment, boundary and scope, sources and obligations, registered solution suggestions, open questions and assumptions.

## 1. Input material

Every statement `STM-001` to `STM-597` of `output/intake.md` appears below exactly once: classified under one category, or discarded with one reason. Unnumbered lines of `output/intake.md` (source headings, formula placeholders, one figure placeholder and table header rows) are context, not statements. One table header row carries content, `| RSL-1 Issuing body | Agencia Nacional del Espectro (ANE), Colombia |`; it only restates the issuer named in STM-022 and STM-026.

**Totals.** Statements N = 597. Classified: 163. Discarded: 434.

| Category / reason | Count |
|---|---|
| normative sources | 95 |
| document governance | 29 |
| scope | 21 |
| expected results | 7 |
| environment | 5 |
| objectives | 4 |
| constraints | 1 |
| stakeholders | 1 |
| discard: out of stage | 352 |
| discard: noise | 41 |
| discard: solution | 38 |
| discard: duplicate | 3 |

Statements that mix a purpose with a named technology (STM-002) are classified under the purpose; the technology term is registered in section 7. Statements that only describe a named technology are discarded as `solution` and registered in section 7.

### Classified statements

- STM-002 · objectives — Abstract. The document defines the end-to-end design of a low-cost, continuously operat...
- STM-003 · expected results — Its current required measurement outputs are per-channel calibrated received power and...
- STM-004 · scope — Carrier-frequency error, field strength, occupied bandwidth, adjacent-channel/out-ofban...
- STM-006 · constraints — Project development follows the controlled engineering lifecycle defined in zz\_Workflo...
- STM-008 · objectives — The design emphasizes fixedgain calibrated sensing, quantitative detection and accuracy...
- STM-009 · document governance — This document is a consolidated engineering source document for the SDR prototype project.
- STM-010 · document governance — It contains project-definition context, requirement material, architecture and design d...
- STM-011 · document governance — It does not by itself replace or approve the controlled lifecycle artifacts.
- STM-012 · document governance — Where applicable, the authoritative Project Definition Baseline, Requirements Baseline,...
- STM-013 · document governance — The numbered phases in this document describe the prototype implementation sequence and...
- STM-014 · document governance — Definition ownership. The acquisition capture plan, estimators, occupancy detector, cal...
- STM-015 · document governance — Where any other document of the set restates either of them differently, those owners p...
- STM-016 · document governance — These definitions are subject to approval in the corresponding lifecycle baselines.
- STM-017 · document governance — Each term below has one spelling and one definition site in the document set.
- STM-018 · document governance — An alias in brackets is the only other permitted spelling.
- STM-019 · document governance — A reference to a document of the set means the revision listed in the second table; a c...
- STM-020 · objectives — Design, build, and field-validate a continuously operating spectrum-sensing sensor that...
- STM-021 · objectives — The system must be low-cost, reproducible, and scalable from one sensor to a network of...
- STM-022 · stakeholders — The intended user is the Agencia Nacional del Espectro (ANE) of Colombia, with operatio...
- STM-023 · environment — The system is intended for continuous field deployment at FM broadcast monitoring sites...
- STM-024 · environment — The operational context includes an individual sensing node and subsequent extension to...
- STM-025 · environment — Monitoring is performed from received RF signals together with site-specific reference...
- STM-026 · normative sources — The regulatory baseline is the Colombian spectrum and FM sound-broadcasting framework a...
- STM-027 · normative sources — The authoritative regulatory sources are the Cuadro Nacional de Atribución de Bandas de...
- STM-028 · normative sources — Supporting technical sources include ITU-R BS.412, ITU-R SM.1268, and the official Hack...
- STM-029 · normative sources — IEC 62106 and IEEE 802.22 are supporting references only where their respective RDS or...
- STM-030 · normative sources — Every instrument used by the project is recorded in the Regulatory Source List below, w...
- STM-032 · document governance — \| Project Definition Baseline \| zz_Workflow \| Approved output of Ctx 00. The spelling '...
- STM-033 · document governance — \| Requirements Baseline Admitted output [required measurement output] \| zz_Workflow 00...
- STM-034 · document governance — \| Supporting observable \| 00 , Table 1.3 \| A quantity retained only to validate and int...
- STM-035 · document governance — \| Calibration correction C cal \| 00 , Phase 0 and Phase 2 \| The correction in dB, a fun...
- STM-036 · document governance — \| Duty cycle D c \| 00 , Table 1.3 \| Supporting statistic of the released states; O T an...
- STM-037 · document governance — \| Regulatory Source List \| 00 , Regulatory Source List \| The only list of regulatory so...
- STM-038 · document governance — \| Candidate measurand \| zX \| Any quantity described in the set that is not an admitted...
- STM-039 · document governance — \| Measurement validity state \| zV \| The state assigned to one admitted output of a reco...
- STM-040 · document governance — \| Admitted-Output Validity Matrix [AOVM, validity matrix] \| zV \| The controlled table (...
- STM-041 · document governance — \| Optional future assurance proposal \| zV , source-role statement \| The Compliance-Grad...
- STM-043 · document governance — \| 00_sdr_sensor_design \| 00 \| Owner of the definitions of the two admitted outputs \| A \|
- STM-044 · document governance — \| zV_AdmittedOutputValidity_ SpectrumSensingFM0 \| zV \| Owner of the validity framework...
- STM-045 · document governance — \| zX_CandidateFuture_ SpectrumSensingFM0 \| zX \| Supporting guidance, candidate procedur...
- STM-046 · document governance — \| zz_Workflow \| - \| Lifecycle, baselines, change control \| H6 D4 \|
- STM-047 · normative sources — Each authoritative regulatory source used by the project shall be recorded by issuing a...
- STM-048 · normative sources — The approved Ctx 00 Project Definition Baseline freezes the regulatory baseline using t...
- STM-049 · normative sources — A subsequent change to an authoritative regulatory source requires controlled reassessm...
- STM-050 · normative sources — The entries below are the Regulatory Source List required by the Ctx 00 Project Definit...
- STM-051 · normative sources — It names every instrument that sets a limit, tolerance, or measurement method for the a...
- STM-052 · normative sources — Other documents of the set point to this list and keep no list of their own.
- STM-053 · normative sources — IEC 62106, IEEE 802.22 and the HackRF One documentation are technical references: they...
- STM-054 · normative sources — The list is a draft until the editions in force on the approval date are recorded and a...
- STM-055 · normative sources — \| Identifier \| Anexo 2, Plan Técnico Nacional de Radiodifusión Sonora en Frecuencia Mod...
- STM-056 · normative sources — \| Edition or date applied \| The text in force on the approval date of the Ctx 00 Projec...
- STM-057 · normative sources — \| Clauses used \| 5.1.1 (frequency tolerance); 5.1.2 and 3.42 (maximum devia- tion); 5.1...
- STM-058 · normative sources — \| Measurand or requirement governed \| Carrier frequency and error, frequency deviation...
- STM-059 · normative sources — \| Read from pub- lished text \| Partly: numerals up to 6.5.5 of the text adopted by Reso...
- STM-061 · normative sources — \| Issuing body \| ANE, Colombia \|
- STM-062 · normative sources — \| Identifier \| Apéndice A (channel assignments) of the Anexo 2 of RSL-1, as modified \|
- STM-063 · normative sources — \| Edition or date applied \| In force on the approval date, to be recorded then. Resolu-...
- STM-064 · normative sources — \| Clauses used \| Per-channel assignment record (frequency, class, power, service area,...
- STM-065 · normative sources — \| Measurand or requirement governed \| Channel occupancy and emission presence: s c is c...
- STM-066 · normative sources — \| Read from pub- lished text \| No: the Apéndices were not on the pages read. \|
- STM-069 · normative sources — Edition or date applied As amended and in force on the approval date, to be recorded then.
- STM-071 · normative sources — Measurand or requirement Resolución No. 105 de 2020 (body), art. 1.5.1, as amended [1]
- STM-072 · normative sources — 1.5.1 (the national technical plans are part of the CNABF).
- STM-073 · normative sources — None: frames RSL-1, RSL-2 and RSL-8 and sets no limit.
- STM-074 · normative sources — governed ANE, Colombia
- STM-075 · normative sources — Read from pubPartly.
- STM-080 · normative sources — Measurand or requirement governed Resolución No. 773 de 2023 (exposure to electromagnet...
- STM-081 · normative sources — ANE, Colombia
- STM-082 · normative sources — 31 October 2023.
- STM-083 · normative sources — Numeral 2 (reference levels, Table 1); numeral 3.4 (measurement method).
- STM-084 · normative sources — Field strength or exposure at the measurement point, if the resolution applies to FM br...
- STM-085 · normative sources — Read from published text Partly: Table 1 was not readable; applicability to FM broadcas...
- STM-089 · normative sources — Measurand or requirement governed Recommendation SM.1268-5, method of measuring the max...
- STM-090 · normative sources — International Telecommunication Union, Radiocommunication Sector (ITU-R)
- STM-091 · normative sources — 21 August 2019.
- STM-092 · normative sources — The whole recommendation (a method).
- STM-094 · normative sources — Measurement method for frequency deviation (excluded; Ta-
- STM-095 · normative sources — Read from published text Title and status only.
- STM-096 · normative sources — Clauses used ITU-R
- STM-097 · normative sources — December 1998.
- STM-098 · normative sources — Recommendation BS.412-9, planning standards for terrestrial FM sound broadcasting at VH...
- STM-099 · normative sources — None identified.
- STM-100 · normative sources — Measurand or requirement None: planning reference; no limit of this recommendation is u...
- STM-102 · normative sources — Read from published text Title and status only.
- STM-104 · normative sources — Measurand or requirement governed United States Federal Communications Commission (FCC)...
- STM-105 · normative sources — Current edition of the eCFR, date to be recorded.
- STM-106 · normative sources — Paragraph (b)(1).
- STM-107 · normative sources — None in Colombia: comparative reference for the carrierfrequency tolerance only.
- STM-108 · normative sources — Read from pubParagraph (b) read.
- STM-115 · normative sources — Read from pubNo.
- STM-116 · normative sources — lished text or Requirement FRQ-001 (frequency range 87.5-108 MHz).
- STM-117 · normative sources — ANE, Colombia
- STM-118 · normative sources — Edition applicable to 87.5-108 MHz not retrieved.
- STM-119 · normative sources — Cuadro Nacional de Atribución de Bandas de Frecuencias (CNABF) [3]
- STM-120 · normative sources — Not retrieved.
- STM-126 · normative sources — Read or Requirement OCC-002 (the 10 dB margin, selected within the 8 dB to 12 dB range...
- STM-127 · normative sources — from pub- lished text Manual de Gestión Nacional del Espectro Radioeléctrico, Título V,...
- STM-128 · normative sources — ANE, Colombia
- STM-129 · normative sources — Edition not recorded.
- STM-130 · normative sources — Sec. 3.3.3.4.5, Configuración del umbral.
- STM-131 · normative sources — No: cited as quoted in the Released-channel-state paragraph; not read in this review.
- STM-132 · normative sources — \| Issuing body \| ISO and IEC \|
- STM-133 · normative sources — \| Identifier \| ISO/IEC 17025, general requirements for the competence of testing and ca...
- STM-134 · normative sources — \| Edition or date applied \| Edition not recorded. \|
- STM-135 · normative sources — \| Clauses used \| None used yet; supporting reference for traceability and un- certainty...
- STM-136 · normative sources — \| Measurand or requirement governed \| Requirement PWR-001, as a supporting reference fo...
- STM-137 · normative sources — \| Read from pub- lished text \| No. \|
- STM-142 · normative sources — Measurand or requirement governed Joint Committee for Guides in Metrology (JCGM) JCGM 1...
- STM-143 · normative sources — Clause 6 (expanded uncertainty and coverage factor).
- STM-144 · normative sources — Requirement PWR-001 and the OCC-001 reporting: how the expanded uncertainty U c and its...
- STM-145 · normative sources — Read from published text No: the clause number is not from a reading in this review.
- STM-151 · scope — Authoritative Project Boundary - Current Scope. The project is limited to calibrated sc...
- STM-152 · scope — The system may provide calibrated measurements, monitoring records, quality indicators,...
- STM-153 · scope — It shall not independently establish formal regulatory compliance or non-compliance.
- STM-154 · scope — The complete Compliance-Grade / Conditional Compliance-Grade / MQR / MCC qualification...
- STM-155 · scope — References to that framework in supporting technical sources shall be treated as design...
- STM-156 · scope — Calibration, traceability, uncertainty or quality characterization, acquisition integri...
- STM-157 · scope — This boundary does not establish any new operational facts or approve additional measur...
- STM-158 · scope — Requirements-Admission Rule. Where supporting technical sources specify differing acqui...
- STM-159 · scope — The current baseline shall define only the minimum controls necessary for FM channel oc...
- STM-160 · scope — In scope: sensing and logging of FM broadcast occupancy and power; calibration against...
- STM-161 · scope — Out of scope (v1): demodulation/recording of audio content, transmitter geolocation, re...
- STM-162 · expected results — The current required measurement outputs are defined per FM channel c with centre frequ...
- STM-170 · scope — Table 1.4 records, for each measurand class considered, whether it is adopted, excluded...
- STM-172 · expected results — \| Calibrated channel power \| P c \| dBm \| Required output; integrated power over B c = 2...
- STM-173 · expected results — \| Released channel state \| s c \| enumerated \| Required output; Occupied / Free / Uncert...
- STM-179 · expected results — Output Package. Each required output is delivered as a package: the value, its uncertai...
- STM-191 · normative sources — No listed source sets one, so the three limit fields are absent and the comparison is N...
- STM-198 · scope — \| Carrier frequency and frequency error \| Excluded \| RSL-1, 5.1.1 ( ± 2kHz) \| Not adopt...
- STM-199 · scope — \| Frequency deviation \| Excluded \| RSL-1, 5.1.2 and 3.42 ( ± 75 kHz); RSL-5 as method \|...
- STM-200 · scope — \| Occupied bandwidth \| Excluded \| RSL-1, 5.1.5 and 5.2.6 \| Not adopted: outside the cur...
- STM-201 · scope — \| Field strength at the measurement point \| Outside the system boundary \| RSL-1, 3.31 a...
- STM-202 · scope — \| Out-of-band and spurious emissions \| Outside the system boundary \| RSL-1, 5.1.4.1 (25...
- STM-203 · scope — \| Channel occupancy and emission presence \| Adopted: output s c \| RSL-2 (assignment rec...
- STM-204 · normative sources — \| Calibrated received power (not a class of the engine list) \| Admitted output; no gove...
- STM-229 · expected results — These targets characterize screening/support performance; meeting them does not certify...
- STM-230 · document governance — Their normative status is governed by the approved Requirements Baseline and its contro...
- STM-235 · expected results — \| FRQ-001 SCN-001 OCC-001 OCC-002 PWR-001 MAP-001 AVL-001 SCL-001 \| Frequency range Ful...
- STM-378 · normative sources — The 10dB margin is selected within the 8 dB to 12 dB noise-margin range defined by ANE...
- STM-379 · normative sources — That section also identifies FM/BC 88 MHz to 108 MHz as requiring band-specific backgro...
- STM-380 · normative sources — ANE applies the margin to configure a detection threshold; this project applies the sam...
- STM-381 · normative sources — The value is therefore a project selection supported by analogy with the ANE range, not...
- STM-384 · document governance — This paragraph is the single statement of the ANE basis for OCC-002; supporting documen...
- STM-461 · scope — Alerts identify screening observations for personnel review; they shall not independent...
- STM-481 · environment — Error sources documented: multipath fading (slow power variation of ± 10 dB is normal f...
- STM-484 · scope — In the current scope aggregation is attribution by sensor\_id ; no inter-node calibrati...
- STM-539 · document governance — Under the register rule of zz\_Workflow , items whose responsible stage is Ctx 02 are c...
- STM-540 · document governance — A value in this document marked proposed or provisional has an entry here.
- STM-564 · environment — \| Front-end overload near transmitters \| High \| Monitor for intermod products at 2 f 1...
- STM-584 · normative sources — [1] Agencia Nacional del Espectro (ANE), Colombia, Resolución No. 105 de 2020 , as amen...
- STM-585 · normative sources — [2] Agencia Nacional del Espectro (ANE), Colombia, Plan Técnico Nacional de Radiodifusi...
- STM-586 · normative sources — [3] Agencia Nacional del Espectro (ANE), Colombia, Cuadro Nacional de Atribución de Ban...
- STM-587 · normative sources — [4] ITU-R Recommendation BS.412-9, Planning standards for terrestrial FM sound broadcas...
- STM-588 · normative sources — [5] ITU-R Recommendation SM.1268-5, Method of measuring the maximum frequency deviation...
- STM-589 · normative sources — [6] IEC 62106, Radio data system (RDS) for VHF/FM sound broadcasting .
- STM-590 · normative sources — [7] IEEE 802.22, Sensing methods overview; energy and cyclostationary detection .
- STM-591 · normative sources — [8] Great Scott Gadgets, HackRF One documentation .
- STM-592 · normative sources — [9] Agencia Nacional del Espectro (ANE), Colombia, Resolución No. 463 de 2020 , adoptin...
- STM-593 · normative sources — [10] Agencia Nacional del Espectro (ANE), Colombia, Resolución No. 773 de 2023 , exposu...
- STM-594 · normative sources — [11] United States, Code of Federal Regulations, Title 47, §73.1545, Carrier frequency...
- STM-595 · normative sources — [12] Agencia Nacional del Espectro (ANE), Colombia, Manual de Gestión Nacional del Espe...
- STM-596 · normative sources — [13] ISO/IEC 17025, General requirements for the competence of testing and calibration...
- STM-597 · normative sources — [14] Joint Committee for Guides in Metrology, Evaluation of measurement data - Guide to...

### Discarded statements

- STM-001 · discard: solution
- STM-005 · discard: solution
- STM-007 · discard: out of stage
- STM-031 · discard: noise
- STM-042 · discard: noise
- STM-060 · discard: noise
- STM-067 · discard: noise
- STM-068 · discard: noise
- STM-070 · discard: noise
- STM-076 · discard: noise
- STM-077 · discard: noise
- STM-078 · discard: noise
- STM-079 · discard: noise
- STM-086 · discard: noise
- STM-087 · discard: noise
- STM-088 · discard: noise
- STM-093 · discard: noise
- STM-101 · discard: noise
- STM-103 · discard: noise
- STM-109 · discard: noise
- STM-110 · discard: noise
- STM-111 · discard: noise
- STM-112 · discard: noise
- STM-113 · discard: noise
- STM-114 · discard: noise
- STM-121 · discard: noise
- STM-122 · discard: noise
- STM-123 · discard: noise
- STM-124 · discard: noise
- STM-125 · discard: noise
- STM-138 · discard: noise
- STM-139 · discard: noise
- STM-140 · discard: noise
- STM-141 · discard: noise
- STM-146 · discard: solution
- STM-147 · discard: solution
- STM-148 · discard: solution
- STM-149 · discard: solution
- STM-150 · discard: solution
- STM-163 · discard: out of stage
- STM-164 · discard: out of stage
- STM-165 · discard: out of stage
- STM-166 · discard: out of stage
- STM-167 · discard: out of stage
- STM-168 · discard: out of stage
- STM-169 · discard: out of stage
- STM-171 · discard: noise
- STM-174 · discard: out of stage
- STM-175 · discard: out of stage
- STM-176 · discard: out of stage
- STM-177 · discard: out of stage
- STM-178 · discard: out of stage
- STM-180 · discard: out of stage
- STM-181 · discard: out of stage
- STM-182 · discard: out of stage
- STM-183 · discard: out of stage
- STM-184 · discard: out of stage
- STM-185 · discard: out of stage
- STM-186 · discard: out of stage
- STM-187 · discard: out of stage
- STM-188 · discard: out of stage
- STM-189 · discard: out of stage
- STM-190 · discard: out of stage
- STM-192 · discard: out of stage
- STM-193 · discard: out of stage
- STM-194 · discard: out of stage
- STM-195 · discard: out of stage
- STM-196 · discard: out of stage
- STM-197 · discard: noise
- STM-205 · discard: noise
- STM-206 · discard: out of stage
- STM-207 · discard: out of stage
- STM-208 · discard: out of stage
- STM-209 · discard: out of stage
- STM-210 · discard: out of stage
- STM-211 · discard: out of stage
- STM-212 · discard: out of stage
- STM-213 · discard: out of stage
- STM-214 · discard: out of stage
- STM-215 · discard: out of stage
- STM-216 · discard: duplicate
- STM-217 · discard: out of stage
- STM-218 · discard: out of stage
- STM-219 · discard: out of stage
- STM-220 · discard: out of stage
- STM-221 · discard: out of stage
- STM-222 · discard: out of stage
- STM-223 · discard: out of stage
- STM-224 · discard: out of stage
- STM-225 · discard: out of stage
- STM-226 · discard: out of stage
- STM-227 · discard: out of stage
- STM-228 · discard: out of stage
- STM-231 · discard: out of stage
- STM-232 · discard: out of stage
- STM-233 · discard: out of stage
- STM-234 · discard: noise
- STM-236 · discard: solution
- STM-237 · discard: solution
- STM-238 · discard: solution
- STM-239 · discard: solution
- STM-240 · discard: solution
- STM-241 · discard: out of stage
- STM-242 · discard: out of stage
- STM-243 · discard: out of stage
- STM-244 · discard: out of stage
- STM-245 · discard: solution
- STM-246 · discard: out of stage
- STM-247 · discard: duplicate
- STM-248 · discard: solution
- STM-249 · discard: solution
- STM-250 · discard: out of stage
- STM-251 · discard: out of stage
- STM-252 · discard: out of stage
- STM-253 · discard: out of stage
- STM-254 · discard: out of stage
- STM-255 · discard: out of stage
- STM-256 · discard: out of stage
- STM-257 · discard: out of stage
- STM-258 · discard: out of stage
- STM-259 · discard: out of stage
- STM-260 · discard: out of stage
- STM-261 · discard: out of stage
- STM-262 · discard: out of stage
- STM-263 · discard: out of stage
- STM-264 · discard: out of stage
- STM-265 · discard: out of stage
- STM-266 · discard: out of stage
- STM-267 · discard: out of stage
- STM-268 · discard: out of stage
- STM-269 · discard: out of stage
- STM-270 · discard: out of stage
- STM-271 · discard: duplicate
- STM-272 · discard: out of stage
- STM-273 · discard: out of stage
- STM-274 · discard: solution
- STM-275 · discard: out of stage
- STM-276 · discard: out of stage
- STM-277 · discard: out of stage
- STM-278 · discard: out of stage
- STM-279 · discard: out of stage
- STM-280 · discard: solution
- STM-281 · discard: solution
- STM-282 · discard: noise
- STM-283 · discard: solution
- STM-284 · discard: solution
- STM-285 · discard: solution
- STM-286 · discard: solution
- STM-287 · discard: solution
- STM-288 · discard: solution
- STM-289 · discard: out of stage
- STM-290 · discard: out of stage
- STM-291 · discard: out of stage
- STM-292 · discard: out of stage
- STM-293 · discard: out of stage
- STM-294 · discard: out of stage
- STM-295 · discard: out of stage
- STM-296 · discard: out of stage
- STM-297 · discard: out of stage
- STM-298 · discard: out of stage
- STM-299 · discard: out of stage
- STM-300 · discard: out of stage
- STM-301 · discard: out of stage
- STM-302 · discard: out of stage
- STM-303 · discard: out of stage
- STM-304 · discard: out of stage
- STM-305 · discard: out of stage
- STM-306 · discard: out of stage
- STM-307 · discard: out of stage
- STM-308 · discard: out of stage
- STM-309 · discard: out of stage
- STM-310 · discard: out of stage
- STM-311 · discard: out of stage
- STM-312 · discard: out of stage
- STM-313 · discard: out of stage
- STM-314 · discard: out of stage
- STM-315 · discard: out of stage
- STM-316 · discard: out of stage
- STM-317 · discard: out of stage
- STM-318 · discard: out of stage
- STM-319 · discard: out of stage
- STM-320 · discard: out of stage
- STM-321 · discard: out of stage
- STM-322 · discard: out of stage
- STM-323 · discard: out of stage
- STM-324 · discard: out of stage
- STM-325 · discard: out of stage
- STM-326 · discard: out of stage
- STM-327 · discard: out of stage
- STM-328 · discard: out of stage
- STM-329 · discard: out of stage
- STM-330 · discard: out of stage
- STM-331 · discard: out of stage
- STM-332 · discard: out of stage
- STM-333 · discard: out of stage
- STM-334 · discard: out of stage
- STM-335 · discard: out of stage
- STM-336 · discard: out of stage
- STM-337 · discard: out of stage
- STM-338 · discard: out of stage
- STM-339 · discard: out of stage
- STM-340 · discard: out of stage
- STM-341 · discard: out of stage
- STM-342 · discard: out of stage
- STM-343 · discard: out of stage
- STM-344 · discard: out of stage
- STM-345 · discard: out of stage
- STM-346 · discard: out of stage
- STM-347 · discard: out of stage
- STM-348 · discard: out of stage
- STM-349 · discard: out of stage
- STM-350 · discard: out of stage
- STM-351 · discard: out of stage
- STM-352 · discard: out of stage
- STM-353 · discard: out of stage
- STM-354 · discard: out of stage
- STM-355 · discard: out of stage
- STM-356 · discard: out of stage
- STM-357 · discard: out of stage
- STM-358 · discard: out of stage
- STM-359 · discard: out of stage
- STM-360 · discard: out of stage
- STM-361 · discard: out of stage
- STM-362 · discard: out of stage
- STM-363 · discard: out of stage
- STM-364 · discard: out of stage
- STM-365 · discard: out of stage
- STM-366 · discard: out of stage
- STM-367 · discard: out of stage
- STM-368 · discard: out of stage
- STM-369 · discard: out of stage
- STM-370 · discard: out of stage
- STM-371 · discard: out of stage
- STM-372 · discard: out of stage
- STM-373 · discard: out of stage
- STM-374 · discard: out of stage
- STM-375 · discard: out of stage
- STM-376 · discard: out of stage
- STM-377 · discard: out of stage
- STM-382 · discard: out of stage
- STM-383 · discard: out of stage
- STM-385 · discard: solution
- STM-386 · discard: solution
- STM-387 · discard: solution
- STM-388 · discard: solution
- STM-389 · discard: out of stage
- STM-390 · discard: out of stage
- STM-391 · discard: out of stage
- STM-392 · discard: out of stage
- STM-393 · discard: out of stage
- STM-394 · discard: out of stage
- STM-395 · discard: out of stage
- STM-396 · discard: out of stage
- STM-397 · discard: out of stage
- STM-398 · discard: out of stage
- STM-399 · discard: out of stage
- STM-400 · discard: out of stage
- STM-401 · discard: out of stage
- STM-402 · discard: out of stage
- STM-403 · discard: out of stage
- STM-404 · discard: out of stage
- STM-405 · discard: out of stage
- STM-406 · discard: out of stage
- STM-407 · discard: out of stage
- STM-408 · discard: out of stage
- STM-409 · discard: out of stage
- STM-410 · discard: out of stage
- STM-411 · discard: out of stage
- STM-412 · discard: out of stage
- STM-413 · discard: out of stage
- STM-414 · discard: out of stage
- STM-415 · discard: out of stage
- STM-416 · discard: out of stage
- STM-417 · discard: out of stage
- STM-418 · discard: out of stage
- STM-419 · discard: out of stage
- STM-420 · discard: out of stage
- STM-421 · discard: out of stage
- STM-422 · discard: out of stage
- STM-423 · discard: out of stage
- STM-424 · discard: out of stage
- STM-425 · discard: out of stage
- STM-426 · discard: out of stage
- STM-427 · discard: out of stage
- STM-428 · discard: out of stage
- STM-429 · discard: out of stage
- STM-430 · discard: out of stage
- STM-431 · discard: out of stage
- STM-432 · discard: solution
- STM-433 · discard: solution
- STM-434 · discard: out of stage
- STM-435 · discard: out of stage
- STM-436 · discard: out of stage
- STM-437 · discard: out of stage
- STM-438 · discard: out of stage
- STM-439 · discard: out of stage
- STM-440 · discard: out of stage
- STM-441 · discard: out of stage
- STM-442 · discard: noise
- STM-443 · discard: out of stage
- STM-444 · discard: out of stage
- STM-445 · discard: out of stage
- STM-446 · discard: solution
- STM-447 · discard: solution
- STM-448 · discard: out of stage
- STM-449 · discard: out of stage
- STM-450 · discard: out of stage
- STM-451 · discard: out of stage
- STM-452 · discard: out of stage
- STM-453 · discard: out of stage
- STM-454 · discard: out of stage
- STM-455 · discard: out of stage
- STM-456 · discard: out of stage
- STM-457 · discard: out of stage
- STM-458 · discard: out of stage
- STM-459 · discard: out of stage
- STM-460 · discard: out of stage
- STM-462 · discard: out of stage
- STM-463 · discard: out of stage
- STM-464 · discard: out of stage
- STM-465 · discard: out of stage
- STM-466 · discard: out of stage
- STM-467 · discard: out of stage
- STM-468 · discard: out of stage
- STM-469 · discard: out of stage
- STM-470 · discard: out of stage
- STM-471 · discard: out of stage
- STM-472 · discard: out of stage
- STM-473 · discard: out of stage
- STM-474 · discard: out of stage
- STM-475 · discard: out of stage
- STM-476 · discard: out of stage
- STM-477 · discard: out of stage
- STM-478 · discard: out of stage
- STM-479 · discard: out of stage
- STM-480 · discard: out of stage
- STM-482 · discard: solution
- STM-483 · discard: solution
- STM-485 · discard: out of stage
- STM-486 · discard: solution
- STM-487 · discard: solution
- STM-488 · discard: solution
- STM-489 · discard: solution
- STM-490 · discard: out of stage
- STM-491 · discard: out of stage
- STM-492 · discard: out of stage
- STM-493 · discard: out of stage
- STM-494 · discard: out of stage
- STM-495 · discard: out of stage
- STM-496 · discard: out of stage
- STM-497 · discard: out of stage
- STM-498 · discard: out of stage
- STM-499 · discard: out of stage
- STM-500 · discard: out of stage
- STM-501 · discard: out of stage
- STM-502 · discard: out of stage
- STM-503 · discard: out of stage
- STM-504 · discard: out of stage
- STM-505 · discard: out of stage
- STM-506 · discard: out of stage
- STM-507 · discard: out of stage
- STM-508 · discard: out of stage
- STM-509 · discard: out of stage
- STM-510 · discard: out of stage
- STM-511 · discard: out of stage
- STM-512 · discard: out of stage
- STM-513 · discard: out of stage
- STM-514 · discard: out of stage
- STM-515 · discard: out of stage
- STM-516 · discard: out of stage
- STM-517 · discard: out of stage
- STM-518 · discard: out of stage
- STM-519 · discard: out of stage
- STM-520 · discard: out of stage
- STM-521 · discard: out of stage
- STM-522 · discard: out of stage
- STM-523 · discard: out of stage
- STM-524 · discard: out of stage
- STM-525 · discard: out of stage
- STM-526 · discard: out of stage
- STM-527 · discard: noise
- STM-528 · discard: out of stage
- STM-529 · discard: out of stage
- STM-530 · discard: out of stage
- STM-531 · discard: out of stage
- STM-532 · discard: out of stage
- STM-533 · discard: out of stage
- STM-534 · discard: out of stage
- STM-535 · discard: out of stage
- STM-536 · discard: out of stage
- STM-537 · discard: out of stage
- STM-538 · discard: out of stage
- STM-541 · discard: out of stage
- STM-542 · discard: noise
- STM-543 · discard: out of stage
- STM-544 · discard: out of stage
- STM-545 · discard: out of stage
- STM-546 · discard: noise
- STM-547 · discard: out of stage
- STM-548 · discard: out of stage
- STM-549 · discard: out of stage
- STM-550 · discard: out of stage
- STM-551 · discard: out of stage
- STM-552 · discard: out of stage
- STM-553 · discard: out of stage
- STM-554 · discard: out of stage
- STM-555 · discard: out of stage
- STM-556 · discard: out of stage
- STM-557 · discard: out of stage
- STM-558 · discard: out of stage
- STM-559 · discard: out of stage
- STM-560 · discard: out of stage
- STM-561 · discard: out of stage
- STM-562 · discard: noise
- STM-563 · discard: out of stage
- STM-565 · discard: out of stage
- STM-566 · discard: out of stage
- STM-567 · discard: out of stage
- STM-568 · discard: out of stage
- STM-569 · discard: out of stage
- STM-570 · discard: out of stage
- STM-571 · discard: out of stage
- STM-572 · discard: out of stage
- STM-573 · discard: out of stage
- STM-574 · discard: out of stage
- STM-575 · discard: out of stage
- STM-576 · discard: out of stage
- STM-577 · discard: out of stage
- STM-578 · discard: out of stage
- STM-579 · discard: out of stage
- STM-580 · discard: out of stage
- STM-581 · discard: out of stage
- STM-582 · discard: out of stage
- STM-583 · discard: out of stage

## 2. Problem

**Problem statement.** `[R]` Personnel of the Agencia Nacional del Espectro (ANE) who are responsible for FM broadcast spectrum monitoring in Colombia need continuous, calibrated, per-channel records of the received power and occupancy of FM broadcast services — obtainable at low cost, reproducibly, and from a single monitoring node built so that more nodes can be added later — so that they can screen those services and have technical support when assessing compliance.

Basis (each quote is literal):

- `[D]` "calibrated screening of FM broadcast services and technical support to compliance assessment" [cite: STM-002]
- `[D]` "continuously operating" [cite: STM-020]
- `[D]` "records per-channel received power and occupancy over time" [cite: STM-020]
- `[D]` "low-cost, reproducible, and scalable" [cite: STM-021]
- `[D]` "personnel responsible for FM broadcast spectrum monitoring and technical support to compliance assessment" [cite: STM-022]
- `[D]` The current system is one complete node, with an architecture that allows more nodes to be incorporated easily in the future [cite: FB-2/OQ-08]

**Gap notes.** The material does not describe how FM monitoring is done today or why that is insufficient. No question is raised: no next-stage requirement or design decision depends on that history, so the absence fails the materiality criterion. No other gaps identified in the problem statement.

## 3. Objectives and success measures

No threshold appears in any measure; a threshold is Ctx 01's work. The requirement table of the input (STM-235) and its verification text were read only to find the quantity and unit each objective is judged by. Terms naming technologies were removed from the objectives and registered in section 7.

### OBJ-01 — Monitor FM broadcast services continuously

- **Statement.** `[R]` Keep FM broadcast services under monitoring without interruption at the monitoring sites, recording per-channel received power and occupancy over time. Basis: "continuously operating" [cite: STM-020]; "records per-channel received power and occupancy over time" [cite: STM-020].
- **Operational decision enabled.** `[R]` Whether the record of a given period and channel is complete enough for personnel to rely on it in their review. Basis: "support review by the responsible regulatory personnel" [cite: STM-152].
- **Success measure SM-01.**
  - *What is measured:* availability of the monitoring record. `[R]` [cite: STM-235] [cite: STM-505]
  - *Operational definition:* share of an observation window during which a complete scan record of all monitored channels is available. `[R]` [cite: STM-505]
  - *Unit:* percent of the observation window. `[R]` [cite: STM-235]
  - *Reference point:* the observation window itself (its length is a Ctx 01 value). `[R]`
  - *Sense:* higher is better. `[R]`

### OBJ-02 — Provide calibrated per-channel received power

- **Statement.** `[R]` Record, for each monitored FM channel, a received-power value that is calibrated against references. Basis: "per-channel calibrated received power" [cite: STM-003]; "calibration against references" [cite: STM-160].
- **Operational decision enabled.** `[R]` Whether a channel's power value is trustworthy enough to be read as screening evidence. Basis: "calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts, and other technical evidence" [cite: STM-152].
- **Success measure SM-02.**
  - *What is measured:* absolute error of the released channel power. `[R]` [cite: STM-235]
  - *Operational definition:* difference between the released calibrated channel power and an independent reference measurement of the same channel. `[R]` [cite: STM-421]
  - *Unit:* dB. `[R]` [cite: STM-235]
  - *Reference point:* an independent reference measurement with documented uncertainty. `[R]` [cite: STM-392]
  - *Sense:* smaller absolute error is better. `[R]`

### OBJ-03 — Determine per-channel occupancy

- **Statement.** `[R]` Record, for each monitored FM channel, whether it is occupied, so that occupancy over time can be reviewed. Basis: "per-channel calibrated received power and occupancy" [cite: STM-003]; "Occupied / Free / Uncertain" [cite: STM-173].
- **Operational decision enabled.** `[R]` Whether a channel shows occupancy that warrants follow-up when compared with its assignment. Basis: "applicable FM station assignments" [cite: STM-025].
- **Success measure SM-03a (detection).**
  - *What is measured:* detection performance on occupied channels. `[R]` [cite: STM-235] [cite: STM-403]
  - *Operational definition:* share of ground-truth-occupied channel-scan observations that the system reports as occupied. `[R]` [cite: STM-396]
  - *Unit:* percent. `[R]` [cite: STM-235]
  - *Reference point:* annotated ground-truth observations confirmed by an independent reference. `[R]` [cite: STM-396]
  - *Sense:* higher is better. `[R]`
- **Success measure SM-03b (false alarm).**
  - *What is measured:* false-alarm performance on vacant channels. `[R]` [cite: STM-235] [cite: STM-403]
  - *Operational definition:* share of ground-truth-vacant channel-scan observations that the system reports as occupied. `[R]` [cite: STM-397]
  - *Unit:* percent. `[R]` [cite: STM-235]
  - *Reference point:* annotated ground-truth observations confirmed by an independent reference. `[R]` [cite: STM-397]
  - *Sense:* lower is better. `[R]`

### OBJ-04 — Allow more monitoring nodes to be added easily in the future

- **Statement.** `[D]` The current system is the design and implementation of one complete monitoring node, with an architecture that allows more nodes to be incorporated easily in the future. [cite: FB-2/OQ-08] Basis of the longer-term aim: "scalable from one sensor to a network of geographically distributed sensors reporting to a central database" [cite: STM-021].
- **Operational decision enabled.** `[R]` Whether the ANE can add more nodes later with ease. Basis: [cite: FB-2/OQ-08]
- **Success measure SM-04.**
  - *What is measured:* whether the software of the system lets another node be added and configured without redoing code. `[D]` [cite: FB-3/OQ-10]
  - *Operational definition:* adding and configuring another node requires no rewriting of code. `[D]` [cite: FB-3/OQ-10]
  - *Unit:* none; a yes-or-no condition, not a quantity. `[R]` [cite: FB-3/OQ-10]
  - *Reference point:* the single node as delivered (the current scope, OUT-09). `[R]` [cite: FB-2/OQ-08]
  - *Sense:* adding a node with no code rewritten is better. `[R]`

### OBJ-05 — Low cost

- **Statement.** `[D]` "low-cost" [cite: STM-021]. The person states that the cost of the complete equipment must stay within a ceiling declared by the person, not counting calibration references or licences. [cite: FB-1/OQ-02]
- **Operational decision enabled.** `[R]` Whether a candidate equipment is acceptable on cost. Basis: [cite: FB-1/OQ-02]
- **Success measure SM-05.**
  - *What is measured:* cost of the complete equipment, not counting calibration references or licences. `[D]` [cite: FB-1/OQ-02]
  - *Operational definition:* the cost of one complete monitoring node, with calibration references and licences left out. `[D]` [cite: FB-2/OQ-08] `[R]` [cite: FB-1/OQ-02]
  - *Unit:* dollars, read as US dollars. `[R]` [cite: FB-1/OQ-02]
  - *Reference point:* the cost ceiling declared by the person; its value is kept in the note below, outside the measure. `[D]` [cite: FB-1/OQ-02]
  - *Sense:* lower is better. `[R]`
- **Declared value for Ctx 01 (not part of the measure).** `[D]` The person declared a ceiling of 3200 dollars for the complete equipment, not counting calibration references or licences [cite: FB-1/OQ-02], and the complete equipment is one complete node [cite: FB-2/OQ-08]. It is recorded here and not in SM-05 because a threshold is Ctx 01's work.

### OBJ-06 — Reproducible

- **Statement.** `[D]` "reproducible" [cite: STM-021]; "reproducible validation" [cite: STM-008]. The person states that the measurement and the screening must be reproducible, and so must the reports the system generates as evidence. [cite: FB-1/OQ-03]
- **Operational decision enabled.** `[R]` Whether the ANE can repeat a measurement or a screening and rely on the evidence reports it receives. Basis: [cite: FB-1/OQ-03]
- **Success measure SM-06.**
  - *What is measured:* reproducibility of the measurement, of the screening and of the evidence reports the system generates. `[D]` [cite: FB-1/OQ-03]
  - *Operational definition:* the measurement and the screening are repeated at another site. `[D]` [cite: FB-2/OQ-09] The repeat is judged by comparing its results with those of the first site, quantity by quantity (ASM-07). `[P]`
  - *Unit:* the unit of each compared quantity: dB for the calibrated power (as SM-02); percent for the screening outcomes (as SM-03a and SM-03b). For the evidence reports, the same comparison applies to the values they carry. `[P]`
  - *Reference point:* the results obtained at the first site. `[P]`
  - *Sense:* a smaller difference between the two sites is better. `[R]`

### OBJ-07 — Support review by the responsible regulatory personnel

- **Statement.** `[R]` Provide calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts and other technical evidence so that responsible regulatory personnel can review FM broadcast services, without the system itself establishing compliance. Basis: "support review by the responsible regulatory personnel" [cite: STM-152]; "technical support to compliance assessment" [cite: STM-002]. The person describes the system as an early-warning system whose evidence is for the ANE. [cite: FB-1/OQ-04]
- **Operational decision enabled.** `[D]` Whether the ANE carries out professional measurements, and after them whether it goes to court. [cite: FB-1/OQ-04] Basis for the evidence items: "alerts, and other technical evidence" [cite: STM-152].
- **Success measure SM-07.**
  - *What is measured:* whether the evidence the system gives lets the ANE decide whether to carry out professional measurements. `[D]` [cite: FB-1/OQ-04]
  - *Operational definition:* the ANE's own judgment, made with the evidence the system delivers. `[D]` [cite: FB-1/OQ-04]
  - *Unit:* none; a judgment by the ANE, not a quantity. `[R]` [cite: FB-1/OQ-04]
  - *Reference point:* the level of an early warning: the evidence does not have to meet the rigor required before a court. `[D]` [cite: FB-1/OQ-04]
  - *Sense:* the evidence is sufficient for the ANE to decide (sufficient is better than insufficient). `[R]`

**Gap notes.** OQ-02, OQ-03 and OQ-04 were closed (answered) in round 1, OQ-08 and OQ-09 in round 2. The answer to OQ-08 changed OBJ-04 (the scope is one node) and raised OQ-10, closed (answered) in round 3: adding and configuring a node without rewriting code (SM-04). The way reproducibility is judged is set as a proposal to confirm (ASM-07), not as a question: the answer says to repeat at another site, and only the comparison is chosen by the agent. No further gaps identified in the objectives.

## 4. Stakeholders and environment

### Stakeholders

| Id | Stakeholder | Type | Use or role | Basis |
|---|---|---|---|---|
| STK-01 | Agencia Nacional del Espectro (ANE), Colombia | user `[D]` | Monitoring FM broadcast services and technical support to compliance assessment. With the evidence, decides whether to carry out professional measurements and whether to go to court `[D]` [cite: FB-1/OQ-04]. | "The intended user is the Agencia Nacional del Espectro (ANE) of Colombia" [cite: STM-022] |
| STK-02 | ANE personnel responsible for FM broadcast spectrum monitoring | user `[D]` | Operational use of the system for FM broadcast spectrum monitoring. | "personnel responsible for FM broadcast spectrum monitoring and technical support to compliance assessment" [cite: STM-022] |
| STK-03 | Responsible regulatory personnel who review the technical evidence | user `[D]` | Review of the records, quality indicators, uncertainty information and alerts the system provides. | "support review by the responsible regulatory personnel" [cite: STM-152] |
| STK-04 | Operator who performs periodic verification of the calibration | operator `[D]` | Performs the periodic verification "on the bench or in place" [cite: STM-258]. | "The operator performs it" [cite: STM-258] |
| STK-05 | ANE as issuer of the regulatory framework | regulator `[D]` | Administers the Colombian spectrum and FM sound-broadcasting framework the project is based on. | "administered by the Agencia Nacional del Espectro (ANE)" [cite: STM-026] |
| STK-06 | ANE as keeper of the FM channel-assignment record | data provider `[R]` | Issues the channel-assignment record that the site-specific station-assignment reference draws on. | "ANE, Colombia" [cite: STM-061]; "Apéndice A (channel assignments) of the Anexo 2 of RSL-1, as modified" [cite: STM-062]; "applicable FM station assignments" [cite: STM-025] |
| STK-07 | Licensed FM broadcast stations whose emissions are monitored | affected (not a user) `[R]` | Their channels are the object of monitoring; alerts concern their presence, silence or unexpected use. | "licensed stations detected / licensed stations expected" [cite: STM-476]; "applicable FM station assignments" [cite: STM-025] |
| STK-08 | ANE as maintainer of the delivered system (the monitoring node) | maintainer `[D]` | Maintains the system once it is delivered to it. | [cite: FB-1/OQ-07] |

STK-02 is the same organisation as STK-01 seen as individuals; they are kept apart because the material names both the organisation and the personnel.

### Environment conditions

| Id | Type | Condition | Basis |
|---|---|---|---|
| ENV-01 | physical / access `[D]` | Continuous field deployment at FM broadcast monitoring sites in Colombia. | "continuous field deployment at FM broadcast monitoring sites in Colombia" [cite: STM-023] |
| ENV-02 | temporal `[D]` | The system is expected to run without interruption. | "continuously operating" [cite: STM-020] |
| ENV-03 | network `[D]` | The current system is one individual node; more nodes may be added in the future. [cite: FB-2/OQ-08] The operational context of the material is an individual node and later "geographically distributed sensing nodes whose measurements are reported to a central repository" [cite: STM-024]. | [cite: FB-2/OQ-08]; "geographically distributed sensing nodes whose measurements are reported to a central repository" [cite: STM-024] |
| ENV-04 | access `[D]` | Site-specific reference information is available to the monitoring: the applicable FM station assignments and calibration or reference measurements. | "site-specific reference information, including applicable FM station assignments and calibration or reference measurements" [cite: STM-025] |
| ENV-05 | electromagnetic `[D]` | The channel definition that governs the per-channel outputs is the one of the FM Technical Plan. [cite: FB-1/OQ-05] `[R]` From the plan: the band is 88 MHz to 108 MHz; channel centres run from 88.1 MHz (channel 1) to 107.9 MHz (channel 199), 100 kHz apart; the necessary bandwidth depends on the emission class: 256 kHz for stereophonic signals, 302 kHz for signals with subcarrier, and a maximum of 200 kHz for stations under the Colombia-Ecuador binational agreement. The values "B c = 200 kHz" [cite: STM-172] and "87.5-108MHz" [cite: STM-235] of the input are superseded (ASM-05). | "Radiodifusión Sonora en la banda de frecuencias de 88 MHz a 108 MHz" [cite: SRC-01]; "comienzan en 88.1 MHz (canal número 1) y continúan separadas 100 kHz sucesivamente hasta 107.9 MHz (canal número 199)" [cite: SRC-01]; "Señales Estereofónicas: 256 kHz." [cite: SRC-01]; "Señales con sub-portadora: 302 kHz." [cite: SRC-01]; "el convenio binacional suscrito entre la República de Colombia y la República de Ecuador" [cite: SRC-01]; "deberá ser máximo 200 kHz" [cite: SRC-01] |
| ENV-06 | electromagnetic `[D]` | Strong FM transmitters near a site can overload the receiving front end, and strong FM signals produce intermodulation products. | "Front-end overload near transmitters" [cite: STM-564]; "intermodulation from strong FM signals" [cite: STM-481] |
| ENV-07 | electromagnetic `[D]` | Received power from a fixed link varies slowly by about ±10 dB over a day through multipath fading. | "slow power variation of ± 10 dB is normal for a fixed link over a day" [cite: STM-481] |
| ENV-08 | hardware (receiver) `[D]` | The receiver of the monitoring nodes is the HackRF One; its use is mandatory. | [cite: FB-1/OQ-01]; "The system integrates a HackRF One receiver" [cite: STM-005] |
| ENV-09 | hardware (receiver) `[D]` | Facts about that receiver stated in the material: 8-bit resolution, uncalibrated digital power, and a stock crystal of roughly ±20 ppm. | "resolution: 8 bits" [cite: SRC-11]; "HackRF reports uncalibrated digital power" [cite: STM-249]; "The stock crystal is specified at roughly ± 20 ppm" [cite: STM-245] |

ENV-08 and ENV-09 record the receiver as an environment fact, because the person declared it mandatory (FB-1/OQ-01). The receiver stays listed in section 7 only for the choices around it that remain suggestions.

**Gap notes.** OQ-07 (who maintains the nodes and the repository) was closed (answered) in feedback round 1: the ANE, after delivery (STK-08). The answer to OQ-02 does not name who bears the cost; no question is raised for a *payer*, because no requirement of the next stage depends on it (the materiality criterion fails). Who maintains the system before delivery is not stated; no requirement depends on it either. No other gaps identified in stakeholders and environment. The answer to OQ-08 (one node) did not add a stakeholder or an environment condition other than ENV-03.

## 5. Boundary and scope

### Boundary: what is inside the system

- `[D]` One complete monitoring node that receives FM broadcast signals and records per-channel received power and occupancy. [cite: FB-2/OQ-08] `[R]` The single-sensor configuration of the material also stores the records and shows them to personnel: "Figure 1.1 shows the end-to-end architecture for both the single-sensor (Phases 0-5) and multi-sensor (Phase 6) configurations" [cite: STM-148]; "web visualization" [cite: STM-160].
- `[R]` Not inside: the central collector, the shared database and the aggregation of several nodes, which the material places in its multi-sensor extension; see OUT-09.

### External entities and flows

| Entity | Flow into the system | Flow out of the system | Basis |
|---|---|---|---|
| FM broadcast transmitters | received RF signals | — | "Monitoring is performed from received RF signals" [cite: STM-025] `[D]` |
| ANE station-assignment reference | assignment information per channel | — | "applicable FM station assignments" [cite: STM-025] `[D]` |
| Calibration and reference sources | reference measurements | — | "calibration or reference measurements" [cite: STM-025] `[D]` |
| ANE personnel and responsible regulatory personnel | — | records, quality indicators, uncertainty information, alerts, technical evidence | "calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts, and other technical evidence" [cite: STM-152] `[D]` |

### In scope

| Id | Item | Traces to | Basis |
|---|---|---|---|
| IN-01 | Sensing and logging of FM broadcast occupancy and power | OBJ-01, OBJ-02, OBJ-03 | "sensing and logging of FM broadcast occupancy and power" [cite: STM-160] `[D]` |
| IN-02 | Calibration against references | OBJ-02 | "calibration against references" [cite: STM-160] `[D]` |
| IN-03 | Web visualization | OBJ-07 | "web visualization" [cite: STM-160] `[D]` |
| IN-04 | Node architecture that allows more nodes to be incorporated easily in the future | OBJ-04 | [cite: FB-2/OQ-08] `[D]` |
| IN-05 | Provision of calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts and other technical evidence for review | OBJ-07 | "calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts, and other technical evidence" [cite: STM-152] `[D]` |
| IN-06 | Field validation of the monitoring capability | OBJ-02, OBJ-03 | "field-validate" [cite: STM-020] `[D]` |
| IN-07 | Design and implementation of one complete monitoring node | OBJ-01, OBJ-02, OBJ-03, OBJ-05, OBJ-06, OBJ-07 | [cite: FB-2/OQ-08] `[D]` |

### Out of scope

| Id | Exclusion | Reason | Basis |
|---|---|---|---|
| OUT-01 | Independently establishing formal regulatory compliance or non-compliance | The project is limited to screening and technical support, not to the formal decision. `[D]` | "shall not independently establish formal regulatory compliance or non-compliance" [cite: STM-153]; "The project is limited to calibrated screening and technical support to compliance assessment" [cite: STM-151] |
| OUT-02 | The Compliance-Grade / Conditional Compliance-Grade / MQR / MCC qualification framework | Not required by the current scope. `[D]` | "is not required by the current project scope and shall not be incorporated as a system requirement" [cite: STM-154] |
| OUT-03 | Demodulation and recording of audio content | Outside the screening scope. `[D]` | "demodulation/recording of audio content" [cite: STM-161]; "The project is limited to calibrated screening and technical support to compliance assessment" [cite: STM-151] |
| OUT-04 | Transmitter geolocation | Outside the screening scope. `[D]` | "transmitter geolocation" [cite: STM-161]; "The project is limited to calibrated screening and technical support to compliance assessment" [cite: STM-151] |
| OUT-05 | Real-time regulatory enforcement actions | Enforcement is a decision of the responsible personnel, not of the system. `[D]` | "real-time regulatory enforcement actions" [cite: STM-161]; "shall not independently establish formal regulatory compliance or non-compliance" [cite: STM-153] |
| OUT-06 | Carrier-frequency error, field strength, occupied bandwidth, adjacent-channel/out-of-band emission and modulation-related quantities as required measurands | Not current required measurands; they could be admitted only by a later controlled revision. `[D]` | "are not current required measurands unless later admitted through a controlled Requirements Baseline revision" [cite: STM-004] |
| OUT-07 | Inter-node calibration model, cross-node consistency analysis and any aggregation rule beyond attribution to the node | Not part of the current baseline. `[D]` | "no inter-node calibration model, cross-node consistency analysis, or aggregation rule is part of the baseline" [cite: STM-484] |
| OUT-08 | Evidence of the rigor that would be needed before a court | The system is an early-warning system; its evidence is for the ANE, which decides on professional measurements and on going to court. `[D]` | [cite: FB-1/OQ-04] |
| OUT-09 | Operating or aggregating more than one node: the central collector, the shared database and the aggregation of several sensors (the multi-sensor extension) | The current system is the design and implementation of one node; the architecture only has to allow more nodes later. `[D]` The material places the central collector in the multi-sensor extension. `[R]` | [cite: FB-2/OQ-08]; "distributed sensors publish over MQTT/TLS to a central collector that feeds the shared time-series database and dashboards" [cite: STM-150] |

**Gap notes.** No gaps identified in boundary and scope. The input material and the answers provide what the next stage needs. Nothing is both inside and outside. The answer to OQ-08 withdrew the first version of IN-04 (multi-sensor aggregation, taken from the input's scope list) and made it OUT-09; the new IN-04 and IN-07 state the single-node scope. Whether the single node includes a central repository was considered and not raised: the material's single-sensor configuration holds its own records and the central collector belongs to the multi-sensor extension, so the question is derivable (boundary, OUT-09).

## 6. Normative sources and obligations

The input names its instruments in its Regulatory Source List and bibliography ([cite: STM-030]). Each was checked against the public source on 2026-11-10. Snapshots are in `output/sources/`. The approved Project Definition Baseline freezes the instruments in force on its approval date ([cite: STM-048]); the state recorded here must be re-checked on that date (ASM-03).

### Verified sources

| Source | Issuer · identifier · version | Obligation or fact that applies | Mark |
|---|---|---|---|
| **SRC-01** Resolución ANE 105 de 2020 and its Anexo 2, Plan Técnico Nacional de Radiodifusión Sonora en FM (adopted by Resolución ANE 463 de 2020). Named in the input as RSL-1, RSL-2 and RSL-3 ([cite: STM-055], [cite: STM-062], [cite: STM-071]). | ANE · Resolución 105 de 2020 (27 marzo), Diario Oficial No. 51.274 · MinTIC compilation retrieved 2026-11-10, which includes Resoluciones 420/2022, 742/2023 and 406/2026. | `[R]` The national FM plan is part of the national allocation table: "Los planes técnicos nacionales de radiodifusión sonora vigentes hacen parte integral del Cuadro Nacional de Atribución de Bandas de Frecuencias (CNABF)" [cite: SRC-01]. `[R]` The plan covers "Radiodifusión Sonora en la banda de frecuencias de 88 MHz a 108 MHz" [cite: SRC-01]; channel centres "comienzan en 88.1 MHz (canal número 1) y continúan separadas 100 kHz sucesivamente hasta 107.9 MHz (canal número 199)" [cite: SRC-01]; "La separación entre canales para la radiodifusión sonora en F.M. es de 100 kHz." [cite: SRC-01]; necessary bandwidth for stereophonic signals "Señales Estereofónicas: 256 kHz." [cite: SRC-01]. `[R]` Channel-by-channel assignments are kept in Apéndice A: "En el Apéndice A, llamado PLAN DE DISTRIBUCIÓN DE CANALES" [cite: SRC-01]. `[R]` The plan's technical parameters bind the stations, not a monitoring system: "Las estaciones de radiodifusión sonora deberán ser diseñadas y operar conforme a los siguientes parámetros técnicos" [cite: SRC-01]; the measurands that would test those parameters are excluded (OUT-06). The input and the plan differ on the band and the channel width (OQ-05). | verified |
| **SRC-02** Resolutions that amend or update the FM plan: 147/2022, 742/2023, 111/2026, 377/2026, 581/2026. The input lists them among the "Amendments consulted for this draft" [cite: STM-056]; 420/2022 and 406/2026 appear inside SRC-01. | ANE · Resolución 147 de 2022 (DO 51.990), 742 de 2023 (DO 52.553), 000111 de 2026 (DO 53.410), 000377 de 2026 (DO 53.510), 000581 de 2026 (DO 53.569). | `[R]` Resolutions 147/2022, 111/2026, 377/2026 and 581/2026 update the channel appendix: "Por medio de la cual se actualiza el Apéndice A del Anexo 2 de la Resolución número" [cite: SRC-02]. `[R]` Resolution 742 of 2023 "modifica el anexo 2 de la Resolución ANE 105 de 2020 Plan Técnico Nacional de Radiodifusión Sonora en Frecuencia Modulada" [cite: SRC-02]. `[R]` The plan was adopted by Resolution 463: "Resolución número 463 de 2020" [cite: SRC-02]. | verified |
| **SRC-03** Resolución ANE 773 de 2023, exposure of persons to electromagnetic fields. Named as RSL-4 ([cite: STM-080]). | ANE · Resolución 773 de 2023 (31 de octubre de 2023). | `[R]` Applicability, which the input marks "not confirmed" [cite: STM-084]: the resolution applies to "las personas naturales o jurídicas responsables de la operación de redes de telecomunicaciones" [cite: SRC-03] whose "estaciones de radiocomunicaciones generen campos electromagnéticos" [cite: SRC-03], and it lists FM sound-broadcast transmitting stations among those needing no assessment procedure: "Estaciones del servicio de radiodifusión sonora en FM, con potencia P.R.A. menor o igual a 250W" [cite: SRC-03]. So it applies to the operators of FM transmitting stations. Its obligations are on those operators; field strength and exposure at the measurement point are outside this system's boundary (OUT-06), so no obligation of this resolution falls on the system. | verified |
| **SRC-04** Manual de Gestión Nacional del Espectro Radioeléctrico, Título V, section 3.3.3.4.5, *Configuración del umbral*. Named as RSL-9 ([cite: STM-126], [cite: STM-127]). | ANE · Título V, sec. 3.3.3.4.5 · edition not stated; PDF created 2013-03-26. | `[R]` The passage exists and reads "Para determinar el umbral, un margen de 8-12 dB puede ser añadido al ruido" [cite: SRC-04]. It is guidance ("puede ser añadido"), not a limit. `[R]` The same section says the margin depends on what is expected: "Si se necesita conocer todas las señales dentro del área de la cobertura del receptor, entonces no se debe sumar más de 3 dBm, máximo 5 dBm al nivel de ruido calculado" [cite: SRC-04]. `[R]` It names the band: "FM/BC 88 MHz -108 MHz (Región 2 UIT)" [cite: SRC-04]. The input's own statement that the 10 dB value is "a project selection supported by analogy" and "not a unique ANE-prescribed FM regulatory limit" ([cite: STM-381]) agrees with this. | verified |
| **SRC-05** ITU-R Recommendation BS.412-9, planning standards for terrestrial FM sound broadcasting at VHF. Named as RSL-6 ([cite: STM-098]). | ITU-R · BS.412-9 (12/98), approved 1998-12-14. | `[R]` Status confirmed: "Status : In force" [cite: SRC-05]. No obligation for this system: the input uses it only as a planning reference ([cite: STM-100]). | verified |
| **SRC-06** ITU-R Recommendation SM.1268-5, method of measuring the maximum frequency deviation of FM broadcast emissions at monitoring stations. Named as RSL-5 ([cite: STM-089]). | ITU-R · SM.1268-5 (08/2019), approved 2019-08-21. | `[R]` Status confirmed: "Status : In force" [cite: SRC-06]. No obligation for this system: it is a method for frequency deviation, which is an excluded measurand (OUT-06). | verified |
| **SRC-07** 47 CFR § 73.1545, carrier frequency departure tolerances. Named as RSL-7 ([cite: STM-104]). | United States Federal Communications Commission · 47 CFR § 73.1545 · current eCFR text. | `[R]` Paragraph (b)(1) exists: "may not exceed ±2000 Hz from the assigned frequency" [cite: SRC-07]. No obligation in Colombia; the input uses it as a comparative reference for the carrier-frequency tolerance only ([cite: STM-107]). | verified |
| **SRC-08** ISO/IEC 17025, requirements for testing and calibration laboratories. Named as RSL-10 ([cite: STM-133]). | ISO and IEC · ISO/IEC 17025:2017, Edition 3. | `[R]` The current edition is 2017: "(Edition 3, 2017)" [cite: SRC-08]. The input records "Edition not recorded" ([cite: STM-134]) and states "Accreditation is not required" ([cite: STM-135]). No obligation for this system. | verified |
| **SRC-09** JCGM 100:2008, Guide to the expression of uncertainty in measurement. Named as RSL-11 ([cite: STM-142]). | JCGM · JCGM 100:2008. | `[R]` The guide exists: "Evaluation of measurement data - Guide to the expression of uncertainty in measurement" [cite: SRC-09]. No obligation for this system beyond how uncertainty is expressed; the input marks the clause number as not read ([cite: STM-145]) and it was not checked here. | verified |
| **SRC-10** IEC 62106, Radio data system (RDS) for VHF/FM sound broadcasting. Named in the bibliography ([cite: STM-589]). | IEC · IEC 62106-1:2018 (part 1 of a multi-part series). | `[R]` The current edition is the multi-part series: "IEC 62106-1:2018 together with IEC 62106-2, IEC 62106-3, IEC 62106-4, IEC 62106-5 and IEC 62106-6, cancels and replaces IEC 62106:2015" [cite: SRC-10]. The input cites it without part or year. A supporting reference only; no obligation. | verified |
| **SRC-11** HackRF One documentation. Named in the bibliography ([cite: STM-591]). | Great Scott Gadgets / HackRF project · hackrf_one.html (online, latest version). | `[R]` The documentation exists and states "resolution: 8 bits" [cite: SRC-11]. A supporting reference for the registered solution in section 7; no obligation. | verified |

### Named but not fully verified

| Source | Result | Mark |
|---|---|---|
| Cuadro Nacional de Atribución de Bandas de Frecuencias (CNABF), RSL-8 ([cite: STM-119]); input: "Edition applicable to 87.5-108 MHz not retrieved." [cite: STM-118] | The instrument exists and is identified: "Las bandas de frecuencias atribuidas al servicio de radiodifusión sonora se encuentran establecidas en la sección 3" [cite: SRC-01]. The allocation table itself was not in the retrieved text, so its entry for the band is not read. The FM plan's own statement of the band is used instead (SRC-01). | partly verified — the instrument, not its table |
| IEEE 802.22, named in the bibliography ([cite: STM-590]) | No primary page could be retrieved. The bibliography entry gives only a description, not a title found for this standard. See OQ-06 (closed by force). | unverified; question OQ-06 closed by force in round 1 (FB-1/OQ-06), nothing in this document relies on it |

### Suggested obligations

None suggested. A search for further ANE rules on monitoring or technical verification of FM stations found nothing that could be confirmed and snapshotted, so none is cited.

### Topics with no source

- No normative source identified for a received-power limit. If a regulation applies, include it. (The input records the same: "No listed source sets one" [cite: STM-191]; "None found in the list" [cite: STM-204].)
- No normative source identified for the treatment of personal data. If a regulation applies, include it.
- No normative source identified for how screening measurements may be used as evidence. If a regulation applies, include it.

**Gap notes.** Questions raised: OQ-05 (band and channel width, where the verified plan differs from the input) — closed (answered) in round 1, the plan governs (ENV-05); OQ-06 (IEEE 802.22 unverified) — closed (forced) in round 1. No other gaps identified in normative sources.

## 7. Registered solution suggestions

Kept for a later stage as candidate alternatives. None is a decision and none is part of the problem definition. The person declared the HackRF One receiver mandatory (FB-1/OQ-01); it is therefore recorded in section 4 (ENV-08, ENV-09) and SOL-02 keeps only the choices around it that remain suggestions. SOL-07 and SOL-08 serve the extension to several nodes, which is outside the current scope (OUT-09).

| Id | Suggestion | Where the material names it |
|---|---|---|
| SOL-01 | Software-defined-radio approach to the receiver | "SDR-Based Spectrum Monitoring System" [cite: STM-001]; "SDR spectrum-sensing system" [cite: STM-002] |
| SOL-02 | HackRF One as the receiver (declared mandatory: ENV-08), with its gain chain, fixed-gain starting values and source parameters (these remain suggestions) | "Using HackRF One" [cite: STM-001]; "The system integrates a HackRF One receiver" [cite: STM-005]; [cite: STM-236]; [cite: STM-245]; [cite: STM-249]; [cite: STM-283] |
| SOL-03 | Signal chain: antenna, HackRF One, GNU Radio DSP, measurement writer, time-series database, web dashboard | "Antenna → HackRF One → GNU Radio DSP → measurement writer → time-series DB → web dashboard" [cite: STM-147] |
| SOL-04 | GNU Radio flowgraph streaming over ZMQ | [cite: STM-274]; [cite: STM-281] |
| SOL-05 | A small Python writer service | "A small Python daemon" [cite: STM-446] |
| SOL-06 | InfluxDB 2.x as default time-series store; PostgreSQL/TimescaleDB as alternative | "InfluxDB 2.x is the default" [cite: STM-432]; "PostgreSQL/TimescaleDB is an acceptable alternative" [cite: STM-433] |
| SOL-07 | MQTT/TLS transport to a central collector running InfluxDB and Grafana | [cite: STM-150]; "Sensor nodes forward data to a central collector via MQTT" [cite: STM-482]; "The central instance runs InfluxDB and Grafana" [cite: STM-483] |
| SOL-08 | docker-compose deployment per node | "Each node ships as a docker-compose stack" [cite: STM-488] |
| SOL-09 | NTP (Chrony); GPS PPS or a shared GPSDO for time alignment | [cite: STM-486]; [cite: STM-487] |
| SOL-10 | TCXO, GPSDO or equivalent disciplined frequency reference | "A TCXO, GPSDO, or equivalent disciplined reference" [cite: STM-248] |
| SOL-11 | Cyclostationary (spectral correlation) detection as an upgrade path; optional RDS demodulation for station identification | [cite: STM-385]; [cite: STM-388] |

The facts about the receiver (8-bit resolution, uncalibrated digital power, a crystal of roughly ±20 ppm) are environment conditions, ENV-09.

## 8. Open questions

Ten questions have been raised: seven in the initial pass, closed in round 1 (six answered, one by force); two raised by gap search re-run 1 (OQ-08, OQ-09), closed in round 2; and one raised by re-run 2 (OQ-10), closed in round 3. None is open.

### OQ-01: Is the HackRF One receiver a mandatory constraint of the project, or one candidate among possible receivers?

- **Affected section:** 7 (Registered solution suggestions); if mandatory, also section 4 (hardware facts become environment conditions).
- **Origin:** STM-001 and STM-005 name the receiver in the title and in the system description; no statement says whether the choice is required.
- **Impact:** Ctx 02 cannot know whether receiver options may be compared or whether the hardware is fixed.
- **Type:** precision
- **State:** closed (answered)

The material both names the receiver in its title and describes the objective without it (STM-020).

**Round 1 outcome.** Answer `[cite: FB-1/OQ-01]` (content). Section 4 (ENV-08, ENV-09) and section 7 (SOL-02): the receiver is mandatory.


### OQ-02: How is *low-cost* judged — what cost is counted, in which unit, against what reference, and who bears it?

- **Affected section:** 3 (OBJ-05, SM-05); 4 if a payer must be added.
- **Origin:** STM-021 states *low-cost* with no quantity, unit or reference; no statement names who pays.
- **Impact:** Ctx 01 cannot write a verifiable cost requirement, and Ctx 02 has no criterion to rank options by cost.
- **Type:** information
- **State:** closed (answered)

**Round 1 outcome.** Answer `[cite: FB-1/OQ-02]` (content). Section 3 (OBJ-05, SM-05) and the declared value for Ctx 01. The answer opened OQ-08.


### OQ-03: What must be reproducible — the system at other sites, the validation, or the measurements — and how is that checked?

- **Affected section:** 3 (OBJ-06, SM-06).
- **Origin:** STM-021 and STM-008 use the word *reproducible* without saying what is reproduced.
- **Impact:** Ctx 01 cannot write a verifiable reproducibility requirement.
- **Type:** precision
- **State:** closed (answered)

**Round 1 outcome.** Answer `[cite: FB-1/OQ-03]` (content). Section 3 (OBJ-06, SM-06). The answer opened OQ-09.


### OQ-04: How will it be judged that the system gives the responsible personnel the technical support for compliance assessment that OBJ-07 asks for?

- **Affected section:** 3 (OBJ-07, SM-07).
- **Origin:** STM-152 lists what the system may provide, and STM-002 states the aim; no statement says how delivery of that support is judged.
- **Impact:** Ctx 01 cannot write a verifiable requirement for the main purpose of the system.
- **Type:** information
- **State:** closed (answered)

**Round 1 outcome.** Answer `[cite: FB-1/OQ-04]` (content). Section 3 (OBJ-07, SM-07), section 4 (STK-01) and section 5 (OUT-08).


### OQ-05: Which channel definition governs the per-channel outputs — the input's 200 kHz channels over 87.5-108 MHz, or the FM Technical Plan's channels centred every 100 kHz from 88.1 to 107.9 MHz with 256 kHz necessary bandwidth?

- **Affected section:** 4 (ENV-05) and, through it, the channel set used by every objective.
- **Origin:** "B c = 200 kHz" [cite: STM-172] and "87.5-108MHz" [cite: STM-235], against "de 88 MHz a 108 MHz" [cite: SRC-01], "separadas 100 kHz" [cite: SRC-01] and "Señales Estereofónicas: 256 kHz." [cite: SRC-01].
- **Impact:** Ctx 01 cannot define the frequency range, the channel set or the channel width of the required outputs, and the number of channels depends on it.
- **Type:** precision
- **State:** closed (answered)

The input also states the band of the ANE Manual as 88 MHz to 108 MHz (STM-379), so the input itself uses both values.

**Round 1 outcome.** Answer `[cite: FB-1/OQ-05]` (content). Section 4 (ENV-05) and ASM-05: the FM Technical Plan governs.


### OQ-06: Which standard is meant by the bibliography entry *IEEE 802.22, Sensing methods overview; energy and cyclostationary detection*?

- **Affected section:** 6 (Normative sources).
- **Origin:** "IEEE 802.22, Sensing methods overview; energy and cyclostationary detection" [cite: STM-590] gives a description in place of a title, and no edition; no primary page for the standard could be retrieved to confirm it.
- **Impact:** Ctx 02 cannot cite this reference as a basis when it compares sensing methods.
- **Type:** normative
- **State:** closed (forced)

**Round 1 outcome.** Answer `[cite: FB-1/OQ-06]` (forced). No content changed; the question is not reformulated.


### OQ-07: Who maintains and services the field monitoring nodes and the central repository?

- **Affected section:** 4 (Stakeholders).
- **Origin:** absence: no statements about who maintains the nodes or the repository; STM-258 names only an operator for calibration verification.
- **Impact:** Ctx 01 cannot state maintenance and recovery requirements for OBJ-01 (continuous operation), and Ctx 02 cannot decide between on-site and remote recovery.
- **Type:** information
- **State:** closed (answered)

**Round 1 outcome.** Answer `[cite: FB-1/OQ-07]` (content). Section 4 (STK-08): the ANE maintains the system after delivery.


### OQ-08: Does the cost ceiling the person declared for the *complete equipment* apply to one monitoring node, or to the whole system of nodes including the central repository?

- **Affected section:** 3 (OBJ-05, SM-05).
- **Origin:** the answer [cite: FB-1/OQ-02] states a ceiling for the *complete equipment* without saying what the equipment is counted per; the material wants the system to grow from one sensor to a network: "scalable from one sensor to a network of geographically distributed sensors reporting to a central database" [cite: STM-021].
- **Impact:** Ctx 01 cannot write a verifiable cost requirement, because the ceiling applies to a different quantity in each reading, and Ctx 02 cannot compare options by cost.
- **Type:** precision
- **State:** closed (answered)

**Round 2 outcome.** Answer `[cite: FB-2/OQ-08]` (content). Section 3 (OBJ-05, SM-05, OBJ-04), sections 4 and 5: the equipment is one complete node, and the scope of the current system is one node. The answer changed OBJ-04 and raised OQ-10.

### OQ-09: How is reproducibility of the measurement, the screening and the evidence reports checked — by repeating the processing on the same recorded data, by repeating the measurement at the same site, or by repeating it at another site?

- **Affected section:** 3 (OBJ-06, SM-06).
- **Origin:** the answer [cite: FB-1/OQ-03] says what must be reproducible (the measurement, the screening and the reports) but not what a repeat is compared with; "reproducible validation" [cite: STM-008] does not say either.
- **Impact:** Ctx 01 cannot write a verifiable reproducibility requirement: repeating on the same recorded data and repeating a live measurement call for different tests.
- **Type:** precision
- **State:** closed (answered)

**Round 2 outcome.** Answer `[cite: FB-2/OQ-09]` (content). Section 3 (OBJ-06, SM-06): the check is a repeat at another site; the comparison is a proposal (ASM-07).

### OQ-10: How will it be judged that the architecture of the single node allows more nodes to be added easily in the future?

- **Affected section:** 3 (OBJ-04, SM-04).
- **Origin:** the answer [cite: FB-2/OQ-08] says that more nodes must be easy to incorporate and gives no criterion for the ease; the material's verification of several sensors [cite: STM-509] belongs to the extension that is now outside the current scope.
- **Impact:** Ctx 01 cannot write a verifiable requirement for the openness of the architecture to more nodes, and Ctx 02 has no criterion to compare architectures on it.
- **Type:** information
- **State:** closed (answered)

**Round 3 outcome.** Answer `[cite: FB-3/OQ-10]` (content). Section 3 (OBJ-04, SM-04): the software must allow another node to be added and configured without redoing code.

## 9. Assumptions

| Id | Assumption | Mark | Owner | Closure criterion |
|---|---|---|---|---|
| ASM-01 | The documents zz_Workflow, zV, zX and 00_sdr_sensor_design, which the input names as the owners of lifecycle rules, validity framework, candidate material and definitions ([cite: STM-014]; [cite: STM-043]), were not part of the input; statements that only point to them are not interpreted here. | `[P]` | The person | The person provides them to Ctx 01, or confirms in feedback that Ctx 01 does not need them. Confirmed by the person in round 3 (section 10). |
| ASM-02 | The requirement targets, design decisions, verification procedures and deferred-item register of the input, discarded here as `out of stage`, reach Ctx 01 through the original input document, not through this one. | `[P]` | The person | The person confirms that Ctx 01 receives the original input together with this document. Confirmed by the person in round 3 (section 10). |
| ASM-03 | The regulatory baseline is the state verified on 2026-11-10; the approved baseline freezes the instruments in force on its approval date ([cite: STM-048]). | `[R]` | The person who approves this document | At approval, the amendment state of SRC-01 and SRC-02 is re-checked and its date recorded. |
| ASM-04 | The operator who performs periodic calibration verification belongs to the ANE personnel who operate the system. The answer [cite: FB-1/OQ-07] says that the ANE maintains the system after delivery; it does not say who the calibration operator is. | `[P]` | The person | The person confirms the operator's organisation (it may be answered together with OQ-07). Confirmed by the person in round 3 (section 10). |
| ASM-05 | The values the input gives that depend on the channel definition (the 200 kHz channel width and the 87.5-108 MHz band of [cite: STM-172] and [cite: STM-235], and anything computed from them) are superseded by the answer that adopts the FM Technical Plan. [cite: FB-1/OQ-05] | `[D]` | The person | Ctx 01 takes the channel definition from ENV-05, not from the input requirement table. |
| ASM-06 | The material's multi-node requirements and procedures (scalability verification with at least five sensors [cite: STM-509] and [cite: STM-510]; the milestone of sensors aggregated centrally [cite: STM-576]; the multi-sensor scope item [cite: STM-160]) are outside the current scope. [cite: FB-2/OQ-08] | `[D]` | The person | Ctx 01 treats them as future work, not as requirements of the current system. |
| ASM-07 | Reproducibility is judged by comparing the results of the repeat at another site with the results of the first site, quantity by quantity, in the units of SM-02, SM-03a and SM-03b. | `[P]` | The person | The person confirms the comparison or states another. Confirmed by the person in round 3 (section 10). |

## 10. Feedback log

**Feedback rounds used: 3 of 3.** **Gap search re-runs used: 2 of 2.**

### Round 1

- **Questions presented:** OQ-01 to OQ-07.
- **Answers** (the person's words, as typed, with a short English gloss):
  - FB-1/OQ-01 · content · "Si, es obligatorio" (yes, it is mandatory).
  - FB-1/OQ-02 · content · "no superar un costo de 3200 dolares en el equipo completo, solo el equipo sin contar referencais de caliracion ni lisencias." (not to exceed a cost of 3200 dollars for the complete equipment; only the equipment, not counting calibration references or licences).
  - FB-1/OQ-03 · content · "La medicion y el cribado, debe ser reproducible , aedmas de los resportes que genere como evidencia" (the measurement and the screening must be reproducible, besides the reports it generates as evidence).
  - FB-1/OQ-04 · content · "Es un sistema de alerta temprana, no requeiree la evidenecia qriguros aque se necesitaria ante un juzgado, mas bien es evidencia para el cliete (La ANE), La ane con laevidencia determianra si hacer medidas profesionales y ir a n juzgado." (it is an early-warning system; it does not require the rigorous evidence needed before a court; it is evidence for the client, the ANE, which with the evidence will decide whether to take professional measurements and go to court).
  - FB-1/OQ-05 · content · "Plan tecnico FM" (the FM Technical Plan).
  - FB-1/OQ-06 · forced · "No importa, fuera de alcance, cerrar pregunta." (it does not matter, out of scope, close the question).
  - FB-1/OQ-07 · content · "despuesd eentredado al cliente (La ANE), lo mantendra el cliente" (after delivery to the client, the ANE, the client will maintain it).
- **Modifications requested outside the questions:** none. The person also wrote "Apruebo el documento" (I approve the document). It is recorded, but the document is not approved: the gap search re-run raised two new questions, and a document cannot be approved with an open question. The person did not confirm the proposed assumptions ASM-01, ASM-02 and ASM-04 one by one; they stay `[P]`.
- **Gap search outcome:** re-run 1 of 2 ran. New questions: OQ-08 and OQ-09, each with its origin in an answer of this round. The force-closed OQ-06 was not asked again, and nothing answered was asked again.
- **Verification results:** see the round 1 record below.

### Round 2

- **Questions presented:** OQ-08 and OQ-09 (the questions raised by re-run 1).
- **Answers** (the person's words, as typed, with a short English gloss):
  - FB-2/OQ-08 · content · "Un solo nodo completo, el alcance del sistema actual debe ser solo el diseño e implementacion de un solo nodo, peor con una arquitectura escalable que permita incorporar mas nodos facilmente en el futuro" (one complete node; the scope of the current system must be only the design and implementation of one node, but with a scalable architecture that allows more nodes to be incorporated easily in the future).
  - FB-2/OQ-09 · content · "Repetirla en otro sitio" (repeat it at another site).
- **Modifications requested outside the questions:** the answer to OQ-08 changes the scope: OBJ-04 now concerns the architecture only, the multi-sensor scope item became OUT-09, and the cost ceiling counts one complete node. The person again wrote "Apruebo el Documento" (I approve the document). It is recorded, but the document is not approved: re-run 2 raised OQ-10, which is open. The proposed assumptions ASM-01, ASM-02, ASM-04 and the new ASM-07 are not confirmed one by one; they stay `[P]`.
- **Gap search outcome:** re-run 2 of 2 ran (no further re-run is allowed). One new question: OQ-10, with its origin in FB-2/OQ-08. Nothing answered was asked again, and the force-closed OQ-06 was not asked again.
- **Verification results:** see the round 2 record below.

### Round 3

- **Questions presented:** OQ-10, and the proposed assumptions ASM-01, ASM-02, ASM-04 and ASM-07.
- **Answers** (the person's words, as typed, with a short English gloss):
  - FB-3/OQ-10 · content · "que el sofware del sistema permita agergar otro nodo y configurarlo, sin tener que rehacer codigo." (that the software of the system allows adding another node and configuring it without having to redo code).
  - Assumptions · "Confirmo todos los ASM-0." (I confirm all the assumptions). Taken as confirming ASM-01, ASM-02, ASM-04 and ASM-07, the `[P]` ones; the others were already declared or derived.
- **Modifications requested outside the questions:** none. The person approved the document in rounds 1 and 2 ("Apruebo el documento", "Apruebo el Documento"), and no question is open now.
- **Gap search outcome:** did not run: the limit of two re-runs was reached after round 2, and gap search never runs after round 3.
- **Verification results:** see the round 3 record below.

### Verification record (round 3)

Both verification skills were run again in the same context as the writing (no subagent was launched because none was requested), over the whole document, after the answer of round 3 was incorporated.

| Verification | Verdict | Evidence |
|---|---|---|
| `dp-verify-consistency` part A | **GREEN** | A1 and A2: section 1 is unchanged (597 lines for N = 597, none missing or duplicated, none both classified and discarded). A3: section 5 is unchanged in round 3, so no statement is cited both inside and outside the scope. |
| `dp-verify-citations`, whole document | **GREEN** | Every quoted text was matched literally against its cited statement or source file; every `STM`, `SRC` and `FB` identifier cited exists; `FB-3/OQ-10` matches an entry of this section 10. |
| `dp-verify-consistency` part B (warning) | no warning | The answer adds no number. |
| `dp-verify-consistency` part C | no contradiction | The answer (adding a node without redoing code) was compared with the scope statements (OBJ-04, OUT-09, ASM-06); it fits them. |
| `dp-gap-search` | not run | The limit of two re-runs was reached after round 2. |
| Structural checklist | **PASS** | Eleven sections in order; ten open-question blocks, each with four fields and a state, none open; every objective has a success measure; no threshold in any measure; nine exclusions, each with a reason; neither the problem nor any objective names a solution; counters 3 of 3 and 2 of 2 agree with three log entries and two re-runs. |
| Overall | **GREEN** | No unresolved failure. Zero open questions: the document is approved. |

### Verification record (round 2)

Both verification skills were run again in the same context as the writing (no subagent was launched because none was requested), over the whole document, after the answers of round 2 were incorporated.

| Verification | Verdict | Evidence |
|---|---|---|
| `dp-verify-consistency` part A | **GREEN** | A1: 597 lines for N = 597, none missing, none duplicated (section 1 is unchanged). A2: no statement is both classified and discarded. A3: no statement is cited both inside and outside the scope; nine exclusions (OUT-09 added) and seven in-scope items (IN-04 replaced, IN-07 added). |
| `dp-verify-citations`, whole document | **GREEN** | 124 literal quotes verified against their cited statement or source file (one fewer than in round 1: the rewritten OBJ-04, boundary and scope text dropped quotes the new text no longer uses); 240 citation marks, none pointing to a nonexistent identifier; the nine answer citations `FB-1/OQ-01` to `FB-2/OQ-09` each match an entry of this section 10. The only lines marked `[D]` without a citation are rows of the earlier verification tables that mention the mark. |
| `dp-verify-consistency` part B (warning, does not block) | no warning | No number appears with two values for one subject. The 3200-dollar ceiling has no second value; the five-sensor and two-sensor figures of the input now belong to the multi-sensor extension (ASM-06). |
| `dp-verify-consistency` part C (does not block) | no contradiction | The answers of round 2 were compared with the statements on scope, multi-sensor operation, cost and reproducibility. The input's scope item "multi-sensor aggregation" ([cite: STM-160]), its scalability requirement and its milestone differ from the person's decision that the current system is one node. This is the person's decision on scope, recorded in OUT-09 and ASM-06, not a contradiction: the input describes the extension as a later phase ([cite: STM-148], [cite: STM-150]). |
| `dp-gap-search`, full mode, re-run 2 of 2 | done | One new question, OQ-10, with four fields and an origin in an answer of this round. Not re-asked: the force-closed OQ-06 and everything answered. Considered and not raised: whether the single node includes a central repository (derivable from [cite: STM-148] and [cite: STM-150]; recorded in the boundary and OUT-09), and how reproducibility is compared (set as proposal ASM-07). No further re-run is allowed. |
| Structural checklist | **PASS** | Eleven sections in order; ten open-question blocks, each with four fields and a state; each objective has a success measure or a pending question (OBJ-04, OQ-10); no threshold in any measure (the 3200-dollar value stays outside SM-05); nine exclusions, each with a reason; neither the problem nor any objective names a solution; counters 2 of 3 and 2 of 2 agree with two log entries and two re-runs. |
| Overall | **GREEN** | No unresolved failure; nothing to box at the top. The document is not approved because OQ-10 is open. |

### Verification record (round 1)

Both verification skills were run again in the same context as the writing (no subagent was launched because none was requested), over the whole document, after the answers were incorporated.

| Verification | Verdict | Evidence |
|---|---|---|
| `dp-verify-consistency` part A | **GREEN** | A1: 597 lines for N = 597, none missing, none duplicated (section 1 is unchanged by the answers). A2: no statement is both classified and discarded. A3: no statement is cited both inside and outside the scope; eight exclusions (OUT-08 added from FB-1/OQ-04) and six in-scope items. |
| `dp-verify-citations`, whole document | **GREEN** | 125 literal quotes verified against their cited statement or source file; 218 citation marks, none pointing to a nonexistent identifier; the seven answer citations `FB-1/OQ-01` to `FB-1/OQ-07` each match an entry of this section 10. No line marked `[D]` lacks a citation, apart from the earlier verification table's own mention of the mark. |
| `dp-verify-consistency` part B (warning, does not block) | resolved | The one group of the initial pass (lower edge of the FM band, 87.5 MHz against 88 MHz, and the 200 kHz channel width against the plan's 100 kHz spacing) is now decided by the answer FB-1/OQ-05; the superseded values are recorded in ASM-05. The only new number is the declared cost ceiling, which has no second value. |
| `dp-verify-consistency` part C (does not block) | no contradiction | The answers were compared with the statements on their topics (evidence and legal use, maintenance and delivery, cost, channel definition, receiver). No pair that cannot both be quoted literally was found. The input values superseded by FB-1/OQ-05 are a decision by the person, not a contradiction. |
| `dp-gap-search`, full mode, re-run 1 of 2 | done | Two new questions, OQ-08 and OQ-09, each with four fields and an origin in an answer of this round. Not re-asked: the force-closed OQ-06 and everything answered. Considered and not raised: who bears the cost, who maintains before delivery, and which bandwidth of the plan is used to integrate power (a Ctx 01 requirement). |
| Structural checklist | **PASS** | Eleven sections in order; nine open-question blocks, each with four fields and a state; each objective has a success measure or a pending question (OBJ-06, OQ-09); no threshold in any measure (the 3200-dollar value is kept outside SM-05, as a declared value for Ctx 01); eight exclusions, each with a reason; neither the problem nor any objective names a solution; counters 1 of 3 and 1 of 2 agree with one log entry and one re-run. |
| Overall | **GREEN** | No unresolved failure; nothing to box at the top. The document is not approved because OQ-08 and OQ-09 are open. |

### Verification record (initial presentation)

The two verification skills were run in the same context as the writing, not in an independent one: no subagent was launched because none was requested. The evidence table (each quote copied from its own statement or source file, then matched) was produced by a literal-match script and is kept in working notes, not in this document.

| Step | Verification | Verdict | Evidence |
|---|---|---|---|
| 1 | Recount of `output/intake.md` | **GREEN** | Identifiers STM-001 to STM-597 are consecutive, with no duplicates; the last equals N = 597. The intake text equals the source text once headings, formula placeholders and the figure are set aside, so no sentence was dropped. |
| 1 | `dp-verify-consistency` part A, section 1 | **GREEN** | A1: 597 lines for N = 597, none missing, none duplicated (163 classified, 434 discarded). A2: no statement is both classified and discarded. |
| 2 | `dp-verify-citations`, sections 2 and 3 | **GREEN** | Every quote literal; no threshold in any measure; no technology term in the problem or any objective. |
| 2, 3, 4, 5 | `dp-gap-search`, section mode | done | Candidates carried to section 8: OQ-02, OQ-03, OQ-04 (step 2); OQ-07 (step 3); OQ-05, OQ-06 (step 5). Sections 2 and 5 recorded no gaps beyond the notes written in them. |
| 4 | `dp-verify-consistency` parts A and B, section 5 | **GREEN** | A3: no statement cited both inside and outside the scope. Seven exclusions, each with a reason; six in-scope items, each tracing to an objective. |
| 5 | `dp-verify-citations`, section 6 against `output/sources/SRC-01.md` to `SRC-11.md` | **GREEN** | Every quote of a source found literally in its own snapshot file. |
| 6 | `dp-verify-citations`, whole document | **GREEN** | 114 literal quotes verified against their cited statement or source; 173 citation marks, none pointing to a nonexistent identifier; no line marked `[D]` without a citation. |
| 6 | `dp-verify-consistency` part A, whole document | **GREEN** | As in step 1 and step 4. |
| 6 | `dp-verify-consistency` part B (warnings, do not block) | warning | One group with different values for the same subject: the lower edge of the FM band, 87.5 MHz in the requirement table and the 88 MHz band of the ANE Manual described in the input. It is carried by OQ-05. Other repeated values are different quantities (for example the 5 s scan period of the storage example against the 10 s scan-period requirement; 2 sensors in the milestone table against 5 in the scalability requirement, which the input explains itself). |
| 6 | `dp-verify-consistency` part C (does not block) | no contradiction | Statements were compared by topic; no pair that cannot both be true was found, so no `contradiction` question was raised. |
| 6 | Structural checklist | **PASS** | Eleven sections in order; seven open questions each with four fields and a state; every objective has a measure or a pending question; no threshold in any measure; seven exclusions each with a reason; neither the problem nor any objective names a solution; both counters present and consistent with the empty log. |
| 6 | `dp-gap-search`, full mode (initial pass) | done | Seven questions written to section 8 after removing duplicates; none was dropped for a missing field. |
| — | Overall | **GREEN** | No unresolved failure; nothing to box at the top. |

Web verification of sources (2026-11-10). Primary pages were downloaded and the passages saved verbatim: MinTIC normograma (Resolución 105 de 2020, Resolución 773 de 2023 and the four channel-appendix resolutions), the ANE Manual PDF, the ITU, eCFR, ISO, JCGM, IEC and HackRF pages. IEEE 802.22 could not be reached on a primary page and is recorded as unverified (OQ-06). The CNABF instrument is verified through Resolución 105, but its allocation table was not in the retrieved text.

## 11. Pending decision

**Approved.** After feedback round 3 every question is closed (eight answered, one by forced closure, as logged in section 10), the proposed assumptions are confirmed, both verifications are green, and the person approved the document in rounds 1 and 2 with nothing open since. This document is the input to Ctx 01.
