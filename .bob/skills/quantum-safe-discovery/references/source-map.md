# Cryptographic inventory checklist

Source reviewed December 15, 2026. IBM Redbooks, [Transitioning to Quantum-Safe Cryptography on IBM Z](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf#page=36), December 22, 2025 review draft, chapter 2, printed pages 22–24. Look for "What is crypto inventory" and [Table 2-3, Cryptographic inventory questionnaire](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf#page=37) if pagination changes.

## Baseline for every assessment

IBM describes seven inventory areas. The evidence examples and question mappings below are this project's adaptation. Treat the last two governance topics as cross-cutting checks. Never collect key material.

| IBM inventory area | Evidence to ask for | Interview mapping |
|---|---|---|
| Keys | Purpose, algorithm, size, creation, expiry, rotation and revocation records | D06, Q02, Q03, Q08 |
| Certificates | Issuer, use, expiry, public key association and revocation process | D03, D06, D07, Q03, Q08 |
| Algorithms | Operation, mode, parameters, provider and deployed version | D01, Q02–Q05 |
| Protected storage | Key store, wrapping hierarchy, recovery and custody | D05, D06, Q08 |
| Specialized hardware | HSM, TPM or enclave model, firmware and update owner | D04, D08, Q05 |
| Access governance | Roles permitted to use keys or administer certificates | D03, D06, Q07 |
| Compliance and audit | Applicable standards, audit evidence and review ownership | D07, Q07 |

For each row, link evidence to an asset and operation or document the gap in actions. Record justified exclusions in assessment.exclusions. Check hardware, firmware, operating systems, virtualization, applications, integrated solutions and data across the service boundary.

## Questionnaire adaptation

Q01 covers identity, Q02 symmetric operations, Q03 public-key operations, Q04 hashes, Q05 providers, Q06 interoperability, Q07 policy and resilience, Q08 key management. Each output_field maps to uses[].answers[] by question_id. See [questions.json](questions.json).

D01–D08 extend IBM Z guidance to hybrid environments and populate assessment.domains and assets. VPNs, identity providers, cloud services and delivery pipelines are project examples. Routing and metrics are project decisions. The checklist is a starting point and carries no IBM endorsement.
