# Cryptography Bill of Materials (CBOM)

[Back to fundamentals](README.md) · [CBOMkit lab plan](../tools-evaluations/quantum_safe/open-source/cbomkit/README.md) · [Consulting methodology](../consulting/README.md)

A CBOM is a machine-readable inventory of discovered cryptographic assets and their relationships. CycloneDX introduced cryptographic assets in version 1.6. CBOM describes findings, not the checklist of what to inspect, and is not an assertion of completeness or compliance.

| Concept | Role |
|---|---|
| Discovery checklist | Defines expected asset types and evidence sources |
| Discovery process | Collects observations from authorized sources |
| Scanner (QSE, CBOMkit, network tools) | Produces evidence of supported findings |
| CBOM | Represents cryptographic assets, properties and relationships |
| CycloneDX | Defines the interoperable data model |
| QSCM | Consolidates and evaluates cryptographic posture using supported discovery/import paths |

## What to record

Algorithms and operations (including mode, purpose and parameters), protocols and cipher suites, certificate metadata, and cryptographic material metadata (key type, size, identifier, use and custody). Relate assets to applications, software components and where the observations originated. Include tool version, source revision or endpoint, environment, observation time and evidence location. Never include private keys, passwords, tokens or secret values.

| Synthetic observation | Meaning | Question still open |
|---|---|---|
| RSA signature verification in Python code | Source requests a conventional public-key signature | Is this revision deployed? What is the issuer's transition plan? |
| AES-256-GCM encryption | Symmetric authenticated encryption | How are keys generated, wrapped and rotated? |
| TLS 1.3 with X25519 key establishment | Conventional public-key negotiation | What are the independent certificate signatures and supported hybrid groups? |
| RSA certificate at a gateway | Certificate public key is RSA | What does the backend connection negotiate? |
| Zero scanned files | A coverage failure or empty scope, not assurance | Which languages, paths and libraries were included? |

A CBOM may contain inferred, detected or enriched facts. Keep these distinct from runtime observations; do not guess missing configuration, key lengths or algorithms. An SBOM lists software components and dependencies; library presence does not prove an algorithm is invoked. Code presence does not prove the deployed version exercises that path.

## Interoperability and evidence

IBM Quantum Safe Explorer produces CBOM and other findings. CBOMkit is a separate open-source ecosystem whose code scanner uses the Sonar Cryptography engine. Other source, container, network, PKI or manual findings can be normalized only when there is sufficient evidence. Preserve raw reports securely, validate the applicable CycloneDX schema, and verify the target manager's required profile, metadata and asset associations.

IBM Guardium Cryptography Manager 2.0.x documents a JSON CBOM import profile and additional metadata requirements. The format alone does not establish compatibility. Test the exact producer/consumer versions and reconcile imported objects and rejected records before recommending it.

## Lifecycle

1. Define scope and expected assets.
2. Collect code, artifact, network, PKI and vendor evidence.
3. Generate and validate CBOM where supported.
4. Reconcile with deployments and owner-verified inventory; measure gaps.
5. Assess present-day weaknesses and quantum exposure separately.
6. Prioritize migration, test changes and refresh evidence.

## References

- [CycloneDX CBOM](https://cyclonedx.org/capabilities/cbom/)
- [Original IBM CBOM research](https://github.com/IBM/CBOM)
- [CBOMkit architecture (PQCA)](https://pqca.org/blog/2026/pqca-cbomkit-architecture/)
- [IBM Guardium Cryptography Manager supported discovery and imports](https://www.ibm.com/docs/en/guardium-cm/2.0.x?topic=discovering-it-assets-associated-cryptographic-objects)
- [IBM import profile requirements](https://www.ibm.com/docs/en/guardium-cm/2.0.x?topic=objects-import-profiles)
