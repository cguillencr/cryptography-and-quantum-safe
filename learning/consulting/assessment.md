# Assessing assets and cryptographic libraries

Start with the [IBM Redbooks inventory overview](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf#page=36) and [questionnaire, Table 2-3](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf#page=37). Use the [skill checklist](../../.bob/skills/quantum-safe-discovery/references/source-map.md) to record coverage of keys, certificates, algorithms, secure storage, access, audit and specialized hardware.

See the [engagement methodology](../../consulting/README.md), [CBOM fundamentals](../../basis/cbom.md), and [tool research catalog](../../tools-evaluations/quantum_safe/tools-to-explore.md).

Use authorized, redacted evidence and stable aliases per environment. Record the source, observation date, owner and outstanding questions for each conclusion.

1. Trace the flow from consumer through storage, backup and recovery. Reconcile declared inventory, repositories and deployments. Separate both legs of a load-balanced connection. Include internal VPNs, devices, managed services and recovery environments.
2. Compare requested, resolved and shipped dependencies for each build. In Python check the manifest, lockfile and deployed package metadata. For Node.js compare package.json with package-lock.json. For JVM workloads compare the build manifest, dependency tree and packaged artifact. Include transitive dependencies, native providers and operating system libraries.
3. Link each library to an operation using source references and approved configuration. An SBOM lists components. A CBOM describes cryptographic assets and relationships. A package can be present without being called. Record execution evidence and runtime provider separately.
4. Separate certificate signing, session key exchange and content encryption. Identify JWT issuer and verifier independently. For AES backups, document how the key manager protects the data key. Preserve conflicting sources and request evidence of the deployed build.
5. Assign each gap an owner. Confirm version, configuration, interoperability and rollout dates for vendor claims. Review coverage and exclusions when a scanner returns no findings.

## Worked example

| Synthetic evidence | Supported conclusion | Next step |
|---|---|---|
| [signature.py](../../tools-evaluations/quantum_safe/ibm/explorer/python/signature.py) calls verify with PKCS1v15 and SHA256 on an RSA public key | The source requests RSA signature verification with SHA-256. | Confirm deployed cryptography version, backend, key size and active revision. Review the source with Explorer. |
| Issuer documentation declares RSA | External signing is reported. | Ask the vendor about supported options and verifier coexistence. |
| Diagram includes an internal VPN | Endpoints and algorithms remain open. | Request a redacted profile and owner from operations. |
| Inventory lists AES-256 | Key protection is unknown. | Ask the custody team for wrapping and recovery dependencies. |

The ephemeral key in the unit test is test evidence only. Close each finding with reviewed evidence, owner and date. Record excluded assets, missing sources and unanswered dependencies. Interview coverage cannot establish security.
