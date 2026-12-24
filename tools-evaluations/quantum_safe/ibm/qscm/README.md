# Phase 1 with Quantum Safe Cryptography Manager

The first decision is which service to migrate first and what evidence is still missing. This lab starts with QSCM because it focuses on operations and migration planning. This is a suggested project sequence. [IBM describes iterative work across the suite](https://www.ibm.com/new/announcements/what-s-new-ibm-quantum-safe-enables-confident-post-quantum-cryptography-migration).

## Kickoff agenda

| Time | Lead | Decision to record |
|---|---|---|
| 0–10 min | Service owner | Business outcome, confidentiality lifetime and critical service |
| 10–20 min | Platform team | Environments, boundaries, exclusions and access approval |
| 20–35 min | PKI, application and network owners | Evidence sources, stable IDs, data freshness and ownership |
| 35–45 min | Migration lead | Pilot, missing evidence, rollback owner and next review |

## Lab A — local rehearsal without a license

Run the [five-minute demo](../../../consulting-automation/README.md#five-minute-demo). Open [qscm-scope.csv](../../../consulting-automation/expected/qscm-scope.csv) and reconcile it with [the interview inventory](../../../consulting-automation/expected/crypto-inventory.csv). The worksheet supports a human review. It is not an IBM import format or a live integration.

| Asset | Evidence available | Decision |
|---|---|---|
| api | Source requests RSA verification | Ask development to map the source revision to a deployment. Queue the [Explorer lab](../explorer/README.md). |
| idp | Vendor reports RSA signing | Request supported signing profiles and a coexistence timeline. Confirm the API can verify each profile. |
| vpn | Key exchange unknown | Ask operations for a redacted profile. Keep priority pending and avoid inferring TLS proxy compatibility. |

Expected result: three assets for phase 1, one source review and one open VPN action. The demo verifies a source observation only. Choose the API and issuer pair for an interoperability exercise. Defer a production recommendation until both owners provide compatibility evidence.

## Lab B — authorized product environment

Use a provisioned sandbox when possible. The following architecture is a planning model. Verify every integration against the installed release.

~~~mermaid
flowchart TD
    A[PKI records] --> C[Supported integration or plug-in]
    B[Approved discovery results] --> C
    C --> D[QSCM inventory]
    E[Explorer source findings] --> F[Repository review]
    F --> D
    D --> G[Owner and risk review]
    G --> H[Migration backlog]
    H --> I[Retest and reconcile]
    I --> D
~~~

1. **Confirm entitlement.** Record exact product name, release, authorized download channel, lab duration, licensing metric and limits, component entitlements and support contact. Ask whether an evaluation is available. Public suite descriptions alone do not establish trial rights, price or bundled access.
2. **Size the environment.** Obtain the release-specific installation guide. Record CPU, memory, storage class and capacity, cluster version, DNS, TLS, registry access, identity provider and backup owner. For the earlier [Guardium Cryptography Manager 2.0.x requirements](https://www.ibm.com/docs/en/guardium-cm/2.0.x?topic=system-requirements-prerequisites), IBM specifies AMD64 Kubernetes or OpenShift. An Apple Silicon laptop can act as a browser client. Do not assume that release supports an ARM cluster or that its sizing applies to a newer QSCM build.
3. **Provision and validate.** Have the lab administrator follow the matching installer and [cluster readiness checks for GCM 2.0.x](https://www.ibm.com/docs/en/guardium-cm/2.0.x?topic=prerequisites-cluster-readiness-health-check-before-installation) when applicable. Confirm component health, sign-in, restricted analyst access and audit logging before adding data.
4. **Connect one source.** Start with synthetic certificate metadata from a supported test PKI. Verify supported versions, read permissions, field mapping and refresh frequency. Distinguish inventory sources from outbound ticketing or monitoring. See [GCM integration options](https://www.ibm.com/docs/en/guardium-cm/2.0.x?topic=setting-up-integrations-configurations) and [repository portfolio view](https://www.ibm.com/docs/en/guardium-cm/2.0.x?topic=getting-portfolio-view-code-repositories). If a connector is unavailable, compare records manually and document the limitation.
5. **Reconcile.** Compare expected versus observed records by asset ID, environment, issuer and certificate serial. Investigate missing records, duplicates and stale timestamps. Repeat the refresh and check that unchanged objects are not double counted. Record any difference between source evidence and deployed configuration.
6. **Close the exercise.** Assign each gap to an owner. Document impact, sensitivity, migration lead time and evidence quality. Select a pilot, agree on success and rollback criteria, then remove test connections and retire temporary access.

## Decision record

Copy this table into an approved project workspace. Keep real assessments out of Git.

| Field | Required entry |
|---|---|
| Scope | Service, environment, owner, excluded assets and rationale |
| Coverage | Matched unique assets / expected in-scope assets, source dates and unmatched records |
| Priority | Business impact, secrecy lifetime, transition duration, uncertainty |
| Next change | Native upgrade, vendor dependency, [Proxy feasibility](../proxy/README.md) or further evidence |
| Approval | Decision maker, test criteria, rollback trigger, next review |

The local exercise validates the workflow only. Product installation, connectors, licensing and runtime behavior remain subject to verification in the target environment.
