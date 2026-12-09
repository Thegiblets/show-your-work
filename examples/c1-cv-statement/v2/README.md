# Worked example v2: corrected C1 CV statement

**Use ID:** `syw-use-2026-11-29-0002` · **corrects** `syw-use-2026-11-29-0001` · **Ledger row 2** · **Decision: returned**

The output in [output.txt](output.txt) was produced by Claude (claude-opus-5-5) on 2026-11-29 from [prompt.txt](prompt.txt). The prompt fixes v1's two faults: it uses section 2 only (no header, no section 1), and it describes no role as "former".

## Claim trace

| Line | Claim | Source ([source-section2.txt](source-section2.txt)) | In scope? |
|---|---|---|---|
| 1 | Background as carpenter, caretaker, fire door inspector | "my own background: carpenter, caretaker, fire door inspector" | yes |
| 1 | Now applying the same discipline to AI | "and now applying the same discipline to AI" | yes |
| 2 | Took on making the use of AI traceable, contained and signed off | "The problem I took on: making the use of AI traceable, contained and signed off" | yes |
| 2 | Modelled on fire door inspection and UK safe systems of work | "The model behind it: fire door inspection and UK safe systems of work." | yes |

## Five stages

| Stage | Result | Evidence |
|---|---|---|
| Contain | Keystone 0.3.0: **blocked**. Both lines are paraphrases, and the gate only passes verbatim whole-sentence excerpts. | [gate-result.json](gate-result.json) |
| Test | Saboteur on the same gate bytes: 13 PASS · 0 FAIL · 5 SKIP | [keystone-report.json](../../../tools/the_saboteur/examples/keystone-report.json) |
| Record | Signed, chained ledger row 2, `corrects` row 1 | [use-record.json](use-record.json) |
| Verify | syw_verify: valid | [ledger](../../../ledger/README.md) |
| Decide | HAL demo seal: **return** | [hal-seal.json](hal-seal.json), key [hal-demo-public-key.txt](hal-demo-public-key.txt) |

## What this shows

Every claim checks out against the source by hand, and the gate still blocks the output. **That's correct behaviour**: a deterministic gate that can't check a paraphrase must not pass one (P1, P3). The finding is about coverage. Keystone 0.3.0 can't gate reworded CV statements, so C1 prose can't reach "approved" until there's a deterministic rule for it (e.g. structured claims mapped to source spans).

Two more things stop this use being approved, whatever the gate says:
- The HAL demo can only return or refuse.
- The authoriser is a demo key, not a verified human. James Gilbert still needs to confirm the decision in a later ledger row.
