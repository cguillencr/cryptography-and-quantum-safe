# Tool evaluations

For a shared test target, start with the [Crypto Lab](../labs/README.md) and its [Ground Truth](../labs/ground-truth/README.md).
Choose a business need first. Each technology area groups implementations by provider. Add future providers alongside the ibm directory.

## Quantum Safe

| Goal | Offering | Delivery and use |
|---|---|---|
| Inventory source code | [IBM Quantum Safe Explorer](quantum_safe/ibm/explorer/README.md) | [VS Code discovery](quantum_safe/ibm/explorer/discovery.md), [Bob evaluation](quantum_safe/ibm/explorer/bob.md) and [CBOM review](quantum_safe/ibm/explorer/results.md). |
| Start migration planning | [IBM Quantum Safe Cryptography Manager (QSCM)](quantum_safe/ibm/qscm/README.md) | Enterprise inventory, operational context, exposure and migration tracking. Confirm deployment and connectors for the licensed release. |
| Bridge compatible endpoints | [IBM Quantum Safe Proxy](quantum_safe/ibm/proxy/README.md) | Interoperability during phased migration. Validate each connection and trust boundary. |
| Plan a transition | [Quantum Safe Transformation Services and Academy](https://www.ibm.com/services/quantum-safe) | Consulting services and online training. |

## Open-source and complementary discovery tools

[CBOMkit and Sonar Cryptography](quantum_safe/open-source/cbomkit/README.md) — planned source, artifact and CBOM interoperability labs.

[Tools to explore](quantum_safe/tools-to-explore.md) — documented capabilities, validation priorities, and network discovery options. [Track research in issue #1](https://github.com/cguillencr/ibm-quantum-safe/issues/1).

## Quantum Computing

| Goal | Offering | Delivery and use |
|---|---|---|
| Develop circuits | [Qiskit SDK](https://quantum.cloud.ibm.com/docs/en/guides/install-qiskit) | Open-source Python package for local development. Building circuits does not require a quantum processing unit (QPU). |
| Run on quantum hardware | [IBM Quantum Platform](https://quantum.cloud.ibm.com/) and [Qiskit Runtime](https://quantum.cloud.ibm.com/docs/en/guides/plans-overview) | Web platform and managed service. Explore Open where available, Pay-As-You-Go for metered usage and Flex or Premium for contracted access. |
| Evaluate dedicated infrastructure | [IBM Quantum](https://www.ibm.com/quantum) System Two | Modular physical system. Discuss capacity, location, operations and commercial terms with IBM. |

[SDK exercise](quantum_computing/ibm/qiskit-sdk.md) · [Runtime experiment](quantum_computing/ibm/runtime.md) · [Platform selection](quantum_computing/ibm/platform.md) · [System Two design review](quantum_computing/ibm/system-two.md)

## Consulting Automation

[Discovery workflow and reusable skills](consulting-automation/README.md)

## Suite naming

[IBM lists three software components](https://www.ibm.com/quantum/quantum-safe). QSCM builds on Guardium Cryptography Manager (GCM). Earlier documentation may refer to Quantum Safe Remediator for Proxy. Explorer (QSE) covers application source. Treat earlier product names as search aids and check version-specific differences before planning upgrades. See the [suite announcement](https://www.ibm.com/new/announcements/what-s-new-ibm-quantum-safe-enables-confident-post-quantum-cryptography-migration).

For quantum algorithms, start with Qiskit and establish a classical benchmark. For PQC, begin with the [inventory](../learning/consulting/assessment.md). PQC adoption does not require a QPU.

Development identifies the exact source revision. Operations documents TLS termination, VPNs and key stores. Procurement requests supported versions, interoperability details and dates from vendors. Reconcile these sources before recommending an investment. Confirm each entitlement separately.
