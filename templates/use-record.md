# SYW Use Record (paper form)

For the machine-readable version, see [use-record.json](use-record.json). Field rules are in [section 10 of the spec](../SHOW_YOUR_WORKING.md#10-the-use-record). An empty required field fails (P4).

| Field | Req. | Value |
|---|---|---|
| use_id | yes | |
| recorded_at (ISO 8601 UTC) | yes | |
| operator | yes | |
| purpose | yes | |
| consequence_class (C0–C3) | yes | |
| ai_provider | yes | |
| ai_model (with version) | yes | |
| instruction_hashes (system prompt, tools, agent config) | yes | |
| input_hashes (sha256, one per input) | yes | |
| source_refs | yes | |
| output_hash (sha256 of raw output) | yes | |
| gate_version (scp_id) | yes | |
| gate_result (per rule + overall) | yes | |
| repeat_run_hash | C3 | |
| saboteur_run_ref | C2+ | |
| mandate_ref | agents | |
| personal_data (true / false) | yes | |
| decision (approved / rejected / returned) | yes | |
| decision_reason | if rejected/returned | |
| authoriser | yes | |
| authoriser_statement (competence, time, information; C2+: what was checked) | C1+ | |
| separation (verified / none) | yes | |
| hal_seal_ref | yes | |
| corrects (earlier use_id) | no | |
