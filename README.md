# Cryptography & Quantum-Safe Consulting

This independent project brings together cryptography, quantum computing and practical guidance for planning a post-quantum migration.

The Crypto Lab uses a fictional document service to test what discovery tools can find. Compare their results with known examples, learn how to interpret a Cryptography Bill of Materials (CBOM), and use the consulting templates to plan an assessment. Tool guides cover IBM products and include plans to evaluate open-source alternatives.

## Table of contents

| Section | Jump to |
|---|---|
| [0. Basis](#0-basis) | [Cryptography and quantum fundamentals](basis/README.md) · [CBOM fundamentals](basis/cbom.md) |
| [1. Learning](#1-learning) | [Quantum computing fundamentals](#quantum-computing-fundamentals) · [Cryptography and consulting](#cryptography-and-consulting) |
| [2. Labs](#2-labs) | [Crypto Lab](labs/README.md) · [Ground truth and scoring](labs/ground-truth/README.md) |
| [3. Tool Evaluations](#3-tool-evaluations) | [Quantum Safe](#quantum-safe) · [Quantum Computing](#quantum-computing) · [Consulting Automation](#consulting-automation) · [Tools to explore](tools-evaluations/quantum_safe/tools-to-explore.md) |
| [4. Other Resources](#4-other-resources) | [Bob skill](#bob-skill) · [Inventory baseline](#inventory-baseline) |
| [5. Consulting Methodology](#5-consulting-methodology) | [Delivery playbook](consulting/README.md) · [Project workbook](consulting/project-template.md) |

## 0. Basis

[Cryptography and quantum fundamentals](basis/README.md) — start here for hashing, HMAC, JWT, AES-GCM, nonces, public-key cryptography, Shor and Grover, post-quantum standards, TLS/HTTP/3, Bitcoin and a practical migration matrix.

[CBOM fundamentals](basis/cbom.md) — distinguish discovery checklists, scanners, cryptographic inventories and the CycloneDX interchange format.

## 1. Learning

### Quantum computing fundamentals

[Basics of quantum information — full course index](learning/quantum-computing/ibm/basics-of-quantum-information/README.md) · [Start the first IBM lesson](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/introduction)

[Single systems](learning/quantum-computing/ibm/basics-of-quantum-information/README.md#single-systems) · [Multiple systems](learning/quantum-computing/ibm/basics-of-quantum-information/README.md#multiple-systems) · [Quantum circuits](learning/quantum-computing/ibm/basics-of-quantum-information/README.md#quantum-circuits) · [Entanglement in action](learning/quantum-computing/ibm/basics-of-quantum-information/README.md#entanglement-in-action)

### Cryptography and consulting

| Study area | Guide |
|---|---|
| Cryptography fundamentals | [Keys, signatures, certificates and protocols](learning/cryptography/README.md) |
| Post-quantum cryptography | [Threats, standards and migration choices](learning/quantum-safe/README.md) |
| Consulting skills | [Asset discovery and library assessment](learning/consulting/assessment.md) |
| Applied training | [Eight-week Quantum Safe roadmap](learning/quantum-safe/roadmap.md) |

## 2. Labs

[Crypto Lab](labs/README.md) — explore how a fictional company signs and stores documents. The lab guide is in Spanish.

[Ground truth and scoring](labs/ground-truth/README.md) — compare scanner output with [48 documented cases](labs/ground-truth/ground-truth-v0.1.csv) to identify missed detections and false positives.

## 3. Tool Evaluations

[Browse the tool guides](tools-evaluations/README.md)

### Quantum Safe

1. [IBM Quantum Safe Explorer](tools-evaluations/quantum_safe/ibm/explorer/README.md) — run Python discovery in VS Code, configure Node.js filters, evaluate Bob integration and [interpret scan results](tools-evaluations/quantum_safe/ibm/explorer/results.md).
2. [IBM Quantum Safe Cryptography Manager](tools-evaluations/quantum_safe/ibm/qscm/README.md) — scope a migration, reconcile evidence and select a pilot.
3. [IBM Quantum Safe Proxy](tools-evaluations/quantum_safe/ibm/proxy/README.md) — examine TLS interoperability and residual exposure.
4. [CBOMkit and Sonar Cryptography](tools-evaluations/quantum_safe/open-source/cbomkit/README.md) — planned labs for comparing source discovery, containers, CBOM validation, Node.js coverage gaps and QSCM ingestion.

[Tools to explore](tools-evaluations/quantum_safe/tools-to-explore.md) · [Research backlog (issue #1)](https://github.com/cguillencr/cryptography-and-quantum-safe/issues/1) — source scanners, network/TLS/SSH, passive monitoring and further evidence sources.

### Quantum Computing

| Need | Tool |
|---|---|
| Build a circuit locally | [Qiskit SDK](tools-evaluations/quantum_computing/ibm/qiskit-sdk.md) |
| Execute a workload | [Qiskit Runtime](tools-evaluations/quantum_computing/ibm/runtime.md) |
| Select compute resources | [IBM Quantum Platform](tools-evaluations/quantum_computing/ibm/platform.md) |
| Evaluate dedicated infrastructure | [IBM Quantum System Two](tools-evaluations/quantum_computing/ibm/system-two.md) |

### Consulting Automation

[Reusable workflows](tools-evaluations/consulting-automation/README.md) · [Five-minute discovery demo](tools-evaluations/consulting-automation/README.md#five-minute-demo)

## 4. Other Resources

[Reference library](resources/README.md) · [Inventory checklist](.bob/skills/quantum-safe-discovery/references/source-map.md) · [Decision template](tools-evaluations/quantum_safe/ibm/qscm/README.md#decision-record)

### Bob skill

Use [Quantum Safe Discovery](.bob/skills/quantum-safe-discovery/README.md) to prepare an inventory interview, identify evidence gaps and export the assessment scope. See the [skill instructions](.bob/skills/quantum-safe-discovery/SKILL.md) and [question catalog](.bob/skills/quantum-safe-discovery/references/questions.json).

### Inventory baseline

Start with [IBM Redbooks, *Transitioning to Quantum-Safe Cryptography on IBM Z*, chapter 2](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf#page=36). The inventory overview identifies what to examine. [Table 2-3](https://www.redbooks.ibm.com/redpieces/pdfs/sg248525.pdf#page=37) suggests what to ask. This project extends that IBM Z guidance to hybrid environments.

## 5. Consulting Methodology

[Delivery playbook](consulting/README.md) — reusable project phases, discovery workstreams, evidence quality, risk prioritization, migration and operational handoff.

[Engagement workbook template](consulting/project-template.md) — copy the blank charter, scope, coverage matrix, evidence log, risk register and roadmap into an approved private project workspace. Do not store client information in this public repository.
