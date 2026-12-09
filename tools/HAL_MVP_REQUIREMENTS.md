# HAL: MVP requirements

**Status:** Draft for agreement. Read alongside the [shared requirements](MVP_REQUIREMENTS.md).

## Purpose

Present the applicable evidence to a named human and record their decision before a consequential action. A refusal is a recorded decision, not silence.

## Must

- Identify the use, operator, proposed consequence class, requested action and exact output and evidence being reviewed.
- Let an authorised human approve, refuse or return work with a recorded reason. A return is not an approval and cannot permit the consequence.
- Require the applicable gate, test, record and verification evidence before approval; record which evidence was reviewed. Missing, stale, failed or mismatched required evidence blocks approval.
- Enforce the C0-C3 controls in [SYW section 7](../SHOW_YOUR_WORKING.md#7-consequence-classes), including an independently verified record and the applicable Saboteur cadence.
- Allow the authoriser to raise the proposed class; a lower class requires a recorded reason.
- Record the human identity, decision, rationale, time, action, subject, consequence class, evidence references and separation of roles. Sign approvals and refusals; preserve returned-work decisions in the record.
- Record `separation: none` where roles are not separated. Record `verified` only when the distinct identity has actually been verified; explain the verification's limits.
- Require two people for C3 and refuse C3 approval when only one person is available. For C2, use a different authoriser where one exists; otherwise disclose `none`.
- Verify signatures against explicitly trusted identities and bind the signed decision to the exact evidence and action. Invalid or unverifiable signatures block reliance on the decision.

## Must not

- Let an AI, the gate, or a passing test authorise its own output.
- Convert missing evidence, a return or a refusal into approval.
- Claim independent separation merely because different names or keys are present.
- Apply a prior approval to changed output, rules, evidence or action without a fresh review.
- Permit a consequential C1+ action without the required human sign-off and record.

## Acceptance scenarios

- HAL records a refusal and a return with reasons; neither permits action. Missing or invalid evidence also prevents approval.
- A single operator cannot approve C3. C2 single-operator use, if otherwise permitted, records `separation: none` rather than claiming independence.
- An altered signed decision or record fails verification against the trusted identity; a recording failure prevents progression.
- Changed output or evidence requires a fresh review.

## Open decisions

- What exact evidence proves identity, separation and two-person participation, and how are signing keys managed?
- Which parts of the existing HAL five-tier λ ladder apply to this new MVP? Its historical specification defines thresholds, but the SYW class-to-tier mapping and evidence of a current λ need an agreed contract.

## Reference

The legacy HAL specification (`Giblets_Legacy/hal-layer/SPEC.md`, not published with this repo) describes the existing ladder and signed-seal contract.
