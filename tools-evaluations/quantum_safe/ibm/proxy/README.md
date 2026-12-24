# Quantum Safe Proxy feasibility review

[IBM Quantum Safe Proxy](https://www.ibm.com/quantum/quantum-safe) supports interoperability during a migration. Older material may refer to Quantum Safe Remediator. Check the supported protocol, release and topology before proposing a deployment.

## Worked example

A legacy client cannot yet negotiate the target TLS profile. A controlled proxy could terminate its connection and establish a separate session with a modern service.

~~~mermaid
sequenceDiagram
    participant C as Legacy client
    participant P as Proxy
    participant S as Modern service
    C->>P: Existing TLS profile
    P->>S: Approved PQC or hybrid TLS profile
    S-->>P: Protected response
    P-->>C: Response under existing profile
~~~

The first leg retains its existing exposure. The proxy becomes a trust boundary with access to plaintext. Verify authentication and key establishment separately on both legs. A new key exchange does not automatically change the certificate signature, JWT signature or stored data.

## Tabletop exercise

1. Compare a native upgrade with temporary mediation. Record why the upgrade is delayed, who owns each endpoint and when the exception expires.
2. Check certificate ownership, trust stores, mutual TLS identity, certificate pinning and whether termination is permitted. If end-to-end client identity cannot be preserved as required, stop and redesign.
3. In an authorized lab, compare negotiated profiles, invalid certificate rejection, p95 latency, throughput and failover against agreed thresholds. Verify that unsupported profiles fail according to policy. Record only sanitized observations.
4. Define rollback to a previously approved route, the approver and the retirement condition. Record residual risk in the [phase 1 decision](../qscm/README.md#decision-record).

For the demo VPN, the protocol is unknown. Request configuration evidence before considering this component. The Python signature fixture concerns application signatures and cannot demonstrate TLS interoperability.
