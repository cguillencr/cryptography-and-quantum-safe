# IBM Quantum Safe Explorer 2.x on macOS

This lab uses a synthetic Python fixture. It includes no IBM binaries, licenses or simulated Explorer output.

## Lab guide

| Step | What to verify |
|---|---|
| [1. Prepare the fixture](#prepare-the-python-example) | Validate [Python signature verification](python/signature.py) locally. |
| [2. Install Explorer](#install-and-run-explorer) | Confirm entitlement, active service and extension version. |
| [3. Run API discovery](discovery.md) | Select a language, configure filters and inspect VS Code results. |
| [4. Evaluate Bob](bob.md) | Separate installation, authentication, invocation and report review. |
| [5. Review results](results.md) | Verify coverage, interpret findings and prepare the [QSCM handoff](../qscm/README.md). |

[IBM Explorer documentation](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x) · [Product overview](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=quantum-safe-explorer-overview) · [Release notes](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=whats-new)

Use the Python example without a product license to establish what the source does. To run Explorer itself, use an authorized installation. Source discovery covers supported calls in the selected files. Review network endpoints, certificate stores and managed identity services separately.

## Prepare the Python example

Run from the repository root. The signature test generates a temporary in-memory key and checks both the original and a changed message.

~~~sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r tools-evaluations/quantum_safe/ibm/explorer/python/requirements.txt
python -m unittest discover -s tests -v
~~~

## Install and run Explorer

1. Check [version requirements](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=quantum-safe-explorer-overview). The 2.x overview lists at least 8 CPU cores and 16 GB RAM. Check the supported macOS release, architecture and runtime prerequisites using the package documentation. Use sw_vers, uname -m, sysctl -n hw.physicalcpu and sysctl -n hw.memsize (bytes).
2. Obtain the authorized package through [Passport Advantage](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=installing-uninstalling-quantum-safe-explorer). If prompted for a site number, request it from the license administrator and describe the intended use in the access request. Check the [macOS installation and upgrade instructions](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=explorer-installing-upgrading-macos) before running the authorized package installer. A download helper may have separate runtime requirements. Without entitlement, complete the [manual review](../../../../learning/consulting/assessment.md) and record the scan as pending.
3. Install the matching local service and follow the [VS Code extension instructions](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=installing-uninstalling-quantum-safe-explorer-visual-studio-code-extension). In Extensions, choose **Install from VSIX** and select the authorized Explorer package.
4. Follow the [VS Code discovery baseline](discovery.md#establish-a-baseline) with the Python fixture. Use the [results guide](results.md) to check coverage and review the inventory.
