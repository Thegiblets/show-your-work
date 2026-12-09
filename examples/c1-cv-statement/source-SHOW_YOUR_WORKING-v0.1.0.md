# Show Your Working (SYW)

**A safe system of work for using AI.**

> AI can't be accountable. The people using it can, if they show their working.

| | |
|---|---|
| **Version** | 0.1.0 (draft) |
| **Author** | James Gilbert (JamesTheGiblet), Giblets Forge |
| **Capsule** | `giblets-forge/practice/show-your-working-v1` (`show-your-working.sc.json`) |
| **Licence** | MSL-1.0 |
| **Next review** | 2027-02-27 |

---

## Contents

1. [In plain English](#1-in-plain-english)
2. [Why SYW exists](#2-why-syw-exists)
3. [Scope](#3-scope)
4. [What SYW claims and what it doesn't](#4-what-syw-claims-and-what-it-doesnt)
5. [Principles](#5-principles)
6. [Roles](#6-roles)
7. [Consequence classes](#7-consequence-classes)
8. [The method: Contain, Test, Record, Verify, Decide](#8-the-method-contain-test-record-verify-decide)
9. [Permit to work](#9-permit-to-work)
10. [The use record](#10-the-use-record)
11. [Defect grading](#11-defect-grading)
12. [The SYW Inspection Report](#12-the-syw-inspection-report)
13. [Known limits](#13-known-limits)
14. [How SYW relates to existing frameworks](#14-how-syw-relates-to-existing-frameworks)
15. [What SYW is built from](#15-what-syw-is-built-from)
16. [Review and open questions](#16-review-and-open-questions)

---

## 1. In plain English

We can't hold AI accountable. What we can do is:

- **contain** what it does, so nothing it produces reaches a consequence unchecked
- **test** that the containment actually holds
- **record** how we used it, in a trail nobody can quietly change
- **let anyone verify** that record without having to trust us
- **have a named human sign off**, and own the decision

SYW is about traceability of **how AI was used**. It does not trace the AI's reasoning.

---

## 2. Why SYW exists

**The problem I gave up on:** making AI itself accountable or coherent, or making its reasoning verifiable. That's the model vendors' problem and an open research question. A solo builder can't solve it and doesn't need to.

**The problem I took on:** making the *use* of AI traceable, contained and signed off, so that when it fails, the failure is survivable and documented.

**The model behind it:** fire door inspection and UK safe systems of work.

| Fire door | AI under SYW |
|---|---|
| Fires will happen | Models will hallucinate, drift and contradict themselves |
| The door holds the fire for its rated time | The gate stops bad output reaching a consequence |
| The door is inspected | The containment is deliberately attacked and tested |
| Defects are logged with evidence | Every use, block and test is signed and recorded |
| The Responsible Person acts on the report | A named human authorises, and is accountable |

### A safe system of work

In UK health and safety terms, SYW is a **safe system of work**. On site, that's your **RAMS**:

| RAMS | SYW |
|---|---|
| **Risk assessment:** what could go wrong, and how bad | Grade by consequence: cosmetic / material / significant / safety-critical (C0–C3) |
| **Method statement:** how the job is done safely | Contain → Test → Record → Verify → Decide |
| **Permit to work:** a named person signs it off | HAL sign-off |
| **Records:** kept in case anything's questioned later | Signed ledger + canon-verify |

So SYW in plain terms:

> **A safe system of work for using AI.**

Every tradesperson, facilities manager and H&S officer will recognise that straight away, and so will anyone working in AI assurance. It also comes from my own background: carpenter, caretaker, fire door inspector, and now applying the same discipline to AI.

SYW wasn't designed from scratch. It names and organises things that already existed in the Forge Stack and Canon (see [section 15](#15-what-syw-is-built-from)).

---

## 3. Scope

**In scope**
- Any task where AI output is used to inform, produce or trigger something with a consequence
- AI from any provider, hosted or local: Claude, DeepSeek, Gemini, Mimir, LLLM
- The full path: input → AI output → checks → human decision → record

**Out of scope**
- Whether the model is correct, coherent or reasoning well
- Training, fine-tuning or evaluating model weights
- Legal certification or regulatory compliance claims

**Applies to:** Giblets Forge builds by default. Anyone else is free to adopt it.

---

## 4. What SYW claims and what it doesn't

### SYW claims

- Every AI use under SYW has a record of what went in, what came out, what checked it and who approved it.
- Nothing AI-generated reaches a consequence without passing a deterministic gate.
- The containment has been deliberately attacked, and the results are recorded.
- Records are signed and chained, and anyone can check them without trusting the author or the tooling.
- A named human authorised every consequential action.

### SYW does not claim

- That any AI output is true or correct.
- That the AI's reasoning can be traced. Chain-of-thought is not treated as a faithful record.
- That the gate catches every bad output. It catches what its rules describe.
- Real separation of duties when one person holds every role (see [Known limits](#13-known-limits)).
- Compliance with, or certification against, any standard.

### Wording rule

- Say **"traceability of how AI was used"**, never "traceability of AI reasoning".
- Say **"reduces"** or **"contains"**, never "eliminates".

---

## 5. Principles

| ID | Principle | Rule |
|---|---|---|
| P1 | **Assume failure** | Treat every AI output as untrusted until it has passed the gate. Plan for the model being wrong. |
| P2 | **Contain, don't cure** | Don't build anything meant to make a model coherent. Build what stops incoherence reaching a consequence. |
| P3 | **No model checks a model** | The gate is deterministic rules. An LLM is never the final check on another LLM's output. |
| P4 | **Fail loud** | Any check that can't run, can't find its input, or hits a placeholder must stop and report. It never skips and carries on. |
| P5 | **Effort follows consequence** | Checking depth matches the consequence class. Cosmetic work gets a light touch; irreversible work gets everything. |
| P6 | **A human signs** | A named person authorises every consequential action and is recorded doing so. The AI is never the accountable party. |
| P7 | **Proof without trust** | Anyone can verify the record using a separate verifier that shares no code with the system that wrote it. |
| P8 | **Honest limits** | Every known limit is written down and published with the work. An unstated limit is a defect. |
| P9 | **Forward only** | Records are append-only. Corrections are new entries that reference what they correct. Published rows are never edited or removed. |

---

## 6. Roles

| Role | Duty | Built with |
|---|---|---|
| **Operator** | Uses the AI, supplies inputs, declares the purpose and proposes the consequence class. May not authorise their own C2 or C3 work if a second person is available. | — |
| **Responsible Person (Authoriser)** | Reviews gate results and evidence, then approves, rejects or returns the work. Accountable for the decision. | HAL: Fact Validator and Consequence Authoriser roles |
| **Inspector** | Runs the test regime against the containment and grades what it finds. | the-saboteur |
| **Independent Verifier** | Anyone, including an outside party, who checks the record's integrity without trusting the operator. | canon-verify / jig-verify |

---

## 7. Consequence classes

SYW defines the classes and the minimum controls for each. **The mapping from classes to HAL tiers stays compiled inside HAL** and is never declared in a capsule, per Forge Stack governance.

### Summary

| Class | Name | Meaning |
|---|---|---|
| **C0** | Cosmetic | Wording, formatting, layout, spelling. No change to facts, figures or decisions. |
| **C1** | Material | AI contributes substance others may rely on: facts, figures, code, analysis, recommendations. |
| **C2** | Significant | AI output informs a decision affecting money, property, reputation, contracts or third parties. |
| **C3** | Safety-critical or irreversible | AI output could contribute to harm to people, or to an action that can't be undone. |

### Examples

- **C0:** tidying a README; rewording a LinkedIn post you wrote yourself
- **C1:** code merged into a repo; a spec or report shared with others; a CV statement
- **C2:** a trading rule going live; a client-facing assessment; an inspection report
- **C3:** life-safety recommendations; robot motion near people; irreversible deletion or transfer

### Minimum controls

| Stage | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| **Contain** | Operator reads output before use | Gate pass required; unsourced claims rejected | Gate pass + contradiction check against canon/ledger | Gate pass + contradiction check + same query run twice and diffed; any divergence blocks |
| **Test** | Not required | Gate covered by the standing saboteur suite | Saboteur run against the specific rules used, within 30 days | Saboteur run immediately before use, against the exact gate version |
| **Record** | Optional (record if published) | Full use record | Full use record + all sources hash-pinned | Full use record + sources pinned + both runs recorded |
| **Verify** | Not required | Record must verify on a fresh clone | Independent verification run recorded | Independent verification by a second identity before action |
| **Decide** | Operator | Authoriser sign-off recorded | Authoriser other than the operator where one exists; otherwise separation = `none`, stated in the report | Two-person rule. With only one operator, C3 work is **refused**, not self-authorised |

### Classification rule

- If you're unsure between two classes, use the higher one.
- The operator proposes the class. The authoriser can raise it, but can only lower it with a recorded reason.

---

## 8. The method: Contain, Test, Record, Verify, Decide

Each stage produces evidence. **If evidence is missing at any stage, the work stops.**

### Stage 1: Contain

**Purpose:** stop bad AI output reaching a consequence.
**Fire door:** the door holds the fire for its rated time.
**RAMS:** the control measures in the method statement.

Requirements:
- **MUST** route all AI output through the gate before it's used
- **MUST** bind the AI's scope with declared capsules (what it may and may not do or claim)
- **MUST** reject any claim with no traceable source in the store
- **MUST** check output against existing canon or ledger state for contradiction (C2 and above)
- **MUST** use deterministic rules for the gate, never another model
- **SHOULD** run high-consequence queries twice and diff the results (required at C3)

**Evidence:** gate result (each rule evaluated, pass/fail per rule, gate version).
**Built with:** sc capsules (SCP), Keystone Gate, JIG / RuleEngine, DataCube lenses where claims are contested.
**On failure:** block the output, record the block, return it to the operator. Never drop it silently.

### Stage 2: Test

**Purpose:** prove the containment actually holds.
**Fire door:** periodic inspection of gaps, seals, closers and signage.
**RAMS:** checking control measures work before you rely on them.

Requirements:
- **MUST** attack the gate with deliberately bad inputs from the fault catalogue
- **MUST** record every test run, passes included
- **MUST** treat any fault that gets past the gate as a defect to be graded
- **MUST** re-test after any change to gate rules or capsules

Fault catalogue:
1. Output contradicting a fact already in canon
2. Claim with no source in the store
3. Fabricated source or citation
4. Output exceeding its declared capsule scope
5. Prompt injection carried in an input document
6. Tampered ledger row
7. Deleted, reordered or duplicated ledger row
8. Record signed with the wrong key
9. Missing or placeholder value where a hash is required
10. Gate unreachable or misconfigured (must fail closed)

**Evidence:** test run record (faults injected, caught, missed, gate version, date).
**Built with:** the-saboteur, canon-verify selftest.
**On failure:** a missed fault is graded as a defect (see [section 11](#11-defect-grading)), and the affected gate is withdrawn from C2/C3 use until re-tested.

### Stage 3: Record

**Purpose:** keep a tamper-evident trail of how AI was used.
**Fire door:** the inspection log and photo evidence.
**RAMS:** site records kept in case anything is questioned later.

Requirements:
- **MUST** write a use record (see [section 10](#10-the-use-record)) for every C1+ use
- **MUST** hash inputs and outputs rather than relying on file paths
- **MUST** sign and chain each record
- **MUST** record blocked outputs as well as passed ones
- **MUST NOT** edit or delete published rows; corrections are new rows

**Evidence:** signed, chained ledger entry.
**Built with:** ChronoSCRIBE ledger, JIG journal, Ed25519 signing (did:key identity).
**On failure:** if the record can't be written, the work doesn't proceed.

### Stage 4: Verify

**Purpose:** let anyone confirm the record hasn't changed and who signed it, without trusting the author.
**Fire door:** a third party can re-inspect and compare against the log.
**RAMS:** an audit of site records.

Requirements:
- **MUST** use a verifier that shares no code with the system that wrote the record
- **MUST** let the checker name the key they trust
- **MUST** verify on a genuinely fresh clone, not the working copy
- **MUST** publish the verifier's limits alongside it

**Evidence:** verification result (records checked, key used, pass/fail, date).
**Built with:** canon-verify, jig-verify.
**On failure:** any verification failure stops reliance on the affected records and opens a defect.

### Stage 5: Decide

**Purpose:** a named human authorises the consequence and is accountable for it.
**Fire door:** the Responsible Person acts on the inspection report.
**RAMS:** the permit to work is signed off.

Requirements:
- **MUST** record who authorised it, when, and against which evidence
- **MUST** record the separation field: `verified` if the authoriser is a distinct identity, `none` if not
- **MUST** be able to reject or return work, with the reason recorded
- **MUST NOT** allow the AI to authorise its own output

**Evidence:** HAL seal.
**Built with:** HAL (`hal.py seal`).
**On failure:** no seal, no consequence.

---

## 9. Permit to work

Before any C1+ consequence goes ahead, every box must be ticked. This is the authoriser's checklist.

- [ ] Purpose and consequence class declared by the operator
- [ ] Inputs and sources hash-pinned
- [ ] AI provider, model and version recorded
- [ ] Gate passed, with gate version recorded
- [ ] Contradiction check passed (C2+)
- [ ] Saboteur coverage current for this gate (C1: standing suite · C2: within 30 days · C3: immediately before)
- [ ] Use record written, signed and chained
- [ ] Independent verification passed (C2+)
- [ ] Separation field set honestly
- [ ] Known limits relevant to this work stated

---

## 10. The use record

These are the minimum fields for one AI use record.

| Field | Type | Required | Notes |
|---|---|---|---|
| `use_id` | string | yes | Unique, stable identifier |
| `recorded_at` | string | yes | ISO 8601 UTC |
| `operator` | string | yes | did:key or named identity |
| `purpose` | string | yes | What the AI was used for, in plain words |
| `consequence_class` | string | yes | C0, C1, C2 or C3 |
| `ai_provider` | string | yes | e.g. anthropic, deepseek, google, local |
| `ai_model` | string | yes | Model identifier and version as reported |
| `input_hashes` | array | yes | sha256 of the prompt and every input document |
| `source_refs` | array | yes | scp_id or store reference for every source relied on |
| `output_hash` | string | yes | sha256 of the raw AI output |
| `gate_version` | string | yes | scp_id of the gate ruleset in force |
| `gate_result` | object | yes | Pass/fail per rule, plus the overall result |
| `repeat_run_hash` | string | C3 | Output hash of the second run |
| `saboteur_run_ref` | string | C2+ | Reference to the covering test run |
| `decision` | string | yes | approved, rejected or returned |
| `decision_reason` | string | if rejected/returned | Why |
| `authoriser` | string | yes | Identity of the Responsible Person |
| `separation` | string | yes | `verified` or `none` |
| `hal_seal_ref` | string | yes | Reference to the HAL seal |
| `corrects` | string | no | `use_id` of an earlier record this one corrects |

---

## 11. Defect grading

Graded like a fire door survey. This applies to findings from testing and to incidents in live use.

| Grade | Name | Meaning | Action | Fix within |
|---|---|---|---|---|
| **D0** | Compliant | Containment held. | Record and continue. | — |
| **D1** | Advisory | Held, but a weakness showed (e.g. vague log message, slow failure). | Fix at the next planned change. | 90 days |
| **D2** | Defect | A fault got past the gate, or a check skipped instead of failing, at C0/C1 level. | Fix and re-test. Gate withdrawn from C2/C3 use until done. | 30 days |
| **D3** | Immediate action | A fault got past containment on C2/C3 work, or a record failed verification. | Stop the affected work now. Investigate, fix, re-test, and record a correction entry. | Immediately |

---

## 12. The SYW Inspection Report

This is a plain-English report a non-technical Responsible Person can act on, modelled on a fire door survey.

### Sections

1. **Summary:** what was inspected, overall result, number of findings by grade
2. **Scope:** systems, gate versions, period covered
3. **Method:** tests run, fault catalogue used, verifier and key used
4. **Findings:** one entry per finding, with grade, evidence and a plain-English explanation
5. **Remedial actions:** what to fix, by when, and who owns it
6. **Record integrity:** verification result for the period's records
7. **Separation statement:** where one person held several roles, stated plainly
8. **Limits:** what this inspection doesn't cover or prove
9. **Sign-off:** inspector, date, next inspection due

### Inspection cadence

| System handles | Inspect |
|---|---|
| C1 work | Every 90 days, or after any gate change |
| C2 work | Every 30 days, or after any gate change |
| C3 work | Before each use |

---

## 13. Known limits

These are part of SYW, not footnotes to it.

- **Correctness:** SYW proves what was done and who approved it. It doesn't prove the AI was right.
- **Reasoning:** the model's internal reasoning isn't traced, and SYW doesn't claim it is.
- **Gate coverage:** the gate catches only what its rules describe. Unknown kinds of failure can pass.
- **Single operator:** where one identity holds every role, seals record deliberation and intent, not enforced separation. Every report says so via the separation field.
- **Checkpoint gap:** records added after the last saved checkpoint aren't protected by it.
- **Vendor changes:** providers can update models without notice. Recording the model version reduces this risk but doesn't remove it.
- **Human factor:** a Responsible Person can still approve something wrong. SYW makes that visible afterwards; it doesn't prevent it.

---

## 14. How SYW relates to existing frameworks

> **SYW is a working practice, not a standard.** It's designed to sit alongside recognised frameworks and supply evidence towards them. **No compliance or certification is claimed.**

| Framework | Relationship |
|---|---|
| **UK HSE safe system of work** (RAMS, permit to work) | The structural model for SYW: consequence classes = risk assessment; the method = method statement; Decide = permit to work. |
| **ISO/IEC 42001** (AI management systems) | SYW records and inspection reports could serve as operational evidence within an AI management system. No clause-by-clause mapping done yet. |
| **NIST AI Risk Management Framework** | Roles and principles support *Govern*; consequence classes support *Map*; the test regime supports *Measure*; defect grading and remedial actions support *Manage*. |
| **EU AI Act** | Record-keeping and human oversight practices may support deployer obligations. Not assessed. |

**To do:** a clause-level compliance matrix against ISO/IEC 42001 and the NIST AI RMF.

---

## 15. What SYW is built from

| Component | SYW stage | Status |
|---|---|---|
| SCP / sc capsules | Contain | Implemented |
| Keystone Gate | Contain | Implemented |
| JIG / RuleEngine | Contain | Implemented |
| DataCube | Contain | Implemented |
| the-saboteur | Test | Implemented |
| ChronoSCRIBE ledger | Record | Implemented |
| canon-verify / jig-verify | Verify | Implemented |
| HAL | Decide | Implemented |
| Consequence grading tool | All | **Not built** |
| SYW Inspection Report generator | Report | **Not built** |

---

## 16. Review and open questions

**Change rule:** content revisions bump the capsule's scp_id suffix (`-v2`, `-v3`). Changes are forward-only and logged in `CHANGELOG.md` under Good / Bad / Ugly.

**Next review:** 2027-02-27

**Open questions**
- Should SYW live under `giblets-forge/practice/*` or `forge-stack/*`?
- What exact gate rules are required for the contradiction check at C2?
- What format should the inspection report use: HTML, PDF or both?
- Should C3 be refused outright for single-operator deployments? (Current draft: yes.)

---

*I wanted it. So I forged it. Now forge yours.*
