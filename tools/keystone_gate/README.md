# Keystone quotation gate

This experimental CLI checks a deliberately narrow C1 task: output consisting entirely of verbatim excerpts from explicitly permitted, hash-pinned UTF-8 sources. It uses only Python's standard library. It is a first slice of the [Keystone MVP requirements](../KEYSTONE_MVP_REQUIREMENTS.md), **not a complete SYW gate or a permit to act**.

## Run the SYW example

From the SYW root:

```powershell
python tools\keystone_gate\keystone.py --manifest tools\keystone_gate\examples\syw-manifest.json --policy tools\keystone_gate\examples\syw-policy.json
python -m unittest discover -s tools\keystone_gate -p test_keystone.py -v
```

The [example output](examples/syw-excerpts.txt) was manually prepared from a [frozen copy of the SYW README](examples/source-README-v0.1.md), so editing the live README doesn't break the pinned hash. It is not presented as an actual AI use. The [manifest](examples/syw-manifest.json) identifies the use, input, output and each non-empty output line. The [policy](examples/syw-policy.json) defines the permitted source and its expected SHA-256 digest. The [example result](examples/syw-result.json) is a snapshot of a run, not a signed use record.

The CLI prints a JSON result and exits `0` for a pass of **these quotation checks only**, or `1` for a block, including malformed inputs and missing files. Argument errors exit `2`. Capture the result separately if needed; the tool does not write or sign a record.

## Check another use

1. Prepare a UTF-8 output with one verbatim excerpt per non-empty line. Blank lines are ignored. Each excerpt must be one or more **whole sentences** of the source: it must start at the start of a source line or after `.` `!` `?`, and end on `.` `!` `?` or at the end of a source line (spaces, `*` and `_` markup are ignored at the edges). Fragments are blocked, so a clause cannot be lifted out of a sentence (e.g. dropping a "not"). JSON files with a UTF-8 BOM (as written by Windows PowerShell) are accepted.
2. Create a policy like the example. The scope must be `verbatim-source-excerpts-v1`; each permitted source has an ID, path and lowercase SHA-256 digest. Source paths are relative to the policy file.
3. Create a manifest like the example, with actual use metadata and at least one hash-pinned input. Input and output paths are relative to the manifest. Supply the output digest and map every non-empty output line number to exactly one permitted source ID. Use `C1` as the consequence class.
4. Run the command with your manifest and policy. Review every check and retain the result with the supporting evidence as appropriate.

For example, obtain a digest in PowerShell with `(Get-FileHash -Algorithm SHA256 <path>).Hash.ToLowerInvariant()`. If a pinned input, output or source changes, the run blocks until the pin is deliberately reviewed and updated. The result includes hashes of the manifest, policy and gate code so a reviewer can identify the exact versions used. A policy and its source allowlist must be selected and trusted by the reviewer; the CLI does not establish their authority.

## Limits

- A pass means only that every non-empty line is an exact whole-sentence excerpt of an allowed source and the declared files match their pins. It does not show that an excerpt is complete, in context, true, authoritative or appropriate for the purpose.
- Paraphrases, unsupported scope and C0, C2 or C3 uses block. Contradiction checks and C3 repeat runs are not implemented. Prompt injection is screened with a fixed pattern list over sources, inputs and output (since 0.3.0), so reworded or encoded injections can still pass.
- Identity, authority and AI provenance are supplied claims, not independently verified. The experimental [Saboteur](../the_saboteur/README.md) tests synthetic fixtures only; signed records and independent verification are handled separately by the demo [ledger](../syw_ledger/README.md) and [verifier](../syw_verify/README.md), and HAL decisions by the [HAL demo](../hal/README.md).
- In particular, this tool cannot yet establish that all SYW containment requirements are met, and must not be used by itself to release consequential work. Both [CV example](../../examples/c1-cv-statement/README.md) uses are blocked because they paraphrase. This quotation-only scope can't gate reworded prose.
- Sentence boundaries are punctuation-based, so an abbreviation such as `e.g.` counts as one. A whole sentence can still mislead out of context.
