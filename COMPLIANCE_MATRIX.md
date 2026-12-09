# SYW compliance matrix: ISO/IEC 42001 and NIST AI RMF

Mapped against SYW spec **v1.0.0 (draft)**. SYW is a code of practice; this matrix supports a self-declaration of conformance to SYW (section 17), not a compliance claim against either framework.

> **First pass. No compliance or certification is claimed.** This maps where SYW *produces evidence towards* each requirement. It was mapped from public clause and category titles, not from the licensed ISO text. **Gap** means SYW doesn't address it. Fill gaps from a wider management system, not by stretching SYW.

Coverage: **Strong** means SYW directly generates the evidence · **Partial** means it contributes · **Gap** means it doesn't address it.

## ISO/IEC 42001:2023 (main clauses)

| Clause | Topic | SYW element | Coverage |
|---|---|---|---|
| 4 | Context of the organisation, AI system scope | Section 3 Scope, section 2 assumptions A1–A5 | Partial (no stakeholder or context analysis) |
| 5.1 | Leadership and commitment | Section 6 Responsible Person | Partial |
| 5.2 | AI policy | Section 1 core principle, section 4 claims, section 5 principles, section 17 conformance | Partial (not a formal policy document) |
| 5.3 | Roles, responsibilities, authorities | Section 6 Roles | Strong |
| 6.1 | Actions to address risks; AI risk assessment | Section 7 classes and classification criteria (reversibility, scale, who is affected) | Partial (classes by consequence, not likelihood) |
| 6.1.4 | AI system impact assessment | Section 7 "who is affected" criterion | Partial (per use, not a system-level assessment) |
| 6.2 | AI objectives | — | **Gap** |
| 7.2–7.3 | Competence, awareness | Section 6 competence to authorise, `authoriser_statement`, SYW-CARD | Partial (competence is self-stated, not assessed) |
| 7.5 | Documented information | Section 10 use record and required evidence, ledger, P9, personal-data rule | Strong |
| 8.1 | Operational planning and control | Section 8 method, section 9 permit, Stage 5 agent mandates | Strong |
| 8.2–8.4 | Risk assessment / treatment / impact in operation | Section 7 controls, section 11 | Partial |
| 9.1 | Monitoring, measurement, evaluation | Section 8 Stage 2 Test, section 12 cadence | Strong |
| 9.2 | Internal audit | Section 12 Inspection Report (incl. approval process) | Partial (single operator, no independence) |
| 9.3 | Management review | Section 16 review date | Partial |
| 10.1–10.2 | Improvement, nonconformity and corrective action | Section 11 grades, correction entries | Strong |

## ISO/IEC 42001 Annex A (control objectives)

| Annex A | Topic | SYW element | Coverage |
|---|---|---|---|
| A.2 | Policies related to AI | Section 4, section 5 | Partial |
| A.3 | Internal organisation | Section 6 roles and competence rule | Partial |
| A.4 | Resources for AI systems | Section 10 ai_provider / ai_model / instruction_hashes, section 15 | Partial |
| A.5 | Assessing impacts of AI systems | Section 7 classification criteria | Partial |
| A.6 | AI system life cycle | Section 8 (use stage only) | Partial (no design or training) |
| A.7 | Data for AI systems | input_hashes, source_refs, section 10 personal-data rule | Partial (provenance and erasure, not quality) |
| A.8 | Information for interested parties | Section 12 reports, section 13 limits, section 10 required-evidence questions | Partial |
| A.9 | Use of AI systems | Whole method, incl. agent mandates | Strong |
| A.10 | Third-party and customer relationships | ai_provider, vendor-change limit | Partial |

## NIST AI RMF 1.0

| Function / category | Topic | SYW element | Coverage |
|---|---|---|---|
| GOVERN 1 | Policies, processes, procedures | Section 4, section 5, section 8, section 17 | Partial |
| GOVERN 2 | Accountability structures | Section 1 core principle, section 6, P6, HAL seal, mandates | Strong |
| GOVERN 3 | Workforce diversity and inclusion | — | **Gap** |
| GOVERN 4 | Risk-aware culture | A1–A5, P1, P8 | Partial |
| GOVERN 5 | Engagement with external stakeholders | P7, Stage 4 verification procedure | Partial |
| GOVERN 6 | Third-party risk | ai_provider, vendor limit | Partial |
| MAP 1 | Context established | Section 3 | Partial |
| MAP 2 | System categorised | Section 7 classes and criteria | Strong |
| MAP 3 | Capabilities, benefits, costs | — | **Gap** |
| MAP 4 | Third-party component risks | Section 13 vendor changes | Partial |
| MAP 5 | Impacts on individuals and society | Section 7 "who is affected" criterion | Partial (per use only; nothing on society) |
| MEASURE 1 | Methods and metrics | Section 8 fault catalogue | Partial |
| MEASURE 2 | Trustworthiness evaluated | Stage 2 (containment only, not the model) | Partial |
| MEASURE 3 | Tracking risks over time | Section 12 cadence, CHANGELOG | Partial |
| MEASURE 4 | Feedback on measurement | Section 11 re-test after fix | Partial |
| MANAGE 1 | Risks prioritised and acted on | Section 11 grades and deadlines | Strong |
| MANAGE 2 | Strategies to maximise benefit, minimise harm | Section 7 controls, C3 refusal | Partial |
| MANAGE 3 | Third-party risks managed | ai_provider / ai_model / instruction_hashes recorded, section 13 vendor changes | Partial |
| MANAGE 4 | Treatments documented and monitored | Section 12 remedial actions, mandate sampling | Strong |

## Main gaps, in order of importance
1. **Impact assessment** at system level, and on society (42001 6.1.4 / A.5, NIST MAP 5). v1.0's "who is affected" criterion covers single uses only.
2. **Independence**: one operator means internal audit has no independence (42001 9.2)
3. **Objectives and benefits** (42001 6.2, NIST MAP 3)
4. **Data quality**, as opposed to data provenance (A.7)
5. **Competence assurance**: section 6 competence is self-stated, not assessed (42001 7.2)
6. **Legal review** of the personal-data rule against UK GDPR
