# Stage Delivery Document - DEE 01 (Gate 1)
_Requirements Baseline (candidate). The engine computes and exposes; the person decides. A green gate means no detectable defect was found, nothing more._

## 1. Summary
- REQ by subtype: funcional=1, no-funcional=2, restriction=2
- LIM: 2   AC: 5   DFR: 1
- DFR by responsible stage: implementation=1
- Hard gates: G01-1=pass, G01-2=pass, G01-3=pass, G01-4=pass, G01-5=pass
- Inherited (citations, zero-OQ) and near-zero-cost (STM, DFR form): pass

## 2. Content
- **REQ-01** (REQ/funcional, obligatorio,asignable): The system shall classify each FM broadcast channel in the 88 MHz to 108 MHz band as Occupied, Free, or Uncertain.  _(derivado)_
- **REQ-02** (REQ/no-funcional, obligatorio,relevante_arquitectura,asignable) [<= 5 s]: The system shall report channel occupancy within 5 s of the end of a capture.  _(propuesto)_
- **REQ-03** (REQ/no-funcional, obligatorio,relevante_arquitectura,asignable) [<= 20 MHz]: The system shall use an analysis bandwidth not exceeding 20 MHz per capture.  _(derivado)_
- **REQ-04** (REQ/restriction, obligatorio,relevante_arquitectura,asignable,sembrado): The system shall process only non-demodulated spectral features and shall not store demodulated audio content.  _(declarado)_
- **REQ-05** (REQ/restriction, obligatorio,relevante_arquitectura,asignable,sembrado): When the in-band signal-to-noise ratio is below the detection threshold, the system shall report the band as Uncertain rather than Free.  _(declarado)_
- **LIM-01** (LIM/sdr): instantaneous bandwidth <= 20 MHz, sense=techo  _(declarado <- SRC-01)_
- **LIM-02** (LIM/plataforma): RAM <= 4 GB, sense=techo  _(declarado <- SRC-02)_
- **AC-01** (AC for REQ-01): probability of detection >= 0.9 dimensionless, method=test, when: per 200 kHz channel, at an in-band SNR within the DFR-01 bracket
- **AC-02** (AC for REQ-02): latency <= 5 s, method=test, when: from the end of a capture to the occupancy report
- **AC-03** (AC for REQ-03): analysis bandwidth <= 20 MHz, method=inspection, when: per capture configuration
- **AC-04** (AC for REQ-04): count of stored demodulated-content items == 0 count, method=inspection, when: across all processing and storage stages
- **AC-05** (AC for REQ-05): in-band SNR decision threshold >= DFR DFR-01 horquilla {'cota_inferior': 3, 'cota_superior': 10, 'unidad': 'dB'} dB, method=test, when: in-band SNR estimate per channel
- **DFR-01** (DFR): governs REQ-05, stage implementation, bracket {'cota_inferior': 3, 'cota_superior': 10, 'unidad': 'dB'}, material=False, closure: baseline SNR measurement on representative FM captures

## 3. What the agent decided
- Proposed thresholds without declared anchor (3): AC-01.umbral=0.9, AC-02.umbral=5, REQ-02.valor=5
- Whole proposed items: REQ-02, AC-01, AC-02, AC-05
- Discards (01.2): STM-03[out-of-scope]
- Downgrades of obligatorio/relevante_arquitectura: none
- Probe candidates rejected: none
- Inherited assumptions marked dubious in 01.1: none

## 4. What remains open
- DFR-01: governs REQ-05 | stage implementation | closure: baseline SNR measurement on representative FM captures | bracket {'cota_inferior': 3, 'cota_superior': 10, 'unidad': 'dB'} | material=False
- 'Not acceptable until closure' (computed): AC-05, DFR-01, REQ-05

## 5. Gate result
- **G01-1** [pass] - Input integrity (frozen+hash, zero inherited OQ, snapshots, seeded intact)
- **G01-2** [pass] - Bounding ternary + dimensional coherence for every quantitative REQ and LIM
- **G01-3** [pass] - Feasibility: no REQ/AC exceeds the LIM it cites
- **G01-4** [pass] - Every mandatory REQ has a complete AC (5 elements, or 4 + bracket + DFR)
- **G01-5** [pass] - K1/K2/K3 backward coverage disposed 100%
- Inherited: citations literal; zero open OQ -> pass
- Near-zero-cost: STM E2 disposed; DFR form -> pass

**Coverage by upstream item (sufficiency is NOT judged by the gate):**
  - OBJ-01: REQ-01 <= single requirement
  - OBJ-02: REQ-02 <= single requirement
  - OBL-01: REQ-04 <= single requirement
  - SCP-01: REQ-03 <= single requirement
  - SCP-02: REQ-01 <= single requirement

## 6. Pending decision (human judgement, not a gate)
1. Is each requirement necessary and correct? (no mechanical check)
2. Is coverage sufficient? (see the per-objective table above)
3. Is each deferral immaterial? (brackets shown in section 4)
4. **Can Ctx 02 compare alternatives without inventing?** - the contract question

**Computed verdict: `APROBAR_CON_APLAZAMIENTO`.** An open DFR exists, so the only available approval is **APROBAR CON APLAZAMIENTO**, carrying the deferral list and the 'not acceptable until closure' mark. This is the normal outcome, not a degraded one.

> ACTION REQUIRED: a person signs here -> `APROBAR` or `AJUSTAR`. The engine does not sign. `freeze` requires --approved-by.
