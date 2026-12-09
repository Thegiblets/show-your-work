# Changelog

Forward only (P9): entries are added, never edited or removed. A correction is a new entry that references what it corrects.

## v0.1.0 (draft), 2026-11-29

### Good
- Spec published: [SHOW_YOUR_WORKING.md](SHOW_YOUR_WORKING.md) (sha256 `e71ed069…3516`).
- Added the one-page card ([SYW-CARD.md](SYW-CARD.md)), the permit-to-work and use-record templates ([templates/](templates/)), and a first-pass compliance matrix ([COMPLIANCE_MATRIX.md](COMPLIANCE_MATRIX.md)).
- Worked example started: a real C1 CV statement with real input and output hashes ([examples/c1-cv-statement/](examples/c1-cv-statement/)).

### Bad
- The worked example isn't sealed yet. The gate result, saboteur ref, verification and HAL seal still need the real tools.
- Inspection report SYW-IR-0001 is laid out but no inspection has been done yet.
- The consequence grading tool and the inspection report generator aren't built yet (§15).

### Ugly
- Single operator: every role is held by one identity, so separation = `none` on everything so far.
- The compliance matrix was written from public summaries of ISO/IEC 42001 and the NIST AI RMF, not checked against the licensed ISO text.

## v0.1.1 (draft), 2026-11-29

Corrects v0.1.0. The entries above stay as written.

### Good
- Spec: C0 is now carved out of the "every output passes the gate" wording in §4, P1 and Stage 1. These had contradicted §7, where C0 only needs the operator to read the output.
- Spec §6: an operator may never self-authorise C3 work. This now matches the two-person rule in §7.
- Spec §14 now points to the compliance matrix.
- Worked example: the source is now a frozen copy (`source-SHOW_YOUR_WORKING-v0.1.0.md`), so editing the spec no longer breaks the pinned hash.
- Compliance matrix: the MANAGE 3 row now names its SYW evidence.

### Bad
- Worked example: two claims (authorship and the five-stage summary) came from outside the section the prompt allowed. The claim trace had marked them "sourced". That was a fault-4 scope breach, and the recommended decision is now **returned**.
- Use record: the made-up `recorded_at` timestamp was replaced with `MUST-RUN`.

### Ugly
- The first AI use under SYW failed its own scope rule, and the hand-done check missed it at first. That's the case for running the real gate.

## v0.1.2 (draft), 2026-11-29: tools

### Good
- Keystone gate 0.2.0: excerpts must now be **whole sentences** of the source. Before this, any substring passed, so source "Do not run C3 work alone." let the output "run C3 work alone." through.
- Keystone now accepts JSON with a UTF-8 BOM (as written by Windows PowerShell). It used to block these, while HAL accepted them. Digests are still taken over the raw bytes.
- Saboteur 0.2.0 adds a `fragment` fault for the case above. It is caught.
- Re-ran the whole chain after the gate change: gate result, saboteur report and a fresh demo HAL return seal (new ephemeral key). `hal.py verify` passes. All 22 tests pass.

### Bad
- Saboteur against Keystone 0.2.0: 11 PASS, **1 FAIL (prompt injection in a source passes the gate)**, 5 SKIP. That's an open D2 finding at C1, so the gate stays off C2/C3.

### Ugly
- Sentence boundaries are punctuation-based, so abbreviations like "e.g." count as boundaries. This is stated in the gate's limits.

## v0.1.3 (draft), 2026-11-29: first inspection

### Good
- SYW-IR-0001 filled in from a real the-saboteur run against Keystone 0.2.0: 5 faults D0, 1 D2, 5 not tested.

### Bad
- Open D2 (prompt injection), due 2026-12-29. The report isn't signed yet.

### Ugly
- Five of the ten SYW faults can't be tested yet (no ledger, signature or contradiction interface).

## 2026-11-29: documentation and initial MVP history backfill

These entries record work omitted from the earlier changelog. They do not change the v0.1.2 tool update or v0.1.3 inspection above.

### Good
- Added the project [README](README.md), the [tools overview](tools/README.md), and separate draft requirements for [Keystone](tools/KEYSTONE_MVP_REQUIREMENTS.md), [Saboteur](tools/SABOTEUR_MVP_REQUIREMENTS.md) and [HAL](tools/HAL_MVP_REQUIREMENTS.md), with [shared requirements](tools/MVP_REQUIREMENTS.md).
- Built the initial [Keystone quotation gate](tools/keystone_gate/README.md), with a manually prepared SYW example and saved gate result. Its initial version checked pinned sources and verbatim excerpts for C1; v0.1.2 later added whole-sentence checks.
- Built the initial [Saboteur harness](tools/the_saboteur/README.md), with isolated synthetic fixtures, per-fault results and a saved report. The initial run recorded 10 PASS, 1 FAIL and 5 SKIP; the current v0.2.0 run is recorded under v0.1.2.
- Built the [HAL demonstration seal tool](tools/hal/README.md) and a signed demonstration return bound to the example evidence. The seal was refreshed for the v0.1.2 tool run.

