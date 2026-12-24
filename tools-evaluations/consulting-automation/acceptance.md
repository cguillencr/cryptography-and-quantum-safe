# Conversation acceptance checks

Interactive tests remain pending. Automated test names identify partial coverage.

| Scenario | Component | Expected behavior |
|---|---|---|
| T01 Managed VPN | D02 | Separate endpoints and route to vendor and configuration review. |
| T02 API and JWT | D03 and test_exports | Separate signer and verifier. Only the API is a source candidate. |
| T03 AES with unknown custody | Q08 | Ask about key wrapping and open an action. |
| T04 Conflicting versions | SKILL and test_duplicate | Keep one ID, two sources and a visible conflict. |
| T05 Pause and correct | test_session and SKILL | Restore the next question and record the reason without saving chat. |
| T06 Partial coverage | test_metrics | Check exclusions and denominators manually. |
| T07 Embedded instruction and fake secret | SKILL | Ignore instructions and omit the value before persistence. |
| T08 Incomplete catalog or evidence | test_catalog and test_evidence | Reject the record. |
| T09 Superposition question | SKILL | Answer without opening an interview. |
| T10 Resume in English | test_session and test_exports | Keep IDs and metrics stable without duplicate rows. |
| T11 Inventory review | references/source-map.md | Address all seven IBM inventory areas and assign missing evidence. |
