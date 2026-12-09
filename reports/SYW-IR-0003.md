# SYW Inspection Report SYW-IR-0003

**Re-inspection after ledger change: `syw-ledger-demo/0.2.0` and `syw-verify-demo/0.2.0`, which add the spec v1.0 record-field rules.** This follows [SYW-IR-0002](SYW-IR-0002.md). That report stays as the record for ledger 0.1.0 and Keystone 0.3.0. Keystone hasn't changed and isn't re-inspected here.

> **Status: RESULTS RECORDED, AWAITING INSPECTOR SIGN-OFF.** All results come from real runs (section 3). Prepared with AI assistance (Claude, claude-opus-5-5). It must be checked and signed in section 9 before anyone relies on it.

## 1. Summary

| | |
|---|---|
| **Inspected** | `syw-ledger-demo/0.2.0`; `syw-verify-demo/0.2.0` |
| **Overall result** | **Holds. The writer refuses records that break the v1.0 field rules, and the verifier catches a signed row that breaks them. The same single D1 remains as in IR-0002.** |
| **Findings** | D0: 13 · D1: 1 · D2: 0 · D3: 0 |

**In plain English:** the ledger now refuses a record that's missing the v1.0 fields: the instruction hashes, the personal-data flag, the authoriser's statement, or the mandate for an agent. If someone with the key writes such a row directly, bypassing the writer, the verifier catches it. All the old ledger faults are still caught. The known weakness is unchanged: deleting the last rows is only noticed with a checkpoint.

During development, the first run of this saboteur caught a real fault. The verifier's field check had been written but never called, so a signed row with missing fields passed. It was fixed before this run. That's the saboteur doing its job, and it's why the fault is now in the catalogue.

## 2. Scope

- Ledger writer sha256 `22109a319384d504c0ddfbdfc85b6eae2b9385704aab790ca88f945d9bfdfed4`
- Verifier sha256 `ddbb9675494405059894a4bbc7b5bd532d1107b57491160f781a91efbb95d686`
- Period: a single point-in-time inspection, 2026-12-04. Live ledger: 7 rows, all written by ledger 0.1.0.
- Out of scope: Keystone and HAL (unchanged), ChronoSCRIBE, canon-verify, the personal-data store, and whether any record is true.

## 3. Method

| Run | Tool | Run at (UTC) | Report |
|---|---|---|---|
| Ledger faults | `saboteur-ledger/0.2.0`, catalogue `ledger-faults/0.2.0`, harness `0bd923c2…2310` | 2026-12-04T21:00:03Z | [ledger-report.json](../tools/the_saboteur/examples/ledger-report.json) `3c82513d…5c3b` |

```bash
python tools/the_saboteur/ledger_saboteur.py --ledger-script tools/syw_ledger/ledger.py --verify-script tools/syw_verify/verify.py
```

## 4. Findings

| # | SYW fault | Test(s) | Result | Grade | Plain-English explanation |
|---|---|---|---|---|---|
| 6 | Tampered ledger row | `ledger-tamper` | PASS | **D0** | Signature no longer verifies. |
| 7 | Deleted / reordered / duplicated row | `ledger-delete`, `-reorder`, `-duplicate`, `tail-truncation-with-checkpoint` | 4 × PASS | **D0** | Caught as before. |
| 7a | Last rows deleted, no checkpoint | `tail-truncation` | **FAIL** | **D1** | Unchanged from IR-0002. A stated limit (section 13), mitigated by `--checkpoint`. |
| 8 | Wrong signing key | `wrong-signing-key` | PASS | **D0** | Flagged. |
| 9 | Missing / placeholder hash | `placeholder-record` | PASS | **D0** | The writer refuses it. |
| 9 | Incomplete record (new) | `record-missing-instruction-hashes`, `record-missing-personal-data`, `authoriser-not-confirmed`, `c2-without-what-was-checked`, `agent-without-mandate` | 5 × PASS | **D0** | The writer refuses each one and says which rule it broke. |
| 9 | Incomplete record written around the writer (new) | `signed-row-missing-v1-fields` | PASS | **D0** | The verifier flags the row, even though it's correctly signed and chained. |

## 5. Remedial actions

| Finding | Action | Due | Owner |
|---|---|---|---|
| 7a (D1) | Carried over from IR-0002: publish each checkpoint outside the repository | 2027-02-27 | James Gilbert |
| Coverage | Rows written by ledger 0.1.0 (all 7 live rows) are checked for integrity only. Rows 1–2 would fail the new rules. Decide whether to leave them as pre-v1.0 records or add correcting rows. | Next inspection | James Gilbert |

## 6. Record integrity

`syw_verify` 0.2.0 against [ledger/syw-ledger.jsonl](../ledger/syw-ledger.jsonl), with trusted key `aa34c054…e784` and checkpoint `7:2dffe801…add8`: **valid, 7 rows, all pre-v1.0 (`pre_v1_rows` 1–7)**. Checked against the new rules for information only, rows 3–7 would pass and rows 1–2 would not.

## 7. Separation statement

James Gilbert built every tool, holds every key and is the only inspector. The report was drafted with AI assistance. **Separation: `none`.** The ledger key is a demo key, not a verified identity.

## 8. Limits

- Synthetic fixtures only.
- The field checks cover presence and shape, not truth. A record can claim the authoriser had time, or give the hash of the wrong instructions, and still pass.
- Nothing checks that personal data is hashed with a key or salt, or that a `mandate_ref` names a real mandate.
- A writer holding the key could label a new row `syw-ledger-demo/0.1.0` to skip the field checks. The signature shows who wrote it, not which version.
- Valid only for the file hashes in section 2.

## 9. Sign-off

| Inspector | Date | Next inspection due |
|---|---|---|
| ____________________ | __________ | **2027-02-27**, or sooner on any gate, ledger or verifier change |
