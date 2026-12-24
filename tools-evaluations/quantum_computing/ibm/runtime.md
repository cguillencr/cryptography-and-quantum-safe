# Qiskit Runtime

Plan a sampling experiment with the [local circuit](qiskit-sdk.md). Read the [IBM Quantum documentation](https://quantum.cloud.ibm.com/docs/en/guides) and identify the Sampler workflow for your installed version.

1. Choose a [compute resource](platform.md) and define a shot budget.
2. Add measurements, map the circuit to the chosen target and inspect the resulting depth.
3. Before submitting a workload, confirm authorized usage and cost. For a paper exercise use synthetic counts of 490 for 00, 490 for 11 and ten each for 01 and 10.
4. Report the fraction of mismatched outcomes (20/1000 = 2% in the example). Separate sampling variation from possible preparation or readout errors.

Record target, shots, circuit depth and result provenance. Never commit account credentials.
