# Post-quantum cryptography

Start with a service that must keep records confidential for ten years. An adversary could store encrypted traffic today for possible future decryption. Compare the confidentiality period and migration lead time with several hypothetical threat horizons.

- **Threat models.** Study the implications of Shor's algorithm for factoring and discrete logarithms. Study Grover's algorithm as a conceptual speedup for unstructured search. Evaluate symmetric primitives separately.
- **Standards.** Use [NIST FIPS 203, 204 and 205](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved) to distinguish ML-KEM for key establishment from ML-DSA and SLH-DSA for signatures.
- **Hybrid designs.** Check how the protocol combines traditional and post-quantum mechanisms, which endpoints support it and how unsupported combinations fail.
- **Crypto agility.** Identify who can replace an algorithm, how compatibility will be tested and how to roll back a change safely.

Practice with the [consulting assessment](../consulting/assessment.md) and the [eight-week roadmap](roadmap.md).
