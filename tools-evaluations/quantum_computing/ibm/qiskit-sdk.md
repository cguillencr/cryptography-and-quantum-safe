# Qiskit SDK

Build a two-qubit circuit locally. Follow the [installation guide](https://quantum.cloud.ibm.com/docs/en/guides/install-qiskit) in an isolated Python environment.

~~~python
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

circuit = QuantumCircuit(2)
circuit.h(0)
circuit.cx(0, 1)
print(Statevector.from_instruction(circuit).probabilities_dict())
~~~

Expect approximately 0.5 each for 00 and 11 in the ideal computational basis. Explain why these probabilities alone do not demonstrate entanglement. Compare the ideal distribution with the [Runtime exercise](runtime.md).
