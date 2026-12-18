# IBM Quantum Safe Explorer 2.x on macOS

This lab uses only the synthetic Python fixture. It includes no IBM binaries, licenses or simulated Explorer output.

## Prepare the Python example

Run from the repository root. The signature test generates a temporary in-memory key and checks both the original and a changed message.

~~~sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r labs/quantum_safe/ibm/explorer/python/requirements.txt
python -m unittest discover -s tests -v
SAMPLE="$PWD/labs/quantum_safe/ibm/explorer/python"
MODULES="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
~~~

## Install and run Explorer

1. Check [version requirements](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=quantum-safe-explorer-overview). The 2.x overview lists at least 8 CPU cores and 16 GB RAM. Check the supported macOS release, architecture and runtime prerequisites using the package documentation. Use sw_vers, uname -m, sysctl -n hw.physicalcpu and sysctl -n hw.memsize (bytes).
2. Obtain the authorized package through [Passport Advantage](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=installing-uninstalling-quantum-safe-explorer). For upgrades review removal instructions first. Without entitlement, complete the [manual review](../../../../learning/consulting/assessment.md) and record the scan as pending.
3. Extract the CLI archive outside the repository with its dependencies together. In the same terminal, change into the directory containing cli.sh. Review the license at first use and check local help before running the [IBM Python scan procedure](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=scanning-steps-python-code).

~~~sh
bash cli.sh -h
bash cli.sh -i "$SAMPLE" -l .py -da -py_module_path "$MODULES"
~~~

4. Locate the report and CBOM option for the installed version. Record tool version, processed files, scope and errors. Compare findings against RSA verification, PKCS #1 v1.5 padding and SHA-256 in signature.py. If an operation is missing, check filters, library coverage and module resolution. Save outputs outside Git.
5. Optionally install the macOS components and select Extensions → Install from VSIX in VS Code. Choose quantum-safe-explorer.vsix from the package. Open only labs/quantum_safe/ibm/explorer/python and compare results. Remove the extension and use the matching IBM uninstaller to retire the lab.

See [CLI setup](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=cli-using-quantum-safe-explorer) and [VSIX setup](https://www.ibm.com/docs/en/quantum-safe/quantum-safe-explorer/2.x?topic=installing-uninstalling-quantum-safe-explorer-visual-studio-code-extension). The licensed scan remains unverified in this lab.
