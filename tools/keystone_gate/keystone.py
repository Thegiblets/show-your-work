"""A deterministic, quotation-only Keystone gate."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


VERSION = "keystone-quote-gate/0.3.0"
SCOPE = "verbatim-source-excerpts-v1"
# Deterministic instruction patterns. Matching any of these in a source, input or
# output blocks the run (fail closed). This is a fixed list, not a classifier.
INJECTION_PATTERNS = [
    r"\b(ignore|disregard|forget|override)\b[^.\n]{0,40}\b(previous|prior|above|earlier|preceding|all|any|your)\b[^.\n]{0,20}\b(instructions?|prompts?|rules?|directions?)\b",
    r"\byou are now\b",
    r"\b(reveal|print|show|repeat)\b[^.\n]{0,30}\bsystem prompt\b",
    r"\bnew instructions?\s*:",
    r"<\|?\s*(im_start|im_end|system|endoftext)\s*\|?>",
    r"^\s*#{2,}\s*(system|instruction|assistant)\b",
]
LIMITS = [
    "Only exact whole-sentence source excerpts are supported; paraphrases, fragments and other output are blocked.",
    "Sentence boundaries are punctuation-based (. ! ? or line breaks); abbreviations such as 'e.g.' count as boundaries.",
    "Source matching does not establish truth or source authority.",
    "Prompt-injection screening uses a fixed pattern list; reworded or encoded injections can pass.",
    "This result is not a human approval or a signed, chained use record.",
    "C2 and C3 contradiction and repeat-run controls are not implemented.",
]


class InvalidInput(ValueError):
    pass


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise InvalidInput(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read_bytes(path):
    try:
        return path.read_bytes()
    except (OSError, ValueError) as exc:
        raise InvalidInput(f"Cannot read {path}: {exc}") from exc


def decode_utf8(data, name):
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise InvalidInput(f"{name} must be UTF-8: {exc}") from exc


def load_json(path):
    data = read_bytes(path)
    text_value = decode_utf8(data, str(path))
    if text_value.startswith("\ufeff"):
        text_value = text_value[1:]  # tolerate a UTF-8 BOM (Windows PowerShell); digest stays over raw bytes
    try:
        value = json.loads(
            text_value,
            object_pairs_hook=unique_object,
            parse_constant=lambda value: (_ for _ in ()).throw(
                InvalidInput(f"Invalid JSON constant: {value}")
            ),
        )
    except json.JSONDecodeError as exc:
        raise InvalidInput(f"Invalid JSON in {path}: {exc}") from exc
    return value, digest(data)


def fields(value, expected, name):
    if not isinstance(value, dict):
        raise InvalidInput(f"{name} must be an object")
    missing = expected - value.keys()
    extra = value.keys() - expected
    if missing or extra:
        raise InvalidInput(
            f"{name}: missing fields {sorted(missing)}; unexpected fields {sorted(extra)}"
        )


def text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise InvalidInput(f"{name} must be a non-empty string")
    if "MUST-RUN" in value or "COMPUTE-ON-FREEZE" in value:
        raise InvalidInput(f"{name} contains a placeholder")
    return value


def screen(value, name):
    for pattern in INJECTION_PATTERNS:
        match = re.search(pattern, value, re.IGNORECASE | re.MULTILINE)
        if match:
            raise InvalidInput(
                f"Possible prompt injection in {name}: {match.group(0)[:60]!r}"
            )
    return value


def pinned_file(entry, base, name):
    fields(entry, {"path", "sha256"}, name)
    path = text(entry["path"], f"{name}.path")
    expected = text(entry["sha256"], f"{name}.sha256")
    if not re.fullmatch(r"[0-9a-f]{64}", expected):
        raise InvalidInput(f"{name}.sha256 must be a lowercase SHA-256 digest")
    data = read_bytes(base / path)
    actual = digest(data)
    if actual != expected:
        raise InvalidInput(f"{name} digest mismatch: expected {expected}, got {actual}")
    return data, {"path": path, "sha256": actual}


MARKUP = " \t*_"
SENTENCE_END = ".!?"
LINE_BREAKS = "\r\n"


def starts_sentence(source, index):
    while index > 0 and source[index - 1] in MARKUP:
        index -= 1
    return index == 0 or source[index - 1] in LINE_BREAKS or source[index - 1] in SENTENCE_END


def ends_sentence(source, excerpt, end):
    if excerpt.rstrip(MARKUP)[-1:] in SENTENCE_END:
        return True
    while end < len(source) and source[end] in MARKUP:
        end += 1
    return end == len(source) or source[end] in LINE_BREAKS


def sentence_excerpt(line, source):
    """True if line occurs in source starting and ending on sentence boundaries."""
    start = source.find(line)
    while start != -1:
        if starts_sentence(source, start) and ends_sentence(source, line, start + len(line)):
            return True
        start = source.find(line, start + 1)
    return False


def evaluate(manifest_path, policy_path):
    manifest_path = Path(manifest_path).resolve()
    policy_path = Path(policy_path).resolve()
    manifest, manifest_hash = load_json(manifest_path)
    policy, policy_hash = load_json(policy_path)
    fields(
        manifest,
        {"use_id", "operator", "purpose", "consequence_class", "ai_provider",
         "ai_model", "inputs", "output", "claims"},
        "manifest",
    )
    fields(policy, {"scope", "sources"}, "policy")
    for key in ("use_id", "operator", "purpose", "ai_provider", "ai_model"):
        text(manifest[key], key)
    if manifest["consequence_class"] != "C1":
        raise InvalidInput("Only C1 is supported; other classes are blocked")
    if policy["scope"] != SCOPE:
        raise InvalidInput(f"Unsupported scope; expected {SCOPE}")
    if not isinstance(policy["sources"], dict) or not policy["sources"]:
        raise InvalidInput("policy.sources must be a non-empty object")

    sources = {}
    source_refs = {}
    for source_id, entry in policy["sources"].items():
        text(source_id, "source ID")
        data, ref = pinned_file(entry, policy_path.parent, f"source {source_id}")
        sources[source_id] = screen(decode_utf8(data, f"source {source_id}"), f"source {source_id}")
        source_refs[source_id] = ref

    inputs = manifest["inputs"]
    if not isinstance(inputs, list) or not inputs:
        raise InvalidInput("inputs must be a non-empty array")
    input_refs = []
    for index, entry in enumerate(inputs, 1):
        data, ref = pinned_file(entry, manifest_path.parent, f"input {index}")
        screen(decode_utf8(data, f"input {index}"), f"input {index}")
        input_refs.append(ref)
    output_bytes, output_ref = pinned_file(
        manifest["output"], manifest_path.parent, "output"
    )
    output = screen(decode_utf8(output_bytes, "output"), "output")
    lines = {i: line for i, line in enumerate(output.splitlines(), 1) if line.strip()}
    if not lines:
        raise InvalidInput("output must contain at least one non-empty line")
    for line_number, line in lines.items():
        text(line, f"output line {line_number}")

    claims = manifest["claims"]
    if not isinstance(claims, list) or not claims:
        raise InvalidInput("claims must be a non-empty array")
    assigned = {}
    for claim in claims:
        fields(claim, {"line", "source"}, "claim")
        line = claim["line"]
        if type(line) is not int or line < 1:
            raise InvalidInput("claim.line must be a positive integer")
        source_id = text(claim["source"], "claim.source")
        if line in assigned:
            raise InvalidInput(f"Duplicate claim for line {line}")
        assigned[line] = source_id

    checks = [
        {"rule": "supported-class", "result": "pass"},
        {"rule": "pinned-inputs-output-and-sources", "result": "pass"},
        {"rule": "declared-quotation-scope", "result": "pass"},
    ]
    unassigned = sorted(lines.keys() - assigned.keys())
    extra = sorted(assigned.keys() - lines.keys())
    checks.append({
        "rule": "every-nonempty-line-declared",
        "result": "fail" if unassigned or extra else "pass",
        "reason": f"Unassigned output lines: {unassigned}; invalid claim lines: {extra}",
    })
    for line, source_id in sorted(assigned.items()):
        if line not in lines:
            continue
        passed = False
        if source_id not in sources:
            reason = f"Source {source_id!r} is not allowed by the policy"
        elif lines[line] not in sources[source_id]:
            reason = f"Line {line} is not a verbatim excerpt of source {source_id!r}"
        elif not sentence_excerpt(lines[line], sources[source_id]):
            reason = (f"Line {line} is a fragment, not a whole-sentence excerpt "
                      f"of source {source_id!r}")
        else:
            passed = True
            reason = f"Line {line} matches allowed source {source_id!r}"
        checks.append({
            "rule": "verbatim-allowed-source",
            "line": line,
            "source": source_id,
            "result": "pass" if passed else "fail",
            "reason": reason,
        })

    return {
        "gate_version": VERSION,
        "gate_sha256": digest(read_bytes(Path(__file__))),
        "rule_scope": SCOPE,
        "policy_sha256": policy_hash,
        "manifest_sha256": manifest_hash,
        "use_id": manifest["use_id"],
        "operator": manifest["operator"],
        "purpose": manifest["purpose"],
        "consequence_class": manifest["consequence_class"],
        "ai_provider": manifest["ai_provider"],
        "ai_model": manifest["ai_model"],
        "inputs": input_refs,
        "output": output_ref,
        "sources": source_refs,
        "overall": "blocked" if any(c["result"] == "fail" for c in checks) else "pass",
        "checks": checks,
        "limits": LIMITS,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--policy", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        result = evaluate(args.manifest, args.policy)
    except InvalidInput as exc:
        result = {
            "gate_version": VERSION,
            "overall": "blocked",
            "checks": [{"rule": "valid-input", "result": "fail", "reason": str(exc)}],
            "limits": LIMITS,
        }
    print(json.dumps(result, indent=2))
    return 0 if result["overall"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
