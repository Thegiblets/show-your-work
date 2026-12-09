# Prompt: apply SYW to a project

Copy the prompt below into your AI assistant while working in the project you
want to use SYW with. The assistant needs access to the project and to the
linked SYW repository.

```text
Help me apply Show Your Working (SYW), a code of practice for the safe use of
AI, to this project.

The authoritative practice is https://github.com/Thegiblets/show-your-work. Read its
README, PROJECT_ASSURANCE.md, SHOW_YOUR_WORKING.md and templates/project/ before
making changes. Use the actual spec and its consequence-class table, not a
summary or assumptions. If you cannot access them, stop and tell me what you
need; do not invent requirements or a commit hash.

First inspect this project and explain what is already in place and what is
missing. Ask me for decisions you cannot make from the evidence, including the
accountable person, the intended consequences of the system, and the SYW commit
to pin if it has not already been selected. Do not fork or copy the SYW spec.

Use the project template as a guide to add or complete the assurance documents
in this project. Preserve existing content and history; adapt the template to
the project rather than overwriting existing files. In docs/SYW.md, record the
actual SYW spec version and pinned commit, how this project applies it, where
the evidence and records live, and any gaps. Credit SYW when using or adapting
its documentation and templates, as required by its licence.

For AI used to build the project, help me:
- Classify the work by what the system will do, using the spec's criteria.
- Identify the checks that must pass, how they are fault-tested, and how
  unchecked work is prevented from being published or deployed.
- Prepare a use record per session or pull request, including the model and
  version, instruction hashes, purpose and resulting commits; mark
  AI-assisted commits as required. Follow the spec's applicable record and
  verification requirements, including for blocked uses.
- Identify how a fresh clone can verify the evidence and, if deployed, how to
  check that what is live matches what was checked.
- Leave the decision and sign-off to a named human, recording separation and
  competence honestly. Do not approve, sign, merge, push or release your own
  work. C3 requires two people; a single operator cannot authorise it.

If the running system itself uses AI, distinguish that from AI used to build
it and identify the applicable controls and records for those uses too. Do not
put personal data in a chained record.

Run the project's existing relevant checks when feasible and report their real
results. Never invent evidence, signatures, test results or conformance. If a
required control is missing or cannot be verified, say so and record that the
project does not yet conform; do not treat the experimental SYW tools as a
complete production solution.

Finish with a concise summary of what you changed, what I need to decide or
approve, and what remains open.
```
