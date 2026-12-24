# Quantum Safe Consulting Methodology

A reusable, vendor-neutral delivery playbook for individual engagements. This is a proposed working methodology, not an official IBM delivery standard. Adapt phases to agreed scope, client governance and the licensed tools. The initial implementation path can prioritize QSCM/GCM when applicable while discovery, assessment and remediation remain iterative.

[Project workbook template](project-template.md) · [Assessment guidance](../learning/consulting/assessment.md) · [Discovery skill](../.bob/skills/quantum-safe-discovery/README.md) · [Tool research catalog](../tools-evaluations/quantum_safe/tools-to-explore.md)

## Engagement lifecycle

| Phase | Activities | Deliverable / exit gate |
|---|---|---|
| 0 — Initiate and scope | Agree sponsor, owners, outcomes, environments, authorization, data handling, exclusions, deadlines, acceptance criteria and cadence. | Approved charter, scope, rules of engagement and stakeholder/RACI matrix. |
| 1 — Establish baseline | Obtain service catalog/CMDB, architecture and data flows, classification, criticality, confidentiality lifetime, vendor dependencies, existing PKI and scanner reports. | Expected asset inventory and discovery coverage plan approved; gaps assigned. |
| 2 — Deploy and validate discovery | Confirm exact product versions and entitlement; install or connect approved sources, validate access, health, reporting and a representative pilot. Start with QSCM where in scope. | Environment readiness, pilot reconciliation and approved scan windows. |
| 3 — Discover and reconcile | Use QSE, native network and Kubernetes discovery, CBOMkit or other tools as justified; collect PKI/KMS/HSM records, deployed artifacts and vendor statements. Review unknowns and deployment identity. | Versioned inventory, CBOMs/reports, evidence register, coverage and exceptions. |
| 4 — Assess and prioritize | Evaluate current security issues separately from future quantum exposure; confidentiality and signature lifetimes, dependency impact, migration duration, business criticality, confidence and vendor constraints. | Owner-reviewed risk register and agreed priority definitions. |
| 5 — Design migration roadmap | Choose native PQC/hybrid support, crypto-agility changes, vendor upgrade, compatible proxy use or justified deferral; map dependencies, cost, tests, rollback and ownership. | Approved migration waves, pilot, target architecture and decision records. |
| 6 — Pilot and remediate | Validate interoperability, performance, certificate/trust chains, key lifecycle, workload behavior and residual exposure; change through governance. | Tested acceptance and rollback criteria, residual-risk decisions and deployment plan. |
| 7 — Sustain and hand off | Refresh inventories, monitor changes, feed CI/CD where feasible, validate policy exceptions, audit evidence and train owners. | Operations runbook, ownership, review cadence and signed handoff. |

## Discovery workstreams

| Workstream | Evidence and scope |
|---|---|
| Application and code | Repositories, revisions, languages, dependencies and builds; QSE/CBOMkit where supported, manual review for gaps. |
| Network and protocols | Internal/external endpoints, load balancers, service mesh, both TLS legs, SSH, VPN/IPsec; authorized active and passive evidence. |
| Runtime and artifacts | Images, binary/provider metadata, config, Kubernetes, deployed revision; distinguish presence from use. |
| PKI and key management | CA chains, cert/key identifiers, parameters, algorithms, validity, custody, wrapping, rotation, HSM/KMS and recovery; no key material. |
| Data protection | Databases, backups, storage, encryption modes, data lifetime, keys and dependencies. |
| Third-party and legacy | SaaS, hardware, firmware, mainframe, unsupported languages, vendor release plans and critical supply-chain dependencies. |

For every expected asset, assign an owner and mark covered, partial, excluded or unknown with rationale and evidence. Reconcile data across tools before treating duplicate findings as distinct assets. A successful scan with zero scanned files is not a clean bill of health.

## Operating cadence

- Kickoff: confirm deliverables, authority, system boundaries and evidence-handling rules.
- Weekly: review coverage, discoveries, risk decisions, blockers, dependencies and next actions with owners; maintain risk/issues/dependencies/decisions records.
- Phase gates: obtain explicit approval for scope, pilot, risk priorities, roadmap and handoff. Do not treat a dashboard score as an acceptance decision.
- Changes: test in approved non-production scope, document rollback and change owner, and record fresh evidence after implementation.

Useful indicators: assessed unique in-scope assets / expected in-scope assets (report denominator and partial scope separately); unknowns and scan failures; stale observations; risk items by priority and owner; remediation waves accepted vs planned. Report confidence and missing evidence, not misleading percentage precision when the scope baseline is incomplete.

## References and tools

- [NIST NCCoE migration to post-quantum cryptography](https://www.nccoe.nist.gov/projects/migration-post-quantum-cryptography)
- [CycloneDX CBOM](https://cyclonedx.org/capabilities/cbom/)
- [IBM Redbooks quantum-safe inventory baseline](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf#page=36)
- [QSCM kickoff lab](../tools-evaluations/quantum_safe/ibm/qscm/README.md)
- [Tool exploration backlog](https://github.com/cguillencr/ibm-quantum-safe/issues/1)

Only publish generic templates and synthetic examples here. Keep actual client inventory, configuration, credentials, IP addresses, architecture, vulnerabilities, raw reports, contracts and delivery plans in the authorized project workspace.
