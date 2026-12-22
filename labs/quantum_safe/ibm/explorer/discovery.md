# Explorer discovery on macOS

Use approved software and the two synthetic targets in this lab. The steps below are an experiment plan. No licensed scan, FIPS validation or Bob-assisted run is claimed.

## Check the active components

Use the [installation guide](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=installing-uninstalling-quantum-safe-explorer) and authorized distribution channel. In Passport Advantage, request access to the entitled site through the site administrator. Download tools and scanner prerequisites are separate. Check the requirements of the selected release before installing any runtime.

Record the installed extension version, the engine version from a fresh run and the CLI package version separately. Check the port in `~/qs-explorer/server-config.properties` if present. Compare the configured server address with the active listener. A properties file alone cannot establish service health. If the configured port is 8000, inspect it locally with the first command. Check the service log in a separate terminal when available.

~~~sh
lsof -nP -iTCP:8000 -sTCP:LISTEN
tail -f "$HOME/qs-explorer/logs/qs-explorer.log"
~~~

If versions disagree, check the active editor profile and server target, then follow the release-specific upgrade procedure. [IBM release notes](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=whats-new) identify 2.3.2 as adding Node.js API discovery and Python cryptography analysis. Check current fixes before use.

## Establish a baseline

From the repository root run the checksum check. Then change to the extracted CLI directory in the same terminal, preserving the absolute sample path. Run each scan separately and retain its output outside Git before the next run.

~~~sh
SAMPLES="$PWD/labs/quantum_safe/ibm/explorer"
node "$SAMPLES/nodejs/checksum.js"
# Change to the extracted directory containing cli.sh before continuing.
bash cli.sh -h
bash cli.sh -i "$SAMPLES/nodejs" -l nodejs
bash cli.sh -i "$SAMPLES/python" -l .py
~~~

Check the [CLI syntax](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=cli-using-quantum-safe-explorer) against local help. Use discovery for this comparison. The analysis flag -da changes the experiment. Inspect the Node.js report for the crypto.createHash call and the Python report for the signature verification operation. Record any missing detection as a coverage question. The Node check verifies the fixture only.

## Editor configuration

Use [IBM's extension settings](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=configuring-quantum-safe-explorer-visual-studio-code-extension). In a dedicated test profile include nodejs in both User and Workspace settings. Save previous values before changing filters. Select API discovery and the Node.js language. Start with this isolated profile.

~~~json
{
  "qs-explorer.sourceFileExtensions": ["nodejs"]
}
~~~

- Node.js is a backend selector for .js, .mjs, .cjs, .ts, .mts and .cts. Track .tsx, .jsx and browser bundles separately. Check crypto, jsonwebtoken and node-forge against the [release matrix](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=quantum-safe-explorer-overview). A token library import does not identify a signing algorithm.
- Repeat with [".py"] for Python. For combined C and C++ coverage use [".cpp"] alone.
- Keep optional context settings out of the baseline. Check the installed extension's Settings UI for registered properties, warnings and defaults. Absence from a guide does not prove deprecation.
- For a mixed workspace use Exclude Folders Path with relative paths to generated outputs and environments. Check the effective filter in the local log. A Git ignore rule does not configure Explorer.

### Python workspace profile

Use this example only if the installed extension registers both keys. In a workspace with nested projects, confirm whether each relative path matches the intended directory. For the baseline, select only the fixture folder.

~~~json
{
  "qs-explorer.sourceFileExtensions": [".py"],
  "qs-explorer.excludedFoldersPath": [
    "venv", ".venv", "node_modules", "qs_scan_result", "qs_explorer_result"
  ]
}
~~~

For `qs-explorer.codeContextRadius` and `qs-explorer.codeContextLineLength`, check the installed settings schema and release notes before restoring old values. Deprecation is unconfirmed. Do not exclude application-owned directories merely to suppress findings.

## Evaluate Bob separately

Follow the [Bob setup and comparison guide](bob.md).

Read [IBM's Bob interface prerequisites](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=prerequisites-configuring-bob-interface-discovery-scan) for the installed release and [Bob key management](https://bob.ibm.com/docs/shell/account/api-keys). Confirm which interface and mode the release supports before configuring it.

1. Run command -v bob and bob --version in the intended execution environment. A shell installation, an extension running in an editor and a scanner invoking Bob are separate checks.
2. Confirm approved data handling, outbound destinations, permissions and billing. Use only synthetic inputs. Keep secrets outside repositories and command history. Follow the documented per-user settings for your release. Never attach a credential file to a support case.
3. Capture a baseline without assistance where supported. Repeat the same source revision, scope and scan mode with the documented integration enabled. Keep results separate.
4. Record an explicit integration status or documented invocation event without logging secret values. Compare files covered, findings, elapsed time and errors. If invocation cannot be verified, label the integration unverified. An independent review of reports by Bob is a separate workflow.

## Troubleshooting and follow-up

| Observation | Decision |
|---|---|
| No files processed | Reject the coverage claim. Check source root, language, mode and exclusions against known files. |
| HTTP 500 with intermediate reports | Mark the run incomplete. Preserve the first error and check storage, permissions and final aggregation. Repeat with one language, then change one filter at a time. |
| Completed scan | Confirm successful report retrieval, fresh output, expected files and known operations. Separate calls, files and unique uses. |
| Hash warning | Check purpose against [CWE-759](https://cwe.mitre.org/data/definitions/759.html). A deterministic checksum has different requirements from password storage. Document context before disposition. |

Keep the editor output and engine workspace private. Inspect the current run's CBOM, inventory and findings together. Missing source detections do not rule out certificates, identity providers, TLS termination or runtime configuration.

### Pending exercises

- **Dependencies.** First isolate owned source. Then inventory the deployed environment separately, including direct and transitive dependencies in venv, .venv and node_modules. Compare lockfiles, deployment artifacts and SBOMs. Where supported, scan approved dependency source separately. Account for native modules and unsupported formats manually. Link each finding to package, resolved version, runtime use and owner.
- **FIPS 140-3.** Leave compliance mode outside this baseline. Verify release-specific prerequisites, validated module scope and operating conditions separately. A scanner report does not certify the application.
