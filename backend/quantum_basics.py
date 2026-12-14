
from pathlib import Path

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# Create a quantum circuit with 2 qubits
qc = QuantumCircuit(2)

# Apply Hadamard gate
qc.h(0)

# Apply Controlled-NOT gate
qc.cx(0, 1)

# Display the quantum circuit
print("\nQuantum Circuit:")
print(qc.draw())

# Simulate the quantum state
state = Statevector.from_instruction(qc)

# Display measurement probabilities
print("\nMeasurement Probabilities:")

for outcome, probability in state.probabilities_dict().items():
    print(f"{outcome}: {probability * 100:.2f}%")

# Save the quantum circuit image
output = Path(__file__).resolve().parent.parent / "results" / "circuits"
output.mkdir(parents=True, exist_ok=True)

figure = qc.draw(output="mpl")
figure.savefig(output / "first_quantum_circuit.png",
               dpi=300, bbox_inches="tight")

print("\nQuantum circuit image saved successfully!")
print("Quantum simulation completed successfully!")
