# The Saboteur: Keystone fault harness

This experimental CLI tests the standalone [Keystone quotation gate](../keystone_gate/README.md) against a small fault catalogue. It is a first slice of the [Saboteur MVP requirements](../SABOTEUR_MVP_REQUIREMENTS.md), not a complete SYW testing regime.

## Run

From the SYW root:

```powershell
python tools\the_saboteur\saboteur.py --target tools\keystone_gate\keystone.py
python -m unittest discover -s tools\the_saboteur -p test_saboteur.py -v
```

The target is required and must be a **trusted, standalone Keystone-compatible Python script**. The harness copies its bytes to a temporary directory, creates synthetic inputs, checks a clean baseline for each test, applies one conceptual fault, and runs the copied script. It compares the original target's hash before and after the run. The temporary directory is **not a security sandbox**: target code runs with your permissions. Never run untrusted code or point it at production keys or evidence.

Results are JSON on stdout. A `PASS` means the expected block and diagnostic occurred; `FAIL` means the fault passed; `UGLY` means the test or response was inconclusive; `SKIP` means no applicable test interface is available. Exit code `0` means all catalogue entries passed, `1` means at least one failure, inconclusive result or skip, and `2` means an invalid run or the original target changed. Argument errors also exit `2`.

The report includes the target and harness hashes, fixture policy hash, gate version, catalogue, UTC run time, per-fault observations and target-integrity check. Capture and retain it if needed; stdout alone is not a signed, append-only record. A [sample report](examples/keystone-report.json) records a run against the current gate (keystone-quote-gate/0.3.0): 13 PASS, 0 FAIL, 5 SKIP.

## Coverage and limits

- Tests include an unsourced line, a sentence fragment, an undeclared line, a fabricated source, unsupported scope, prompt injection in a source and in a prompt input, changed output or source, a missing source, a placeholder hash, and unsupported C2/C3 requests.
- Prompt injection was a **FAIL** against Keystone 0.2.0 ([SYW-IR-0001](../../reports/SYW-IR-0001.md)) and is caught from 0.3.0 by a fixed pattern screen.
- Contradiction and external gate unavailability are **SKIP**: this gate has no interfaces for them. Ledger tampering, deleted/reordered/duplicated rows and wrong signing keys are also **SKIP** here, because they aren't gate faults. They're tested by the ledger harness below. A skipped test is not a pass.

## Ledger harness

`ledger_saboteur.py` attacks the demo [ledger](../syw_ledger/README.md) and [verifier](../syw_verify/README.md) with tampered, deleted, reordered, duplicated and wrong-key rows, a placeholder record, and tail truncation with and without a checkpoint.

```bash
python tools/the_saboteur/ledger_saboteur.py --ledger-script tools/syw_ledger/ledger.py --verify-script tools/syw_verify/verify.py
```

[Sample report](examples/ledger-report.json): 7 PASS, 1 FAIL. The FAIL is tail truncation without a checkpoint, the known limit in SYW section 13 (D1 in [SYW-IR-0002](../../reports/SYW-IR-0002.md)).
- The fixture policy is synthetic. This run does not test a real use's policy or establish standing-suite coverage for SYW, enforce withdrawal or re-testing, sign records, or provide a HAL decision. The report does not prove the absence of other faults.
- Re-run after any target change. The report's target and policy hashes identify exactly what was tested; a report for different bytes is not evidence for the changed version.
