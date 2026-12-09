# HAL: demonstration seals

This experimental CLI creates an Ed25519-signed **demonstration return or refusal** bound to the current Keystone and Saboteur evidence. It is not a real human seal and cannot approve or authorise an action. It is a small slice of the [HAL MVP requirements](../HAL_MVP_REQUIREMENTS.md), not an implementation of the historical HAL v1/v2 seal format.

The dogfood decision is **return**: the Saboteur report against Keystone 0.3.0 still has skipped checks (contradiction, gate unavailable). The two CV worked-example uses have their own return seals in [examples/c1-cv-statement](../../examples/c1-cv-statement/). The [example seal](examples/syw-return-seal.json) uses a newly generated, ephemeral demonstration key. Its [public key](examples/syw-demo-public-key.txt) is supplied for reproducible signature checks; it is not evidence of a human identity. The private key was not saved.

## Requirements and tests

Python and the `cryptography` package listed in [requirements.txt](requirements.txt) are required. If it is not installed in your chosen Python environment, install it with:

```powershell
python -m pip install -r tools\hal\requirements.txt
```

From the SYW root:

```powershell
python -m unittest discover -s tools\hal -p test_hal.py -v
```

## Create a demonstration seal

From the SYW root:

```powershell
python tools\hal\hal.py demo-seal `
  --gate-result tools\keystone_gate\examples\syw-result.json `
  --saboteur-report tools\the_saboteur\examples\keystone-report.json `
  --output-file tools\keystone_gate\examples\syw-excerpts.txt `
  --policy tools\keystone_gate\examples\syw-policy.json `
  --gate-code tools\keystone_gate\keystone.py `
  --manifest tools\keystone_gate\examples\syw-manifest.json `
  --decision return --action "Release the SYW example" `
  --rationale "Return for correction: Saboteur reports skipped checks (contradiction, gate unavailable)."
```

The command prints the signed JSON to stdout; save it if required. Each invocation generates a new demonstration key. Only `return` and `refuse` are accepted. There is deliberately no approval command.

## Verify the saved example

The verifier requires a public key supplied separately from the seal. For this demonstration, the public-key file was captured from the same demo run; it is **not an independent trust anchor**.

```powershell
$key = (Get-Content -Raw tools\hal\examples\syw-demo-public-key.txt).Trim()
python tools\hal\hal.py verify `
  --seal tools\hal\examples\syw-return-seal.json --trusted-key-hex $key `
  --gate-result tools\keystone_gate\examples\syw-result.json `
  --saboteur-report tools\the_saboteur\examples\keystone-report.json `
  --output-file tools\keystone_gate\examples\syw-excerpts.txt `
  --policy tools\keystone_gate\examples\syw-policy.json `
  --gate-code tools\keystone_gate\keystone.py `
  --manifest tools\keystone_gate\examples\syw-manifest.json
```

Verification checks the signature and the exact evidence and pinned source/input bytes. It fails if the evidence or supplied key has changed. A valid signature means the demonstrated key signed those bytes; it does not establish who held the key or that the evidence is truthful. Both commands return `1` for invalid evidence or a failed verification; argument errors return `2`.

## Limits

- The gate and test reports are unsigned. This tool checks their internal links and hashes, not their origin or truth. Saboteur's synthetic policy is not proof of coverage of the real policy.
- C0, C2 and C3 are unsupported. No λ ladder, actual human identity, role separation, real signing-key management, append-only ledger, independent record verifier or production authorisation is implemented.
- `separation: none` is recorded honestly. A successful demonstration verification is not a HAL approval, a completed SYW use record or permission to release work.
