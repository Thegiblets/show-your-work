"""Re-verify all SYW evidence and check the docs still match the code.

Run from anywhere: python tools/check.py   (add --quick to skip the test suites)
Exits 0 only if every check passes. Fails loud (P4): a check that can't run is a failure.
"""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run(*args, cwd=ROOT):
    p = subprocess.run([sys.executable, *map(str, args)], cwd=cwd, capture_output=True,
                       text=True, encoding="utf-8", timeout=300, check=False)
    return p.returncode, p.stdout, p.stderr


def version(path):
    m = re.search(r'^VERSION = "([^"]+)"', (TOOLS / path).read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else None


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def guarded(name, fn):
    try:
        fn()
    except Exception as exc:  # fail loud, never skip
        check(name, False, f"could not run: {exc}")


def tests():
    for suite in ("keystone_gate", "the_saboteur", "hal"):
        code, out, err = run("-m", "pytest", "-q", "-p", "no:cacheprovider", cwd=TOOLS / suite)
        tail = (out.strip().splitlines() or [err.strip()])[-1]
        check(f"tests: {suite}", code == 0, tail)


def gate_results():
    gate = TOOLS / "keystone_gate" / "keystone.py"
    for d, m, p in [
        ("tools/keystone_gate/examples", "syw-manifest.json", "syw-policy.json"),
        ("examples/c1-cv-statement", "manifest.json", "policy.json"),
        ("examples/c1-cv-statement/v2", "manifest.json", "policy.json"),
    ]:
        recorded = ROOT / d / ("syw-result.json" if "tools" in d else "gate-result.json")
        _, out, _ = run(gate, "--manifest", ROOT / d / m, "--policy", ROOT / d / p)
        check(f"gate result reproduces: {d}", json.loads(out) == load(recorded),
              "re-run the gate and re-seal" if json.loads(out) != load(recorded) else load(recorded)["overall"])


def saboteur_reports():
    k = load(TOOLS / "the_saboteur/examples/keystone-report.json")
    check("saboteur report matches current gate", k["target_sha256"] == sha(TOOLS / "keystone_gate/keystone.py"),
          "gate changed since last saboteur run" if k["target_sha256"] != sha(TOOLS / "keystone_gate/keystone.py") else k["gate_version"])
    check("saboteur report matches current harness", k["harness_sha256"] == sha(TOOLS / "the_saboteur/saboteur.py"))
    l = load(TOOLS / "the_saboteur/examples/ledger-report.json")
    check("ledger report matches current ledger/verifier/harness",
          l["ledger_sha256"] == sha(TOOLS / "syw_ledger/ledger.py")
          and l["verifier_sha256"] == sha(TOOLS / "syw_verify/verify.py")
          and l["harness_sha256"] == sha(TOOLS / "the_saboteur/ledger_saboteur.py"))


def seals():
    S = "tools/the_saboteur/examples/keystone-report.json"
    K = "tools/keystone_gate/examples"
    for label, gate, out, pol, man, seal, key in [
        ("tool demo", f"{K}/syw-result.json", f"{K}/syw-excerpts.txt", f"{K}/syw-policy.json", f"{K}/syw-manifest.json",
         "tools/hal/examples/syw-return-seal.json", "tools/hal/examples/syw-demo-public-key.txt"),
        *[(d, f"{d}/gate-result.json", f"{d}/output.txt", f"{d}/policy.json", f"{d}/manifest.json",
           f"{d}/hal-seal.json", f"{d}/hal-demo-public-key.txt")
          for d in ("examples/c1-cv-statement", "examples/c1-cv-statement/v2")],
    ]:
        code, out_, _ = run(TOOLS / "hal/hal.py", "verify", "--gate-result", gate, "--saboteur-report", S,
                            "--output-file", out, "--policy", pol, "--gate-code", "tools/keystone_gate/keystone.py",
                            "--manifest", man, "--seal", seal, "--trusted-key-hex",
                            (ROOT / key).read_text(encoding="utf-8").strip())
        check(f"HAL seal verifies: {label}", code == 0, json.loads(out_).get("error", ""))


LEDGERS = (("syw-ledger.jsonl", "ledger-demo-public-key.txt", "CHECKPOINT"),  # frozen at row 9: key lost
           ("syw-ledger-2.jsonl", "ledger-2-public-key.txt", "CHECKPOINT-2"))


def ledger():
    for name, key, cp in LEDGERS:
        code, out, _ = run(TOOLS / "syw_verify/verify.py", "--ledger", f"ledger/{name}",
                           "--trusted-key-hex", (ROOT / "ledger" / key).read_text().strip(),
                           "--checkpoint", (ROOT / "ledger" / cp).read_text().strip())
        r = json.loads(out)
        check(f"{name} verifies with checkpoint", code == 0, f"{r['rows_checked']} rows; {r['errors'][:1]}")


def docs():
    gate_v = version("keystone_gate/keystone.py")
    sab = load(TOOLS / "the_saboteur/examples/keystone-report.json")["summary"]
    led = load(TOOLS / "the_saboteur/examples/ledger-report.json")["summary"]
    table = (TOOLS / "README.md").read_text(encoding="utf-8")
    for path in ("keystone_gate/keystone.py", "the_saboteur/saboteur.py", "the_saboteur/ledger_saboteur.py",
                 "hal/hal.py", "syw_ledger/ledger.py", "syw_verify/verify.py"):
        v = version(path)
        check(f"tools/README lists {v}", v and v in table)
    want = f"{sab['PASS']} PASS · {sab['FAIL']} FAIL · {sab['SKIP']} SKIP"
    check("tools/README gate saboteur counts", want in table, want)
    check("tools/README ledger saboteur counts", f"{led['PASS']} PASS · {led['FAIL']} FAIL" in table)
    sab_readme = (TOOLS / "the_saboteur/README.md").read_text(encoding="utf-8")
    check("saboteur README names current gate", f"({gate_v})" in sab_readme)
    check("CHANGELOG mentions current gate version",
          gate_v.split("/")[-1] in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))
    rows = sum(len((ROOT / "ledger" / name).read_bytes().splitlines()) for name, _, _ in LEDGERS)
    check("ledger README row count", (ROOT / "ledger/README.md").read_text(encoding="utf-8").count("| syw-use-") == rows,
          f"{rows} rows across ledgers")
    broken = []
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts or md.name.startswith("source-"):
            continue  # frozen evidence copies are hash-pinned and must not be edited
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", md.read_text(encoding="utf-8")):
            if "://" in target or target.startswith("mailto:"):
                continue
            if not (md.parent / target).exists():
                broken.append(f"{md.relative_to(ROOT)} -> {target}")
    check("markdown links resolve", not broken, "; ".join(broken[:5]))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if "--quick" not in sys.argv:
        guarded("tests", tests)
    for name, fn in [("gate results", gate_results), ("saboteur reports", saboteur_reports),
                     ("HAL seals", seals), ("ledger", ledger), ("docs", docs)]:
        guarded(name, fn)
    width = max(len(n) for n, _, _ in results)
    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name.ljust(width)}  {detail}")
    failed = sum(not ok for _, ok, _ in results)
    print(f"\n{len(results) - failed}/{len(results)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
