# SYW demo ledger

Append-only, hash-chained, Ed25519-signed use records. Written by [syw_ledger](../tools/syw_ledger/ledger.py), checked by the independent [syw_verify](../tools/syw_verify/verify.py). These are demo stand-ins for ChronoSCRIBE and canon-verify.

| Row | use_id | Decision |
|---|---|---|
| 1 | syw-use-2026-11-29-0001 | returned |
| 2 | syw-use-2026-11-29-0002 (corrects 0001) | returned |
| 3 | syw-use-2026-12-04-0001 (build session, AI used to build) | approved |
| 4 | syw-use-2026-12-04-0002 (inspection sign-off: SYW-IR-0001 and SYW-IR-0002) | approved |
| 5 | syw-use-2026-12-04-0003 (James Gilbert confirms rows 1 and 2) | returned |
| 6 | syw-use-2026-12-04-0004 (build session: spec v1.1.1) | approved |
| 7 | syw-use-2026-12-04-0005 (build session: spec v1.1.2) | approved |
| 8 | syw-use-2026-12-04-0006 (build session: v1.0 fields enforced, spec v1.1.3; first row written by ledger 0.2.0) | approved |
| 9 | syw-use-2026-12-04-0007 (inspection sign-off: SYW-IR-0003) | approved |

Ledger 1 is frozen at row 9: its private key was lost. It still verifies with its public key. Ledger 2 (`syw-ledger-2.jsonl`) continues under James Gilbert's personal key, and its row 1 records row 9's hash (`d240d59c…`).

| Ledger 2 row | use_id | Decision |
|---|---|---|
| 1 | syw-use-2026-12-08-0001 (key registration: James Gilbert's personal key `28dbecbf…`, used for SYW and every project ledger) | approved |

**Verify it yourself (ideally on a fresh clone).** Ledger 2: same command with `syw-ledger-2.jsonl`, `ledger-2-public-key.txt` and `CHECKPOINT-2`. Ledger 1:

```bash
python tools/syw_verify/verify.py --ledger ledger/syw-ledger.jsonl \
  --trusted-key-hex $(cat ledger/ledger-demo-public-key.txt) \
  --checkpoint $(cat ledger/CHECKPOINT)
```

- **Trusted keys:** `ledger-demo-public-key.txt` is the demo key from 2026-11-29 (private key lost; ledger 1 frozen). `ledger-2-public-key.txt` is James Gilbert's personal key from 2026-12-08, kept outside every repo and never committed. Ledger 2 row 1 registers it; other project ledgers signed with it point there. Neither key is a verified human identity, and ledger 2 cannot prove the same person held both keys.
- **Checkpoint:** `CHECKPOINT` holds the seq and hash of the last row at the time of writing. Without it, rows at the end could be removed undetected (SYW section 13). Keep your own copy somewhere else.
- Never edit rows. A correction is a new row.
