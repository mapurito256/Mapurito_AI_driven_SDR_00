Total statements: 597

## Chapter 1
## Project Design Document
- STM-001 · SDR-Based Spectrum Monitoring System for FM Broadcast Screening and Compliance Assessment Support Continuous Monitoring of FM Broadcast Using HackRF One
- STM-002 · Abstract. The document defines the end-to-end design of a low-cost, continuously operating SDR spectrum-sensing system for calibrated screening of FM broadcast services and technical support to compliance assessment.
- STM-003 · Its current required measurement outputs are per-channel calibrated received power and occupancy; duty cycle, noise-floor estimates, timing information, and related quality indicators are supporting observables.
- STM-004 · Carrier-frequency error, field strength, occupied bandwidth, adjacent-channel/out-ofband emission, and modulation-related quantities are not current required measurands unless later admitted through a controlled Requirements Baseline revision.
- STM-005 · The system integrates a HackRF One receiver with signal processing, measurement storage, visualization, and monitoring services.
- STM-006 · Project development follows the controlled engineering lifecycle defined in zz\_Workflow : project definition, requirements baselining, architecture and design, build and verification specification, prototype construction, and measured verification.
- STM-007 · Within that lifecycle, the prototype implementation sequence progresses through hardware characterization and calibration, sensor construction, PSD estimation, channel-power integration, adaptive occupancy detection, database logging, dashboard visualization, field validation, and multi-sensor deployment.
- STM-008 · The design emphasizes fixedgain calibrated sensing, quantitative detection and accuracy targets, reproducible validation, operational health monitoring, scalability, and mitigation of practical risks including overload, frequency drift, noise-floor errors, USB failures, and storage growth.
## 1 Introduction
## Lifecycle Role of This Document
- STM-009 · This document is a consolidated engineering source document for the SDR prototype project.
- STM-010 · It contains project-definition context, requirement material, architecture and design decisions, implementation planning, and verification material used by the staged lifecycle defined in zz\_Workflow .
- STM-011 · It does not by itself replace or approve the controlled lifecycle artifacts.
- STM-012 · Where applicable, the authoritative Project Definition Baseline, Requirements Baseline, Architecture and Design Baseline, and Build and Verification Specification are the approved outputs of Ctx 00-Ctx 03, respectively.
- STM-013 · The numbered phases in this document describe the prototype implementation sequence and shall not be interpreted as substitutes for those lifecycle stages or readiness gates.
- STM-014 · Definition ownership. The acquisition capture plan, estimators, occupancy detector, calibration model, and release rule of the two admitted outputs are defined in 00\_sdr\_sensor\_design ; their validity framework is the Admitted-Output Validity Matrix of zV .
- STM-015 · Where any other document of the set restates either of them differently, those owners prevail and the difference is a defect to be corrected.
- STM-016 · These definitions are subject to approval in the corresponding lifecycle baselines.
## Glossary and Document Set
- STM-017 · Each term below has one spelling and one definition site in the document set.
- STM-018 · An alias in brackets is the only other permitted spelling.
- STM-019 · A reference to a document of the set means the revision listed in the second table; a change of revision is recorded there.
## Objective
- STM-020 · Design, build, and field-validate a continuously operating spectrum-sensing sensor that monitors FM broadcast services and records per-channel received power and occupancy over time.
- STM-021 · The system must be low-cost, reproducible, and scalable from one sensor to a network of geographically distributed sensors reporting to a central database.
## Intended User
- STM-022 · The intended user is the Agencia Nacional del Espectro (ANE) of Colombia, with operational use by personnel responsible for FM broadcast spectrum monitoring and technical support to compliance assessment.
## Operational Environment
- STM-023 · The system is intended for continuous field deployment at FM broadcast monitoring sites in Colombia.
- STM-024 · The operational context includes an individual sensing node and subsequent extension to geographically distributed sensing nodes whose measurements are reported to a central repository.
- STM-025 · Monitoring is performed from received RF signals together with site-specific reference information, including applicable FM station assignments and calibration or reference measurements.
## Authoritative Technical and Regulatory Sources
- STM-026 · The regulatory baseline is the Colombian spectrum and FM sound-broadcasting framework administered by the Agencia Nacional del Espectro (ANE).
- STM-027 · The authoritative regulatory sources are the Cuadro Nacional de Atribución de Bandas de Frecuencias (CNABF) and the Plan Técnico Nacional de Radiodifusión Sonora en Frecuencia Modulada (FM), established within Resolución ANE 105 de 2020 and the amendments in force on the approval date of the Ctx 00 Project Definition Baseline [1, 2, 3].
- STM-028 · Supporting technical sources include ITU-R BS.412, ITU-R SM.1268, and the official HackRF One documentation [4, 5, 8].
- STM-029 · IEC 62106 and IEEE 802.22 are supporting references only where their respective RDS or spectrum-sensing content is applicable.
- STM-030 · Every instrument used by the project is recorded in the Regulatory Source List below, which is the only list of regulatory sources in the document set.
- STM-031 · Table 1.1: Terms of the document set.
(table header) | Term | Defined in | Meaning |
- STM-032 · | Project Definition Baseline | zz_Workflow | Approved output of Ctx 00. The spelling 'Problem Baseline' is retired. |
- STM-033 · | Requirements Baseline Admitted output [required measurement output] | zz_Workflow 00 , Table 1.3 | Approved, versioned output of Ctx 01. A measurement output admitted into the Requirements Baseline as required. At present, calibrated channel power P c and released channel state s c only. |
- STM-034 · | Supporting observable | 00 , Table 1.3 | A quantity retained only to validate and interpret the admitted outputs. |
- STM-035 · | Calibration correction C cal | 00 , Phase 0 and Phase 2 | The correction in dB, a function of frequency and declared gain state, applied to the estimated channel power. The spelling C amp is retired. |
- STM-036 · | Duty cycle D c | 00 , Table 1.3 | Supporting statistic of the released states; O T and P occ are retired spellings. |
- STM-037 · | Regulatory Source List | 00 , Regulatory Source List | The only list of regulatory sources in the document set; each entry has six fields. |
- STM-038 · | Candidate measurand | zX | Any quantity described in the set that is not an admitted output. It is not a requirement unless admitted into the Requirements Baseline. |
- STM-039 · | Measurement validity state | zV | The state assigned to one admitted output of a record by the Admitted-Output Validity Matrix; it decides the release of that output. |
- STM-040 · | Admitted-Output Validity Matrix [AOVM, validity matrix] | zV | The controlled table (identifier AOVM-2) that assigns the validity state and the consequence of each flag for each admitted output. |
- STM-041 · | Optional future assurance proposal | zV , source-role statement | The Compliance-Grade, Conditional Compliance-Grade, MQR and MCC framework with its certification, registry, certificate-validity, renewal, revocation, independent-qualification and formal-decision provisions. Measurement validity states and the Admitted-Output Validity Matrix are not part of it. |
- STM-042 · Table 1.2: Documents of the set and the revision each reference means.
(table header) | Document | Short form | Role | Rev. |
- STM-043 · | 00_sdr_sensor_design | 00 | Owner of the definitions of the two admitted outputs | A |
- STM-044 · | zV_AdmittedOutputValidity_ SpectrumSensingFM0 | zV | Owner of the validity framework of the admitted outputs | A |
- STM-045 · | zX_CandidateFuture_ SpectrumSensingFM0 | zX | Supporting guidance, candidate procedures, future assurance proposals, restatements of 00; binds nothing | A |
- STM-046 · | zz_Workflow | - | Lifecycle, baselines, change control | H6 D4 |
## Regulatory Source Version Rule
- STM-047 · Each authoritative regulatory source used by the project shall be recorded by issuing authority, instrument or resolution identifier, applicable version or amendment state, effective date, the clauses used, the measurand or requirement it governs, and whether those clauses were read from the published text (Regulatory Source List).
- STM-048 · The approved Ctx 00 Project Definition Baseline freezes the regulatory baseline using the instruments in force on its approval date.
- STM-049 · A subsequent change to an authoritative regulatory source requires controlled reassessment of the Project Definition Baseline and any affected downstream requirements.
## Regulatory Source List
- STM-050 · The entries below are the Regulatory Source List required by the Ctx 00 Project Definition Baseline of zz\_Workflow .
- STM-051 · It names every instrument that sets a limit, tolerance, or measurement method for the assessed emissions, or that governs how a measured value is expressed or relied on as evidence, with six fields for each entry.
- STM-052 · Other documents of the set point to this list and keep no list of their own.
- STM-053 · IEC 62106, IEEE 802.22 and the HackRF One documentation are technical references: they set no limit, tolerance, or method for the assessed emissions and do not govern how a value is relied on, so they are not entries.
- STM-054 · The list is a draft until the editions in force on the approval date are recorded and a person has compared the clauses with the published text; the last field of each entry states what has been read.
(table header) | RSL-1 Issuing body | Agencia Nacional del Espectro (ANE), Colombia |
- STM-055 · | Identifier | Anexo 2, Plan Técnico Nacional de Radiodifusión Sonora en Frecuencia Modulada (FM), of Resolución ANE 105 de 2020, as adopted by Resolución ANE 463 de 2020 and amended [2, 9] |
- STM-056 · | Edition or date applied | The text in force on the approval date of the Ctx 00 Project Definition Baseline, to be recorded then. Amendments consulted for this draft: Resoluciones 147/2022, 420/2022, 742/2023, 111/2026, 377/2026, 406/2026 and 581/2026. |
- STM-057 · | Clauses used | 5.1.1 (frequency tolerance); 5.1.2 and 3.42 (maximum devia- tion); 5.1.5 and 5.2.6 (necessary bandwidth, emission class); 5.1.4.1 and 5.1.4.2 (out-of-band and spurious emissions); 3.31 and 5.1.8.1 (minimum usable field strength, ERP classes). |
- STM-058 · | Measurand or requirement governed | Carrier frequency and error, frequency deviation and occupied bandwidth (excluded); field strength at the measurement point and out-of-band and spurious emissions (outside the system boundary); records in Table 1.4. The ERP classes govern the transmitter, not received power, and are not a measurand of this system. |
- STM-059 · | Read from pub- lished text | Partly: numerals up to 6.5.5 of the text adopted by Resolución 463 de 2020, and the amendments listed, were read through an extraction tool; numerals 7 to 12 and the Apéndices were not read; not yet compared by a person with the Annex as published by ANE. |
- STM-060 · | RSL-2 | |
- STM-061 · | Issuing body | ANE, Colombia |
- STM-062 · | Identifier | Apéndice A (channel assignments) of the Anexo 2 of RSL-1, as modified |
- STM-063 · | Edition or date applied | In force on the approval date, to be recorded then. Resolu- ciones 147/2022, 111/2026, 377/2026 and 581/2026 modify channel data only. |
- STM-064 · | Clauses used | Per-channel assignment record (frequency, class, power, service area, channel state). |
- STM-065 · | Measurand or requirement governed | Channel occupancy and emission presence: s c is compared with the assignment of the channel (Phase 4 alerts; the site- specific station-assignment reference of this document records the assignments of the monitored site). The assignment list is not a limit, tolerance, or method; it is listed by a recorded choice. |
- STM-066 · | Read from pub- lished text | No: the Apéndices were not on the pages read. |
## RSL-3
- STM-067 · Issuing body
- STM-068 · Identifier
- STM-069 · Edition or date applied As amended and in force on the approval date, to be recorded then.
- STM-070 · Clauses used
- STM-071 · Measurand or requirement Resolución No. 105 de 2020 (body), art. 1.5.1, as amended [1]
- STM-072 · 1.5.1 (the national technical plans are part of the CNABF).
- STM-073 · None: frames RSL-1, RSL-2 and RSL-8 and sets no limit.
- STM-074 · governed ANE, Colombia
- STM-075 · Read from pubPartly.
- STM-076 · lished text
## RSL-4
- STM-077 · Issuing body Identifier
- STM-078 · Edition or date applied
- STM-079 · Clauses used
- STM-080 · Measurand or requirement governed Resolución No. 773 de 2023 (exposure to electromagnetic fields) [10]
- STM-081 · ANE, Colombia
- STM-082 · 31 October 2023.
- STM-083 · Numeral 2 (reference levels, Table 1); numeral 3.4 (measurement method).
- STM-084 · Field strength or exposure at the measurement point, if the resolution applies to FM broadcast (not confirmed): outside the system boundary (Table 1.4).
- STM-085 · Read from published text Partly: Table 1 was not readable; applicability to FM broadcast is not confirmed.
## RSL-5
- STM-086 · Issuing body
- STM-087 · Identifier
## Edition or date applied
- STM-088 · Clauses used
- STM-089 · Measurand or requirement governed Recommendation SM.1268-5, method of measuring the maximum frequency deviation of FM broadcast emissions at monitoring stations [5]
- STM-090 · International Telecommunication Union, Radiocommunication Sector (ITU-R)
- STM-091 · 21 August 2019.
- STM-092 · The whole recommendation (a method).
- STM-093 · ble 1.4).
- STM-094 · Measurement method for frequency deviation (excluded; Ta-
- STM-095 · Read from published text Title and status only.
## RSL-6
## Issuing body Identifier
## Edition or date applied
- STM-096 · Clauses used ITU-R
- STM-097 · December 1998.
- STM-098 · Recommendation BS.412-9, planning standards for terrestrial FM sound broadcasting at VHF [4]
- STM-099 · None identified.
- STM-100 · Measurand or requirement None: planning reference; no limit of this recommendation is used.
- STM-101 · governed
- STM-102 · Read from published text Title and status only.
## RSL-7
## Issuing body Identifier
## Edition or date applied
- STM-103 · Clauses used
- STM-104 · Measurand or requirement governed United States Federal Communications Commission (FCC) 47 CFR §73.1545(b), carrier frequency departure tolerances [11]
- STM-105 · Current edition of the eCFR, date to be recorded.
- STM-106 · Paragraph (b)(1).
- STM-107 · None in Colombia: comparative reference for the carrierfrequency tolerance only.
- STM-108 · Read from pubParagraph (b) read.
- STM-109 · lished text
## RSL-8
- STM-110 · Issuing body
- STM-111 · Identifier
- STM-112 · Edition or date applied
- STM-113 · Clauses used
- STM-114 · Measurand requirement governed
- STM-115 · Read from pubNo.
- STM-116 · lished text or Requirement FRQ-001 (frequency range 87.5-108 MHz).
- STM-117 · ANE, Colombia
- STM-118 · Edition applicable to 87.5-108 MHz not retrieved.
- STM-119 · Cuadro Nacional de Atribución de Bandas de Frecuencias (CNABF) [3]
- STM-120 · Not retrieved.
## RSL-9
- STM-121 · Issuing body
- STM-122 · Identifier
- STM-123 · Edition or date applied
- STM-124 · Clauses used
- STM-125 · Measurand requirement governed
- STM-126 · Read or Requirement OCC-002 (the 10 dB margin, selected within the 8 dB to 12 dB range of the Manual by analogy; not an FM limit).
- STM-127 · from pub- lished text Manual de Gestión Nacional del Espectro Radioeléctrico, Título V, Monitoreo del Espectro Radioeléctrico [12]
- STM-128 · ANE, Colombia
- STM-129 · Edition not recorded.
- STM-130 · Sec. 3.3.3.4.5, Configuración del umbral.
- STM-131 · No: cited as quoted in the Released-channel-state paragraph; not read in this review.
(table header) | RSL-10 | |
- STM-132 · | Issuing body | ISO and IEC |
- STM-133 · | Identifier | ISO/IEC 17025, general requirements for the competence of testing and calibration laboratories [13] |
- STM-134 · | Edition or date applied | Edition not recorded. |
- STM-135 · | Clauses used | None used yet; supporting reference for traceability and un- certainty methods. Accreditation is not required. |
- STM-136 · | Measurand or requirement governed | Requirement PWR-001, as a supporting reference for the trace- ability of the calibration reference source. |
- STM-137 · | Read from pub- lished text | No. |
## RSL-11
- STM-138 · Issuing body
- STM-139 · Identifier
- STM-140 · Edition or date applied
- STM-141 · Clauses used
- STM-142 · Measurand or requirement governed Joint Committee for Guides in Metrology (JCGM) JCGM 100:2008, Evaluation of measurement data - Guide to the expression of uncertainty in measurement [14] 2008.
- STM-143 · Clause 6 (expanded uncertainty and coverage factor).
- STM-144 · Requirement PWR-001 and the OCC-001 reporting: how the expanded uncertainty U c and its coverage factor are expressed.
- STM-145 · Read from published text No: the clause number is not from a reading in this review.
## System Overview
- STM-146 · The sensor chain is:
- STM-147 · Antenna → HackRF One → GNU Radio DSP → measurement writer → time-series DB → web dashboard
- STM-148 · Figure 1.1 shows the end-to-end architecture for both the single-sensor (Phases 0-5) and multi-sensor (Phase 6) configurations.
- STM-149 · Figure 1.1: End-to-end architecture. Top: single-sensor configuration (Phases 0-5).
- STM-150 · Bottom: multi-sensor extension (Phase 6); distributed sensors publish over MQTT/TLS to a central collector that feeds the shared time-series database and dashboards.
[figure image omitted: embedded data URI, source line 303]
## Scope
- STM-151 · Authoritative Project Boundary - Current Scope. The project is limited to calibrated screening and technical support to compliance assessment.
- STM-152 · The system may provide calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts, and other technical evidence to support review by the responsible regulatory personnel.
- STM-153 · It shall not independently establish formal regulatory compliance or non-compliance.
- STM-154 · The complete Compliance-Grade / Conditional Compliance-Grade / MQR / MCC qualification framework is not required by the current project scope and shall not be incorporated as a system requirement.
- STM-155 · References to that framework in supporting technical sources shall be treated as design or assurance proposals outside the current Requirements Baseline unless a future documented stakeholder-approved scope change explicitly introduces formal compliance-grade measurement certification.
- STM-156 · Calibration, traceability, uncertainty or quality characterization, acquisition integrity, measurement-validity checks, hardware limitations, and reviewable technical evidence remain applicable where source-supported and necessary for screening/support.
- STM-157 · This boundary does not establish any new operational facts or approve additional measurands.
- STM-158 · Requirements-Admission Rule. Where supporting technical sources specify differing acquisition configurations, gain strategies, calibration procedures, hardware-capability claims, or additional measurands, those statements remain non-normative candidate evidence until explicitly admitted into the versioned Requirements Baseline.
- STM-159 · The current baseline shall define only the minimum controls necessary for FM channel occupancy and calibrated received-power screening and shall not inherit additional measurands, certification mechanisms, or implementation-specific controls solely because they appear in a supporting source.
- STM-160 · In scope: sensing and logging of FM broadcast occupancy and power; calibration against references; web visualization; multi-sensor aggregation.
- STM-161 · Out of scope (v1): demodulation/recording of audio content, transmitter geolocation, real-time regulatory enforcement actions.
## 2 Phase 0 - Requirements, Measurand Definition, and Calibration
## Measurand Definition
- STM-162 · The current required measurement outputs are defined per FM channel c with centre frequency f c and channel bandwidth B c .
- STM-163 · Supporting observables are retained only to validate and interpret those outputs: The duty cycle is evaluated over a declared reporting interval of full-band scans, each contributing one released state s c per channel.
- STM-164 · With N Occ ( c ), N Free ( c ) and N Unc ( c ) the numbers of scans of the interval in which s c is Occupied, Free and Uncertain,
[formula placeholder, source line 324]
- STM-165 · and U c , the fraction of Uncertain scans, shall be reported with D c .
- STM-166 · Uncertain scans are counted as neither Occupied nor Free.
- STM-167 · The record retains the three counts, the reporting interval, and the identifiers of the detector configuration and of the validitymatrix revision in force.
- STM-168 · D c and U c are statistics of the released states and do not replace s c .
- STM-169 · When N Occ ( c ) + N Free ( c ) = 0 in an interval, D c is not defined and is not reported for it, and the alert rule that reads the duty cycle has no input from that interval. This is the only definition of the occupancy statistic in the document set: the names O T and P occ used in zX are retired and denote D c .
- STM-170 · Table 1.4 records, for each measurand class considered, whether it is adopted, excluded, or outside the system boundary, and the Regulatory Source List entry on which the record rests.
- STM-171 · Table 1.3: Current measurement outputs and supporting observables.
(table header) | Quantity | Symbol | Unit | Role / definition |
- STM-172 · | Calibrated channel power | P c | dBm | Required output; integrated power over B c = 200 kHz, by the estimator of Phase 2 (Channel power integration) |
- STM-173 · | Released channel state | s c | enumerated | Required output; Occupied / Free / Uncertain per OCC-002 |
- STM-174 · | Detector decision | o c | boolean | Supporting; documented detection rule applied to P c |
- STM-175 · | Noise floor | P nf,c | dBm in B c | Supporting observable for threshold, release, and quality assessment |
- STM-176 · | Duty cycle | D c | % | Supporting statistic over a reporting interval, defined below; it is not an output |
- STM-177 · | Full-band scan timestamp | t | UTC | Supporting acquisition metadata; start of scan, ms resolution |
- STM-178 · | Validity states of the channel | q c | enumerated pair | Supporting quality metadata: the pair ( validity_state_occ , validity_state_pwr ) of the Admitted-Output Validity Matrix of zV , stored with validity_flags ; the release of s c and P c is decided from the pair |
- STM-179 · Output Package. Each required output is delivered as a package: the value, its uncertainty, the limit that applies or the recorded absence of one, the comparison with that limit, and the record fields that carry them.
- STM-180 · Table 1.5 traces each element to the section that produces it and the field that stores it.
- STM-181 · The package is defined only here; zV assigns the validity states it uses, and zX holds candidate and future guidance for other measurands.
- STM-182 · Uncertainty of P c . U P,c = U cal + r c .
- STM-183 · U cal is the half-width verified for P c under PWR-001 (Phase 2, Power accuracy); until it is verified, or when u ver of the verification source is not below the verified value (Power Calibration), the provisional 3 dB design target stands in for it, and power\_unc\_basis records TARGET instead of VERIFIED .
- STM-184 · The image term is r c = 10log 10 ( 1 + 10 ( P img ,c - P c ) / 10 ) when IMAGE\_SUSPECT is active or the image test is not evaluated, except when CAL\_INVALID is active, with P img ,c the expected image residual of the capture-plan rules, and r c = 0 otherwise.
- STM-185 · The linear sum is a conservative provisional choice.
- STM-186 · A QUALIFIED power value proceeds to the comparison with r c in U P,c ; other qualifying flags are carried in validity\_flags .
- STM-187 · The uncertainty of s c is carried by the state Uncertain and by the statistic U c defined above.
- STM-188 · Limit. A limit applies to P c only when it is stated in the quantity of P c : received channel power in B c , in dBm at the receiver reference plane, with a direction.
- STM-189 · A limit stated in another quantity (ERP, EIRP, field strength) applies to that quantity and not to P c (Table 1.4).
- STM-190 · The limit is a versioned configuration parameter that carries the identifier of its source; no value is built into the design.
- STM-191 · No listed source sets one, so the three limit fields are absent and the comparison is NOT\_CONFIGURED .
- STM-192 · If the closure of DI-10 finds no source, the output remains a value with no limit by a recorded reviewer decision.
- STM-193 · Comparison of P c . The state is assigned in this order.
- STM-194 · (1) If the power validity state is INVALID or NOT\_EVALUABLE , the state is ASSESSMENT\_UNAVAILABLE and the value is not released.
- STM-195 · (2) If no limit is configured, the state is NOT\_CONFIGURED .
- STM-196 · (3) Otherwise, with P c and T in dBm and U P,c in dB, for an UPPER limit
- STM-197 · Table 1.4: Measurand classes and their records.
(table header) | Class | Record | Entry and clauses | Reason |
- STM-198 · | Carrier frequency and frequency error | Excluded | RSL-1, 5.1.1 ( ± 2kHz) | Not adopted: the current scope is calibrated screening of occupancy and received power, and the baseline has no frequency reference (Frequency-reference characterization). |
- STM-199 · | Frequency deviation | Excluded | RSL-1, 5.1.2 and 3.42 ( ± 75 kHz); RSL-5 as method | Not adopted: outside the current scope. |
- STM-200 · | Occupied bandwidth | Excluded | RSL-1, 5.1.5 and 5.2.6 | Not adopted: outside the current scope. |
- STM-201 · | Field strength at the measurement point | Outside the system boundary | RSL-1, 3.31 and 5.1.8.1 (66 dB µ V/m); RSL-4, numerals 2 and 3.4, if it applies to FM | The baseline has no antenna-factor characterization or field-strength calibration (Candidate future field-strength estimation); RSL-4 prescribes a calibrated RMS probe and a multi-point layout. |
- STM-202 · | Out-of-band and spurious emissions | Outside the system boundary | RSL-1, 5.1.4.1 (25dB, 120-240kHz) and 5.1.4.2 (35dB, 240-600 kHz; 43 +10log P beyond) | The far limit exceeds the dynamic range the baseline receiver can demonstrate (about 48dB for the 8-bit converter); the near limits are not adopted and have not been assessed against the receiver. |
- STM-203 · | Channel occupancy and emission presence | Adopted: output s c | RSL-2 (assignment record) | s c is compared with the assignment of the channel; see RSL-2 for the basis of the entry. |
- STM-204 · | Calibrated received power (not a class of the engine list) | Admitted output; no governing entry | None found in the list | No listed entry sets a limit, tolerance, or method for received channel power at the monitoring point, so P c is not a compliance-relevant measurand. The source, value, and direction of any threshold for it is item DI-10 of the deferred-item register; the comparison state is NOT_CONFIGURED until it closes (Output Package). |
- STM-205 · Table 1.5: Output package: elements, producers, and fields.
(table header) | Element | Definition | Produced in | Field |
- STM-206 · | Power value | P c in dBm at the receiver reference plane | Phase 2, Channel power integration | power_dbm |
- STM-207 · | Power uncertainty | U P,c , half-width in dB, with its basis | This paragraph | power_unc_db , power_unc_basis |
- STM-208 · | Power limit | T in dBm at the same plane, direction UPPER or LOWER , source identifier; absent while no limit is configured | This paragraph; configuration | limit_dbm , limit_dir , limit_source |
- STM-209 · | Power comparison | One of five states | This paragraph | power_comparison |
- STM-210 · | Occupancy output | s c | Phase 2, Released channel state | state |
- STM-211 · | Assignment | Entry of the site-specific station-assignment reference for the channel | Station- assignment reference | assigned (bool) |
- STM-212 · | Occupancy comparison | One of four states | This paragraph | occupancy_comparison |
- STM-213 · | Validity states | Occupancy and power | zV | validity_state_occ , validity_state_pwr |
[formula placeholder, source line 373]
- STM-214 · and for a LOWER limit WITHIN\_LIMIT when P c - U P,c ≥ T , OUTSIDE\_LIMIT when P c + U P,c &lt; T , and INDETERMINATE otherwise.
- STM-215 · The states INDETERMINATE , NOT\_CONFIGURED and ASSESSMENT\_UNAVAILABLE are never converted to WITHIN\_LIMIT or OUTSIDE\_LIMIT by averaging, rounding, a small interval, or a default, and NOT\_CONFIGURED is never displayed or counted as WITHIN\_LIMIT ; a state changes only through the result of a later scan.
- STM-216 · These states are screening observations for personnel review and are not compliance determinations.
- STM-217 · INDETERMINATE is distinct from the occupancy state Uncertain and from the formal decision states of the optional future framework in zX .
- STM-218 · Comparison of s c . Each scan compares the released state with the assignment reference:
(table header) | s c | Assigned | occupancy_comparison |
- STM-219 · | Occupied | yes | CONSISTENT |
- STM-220 · | Occupied | no | UNASSIGNED_OCCUPIED |
- STM-221 · | Free | yes | ASSIGNED_FREE |
- STM-222 · | Free | no | CONSISTENT |
- STM-223 · | Uncertain | either | INDETERMINATE |
- STM-224 · An Uncertain state is never counted as CONSISTENT or ASSIGNED\_FREE .
- STM-225 · Screening and alert rules. The screening rules of this system are the two comparisons above.
- STM-226 · Its alert rules are those of Phase 4 (Alerting Rules), which read the fields of this package.
- STM-227 · No other screening or alert rule is adopted for the admitted outputs; a rule that compares P c with a limit is added only when DI-10 closes.
- STM-228 · Table 1.6 summarizes the top-level requirement material carried by this design document.
- STM-229 · These targets characterize screening/support performance; meeting them does not certify regulatory compliance.
- STM-230 · Their normative status is governed by the approved Requirements Baseline and its controlling Project Definition Baseline; this document does not independently admit, approve, or revise a requirement.
- STM-231 · Requirement identifiers shall match those of the approved Requirements Baseline.
- STM-232 · They are distinct from the R0-R3 change-control connectors of zz\_Workflow , and the bare form R n shall not be used for requirements.
- STM-233 · Verification procedures and open-item status are mapped in Table 1.9.
- STM-234 · Table 1.6: Top-level requirements.
(table header) | ID | Requirement | Target |
- STM-235 · | FRQ-001 SCN-001 OCC-001 OCC-002 PWR-001 MAP-001 AVL-001 SCL-001 | Frequency range Full-band scan period Occupancy detection Free-state release guardrail Absolute power accuracy Channel-frequency mapping Uptime Scalability | 87.5-108MHz ≤ 10 s P fa ≤ 5%, P d ≥ 95% at SNR ≥ 0 dB Sensitivity margin ≥ 10dB (Section 4) ± 3 dB (provisional design target, post-calibration) integrity ± 5kHz at 100 MHz (supporting acquisition criterio ≥ 95% over a 30-day run ≥ 5 sensors feeding |
## HackRF One Hardware Characterization
- STM-236 · Gain chain: The HackRF receiver path provides three digitally controlled gain stages: RF amplifier (AMP, 0/14 dB, fixed step), LNA (0-40 dB, 8 dB steps), and VGA (062 dB, 2 dB steps).
- STM-237 · The current calibrated-screening baseline uses declared fi xed gains.
- STM-238 · Individual gain settings and amplifier state shall be recorded with each acquisition, and clipping/integrity checks remain mandatory because a fixed gain value alone does not demonstrate valid acquisition.
- STM-239 · AGC is not part of the current baseline; it may be evaluated as an alternative only after separate validation and explicit admission into the Requirements Baseline.
- STM-240 · Recommended starting point for a moderate-signal urban/rooftop site: RF amp off (0 dB), LNA = 16 dB, VGA = 20 dB, then adjust per site using the overload checks in Section 10.
- STM-241 · Noise figure and dynamic range: The noise figure is estimated in bench tests using the gain method :
[formula placeholder, source line 405]
- STM-242 · where P n, out is the measured output noise power with the input terminated in 50 ohm, B the measurement bandwidth, and G total the total applied gain.
- STM-243 · The usable dynamic range and compression behavior shall be characterized empirically for the deployed gain configuration.
- STM-244 · No universal 60 dB dynamic-range requirement is imposed by the current baseline; adequacy is established by validation of the admitted occupancy and calibrated-power outputs under the intended signal environment.
- STM-245 · Frequency-reference characterization. The stock crystal is specified at roughly ± 20 ppm; at 100 MHz this is up to ± 2 kHz.
- STM-246 · For the current occupancy/power baseline, the frequency-reference state and any correction needed to preserve channelfrequency mapping shall be recorded per device.
- STM-247 · Carrier-frequency error is not a current required measurand.
- STM-248 · A TCXO, GPSDO, or equivalent disciplined reference becomes mandatory only if a later admitted measurement objective requires accuracy or stability that cannot be demonstrated with the baseline reference/verification method.
- STM-249 · Power Calibration: HackRF reports uncalibrated digital power; calibrated receivedpower screening therefore requires an amplitude-correction model tied to a defined receiver reference plane and to the active fixed-gain configuration.
- STM-250 · The correction is written C cal ( f, g ), in dB, where g denotes the declared gain state (gain stages and amplifier state); this is the only name used for it in the document set.
- STM-251 · It is applied in the estimator of Phase 2 (Channel power integration), which is the single definition of P c .
- STM-252 · The correction shall be established at enough frequencies and gain conditions to demonstrate the required power accuracy over the operating band; using at least five frequencies is a reference implementation, not a universal requirement.
- STM-253 · The calibration record identifier, applicable hardware/firmware configuration, reference plane, reference source, and validity state shall be retained.
- STM-254 · The correction shall be established against a signal source or power meter whose level at the receiver reference plane is traceable to a national or international standard, and its identifier, calibration date, and uncertainty are recorded in the calibration record.
- STM-255 · This calibration reference shall not be the T3 reference used to verify PWR-001 (Phase 2): the two shall be different instruments with independent traceability, and PWR-001 is not verified when they coincide.
- STM-256 · The identity of the traceable source is item DI-09 of the deferred-item register.
- STM-257 · Periodic verification compares the calibrated power P c (by the estimator of Phase 2) of a continuous-wave source of known level at the receiver reference plane, placed at the centre of a channel, with that level.
- STM-258 · The operator performs it, on the bench or in place, at the active gain state and at intervals not exceeding the declared interval T ver (item DI-09), with at least one verified frequency inside the served span of each capture that uses the record.
- STM-259 · The capture of a verification is diagnostic: it is made outside the scan plan while the scan is stopped, carries a verification identifier in its capture metadata, writes no admitted-output record, and is exempt from CAL\_INVALID ; a capture without the identifier is never exempt.
- STM-260 · Every verification, passed or not, is retained in an append-only log of the calibration record with its time, capture, gain state, frequency, source identifier, known level, u ver , U cal in force, r ver and outcome.
- STM-261 · The verification residual r ver , in dB, is the calibrated power minus the known level.
- STM-262 · Let U cal be the calibration term of U P,c in force (Uncertainty of P c ) and u ver the uncertainty of the known level at the reference plane in that verification, including the repeatability of the reading; the source may be the calibration source or another.
- STM-263 · A verification at a frequency counts for every capture whose served span contains it and is logged against each; the verified frequencies of a capture are those declared for it in the record, at least one in a channel that it serves, outside the
- STM-264 · DC guard. A verification with u ver ≥ U cal cannot demonstrate the correction and counts as not performed.
- STM-265 · The active correction can no longer be demonstrated when | r ver | &gt; U cal - u ver at a verified frequency, or when no verification that passes this criterion has been performed within T ver before the start of the scan, counted from the first passing verification of the record or from the last such verification, separately for each capture and gain state; CAL\_INVALID is then raised for the captures whose served span contains a failing frequency or, for a lapse, whose interval has expired, and calibrated-power reporting is not evaluable ( zV ).
- STM-266 · A record that declares no T ver , or a verification that states no u ver , cannot show that the correction is verified, and CAL\_INVALID is raised.
- STM-267 · It clears when a valid record is activated after verification or, for a drift or a lapse, when a verification that passes the criterion is performed at every frequency that failed (for a lapse, at the verified frequencies of the capture); the absence of an active valid correction clears only by the activation of a valid record, and the flag clears when no cause remains.
- STM-268 · A record is activated only at a scan boundary and after its plan check, which rejects the activation if it fails; a candidate record is applied by the verification capture only.
- STM-269 · A verification interrupts the scan; it is announced by a health point with the state verification, which suppresses the sensor-offline alert, and it counts as downtime for AVL-001.
- STM-270 · A record applies only to the hardware and firmware configuration stated in it, and any other configuration has no active valid record.
- STM-271 · Candidate future field-strength estimation - outside current baseline: If field strength is later admitted as a required measurand, a calibrated antenna factor AF ( f ) for the monitoring antenna may support:
[formula placeholder, source line 416]
- STM-272 · since a 0 dBm signal in a 50 ohm system corresponds to 107 dB µ V.
- STM-273 · AF ( f ) is taken from the antenna datasheet or measured in an open-area test against a reference field.
## 3 Phase 1 - Sensor Build (HackRF One + GNU Radio)
- STM-274 · Flowgraph. A capture-based flowgraph acquires a validated instantaneous bandwidth per capture; channel selection, filtering, and power integration happen in the DSP stage (Phase 2).
- STM-275 · The sample rate is a declared deployment parameter and shall be validated for sustained operation on the actual SDR/host configuration, including acceptable sampleloss and host-buffer-overrun performance.
- STM-276 · Figure 1.2 shows the block topology. Table 1.7 gives the current baseline and a non-normative 20 MS/s coverage example.
- STM-277 · The number of captures and their centre frequencies shall be derived from the validated usable span while covering 87.5-108 MHz with the required margin.
- STM-278 · If sustained 20 MS/s operation is demonstrated, the 93/103 MHz two-capture arrangement remains a permitted reference implementation only if it also satisfies the capture-plan rules below; otherwise additional captures may be used.
- STM-279 · Capture-plan rules. The admitted outputs are produced from these wideband captures; the offset-tuned single-target acquisition of zX is the reference for the candidate GNU Radio flowgraph (Phase 1)
- STM-280 · Figure 1.2: Phase 1 capture-based flowgraph block topology.
- STM-281 · The thin GNU Radio flowgraph (dashed) acquires a validated instantaneous bandwidth per capture and streams IQ over ZMQ; channel selection, filtering, and power integration run in the writer DSP stage (Phase 2).
[figure image omitted: embedded data URI, source line 428]
- STM-282 · Table 1.7: HackRF source parameters (Phase 1).
(table header) | Parameter | Value | Note |
- STM-283 · | Sample rate | Validated deployment value | 20 MS/s is a candidate hardware settin |
- STM-284 · | Capture centres | Derived from validated usable span | 93/103 MHz example must also satisfy |
- STM-285 · | Baseband filter | Consistent with validated sample rate/span | Must preserve required FM analysis re |
- STM-286 · | LNA gain | 16dB starting point | Fixed, site-tunable, explicitly logged |
- STM-287 · | VGA gain | 20dB starting point | Fixed, site-tunable, explicitly logged |
- STM-288 · | RF amp | Off (0 dB) starting point | Enable only after overload/linearity val |
- STM-289 · carrier-frequency procedure only.
- STM-290 · The validated usable span of capture j is the range of offsets [ - a j , + b j ] about f LO ,j stated in the active calibration record, and its served span is the corresponding frequency range.
- STM-291 · Each capture j has a DC guard of declared width W DC centred at its LO frequency f LO ,j , and an I/Q image map f ↦→ 2 f LO ,j - f .
- STM-292 · A channel is served by capture j only when its allocation f c ± 100 kHz lies inside the validated usable span and does not intersect the DC guard, and the image of the allocation, 2 f LO ,j - f c ± 100 kHz, also lies inside the validated usable span; serving is a property of the capture plan and does not depend on the signals present.
- STM-293 · The plan assigns each channel of FRQ-001 to exactly one capture that serves it, the home capture of the channel; the channel is evaluated, and enters the vacant set, in that capture only.
- STM-294 · Image contamination of channel c in its home capture j means that the expected image residual P img ,c = P c ′ - IRR j ( f c ′ - f LO ,j ), from the spectral content at the image location f c ′ = 2 f LO ,j - f c , whether or not it lies in a channel of FRQ-001 (its estimate P c ′ is the uncorrected band power over B c centred at f c ′ in the spectrum of capture j itself, before any validity gating, plus C cal ( f c , g ) of the home channel, so that no correction is extrapolated outside the calibrated band), exceeds P nf,c - ∆ img ; it is a condition of one scan, raised as IMAGE\_SUSPECT , and not a property of the plan.
- STM-295 · The test is not evaluated, and IMAGE\_SUSPECT is not raised, when the capture floor is not established ( |V j | &lt; V min , which includes an empty set, so that P nf,c is undefined) or CAL\_INVALID is active; the matrix then gives the power value at least the state QUALIFIED through the flag that left the floor unestablished ( zV ), and, when the floor is unestablished, the image term r c of its uncertainty is still evaluated (not when CAL\_INVALID is active, the power value being NOT\_EVALUABLE then).
- STM-296 · IRR j is the image-rejection ratio after I/Q correction, characterized across the usable span for the declared gain state and stored in the calibration record; between characterized offsets the lower of the two neighbouring values is taken; before item DI-02 closes the calibration record declares IRR j , and a capture for which it declares none serves no channel; zX supplies no bound.
- STM-297 · A channel that the plan assigns to a capture that does not serve it for the reason of the span or of the image is a plan failure, checked at the start of each scan ( CONFIG\_INVALID ) and at each activation of a calibration record, and the plan is verified against FRQ-001 (i).
- STM-298 · A span or image failure is of scan scope, because the plan itself is not valid; a guard failure is a channel condition ( DC\_GUARD ).
- STM-299 · The capture plan shall serve every channel of FRQ-001 in every full-band scan.
- STM-300 · A channel that the plan assigns to a capture whose DC guard its allocation intersects (a plan that no longer serves it, for example after W DC is revised) raises DC\_GUARD in that capture until the plan assigns it to a capture that serves it.
- STM-301 · Because the channel allocations are contiguous, any LO frequency inside the band falls within some allocation, so each channel whose allocation contains or abuts an in-band LO must be served by another capture.
- STM-302 · The 93/103 MHz example would need each capture to serve the channel at the other LO from an offset of more than 10 MHz, beyond the Nyquist edge of a 20 MS/s capture, so it cannot be met; two captures with LOs at 95 and 101 MHz and a usable span of at least 8 MHz on each side of the LO serve every channel; a third capture or shifted centres are then required, and the resulting scan plan is verified against SCN-001.
- STM-303 · W DC and ∆ img (proposed 6 dB) are items DI-01 and DI-02 of the deferred-item register.
- STM-304 · Until they close, ∆ img has its proposed value and W DC the positive value that the capture-plan record declares, which the plan shall declare.
- STM-305 · The capture-plan record holds the LO frequencies, the assignment of channels to captures, and the values of W DC , ∆ img and V min in force.
- STM-306 · Acquisition and calibration checks. The tests below raise the flags of the AdmittedOutput Validity Matrix of zV , which holds their names, scopes, classes, clear conditions, and the order in which they are evaluated; this paragraph holds the tests only.
- STM-307 · For capture j , let a pk ,j be the largest value of | I [ n ] | / 128 and | Q [ n ] | / 128 over the retained block and H ADC ,j = - 20 log 10 a pk ,j dB, with H ADC ,j = + ∞ when a pk ,j = 0; the value of H ADC ,j is retained in the capture metadata.
- STM-308 · ADC\_CLIP . Any retained raw sample of the capture equals 127 or - 128.
- STM-309 · HEADROOM\_LOW . H ADC ,j &lt; 6 dB and ADC\_CLIP is not raised.
- STM-310 · The 6dB value and the occupancy class of this flag are a proposal of the matrix and item DI-12 of the deferred-item register.
- STM-311 · GAIN\_STATE\_MISSING . The LNA gain, the VGA gain, or the amplifier state of the capture is absent from its record, unknown, or not traceable to it.
- STM-312 · SPECTRUM\_INVALID . The averaged periodogram of the capture holds fewer than M complete FFT frames, or a non-finite PSD value in the allocation of a channel assigned to the capture.
- STM-313 · CONFIG\_INVALID . Checked at the start of each scan: the sample rate, FFT size, window, or averaging count is not that of the active calibration record; AGC is enabled; or the configuration metadata are incomplete, which includes a capture-plan record that declares no positive value of W DC , an active record that states no averaging count or no usable span, and a channel assigned to a capture that does not serve it for the reason of the span or of the image under the active record.
- STM-314 · With no
- STM-315 · active calibration record, the comparison with the record and the plan check are not made and are not counted as failed; the flags that need the record are raised as their triggers state ( CAL\_INVALID , TEMPLATE\_INVALID ), and the other checks of this item are still made.
- STM-316 · CAL\_INVALID . The capture has no active valid amplitude correction C cal ( f, g ) for its frequencies, gain state, and reference plane, or periodic verification has found that the active correction can no longer be demonstrated, including the lapse of the verification interval (criterion under Power Calibration).
- STM-317 · TEMPLATE\_INVALID . The capture has no active valid noise-response template S j ( k ) for its sample rate, FFT grid, window, and gain state.
- STM-318 · The flags DC\_GUARD and IMAGE\_SUSPECT are raised by the capture-plan rules above, and VACANT\_SET\_INSUFFICIENT by the detector (Phase 2).
- STM-319 · RX\_OVERFLOW and FRAME\_DROPPED are raised by the writer rules (Section 5).
- STM-320 · Limitation. The tests of this paragraph see the digitized samples only.
- STM-321 · An overload before the converter, such as compression of the front end by a strong signal inside or outside the band, does not necessarily clip or lower the headroom of the samples, and no flag detects it at run time.
- STM-322 · The states VALID and QUALIFIED hold only for input levels within those over which the usable dynamic range was characterized.
- STM-323 · The overload is bounded by the characterization of the usable dynamic range and compression behavior for the deployed gain configuration (Section 2), by the validation of the admitted outputs under the intended signal environment, and by the overload checks of the risk register (Section 10); it remains a limitation of the admitted outputs.
## Bench Bring-up Checklist
- STM-324 · 1. hackrf\_info and hackrf\_transfer -r CLI smoke test (driver and USB integrity).
- STM-325 · 2. Flowgraph runs 60 s with no receive-overflow (sample-loss) indications reported by the driver stack and no dropped frames detected by the writer.
- STM-326 · 3. Log, per full-band scan, the receive-overflow count reported by the driver stack and the dropped-frame count detected by the writer (Section 5) for watchdog and validity use (Section 10).
## 4 Phase 2 - DSP Pipeline and Validation
## Signal Processing Chain
- STM-327 · PSD estimation. The averaged periodogram over M FFT frames is
[formula placeholder, source line 475]
- STM-328 · with the declared analysis window w ( n ) and a validated FFT configuration.
- STM-329 · The default window is Blackman-Harris, matching the reference implementation in zX ; the window, N FFT , M , and f s used for measurement shall be those used to establish the active calibration record.
- STM-330 · For N FFT = 8192, the bin width is ∆ f = f s /N FFT ; the familiar ≈ 2 . 44 kHz value applies only when f s = 20MS / s.
- STM-331 · Likewise, the PSD update duration depends on f s , N FFT , and M .
- STM-332 · The selected combination and resulting full-band scan period shall be verified against SCN-001 on the deployed platform rather than inferred from a nominal sample rate.
- STM-333 · Channel power integration. Channel power is the band-integrated PSD, not a peak pick.
- STM-334 · With ∆ f = f s /N FFT , with K c the bins of the channel allocation f c ± 100 kHz, and with the correction C cal of Phase 0 applied per bin,
[formula placeholder, source line 481]
- STM-335 · and reduces to a single offset C cal ( f c , g ) added to the uncorrected band power, in dB, when the active calibration record shows that C cal ( f k , g ) varies by no more than a declared bound ϵ C (proposed 0.1 dB) across K c .
- STM-336 · The form used and ϵ C are recorded with the calibration record; ϵ C is item DI-15 of the deferred-item register.
- STM-337 · This is the only formula for P c in the document set and the single definition of the quantity measured by PWR-001; zX points to it and restates none.
- STM-338 · Occupancy detection. The detector runs separately on each capture j of a full-band scan, in three steps, and uses no decision from a previous scan.
- STM-339 · (1) Per-bin normalization. Let S j ( k ) be the receiver noise-response template for the capture's sample rate, FFT grid, window, and gain state, normalized to unit mean over the usable span.
- STM-340 · It is measured on the bench with the input terminated in 50 ohm, in the same characterization as the noise-figure test, and is part of the active calibration record.
- STM-341 · The normalized spectrum
[formula placeholder, source line 489]
- STM-342 · removes the receiver's frequency-dependent noise shape, including passband ripple and filter roll-off, so that vacant channels anywhere in the capture share one noise distribution.
- STM-343 · The normalized power of channel c is
[formula placeholder, source line 493]
- STM-344 · (2) Noise reference and per-bin threshold. A provisional floor Z (0) n,j is the median of Z c over the channels assigned to capture j that are absent from the site-specific station-assignment reference and have v (0) c = 1 (the pre-detector value defined under Released channel state).
- STM-345 · With λ (0) j = 10 Z (0) n,j / 10 /B c , the per-bin threshold is
[formula placeholder, source line 497]
- STM-346 · where ∆ det is the per-bin margin of this detector (provisional 8 dB; item DI-04 of the deferred-item register).
- STM-347 · It is defined and owned here, and this subsection is the single statement of its role; the same symbol in a candidate procedure of zX names a separate parameter of that procedure.
- STM-348 · The per-bin threshold has one role only: it excludes from the noise reference any channel that contains a bin with
- STM-349 · ̂ S xx ( k ) &gt; T j ( k ).
- STM-350 · It does not attribute a detection to the DC or image artefacts, which the capture-plan rules handle through DC\_GUARD and IMAGE\_SUSPECT , and it is not the occupancy decision, because an FM signal at 0 dB channel SNR, spread over B c , raises individual bins only about 3 dB above the floor on average.
- STM-351 · (3) Cross-channel decision. The vacant reference set V j contains the channels assigned to capture j that are absent from the assignment reference, have v (0) c = 1, and contain no bin above T j ( k ).
- STM-352 · Then
[formula placeholder, source line 505]
[formula placeholder, source line 507]
- STM-353 · σ min is the larger of the theoretical spread of Z c for noise alone, σ th ≈ (10 / ln 10) / √ N ind M dB with N ind the bandwidth B c divided by the equivalent noise bandwidth of the window and M the number of independent frames averaged, and the spread of Z c measured on a terminated input at the configured N FFT and M by the estimator 1 . 4826 MAD used for ˆ σ j (item DI-03).
- STM-354 · The measured value includes the finite averaging of the template S j ( k ), which σ th omits, and until DI-03 closes σ min is σ th , a lenient bound.
- STM-355 · It prevents a degenerate MAD from producing false alarms.
- STM-356 · If |V j | &lt; V min , the capture raises VACANT\_SET\_INSUFFICIENT and its channels are not evaluable for occupancy.
- STM-357 · When V j is empty, Z n,j and P nf,c are undefined.
- STM-358 · The detector runs on capture j only if at least one channel assigned to it has v (0) c = 1; for any other capture neither VACANT\_SET\_INSUFFICIENT nor IMAGE\_SUSPECT is evaluated, and its channels take their states from the first-pass flags of the matrix.
- STM-359 · A site supports s c from this detector only if every capture has at least V min channels absent from the assignment reference; this is checked at site selection (Phase 5) and recorded, because at a site where nearly all channels are assigned every channel would be not evaluable and s c would be Uncertain throughout.
- STM-360 · With λ j = 10 Z n,j / 10 /B c , the calibrated noise level and the absolute detection threshold of channel c are
[formula placeholder, source line 513]
- STM-361 · The decision o c depends only on ratios to the capture floor and is therefore independent of the amplitude calibration; P nf,c and γ c are calibrated and enter the release rule. k is fixed on the tuning set of the Phase 2 validation (Detector performance), with an initial range of 3-4.
- STM-362 · Whether this detector meets OCC-001 at 0 dB SNR depends on the residual spread ˆ σ j after normalization and on k ; that evidence belongs to the Ctx 02 feasibility basis.
- STM-363 · V min (proposed: 10 channels per capture), σ min , and the selected k are items DI-03 to DI-05 of the deferred-item register of Section 9.
- STM-364 · The detector decision o c is a supporting quantity; the released occupancy output is the channel state s c defined below.
- STM-365 · Released channel state (OCC-002). The required occupancy output is the released state s c ∈ { Occupied , Free , Uncertain } :
[formula placeholder, source line 519]
- STM-366 · where v c = 1 when the final occupancy validity state of channel c in that scan, assigned by the Admitted-Output Validity Matrix of zV , is VALID or QUALIFIED .
- STM-367 · The detector uses the pre-detector value v (0) c , which is 1 when the state assigned by the pass-1 flags of that matrix is VALID or QUALIFIED ; the final v c is not fed back into V j or P nf,c .
- STM-368 · Receive overflow, dropped frames, clipping, a missing gain state, an invalid configuration or spectrum, DC-guard overlap, and image contamination make occupancy invalid there; an invalid calibration record, an invalid noise-response template, and an insufficient vacant set make it not evaluable.
- STM-369 · In every case s c is Uncertain unless v c = 1.
- STM-370 · When no matrix is applied or a condition is unresolved, zV assigns NOT\_EVALUABLE and s c is Uncertain.
- STM-371 · P nf,c is the locally verified receiver noise level integrated over B c , in dBm at the receiver reference plane; and P req ,c is the declared minimum received power, at the same reference plane, that the sensor is required to detect on channel c .
- STM-372 · A channel is released as Free only when a signal at the required level would lie at least 10 dB above the verified noise level and above the active detection threshold.
- STM-373 · Otherwise, the absence of a detection is not evidence of vacancy and the channel is released as Uncertain.
- STM-374 · Because γ c = P nf,c + k ˆ σ j (Occupancy detection), the threshold condition γ c ≤ P req ,c is equivalent to k ˆ σ j ≤ M c .
- STM-375 · P req ,c is a site-configuration parameter admitted through the Requirements Baseline and recorded with the site configuration.
- STM-376 · Its value is not defined by this document and is item DI-07 of the deferred-item register.
- STM-377 · If P req ,c is derived from a field-strength value, the conversion is configuration data and does not admit field strength as a measurand.
- STM-378 · The 10dB margin is selected within the 8 dB to 12 dB noise-margin range defined by ANE in the Manual de Gestión Nacional del Espectro Radioeléctrico, Título V-Monitoreo del Espectro Radioeléctrico , Sec. 3.3.3.4.5, Configuración del umbral [12] (RSL-9), for threshold configuration when the local noise level is known.
- STM-379 · That section also identifies FM/BC 88 MHz to 108 MHz as requiring band-specific background-noise treatment.
- STM-380 · ANE applies the margin to configure a detection threshold; this project applies the same margin as a sensitivity condition for releasing the Free state.
- STM-381 · The value is therefore a project selection supported by analogy with the ANE range, not a unique ANE-prescribed FM regulatory limit.
- STM-382 · It remains subject to FM-specific validation and controlled revision, and it does not replace the adaptive occupancy-detection threshold γ c .
- STM-383 · It is also distinct from the per-bin margin ∆ det , which serves only noise-reference protection.
- STM-384 · This paragraph is the single statement of the ANE basis for OCC-002; supporting documents reference it rather than paraphrasing the ANE source.
- STM-385 · Upgrade path: cyclostationary detection FM broadcasts carry a 19 kHz stereo pilot, producing strong spectral correlation peaks at cyclic frequencies α = ± 19 kHz.
- STM-386 · An SCD (spectral correlation density) test on candidate channels discriminates true
- STM-387 · FMemissions from noise, interference, or intermodulation products - implemented as a Phase 5/6 refinement to reduce false alarms near strong transmitters.
- STM-388 · Station identification (ground truth). Optional RDS demodulation (GNU Radio RDS blocks or the redsea CLI on narrowband-recorded IQ) extracts Program Identification (PI) codes and station names, giving positive station identification for validation in Phase 5.
## Validation Against Known References
- STM-389 · Test signals. · T1: Recorded FM IQ replayed through a second SDR or RF playback path (known power, known frequency).
- STM-390 · T2: A locally receivable station with published parameters (frequency, ERP, site coordinates).
- STM-391 · T3: An independent reference receiver (RTL-SDR or spectrum analyzer) logging the same band.
- STM-392 · When T3 is used to verify PWR-001, its applicable amplitude calibration or characterization status, reference plane, and measurement uncertainty over the relevant frequencies and signal levels shall be documented and adequate to determine conformity with the ± 3 dB PWR-001 target.
- STM-393 · An uncharacterized receiver may support qualitative comparison but shall not serve as the reference for PWR-001 acceptance.
- STM-394 · Detector performance (OCC-001). The atomic OCC-001 validation observation is one annotated channel-scan pair, evaluated on the detector decision o c ; OCC-002 release behaviour is verified separately (Section 9).
- STM-395 · Use all annotated observations in the declared validation set; do not select or discard observations after detector outcomes are known.
- STM-396 · Ground truth. A ground-truth occupied observation is a channel-scan pair carrying a T1 signal, or a station whose presence in the same period is confirmed by a qualified T3 observation; RDS identification may support but not replace that confirmation.
- STM-397 · A ground-truth vacant observation is a channel without an assignment in the site-specific station-assignment reference whose vacancy in the same period is confirmed by a qualified T3 observation.
- STM-398 · Absence from the assignment reference alone is not vacant ground truth.
- STM-399 · For each ground-truth occupied observation, estimate SNR from the reference observation, over the same 200 kHz channel allocation K c used for P c and never from the sensor's own P c , so that the SNR that qualifies an observation is independent of the power estimate the detector acts on.
- STM-400 · Let
[formula placeholder, source line 546]
- STM-401 · where powers are in mW; P ref c is the power of channel c over that bandwidth measured by the reference path, which is the T3 integrated power or, for a T1 signal, the injected power at the receiver reference plane; and V GT is the set of groundtruth-vacant reference channels in the same scan, whose P ref v are the T3 integrated powers over the same 200kHz bandwidth.
- STM-402 · If Q c ≤ Q n , treat the observation as SNR &lt; 0 dB.
- STM-403 · Compute P d from all ground-truth occupied observations with SNR ≥ 0 dB and compute P fa from all ground-truth-vacant observations in the same declared validation set:
[formula placeholder, source line 550]
- STM-404 · Observation diversity. Consecutive scans of one channel are strongly correlated and shall not be treated as independent evidence.
- STM-405 · Each denominator shall: (i) contain at least 20 observations, the minimum count that resolves empirical rates in 5-percentage-point increments; (ii) draw on at least 10 distinct channels, with no single channel contributing more than 20% of the denominator; and (iii) separate observations of the same channel by at least a declared decorrelation interval τ dec .
- STM-406 · The values in (ii) and τ dec are proposed defaults pending admission into the Requirements Baseline and are item DI-06 of the register of Section 9.
- STM-407 · Tuning and acceptance sets. The declared validation observations are divided into a tuning set and an acceptance set before any detector outcome is known; the two sets share no channel-scan pair and no scan, and each satisfies the diversity constraints above. k and ∆ det are fixed on the tuning set, and their values, the set identifier, and the date are recorded before the first acceptance observation is acquired.
- STM-408 · OCC-001 is computed on the acceptance set only.
- STM-409 · A change of k , ∆ det or σ min after the acceptance set has been acquired voids that set, and a new acceptance set is acquired.
- STM-410 · P d and P fa are never reported from the tuning set.
- STM-411 · Acceptance statistic. Record TP , FN , FP , TN , the two denominator counts, the number of distinct channels per denominator, and the acquisition configuration used for evaluation, together with the two-sided 95% Clopper-Pearson interval for P d and P fa .
- STM-412 · OCC-001 is verified only when the point estimates satisfy P d ≥ 95% and P fa ≤ 5% under this procedure.
- STM-413 · The reported interval states how strongly the evidence bounds the target; at 20 observations, 19 detections give a lower bound of approximately 75%.
- STM-414 · Acceptance on a confidence bound rather than a point estimate would be a Requirements Baseline change.
- STM-415 · The released state s c of each annotated observation shall also be recorded, so that the Uncertain fraction per ground-truth class is reported.
## Power accuracy and channel-mapping integrity · Channel mapping (MAP-001):
- STM-416 · in the deployment configuration, apply a continuous-wave tone from a source whose frequency is traceable with expanded uncertainty U ref ≤ 1 kHz at the centre frequencies of at least five channels, including the lowest and the highest channel of FRQ-001 and at least one channel assigned to each capture, at a level that gives SNR ≥ 20 dB without clipping.
- STM-417 · For each tone the mapping error ε f is the frequency of the PSD peak, by three-point parabolic interpolation, minus the source frequency.
- STM-418 · MAP-001 is satisfied when | ε f | + U ref ≤ 5 kHz for every tone.
- STM-419 · The tone count, U ref , and the SNR are proposals (DI-13).
- STM-420 · This is an acquisition-integrity criterion, not a current carrier-frequency measurand.
- STM-421 · Power: for each of at least 10 distinct channels, compute ∆ c = P c - P c, T3 against the qualified T3 reference, per Section 2, and the expanded uncertainty U ∆ ,c of that comparison, with its coverage factor stated.
- STM-422 · PWR-001 is satisfied only when every compared channel meets | ∆ c | ≤ 3 dB - U ∆ ,c .
- STM-423 · A channel with | ∆ c | &gt; 3 dB + U ∆ ,c fails PWR-001; a channel between these limits is
- STM-424 · inconclusive, and PWR-001 shall not be declared satisfied while any compared channel is inconclusive.
- STM-425 · The validation record shall identify the T3 reference and its applicable uncertainty.
- STM-426 · When PWR-001 is satisfied, U cal of the output package is the largest | ∆ c | + U ∆ ,c over the compared channels; until then the 3 dB target stands in for it.
- STM-427 · The ± 3 dB target is provisional and is item DI-08 of the deferred-item register of Section 9.
- STM-428 · Plausibility check via link budget. For station T2, expected received power:
[formula placeholder, source line 567]
- STM-429 · where P rad is the published radiated-power value normalized to one declared ERP/EIRP reference basis for all comparisons.
- STM-430 · Agreement within ± 10 dB (allowing clutter uncertainty) screens the calibration chain for gross errors such as a wrong gain state, a missing correction, or a unit error.
- STM-431 · It is a plausibility diagnostic and does not verify PWR-001.
## 5 Phase 3 - Measurement Database
## Technology Choice
- STM-432 · InfluxDB 2.x is the default: native time-series storage, downsampling (retention policies), and direct Grafana integration.
- STM-433 · PostgreSQL/TimescaleDB is an acceptable alternative if relational sensor metadata must be colocated.
## Schema
- STM-434 · The fields limit\_dbm , limit\_dir and limit\_source are written only when a limit is configured; the other output-package fields are written for every record of a released value or state.
- STM-435 · Each calibrated channel\_power record shall retain the gain state used for that measurement and the calibration\_id of the applicable calibration record.
- STM-436 · That record shall resolve to the retained hardware/firmware applicability, receiver reference plane, and calibration validity information defined in Section 2.
- STM-437 · Historical provenance shall therefore be reconstructable directly from persistent data without relying on temporal proximity to a separate health record.
- STM-438 · Each channel\_power record shall also retain the inputs of its released state ( detector\_occupied , gamma\_dbm , noise\_floor\_dbm , release\_margin\_db , and validity\_flags ), so that every released Free state can be re-checked against OCC-002 from persistent data. validity\_flags uses the canonical flag names of the Admitted-Output Validity Matrix of zV and the reserved name UNRESOLVED\_CONDITION , validity\_matrix\_rev identifies the matrix revision that assigned the two validity states ( none when no matrix was applied), and capture\_id identifies the home capture of the channel.
- STM-439 · Every record is retained with its states and flags; the power value of a record whose power validity state is INVALID or NOT\_EVALUABLE is retained and not released.
- STM-440 · The processing disposition of zX is not stored: it is derived, separately for each output, from validity\_state\_occ and validity\_state\_pwr under validity\_matrix\_rev ( zV , Release and retention), so a record has an occupancy disposition and a power disposition.
- STM-441 · Every record is screening evidence by the Authoritative Project Boundary, so no per-record screening label is stored, and reports and dashboards identify the records as screening evidence. sw\_version identifies the software and processing-method version that produced the record.
- STM-442 · Table 1.8: InfluxDB measurements (line-protocol tags/fields).
(table header) | Measurement | Tags | Fields |
- STM-443 · | channel_power | sensor_id , freq_mhz , location | power_dbm , state (oc- cupied/free/uncertain), detector_occupied (bool), noise_floor_dbm , gamma_dbm , release_margin_db , gain_lna , gain_vga , amp_state , calibration_id , calibration_state , validity_flags , validity_state_occ , validity_state_pwr , validity_matrix_rev , capture_id , power_unc_db , power_unc_basis , limit_dbm , limit_dir , limit_source , power_comparison , assigned , occupancy_comparison , |
- STM-444 · | spectrum | sensor_id | sw_version psd (float array / blob sidecar) - optional waterfall history |
- STM-445 · | health | sensor_id | rx_overflows , frames_dropped , records_published , gain_lna , gain_vga , amp_state , temp_c , uptime_s |
## Writer Service
- STM-446 · A small Python daemon subscribes to the flowgraph's ZMQ PUB socket, computes perchannel metrics (Phase 2 math lives here, keeping the flowgraph thin), and batch-writes line protocol (batch size 100, flush 1 s).
- STM-447 · It also emits the health measurement every fullband scan and includes a reconnect/backoff on ZMQ or DB failure.
- STM-448 · The flowgraph shall stamp every published frame with a monotonically increasing sequence number.
- STM-449 · Because a ZMQ PUB socket discards messages without notice when a subscriber falls behind, the writer shall count sequence gaps as dropped frames.
- STM-450 · A full-band scan during which a receive overflow or a dropped frame occurs shall carry RX\_OVERFLOW or FRAME\_DROPPED in validity\_flags ; its records are retained, are not used in the acceptance statistics, its power values are not released, and its occupancy states are released as Uncertain under OCC-002.
- STM-451 · The canonical flags are RX\_OVERFLOW and FRAME\_DROPPED ; their invalidating class is assigned by the Admitted-Output Validity Matrix.
## 6 Phase 4 - Web Dashboard
## Grafana Panels
- STM-452 · 1. Occupancy heatmap (primary view): frequency × time, colour = channel power.
- STM-453 · This is the key broadcast-monitoring display.
- STM-454 · 2. Live spectrum trace : current PSD with channel markers and RDS-derived station labels.
- STM-455 · 3. Per-channel trends : 24 h power and duty cycle for selected stations.
- STM-456 · 4. Sensor table : online status, last scan age, noise-floor drift, receive-overflow and dropped-frame counts (multi-sensor ready).
- STM-457 · The heatmap and the per-channel trends draw released outputs only ( zV , Release and retention): the power value of a channel whose power validity state is VALID or QUALIFIED , and the occupancy state s c .
- STM-458 · A power value that is retained and not released is not drawn, and the panel shows the validity states and flags of the channel in its place.
- STM-459 · The live spectrum trace and the sensor table show supporting and health quantities and are labelled as such.
- STM-460 · The panels identify the records as screening evidence.
## Alerting Rules
- STM-461 · Alerts identify screening observations for personnel review; they shall not independently establish formal regulatory compliance or non-compliance.
- STM-462 · The first two rules read the field occupancy\_comparison of the output package; no alert rule for P c is adopted while the power limit (DI-10) is open.
- STM-463 · Channel silent: occupancy\_comparison = ASSIGNED\_FREE for T on-air hours on a station previously &gt; 90% duty cycle.
- STM-464 · Uncertain observations do not count toward silence.
- STM-465 · Unexpected-channel/anomalous occupancy: occupancy\_comparison = UNASSIGNED\_OCCUPIED on monitored FM channels.
- STM-466 · Sensor offline: no health point for 3 scan periods.
- STM-467 · Calibration not demonstrated: CAL\_INVALID active in any capture of a full-band scan, or the interval T ver expiring within a declared margin.
- STM-468 · Noise-floor drift: median of the defined noise floors P nf,c of records not INVALID , restarted at a change of the calibration record, shifts by &gt; 6 dB over 24 h (possible gain fault or interference).
## 7 Phase 5 - Field Validation
## Protocol
- STM-469 · 1. Select a site with a published FM station list and, for every capture of the plan, at least V min channels absent from the site-specific station-assignment reference; record the count (regulator data: frequency, ERP, transmitter coordinates).
- STM-470 · 2. Run the sensor continuously for 72 h.
- STM-471 · This run is an implementation-progress check; AVL-001 is verified only by the 30-day procedure in Section 9.
- STM-472 · 3. Independently log the band with the reference receiver (T3) for at least 6 h overlapping the deployment.
- STM-473 · 4. Collect RDS identifications where possible for ground truth.
## Field-Validation Diagnostics
- STM-474 · The following metrics are field-validation diagnostics. They are not acceptance criteria and are not part of the current Requirements Baseline; admitting any of them as an acceptance criterion requires a controlled Requirements Baseline revision.
- STM-475 · Their parameters, including the expected-station filter, shall be declared in the validation plan before the run.
- STM-476 · Detection rate: licensed stations detected / licensed stations expected at the site (the declared ERP-and-distance filter defines 'expected').
- STM-477 · Reference value ≥ 90% of expected stations.
- STM-478 · Ranking consistency: Spearman's ρ between measured power ranking and predicted ranking ( P rad - FSPL), using the same declared radiated-power reference basis as the link-budget check.
- STM-479 · Reference value ρ ≥ 0 . 8.
- STM-480 · Stability: no unrecovered crashes; watchdog restart count logged; disk usage within budget (see Section 8).
- STM-481 · Error sources documented: multipath fading (slow power variation of ± 10 dB is normal for a fixed link over a day), intermodulation from strong FM signals (check phantom products at 2 f 1 - f 2 combinations), and front-end overload (add attenuation and re-run if observed).
## 8 Phase 6 - Multi-Sensor Deployment
## Architecture
- STM-482 · Sensor nodes forward data to a central collector via MQTT (topic per sensor: spectrum/&lt;sensor\_id&gt;/c with the telegraf/agent or the writer publishing directly over TLS.
- STM-483 · The central instance runs InfluxDB and Grafana; dashboards aggregate all sensors using the sensor\_id tag.
- STM-484 · In the current scope aggregation is attribution by sensor\_id ; no inter-node calibration model, cross-node consistency analysis, or aggregation rule is part of the baseline (candidate material in zX , Section 5).
## Time Synchronization
- STM-485 · Cross-sensor comparison requires aligned timestamps:
- STM-486 · Minimum: NTP (Chrony), keeping nodes within tens of ms.
- STM-487 · For interference/correlation studies: GPS PPS or a shared GPSDO; note scan start times with sub-ms precision.
## Deployment
- STM-488 · Each node ships as a docker-compose stack: flowgraph + writer + telegraf + (node exporter) .
- STM-489 · Per-node configuration file holds sensor ID, location, validated sample rate/scan plan, calibration table reference, and fixed gains - identical images across sites, configuration via environment.
- STM-490 · Storage budget. The raw volume of channel\_power is bounded from the schema of Table 1.8.
- STM-491 · The numeric fields (8 B each) are power\_dbm , noise\_floor\_dbm , gamma\_dbm , release\_margin\_db , gain\_lna , gain\_vga , power\_unc\_db , and limit\_dbm ; the boolean fields (1 B) are detector\_occupied and assigned ; every other field of the record is a string (declared bound 32 B).
- STM-492 · Arecord therefore has n num = 8, n bool = 2, and n str = 15 fields, so R = 8 · 8 + 2 · 1 + 15 · 32 = 546 B with the three limit fields written, and 474 B without them.
- STM-493 · With N c = 103 channels and one full-band scan per T s = 5s (17280 scans per day), the bound is N c R · 86400 /T s ≈ 0 . 97 GB per day per sensor (0.84 GB without the limit fields), before InfluxDB compression, which is not assumed.
- STM-494 · A 7-day raw retention bounds the raw store at about 6.8 GB per sensor, and 1 h downsampling beyond 7 days keeps long-term storage small.
- STM-495 · The disk growth measured in the 72 h field run replaces this bound (DI-14).
- STM-496 · Recalculate for site-specific channel count and scan rate, and whenever the schema changes.
## 9 Requirement Verification Procedures
- STM-497 · FRQ-001 (frequency range). Verified by (i) inspection: the declared capture plan places every channel allocation f c ± 100 kHz in the FRQ-001 range inside a capture that serves it under the capture-plan rules (usable span, DC guard, image) and assigns it to exactly one such capture; and (ii) test: a T1 signal at the lowest and at the highest channel of the range produces valid channel\_power records with o c = 1 in every full-band scan of a declared test run.
- STM-498 · SCN-001 (scan period). The scan period is measured as the difference between consecutive full-band scan start timestamps t over a declared run in the deployment configuration.
- STM-499 · SCN-001 is satisfied when every measured interval is ≤ 10 s and every scan carries a record for every channel of FRQ-001; the benchmark on the deployment hardware verifies that this is sustained, and a shortfall is a failed SCN-001, not a result.
- STM-500 · An interval interrupted by a recorded watchdog restart is excluded from SCN-001 and counted against AVL-001.
- STM-501 · Acceptance on a percentile instead of every interval would be a Requirements Baseline change.
- STM-502 · OCC-002 (Free-state release). Verified by inspection of the stored records of the OCC-001 validation set and of the 72 h field run.
- STM-503 · Every record with state = Free shall show detector\_occupied = false, an occupancy validity state of VALID or QUALIFIED , release\_margin\_db ≥ 10, and gamma\_dbm ≤ P req ,c .
- STM-504 · A single violating record fails OCC-002. The number of ground-truth-occupied observations released as Free shall be reported.
- STM-505 · AVL-001 (uptime). Over a continuous 30-day window, the sensor is available at time t when a complete full-band scan record exists within the preceding three declared scan periods, the same window length as that of the sensor-offline alert.
- STM-506 · A full-band scan record is complete as defined for SCN-001, with a record for every channel of FRQ-001; the validity states of the records are not a criterion of AVL-001, and the share of records in each state is reported with the result, together with the verification status of the calibration.
- STM-507 · AVL-001 is satisfied when the available time is at least 95% of the window.
- STM-508 · The 72 h field run does not verify AVL-001.
- STM-509 · SCL-001 (scalability). At least five sensors concurrently deliver channel\_power and health records to one central database over a declared verification period.
- STM-510 · SCL001 is satisfied when, for every sensor, the records are attributable by sensor\_id and the central record count equals the sensor's records\_published count for the period.
- STM-511 · Validity matrix (AOVM-2). Verified by fault injection on the built prototype, in the deployment configuration.
- STM-512 · For each of the thirteen rows of the matrix, the triggering condition is produced once alone: receive overflow by throttling the host, a dropped frame by pausing the subscriber, clipping by a full-scale signal, low headroom by a signal below full scale that does not clip, a missing gain state by removing it from the record, a spectrum fault by truncating the frame set, an invalid calibration record by deactivating the amplitude correction alone, a drifted correction by offsetting the reading of the verification source by more than U cal - u ver and, at the boundary, by just less, a lapsed verification by advancing the system clock used for the scan timestamps beyond T ver , a source with u ver ≥ U cal , the clearing of a drift and of a lapse by a passing verification at every frequency that failed, and of each by a new record, an invalid template by deactivating the template alone, a DC-guard condition by assigning to a capture a channel allocation that intersects its guard, an image condition by placing a tone at the image of a strong channel and a second by placing, above the level at which the expected image residual exceeds P nf,c - ∆ img , a tone outside the band of FRQ-001 at the image of an in-band channel, an insufficient vacant set by declaring all but fewer than V min channels assigned, an invalid configuration by enabling AGC and, separately, by removing W DC from the capture-plan record, a plan failure by assigning a channel
- STM-513 · to a capture whose usable span does not hold its image, a capture with no IRR j , a record without averaging count, no active record, a capture without the verification identifier, a verification at a frequency in two spans, a passing verification at only some of the failing frequencies, and a passing verification offered against the absence of a correction (which must not clear it), and a candidate-pipeline flag by setting it.
- STM-514 · The fallback is produced as well: with the matrix deactivated, both states are NOT\_EVALUABLE and validity\_matrix\_rev is none ; with one condition made unresolvable, the stored states follow the precedence and validity\_flags contains UNRESOLVED\_CONDITION .
- STM-515 · The coupled conditions are produced as well: ADC\_CLIP with HEADROOM\_LOW (only ADC\_CLIP is stored); each capture-scope firstpass flag that blocks the detector for its capture ( ADC\_CLIP , GAIN\_STATE\_MISSING , SPECTRUM\_INVALID , CAL\_INVALID , TEMPLATE\_INVALID ), injected into one capture while the other captures run, so that the stored flags of that capture contain neither VACANT\_SET\_INSUFFICIENT nor IMAGE\_SUSPECT , and the scan-scope flags, which affect every capture; an insufficient vacant set together with a strong channel at the image of another, so that only VACANT\_SET\_INSUFFICIENT is stored, the power value is QUALIFIED , and the image term r c is in U P,c ; and, for a channel that two captures serve, an invalid calibration record in the capture that does not report it (the stored states of the channel do not change).
- STM-516 · The matrix is verified only when, for every injection, the stored validity\_flags , validity\_state\_occ , validity\_state\_pwr , and validity\_matrix\_rev equal those the matrix prescribes, and the released state and power value follow the release rule.
- STM-517 · The HEADROOM\_LOW row is closed (DI-12) by a test of equivalence, not by the overlap of two intervals, because two groups can have intersecting intervals while their rates differ by more than the occupancy decision can tolerate (at 20 observations per group, 20 detections of 20 and 14 of 20 give 95% Clopper-Pearson intervals that intersect).
- STM-518 · The margins δ H , one for P d and one for P fa , each the largest degradation that leaves the occupancy decision acceptable for screening, are declared with their justification from the OCC-001 targets in the Build and Verification Specification before the observations are acquired; the test is one-sided, because only a lower P d or a higher P fa matters.
- STM-519 · The groups are the observations with headroom under 6 dB and no clipping and those with 6 dB or more, taken from the acceptance observations at the fixed gain state of the deployment: each observation is assigned to a group by the headroom of its capture alone, before any detector outcome is known, no gain is changed for it, each group satisfies the observation diversity constraints, and a site that yields no low-headroom observation without clipping leaves the row open.
- STM-520 · The minimum count n min of each of the four denominators is the smallest n for which the 90% interval of the difference of two rates by the method of Newcombe (Wilson score intervals combined), computed for two equal observed rates of one half and n observations in each group, lies inside ( - δ H , + δ H ); it fixes the width of the interval and not the probability of passing, and the count required is the larger of n min and the count of diversity constraint (i).
- STM-521 · With the required counts, the occupancy class I stands when the adverse limit of that interval (the lower limit for P d , the upper limit for P fa ) lies inside the margin, for P d and for P fa (two one-sided tests at 5%); when the whole interval of either rate lies beyond the margin on the adverse side, the occupancy class of the row is NOT\_EVALUABLE ; otherwise DI-12 stays open, the proposed class stands, and further observations are taken.
- STM-522 · The two groups share one scene only in part, so a difference of the scenes between them is reported with the result; the result of every test on the row is recorded, and a repetition uses a new set.
- STM-523 · A revision of the 6 dB value voids the observations.
- STM-524 · A change of the class is a new revision of the matrix, injected again for this row, and the power class Q of the row is not relaxed by this test.
- STM-525 · The class NOT\_EVALUABLE , being of capture scope, withholds occupancy for every channel of the capture, and the acceptance statistics of OCC-001 and OCC-002 are then recomputed under the new revision.
- STM-526 · The test covers the detector decision; the Free release, which uses the absolute floor, is covered by OCC-002.
- STM-527 · Table 1.9: Requirement verification map.
(table header) | ID | Procedure | Open items (deferred-item regis- ter) |
- STM-528 · | FRQ-001 | Section 9 | DI-01, DI-02 |
- STM-529 · | SCN-001 | Section 9 | - |
- STM-530 · | OCC-001 | Phase 2, Detector perfor- mance | DI-03 to DI-06 |
- STM-531 · | OCC-002 | Section 9 | DI-07, DI-12 |
- STM-532 · | PWR-001 | Phase 2, Power accuracy | DI-08 to DI-11, DI-15 |
- STM-533 · | MAP-001 | Phase 2, Channel mapping | DI-13 |
- STM-534 · | AVL-001 | Section 9 | Closed by the 30-day run (verification activity) |
- STM-535 · | SCL-001 | Section 9 | Closed by the ≥ 5-sensor run (verifica- tion activity) |
- STM-536 · | AOVM-2 | Section 9, Validity matrix | DI-09, DI-12 |
- STM-537 · | Storage budget | Phase 5, Stability | DI-14 |
- STM-538 · Deferred-item register. The register below holds every open item of this document.
- STM-539 · Under the register rule of zz\_Workflow , items whose responsible stage is Ctx 02 are closed or rerouted to a later stage before the Ctx 02 to Ctx 03 gate, items whose responsible stage is Ctx 03 are closed before build readiness, and only items whose responsible stage is verification and whose closure condition is a verification activity remain open when the prototype is built.
- STM-540 · A value in this document marked proposed or provisional has an entry here.
## 10 Risk Register
## 11 Prototype Implementation Milestones
- STM-541 · Milestone completion criteria are implementation-progress criteria. Prototype acceptance is decided only against the Requirements Baseline identifiers, using the procedures referenced in Table 1.9.
- STM-542 · Terminology
- STM-543 · FFT frame: one N FFT -sample block.
- STM-544 · PSD update: averaged periodogram over M FFT frames.
- STM-545 · Capture: one contiguous IQ block at a single centre frequency.
- STM-546 · Table 1.10: Deferred-item register.
(table header) | ID | Item | Governs | Stage | Closure condition | Status |
- STM-547 · | DI-01 | W DC | FRQ-001 | Verification | DC-artefact width measured on the built prototype in the bench characterization; value recorded in the capture-plan record | open |
- STM-548 · | DI-02 | ∆ img (proposed 6dB) | FRQ-001 | Verification | IRR j measured across the usable span for the declared gain state; value fixed from it and recorded | open |
- STM-549 · | DI-03 | σ min | OCC-001 | Verification | Spread of Z c measured on a terminated input at the configured N FFT and M ; σ min fixed as the larger of the measured and the theoretical spread | open |
- STM-550 · | DI-04 | k (initial 3-4) and ∆ det (provisional 8dB) | OCC-001 | Verification | Fixed on the tuning set and recorded before the acceptance set is acquired (Detector performance) | open |
- STM-551 · | DI-05 | V min (proposed 10 per capture) | OCC-001 | Ctx 02 | Admitted by the reviewer into the Requirements Baseline after the site check of Phase 5 on the intended sites | open |
- STM-552 · | DI-06 | Diversity values (ii) and τ dec | OCC-001 | Ctx 02 | Admitted by the reviewer into the Requirements Baseline | open |
- STM-553 · | DI-07 | P req ,c values | OCC-002 | Ctx 02 | Declared per channel in the configuration with the source of each value | open |
- STM-554 · | DI-08 | ± 3dB target | PWR-001 | Ctx 02 | Confirmed or revised by the reviewer in the Requirements Baseline | open |
- STM-555 · | DI-09 | Identity of the traceable calibration source and the verification interval T ver | PWR-001 | Ctx 03 | Named in the Build and Verification Specification with its certificate and uncertainty, independent of the T3 reference, and T ver declared with its basis and u below the 3dB target | open |
- STM-556 · | DI-10 | Source, value, and direction of the power limit T (D2-OI-1) | Output package | Ctx 02 | ver A document that names the threshold and the quantity it applies to, read from its published text; or a recorded reviewer decision that no limit is set | open |
- STM-557 · | DI-11 | Form of U P,c | Output package | Ctx 02 | Form admitted by the reviewer, or replaced by the combined uncertainty of the calibration record | open |
- STM-558 · | DI-12 | 6dB HEADROOM_LOW value, its occupancy class, and the margin δ H | Matrix | Verification | AOVM-2 verification above: equivalence of P d and of P fa at headroom under 6dB without clipping and at 6dB or more, within the margins δ H declared before the observations | open |
- STM-559 · | DI-13 | MAP-001 tone count, U ref , and SNR | MAP-001 | Ctx 03 | Fixed in the Build and Verification Specification | open |
- STM-560 · | DI-14 | Disk allotment against the storage bound | Operation | Verification | Disk growth of the 72h run measured and compared with the bound of the storage budget | open |
- STM-561 · | DI-15 | ϵ C (proposed 0.1dB) | PWR-001 | Ctx 03 | Fixed in the Build and Verification Specification from the constancy of C cal ( f k , g ) measured in the calibration record | open |
- STM-562 · Table 1.11: Top risks and mitigations.
(table header) | Risk | Severity Mitigation | Severity Mitigation |
- STM-563 · | Absolute power inaccuracy (HackRF uncalibrated) | High | Per-device calibration table (Sec. 2); fixed gains; periodic periodic verification against a known- level source (Power Calibration). |
- STM-564 · | Front-end overload near transmitters | High | Monitor for intermod products at 2 f 1 - f 2 ; reduce LNA/VGA; add external attenuator; AMP stays off by default. |
- STM-565 · | USB dropouts and sample loss on long runs | MediumLog receive overflows and dropped frames in ; mark affected scans invalid; watch- | health dog (systemd Restart=always); alert on missing |
- STM-566 · | Frequency-reference drift affecting channel mapping (MAP-001) | Low | health points. Characterize per-device offset/state; log drift trend in health ; use a disciplined reference only when a later admitted objective requires it. |
- STM-567 · | Noise-floor mis-estimation causing P violations | MediumReceiver-response normalization; cross-channel MAD over an assignment-excluded, per-bin- | protected vacant reference set; floor; |
- STM-568 · | fa DC artefact and I/Q image in wideband captures | High | σ min VACANT_SET_INSUFFICIENT when the reference is too small. Capture-plan rules (DC guard, image control, home capture); image rejection characterized across the usable span. |
- STM-569 · | Database disk growth | MediumRetention policies and downsampling (Sec. 8); growth measured in the 72h run against the bound of the storage budget (DI-14). | MediumRetention policies and downsampling (Sec. 8); growth measured in the 72h run against the bound of the storage budget (DI-14). |
(table header) | Phase | Milestone | Completion criteria |
- STM-570 · | 0 | Spec & calibration signed off | Occupancy/power outputs approved; amplitude calibration/verification and occupancy-threshold validation defined |
- STM-571 · | 1 | Sensor online | 60 s clean run, zero receive overflows and zero dropped frames, ZMQ streaming |
- STM-572 · | 2 | DSP validated | OCC-001, PWR-001, MAP-001 veri- fied on T1-T3; OCC-001 uses the de- clared channel-scan/SNR evaluation con- tract, diversity constraints, and recorded confusion-matrix counts |
- STM-573 · | 3 | Logging live | ≥ 1 h of queryable DB data |
- STM-574 · | 4 | Dashboard live | Heatmap + alerts firing in Grafana |
- STM-575 · | 5 | Field validated | Field-validation diagnostics evaluated against their declared reference values; 72 h continuous run with no unrecovered failures. AVL-001 is verified by the 30-day procedure (Section 9). |
- STM-576 · | 6 | Network live | ≥ 2 sensors aggregated centrally; SCL- 001 ( ≥ 5 sensors) verified by the proce- dure in Section 9. |
- STM-577 · Full-band scan: one complete measurement across the FM band (one or more captures, depending on coverage).
- STM-578 · Scan period: time between consecutive full-band scans.
- STM-579 · SNR c : channel-integrated SNR over B c , used to evaluate OCC-001 (Phase 2 validation); obtained from the reference observation, not from the sensor's P c .
- STM-580 · E c : detector excess of channel c over its capture floor, in dB, compared with k ˆ σ j .
- STM-581 · M c : OCC-002 release margin, P req ,c - P nf,c .
- STM-582 · SNR peak : peak PSD minus regional median floor, a diagnostic of the carrier pipeline in zX (flag LOW\_SNR ); it does not enter occupancy detection or release.
- STM-583 · Served channel: a channel that lies inside the validated usable span of a capture, with its image also inside it, and does not intersect its DC guard (capture-plan rules); the plan assigns each channel to one such capture, its home capture.
## Bibliography
- STM-584 · [1] Agencia Nacional del Espectro (ANE), Colombia, Resolución No. 105 de 2020 , as amended and in force at the approval date of the Ctx 00 Project Definition Baseline.
- STM-585 · [2] Agencia Nacional del Espectro (ANE), Colombia, Plan Técnico Nacional de Radiodifusión Sonora en Frecuencia Modulada (FM) , Anexo 2 de la Resolución ANE 105 de 2020, current amendment state at the approval date of the Ctx 00 Project Definition Baseline.
- STM-586 · [3] Agencia Nacional del Espectro (ANE), Colombia, Cuadro Nacional de Atribución de Bandas de Frecuencias (CNABF) , version in force at the approval date of the Ctx 00 Project Definition Baseline.
- STM-587 · [4] ITU-R Recommendation BS.412-9, Planning standards for terrestrial FM sound broadcasting at VHF , 1998.
- STM-588 · [5] ITU-R Recommendation SM.1268-5, Method of measuring the maximum frequency deviation of FM broadcast emissions at monitoring stations , 2019.
- STM-589 · [6] IEC 62106, Radio data system (RDS) for VHF/FM sound broadcasting .
- STM-590 · [7] IEEE 802.22, Sensing methods overview; energy and cyclostationary detection .
- STM-591 · [8] Great Scott Gadgets, HackRF One documentation .
- STM-592 · [9] Agencia Nacional del Espectro (ANE), Colombia, Resolución No. 463 de 2020 , adopting the Anexo 2 of Resolución ANE 105 de 2020, as amended.
- STM-593 · [10] Agencia Nacional del Espectro (ANE), Colombia, Resolución No. 773 de 2023 , exposure of persons to electromagnetic fields.
- STM-594 · [11] United States, Code of Federal Regulations, Title 47, §73.1545, Carrier frequency departure tolerances .
- STM-595 · [12] Agencia Nacional del Espectro (ANE), Colombia, Manual de Gestión Nacional del Espectro Radioeléctrico , Título V, Monitoreo del Espectro Radioeléctrico .
- STM-596 · [13] ISO/IEC 17025, General requirements for the competence of testing and calibration laboratories .
- STM-597 · [14] Joint Committee for Guides in Metrology, Evaluation of measurement data - Guide to the expression of uncertainty in measurement , JCGM 100:2008.
