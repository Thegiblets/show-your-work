# Show Your Working (SYW)

**A code of practice for the safe use of AI.**

> AI can't be accountable. The people using it can, if they show their working.

| | |
|---|---|
| **Version** | 1.1.3 (draft) |
| **Author** | James Gilbert (JamesTheGiblet), Giblets Forge |
| **Capsule** | `giblets-forge/practice/show-your-working-v6` (`show-your-working.sc.json`) |
| **Licence** | CC BY 4.0 (method and docs) · MIT (tools) — see [LICENSE](LICENSE) |
| **Next review** | 2027-03-04 |
| **See also** | [Induction card](SYW-CARD.md) · [Templates](templates/) · [Worked example](examples/c1-cv-statement/README.md) · [Ledger](ledger/README.md) · [Tools](tools/README.md) · [Compliance matrix](COMPLIANCE_MATRIX.md) · [Project Assurance Framework](PROJECT_ASSURANCE.md) · [Changelog](CHANGELOG.md) |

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
17. [Conformance](#17-conformance)

---

## 1. In plain English

AI systems can produce useful output. They can also produce output that is wrong, misleading, made up or harmful, and they can do it without any obvious warning.

The core principle of SYW is:

> **AI generates. Humans remain accountable.**

No AI system is treated as an accountable party. Responsibility stays with the person, team or organisation that chooses to act on what it produced.

We can't hold AI accountable. What we can do is:

- **contain** what it does, so nothing it produces reaches a consequence unchecked
- **test** that the containment actually holds
- **record** how we used it, in a trail nobody can quietly change
- **let anyone verify** that record without having to trust us
- **have a named human sign off**, and own the decision

SYW doesn't try to make AI accountable, explain its reasoning or guarantee it's correct. The aim isn't perfect AI. It's safe, traceable and accountable *use* of AI. SYW is about traceability of **how AI was used**. It does not trace the AI's reasoning.

---

## 2. Why SYW exists

**The problem I gave up on:** making AI itself accountable or coherent, or making its reasoning verifiable. That's the model vendors' problem and an open research question. A solo builder can't solve it and doesn't need to.

**The problem I took on:** making the *use* of AI traceable, contained and signed off, so that when it fails, the failure is survivable and documented.

**The model behind it:** fire door inspection and UK safe systems of work. An inspector can't make a fire door safe. They inspect it against a standard, record what they find and put their name to it. The accountability sits with the process and the people, not the door.

| Fire door | AI under SYW |
|---|---|
| Fires will happen | Models will hallucinate, drift and contradict themselves |
| The door holds the fire for its rated time | The gate stops bad output reaching a consequence |
| The door is inspected | The containment is deliberately attacked and tested |
| Defects are logged with evidence | Every use, block and test is signed and recorded |
| The Responsible Person acts on the report | A named human authorises, and is accountable |

### A safe system of work

In UK health and safety terms, SYW describes a **safe system of work**. On site, that's your **RAMS**:

| RAMS | SYW |
|---|---|
| **Risk assessment:** what could go wrong, and how bad | Grade by consequence: cosmetic / material / significant / safety-critical (C0–C3) |
| **Method statement:** how the job is done safely | Contain → Test → Record → Verify → Decide |
| **Permit to work:** a named person signs it off | HAL sign-off |
| **Records:** kept in case anything's questioned later | Signed ledger + canon-verify |

Every tradesperson, facilities manager and H&S officer will recognise that straight away, and so will anyone working in AI assurance. It also comes from my own background: carpenter, caretaker, fire door inspector, and now applying the same discipline to AI.

### Fundamental assumptions

| ID | Assumption | What follows |
|---|---|---|
| A1 | **AI can fail** | Every AI output is untrusted until it has been checked. |
| A2 | **Checking matters more than generating** | Producing output is easy. Establishing whether it can be relied on is the hard part. |
| A3 | **Accountability belongs to people** | Only people can be accountable for consequences. |
| A4 | **Records matter** | If a decision can't be reconstructed afterwards, accountability can't be shown. |
| A5 | **Safe use needs evidence** | A claim of responsible use must be backed by records, tests and sign-off. |

Because AI failure can't be ruled out, SYW concentrates on containment, inspection, verification, record keeping and accountability, not on trying to prove the AI is right.

SYW wasn't designed from scratch. It names and organises things that already existed in the Forge Stack and Canon (see [section 15](#15-what-syw-is-built-from)).

---

## 3. Scope

SYW applies whenever AI contributes to an outcome with a consequence. **It governs use, not technology.**

**In scope**
- Any task where AI output is used to inform, produce or trigger something with a consequence: reports, assessments, recommendations, code, specifications, decisions, professional documents
- Automation and agent systems, where AI output triggers actions without a person reading each one (see [Stage 5](#stage-5-decide), *Agents and automation*)
- **AI used to build a system**, as well as AI running inside it: code, documents, tests and configuration produced with AI assistance (see [Stage 5](#stage-5-decide), *AI used to build*)
- AI from any provider, hosted or local: Claude, ChatGPT, Gemini, Copilot, DeepSeek, Mimir, LLLM, and whatever comes next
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
- Nothing AI-generated reaches a C1+ consequence without passing a deterministic gate. At C0 the control is the operator reading the output.
- The containment has been deliberately attacked, and the results are recorded.
- Records are signed and chained, and anyone can check them without trusting the author or the tooling.
- A named human authorised every consequential action, or the bounded mandate an agent acted under.

### SYW does not claim

- That any AI output is true or correct, or that AI can be trusted.
- That the AI's reasoning can be traced or inspected. Chain-of-thought is not treated as a faithful record.
- That the gate catches every bad output. It catches what its rules describe.
- That every failure can be prevented.
- Real separation of duties when one person holds every role (see [Known limits](#13-known-limits)).
- Compliance with, or certification against, any standard. SYW is a code of practice (see [section 14](#14-how-syw-relates-to-existing-frameworks)).

### Wording rule

- Say **"traceability of how AI was used"**, never "traceability of AI reasoning".
- Say **"reduces"** or **"contains"**, never "eliminates".
- Say **"conforms to SYW"**, never "certified" or "compliant with the SYW standard".

---

## 5. Principles

| ID | Principle | Rule |
|---|---|---|
| P1 | **Assume failure** | Treat every AI output as untrusted until it has passed the gate (at C0, until the operator has read it). Plan for the model being wrong. |
| P2 | **Contain before consequence** | AI output passes through controls before it affects people, systems or decisions. Don't build anything meant to make a model coherent; build what stops incoherence reaching a consequence. |
| P3 | **No model checks a model** | The gate is deterministic rules, followed by human review. An AI system is never the final check on another AI system's output. |
| P4 | **Fail closed** | Any check that can't run, can't find its input, or hits a placeholder stops the work and reports why. It never skips and carries on. Missing evidence is never treated as a pass. |
| P5 | **Effort follows consequence** | Checking depth matches the consequence class. Cosmetic work gets a light touch; irreversible work gets everything. |
| P6 | **A human signs** | A named person authorises every consequential action, or the bounded mandate it runs under, and is recorded doing so. The AI is never the accountable party. |
| P7 | **Proof without trust** | Anyone can verify the record using a separate verifier that shares no code with the system that wrote it. |
| P8 | **Honest limits** | Every known limit is written down and published with the work. An unstated limit is a defect. |
| P9 | **Forward only** | Records are append-only. Corrections are new entries that reference what they correct. Published rows are never edited or removed. Personal data is kept out of the chained record so it can be erased without breaking this rule (see [section 10](#personal-data)). |

---

## 6. Roles

| Role | Duty | Built with |
|---|---|---|
| **Operator** | Uses the AI, supplies inputs and instructions, declares the purpose and proposes the consequence class. May not authorise their own C2 work if a second person is available, and may never authorise their own C3 work. | — |
| **Responsible Person (Authoriser)** | Reviews gate results and evidence, then approves, rejects or returns the work. Accountable for the decision. Must meet the competence rule below. | HAL: Fact Validator and Consequence Authoriser roles |
| **Inspector** | Runs the test regime against the containment and grades what it finds. | the-saboteur |
| **Independent Verifier** | Anyone, including an outside party, who checks the record's integrity without trusting the operator. | canon-verify / jig-verify |

### Competence to authorise

A sign-off is only worth as much as the person giving it. An authoriser who can't actually check the work is a rubber stamp. For C1+ work the authoriser **MUST** be able to state, and the record **MUST** carry, that they had:

- **Competence:** the knowledge to judge this kind of output (code, law, safety, finance, and so on)
- **Time:** enough time to review the evidence, not just the summary
- **Information:** access to the inputs, the output, the gate result and the known limits

If any of the three is missing, the authoriser **MUST** return the work, not approve it. At C2+ the authoriser **SHOULD** record what they actually checked, not just that they approved.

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

### Classification criteria

Classify by what could happen, not by what kind of task it is. "A financial decision" can be an expense claim or a major investment. Score the use on each of the three criteria below. **The class is the highest class any one criterion reaches.**

| Criterion | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| **Reversibility:** if it's wrong, can it be undone? | Trivially, no trace | Yes, with rework | Only with cost, delay or formal correction | No, or only after harm is done |
| **Scale:** how much rides on it? | Nothing beyond presentation | Work others will build on | Money, contracts, reputation or property that matter to the organisation | Health, safety, liberty, or losses the organisation could not absorb |
| **Who is affected:** whose interests are touched? | Only the operator | The team or immediate users | Customers, clients, the public or other third parties | People who could be physically harmed or seriously disadvantaged |

Each organisation that adopts SYW **SHOULD** set its own thresholds for "matter" and "could not absorb" (for example, a money figure) and publish them with its records.

### Examples

- **C0:** tidying a README; rewording a LinkedIn post you wrote yourself
- **C1:** code merged into a repo; a spec or report shared with others; a CV statement
- **C2:** a trading rule going live; a client-facing assessment; an inspection report; a contract decision
- **C3:** life-safety recommendations; medical recommendations; robot motion near people; irreversible deletion or transfer

### Minimum controls

| Stage | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| **Contain** | Operator reads output before use | Gate pass required; unsourced claims rejected | Gate pass + contradiction check against canon/ledger | Gate pass + contradiction check + same query run twice and diffed; any divergence blocks |
| **Test** | Not required | Gate covered by the standing saboteur suite | Saboteur run against the specific rules used, within 30 days | Saboteur run immediately before use, against the exact gate version |
| **Record** | Optional (record if published) | Full use record | Full use record + all sources hash-pinned | Full use record + sources pinned + both runs recorded |
| **Verify** | Not required | Record must verify on a fresh clone | Independent verification run recorded | Independent verification by a second identity before action |
| **Decide** | Operator | Authoriser sign-off recorded, with competence statement | Authoriser other than the operator where one exists; otherwise separation = `none`, stated in the report | Two-person rule. With only one operator, C3 work is **refused**, not self-authorised |

This table is the single source of what each class requires. [Section 17](#17-conformance) refers back to it.

### Classification rule

- If you're unsure between two classes, use the higher one.
- The operator proposes the class. The authoriser can raise it, but can only lower it with a recorded reason.

---

## 8. The method: Contain, Test, Record, Verify, Decide

Each stage produces evidence. **If evidence is missing at any stage, the work stops** (P4).

### Stage 1: Contain

**Purpose:** stop bad AI output reaching a consequence.
**Fire door:** the door holds the fire for its rated time.
**RAMS:** the control measures in the method statement.

Requirements:
- **MUST** route all C1+ AI output through the gate before it's used (C0: the operator reads it before use)
- **MUST** bind the AI's scope with declared capsules (what it may and may not do or claim)
- **MUST** reject any claim with no traceable source in the store
- **MUST** check output against existing canon or ledger state for contradiction (C2 and above)
- **MUST** use deterministic rules for the gate, never another model
- **MUST** make the gated path the **only** path to a consequence. Any other route that can publish, deploy, send or act (a second pipeline, a hosting platform's own builder, a manual upload, a default setting) must be removed or blocked, and its absence checked. A gate that can be bypassed doesn't contain anything.
- **SHOULD** run high-consequence queries twice and diff the results (required at C3)

Typical controls: rule validation, source checks, contradiction checks, scope restrictions, schema validation.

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
11. A second path to the consequence that bypasses the gate (for example, another publishing pipeline)

**Evidence:** test run record (faults injected, caught, missed, gate version, date).
**Built with:** the-saboteur, canon-verify selftest.
**On failure:** a missed fault is graded as a defect (see [section 11](#11-defect-grading)), and the affected gate is withdrawn from C2/C3 use until re-tested.

### Stage 3: Record

**Purpose:** keep a tamper-evident trail of how AI was used.
**Fire door:** the inspection log and photo evidence.
**RAMS:** site records kept in case anything is questioned later.

Requirements:
- **MUST** write a use record (see [section 10](#10-the-use-record)) for every C1+ use
- **MUST** record the model and version, and the instructions it was given (system prompt, tool and agent configuration), as well as the inputs, so the use can be reconstructed
- **MUST** hash inputs and outputs rather than relying on file paths
- **MUST** sign and chain each record
- **MUST** record blocked outputs as well as passed ones
- **MUST NOT** put personal data in the chained record itself (see [Personal data](#personal-data))
- **MUST NOT** edit or delete published rows; corrections are new rows

**Evidence:** signed, chained ledger entry.
**Built with:** ChronoSCRIBE ledger, JIG journal, Ed25519 signing (did:key identity).
**On failure:** if the record can't be written, the work doesn't proceed.

### Stage 4: Verify

**Purpose:** let anyone confirm the record hasn't changed and who signed it, without trusting the author, the tool or the organisation.
**Fire door:** a third party can re-inspect and compare against the log.
**RAMS:** an audit of site records.

Requirements:
- **MUST** use a verifier that shares no code with the system that wrote the record
- **MUST** let the checker name the key they trust
- **MUST** verify on a genuinely fresh clone, not the working copy
- **MUST** publish the verifier's limits alongside it
- **MUST**, where the output is published or deployed, confirm that **what is live is what was checked**: fetch the live output and compare its hash with the checked output. A gate checks what it's given; publishing settings, caches and hosting builders can put something else live.

How to verify, step by step:
1. Get a fresh copy of the records and the artefacts they pin, from a source the operator can't silently change.
2. Obtain the signer's public key by a separate route (not from the records themselves).
3. Run the independent verifier with that key and the latest published checkpoint.
4. Re-hash every pinned input and output and compare with the record.
5. Where the output is live (a website, a deployed service, a published document), fetch it and compare its hash with the checked output.
6. Record the result: records checked, key used, checkpoint, live-output match, pass/fail, date and who ran it.

**Evidence:** verification result (records checked, key used, pass/fail, date).
**Built with:** canon-verify, jig-verify.
**On failure:** any verification failure stops reliance on the affected records and opens a defect.

### Stage 5: Decide

**Purpose:** a named human authorises the consequence and is accountable for it.
**Fire door:** the Responsible Person acts on the inspection report.
**RAMS:** the permit to work is signed off.

Requirements:
- **MUST** record who authorised it, when, and against which evidence
- **MUST** record the authoriser's competence statement (see [section 6](#competence-to-authorise))
- **MUST** record the separation field: `verified` if the authoriser is a distinct identity, `none` if not
- **MUST** be able to reject or return work, with the reason recorded
- **MUST NOT** allow the AI to authorise its own output

**Evidence:** HAL seal.
**Built with:** HAL (`hal.py seal`).
**On failure:** no seal, no consequence.

#### Agents and automation

An agent may take hundreds of actions. A person can't approve each one, and pretending to is a rubber stamp. For agents and automated pipelines, the human authorises a **mandate** in advance, and the controls run on every action within it.

A mandate **MUST** state:
- the purpose and the consequence class of the actions it allows
- the actions, tools and systems allowed, and everything else is refused
- hard limits: number of actions, money, data, time, and when it expires
- the gate every action passes through before it takes effect
- a stop mechanism, and who may use it

Under a mandate:
- **MUST** gate and record every action individually. The mandate replaces per-action sign-off, not per-action containment or records.
- **MUST** stop the agent on any gate failure, limit breach or failed check (P4), and hand back to the authoriser
- **MUST** have a human review a recorded sample of actions, at a rate that rises with the class, and grade what they find as in [section 11](#11-defect-grading)
- **MUST NOT** cover C3 actions. Every C3 action needs its own two-person decision.

The mandate itself is a C1+ use: it gets a use record and a seal like any other.

#### AI used to build

Building a system with an AI assistant produces many changes in one working session. A use record for every prompt would be unworkable, and a record nobody keeps protects nobody. For build work, the **unit of record is the session** (or the pull request), and the stages map onto ordinary engineering controls:

| Stage | For AI used to build |
|---|---|
| **Contain** | Automated tests and checks must pass before any change is merged. The AI works under written instructions (for example a `CLAUDE.md`) that act as its mandate. The gated pipeline is the only one that can publish or deploy. |
| **Test** | The checks themselves are tested, by deliberately breaking things and confirming the checks catch it. |
| **Record** | One use record per session or pull request: the model and version, a hash of the instructions in force, what the session was for, and the commits it produced. Version control history is the detailed trail. |
| **Verify** | Anyone can re-run the checks on a fresh clone and compare commit hashes with the record. Signed commits strengthen this. Where the build is published or deployed, confirm that what's live matches what was checked. |
| **Decide** | A named person reviews and approves each commit or merge. **The AI never merges or publishes its own work.** |

Requirements:
- **MUST** classify build work by what the system will do, not by how much code changed. Code for a C2 system is C2 work.
- **MUST** record every session that produced merged changes, including sessions whose changes were later reverted.
- **MUST** mark AI-assisted commits (for example with a `Co-Authored-By` line) so they can be traced to a session.
- **MUST NOT** let an AI session approve, merge, push or release its own changes. Technical controls that enforce this (such as a hook that blocks pushes) **SHOULD** be used and recorded.
- **SHOULD** keep the session's instructions under version control, so the hash in the record can be checked.

---

## 9. Permit to work

Before any C1+ consequence goes ahead, every box must be ticked. This is the authoriser's checklist. A fillable version is in [templates/permit-to-work.md](templates/permit-to-work.md).

- [ ] Purpose and consequence class declared by the operator, with the classification criteria considered
- [ ] Inputs and sources hash-pinned
- [ ] AI provider, model and version recorded
- [ ] Instructions given to the AI recorded (system prompt, tool or agent configuration)
- [ ] Gate passed, with gate version recorded
- [ ] Contradiction check passed (C2+)
- [ ] Saboteur coverage current for this gate (C1: standing suite · C2: within 30 days · C3: immediately before)
- [ ] Use record written, signed and chained, with no personal data in the chained record
- [ ] Independent verification passed (C2+)
- [ ] Authoriser competence, time and information stated
- [ ] Separation field set honestly
- [ ] Mandate in force and within its limits (agents and automation only)
- [ ] Known limits relevant to this work stated

---

## 10. The use record

### Required evidence

For any consequential AI use, you must be able to answer these eight questions from the record. If you can't, the use doesn't conform to SYW.

1. What was the AI used for?
2. What information and instructions was it given?
3. What did it produce?
4. What controls were applied?
5. Did they pass?
6. Who approved its use?
7. When was that approval given?
8. Can the record be independently verified?

### Fields

These are the minimum fields for one AI use record. Blank forms: [use-record.md](templates/use-record.md) (paper) and [use-record.json](templates/use-record.json) (machine-readable).

| Field | Type | Required | Notes |
|---|---|---|---|
| `use_id` | string | yes | Unique, stable identifier |
| `recorded_at` | string | yes | ISO 8601 UTC |
| `operator` | string | yes | did:key or named identity |
| `purpose` | string | yes | What the AI was used for, in plain words |
| `consequence_class` | string | yes | C0, C1, C2 or C3 |
| `ai_provider` | string | yes | e.g. anthropic, openai, deepseek, google, local |
| `ai_model` | string | yes | Model identifier and version as reported |
| `instruction_hashes` | array | yes | sha256 of the system prompt, tool definitions and agent configuration in force |
| `input_hashes` | array | yes | sha256 of the prompt and every input document |
| `source_refs` | array | yes | scp_id or store reference for every source relied on |
| `output_hash` | string | yes | sha256 of the raw AI output |
| `gate_version` | string | yes | scp_id of the gate ruleset in force |
| `gate_result` | object | yes | Pass/fail per rule, plus the overall result |
| `repeat_run_hash` | string | C3 | Output hash of the second run |
| `saboteur_run_ref` | string | C2+ | Reference to the covering test run |
| `mandate_ref` | string | agents | `use_id` of the mandate this action ran under |
| `personal_data` | boolean | yes | Whether any input or output holds personal data |
| `decision` | string | yes | approved, rejected or returned |
| `decision_reason` | string | if rejected/returned | Why |
| `authoriser` | string | yes | Identity of the Responsible Person |
| `authoriser_statement` | object | C1+ | Competence, time and information confirmed; at C2+, what was checked |
| `separation` | string | yes | `verified` or `none` |
| `hal_seal_ref` | string | yes | Reference to the HAL seal |
| `corrects` | string | no | `use_id` of an earlier record this one corrects |

### Personal data

Prompts and outputs often contain personal data, and data protection law (such as UK GDPR) can require it to be erased. A chained record can't be edited (P9). SYW resolves this by keeping the two apart:

- The chained record holds **hashes and references only**, never the personal data itself.
- The content is kept in a separate store, where it can be erased.
- Hashes of personal data **MUST** be keyed or salted, so they can't be reversed by guessing likely values. Destroying the key or salt makes the remaining hash meaningless.
- An erasure is recorded as a **new entry** that references the use it affects, says what was erased and why, and is signed like any other entry.

After erasure the record still shows that the use happened, what checked it and who approved it. It can no longer show what the content was. That's a stated limit (see [section 13](#13-known-limits)).

---

## 11. Defect grading

Graded like a fire door survey. This applies to findings from testing, from mandate sampling and to incidents in live use.

| Grade | Name | Meaning | Action | Fix within |
|---|---|---|---|---|
| **D0** | Compliant | Containment held. | Record and continue. | — |
| **D1** | Advisory | Held, but a weakness showed (e.g. vague log message, slow failure). | Fix at the next planned change. | 90 days |
| **D2** | Defect | A fault got past the gate, or a check skipped instead of failing, at C0/C1 level. | Fix and re-test. Gate withdrawn from C2/C3 use until done. | 30 days |
| **D3** | Immediate action | A fault got past containment on C2/C3 work, or a record failed verification. | Stop the affected work now. Investigate, fix, re-test, and record a correction entry. | Immediately |

---

## 12. The SYW Inspection Report

This is a plain-English report a non-technical Responsible Person can act on, modelled on a fire door survey. Reports so far: [SYW-IR-0001](reports/SYW-IR-0001.md), [SYW-IR-0002](reports/SYW-IR-0002.md). Inspection doesn't aim to show perfection. It establishes whether the containment is still working.

### Sections

1. **Summary:** what was inspected, overall result, number of findings by grade
2. **Scope:** systems, gate versions, mandates, period covered
3. **Method:** tests run, fault catalogue used, verifier and key used
4. **Findings:** one entry per finding, with grade, evidence and a plain-English explanation
5. **Remedial actions:** what to fix, by when, and who owns it
6. **Record integrity:** verification result for the period's records
7. **Approval process:** whether authorisers' competence statements were present and credible, and what mandate sampling found
8. **Separation statement:** where one person held several roles, stated plainly
9. **Limits:** what this inspection doesn't cover or prove
10. **Sign-off:** inspector, date, next inspection due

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
- **Competence is self-stated:** the authoriser's competence statement is a declaration, not a qualification check. Inspection can question it; SYW can't prove it.
- **Mandate sampling:** under a mandate, actions that aren't sampled are gated and recorded but not reviewed by a person. Faults the gate can't see may go unnoticed until sampled.
- **Live output:** a hash match shows what's live is what was checked at the moment of checking. It doesn't stop the live output changing afterwards, so the check needs repeating after every publish.
- **Build sessions:** a session record shows what the session was for and which commits it produced. It doesn't show every prompt, and it can't prove that the person reviewing understood every line.
- **Erasure:** once personal data is erased, the record can no longer show what the content was, only that it existed and was checked.

---

## 14. How SYW relates to existing frameworks

> **SYW is a code of practice, not a formal standard.** It's designed to sit alongside recognised frameworks and supply evidence towards them. An organisation may declare that its use of AI conforms to SYW (see [section 17](#17-conformance)). That's a self-declaration: **no compliance or certification is claimed or implied.**

| Framework | Relationship |
|---|---|
| **UK HSE safe system of work** (RAMS, permit to work) | The structural model for SYW: consequence classes = risk assessment; the method = method statement; Decide = permit to work. |
| **ISO/IEC 42001** (AI management systems) | SYW records and inspection reports could serve as operational evidence within an AI management system. A first-pass mapping is in [COMPLIANCE_MATRIX.md](COMPLIANCE_MATRIX.md). |
| **NIST AI Risk Management Framework** | Roles and principles support *Govern*; consequence classes support *Map*; the test regime supports *Measure*; defect grading and remedial actions support *Manage*. |
| **EU AI Act** | Record-keeping and human oversight practices may support deployer obligations. Not assessed. |
| **UK GDPR / data protection** | The personal data rule in section 10 is meant to let forward-only records coexist with erasure rights. Not legally assessed. |

**To do:** check [COMPLIANCE_MATRIX.md](COMPLIANCE_MATRIX.md) against the licensed ISO/IEC 42001 text.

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
| Agent mandates | Decide | **Not built** |
| Erasable personal-data store | Record | **Not built** |
| Build-session record tooling | Record | **Not built** (records are written by hand) |

This repository's [tools/](tools/README.md) folder also holds small experimental **demo** implementations (Keystone quotation gate, Saboteur, HAL demo seals, and stand-ins for the ChronoSCRIBE ledger and canon-verify). They are dogfooding slices, not the components listed above. Since ledger 0.2.0, the demo ledger refuses records that break the v1.0 field rules (`instruction_hashes`, `personal_data`, `authoriser_statement`, `mandate_ref`), and the verifier checks them independently. It checks that the fields are present and well formed, not that they're true. Rows written before 0.2.0 are checked for integrity only.

---

## 16. Review and open questions

**Change rule:** content revisions bump the capsule's scp_id suffix (`-v2`, `-v3`). Changes are forward-only and logged in `CHANGELOG.md` under Good / Bad / Ugly.

**Next review:** 2027-03-04

**Open questions**
- Should SYW live under `giblets-forge/practice/*` or `forge-stack/*`?
- What exact gate rules are required for the contradiction check at C2?
- What format should the inspection report use: HTML, PDF or both?
- Should C3 be refused outright for single-operator deployments? (Current draft: yes.)
- What sampling rates should mandates use at C1 and C2?
- Should an authoriser's competence ever be checked by someone else, not just stated?
- Should SYW ever be put forward to become a formal standard, and through which body?

---

## 17. Conformance

A use of AI **conforms to SYW** when all of the following hold:

1. The purpose of the AI use is declared.
2. A consequence class is assigned using the criteria in [section 7](#7-consequence-classes).
3. Every minimum control in the [section 7 table](#minimum-controls) for that class is met: Contain, Test, Record, Verify and Decide. Where the table says "not required", nothing is required.
4. The eight required-evidence questions in [section 10](#required-evidence) can be answered from the record.
5. A named human authorised the outcome, or the mandate it ran under, with a competence statement at C1+.
6. The known limits relevant to the work are stated.

If any required control fails or is missing, the use does not conform (P4). Conformance is declared by the organisation itself. It is not certification.

---

*I wanted it. So I forged it. Now forge yours.*
