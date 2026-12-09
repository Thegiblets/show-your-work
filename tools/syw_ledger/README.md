# syw_ledger (demo stand-in for ChronoSCRIBE)

Append-only JSON-lines ledger. Each row holds `seq`, `prev_sha256` (the hash of the previous row's bytes), a timestamp, the signer's Ed25519 public key, the record, and a signature over the canonical row.

```bash
python tools/syw_ledger/ledger.py keygen --out .keys/ledger-demo.pem
python tools/syw_ledger/ledger.py append --ledger ledger/syw-ledger.jsonl --key .keys/ledger-demo.pem --record use-record.json
```

- Refuses any record containing `MUST-RUN` or `COMPUTE-ON-FREEZE` (P4).
- Refuses any record that breaks the spec v1.0 field rules (section 10): `consequence_class` C0–C3 and `personal_data` true or false on every record; `instruction_hashes` (sha256 of each instruction in force) when `ai_model` is set; at C1+, an `authoriser_statement` confirming competence, time and information, plus what was checked at C2+; and a `mandate_ref` when `agent` is true. It checks that these are present and well formed, not that they're true.
- Never edits or removes rows, and `keygen` won't overwrite an existing key.
- Limits: a demo key isn't a verified identity, there's no locking for concurrent writers, and there's no external timestamping.
