# Show Your Working

> **5. How can anyone check it?** "This is how I remain accountable for it." Keep this short: say how this project applies SYW, and point to the evidence instead of repeating it.

## Framework

This project follows the Project Assurance Framework and applies the SYW code of practice:

| | |
|---|---|
| **SYW version** | <1.1.2> |
| **Pinned to** | <github.com/Thegiblets/show-your-work at commit `<hash>`> |
| **Accountable person** | <name> |
| **Last reviewed** | <YYYY-MM-DD> |

If SYW changes, this project keeps to the pinned version until this file is updated and the change is recorded in the [changelog](../CHANGELOG.md).

## AI use

<If no AI was used at all, write "No AI was used in this project." and delete both tables.>

### AI used to build it

Code, documents, tests or configuration produced with AI assistance. One record per session or pull request (SYW section 8, *AI used to build*).

| Session or PR | Purpose | Provider / model | Instructions (file and hash) | Class | Commits | Approved by | Record |
|---|---|---|---|---|---|---|---|
| <YYYY-MM-DD> | <...> | <...> | <`CLAUDE.md` sha256:...> | <C0–C3> | <hashes> | <name> | <ledger row> |

- **Checks that must pass before merge:** <command, e.g. `python tools/check.py`>
- **What stops the AI merging or pushing its own work:** <review rule, hook, branch protection>
- **Only gated path to publish or deploy:** <the one pipeline allowed, and how other routes are blocked>

### AI used in the running system

AI the system itself calls when it runs.

| What AI is used for | Provider / model | Class (C0–C3) | Gate | Records |
|---|---|---|---|---|
| <...> | <...> | <...> | <...> | <ledger, use records or folder> |

## Controls and testing

See [testing.md](testing.md) for the gates, fault tests and results.

## Records and verification

- **Records kept in:** <ledger path or location>
- **How to verify them:** <command, verifier and where the public key is published>
- **Personal data:** <none / how it's kept out of the chained record>

## Decisions

| Who authorises | Separation | Competence, time and information |
|---|---|---|
| <name> | <verified / none> | <stated where> |

## Conformance

<"This project conforms to SYW <version>." or "This project does not yet conform to SYW because: ...">

Conformance is self-declared. It is not certification.

## Known limits

- <...>
