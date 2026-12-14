
from flask import Blueprint, request, jsonify

from qiskit import QuantumCircuit
from qiskit.quantum_info import (
    Statevector,
    partial_trace,
    entropy
)

playground = Blueprint("playground", __name__)

SINGLE_GATES = {"H", "X", "Y", "Z", "S", "T"}
DOUBLE_GATES = {"CX", "CZ"}


@playground.post("/api/simulate")
def simulate():

    payload = request.get_json(silent=True)

    if not isinstance(payload, dict):
        return jsonify({"error": "Invalid request."}), 400

    operations = payload.get("operations", [])

    if not isinstance(operations, list) or len(operations) > 24:
        return jsonify({
            "error": "A maximum of 24 gates is allowed."
        }), 400

    circuit = QuantumCircuit(2)

    for operation in operations:

        if not isinstance(operation, dict):
            return jsonify({"error": "Invalid operation."}), 400

        gate = operation.get("gate")
        qubit = operation.get("qubit")

        if not isinstance(gate, str):
            return jsonify({"error": "Invalid gate."}), 400

        if type(qubit) is not int or qubit not in [0, 1]:
            return jsonify({
                "error": "Invalid qubit."
            }), 400

        if gate in SINGLE_GATES:

            getattr(circuit, gate.lower())(qubit)

        elif gate in DOUBLE_GATES:

            target = 1 - qubit

            getattr(circuit, gate.lower())(
                qubit, target
            )

        else:
            return jsonify({
                "error": "Unsupported quantum gate."
            }), 400

    # Simulate the final quantum state
    state = Statevector.from_instruction(circuit)

    probabilities = state.probabilities()

    outcomes = []

    for index in range(4):

        amplitude = state.data[index]

        outcomes.append({
            "state": format(index, "02b"),
            "probability": float(probabilities[index]),
            "real": float(amplitude.real),
            "imaginary": float(amplitude.imag)
        })

    # Calculate entanglement entropy
    reduced_state = partial_trace(state, [1])

    entanglement = float(
        entropy(reduced_state, base=2)
    )

    entanglement = max(0.0, min(1.0, entanglement))

    return jsonify({
        "qubits": 2,
        "total_gates": circuit.size(),
        "depth": circuit.depth(),
        "circuit": str(circuit.draw(output="text")),
        "outcomes": outcomes,
        "entanglement_entropy": entanglement,
        "simulator": "Qiskit exact statevector"
    })