### Bad
- The project README's status section predates the tool prototypes and the populated inspection report. The [inspection report](reports/SYW-IR-0001.md) now records results but still awaits inspector sign-off; the tools remain incomplete prototypes, not a complete SYW workflow.
- The demonstration return is not a real human decision or authorisation. It uses an ephemeral key and is not a signed, chained use record.

### Ugly
- The initial gate accepted source fragments and missed prompt injection. The fragment fault was addressed in v0.1.2; prompt injection remains an open D2 finding, and skipped tests remain coverage gaps.

## v0.1.4 (draft), 2026-11-29: injection fix, ledger, corrected example, git

### Good
- **Keystone 0.3.0:** a fixed-pattern prompt-injection screen over sources, inputs and output. It closes IR-0001 F5 (D2). Saboteur 0.3.0: 13 PASS, 0 FAIL, 5 SKIP.
- **Demo ledger and an independent verifier** (`tools/syw_ledger`, `tools/syw_verify`), standing in for ChronoSCRIBE and canon-verify. The ledger saboteur catches tampered, deleted, reordered, duplicated and wrong-key rows and placeholder records, and catches tail truncation when given a checkpoint.
- **Worked example closed:** v1 (row 1) and a corrected v2 (row 2, `corrects` row 1), both gated, sealed (HAL demo return), recorded and verified.
- **SYW-IR-0002** written for the new gate and ledger.
- **In git** with `* -text`, so files are stored byte-for-byte and pinned hashes survive checkout. **Fresh-clone check done:** input hashes match, ledger valid with checkpoint, both gate results reproduce exactly, all three HAL seals verify, and all 25 tests pass.

### Bad
- Both CV uses were **returned**. Keystone can only pass verbatim whole-sentence excerpts, so it can't gate paraphrased prose. No C1 prose use can reach "approved" yet.
- IR-0001 and IR-0002 are unsigned. The decisions in ledger rows 1–2 are made by a demo HAL key and still need James Gilbert's confirmation in a later row.

### Ugly
- The v1 gate run was retroactive: the gate ran after the output existed, which breaks Stage 1's "before it's used". The output was never used, and the record says so.
- Tail truncation without a checkpoint still passes (D1, known limit §13).
- Every key is a demo key, and separation = `none` throughout.

## v0.1.5 (draft), 2026-11-29: documentation kept in sync

### Good
- Brought every README up to date with Keystone 0.3.0, the ledger and verifier, the closed worked example and both inspection reports. The spec is now v0.1.2 (§15 notes the demo tools).
- New `tools/check.py`: re-runs the tests, reproduces every gate result, verifies every HAL seal and the ledger (with its checkpoint), checks that the saboteur reports match the current code, checks that the docs quote the current versions and counts, and checks that every markdown link resolves.
- New `CLAUDE.md`: the rule for keeping docs and evidence in step after every change.

### Bad
- On its first run, `check.py` caught real drift: the tool demo pinned the live `README.md`, so editing the README broke the demo's evidence. The demo now pins a frozen copy (`source-README-v0.1.md`, same hash as the original pin). Its gate result and HAL seal were regenerated, with a new demo key.

### Ugly
- Until now the docs were kept in step by hand, and that had already failed once without anyone noticing.

## v0.1.6 (draft), 2026-11-29: licence

### Good
- Licence changed from MSL-1.0 to standard licences: **CC BY 4.0** for the method, docs and templates, and **MIT** for `tools/`. Added a `LICENSE` file. Spec bumped to v0.1.3.

### Bad
- Frozen evidence copies (`source-*.md`) still say MSL-1.0. They're hash-pinned records of earlier versions and can't be edited. The current licence is in `LICENSE`.

### Ugly
- Nothing new.

## v1.0.0 (draft), 2026-12-04: spec v1.0, a code of practice

