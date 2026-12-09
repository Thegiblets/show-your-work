"""Demonstration-only HAL return/refusal seals; never authorises an action."""

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)


VERSION = "syw-hal-demo/0.1.0"
LIMITS = [
    "Demonstration only: the ephemeral signing key is not a verified human identity.",
    "This seal never authorises an action and is not a signed, chained use record.",
    "Evidence files are unsigned; their digests do not establish provenance or truth.",
]


class InvalidInput(ValueError):
    pass


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def read_file(path):
    try:
        return Path(path).read_bytes()
    except (OSError, ValueError) as exc:
        raise InvalidInput(f"Cannot read {path}: {exc}") from exc


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise InvalidInput(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(data, name):
    try:
        value = json.loads(
            data.decode("utf-8-sig"), object_pairs_hook=unique_object,
            parse_constant=lambda value: (_ for _ in ()).throw(
                InvalidInput(f"Invalid JSON constant in {name}: {value}")
            ),
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise InvalidInput(f"Invalid JSON in {name}: {exc}") from exc
    if not isinstance(value, dict):
        raise InvalidInput(f"{name} must be a JSON object")
    return value


def required_text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise InvalidInput(f"{name} must be non-empty text")
    if "MUST-RUN" in value or "COMPUTE-ON-FREEZE" in value:
        raise InvalidInput(f"{name} contains a placeholder")
    return value


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def check_pinned_file(ref, base, name):
    if not isinstance(ref, dict) or set(ref) != {"path", "sha256"}:
        raise InvalidInput(f"{name} must contain path and sha256")
    path = required_text(ref["path"], f"{name} path")
    if sha256(read_file(base / path)) != ref["sha256"]:
        raise InvalidInput(f"{name} does not match its pinned digest")


def evidence(gate_path, report_path, output_path, policy_path, target_path, manifest_path):
    gate_data = read_file(gate_path)
    report_data = read_file(report_path)
    output_data = read_file(output_path)
    policy_data = read_file(policy_path)
    target_data = read_file(target_path)
    manifest_data = read_file(manifest_path)
    gate = read_json(gate_data, "gate result")
    report = read_json(report_data, "Saboteur report")
    policy = read_json(policy_data, "policy")
    manifest = read_json(manifest_data, "manifest")
    use_id = required_text(gate.get("use_id"), "gate use_id")
    operator = required_text(gate.get("operator"), "gate operator")
    purpose = required_text(gate.get("purpose"), "gate purpose")
    if gate.get("consequence_class") != "C1":
        raise InvalidInput("Only C1 demonstration evidence is supported")
    if gate.get("overall") not in ("pass", "blocked"):
        raise InvalidInput("Gate result has no recognised outcome")
    output = gate.get("output")
    if not isinstance(output, dict) or output.get("sha256") != sha256(output_data):
        raise InvalidInput("Output does not match the gate result")
    if gate.get("policy_sha256") != sha256(policy_data):
        raise InvalidInput("Policy does not match the gate result")
    if gate.get("manifest_sha256") != sha256(manifest_data):
        raise InvalidInput("Manifest does not match the gate result")
    if (manifest.get("use_id") != use_id or manifest.get("operator") != operator
            or manifest.get("purpose") != purpose
            or manifest.get("consequence_class") != "C1"
            or manifest.get("output") != output or manifest.get("inputs") != gate.get("inputs")):
        raise InvalidInput("Manifest does not match the gate result")
    sources = policy.get("sources")
    if (not isinstance(sources, dict) or not sources or sources != gate.get("sources")
            or policy.get("scope") != gate.get("rule_scope")):
        raise InvalidInput("Policy sources or scope do not match the gate result")
    inputs = manifest.get("inputs")
    if not isinstance(inputs, list) or not inputs:
        raise InvalidInput("Manifest must contain pinned inputs")
    for index, ref in enumerate(inputs, 1):
        check_pinned_file(ref, Path(manifest_path).resolve().parent, f"input {index}")
    check_pinned_file(output, Path(manifest_path).resolve().parent, "output")
    for source_id, ref in sources.items():
        check_pinned_file(ref, Path(policy_path).resolve().parent, f"source {source_id}")
    if gate.get("gate_sha256") != sha256(target_data):
        raise InvalidInput("Gate code does not match the gate result")
    if report.get("target_sha256") != sha256(target_data) or report.get("target_unchanged") is not True:
        raise InvalidInput("Saboteur report does not match an unchanged gate")
    tests = report.get("tests")
    summary = report.get("summary")
    if not isinstance(tests, list) or not tests or not isinstance(summary, dict):
        raise InvalidInput("Saboteur report must contain tests and a summary")
    counts = {"PASS": 0, "FAIL": 0, "UGLY": 0, "SKIP": 0}
    for test in tests:
        if (not isinstance(test, dict) or not isinstance(test.get("verdict"), str)
                or test["verdict"] not in counts):
            raise InvalidInput("Saboteur report contains an invalid test verdict")
        counts[test["verdict"]] += 1
    if set(summary) != set(counts) or any(
        type(summary[key]) is not int or summary[key] != value for key, value in counts.items()
    ):
        raise InvalidInput("Saboteur summary does not match its tests")
    return {
        "use_id": use_id,
        "operator": operator,
        "purpose": purpose,
        "consequence_class": "C1",
        "gate_outcome": gate["overall"],
        "saboteur_summary": counts,
        "digests": {
            "gate_result_sha256": sha256(gate_data),
            "saboteur_report_sha256": sha256(report_data),
            "output_sha256": sha256(output_data),
            "policy_sha256": sha256(policy_data),
            "gate_code_sha256": sha256(target_data),
            "manifest_sha256": sha256(manifest_data),
        },
    }


def make_demo_seal(review, decision, action, rationale):
    if decision not in ("return", "refuse"):
        raise InvalidInput("Demo seals can only return or refuse; approval is unavailable")
    required_text(action, "action")
    required_text(rationale, "rationale")
    private_key = Ed25519PrivateKey.generate()
    public_key = private_key.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    ).hex()
    payload = {
        "seal_version": VERSION,
        "algorithm": "Ed25519",
        "demo_only": True,
        "authoriser": "demonstration only; not a verified human",
        "separation": "none",
        "authorisation_granted": False,
        "decision": decision,
        "action": action,
        "rationale": rationale,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "review": review,
        "limits": LIMITS,
    }
    return {
        "payload": payload,
        "public_key_hex": public_key,
        "signature_hex": private_key.sign(canonical(payload)).hex(),
    }


def verify_demo_seal(seal, trusted_key_hex, current_evidence):
    if set(seal) != {"payload", "public_key_hex", "signature_hex"}:
        raise InvalidInput("Seal must contain exactly payload, public_key_hex and signature_hex")
    payload = seal["payload"]
    expected_fields = {
        "seal_version", "algorithm", "demo_only", "authoriser", "separation",
        "authorisation_granted", "decision", "action", "rationale", "timestamp",
        "review", "limits",
    }
    if not isinstance(payload, dict) or set(payload) != expected_fields:
        raise InvalidInput("Seal payload has invalid fields")
    if (payload["seal_version"] != VERSION or payload["algorithm"] != "Ed25519"
            or payload["demo_only"] is not True
            or payload["authoriser"] != "demonstration only; not a verified human"
            or payload["authorisation_granted"] is not False
            or payload["separation"] != "none"
            or payload["decision"] not in ("return", "refuse")
            or payload["limits"] != LIMITS):
        raise InvalidInput("Seal is not a supported non-authorising demonstration")
    for field in ("action", "rationale", "timestamp"):
        required_text(payload[field], field)
    if payload["review"] != current_evidence:
        raise InvalidInput("Evidence differs from what the seal binds")
    if not isinstance(trusted_key_hex, str) or len(trusted_key_hex) != 64:
        raise InvalidInput("Trusted key must be 32 raw Ed25519 public-key bytes in hex")
    if seal["public_key_hex"] != trusted_key_hex:
        raise InvalidInput("Seal key does not match the explicitly trusted key")
    try:
        public_key = Ed25519PublicKey.from_public_bytes(bytes.fromhex(trusted_key_hex))
        if not isinstance(seal["signature_hex"], str):
            raise ValueError("Signature must be hex text")
        signature = bytes.fromhex(seal["signature_hex"])
        public_key.verify(signature, canonical(payload))
    except (ValueError, InvalidSignature) as exc:
        raise InvalidInput("Invalid key or seal signature") from exc
    return {"valid": True, "demo_only": True, "authorisation_granted": False,
            "decision": payload["decision"], "use_id": current_evidence["use_id"]}


def add_evidence_args(parser):
    parser.add_argument("--gate-result", required=True, type=Path)
    parser.add_argument("--saboteur-report", required=True, type=Path)
    parser.add_argument("--output-file", required=True, type=Path)
    parser.add_argument("--policy", required=True, type=Path)
    parser.add_argument("--gate-code", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("demo-seal")
    add_evidence_args(create)
    create.add_argument("--decision", required=True, choices=("return", "refuse"))
    create.add_argument("--action", required=True)
    create.add_argument("--rationale", required=True)
    verify = commands.add_parser("verify")
    add_evidence_args(verify)
    verify.add_argument("--seal", required=True, type=Path)
    verify.add_argument("--trusted-key-hex", required=True)
    args = parser.parse_args(argv)
    try:
        review = evidence(args.gate_result, args.saboteur_report, args.output_file,
                          args.policy, args.gate_code, args.manifest)
        if args.command == "demo-seal":
            result = make_demo_seal(review, args.decision, args.action, args.rationale)
        else:
            seal = read_json(read_file(args.seal), "seal")
            result = verify_demo_seal(seal, args.trusted_key_hex, review)
    except InvalidInput as exc:
        print(json.dumps({"valid": False, "authorisation_granted": False,
                          "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
