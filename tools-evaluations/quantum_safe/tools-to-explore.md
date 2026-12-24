# Cryptographic discovery — tools to explore

Vendor-neutral research catalog. Capability descriptions are documented starting points, not hands-on verification. Track progress in [issue #1](https://github.com/cguillencr/ibm-quantum-safe/issues/1). Only scan authorized lab assets; keep real findings in an approved private workspace.

| Priority | Tool | Scope and output | QSCM integration to validate | Status |
|---|---|---|---|---|
| P0 | [QSE](ibm/explorer/README.md) | Source APIs, CBOM and findings reports | Documented import profiles; test exact release | Existing lab |
| P0 | [QSCM / GCM](ibm/qscm/README.md) | Enterprise inventory; native network and Kubernetes discovery | Native; verify installed connectors | Existing lab |
| P0 | [CBOMkit](open-source/cbomkit/README.md) | Source, directory and image scans; CycloneDX JSON (unified CLI beta) | CBOM profile compatibility untested | To evaluate |
| P0 | [Sonar Cryptography](https://github.com/cbomkit/sonar-cryptography) | Crypto-specific static analysis within SonarQube | Compare CBOM metadata/schema with QSE | To evaluate |
| P0 | [CBOMkit Theia](https://github.com/cbomkit/cbomkit-theia) | Files and container cryptographic artifacts | CBOM profile compatibility untested | To evaluate |
| P0 | [Semgrep](https://docs.semgrep.dev/writing-rules/overview) | Custom Node.js/TypeScript crypto patterns; findings are not native CBOM | Evidence mapping/adapter | To evaluate |
| P1 | [SSLyze](https://github.com/nabla-c0d3/sslyze) | Active TLS, certificates, suites, key exchange; Python API/JSON | Native import not established; investigate adapter | To evaluate |
| P1 | [testssl.sh](https://github.com/testssl/testssl.sh) | Active TLS/STARTTLS, protocol and cipher support; CSV/JSON | Native import not established; investigate adapter | To evaluate |
| P1 | [Nmap](https://nmap.org/nsedoc/scripts/ssl-enum-ciphers.html) | Network/service discovery and TLS enumeration | Native import not established; investigate adapter | To evaluate |
| P1 | [ssh-audit](https://github.com/jtesta/ssh-audit) | SSH key exchange, host keys, ciphers/MACs; JSON | Native import not established; investigate adapter | To evaluate |
| P1 | [Zeek](https://docs.zeek.org/en/current/) | Passive network observation; TLS metadata, certificates where visible | Native import not established; investigate adapter | To evaluate |
| P1 | [Nessus](https://www.tenable.com/products/nessus) and [Qualys](https://www.qualys.com/) | Existing enterprise infrastructure vulnerability reports | GCM 2.0.x documents Nessus XML and Qualys JSON import; verify report profiles | To evaluate |
| P1 | [Wireshark](https://www.wireshark.org/) | Manual packet/protocol evidence; not complete inventory | Manual reconciliation or controlled mapping | To evaluate |
| P2 | [CBOMkit Action](https://github.com/cbomkit/cbomkit-action) | CI/CD CBOM generation | Validate version, schema and import | To evaluate |
| P2 | PKI/KMS/HSM APIs and SBOM tools | Certificate/key metadata, custody, shipped dependencies | Supported connector or verified adapter; no secret contents | To evaluate |
| P2 | Vendor interviews and manual assessment | SaaS, proprietary firmware, unsupported languages and systems | Record evidence and unknowns; not automatically a CBOM | To evaluate |

## Network and deployment considerations

Prefer existing approved reports and QSCM's native discovery before running duplicate scans. Active scans show what a reachable service offers, not all client behavior. Passive observation samples what actually traverses the sensor; encrypted handshakes, sampling and network placement limit visibility. Test both legs of a load-balanced service. Independently record certificate signature/public key, key establishment, TLS version and traffic protection; one TLS 1.3 cipher name does not establish quantum readiness. Check explicit QUIC/HTTP/3 and hybrid PQC support per tool version.

Use [the consulting methodology](../../consulting/README.md) to plan coverage, authorization, evidence quality and decision gates. [IBM discovery profile documentation](https://www.ibm.com/docs/en/guardium-cm/2.0.x?topic=objects-creating-discovery-profile) and [import formats](https://www.ibm.com/docs/en/guardium-cm/2.0.x?topic=discovering-it-assets-associated-cryptographic-objects) establish documented options, not tested compatibility.
