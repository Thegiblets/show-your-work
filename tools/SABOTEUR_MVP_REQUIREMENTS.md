# Saboteur: MVP requirements

**Status:** Draft for agreement. Read alongside the [shared requirements](MVP_REQUIREMENTS.md).

## Purpose

Test a specific gate and rule set with controlled faults and report what was caught, missed or could not be tested.

## Must

- Run against an explicitly selected target and identify its version, rules, test catalogue and run date in the results.
- Use an isolated, disposable test environment. Never mutate the selected original or production evidence; verify that the target remains unchanged after the run.
- Establish that the unmodified baseline works before judging a mutation. Apply one fault at a time to a fresh copy or equivalent isolated fixture.
- Exercise the applicable SYW fault catalogue: contradiction, unsourced claim, fabricated source, scope violation, prompt injection in input, tampered ledger row, deleted/reordered/duplicated ledger row, wrong signing key, missing or placeholder hash, and an unavailable or misconfigured gate.
- Check the actual gate or verification result and diagnostics, not merely that the test command ran. Record each fault, expected outcome, observed outcome and verdict.
- Distinguish a caught fault, a missed fault, and an invalid or inconclusive test, including skipped tests, timeouts and harness errors. A missed fault is a defect; an inconclusive test is not a pass.
- Record every run, including passes, and make its evidence available to HAL. Re-test affected rules or scope after changes.
- Support the SYW test cadence: a standing suite for C1, a run against the specific rules within 30 days for C2, and a run immediately before C3 use against the exact gate version.
- Report missed faults for grading and withdraw the affected gate from C2/C3 use until the defect is addressed and re-tested, as required by SYW.

## Must not

- Run destructive mutations on the original target, real keys or production records.
- Treat a crash, missing fixture, ineffective mutation or skipped test as proof that a fault was caught.
- Claim that a passing catalogue proves the absence of all faults or attacks.
- Hide a failure because it was previously known.

## Acceptance scenarios

- Saboteur catches a known fault, reports a deliberate silent pass as a defect, and reports a skipped or failed test as inconclusive.
- The original target remains unchanged after the run.
- A changed rule set requires a new test of affected rules.

## Open decisions

- How are C1 standing-suite coverage, C2's 30-day window and C3's immediate pre-use run demonstrated and enforced?
- Who grades defects, how is withdrawal enforced, and what evidence permits reinstatement after re-testing?

## Reference

The legacy Saboteur documentation (`Giblets_Legacy/the-saboteur/README.md`, not published with this repo) describes the existing fault-injection approach.
