"""Demonstration append-only SYW ledger: hash-chained, Ed25519-signed JSON lines.

Stand-in for ChronoSCRIBE. Rows are only ever appended; nothing here edits or removes one.
"""

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey


VERSION = "syw-ledger-demo/0.2.0"
GENESIS = "0" * 64
PLACEHOLDERS = ("MUST-RUN", "COMPUTE-ON-FREEZE")


class LedgerError(ValueError):
    pass


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def contains_placeholder(value):
    if isinstance(value, str):
        return any(p in value for p in PLACEHOLDERS)
    if isinstance(value, dict):
        return any(contains_placeholder(k) or contains_placeholder(v) for k, v in value.items())
    if isinstance(value, list):
        return any(contains_placeholder(v) for v in value)
    return False


CLASSES = ("C0", "C1", "C2", "C3")
HEX64 = re.compile(r"[0-9a-f]{64}")


def v1_problems(record):
    """The spec v1.0 fields this writer enforces (spec section 10). Returns what's wrong, if anything."""
    problems = []
    cls = record.get("consequence_class")
    if cls not in CLASSES:
        problems.append("consequence_class must be C0, C1, C2 or C3")
    if not isinstance(record.get("personal_data"), bool):
        problems.append("personal_data must be true or false")
    if "ai_model" in record:
        hashes = record.get("instruction_hashes")
        if not isinstance(hashes, list) or not hashes or not all(
                isinstance(h, dict) and isinstance(h.get("sha256"), str) and HEX64.fullmatch(h["sha256"])
                for h in hashes):
            problems.append("instruction_hashes must list the sha256 of each instruction in force")
    if cls in ("C1", "C2", "C3"):
        st = record.get("authoriser_statement")
        if not isinstance(st, dict) or not all(st.get(k) is True for k in ("competence", "time", "information")):
            problems.append("authoriser_statement must confirm competence, time and information (C1+)")
        elif cls != "C1" and not (isinstance(st.get("checked"), str) and st["checked"].strip()):
            problems.append("authoriser_statement must say what was checked (C2+)")
    if record.get("agent") is True and not (isinstance(record.get("mandate_ref"), str) and record["mandate_ref"].strip()):
        problems.append("mandate_ref is required for an agent action")
    return problems


def load_key(path):
    try:
        key = serialization.load_pem_private_key(Path(path).read_bytes(), password=None)
    except (OSError, ValueError, TypeError) as exc:
        raise LedgerError(f"Cannot load signing key {path}: {exc}") from exc
    if not isinstance(key, Ed25519PrivateKey):
        raise LedgerError("Signing key must be Ed25519")
    return key


def public_hex(key):
    return key.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw).hex()


def keygen(out):
    out = Path(out)
    if out.exists():
        raise LedgerError(f"{out} exists; refusing to overwrite a key")
    key = Ed25519PrivateKey.generate()
    out.write_bytes(key.private_bytes(
        serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption()))
    return public_hex(key)


def last_row(ledger):
    if not ledger.exists():
        return 0, GENESIS
    lines = ledger.read_bytes().splitlines()
    if not lines:
        return 0, GENESIS
    last = lines[-1]
    try:
        seq = json.loads(last)["seq"]
    except (ValueError, KeyError, TypeError) as exc:
        raise LedgerError(f"Last ledger row is unreadable: {exc}") from exc
    return seq, hashlib.sha256(last).hexdigest()


def append(ledger, key_path, record):
    if not isinstance(record, dict) or not record:
        raise LedgerError("Record must be a non-empty JSON object")
    if contains_placeholder(record):
        raise LedgerError("Record contains a placeholder; P4 forbids writing it")
    problems = v1_problems(record)
    if problems:
        raise LedgerError("Record fails the v1.0 field rules: " + "; ".join(problems))
    key = load_key(key_path)
    ledger = Path(ledger)
    seq, prev = last_row(ledger)
    row = {
        "ledger_version": VERSION,
        "seq": seq + 1,
        "prev_sha256": prev,
        "appended_at": datetime.now(timezone.utc).isoformat(),
        "signer": public_hex(key),
        "record": record,
    }
    row["signature"] = key.sign(canonical(row).encode("ascii")).hex()
    with ledger.open("ab") as handle:
        handle.write(canonical(row).encode("ascii") + b"\n")
    return {"appended": True, "seq": row["seq"], "signer": row["signer"]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    gen = commands.add_parser("keygen")
    gen.add_argument("--out", required=True, type=Path)
    add = commands.add_parser("append")
    add.add_argument("--ledger", required=True, type=Path)
    add.add_argument("--key", required=True, type=Path)
    add.add_argument("--record", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "keygen":
            result = {"public_key_hex": keygen(args.out)}
        else:
            try:
                record = json.loads(args.record.read_text(encoding="utf-8-sig"))
            except (OSError, ValueError) as exc:
                raise LedgerError(f"Cannot read record: {exc}") from exc
            result = append(args.ledger, args.key, record)
    except LedgerError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