### Good
- Spec v1.0.0 merges the v1.0 Draft PDF with the v0.1.3 detail and answers an external review. Section numbers 1–16 are unchanged, so earlier references still point at the right place. Capsule bumped to `show-your-working-v2` under the change rule in §16.
- SYW is now called a **code of practice**, not a "working practice" or a "standard". Conformance is self-declared (new §17), and the wording rule now bans "certified".
- From the PDF: the core principle "AI generates. Humans remain accountable." (§1), the assumptions A1–A5 (§2), the eight required-evidence questions (§10), and P4 renamed **Fail closed**. P2 and P3 also take the PDF's wording.
- Review points addressed: §17 now points at the §7 minimum-controls table, so classes and compliance can't disagree; classification criteria for reversibility, scale and who is affected (§7); a competence, time and information rule for authorisers (§6); `instruction_hashes` in the use record (§10); a personal-data rule that keeps erasable content out of the chained record (§10, P9); a step-by-step verification procedure (Stage 4); and agent mandates (Stage 5).
- Card, permit-to-work and use-record templates and the README brought into line with v1.0.

### Bad
- None of the new v1.0 requirements is implemented in the demo tools. Ledger rows 1–2 and both CV examples were recorded under v0.1.x and don't carry the new fields. They are past records and stay as they are (P9).
- Agent mandates and the erasable personal-data store are listed as **Not built** (§15).

### Ugly
- The competence statement is self-declared, mandate sampling leaves unsampled actions unreviewed, and erasure removes the ability to show what the content was. All three are stated in §13.
- The compliance matrix hasn't been re-mapped for the new sections.

## v1.0.1 (draft), 2026-12-04: compliance matrix re-mapped

Follows up the v1.0.0 Ugly entry ("The compliance matrix hasn't been re-mapped for the new sections"), which stays as written.

### Good
- [COMPLIANCE_MATRIX.md](COMPLIANCE_MATRIX.md) re-mapped to spec v1.0.0: classification criteria, competence rule, instruction hashes, personal-data rule, verification procedure, agent mandates and §17 conformance now appear against the clauses they support.
- Two former gaps are now Partial: 42001 6.1.4 and NIST MAP 5, both via the "who is affected" criterion.

### Bad
- Those two are only partial: the criterion assesses single uses, not a system or society.

### Ugly
- Still mapped from public clause titles, not the licensed ISO text. Two new gaps listed: competence assurance and legal review of the personal-data rule.

## v1.0.2 (draft), 2026-12-04: documentation cross-links

### Good
- The spec now links out to the card, templates, worked example, ledger, tools, inspection reports, compliance matrix and changelog. The card and both templates link back to the spec sections they follow.
- The README links the paper and JSON use-record templates, the compliance matrix and the changelog directly.
- The tools README says the demos predate spec v1.0.0 and don't record the new fields.
- `CLAUDE.md` now calls SYW a code of practice.
- Every link and section anchor in the live docs was checked and resolves.

### Bad
- Frozen evidence copies (`source-*.md`) still hold links that only worked at their old location. They're hash-pinned and stay as they are.

### Ugly
- Nothing new.

## v1.0.3 (draft), 2026-12-04: Project Assurance Framework

### Good
- New [PROJECT_ASSURANCE.md](PROJECT_ASSURANCE.md): five questions every project should answer (what, why, how it got here, how it was checked, how anyone can check it), under the principle "Trust the evidence, not the author". SYW answers the fifth.
- New [templates/project/](templates/project/README.md): README, CHANGELOG, reasoning, roadmap, testing and a short `docs/SYW.md` that pins a version and commit of this repo instead of copying the spec.
- README and spec link to the framework.

### Bad
- No project has used the template yet, so it hasn't been tried in practice.
- This repo doesn't follow the template's layout itself: its reasoning is in spec §2 and its testing is in `reports/` and `tools/`.

### Ugly
- The framework widens the scope beyond AI use. SYW itself stays limited to AI use. The framework is the general layer and is called a template, not a standard.

## v1.0.4 (draft), 2026-12-04: "section", not the section sign

### Good
- Live documents now say "section 7" instead of using the section sign: CLAUDE.md, the compliance matrix, the worked example README, the ledger README, the tools README and the saboteur README.

### Bad
- Earlier changelog entries and the inspection reports SYW-IR-0001 and SYW-IR-0002 still use the sign. They're forward-only records and stay as written.

### Ugly
- Nothing new.

## v1.1.0 (draft), 2026-12-04: AI used to build

### Good
- Spec v1.1.0 (capsule `show-your-working-v3`). Section 3 now names AI used to *build* a system as in scope, alongside AI running inside it. A new part of section 8, *AI used to build*, makes the session (or pull request) the unit of record and maps the five stages onto tests, reviewed commits and version control. The AI must never merge, push or release its own work.
- The project template's `docs/SYW.md` now has two tables: AI used to build it, and AI used in the running system.
- Section 13 adds the limits of a session record, and section 15 lists build-session tooling as not built.

