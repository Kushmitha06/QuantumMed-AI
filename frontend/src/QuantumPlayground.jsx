
import { useState } from "react";
import {
  Atom, Play, RotateCcw, Undo2
} from "lucide-react";

const API = "http://127.0.0.1:5001/api";

const gates = [
  ["H", "Hadamard"],
  ["X", "Bit flip"],
  ["Y", "Pauli Y"],
  ["Z", "Phase flip"],
  ["S", "Phase gate"],
  ["T", "Pi/4 phase"],
  ["CX", "Controlled NOT"],
  ["CZ", "Controlled Z"]
];

const presets = {
  "Bell State": [
    { gate: "H", qubit: 0 },
    { gate: "CX", qubit: 0 }
  ],
  "Superposition": [
    { gate: "H", qubit: 0 },
    { gate: "H", qubit: 1 }
  ],
  "Interference": [
    { gate: "H", qubit: 0 },
    { gate: "Z", qubit: 0 },
    { gate: "H", qubit: 0 }
  ],
  "Bit Flip": [
    { gate: "X", qubit: 0 }
  ]
};

export default function QuantumPlayground() {

  const [operations, setOperations] = useState([]);
  const [qubit, setQubit] = useState(0);
  const [result, setResult] = useState(null);
  const [running, setRunning] = useState(false);
  const [error, setError] = useState("");

  function updateOperations(next) {
    setOperations(next);
    setResult(null);
    setError("");
  }

  function addGate(gate) {
    if (operations.length >= 24) return;

    updateOperations([
      ...operations,
      { gate, qubit }
    ]);
  }

  async function simulate() {

    setRunning(true);
    setError("");
    setResult(null);

    try {

      const response = await fetch(`${API}/simulate`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ operations })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Simulation failed.");
      }

      setResult(data);

    } catch (err) {

      setError(err.message);

    } finally {

      setRunning(false);

    }
  }

  return (
    <section className="panel quantum-playground">

      <div className="playground-heading">
        <div className="stat-icon teal">
          <Atom />
        </div>
        <div>
          <h3>Quantum Circuit Playground</h3>
          <p className="muted">
            Build and simulate your own two-qubit quantum circuit.
          </p>
        </div>
      </div>

      <div className="playground-label">
        EXPERIMENT PRESETS
      </div>

      <div className="playground-presets">
        {Object.entries(presets).map(([name, items]) => (
          <button
            key={name}
            disabled={running}
            onClick={() => updateOperations([...items])}
          >
            {name}
          </button>
        ))}
      </div>

      <div className="playground-label">
        SELECT QUBIT
      </div>

      <div className="qubit-selector">
        {[0, 1].map(q => (
          <button
            key={q}
            disabled={running}
            className={qubit === q ? "selected" : ""}
            aria-pressed={qubit === q}
            onClick={() => setQubit(q)}
          >
            Qubit {q}
          </button>
        ))}
      </div>

      <div className="playground-label">
        AVAILABLE QUANTUM GATES
      </div>

      <div className="gate-palette">
        {gates.map(([gate, description]) => (
          <button
            key={gate}
            disabled={running || operations.length >= 24}
            onClick={() => addGate(gate)}
            title={description}
          >
            <strong>{gate}</strong>
            <small>{description}</small>
          </button>
        ))}
      </div>

      <div className="playground-label">
        CIRCUIT OPERATIONS — {operations.length}/24
      </div>

      <div className="operation-list">

        {operations.length === 0 && (
          <p className="muted">
            Select gates to build your circuit.
            Both qubits begin in the zero state.
          </p>
        )}

        {operations.map((operation, index) => (
          <div className="operation-chip" key={index}>
            <small>{index + 1}</small>
            <strong>{operation.gate}</strong>
            <span>
              {["CX", "CZ"].includes(operation.gate)
                ? `q${operation.qubit} → q${1 - operation.qubit}`
                : `q${operation.qubit}`}
            </span>
          </div>
        ))}
      </div>

      <div className="playground-actions">

        <button
          className="primary-button"
          disabled={running}
          onClick={simulate}
        >
          <Play size={17} />
          {running ? "Simulating..." : "Run simulation"}
        </button>

        <button
          className="secondary-button"
          disabled={running || !operations.length}
          onClick={() =>
            updateOperations(operations.slice(0, -1))
          }
        >
          <Undo2 size={17} /> Undo
        </button>

        <button
          className="secondary-button"
          disabled={running}
          onClick={() => updateOperations([])}
        >
          <RotateCcw size={17} /> Reset
        </button>

      </div>

      {error && (
        <p role="alert" className="note">
          {error}
        </p>
      )}

      {result && (
        <div className="simulation-results" aria-live="polite">

          <div className="playground-label">
            GENERATED QUANTUM CIRCUIT
          </div>

          <pre className="circuit-output">
            {result.circuit}
          </pre>

          <div className="simulation-stats">
            <div>
              <small>Qubits</small>
              <strong>{result.qubits}</strong>
            </div>
            <div>
              <small>Total gates</small>
              <strong>{result.total_gates}</strong>
            </div>
            <div>
              <small>Circuit depth</small>
              <strong>{result.depth}</strong>
            </div>
            <div>
              <small>Entanglement entropy</small>
              <strong>
                {result.entanglement_entropy.toFixed(3)}
              </strong>
            </div>
          </div>

          <h3>Measurement Probabilities</h3>

          {result.outcomes.map(item => (
            <div className="probability-row" key={item.state}>
              <strong>|{item.state}⟩</strong>

              <div className="bar-track">
                <div
                  className="bar-fill quantum"
                  style={{
                    width: `${item.probability * 100}%`
                  }}
                />
              </div>

              <span>
                {(item.probability * 100).toFixed(2)}%
              </span>
            </div>
          ))}

          <h3>Quantum State Amplitudes</h3>

          <div className="amplitude-grid">
            {result.outcomes.map(item => (
              <div key={item.state}>
                <small>|{item.state}⟩</small>
                <strong>
                  {item.real.toFixed(4)}
                  {item.imaginary < 0 ? " − " : " + "}
                  {Math.abs(item.imaginary).toFixed(4)}i
                </strong>
              </div>
            ))}
          </div>

          <p className="note">
            Entanglement entropy ranges from 0 for a
            separable pure state to 1 bit for a maximally
            entangled two-qubit pure state.
            Basis labels use Qiskit's q1 q0 ordering.
          </p>

          <p className="muted">
            Simulation engine: {result.simulator}
          </p>

        </div>
      )}

    </section>
  );
}
