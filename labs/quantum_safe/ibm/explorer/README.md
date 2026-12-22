# IBM Quantum Safe Explorer 2.x on macOS

This lab uses only synthetic Python and Node.js fixtures. It includes no IBM binaries, licenses or simulated Explorer output.

## Lab guide

| Step | What to verify |
|---|---|
| [1. Prepare the fixtures](#prepare-the-python-example) | Validate [Python signature verification](python/signature.py) and the [Node.js checksum](nodejs/checksum.js) locally. |
| [2. Install Explorer](#install-and-run-explorer) | Confirm entitlement, active service, CLI and extension versions. |
| [3. Run API discovery](discovery.md) | Select languages, configure filters and compare CLI with editor output. |
| [4. Evaluate Bob](bob.md) | Separate installation, authentication, invocation and report review. |
| [5. Review results](results.md) | Verify coverage, interpret findings and prepare the [QSCM handoff](../qscm/README.md). |

[IBM Explorer documentation](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x) · [Product overview](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=quantum-safe-explorer-overview) · [Release notes](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=whats-new)

Use the Python and Node.js examples without a product license to establish what the source does. To run Explorer itself, use an authorized installation. Source discovery covers supported calls in the selected files. Review network endpoints, certificate stores and managed identity services separately.

## Prepare the Python example

Run from the repository root. The signature test generates a temporary in-memory key and checks both the original and a changed message.

~~~sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r labs/quantum_safe/ibm/explorer/python/requirements.txt
python -m unittest discover -s tests -v
node labs/quantum_safe/ibm/explorer/nodejs/checksum.js
SAMPLE="$PWD/labs/quantum_safe/ibm/explorer/python"
MODULES="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
~~~

## Install and run Explorer

1. Check [version requirements](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=quantum-safe-explorer-overview). The 2.x overview lists at least 8 CPU cores and 16 GB RAM. Check the supported macOS release, architecture and runtime prerequisites using the package documentation. Use sw_vers, uname -m, sysctl -n hw.physicalcpu and sysctl -n hw.memsize (bytes).
2. Obtain the authorized package through [Passport Advantage](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=installing-uninstalling-quantum-safe-explorer). If prompted for a site number, request it from the license administrator and describe the intended use in the access request. Check the [macOS installation and upgrade instructions](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=explorer-installing-upgrading-macos) before running the authorized package installer. A download helper may have separate runtime requirements. Without entitlement, complete the [manual review](../../../../learning/consulting/assessment.md) and record the scan as pending.
3. For Python analysis, confirm the feature is supported by your build. For a first API inventory, follow the [discovery baseline](discovery.md#establish-a-baseline) instead. Extract the CLI archive outside the repository with its dependencies together. In the same terminal, change into the directory containing cli.sh. Review the license at first use and check local help before running the [IBM Python scan procedure](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=scanning-steps-python-code).

~~~sh
bash cli.sh -h
bash cli.sh -i "$SAMPLE" -l .py -da -py_module_path "$MODULES"
~~~

4. Locate the report and CBOM option for the installed version. Record tool version, processed files, scope and errors. Compare findings against RSA verification, PKCS #1 v1.5 padding and SHA-256 in signature.py. If an operation is missing, check filters, library coverage and module resolution. Save outputs outside Git.
5. Optionally install the macOS components and select Extensions → Install from VSIX in VS Code. Choose quantum-safe-explorer.vsix from the package. Open only labs/quantum_safe/ibm/explorer/python and compare results. Remove the extension and use the matching IBM uninstaller to retire the lab.

See [CLI setup](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=cli-using-quantum-safe-explorer) and [VSIX setup](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=installing-uninstalling-quantum-safe-explorer-visual-studio-code-extension). The licensed scan remains unverified in this lab.

## Discovery and Bob integration

Use the [discovery runbook](discovery.md) to check the active version, test a Node.js backend, compare dependency scopes and verify whether an optional Bob workflow actually ran. The Python command above uses analysis mode. Use the separate discovery command in the runbook for a discovery baseline.