### Bad
- Most of this repo was built with AI assistance before v1.1, and those sessions weren't recorded. Only today's session (2026-12-04) is recorded, in the ledger, written by hand.

### Ugly
- A session record shows what a session was for and which commits it made, not every prompt. Nor can it prove the reviewer understood every line.

## v1.1.1 (draft), 2026-12-04: first build-session record

### Good
- Ledger row 3 (`syw-use-2026-12-04-0001`) records today's build session under the new section 8 *AI used to build*: model, instruction hashes, the four commits (075af72, 795a9d8, fba98bd, b4b12ab), `check.py` as the gate, and the blocked push as evidence that the AI couldn't publish its own work. Approved by James Gilbert. `CHECKPOINT` moved to row 3. The ledger verifies.

### Bad
- The record was written by hand after the session, and `recorded_at` holds the session date, not an exact time.

### Ugly
- The row is signed with the demo ledger key, not a verified identity, and separation is `none`. Earlier AI-assisted sessions on this repo remain unrecorded.

## v1.1.2 (draft), 2026-12-04: verify what's live

### Good
- Spec v1.1.1 (capsule `show-your-working-v4`). Stage 4 now requires, where output is published or deployed, a check that **what's live is what was checked**: fetch the live output and compare its hash with the checked output. It's added as a requirement, a step in the procedure and a line in the *AI used to build* table. Section 13 adds the limit: a match holds only at the moment of checking.
- The project template's `testing.md` has a row for the live check, and its `SYW.md` points at 1.1.1.

### Bad
- Found by the first real use. On the SYW website's first publish, the gate passed, but GitHub Pages was set to build from the branch, so the unchecked README went live for about 10 minutes. The gate checked the build correctly; nothing checked what was actually served.

### Ugly
- The live check is manual for now, on the site as everywhere else. The SYW website stays pinned to v1.1.0 until it's re-pinned.

## v1.1.3 (draft), 2026-12-04: sign-offs and confirmations

Follows up v0.1.4's Bad entry (reports unsigned; rows 1–2 awaiting James Gilbert's confirmation), which stays as written.

### Good
- Ledger row 4: James Gilbert signs off inspection reports SYW-IR-0001 and SYW-IR-0002, pinned by sha256. The reports themselves aren't edited.
- Ledger row 5: James Gilbert confirms the decisions in rows 1 and 2: both **returned**.
- Ledger row 6: records the follow-up build session for spec v1.1.1 (commit 7988ffb).
- The SYW-site ledger gets a matching follow-up row for its commit df319ef.

### Bad
- Signing off doesn't close the reports' open remedial actions. They stay open until a later row or report closes them.

### Ugly
- Each session record's own commit lands after the record, so it's covered by the next one. That's a structural gap, not an oversight.
- The decisions are recorded at James Gilbert's instruction in an AI session and signed with the demo key, not by him personally.

## v1.1.4 (draft), 2026-12-04: only the gated path can publish

### Good
- Spec v1.1.2 (capsule `show-your-working-v5`). Stage 1 now requires the gated path to be the **only** path to a consequence: any other route that can publish, deploy, send or act must be removed or blocked, and its absence checked. Fault 11 added to the catalogue: a second path that bypasses the gate. The *AI used to build* table says the same for pipelines.
- The project template's `testing.md` and `SYW.md` now ask how other publishing routes are blocked.

### Bad
- Found by the SYW website's second incident: GitHub's Jekyll starter workflow, added through the Pages settings, published the unchecked repo alongside the gated workflow. The live page was right only because the gated one finished last.

### Ugly
- Fault 11 isn't tested by any tool yet. The website's check for it is on its roadmap. Past inspection reports cover faults 1–10 only.

## v1.1.5 (draft), 2026-12-04: session for v1.1.2 recorded

### Good
- Ledger row 7 records the build session for spec v1.1.2 (commit 137cb3e), approved by James Gilbert. The ledger verifies against its checkpoint.

### Bad
- This commit comes after row 7 and is covered by the next session record.

### Ugly
- Nothing new.

## v1.1.6 (draft), 2026-12-04: the demo ledger enforces the v1.0 fields

Follows up v1.0.0's limit that the demo tools don't record the v1.0 fields, which stays as written.

### Good
- Spec v1.1.3 (capsule `show-your-working-v6`). The only change is to section 15's description of the demo tools.
- `syw-ledger-demo/0.2.0` refuses any record that breaks the spec v1.0 field rules from section 10:
  - `consequence_class` and `personal_data` on every record
  - `instruction_hashes` when an AI was used
  - an `authoriser_statement` confirming competence, time and information at C1+, plus what was checked at C2+
  - a `mandate_ref` for an agent action
