# SYW Permit to Work

Fill this in before any C1+ consequence goes ahead. It follows [section 9 of the spec](../SHOW_YOUR_WORKING.md#9-permit-to-work). **Any box left unticked means no seal and no consequence.** Leave the C2+/C3 rows blank for lower classes.

| | |
|---|---|
| Use ID | |
| Date (UTC) | |
| Operator | |
| Authoriser | |
| Class proposed / agreed | C__ / C__   (reason if lowered: ______________) |

## Checklist

| # | Check | Class | ✔ | Evidence / reference |
|---|---|---|---|---|
| 1 | Purpose and consequence class declared by operator | C1+ | ☐ | |
| 2 | Inputs and sources hash-pinned | C1+ | ☐ | |
| 3 | AI provider, model and version recorded | C1+ | ☐ | |
| 3a | Instructions given to the AI recorded (system prompt, tool or agent configuration) | C1+ | ☐ | |
| 3b | No personal data in the chained record | C1+ | ☐ | |
| 4 | Gate passed; gate version recorded | C1+ | ☐ | gate scp_id: |
| 5 | Contradiction check passed | C2+ | ☐ | |
| 6 | Same query run twice and diffed; no divergence | C3 | ☐ | repeat hash: |
| 7 | Saboteur coverage current (C1 standing · C2 ≤30 days · C3 immediately before) | C1+ | ☐ | run ref / date: |
| 8 | Use record written, signed and chained | C1+ | ☐ | ledger row: |
| 9 | Verified on a fresh clone | C1+ | ☐ | |
| 10 | Independent verification recorded (C3: by a second identity) | C2+ | ☐ | verifier / key: |
| 11 | Separation field set honestly | C1+ | ☐ | ☐ verified  ☐ none |
| 11a | Authoriser had the competence, time and information to check (C2+: what was checked) | C1+ | ☐ | |
| 11b | Mandate in force and within its limits (agents and automation only) | C1+ | ☐ | mandate ref: |
| 12 | Two-person rule met. **One operator means C3 is refused.** | C3 | ☐ | second person: |
| 13 | Known limits relevant to this work stated | C1+ | ☐ | |

## Decision

☐ Approved  ☐ Rejected  ☐ Returned

Reason (required if rejected or returned):

Authoriser signature / did:key: ____________________  HAL seal ref: ____________
