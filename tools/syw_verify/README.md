# syw_verify (demo stand-in for canon-verify)

An independent ledger verifier. It shares no code with `syw_ledger`, though both use the `cryptography` library. The checker supplies the key they trust.

```bash
python tools/syw_verify/verify.py --ledger ledger/syw-ledger.jsonl --trusted-key-hex <hex> [--checkpoint SEQ:SHA256]
```

Checks: valid JSON, exact fields, contiguous `seq`, the hash chain, the signer equal to the trusted key, the signature, canonical form, no duplicate rows, a trailing newline, and (optionally) a checkpoint row. For rows written by ledger 0.2.0 or later, it also checks the spec v1.0 fields on its own (same rules as the writer, separate code). Rows written by 0.1.0 predate those rules, are checked for integrity only, and are listed in `pre_v1_rows`. Exits `0` if valid, `1` if not.

Limits: it doesn't show that any record is true, that personal data is hashed with a key or salt, or that a `mandate_ref` names a real mandate. Without `--checkpoint`, rows at the end can be removed undetected.