- `syw-verify-demo/0.2.0` checks the same rules independently, with separate code. Rows written by ledger 0.1.0 are checked for integrity only and listed in `pre_v1_rows`, so the existing ledgers still verify as written.
- `saboteur-ledger/0.2.0` adds six faults: five records the writer must refuse, and a correctly signed row with missing fields that the verifier must catch. Result: 13 PASS · 1 FAIL. The FAIL is the known tail-truncation gap.
- New inspection report [SYW-IR-0003](reports/SYW-IR-0003.md), awaiting James Gilbert's sign-off.

### Bad
- The first saboteur run caught a real fault: the verifier's field check was written but never called. It was fixed before the recorded run.
- The checks cover presence and shape, not truth. Nothing checks that personal data is salted, or that a mandate is real.
- All 7 live rows predate 0.2.0. Rows 1–2 would fail the new rules.

### Ugly
- A key holder could label a new row with the old writer version to skip the field checks.
- Keystone and HAL still predate v1.0.

## v1.1.7 (draft), 2026-12-04: session for v1.1.3 recorded

### Good
- Ledger row 8 records commits `bccdff3` (row 7's own commit) and `1fd3207` (the v1.0 field rules), approved by James Gilbert. It's the first row written by ledger 0.2.0, so the new field rules checked it when it was written, and the verifier checks it again. The ledger verifies against its checkpoint.

### Bad
- This commit comes after row 8 and is covered by the next session record.
- SYW-IR-0003 still awaits sign-off.

### Ugly
- Nothing new.

## v1.1.8 (draft), 2026-12-04: SYW-IR-0003 signed off

Follows up v1.1.7's Bad entry (SYW-IR-0003 awaiting sign-off), which stays as written.

### Good
- Ledger row 9: James Gilbert signs off SYW-IR-0003, pinned by sha256, having read it in full. The report itself isn't edited.

### Bad
- Signing off doesn't close the report's remedial actions: the outside checkpoint (due 2027-02-27) and the decision on rows 1–2 stay open.

### Ugly
- Recorded at James Gilbert's instruction in an AI session and signed with the demo key, not by him personally.

## v1.1.9 (draft), 2026-12-08: reusable project prompt

### Good
- Added a [reusable AI prompt](AI-PROMPT.md) for applying SYW and the project template in another repository, linked from the README.

### Bad
- The prompt is guidance, not evidence that a project meets the required controls.

### Ugly
- The assistant still depends on access to the pinned practice, real project evidence and a human decision; the experimental tools remain incomplete.

## v1.1.10 (draft), 2026-12-08: personal signing key and ledger 2

### Good
- James Gilbert's personal signing key is registered (ledger 2 row 1, `28dbecbf…`). He signed the row himself, and will use the key for SYW and every project ledger, starting with the syw-health-checker spec sign-off.
- `tools/check.py` now verifies both ledgers with their checkpoints.

### Bad
- The demo key `aa34c054…` was lost, so ledger 1 is frozen at row 9. Ledger 2 records row 9's hash but cannot prove the same person held both keys.

### Ugly
- One person holds every role and the key is not tied to a verified identity; separation is still `none`.

## v1.1.11 (draft), 2026-12-09: broken legacy links

### Good
- Fixed the three links in `tools/HAL_MVP_REQUIREMENTS.md`, `tools/KEYSTONE_MVP_REQUIREMENTS.md` and `tools/SABOTEUR_MVP_REQUIREMENTS.md` that pointed outside the repo to `../../Giblets_Legacy/`. They now name the legacy source as plain text. `tools/check.py` passes all checks again.

### Bad
- The legacy HAL, Keystone Gate and Saboteur documents aren't in this repo or on GitHub, so readers can't follow those references.

### Ugly
- The repo moved to `Repos/show-your-work` without `Giblets_Legacy` beside it, which is what broke the links. Its git history before the move wasn't carried over either.

## v1.1.12 (draft), 2026-12-09: new repo address

### Good
- SYW now lives at https://github.com/Thegiblets/show-your-work. [AI-PROMPT.md](AI-PROMPT.md) and the project template's [docs/SYW.md](templates/project/docs/SYW.md) point there instead of `JamesTheGiblet/SYW`.

### Bad
- The new repo's history starts at its import on 2026-12-09. Commits before that, including `cda7fb5` (v1.1.3), exist only in `JamesTheGiblet/SYW`.

### Ugly
- Projects already pinned to an older commit, such as syw-health-checker at `cda7fb5`, must keep pointing at `JamesTheGiblet/SYW`. That repo has to stay, or those pins break.
