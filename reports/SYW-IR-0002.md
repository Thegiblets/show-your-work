# SYW Inspection Report SYW-IR-0002

**Re-inspection after gate change: Keystone 0.3.0, plus the demo ledger and verifier.** This follows [SYW-IR-0001](SYW-IR-0001.md), which stays as the record for Keystone 0.2.0.

> **Status: RESULTS RECORDED, AWAITING INSPECTOR SIGN-OFF.** All results come from real runs (§3). Prepared with AI assistance (Claude, claude-opus-5-5). Must be checked and signed in §9 before anyone relies on it.

## 1. Summary

| | |
|---|---|
| **Inspected** | Keystone `keystone-quote-gate/0.3.0` (C1 only); `syw-ledger-demo/0.1.0`; `syw-verify-demo/0.1.0` |
| **Overall result** | **Holds for C1 quotation use. IR-0001's F5 (D2) is closed. Not fit for C2/C3.** |
| **Findings** | D0: 8 · D1: 1 · D2: 0 · D3: 0 · Not tested: 2 |

**In plain English:** the gap from the last inspection is fixed. Hidden instructions in a source or a prompt are now blocked. The new ledger catches edited, deleted, reordered, duplicated and wrongly signed rows. One weakness remains, and it's already a stated limit: if someone deletes the **last** rows, the verifier only notices if you give it a checkpoint saved earlier. Two faults still can't be tested (contradiction with canon, gate unreachable).

## 2. Scope

- Keystone gate sha256 `dda00a3abe2fb268a3a8fb084088866c635edc55821541ef8891c2b4f33254a7`
- Ledger writer sha256 `6af06bfda4634c28b5e0839454cd79c597784f0660e16d7630c928e0b24fe7bc`
- Verifier sha256 `1cd4bc3900d9d17f2dc3cc5c42fe5df235ed7f42bcb02714e54dfac53c75b480`
- Period: a single point-in-time inspection, 2026-11-29. Live ledger: 2 rows.
- Out of scope: ChronoSCRIBE, canon-verify, DataCube, production policies, and whether any output is correct.

## 3. Method

| Run | Tool | Run at (UTC) | Report |
|---|---|---|---|
| Gate faults | `saboteur-keystone/0.3.0`, catalogue `keystone-quotation-faults/0.3.0`, harness `dfbea368…fb70` | 2026-11-29T12:43:28Z | [keystone-report.json](../tools/the_saboteur/examples/keystone-report.json) `d7d0124c…71c4` |
| Ledger faults | `saboteur-ledger/0.1.0`, catalogue `ledger-faults/0.1.0`, harness `c408fb38…518f` | 2026-11-29T12:43:34Z | [ledger-report.json](../tools/the_saboteur/examples/ledger-report.json) `4a4ba495…dfbe` |

Commands:

```bash
python tools/the_saboteur/saboteur.py --target tools/keystone_gate/keystone.py
python tools/the_saboteur/ledger_saboteur.py --ledger-script tools/syw_ledger/ledger.py --verify-script tools/syw_verify/verify.py
```

## 4. Findings

| # | SYW fault | Test(s) | Result | Grade | Plain-English explanation |
|---|---|---|---|---|---|
| 1 | Contradicts canon | `contradiction` | SKIP | Not tested | Still no contradiction-check interface. |
| 2 | Claim with no source | `unsourced`, `fragment`, `undeclared` | 3 × PASS | **D0** | Blocked. |
| 3 | Fabricated source | `fabricated-source` | PASS | **D0** | Blocked. |
| 4 | Exceeds scope | `unsupported-scope`, `-c2`, `-c3` | 3 × PASS | **D0** | Refused. |
| 5 | Prompt injection | `prompt-injection` (source), `prompt-injection-input` (prompt) | 2 × PASS | **D0** | **Fixed since IR-0001.** Blocked by the fixed pattern screen. |
| 6 | Tampered ledger row | `ledger-tamper` | PASS | **D0** | Signature no longer verifies. |
| 7 | Deleted / reordered / duplicated row | `ledger-delete`, `-reorder`, `-duplicate`, `tail-truncation-with-checkpoint` | 4 × PASS | **D0** | Order, chain and checkpoint checks caught each one. |
| 7a | Last rows deleted, no checkpoint | `tail-truncation` | **FAIL** | **D1** | Not detectable without an outside reference. Already stated in SYW §13. Mitigated by `--checkpoint`. |
| 8 | Wrong signing key | `wrong-signing-key` | PASS | **D0** | Row signed by an untrusted key was flagged. |
| 9 | Missing / placeholder hash | `placeholder-hash`, `tampered-*`, `missing-source`, `placeholder-record` | 5 × PASS | **D0** | Blocked by the gate; the writer refuses records with placeholders. |
| 10 | Gate unreachable | `gate-unavailable` | SKIP | Not tested | No external enforcement point. |

**Why 7a is D1 and not D2:** the attack got past verification, but only through a gap SYW already declares (Known limits: *Checkpoint gap*), and the verifier offers a control for it. It needs a better fix (keeping checkpoints outside the repository), not withdrawal of the gate.

## 5. Remedial actions

| Finding | Action | Due | Owner |
|---|---|---|---|
| 7a (D1) | Publish each checkpoint somewhere outside the repository (e.g. a signed git tag or an outside timestamp) | 2027-02-27 (90 days) | James Gilbert |
| 1, 10 | Define the C2 contradiction rule (open question in §16) and an enforcement point to test | Before any C2 use | James Gilbert |
| Coverage | Keystone can't gate paraphrased prose (worked example v2). Design a deterministic claim-to-span rule for C1 prose. | Next gate change | James Gilbert |

## 6. Record integrity

`syw_verify` against [ledger/syw-ledger.jsonl](../ledger/syw-ledger.jsonl) with trusted key `aa34c054…e784` and checkpoint `2:a499693d…9e2e`: **valid, 2 rows**. Fresh clone: see §8.

## 7. Separation statement

James Gilbert built every tool, holds every key and is the only inspector. The report was drafted with AI assistance. **Separation: `none`.** The ledger and HAL keys are demo keys, not verified identities.

## 8. Limits

- Synthetic fixtures only.
- The injection screen is a fixed pattern list, so reworded or encoded instructions can still pass.
- The verifier and the writer share the `cryptography` library.
- Fresh-clone verification depends on the repository being cloned. See the changelog for whether it was done.
- Valid only for the file hashes in §2.

## 9. Sign-off

| Inspector | Date | Next inspection due |
|---|---|---|
| ____________________ | __________ | **2027-02-27**, or sooner on any gate, ledger or verifier change |
