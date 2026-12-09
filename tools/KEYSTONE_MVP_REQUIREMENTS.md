# Keystone: MVP requirements

**Status:** Draft for agreement. Read alongside the [shared requirements](MVP_REQUIREMENTS.md).

## Purpose

Apply the declared rules for a use to untrusted AI output and provide evidence of what was checked. Passing the gate permits the next stage; it is not permission to carry out the consequence.

## Must

- Accept a use-specific output, scope and rule set through a documented interface, without requiring every use to have the same input file.
- Evaluate applicable rules deterministically: the same inputs, rule versions and referenced evidence must produce the same result.
- Enforce the declared scope and supported claim/source rules. A claim requiring a source must be traceable to an available source in the store; a missing or unverifiable source blocks it.
- For C2 and C3, check for contradiction against the applicable canon or ledger state. If that state or the check is unavailable, block rather than assume agreement.
- For C3, record two runs of the same query and compare their outputs; divergence blocks the use. Clearly identify how the two runs are supplied.
- Produce a gate result identifying the use, output digest, rule and gate versions, each applicable rule's outcome, overall pass or block, reasons, and referenced evidence.
- Reject malformed or unsupported inputs and missing required values or placeholders with an actionable reason.
- Treat changes to rules, scope, referenced evidence or output as requiring a new evaluation. Make rule changes identifiable for Saboteur re-testing.

## Must not

- Use an LLM, similarity score or unexplained confidence score as the final gate decision.
- Automatically expand the permitted scope or change rules because an output introduces a new field.
- Invent sources, silently skip unsupported checks, or claim to detect all falsehoods, contradictions or prompt injections.
- Automatically authorise an action or override a block.

## Acceptance scenarios

- A supported use with traceable sources passes and produces a result identifying the rules and evidence checked.
- An unsourced claim, a scope violation and an unavailable required check each produce a named block.
- A changed output or rule set requires a new gate evaluation, and affected rules require a new Saboteur test.

## Open decisions

- Which initial use case and input types will demonstrate the MVP? How will claims and their sources be represented and checked?
- How are C3's two model runs captured and compared, and what counts as divergence?

## Reference

The legacy Keystone Gate consumer documentation (`Giblets_Legacy/keystone_gate/README.md`, not published with this repo) describes the existing consumer and its limitations; historical aspirations are not current implementation claims.
