# SYW tools

This folder contains draft MVP requirements for three separate tools, plus experimental demo implementations, supporting [Show Your Working](../SHOW_YOUR_WORKING.md):

- **[Keystone](KEYSTONE_MVP_REQUIREMENTS.md)** — contain AI output using deterministic rules.
- **[Saboteur](SABOTEUR_MVP_REQUIREMENTS.md)** — test containment with controlled faults.
- **[HAL](HAL_MVP_REQUIREMENTS.md)** — record a named human's decision against the evidence.

Read the [shared requirements and index](MVP_REQUIREMENTS.md) alongside each tool's requirements. Together, they describe proposed new implementations, acceptance scenarios and decisions to resolve before building. The requirements are not evidence that an implementation meets them.

Inputs and evidence can differ between uses. A gate pass is not proof of truth or permission to act; applicable evidence and human sign-off are still required.

An experimental, quotation-only [Keystone CLI](keystone_gate/README.md) is available for dogfooding. It is not yet a complete SYW gate.

An experimental [Saboteur CLI](the_saboteur/README.md) tests that Keystone implementation with disposable fixtures. It reports missed and untestable faults; it does not yet meet the full SYW testing requirements.

A demonstration-only [HAL seal CLI](hal/README.md) signs returns or refusals using ephemeral keys. It cannot issue an approval or establish human identity.

A demo [ledger](syw_ledger/README.md) (stand-in for ChronoSCRIBE) and an independent [verifier](syw_verify/README.md) (stand-in for canon-verify) hold and check the signed, chained use records in [../ledger](../ledger/README.md).

Since ledger 0.2.0 and verifier 0.2.0, the demo ledger refuses records that break the spec v1.0 field rules (`instruction_hashes`, `personal_data`, `authoriser_statement`, `mandate_ref`), and the verifier checks them independently. Both check that the fields are present and well formed, not that they're true. Rows written by ledger 0.1.0 are checked for integrity only. The Keystone gate and HAL demos predate v1.0, and agent mandates and the erasable personal-data store aren't built (see [spec section 15](../SHOW_YOUR_WORKING.md#15-what-syw-is-built-from)).

**Run every check at once:** `python tools/check.py`.

## Current versions

| Tool | Version | Latest evidence |
|---|---|---|
| Keystone gate | keystone-quote-gate/0.3.0 | Saboteur: 13 PASS · 0 FAIL · 5 SKIP |
| Saboteur (gate) | saboteur-keystone/0.3.0 | [keystone-report.json](the_saboteur/examples/keystone-report.json) |
| Saboteur (ledger) | saboteur-ledger/0.2.0 | [ledger-report.json](the_saboteur/examples/ledger-report.json): 13 PASS · 1 FAIL |
| HAL | syw-hal-demo/0.1.0 | return seals only |
| Ledger / verifier | syw-ledger-demo/0.2.0 / syw-verify-demo/0.2.0 | 9 rows, valid (rows 1–7 written by 0.1.0) |

## Keeping evidence and docs in sync

Any change to `keystone.py` changes its hash, so the old gate results, saboteur reports and HAL seals stop matching it. After a change: re-run the saboteur, regenerate the gate results and seals, update the table above and the tool READMEs, add a CHANGELOG entry, and write a new inspection report rather than editing an old one. `tools/check.py` fails if any of this is out of step.
