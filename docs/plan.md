# Eight weeks to a PQC consulting assessment

Budget four hours each week. Spend one hour reading, two practicing and one explaining your findings to another person.

| Week | Study and practice | Completion criterion |
|---|---|---|
| 1 | [Basics of quantum information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information). Compare a 75/25 bit with qubit amplitudes √3/2 and 1/2. | Explain why matching frequencies in one measurement basis do not establish equivalent states. |
| 2 | [Quantum Safe Academy, Orientation](https://www.ibm.com/services/quantum-safe). Draw a certificate-authenticated channel carrying a signed JWT. | Distinguish server authentication, key agreement, content encryption and token signing. |
| 3 | Academy Foundation and [NIST standards](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved). | Explain ML-KEM (203) for shared secret establishment and ML-DSA (204) and SLH-DSA (205) for signatures. Explain why a KEM cannot sign certificates. |
| 4 | Read the [IBM inventory categories and questionnaire](../.bob/skills/quantum-safe-discovery/references/source-map.md). Run the Bob demo and draw trust boundaries. | Identify an internal link, a third party and a key custody dependency with an unconfirmed owner. |
| 5 | Follow the [assessment guide](assessment.md). Reconcile declared dependencies, resolved versions and source calls. | Produce one evidence record and one unresolved hypothesis per asset. |
| 6 | Run the [Explorer lab](explorer.md). Without access, review the same Python file manually. | Compare expected operations with actual findings or mark automated analysis pending. |
| 7 | Design an artifact signing pilot. Identify signers, verifiers and coexisting versions. | Deliver a compatibility matrix, signature sizes, p95 latency, invalid-signature rejection and a lab-tested rollback procedure. |
| 8 | Present to a mock risk committee in 15 minutes. | Submit one page covering scope, gaps, phase costs, owners, residual risks and the requested decision. |

## Defend the business case

Explain the implications of Shor’s algorithm for RSA and ECC given a sufficiently capable quantum computer. Separate future decryption of traffic collected today from future signature forgery. Evaluate AES and hashes separately according to parameters and use.

Suppose an archive requires 10 years of confidentiality and migration takes 3 years. With a hypothetical threat horizon of 8 years, 10 + 3 exceeds 8. Investigate how the archive key is protected. Repeat with 15 years and document how the decision changes. These horizons are planning assumptions.

Estimate discovery, manual validation, implementation, testing and operations separately. Multiply hours per role by rates and add licenses and infrastructure. Provide ranges, name vendor dependencies and propose a limited pilot with clear exit criteria.
