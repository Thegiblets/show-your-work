# Testing and verification

> **4. How do we know it works?** "This is how I checked it." Every claim in the README should point to a row here. A test that was skipped is not a pass. For AI use, this is SYW Stages 2 (Test) and 4 (Verify).

## How to run the checks

```text
<one command that runs everything, and what "all passed" looks like>
```

## Claims and evidence

| Claim | How it's checked | Evidence | Last result |
|---|---|---|---|
| <...> | <test, inspection, measurement> | <file, report or log> | <pass / fail, date> |
| What's live is what was checked (if published or deployed) | Live output hash equals the checked build | <fetch and compare> | <pass / fail, date> |

## Controls

<What stops a bad result reaching a consequence: validation, limits, safety interlocks, gates.>

| Control | What it stops | Tested by |
|---|---|---|
| <...> | <...> | <...> |
| Only the gated path can publish or deploy | A second route putting unchecked work live | <check that no other pipeline, builder or setting can publish> |

## Fault testing

<Faults deliberately introduced to prove the controls hold, and what happened.>

| Fault | Caught? | Date |
|---|---|---|
| <...> | <yes / no> | <YYYY-MM-DD> |

## Known limits

- <what isn't tested, and why>
