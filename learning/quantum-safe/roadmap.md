# Eight weeks to a PQC consulting assessment

Budget four hours each week. Spend one hour reading, two practicing and one explaining your findings to another person.

| Week | Study and practice | Completion criterion |
|---|---|---|
| 1 | [Quantum Safe Academy](https://www.ibm.com/services/quantum-safe) Orientation and Foundation. Review the [suite](../../tools-evaluations/README.md). | Explain the three components and lead a mock kickoff. |
| 2 | [NIST standards](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved). Draw a TLS connection carrying a signed JWT. | Distinguish authentication, encryption, ML-KEM (203) for key establishment and ML-DSA (204) and SLH-DSA (205) for signatures. |
| 3 | Use the [IBM checklist](../../.bob/skills/quantum-safe-discovery/references/source-map.md) and [Bob interview](../../tools-evaluations/consulting-automation/README.md#five-minute-demo). | Reconcile three assets, evidence gaps, owners and exclusions. |
| 4 | [QSCM lab A](../../tools-evaluations/quantum_safe/ibm/qscm/README.md). Compare the phase 1 worksheet with the [library assessment](../consulting/assessment.md). | Explain discrepancies between installed dependencies, source calls and operational evidence. |
| 5 | [QSCM lab B](../../tools-evaluations/quantum_safe/ibm/qscm/README.md). Plan platform, entitlements, roles and one connector. | Demonstrate a repeatable refresh in a sandbox or submit a readiness checklist with all untested items marked pending. |
| 6 | Prioritize QSCM findings and run the [Explorer lab](../../tools-evaluations/quantum_safe/ibm/explorer/README.md) for one application. | Link each observation to a deployed revision or flag the gap. Without a license review the Python fixture manually. |
| 7 | Run the [Proxy exercise](../../tools-evaluations/quantum_safe/ibm/proxy/README.md) and compare temporary mediation with a native upgrade. | Present per-leg protection, identity constraints, acceptance thresholds and rollback ownership. |
| 8 | Review the [migration decision record](../../tools-evaluations/quantum_safe/ibm/qscm/README.md#decision-record) with a mock risk committee in 15 minutes. | Submit scope, gaps, phase costs, owners, residual risks and the requested pilot decision. |

Suggested time allocation across activities: 35% QSCM, 25% cryptography and PQC, 20% discovery interviews, 10% Explorer and 10% Proxy. This is a training recommendation. Optional background: [Basics of quantum information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information). Compare a 75/25 bit with a qubit having amplitudes √3/2 and 1/2 and explain why one measurement basis cannot distinguish them.

## Defend the business case

Explain the implications of Shor’s algorithm for RSA and ECC given a sufficiently capable quantum computer. Separate future decryption of traffic collected today from future signature forgery. Evaluate AES and hashes separately according to parameters and use.

Suppose an archive requires 10 years of confidentiality and migration takes 3 years. With a hypothetical threat horizon of 8 years, 10 + 3 exceeds 8. Investigate how the archive key is protected. Repeat with 15 years and document how the decision changes. These horizons are planning assumptions.

Estimate discovery, manual validation, implementation, testing and operations separately. Multiply hours per role by rates and add licenses and infrastructure. Provide ranges, name vendor dependencies and propose a limited pilot with clear exit criteria.
