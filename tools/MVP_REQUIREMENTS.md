# MVP requirements: shared requirements and index

**Status:** Draft for agreement, not a statement that these systems exist or are compliant.

Build three separate systems that can work together under [Show Your Working](../SHOW_YOUR_WORKING.md):

1. [Keystone](KEYSTONE_MVP_REQUIREMENTS.md) contains AI output using deterministic, declared rules.
2. [Saboteur](SABOTEUR_MVP_REQUIREMENTS.md) tests whether the containment detects deliberately introduced faults.
3. [HAL](HAL_MVP_REQUIREMENTS.md) records a named human's decision against the evidence.

These are requirements for new implementations, not a request to copy the existing projects. An implementation may use existing components, but must demonstrate the requirements rather than assume that a component already meets them.

No particular input file, document format, model, provider or use case is assumed. The operator supplies or connects the material and evidence appropriate to each use. The interfaces and supported input types must be documented; an unsupported input must not be treated as checked.

**MUST** and **MUST NOT** are MVP requirements. Open decisions require agreement before implementation.

## Shared requirements

### Must

- Identify each use and bind its purpose, operator, consequence class, inputs, output and applicable rules to that use.
- Identify material by a stable digest of its actual bytes, not just by a path or name. Record the digest algorithm.
- Keep evidence linked by use ID and by the versions or digests of the relevant output, rules and software. A decision about one version must not silently apply to another.
- Report a clear result and reason when required material, a check, a dependency or evidence is missing, invalid or unavailable. Block progression where the required evidence is absent.
- Provide results in a documented, machine-readable form as well as a form a human can review.
- Preserve the evidence needed to reproduce and inspect decisions without requiring disclosure of the underlying material in every report. Document what must be retained and how it can be accessed.
- Record blocks and refusals as well as passes and approvals. If a required record cannot be written, stop rather than claim success.
- Integrate with a signed, append-only record and a separate verifier for the stages that require them. Corrections must be new entries referencing the original; they must not rewrite published history.
- State known limits and failed or unperformed checks in the evidence.

### Must not

- Treat an AI model as the accountable person or the final deterministic check.
- Describe a gate pass, a signed record or a human seal as proof that an output is true, safe or legally compliant.
- Claim to trace AI reasoning; the record concerns how AI was used.
- Turn errors, missing checks, skipped tests or absent evidence into a pass.
- Put secrets or unrestricted input contents into reports by default.

## Shared open decisions

- Which initial use case and input types will demonstrate the MVP? How will claims and their sources be represented and checked?
- Where do canon, source storage, signed append-only records and the independent verifier come from? What interfaces and trust anchors will they use?
- How will sensitive inputs and retained evidence be protected, and what are the retention and access rules?

## Cross-system acceptance scenario

A supported use with traceable sources passes Keystone, has current applicable test evidence, is recorded and verified as required, and receives a human approval bound to the exact output. Each component's own acceptance scenarios are in its requirements document.
