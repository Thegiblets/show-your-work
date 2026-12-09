# Project Assurance Framework

**Trust the evidence, not the author.**

A project should never ask anyone to trust the person who built it. It should hold enough evidence for someone else to see what was built, why, how it changed, how it was checked and who is accountable for it.

This framework applies to every project: robots, applications, tools and experiments. [Show Your Working](SHOW_YOUR_WORKING.md) (SYW) is one part of it, covering how AI was used. A project that uses no AI still answers all five questions.

## The five questions

| # | Question | Answered by | In one line |
|---|---|---|---|
| 1 | **What is it?** | `README.md` | "This is what I built." |
| 2 | **Why does it exist?** | `docs/reasoning.md` | "This is why I built it." |
| 3 | **How did it get here?** | `CHANGELOG.md`, with `docs/roadmap.md` for where it's going | "This is how it got here." |
| 4 | **How do we know it works?** | `docs/testing.md` | "This is how I checked it." |
| 5 | **How can anyone check it?** | `docs/SYW.md` | "This is how I remain accountable for it." |

1. **What is it?** Purpose, scope, intended outcome and limits.
2. **Why does it exist?** The problem, the assumptions, the alternatives considered and the design decisions.
3. **How did it get here?** Successes, failures, revisions and lessons, recorded forward-only. The roadmap says where it's heading next.
4. **How do we know it works?** Tests run, controls applied, evidence for each claim, and known limits.
5. **How can anyone check it?** How AI was used, what checked it, where the records are, who authorised it, and how someone else can verify all of that without trusting the author.

## Repository layout

```text
project/
├─ README.md            # 1. What is it?
├─ CHANGELOG.md         # 3. How did it get here?
├─ docs/
│  ├─ reasoning.md      # 2. Why does it exist?
│  ├─ roadmap.md        # 3. Where is it going?
│  ├─ testing.md        # 4. How do we know it works?
│  └─ SYW.md            # 5. How can anyone check it?
├─ src/
└─ tests/
```

`CHANGELOG.md` stays in the root, where people and tools expect it.

## How SYW fits

- The SYW code of practice lives in one place, this repository. Projects **refer to** it; they don't copy it.
- Each project's `docs/SYW.md` states which SYW version it follows, **pinned to a commit**, so a later change to SYW can't silently change what the project claimed.
- `docs/SYW.md` is short. It says how this project applies SYW and points to `docs/testing.md` for test evidence (SYW Stages 2 and 4), rather than repeating it.
- If a project falls short of SYW, its `docs/SYW.md` says so and why. An honest "does not yet conform" is better than an unstated gap (P8).

## Starting a project

Copy [templates/project/](templates/project/README.md) into the new repository and fill in every `<placeholder>`. Delete the guidance notes (lines starting `>`) once each section is filled in.

This framework is a template, not a standard. Using it doesn't certify anything; it makes the evidence easy to find.
