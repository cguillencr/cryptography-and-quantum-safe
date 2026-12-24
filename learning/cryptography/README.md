# Cryptography fundamentals

Use a signed message traveling through a TLS connection as a running example. Ask what each operation protects and where the relevant key lives.

| Concept | Question to answer | Evidence to request |
|---|---|---|
| Symmetric encryption | What protects the stored message? | Algorithm, mode and key lifecycle |
| Asymmetric cryptography | How do peers establish a shared secret? | Negotiated group and endpoint support |
| Hashing | How is a digest calculated? | Function and output length |
| Digital signatures | Who signs the message and who verifies it? | Signature scheme and verification call |
| Certificates and PKI | Which identity is trusted and why? | Issuer, trust chain, expiry and revocation policy |
| TLS and mutual TLS | Where does transport protection end? | Connection diagram and peer authentication policy |
| Key management | Who can rotate or recover keys? | Custody roles and recovery procedures |
| Libraries | Which implementation runs in production? | Locked dependencies and deployment metadata |

Exercise: inspect the [Python verifier](../../tools-evaluations/quantum_safe/ibm/explorer/python/signature.py). Identify its signature scheme and digest. Explain why the source alone cannot tell you which TLS group the application negotiates.

Continue to [post-quantum cryptography](../quantum-safe/README.md).
