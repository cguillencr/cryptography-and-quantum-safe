# CBOMkit — cryptographic discovery lab plan

Status: **planned; not executed**. [Research backlog (issue #1)](https://github.com/cguillencr/ibm-quantum-safe/issues/1) · [CBOM fundamentals](../../../../basis/cbom.md) · [Tool catalog](../../tools-to-explore.md)

CBOMkit originated at IBM and is now maintained through the Post-Quantum Cryptography Alliance (PQCA). The open-source ecosystem overlaps with QSE in static cryptographic discovery but is not a validated replacement for QSE or QSCM.

| Component | Responsibility |
|---|---|
| [Sonar Cryptography (Hyperion)](https://github.com/cbomkit/sonar-cryptography) | SonarQube plugin and crypto-detection engine; analyzes supported language ASTs and libraries; generates CycloneDX CBOM |
| [CBOMkit](https://github.com/cbomkit/cbomkit) | Stable 2.x web/API workflow; 3.x unified CLI is documented as beta |
| [Theia](https://github.com/cbomkit/cbomkit-theia) | Filesystem and container artifact discovery; development moving toward unified CLI |
| [CBOMkit Action](https://github.com/cbomkit/cbomkit-action) | CI/CD generation and reporting |

SonarQube is a wider software quality and security analysis platform. Its language support is not the crypto plugin's coverage. The current CBOMkit README lists Java, Python and C# for the code scan and custom builds for Go and C/C++; verify the exact build, rule/library support and release. No JavaScript/TypeScript crypto coverage is documented there. Evaluate an independent custom rule approach rather than assuming the gap is closed.

## Planned labs

| Lab | Procedure | Expected evidence |
|---|---|---|
| 01 — Install and generate | Select a pinned stable release, record dependencies and package integrity; optionally evaluate beta CLI separately. Scan the existing synthetic [Python fixture](../../ibm/explorer/python/signature.py). | Valid CBOM; known RSA verification and SHA-256 context where rules support it; coverage report. |
| 02 — Compare QSE and CBOMkit | Run on identical revisions of synthetic Python and Java samples with known positive/negative cases and library variations. | Coverage matrix, matches/misses, false positives, inferred attributes and timing; no universal superiority claim. |
| 03 — Files and images | Use synthetic certificate metadata, test-only keys and a local container image with known artifacts; do not publish private material. | CBOM of recognized file/artifact assets, evidence origin and limits; distinguish installed vs used. |
| 04 — Node.js gap | Explore custom Semgrep rules for Node crypto API calls; include dynamic values, aliases and library wrappers as test cases. | Labeled findings, unresolved values, known unsupported paths; a schema-valid CBOM adapter only if mapping is defensible. |
| 05 — QSCM import | Validate output schema; use a permitted sandbox, documented import profiles and required metadata. Re-import unchanged evidence and compare expected vs accepted objects. | Versioned import results, association, duplicates, rejected fields and decision on adapter. |
| 06 — CI/CD | Assess a pinned CBOMkit Action or CLI in the synthetic lab and compare CBOMs between commits. | Reproducible artifacts and policy evaluation, documented review process. |

## Evaluation template

Record version/commit, environment, exact fixture revision, expected inventory, scanned/skipped files or artifacts, detected and inferred items, precision/recall on labeled cases where possible, runtime, output schema version, licensing, known blind spots, and QSCM interoperability status. Compare unique asset identities and evidence rather than raw counts alone. Include safe synthetic reports only.

References: [PQCA architecture](https://pqca.org/blog/2026/pqca-cbomkit-architecture/), [CycloneDX CBOM](https://cyclonedx.org/capabilities/cbom/), [QSCM import requirements (GCM 2.0.x)](https://www.ibm.com/docs/en/guardium-cm/2.0.x?topic=objects-import-profiles).
