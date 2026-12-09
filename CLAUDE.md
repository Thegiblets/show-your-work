# Working in the SYW repo

SYW is a code of practice for the safe use of AI. This repo has to follow its own rules.

## Keep the documentation up to date: every change, same commit

After any change, before you finish:

1. **Run `python tools/check.py`.** It must end with every check passed. Never hand back work with a failing check, and never weaken a check to make it pass.
2. **If code under `tools/` changed:**
   - bump that tool's `VERSION` constant
   - re-run the saboteur(s) and save the reports under `tools/the_saboteur/examples/`
   - regenerate every gate result and HAL seal that pins the changed file (the tool demo and both CV examples)
   - update the "Current versions" table in `tools/README.md` and the tool's own README
3. **If a pinned file changed** (anything a manifest, policy or record hashes), don't re-pin a past use. Point the old use at a frozen copy (see `examples/c1-cv-statement/source-*.md` and `tools/keystone_gate/examples/source-README-v0.1.md`).
4. **Add a CHANGELOG.md entry** under a new version heading, with Good / Bad / Ugly. Never edit an earlier entry (P9).
5. **If the spec changed**, bump the version in the `SHOW_YOUR_WORKING.md` header.
6. **If test results changed**, write a new `reports/SYW-IR-000N.md`. Never edit a past inspection report.
7. **Update `README.md` "Status and limits"** whenever what's done or not done changes.

## Never

- Edit or delete ledger rows (`ledger/syw-ledger.jsonl`). Append with `tools/syw_ledger/ledger.py`, then update `ledger/CHECKPOINT` and the table in `ledger/README.md`.
- Commit anything in `.keys/` or any `*.pem`.
- Sign or approve on the human's behalf. Inspection sign-offs and HAL decisions belong to James Gilbert.
- Write "eliminates", or claim to trace AI reasoning (see the wording rule in section 4 of the spec).
- Let git change line endings. `.gitattributes` has `* -text`, so pinned hashes depend on exact bytes.
