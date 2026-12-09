"""Independent verifier for SYW demo ledgers. Shares no code with the ledger writer.

Stand-in for canon-verify. The checker names the key they trust; nothing is trusted from the file.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey


VERSION = "syw-verify-demo/0.2.0"
ROW_FIELDS = {"ledger_version", "seq", "prev_sha256", "appended_at", "signer", "record", "signature"}
LIMITS = [
    "Checks integrity, order, signer and the presence and shape of the v1.0 fields; says nothing about whether a record is true.",
    "Rows written by syw-ledger-demo/0.1.0 predate the v1.0 field rules and are checked for integrity only (listed in pre_v1_rows).",
    "Does not check that personal data is hashed with a key or salt, or that a mandate_ref names a real mandate.",
    "Without --checkpoint, rows at the end can be removed undetected; with it, only rows after the checkpoint can.",
    "Shares no code with the writer, but both rely on the same 'cryptography' library.",
]


# Rows written before the v1.0 field rules existed. They are checked for integrity only.
PRE_V1_WRITERS = {"syw-ledger-demo/0.1.0"}


def field_errors(rec):
    """Independent check of the spec v1.0 record fields (section 10). Shares no code with the writer."""
    out = []
    level = {"C0": 0, "C1": 1, "C2": 2, "C3": 3}.get(rec.get("consequence_class"))
    if level is None:
        out.append("bad consequence_class")
    if type(rec.get("personal_data")) is not bool:
        out.append("personal_data missing")
    if "ai_model" in rec:
        ih = rec.get("instruction_hashes")
        ok = isinstance(ih, list) and len(ih) > 0
        for item in ih if ok else []:
            digest = item.get("sha256") if isinstance(item, dict) else None
            if not (isinstance(digest, str) and len(digest) == 64 and all(ch in "0123456789abcdef" for ch in digest)):
                ok = False
        if not ok:
            out.append("instruction_hashes missing or malformed")
    if level and level >= 1:
        st = rec.get("authoriser_statement")
        if not isinstance(st, dict) or any(st.get(k) is not True for k in ("competence", "time", "information")):
            out.append("authoriser_statement does not confirm competence, time and information")
        elif level >= 2 and not str(st.get("checked") or "").strip():
            out.append("authoriser_statement does not say what was checked")
    if rec.get("agent") is True and not str(rec.get("mandate_ref") or "").strip():
        out.append("mandate_ref missing for an agent action")
    return out


def reencode(row):
    return json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def verify(ledger_path, trusted_key_hex, checkpoint=None):
    errors = []
    try:
        key = Ed25519PublicKey.from_public_bytes(bytes.fromhex(trusted_key_hex))
    except ValueError:
        return {"valid": False, "rows_checked": 0, "errors": ["Trusted key is not 32-byte hex"]}
    try:
        raw = Path(ledger_path).read_bytes()
    except OSError as exc:
        return {"valid": False, "rows_checked": 0, "errors": [f"Cannot read ledger: {exc}"]}
    lines = raw.splitlines()
    if not lines:
        errors.append("Ledger is empty")
    if raw and not raw.endswith(b"\n"):
        errors.append("Ledger does not end with a newline (possible truncation)")
    previous = "0" * 64
    seen = set()
    pre_v1 = []
    for number, line in enumerate(lines, 1):
        where = f"line {number}"
        try:
            row = json.loads(line)
        except ValueError:
            errors.append(f"{where}: not valid JSON")
            previous = hashlib.sha256(line).hexdigest()
            continue
        if not isinstance(row, dict) or set(row) != ROW_FIELDS:
            errors.append(f"{where}: unexpected fields")
        else:
            if row["seq"] != number:
                errors.append(f"{where}: seq {row['seq']} out of order (deleted, reordered or duplicated row)")
            if row["prev_sha256"] != previous:
                errors.append(f"{where}: chain broken; previous-row hash does not match")
            if row["signer"] != trusted_key_hex:
                errors.append(f"{where}: signed by an untrusted key")
            body = {k: v for k, v in row.items() if k != "signature"}
            try:
                key.verify(bytes.fromhex(row["signature"]), reencode(body).encode("ascii"))
            except (ValueError, TypeError, InvalidSignature):
                errors.append(f"{where}: signature does not verify against the trusted key")
            if reencode(row).encode("ascii") != line:
                errors.append(f"{where}: row is not in canonical form (edited by hand?)")
            if row["ledger_version"] in PRE_V1_WRITERS:
                pre_v1.append(number)
            elif not isinstance(row["record"], dict):
                errors.append(f"{where}: record is not an object")
            else:
                for problem in field_errors(row["record"]):
                    errors.append(f"{where}: {problem}")
        digest = hashlib.sha256(line).hexdigest()
        if digest in seen:
            errors.append(f"{where}: duplicate of an earlier row")
        seen.add(digest)
        previous = digest
    if checkpoint:
        try:
            seq_text, want = checkpoint.split(":", 1)
            seq = int(seq_text)
        except ValueError:
            errors.append("Checkpoint must be SEQ:SHA256")
        else:
            if len(lines) < seq:
                errors.append(f"Ledger has {len(lines)} rows but checkpoint is at row {seq} (truncated)")
            elif hashlib.sha256(lines[seq - 1]).hexdigest() != want:
                errors.append(f"Row {seq} does not match the checkpoint hash")
    return {
        "verifier": VERSION,
        "checkpoint": checkpoint,
        "ledger_sha256": hashlib.sha256(raw).hexdigest(),
        "trusted_key_hex": trusted_key_hex,
        "rows_checked": len(lines),
        "pre_v1_rows": pre_v1,
        "valid": not errors,
        "errors": errors,
        "limits": LIMITS,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", required=True, type=Path)
    parser.add_argument("--trusted-key-hex", required=True)
    parser.add_argument("--checkpoint", help="SEQ:SHA256 of a row you saved earlier")
    args = parser.parse_args(argv)
    result = verify(args.ledger, args.trusted_key_hex.strip(), args.checkpoint)
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
