# Basis — Cryptography and Quantum Fundamentals

A practical introduction for software engineers and technology consultants preparing to study quantum computing and quantum-safe migration. No quantum programming background is required.

[Back to Quantum Consulting](../README.md) · [Continue to Learning](../README.md#1-learning)

## Contents

- [Security objectives and cryptographic families](#1-security-objectives-and-cryptographic-families)
- [Hashing and password storage](#2-hashing-and-password-storage)
- [HMAC and JWT authentication](#3-hmac-and-jwt-authentication)
- [Symmetric encryption: AES, GCM and nonces](#4-symmetric-encryption-aes-gcm-and-nonces)
- [Asymmetric cryptography and certificates](#5-asymmetric-cryptography-and-certificates)
- [Quantum threats: Shor and Grover](#6-quantum-threats-shor-and-grover)
- [Post-quantum cryptography](#7-post-quantum-cryptography)
- [Algorithm migration matrix](#8-algorithm-migration-matrix)
- [TLS, QUIC and HTTP/3](#9-tls-quic-and-http3)
- [Bitcoin as a case study](#10-bitcoin-as-a-case-study)
- [Quantum-safe consulting considerations](#11-quantum-safe-consulting-considerations)
- [References and next steps](#12-references-and-next-steps)
- [CBOM fundamentals](cbom.md)

## 1. Security objectives and cryptographic families

Cryptography uses mathematical constructions to meet different security objectives.

| Objective | Meaning | Example |
|---|---|---|
| Confidentiality | Prevent unauthorized reading | Encrypt a database record |
| Integrity | Detect unauthorized modification | Authenticated encryption or a MAC |
| Authenticity | Verify the origin or identity of a participant | HMAC or digital signatures |
| Non-repudiation | Provide evidence that may support attribution | Digital signatures with appropriate key custody, identity and legal/process controls |

These objectives are not interchangeable. A hash is not encryption, and a signature does not make a message confidential.

| Family or construction | Key material | Primary purpose | Examples |
|---|---|---|---|
| Cryptographic hash | None | Produce a digest | SHA-256, SHA-3 |
| Symmetric encryption | Shared secret | Protect confidentiality | AES, ChaCha20 |
| Message authentication code (MAC) | Shared secret | Verify integrity and authenticity | HMAC, CMAC |
| Asymmetric cryptography | Public/private key pair | Signatures, key establishment or encryption, depending on the scheme | RSA, ECDSA, ECDH, ML-KEM |
| Password hashing / key derivation | Password or secret and parameters | Resist guessing or derive key material | Argon2id, scrypt, HKDF (for high-entropy key material) |

HMAC belongs to symmetric cryptography in the broad sense because both parties share a secret, but it is not a symmetric *encryption* algorithm. AES and HMAC solve different problems.

## 2. Hashing and password storage

A cryptographic hash maps an input of arbitrary length to a fixed-length digest. SHA-256 returns 256 bits (32 bytes, or 64 hexadecimal characters). It does not have a decryption key or an inverse operation. An attacker can still guess an input and compare its hash.

```python
import hashlib

message = b"Hello, quantum world"
digest = hashlib.sha256(message).hexdigest()
print(digest)
```

In a login system, a password verifier is stored and compared against the result of processing a submitted password. MD5, SHA-1 and plain SHA-256 are not appropriate password-storage mechanisms: they are too fast to resist offline password guessing. MD5 and SHA-1 also have known collision weaknesses.

Use a dedicated password-hashing scheme such as Argon2id, scrypt, bcrypt (legacy systems) or PBKDF2 where required, with suitable cost parameters and a unique salt. See the [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

A salt is generally public and helps prevent identical passwords from producing identical verifiers and defeat precomputed tables. It is different from an encryption key or a GCM nonce.

A bare hash by itself cannot establish authenticity: an attacker who can replace the message may also replace its digest.

## 3. HMAC and JWT authentication

HMAC stands for Hash-based Message Authentication Code. It combines a hash function with a shared secret to produce an authentication tag. A receiver with the same secret can recompute the tag and check whether the message was changed.

```mermaid
flowchart LR
    M[Message] --> H[HMAC-SHA256]
    K[Shared secret] --> H
    H --> T[Authentication tag]
```

The message remains readable. HMAC offers integrity and authenticity between parties holding the secret, not confidentiality or public-verifiable attribution.

```python
import hashlib
import hmac
import secrets

key = secrets.token_bytes(32)
message = b"Transfer 100 units"
tag = hmac.digest(key, message, "sha256")

def verify(received_message, received_tag):
    expected = hmac.digest(key, received_message, "sha256")
    return hmac.compare_digest(expected, received_tag)

assert verify(message, tag)
assert not verify(b"Transfer 900 units", tag)
```

In a real integration, securely provision and manage the shared secret. If replay matters, authenticate a timestamp, request identifier or counter and validate it on receipt.

### JSON Web Tokens (JWT)

A signed JWT typically uses JSON Web Signature (JWS). Base64url encoding of its header and payload is not encryption. JSON Web Encryption (JWE) is a separate mechanism for confidentiality.

| JWS algorithm | Construction | Key ownership |
|---|---|---|
| HS256 / HS512 | HMAC with SHA-256 / SHA-512 | Shared secret |
| RS256 | RSA PKCS#1 v1.5 signature with SHA-256 | Private signing key; public verification key |
| PS256 | RSA-PSS signature with SHA-256 | Private signing key; public verification key |
| ES256 | ECDSA with P-256 and SHA-256 | Private signing key; public verification key |

With HMAC, a verifier that possesses the secret can also generate valid tags. An asymmetric signature allows distribution of a verification key without giving verifiers the power to sign. JWT validation also requires checking the expected algorithm, issuer, audience, expiration and other applicable claims; a cryptographically valid signature alone is not sufficient.

## 4. Symmetric encryption: AES, GCM and nonces

The same secret key is used to encrypt and decrypt information. A practical example is encrypting a sensitive database field that an authorized application must later recover.

Advanced Encryption Standard (AES) is a block cipher with a fixed 128-bit block size and key sizes of 128, 192 or 256 bits. The key length is distinct from the block length.

| AES variant | Key length | Rounds |
|---|---:|---:|
| AES-128 | 128 bits | 10 |
| AES-192 | 192 bits | 12 |
| AES-256 | 256 bits | 14 |

AES transforms blocks through repeated substitution, permutation and key-dependent operations. A mode of operation defines how the primitive is applied to longer messages.

| Mode | Confidentiality | Integrity/authentication |
|---|---|---|
| ECB | Reveals repeated block patterns; unsuitable for ordinary data | No |
| CBC | With correct padding, IV and implementation | No |
| CTR | With unique counter inputs | No |
| GCM | Yes, with correct parameters | Yes |

AES-GCM (Galois/Counter Mode) is an authenticated encryption with associated data (AEAD) construction. It combines counter-mode encryption with a keyed authentication computation. Its tag detects changes to the ciphertext and any associated data (AAD), such as a record identifier or protocol header that must be authenticated but not encrypted. A separate HMAC is not required to authenticate an AES-GCM ciphertext.

### What is a nonce?

A nonce is a per-operation value. In AES-GCM it must be unique for every encryption using the same key. A common length is 96 bits (12 bytes). It need not be secret and is usually transmitted or stored with the ciphertext and authentication tag.

With the same key and plaintext, changing the nonce changes the encryption output. Reusing a nonce under the same GCM key can expose relationships between plaintexts and undermine authentication. A random nonce has a nonzero collision probability; production designs must enforce applicable per-key limits or use a carefully managed unique-nonce allocation strategy.

```mermaid
flowchart LR
    P[Plaintext] --> E[AES-GCM encryption]
    K[Secret key] --> E
    N[Unique nonce] --> E
    A[Optional associated data] --> E
    E --> C[Ciphertext and authentication tag]
```

### Python example

Install the maintained cryptography library with `python -m pip install cryptography`.

```python
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = AESGCM.generate_key(bit_length=256)
aes = AESGCM(key)
nonce = os.urandom(12)
plaintext = b"Synthetic sensitive record"
aad = b"record-001"

# The library appends the authentication tag to the ciphertext.
ciphertext_and_tag = aes.encrypt(nonce, plaintext, aad)
recovered = aes.decrypt(nonce, ciphertext_and_tag, aad)
assert recovered == plaintext
```

This is a single-operation teaching example. In production, protect keys with a suitable key management service (KMS) or hardware security module (HSM), enforce nonce uniqueness, define a rotation policy and reject authentication failures. Do not implement cryptographic primitives yourself.

Developers commonly use symmetric encryption indirectly through HTTPS, VPNs, SSH, encrypted database connections, cloud storage and encrypted disks.

## 5. Asymmetric cryptography and certificates

Asymmetric algorithms use related public and private keys. Different schemes offer different capabilities:

- **RSA encryption / key transport:** a public key can protect a small secret for a private-key holder; modern systems commonly prefer key establishment and hybrid encryption.
- **RSA-PSS, ECDSA, EdDSA:** the private key signs and the public key verifies.
- **Diffie-Hellman / ECDH:** peers establish a shared secret; the exchange must be authenticated separately.
- **X.509 certificates and PKI:** a certificate authority (CA) signs a binding between a subject and a public key. A verifier validates the certificate chain, identity, policy and relevant validity/revocation conditions.

OpenSSL can generate keys, certificate signing requests and certificates and perform signature operations. The tool itself is not an algorithm.

A signature usually binds a message to a private signing key. A public verification key does not need to be secret. The integrity and authenticity guarantees depend on the signature scheme, the validity of the public key, and private-key protection.

## 6. Quantum threats: Shor and Grover

Classical bits carry values 0 or 1. A qubit can be represented by a normalized superposition of basis states; measurement produces an outcome according to its amplitudes. Quantum algorithms use controlled transformations, interference, and sometimes entanglement to exploit mathematical structure or increase the probability of desired outcomes. Superposition does not mean that one measurement reveals every possible answer.

A sufficiently capable, fault-tolerant quantum computer could change the cost of certain cryptanalytic problems. This is a prospective threat, not evidence that deployed RSA or AES keys have already been broken by quantum computers.

### Shor: factoring and discrete logarithms

RSA relies on the difficulty of deriving a private key from public information, closely related to factoring a large modulus. In a toy example, multiplying 61 by 53 gives 3233. Reversing this operation without knowing the factors is the difficult direction for a real, much larger RSA modulus.

Shor's algorithm reduces factoring to a period-finding problem and uses quantum operations, including the quantum Fourier transform, to recover mathematical structure. It also solves discrete logarithm problems, threatening conventional DH, ECDH and elliptic-curve signatures.

This is not ordinary brute force. Increasing RSA or ECC key size is not a durable post-quantum migration strategy.

### Grover: unstructured search

Grover's algorithm uses amplitude amplification to find a marked solution among N candidates in O(sqrt(N)) oracle queries, compared with O(N) classical exhaustive search.

| Search space | Classical exhaustive search | Ideal quantum query complexity |
|---|---|---|
| 128-bit key | 2^128 | approximately 2^64 |
| 192-bit key | 2^192 | approximately 2^96 |
| 256-bit key | 2^256 | approximately 2^128 |

The table describes idealized generic key search, not elapsed time or a practical attack estimate. Quantum oracle implementation, circuit depth, error correction and parallelization all matter. AES-128 is not automatically broken; AES-256 provides a larger conservative margin.

Hash preimage search also benefits from Grover-style acceleration. Collision searches are a different problem and have different bounds. For hashes and HMACs, evaluate the security property, digest/tag size and secret entropy rather than mechanically halving every security claim.

## 7. Post-quantum cryptography

Post-quantum cryptography (PQC) uses classical algorithms designed to resist known classical and quantum attacks. A classical processor can execute them because the algorithms use ordinary arithmetic and hashing, not qubits.

A quantum computer is not a universally faster computer. Its advantage depends on the structure of the specific problem. The solution is therefore to choose mathematical problems for which no efficient attacks are known, rather than to require quantum hardware on every endpoint.

- **ML-KEM:** module-lattice-based key encapsulation, related to Module Learning With Errors (Module-LWE). Two parties can establish a shared secret using a public encapsulation key and a private decapsulation key.
- **ML-DSA:** module-lattice-based digital signatures.
- **SLH-DSA:** stateless hash-based digital signatures, offering a different mathematical foundation from lattice schemes.

As a teaching analogy, an equation such as 3s = 21 reveals s = 7. If the equation is perturbed by an unknown small error, such as 3s + e = 23, recovering s is less direct. Real lattice problems use large structured systems, bounded noise and modular arithmetic; this toy equation is not cryptographically secure and does not implement ML-KEM.

### NIST standards

| Standard | Scheme | Purpose | Parameter sets |
|---|---|---|---|
| [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) | ML-KEM (derived from Kyber) | Establish a shared secret | 512, 768, 1024 (categories 1, 3, 5) |
| [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) | ML-DSA (derived from Dilithium) | Sign and verify | 44, 65, 87 (categories 2, 3, 5) |
| [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final) | SLH-DSA (derived from SPHINCS+) | Sign and verify | Multiple hash-based parameter sets |

ML-KEM is not a direct replacement for encrypting arbitrary application data. A protocol uses its shared secret to derive symmetric encryption keys. ML-DSA and SLH-DSA are signature schemes, not encryption algorithms.

PQC differs from quantum key distribution (QKD), which uses specialized physical equipment to distribute keys using quantum phenomena. PQC migration usually focuses on software, protocol and key-management changes.

No scheme is proven unbreakable. Verify standards, errata, supported parameter sets, cryptographic module requirements and implementation availability against the current [NIST PQC project](https://csrc.nist.gov/projects/post-quantum-cryptography).

## 8. Algorithm migration matrix

| Existing algorithm | Use | Quantum concern | Migration direction |
|---|---|---|---|
| RSA (any conventional key size) | Key transport / encryption | Shor | ML-KEM plus a KDF and AEAD in an appropriate protocol |
| RSA, RSA-PSS | Digital signatures | Shor | ML-DSA or SLH-DSA where supported |
| DH, DHE | Key agreement | Shor | ML-KEM or a supported hybrid |
| ECDH, ECDHE, X25519, X448 | Key agreement | Shor | ML-KEM or a supported hybrid |
| ECDSA, Ed25519, Ed448, DSA | Signatures | Shor | ML-DSA or SLH-DSA where supported |
| AES-128 / AES-192 | Symmetric encryption | Generic quantum search | Evaluate policy and lifetime; consider AES-256 |
| AES-256 | Symmetric encryption | Generic quantum search | Generally retain with adequate key management |
| ChaCha20-Poly1305 | AEAD | Generic quantum attacks; parameter-specific evaluation | Evaluate policy and retain where appropriate |
| SHA-256 / SHA-384 / SHA-512 / SHA-3 | Hashing | Property-dependent quantum speedups | Evaluate preimage and collision requirements; retain or strengthen |
| HMAC-SHA256 / HMAC-SHA512 | Message authentication | Secret and tag-size dependent | Evaluate parameters and secret entropy |
| MD5 / SHA-1 | Security-sensitive hashing | Existing classical collision weaknesses | Move to suitable SHA-2 or SHA-3 construction |
| DES / 3DES | Encryption | Legacy/classical weaknesses | Replace with approved modern AEAD |
| Plain MD5 / SHA for passwords | Password verification | Offline guessing even today | Dedicated password hashing, e.g. Argon2id |

This is a planning matrix, not a universal compliance declaration. Algorithm use, parameters, implementation, protocol, certificate constraints and security policy determine what can actually be migrated. A strong symmetric cipher may still be exposed if its keys are protected by vulnerable public-key cryptography.

## 9. TLS, QUIC and HTTP/3

Transport Layer Security (TLS) is a protocol that combines cryptographic mechanisms to protect communications. It is the successor to SSL; the common term SSL certificate usually refers to a certificate used by TLS today.

For a typical certificate-authenticated TLS 1.3 handshake:

1. The client advertises supported parameters and sends a key share.
2. The server selects compatible parameters and returns its share.
3. The peers derive handshake keys from a shared secret.
4. The server presents its certificate chain and proves control of its signing key; the client validates the server identity and transcript.
5. Finished messages authenticate the handshake transcript, and traffic keys protect application data.

| TLS function | Example traditional algorithm |
|---|---|
| Key establishment | ECDHE (e.g., X25519) |
| Server authentication | RSA-PSS or ECDSA |
| Key derivation | HKDF using SHA-256 or SHA-384 |
| Application traffic confidentiality and integrity | AES-GCM or ChaCha20-Poly1305 |

TLS 1.3 cipher-suite names such as TLS_AES_256_GCM_SHA384 specify the AEAD and hash, not the certificate signature algorithm or key establishment group. Inspect those independently.

### HTTP protocol stacks

| Layer | HTTPS with HTTP/1.1 or HTTP/2 | HTTP/3 |
|---|---|---|
| Application | HTTP/1.1 or HTTP/2 | HTTP/3 |
| Security | TLS over TCP | TLS 1.3 handshake integrated with QUIC |
| Transport | TCP | QUIC over UDP |
| Network | IP | IP |

QUIC uses TLS 1.3 for handshake authentication and key establishment, then applies its own packet protection with the derived keys rather than carrying TLS records over UDP. Independent streams reduce cross-stream blocking from packet loss, and connection migration can help when a device changes networks.

HTTP/3 is not inherently quantum safe. TLS 1.3 can still negotiate conventional vulnerable public-key mechanisms.

| Component | Traditional example | Conceptual quantum-safe target |
|---|---|---|
| HTTP | HTTP/3 | HTTP/3 |
| Transport | QUIC | QUIC |
| Handshake | TLS 1.3 | TLS 1.3 |
| Key establishment | X25519 | ML-KEM or a supported hybrid such as X25519 + ML-KEM-768 |
| Authentication | Classical RSA/ECDSA certificates | PQC-capable authentication and certificate ecosystem |
| Traffic protection | AES-256-GCM | AES-256-GCM |

Hybrid key establishment addresses confidentiality at the key-exchange layer, but does not automatically replace classical authentication. Confirm interoperable groups, signature schemes, trust chains, library versions, middleboxes and client/server support before deployment.

## 10. Bitcoin as a case study

Bitcoin's base-layer transaction history is publicly verifiable; its core objective is not to conceal transactions through encryption. Digital signatures authorize spending under script rules, and hashes support block integrity, identifiers and proof of work.

| Algorithm or primitive | Role | Quantum concern |
|---|---|---|
| ECDSA over secp256k1 | Traditional transaction signatures | Shor |
| BIP-340 Schnorr over secp256k1 | Taproot signatures | Shor |
| Double SHA-256 | Block-header proof of work and many identifiers | Generic quantum search; practical mining economics matter |
| RIPEMD-160 with SHA-256 (HASH160) | Certain address/script constructions | Property-dependent hash security |
| HMAC-SHA512 | BIP-32 hierarchical deterministic wallet derivation | Evaluate entropy and parameters; not a consensus signature |
| AES or other symmetric encryption | Optional local wallet protection | Depends on wallet implementation and configuration |

A sufficiently capable quantum computer running Shor could threaten exposed public keys, allowing unauthorized signatures. Some output types expose a public key immediately (including Taproot output keys), while others initially commit to a hash of the key and reveal it when spent. Key or address reuse can change the exposure. Hashing keys is not a complete long-term replacement for quantum-resistant signatures.

### Bitcoin mining and the nonce

A miner varies the 32-bit block-header nonce, among other adjustable block data, and calculates the double SHA-256 header hash. A valid proof of work requires the numerical hash to be at or below the target encoded in the header. If the nonce space is exhausted, miners can change other permitted block data, including data that changes the Merkle root.

Grover could offer an idealized search advantage, but practical performance depends on quantum hardware, circuit costs, classical ASIC competition, and network difficulty adjustment.

The Bitcoin mining nonce is not the same construction as the AES-GCM nonce.

| Context | Role of a nonce or per-operation value |
|---|---|
| AES-GCM | Unique per key for safe authenticated encryption |
| Bitcoin mining | Search input varied to meet a proof-of-work target |
| ECDSA signing | Secret per-signature scalar; reuse or bias can compromise the private key |
| OpenID Connect | Binds an ID token to an authentication request and helps mitigate replay |

A future Bitcoin migration could introduce post-quantum spending conditions and enable users to move funds to them. This would require protocol coordination, wallet support, consensus-rule changes as applicable and evaluation of larger signatures, fees and legacy funds. ML-DSA and SLH-DSA are examples to evaluate, not an assertion that Bitcoin has adopted them.

## 11. Quantum-safe consulting considerations

The work begins with a cryptographic inventory, not a blanket search-and-replace. Record the algorithm, purpose, parameters, library/version, key custody, protocol, deployment location, business owner, data lifetime, surrounding trust dependencies and evidence source.

| Asset | Example finding | Next action |
|---|---|---|
| API gateway | TLS with X25519 and RSA certificate | Assess handshake and authentication separately |
| JWT integration | RS256 | Assess token consumers and issuer support for future schemes |
| Database encryption | AES-256-GCM | Verify key wrapping, mode, nonce strategy and custody |
| Password store | Unsalted MD5 | Plan a classical security remediation immediately |
| VPN or SSH | Classical public-key algorithms | Evaluate standards and peer compatibility |
| Signed software / firmware | ECDSA | Evaluate signature verification lifecycle and update constraints |
| PKI and HSM | Classical CA keys | Plan trust hierarchy, key management and interoperability |

Prioritize using confidentiality lifetime, migration lead time and the potential arrival of cryptographically relevant quantum computing. An attacker could collect encrypted data today and try to decrypt it later (harvest now, decrypt later). Long-lived signatures and trust roots have different integrity and authenticity risks.

Crypto agility means being able to discover, configure, test, replace and retire cryptographic mechanisms without a complete system redesign. Build migration pilots, interoperability testing, rollback plans and evidence-based acceptance criteria. Confirm which regulatory timelines and standards actually apply instead of assuming a universal deadline.

For discovery and inventory interoperability, read [CBOM fundamentals](cbom.md).

## 12. References and next steps

Primary technical references:

- [NIST Post-Quantum Cryptography project](https://csrc.nist.gov/projects/post-quantum-cryptography) — standards and developments.
- [FIPS 197 — AES](https://csrc.nist.gov/pubs/fips/197/final).
- [NIST SP 800-38D — GCM and GMAC](https://csrc.nist.gov/pubs/sp/800/38/d/final).
- [RFC 2104 — HMAC](https://www.rfc-editor.org/rfc/rfc2104).
- [RFC 7515 — JWS](https://www.rfc-editor.org/rfc/rfc7515) and [RFC 7516 — JWE](https://www.rfc-editor.org/rfc/rfc7516).
- [RFC 8446 — TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446).
- [RFC 9001 — Using TLS to Secure QUIC](https://www.rfc-editor.org/rfc/rfc9001) and [RFC 9114 — HTTP/3](https://www.rfc-editor.org/rfc/rfc9114).
- [Bitcoin block-chain reference](https://developer.bitcoin.org/reference/block_chain.html).
- [BIP-32 — Hierarchical deterministic wallets](https://github.com/bitcoin/bips/blob/master/bip-0032.mediawiki).
- [BIP-340 — Schnorr signatures for secp256k1](https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki).
- [BIP-341 — Taproot](https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki).

Continue with this repository's [cryptography learning guide](../learning/cryptography/README.md), [post-quantum learning guide](../learning/quantum-safe/README.md), [quantum information course index](../learning/quantum-computing/ibm/basics-of-quantum-information/README.md) and [consulting assessment](../learning/consulting/assessment.md).

[Back to the main README](../README.md)
