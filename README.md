# Show Your Working (SYW)

**A code of practice for the safe use of AI.**

> AI generates. Humans remain accountable.

SYW is a code of practice for containing AI output, testing the controls around it, recording how AI was used and putting a named human in charge of consequential decisions. It is modelled on a safe system of work and a permit to work.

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
- Use the [permit-to-work template](templates/permit-to-work.md) and the use-record templates ([paper](templates/use-record.md), [JSON](templates/use-record.json)) to document a use.
- See the [compliance matrix](COMPLIANCE_MATRIX.md) for how SYW maps to ISO/IEC 42001 and the NIST AI RMF, and the [changelog](CHANGELOG.md) for what changed and what's still open.
- See the [C1 worked example](examples/c1-cv-statement/README.md) and its [correction](examples/c1-cv-statement/v2/README.md). Both were taken through all five stages and **returned**.
- Read the inspection reports: [SYW-IR-0001](reports/SYW-IR-0001.md) (Keystone 0.2.0) and [SYW-IR-0002](reports/SYW-IR-0002.md) (Keystone 0.3.0 and the ledger). Both signed off by James Gilbert in [ledger](ledger/README.md) row 4. [SYW-IR-0003](reports/SYW-IR-0003.md) (ledger and verifier 0.2.0) signed off in row 9.
- See the [ledger](ledger/README.md) of signed, chained use records, and how to verify it.
- Explore the [tools](tools/README.md): requirements, plus demo Keystone, Saboteur, HAL, ledger and verifier.
- Run `python tools/check.py` to re-verify all the evidence and tests.

## Using SYW in other projects

SYW is one part of the [Project Assurance Framework](PROJECT_ASSURANCE.md): five questions every project should answer, so nobody has to trust the author. Start a new project from the [project template](templates/project/README.md). Its `docs/SYW.md` refers to a pinned version of this repo instead of copying the spec.

To get an AI assistant to help apply SYW to a project, copy the [reusable prompt](AI-PROMPT.md) into that project's assistant session. Human review and the required controls still apply.

## Status and limits

SYW is a **draft code of practice** (spec v1.1.3), not a formal standard or certification; conformance is self-declared. v1.0 adds classification criteria, an authoriser competence rule, agent mandates, a personal-data rule and a conformance section, and v1.1 covers AI used to *build* systems (recorded per session, starting with this repo's own), but most of this is still paper-only. The demo ledger and verifier (0.2.0) now enforce the v1.0 record fields. Agent mandates, the erasable personal-data store and the competence rule aren't built, and rows 1–2 and the examples were recorded under v0.1.x without the new fields. The worked example uses are recorded and verified, but **returned**, not approved: the demo gate can't check paraphrased prose, and the demo HAL can't approve. The inspection reports hold real test results; all three are signed off (ledger rows 4 and 9); their open remedial actions are still open. The first demo ledger key was lost, so that ledger is frozen at row 9 and ledger 2 continues under James Gilbert's personal key (registered in its row 1). The tools are experimental demos with demo keys, not production implementations, and separation is `none` throughout. See the [changelog](CHANGELOG.md) for current limitations and the [compliance matrix](COMPLIANCE_MATRIX.md) for a first-pass mapping, which makes no compliance claim.

SYW records how AI was used; it does not trace AI reasoning or prove the output is correct. A gate only checks what its rules cover. Where one person holds multiple roles, separation must be stated honestly.

## Licence

The method, docs and templates are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use and adapt them freely, with credit. The code in `tools/` is MIT. See [LICENSE](LICENSE).
