# Worked example: a C1 CV statement under SYW

One real AI use taken through all five stages. This one isn't made up: the output in [output.txt](output.txt) was produced by Claude (claude-opus-5-5) on 2026-11-29, from the prompt in [prompt.txt](prompt.txt), with section 2 of [SHOW_YOUR_WORKING.md](../../SHOW_YOUR_WORKING.md) as the only source.

> **Status: CLOSED, RETURNED.** Ledger row 1. This page was written before the tools ran, so the `MUST-RUN` notes below are kept as they were written. The real results:
>
> | Stage | Result | Evidence |
> |---|---|---|
> | Contain | Keystone 0.3.0: **blocked** (not a verbatim excerpt). Run retroactively, after the output was produced. | [gate-result.json](gate-result.json) |
> | Test | Saboteur on Keystone 0.3.0: 13 PASS · 0 FAIL · 5 SKIP | [keystone-report.json](../../tools/the_saboteur/examples/keystone-report.json) |
> | Record | Use record signed and chained, ledger row 1 | [use-record.json](use-record.json), [ledger](../../ledger/) |
> | Verify | syw_verify: valid, 2 rows, checkpoint 2 | [ledger/README.md](../../ledger/README.md) |
> | Decide | HAL demo seal: **return** (signature verifies; demo key, not a verified human) | [hal-seal.json](hal-seal.json) |
>
> Corrected by [v2](v2/README.md).

---

## 0. The job

| | |
|---|---|
| **Purpose** | Draft a two-sentence CV personal statement |
| **Operator** | James Gilbert |
| **Proposed class** | **C1 (Material)**. Others (employers) will rely on the facts in it. Section 7 lists "a CV statement" as a C1 example. |
| **Why not C0** | It isn't rewording my own text. The AI produced substance. |
| **Why not C2** | It doesn't directly decide money, a contract or anything for a third party. The employer makes that decision. |

## 1. Contain

**Inputs, hash-pinned (real values):**

| Input | sha256 |
|---|---|
| prompt.txt | `9d7a60ba219db388659d2d181da1b11860a8629e3c408d8088051d30676e3d08` |
| [source-SHOW_YOUR_WORKING-v0.1.0.md](source-SHOW_YOUR_WORKING-v0.1.0.md) (frozen copy of the spec as used) | `e71ed069a5ae6b3f80dc4e0e807423e5c9b40fa66dd36c6dfc98e7cf20253516` |
| **output.txt** | `3942e60a076fdc12afe8bd2b2794b08048af03f4c19eab91ef5320d3533d8459` |

**Claim-to-source trace.** This is what the C1 rule "unsourced claims rejected" has to establish. I've done it by hand here. The Keystone Gate has to do it deterministically.

| # | Claim in output | Source (SHOW_YOUR_WORKING.md section 2) | Result |
|---|---|---|---|
| 1 | Former carpenter | "carpenter, caretaker, fire door inspector" | sourced |
| 2 | Former caretaker | same | sourced |
| 3 | Former fire door inspector | same | sourced |
| 4 | Now applies the same discipline to AI | "now applying the same discipline to AI" | sourced |
| 5 | Author of SYW | header table: Author, James Gilbert | **out of scope:** in the document, but not in section 2 |
| 6 | SYW is a safe system of work for using AI | Section 2 "A safe system of work for using AI" | sourced |
| 7 | Contained, tested, recorded, verifiable, signed off by a named human | Section 1 the five bullet points | **out of scope:** in the document, but not in section 2 |

**Finding:** the prompt limited the AI to section 2, but claims 5 and 7 come from the header and section 1. They're true, but they break the declared scope, which is fault 4 in the catalogue. A correct gate should block this output, and the recommended decision is **returned**. The output is kept as produced, because rows are forward only. A corrected draft would be a new use record with `corrects: syw-use-2026-11-29-0001`.

Notes:
- **"Former"** is an inference. The source lists the roles as background, not as current jobs. An authoriser should confirm it rather than let it through on the trace alone. That's exactly the kind of thing a deterministic gate can't judge (Known limits: *Correctness*).
- The prompt explicitly forbade years, employers and qualifications, and none appear.

**Gate result:** `MUST-RUN`. Run the Keystone Gate (C1 ruleset) over output.txt with SHOW_YOUR_WORKING.md as the store. Record the per-rule pass/fail and the gate `scp_id`.

## 2. Test

At C1 the gate needs **standing saboteur suite** coverage. `saboteur_run_ref` is optional at C1, but the permit box still needs ticking.

`MUST-RUN`. Cite the most recent the-saboteur run against the C1 ruleset version used above. If it's older than the last gate change, re-run it first. See [reports/SYW-IR-0001.md](../../reports/SYW-IR-0001.md).

## 3. Record

The use record is [use-record.json](use-record.json). All hashes are real. Fields that need tools are `MUST-RUN`. It's then signed and chained into ChronoSCRIBE.

## 4. Verify

At C1: the record must verify on a **fresh clone**.

```bash
git clone <repo> /tmp/syw-fresh && cd /tmp/syw-fresh
canon-verify --key <operator did:key> <ledger path>   # MUST-RUN
sha256sum examples/c1-cv-statement/*.txt examples/c1-cv-statement/source-*.md   # must match the table in section 1
```

## 5. Decide

Run the [permit to work](../../templates/permit-to-work.md), then `hal.py seal`.

- **Separation:** `none`. James is operator and authoriser. That's allowed at C1 (only C2 wants a distinct authoriser, and C3 refuses single-operator work), but it must be stated.
- **Decision:** `MUST-RUN`. The recommendation is **returned**, because of the scope finding in section 1. Also check whether "former" is accurate.

## What this example shows

- The whole SYW case for a two-line CV statement fits on one page.
- The hard part isn't the AI. It's the **claim trace**. Every fact has to point at a source, or it doesn't go out.
- Where one person holds every role, SYW doesn't hide it. The separation field says `none`.
