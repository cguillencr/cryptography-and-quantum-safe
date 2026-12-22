# Reading Explorer results

Use this worksheet with the [discovery lab](discovery.md). The cases below are teaching examples. No production findings or licensed scan artifacts are included.

## Establish scope before counting findings

| Scenario | Interpretation | Next check |
|---|---|---|
| A Java report contains zero processed files and an empty asset list | The selected scope has no demonstrated coverage, even with a positive compliance flag. | Compare the input folder with eligible source files and repeat using the matching language. |
| The editor rejects both C and C++ filters | The request stopped before scanning. | Select .cpp alone for combined coverage. |
| The engine produces intermediate files but the findings request returns HTTP 500 | The report is incomplete. A missing merged CBOM is a symptom. | Check the first error, available storage, permissions and output timestamps. Retry one language, then vary one exclusion at a time. |
| A Python-only scan finishes after exclusions change | The narrower configuration worked. The original failure remains unexplained. | Confirm report retrieval and file coverage. Schedule separate reviews for dependencies and other runtimes. |

## Locate the evidence

File names and paths can vary by version and scan mode. Check the current run's output location and timestamps before using any artifact.

| Location | Typical artifacts | Review question |
|---|---|---|
| `qs_explorer_result/` | `quantum_safe_api_discovery_findings.json`, `quantum_safe_api_discovery_report.json` | Does the editor report agree with the final run status? |
| `qs_explorer_result/` | `quantum_safe_api_discovery_crypto_inventory.json`, `quantum_safe_api_discovery_cbom.json` | Which locations and components support each finding? |
| `qs_scan_result/scan-results/` | `dashboard.json`, `findings.json`, `quantum_safe_cbom.json` | Are the artifacts complete, parseable and from this run? |
| `qs_scan_result/` | Per-language `codeSummary.json` and `metrics/metrics-summary.json` where available | Were the expected files processed? |

Inspect the CBOM's declared format and specification version. Check component identities and dependencies before relying on it. Keep all generated files outside version control. They may include source fragments, file paths or system details.

## Interpret the synthetic targets

- **Python** — the verifier uses RSA, PKCS #1 v1.5 padding and SHA-256. The source does not establish deployed key size, provider or the certificate lifecycle.
- **Node.js** — the checksum uses SHA-256 on a fixed public string. Initialization, update and digest operations may appear as multiple calls supporting a single use.
- **JWT and certificates** — identify issuer, verifier, allowed signature algorithms, key custody and rotation. Compare approved configuration with runtime evidence. Review trust stores and TLS termination separately. Neither fixture exercises a JWT flow or certificate deployment.
- **Unsalted hash warnings** — [CWE-759](https://cwe.mitre.org/data/definitions/759.html) requires context. Distinguish password storage, deterministic checksums, content fingerprints and cache keys. Consider input predictability, confidentiality and whether authenticity is required. A checksum alone cannot authenticate an untrusted file. Document the rationale before closing any warning.

## Compare runs

Record language, inclusion rules, files, lines, unique operations, report status, duration, output size and error stage. Use current-run counts separately from cumulative service counters. Keep one row per run.

| Measure | Calculation |
|---|---|
| Source coverage | Unique processed eligible files / unique eligible files in the agreed scope |
| Dependency share | Calls attributed to dependencies / all attributed calls |
| False discovery proportion | Confirmed false positives / reviewed findings with a final disposition |

Report numerator and denominator. Use N/A for zero denominators. For example, a synthetic scan that processes 8 of 10 eligible files covers 80% of that file set. It says nothing about the two unprocessed files or unsupported languages.

## Follow-up work

1. Review owned source separately from deployed dependencies. Reconcile Python lockfiles and installed packages with Node.js manifests, lockfiles and shipped modules. Compare SBOM and CBOM records, including transitive and native components. Keep excluded dependencies in the assessment backlog.
2. Validate any Data Loader or [QSCM](../qscm/README.md) path against the installed versions before transferring data. Include asset owner, evidence date, scope, missing sources and review status. Keep a manual mapping if compatibility is unknown.
3. Before CI adoption, test a known positive fixture, an empty scope and a failed report. Require successful completion and meaningful coverage before accepting a run.
4. Evaluate FIPS 140-3 separately. Confirm applicable module validation and operating conditions. No compliance determination is made here.
