# Show Your Working (SYW)

**A safe system of work for using AI.**

SYW is a practice for containing AI output, testing the controls around it, recording how AI was used and putting a named human in charge of consequential decisions. It is modelled on a safe system of work and a permit to work.

## The method

1. **Contain** — check untrusted output against deterministic rules.
2. **Test** — deliberately test whether the containment catches faults.
3. **Record** — keep a signed, append-only record of the use, including blocks.
4. **Verify** — check the record with a separate verifier.
5. **Decide** — a named human reviews the evidence and records the decision.

The controls depend on the consequence class, from C0 cosmetic work to C3 safety-critical or irreversible work. Where a stage requires evidence, missing evidence stops the work. C3 requires two people; a single operator cannot self-authorise it.

## Start here

- Read the [induction card](SYW-CARD.md) for a one-page overview.
- Read [Show Your Working](SHOW_YOUR_WORKING.md) for the full method, roles, classes, controls and limits.
- Use the [permit-to-work template](templates/permit-to-work.md) and [use-record templates](templates/) to document a use.
- See the [C1 worked example](examples/c1-cv-statement/) and [inspection report](reports/SYW-IR-0001.md) for examples in progress.
- Explore the [tool requirements](tools/README.md) for Keystone, Saboteur and HAL.

## Status and limits

SYW is a **draft working practice**, not a standard or certification. The worked example is not yet sealed, and the inspection report is a template rather than a completed inspection. The tool documents describe proposed MVP requirements, not completed implementations. See the [changelog](CHANGELOG.md) for current limitations and the [compliance matrix](COMPLIANCE_MATRIX.md) for a first-pass mapping, which makes no compliance claim.

SYW records how AI was used; it does not trace AI reasoning or prove the output is correct. A gate only checks what its rules cover. Where one person holds multiple roles, separation must be stated honestly.

## Licence

MSL-1.0, as stated in the [full method](SHOW_YOUR_WORKING.md).
