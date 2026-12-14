
import { useEffect, useState } from "react";
import {
  Atom, LayoutDashboard, Database, FlaskConical,
  Activity, BarChart3, Cpu, Layers, ShieldCheck,
  ArrowRight, RefreshCw, CheckCircle2, XCircle,
  GitBranch, Clock, Info, Menu
} from "lucide-react";

import "./App.css";
import QuantumPlayground from "./QuantumPlayground";
import ResearchAbout from "./ResearchAbout";

const API = "http://127.0.0.1:5001/api";

const navigation = [
  { name: "Overview", icon: LayoutDashboard },
  { name: "Dataset Explorer", icon: Database },
  { name: "Quantum Laboratory", icon: Atom },
  { name: "Live Classification", icon: Activity },
  { name: "Research Analytics", icon: BarChart3 },
  { name: "About", icon: Info }
];

const percent = value => `${(value * 100).toFixed(2)}%`;

async function request(path) {
  const response = await fetch(`${API}${path}`);
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }
  return response.json();
}

function StatCard({ title, value, description, icon: Icon, color }) {
  return (
    <div className="stat-card">
      <div className={`stat-icon ${color}`}>
        <Icon size={21} />
      </div>
      <span className="muted">{title}</span>
      <h2>{value}</h2>
      <small>{description}</small>
    </div>
  );
}

function Panel({ title, subtitle, children }) {
  return (
    <section className="panel">
      <h3>{title}</h3>
      {subtitle && <p className="muted">{subtitle}</p>}
      {children}
    </section>
  );
}

function ResearchImage({ category, filename, title }) {
  return (
    <figure className="research-image">
      <a
        href={`${API}/assets/${category}/${filename}`}
        target="_blank"
        rel="noreferrer"
      >
        <img
          src={`${API}/assets/${category}/${filename}`}
          alt={title}
          loading="lazy"
        />
      </a>
      <figcaption>{title}</figcaption>
    </figure>
  );
}

function Performance({ summary }) {
  const metrics = [
    ["Accuracy", "accuracy"],
    ["Precision", "precision"],
    ["Recall", "recall"],
    ["F1 Score", "f1_score"],
    ["ROC AUC", "roc_auc"]
  ];

  return (
    <div className="performance">
      <div className="legend">
        <span><i className="blue-dot" /> Classical SVM</span>
        <span><i className="purple-dot" /> Quantum SVM</span>
      </div>
      {metrics.map(([label, key]) => (
        <div className="metric" key={key}>
          <strong>{label}</strong>
          {["classical", "quantum"].map(model => (
            <div className="bar-row" key={model}>
              <div className="bar-track">
                <div
                  className={`bar-fill ${model}`}
                  style={{
                    width: `${summary[model][key] * 100}%`
                  }}
                />
              </div>
              <span>{percent(summary[model][key])}</span>
            </div>
          ))}
        </div>
      ))}
    </div>
  );
}

function App() {
  const [page, setPage] = useState("Overview");
  const [summary, setSummary] = useState(null);
  const [dataset, setDataset] = useState(null);
  const [samples, setSamples] = useState([]);
  const [health, setHealth] = useState(null);
  const [sampleId, setSampleId] = useState("0");
  const [prediction, setPrediction] = useState(null);
  const [predicting, setPredicting] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [predictionError, setPredictionError] = useState("");
  const [menuOpen, setMenuOpen] = useState(false);

  async function loadData() {
    setLoading(true);
    setError("");

    try {
      const [s, d, list, h] = await Promise.all([
        request("/summary"),
        request("/dataset"),
        request("/samples"),
        request("/health")
      ]);

      setSummary(s);
      setDataset(d);
      setSamples(list.samples);
      setHealth(h);
    } catch {
      setError(
        "Cannot connect to Flask. Make sure the backend is running on port 5001."
      );
      setHealth(null);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadData();
  }, []);

  function navigate(name) {
    setPage(name);
    setMenuOpen(false);
    window.scrollTo(0, 0);
  }

  async function runPrediction() {
    setPredicting(true);
    setPrediction(null);
    setPredictionError("");

    try {
      const result = await request(`/predict/${sampleId}`);
      setPrediction(result);
    } catch {
      setPredictionError("Classification failed. Check the Flask server and try again.");
    } finally {
      setPredicting(false);
    }
  }

  const quantum = summary?.quantum;

  return (
    <div className="app-shell">

      <aside className={`sidebar ${menuOpen ? "open" : ""}`}>
        <div className="brand">
          <div className="brand-icon"><Atom size={29} /></div>
          <div>
            <strong>QuantumMed<span> AI</span></strong>
            <small>QUANTUM RESEARCH LAB</small>
          </div>
        </div>

        <div className="nav-heading">WORKSPACE</div>

        <nav aria-label="Main navigation">
          {navigation.map(({ name, icon: Icon }) => (
            <button
              key={name}
              className={`nav-item ${page === name ? "active" : ""}`}
              aria-current={page === name ? "page" : undefined}
              onClick={() => navigate(name)}
            >
              <Icon size={19} />
              {name}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="system-box">
            <span className={health ? "online-dot" : "offline-dot"} />
            {health ? "System operational" : "Backend disconnected"}
            <small>Local quantum simulation</small>
          </div>
          <p>IBM SkillsBuild · 1M1B Internship</p>
          <small>Quantum Computing Project</small>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div className="topbar-left">
            <button
              className="menu-button"
              aria-label="Toggle navigation"
              onClick={() => setMenuOpen(!menuOpen)}
            >
              <Menu />
            </button>
            <span>Workspace / {page}</span>
          </div>
          <div className="research-tag">
            <FlaskConical size={15} /> Research Mode
          </div>
        </header>

        {loading ? (
          <div className="empty-state">
            <RefreshCw className="spin" size={32} />
            <h2>Loading research platform...</h2>
          </div>
        ) : error ? (
          <div className="empty-state">
            <XCircle size={36} />
            <h2>Connection unavailable</h2>
            <p>{error}</p>
            <button className="primary-button" onClick={loadData}>
              <RefreshCw size={17} /> Retry connection
            </button>
          </div>
        ) : (
          <>
            {page === "Overview" && (
              <>
                <section className="hero">
                  <div className="hero-content">
                    <div className="eyebrow">RESEARCH STUDY / 001 — QUANTUM ML</div>
                    <h1>Computing beyond<br />the classical.</h1>
                    <p>
                      A hybrid quantum-classical research platform
                      investigating quantum machine learning for breast
                      cancer dataset classification.
                    </p>
                    <button
                      className="primary-button"
                      onClick={() => navigate("Live Classification")}
                    >
                      Run an experiment <ArrowRight size={18} />
                    </button>
                  </div>
                  <Atom className="hero-atom" size={210} strokeWidth={0.7} />
                </section>

                <div className="stats-grid">
                  <StatCard title="Classical Accuracy"
                    value={percent(summary.classical.accuracy)}
                    description="RBF Support Vector Machine"
                    icon={Cpu} color="blue" />
                  <StatCard title="Quantum Accuracy"
                    value={percent(quantum.accuracy)}
                    description="Quantum fidelity kernel"
                    icon={Atom} color="purple" />
                  <StatCard title="Dataset Samples"
                    value={dataset.total_samples}
                    description={`${dataset.testing_samples} held-out test samples`}
                    icon={Database} color="teal" />
                  <StatCard title="Quantum Qubits"
                    value={quantum.qubits}
                    description={`${quantum.total_gates} quantum gates`}
                    icon={Layers} color="amber" />
                </div>

                <div className="two-column">
                  <Panel title="Experimental Benchmarks"
                    subtitle="Comparison on the same held-out test dataset">
                    <Performance summary={summary} />
                  </Panel>

                  <Panel title="Research Findings"
                    subtitle="Results from our comparative experiment">
                    <div className="finding">
                      <span>Higher accuracy model</span>
                      <h2>{summary.best_accuracy_model}</h2>
                      <p className="muted">
                        Accuracy difference:{" "}
                        {summary.accuracy_difference_percentage_points.toFixed(2)}
                        {" "}percentage points
                      </p>
                    </div>
                    <div className="finding-list">
                      <div>Both models correct
                        <strong>{summary.prediction_comparison.both_correct}</strong>
                      </div>
                      <div>Only classical correct
                        <strong>{summary.prediction_comparison.classical_only_correct}</strong>
                      </div>
                      <div>Only quantum correct
                        <strong>{summary.prediction_comparison.quantum_only_correct}</strong>
                      </div>
                      <div>Both models incorrect
                        <strong>{summary.prediction_comparison.both_wrong}</strong>
                      </div>
                    </div>
                    <p className="note">
                      This experiment does not establish quantum advantage.
                    </p>
                  </Panel>
                </div>
              </>
            )}

            {page === "Dataset Explorer" && (
              <>
                <div className="page-heading">
                  <div className="eyebrow">DATA ENGINEERING</div>
                  <h1>Dataset Explorer</h1>
                  <p>{dataset.name}</p>
                </div>

                <div className="stats-grid">
                  <StatCard title="Total Samples"
                    value={dataset.total_samples}
                    description="Public research dataset"
                    icon={Database} color="blue" />
                  <StatCard title="Original Features"
                    value={dataset.original_features}
                    description="Numerical measurements"
                    icon={Layers} color="purple" />
                  <StatCard title="PCA Components"
                    value={dataset.processed_features}
                    description="Quantum-compatible features"
                    icon={GitBranch} color="teal" />
                  <StatCard title="Explained Variance"
                    value={percent(dataset.explained_variance)}
                    description="Retained standardized variance"
                    icon={BarChart3} color="amber" />
                </div>

                <div className="two-column">
                  <Panel title="Class Distribution">
                    <div className="distribution">
                      <div className="donut" style={{
                        background: `conic-gradient(#23455e 0 ${
                          dataset.benign_samples / dataset.total_samples * 100
                        }%, #159e8c 0 100%)`
                      }}>
                        <div>
                          <strong>{dataset.total_samples}</strong>
                          <small>Samples</small>
                        </div>
                      </div>
                      <div className="finding-list">
                        <div>Benign <strong>{dataset.benign_samples}</strong></div>
                        <div>Malignant <strong>{dataset.malignant_samples}</strong></div>
                        <div>Missing values <strong>{dataset.missing_values}</strong></div>
                      </div>
                    </div>
                  </Panel>

                  <Panel title="Preprocessing Pipeline">
                    <div className="pipeline">
                      {[
                        "Original dataset — 30 features",
                        "Stratified 80:20 train-test split",
                        "Standardization",
                        "PCA dimensionality reduction",
                        "Scaling into the range 0 to π",
                        "Four quantum-compatible components"
                      ].map((item, i) => (
                        <div key={item}><span>{i + 1}</span>{item}</div>
                      ))}
                    </div>
                    <p className="note">
                      Transformations are fitted only on training data.
                    </p>
                  </Panel>
                </div>

                <Panel title="Feature Directory"
                  subtitle="All original numerical measurements">
                  <div className="feature-grid">
                    {dataset.feature_names.map((feature, i) => (
                      <div className="feature" key={feature}>
                        <span>{String(i + 1).padStart(2, "0")}</span>
                        {feature}
                      </div>
                    ))}
                  </div>
                </Panel>
              </>
            )}

            {page === "Quantum Laboratory" && (
              <>
                <div className="page-heading">
                  <div className="eyebrow">QUANTUM RESEARCH</div>
                  <h1>Quantum Laboratory</h1>
                  <p>Explore our simulated quantum circuits and fidelity kernel.</p>
                </div>

                <div className="stats-grid">
                  <StatCard title="Qubits" value={quantum.qubits}
                    description="Quantum state encoding"
                    icon={Atom} color="purple" />
                  <StatCard title="Circuit Depth" value={quantum.circuit_depth}
                    description="Sequential circuit layers"
                    icon={Layers} color="blue" />
                  <StatCard title="Total Gates" value={quantum.total_gates}
                    description="Quantum operations"
                    icon={GitBranch} color="teal" />
                  <StatCard title="Repetitions" value={quantum.repetitions}
                    description={`${quantum.entanglement} entanglement`}
                    icon={RefreshCw} color="amber" />
                </div>
<QuantumPlayground />
                <Panel title="ZZ Quantum Feature Map"
                  subtitle="Actual parameterized circuit used by our quantum model">
                  <ResearchImage category="circuits"
                    filename="quantum_feature_map.png"
                    title="Four-qubit ZZ feature map" />
                </Panel>

                <div className="two-column">
                  <Panel title="Gate Distribution">
                    {Object.entries(quantum.gate_distribution).map(([gate, count]) => (
                      <div className="gate-row" key={gate}>
                        <div><strong>{gate.toUpperCase()} gate</strong>
                          <span>{count} operations</span></div>
                        <div className="bar-track">
                          <div className="bar-fill quantum" style={{
                            width: `${count / quantum.total_gates * 100}%`
                          }} />
                        </div>
                      </div>
                    ))}
                    <p className="note">Simulator: {quantum.simulator}</p>
                  </Panel>
                  <Panel title="Bell State Demonstration">
                    <ResearchImage category="circuits"
                      filename="first_quantum_circuit.png"
                      title="Hadamard and CNOT entanglement circuit" />
                    <p className="muted">00: 50% probability · 11: 50% probability</p>
                  </Panel>
                </div>

                <Panel title="Quantum Fidelity Kernel"
                  subtitle="Quantum-state similarities between training samples">
                  <ResearchImage category="graphs"
                    filename="quantum_kernel_heatmap.png"
                    title="Quantum training kernel matrix" />
                </Panel>
              </>
            )}

            {page === "Live Classification" && (
              <>
                <div className="page-heading">
                  <div className="eyebrow">INTERACTIVE EXPERIMENT</div>
                  <h1>Live Classification</h1>
                  <p>Run both trained models on held-out research samples.</p>
                </div>

                <Panel title="Configure Experiment"
                  subtitle="Select an existing sample from the test dataset.">
                  <label htmlFor="sample">Research test sample</label>
                  <div className="experiment-controls">
                    <select
                      id="sample"
                      value={sampleId}
                      disabled={predicting}
                      onChange={e => {
                        setSampleId(e.target.value);
                        setPrediction(null);
                        setPredictionError("");
                      }}
                    >
                      {samples.map(sample => (
                        <option key={sample.id} value={sample.id}>
                          {sample.name}
                        </option>
                      ))}
                    </select>
                    <button className="primary-button"
                      disabled={predicting}
                      onClick={runPrediction}>
                      {predicting
                        ? <RefreshCw className="spin" size={18} />
                        : <Atom size={19} />}
                      {predicting ? "Computing..." : "Run classification"}
                    </button>
                  </div>
                  <p className="note">
                    The quantum fidelity kernel is calculated live using Qiskit.
                  </p>
                </Panel>

                {predictionError && <p role="alert" className="note">{predictionError}</p>}

                {!prediction && !predicting && (
                  <div className="empty-state">
                    <FlaskConical size={42} />
                    <h2>Ready to experiment</h2>
                    <p>Select a sample and run classification to see the results.</p>
                  </div>
                )}

                {prediction && (
                  <>
                    <Panel title={prediction.sample_name}>
                      <p className="muted">Actual dataset label</p>
                      <h2>{prediction.actual_class}</h2>
                    </Panel>

                    <div className="two-column">
                      {["classical", "quantum"].map(model => (
                        <div className="panel prediction-card" key={model}>
                          <div className={`stat-icon ${model === "classical" ? "blue" : "purple"}`}>
                            {model === "classical" ? <Cpu /> : <Atom />}
                          </div>
                          <h3>{model === "classical" ? "Classical SVM" : "Quantum SVM"}</h3>
                          <span className="muted">Predicted class</span>
                          <h2>{prediction[model].prediction}</h2>
                          <div className={prediction[model].correct ? "correct" : "incorrect"}>
                            {prediction[model].correct
                              ? <CheckCircle2 size={18} />
                              : <XCircle size={18} />}
                            {prediction[model].correct ? "Correct classification" : "Incorrect classification"}
                          </div>
                          <p className="muted">
                            <Clock size={14} />{" "}
                            {prediction[model].prediction_time_ms.toFixed(3)} ms
                            {" "}live execution time
                          </p>
                        </div>
                      ))}
                    </div>

                    <div className="two-column">
                      <Panel title="Encoded Quantum Features">
                        {prediction.processed_features.map((value, i) => (
                          <div className="gate-row" key={i}>
                            <div><strong>Qubit {i}</strong><span>{value.toFixed(4)} rad</span></div>
                            <div className="bar-track">
                              <div className="bar-fill quantum"
                                style={{ width: `${value / Math.PI * 100}%` }} />
                            </div>
                          </div>
                        ))}
                      </Panel>

                      <Panel title="Live Kernel Statistics">
                        <div className="finding-list">
                          <div>Mean fidelity
                            <strong>{prediction.quantum.kernel_mean.toFixed(5)}</strong>
                          </div>
                          <div>Minimum fidelity
                            <strong>{prediction.quantum.kernel_min.toFixed(5)}</strong>
                          </div>
                          <div>Maximum fidelity
                            <strong>{prediction.quantum.kernel_max.toFixed(5)}</strong>
                          </div>
                        </div>
                      </Panel>
                    </div>

                    <Panel title="Original Sample Measurements">
                      <div className="feature-grid">
                        {Object.entries(prediction.measurements).map(([name, value]) => (
                          <div className="feature measurement" key={name}>
                            {name}<strong>{Number(value.toPrecision(6))}</strong>
                          </div>
                        ))}
                      </div>
                    </Panel>
                  </>
                )}
              </>
            )}

            {page === "Research Analytics" && (
              <>
                <div className="page-heading">
                  <div className="eyebrow">EXPERIMENTAL EVALUATION</div>
                  <h1>Research Analytics</h1>
                  <p>Comparative performance and mathematical validation.</p>
                </div>

                <Panel title="Experimental Benchmarks">
                  <Performance summary={summary} />
                </Panel>

                <div className="two-column">
                  <Panel title="Classification Performance">
                    <ResearchImage category="graphs"
                      filename="performance_comparison.png"
                      title="Classical vs quantum performance" />
                  </Panel>
                  <Panel title="Computational Performance">
                    <ResearchImage category="graphs"
                      filename="execution_time_comparison.png"
                      title="Local execution time comparison — log scale" />
                  </Panel>
                </div>

                <Panel title="Confusion Matrix Comparison">
                  <ResearchImage category="graphs"
                    filename="confusion_matrix_comparison.png"
                    title="Actual and predicted class comparison" />
                </Panel>

                <Panel title="Quantum Kernel Validation"
                  subtitle="Mathematical integrity checks">
                  <div className="validation-list">
                    {Object.entries(summary.kernel_validation)
                      .filter(([key]) => key !== "minimum_eigenvalue")
                      .map(([key, passed]) => (
                        <div key={key}>
                          {passed
                            ? <CheckCircle2 color="#087f78" />
                            : <XCircle color="#be123c" />}
                          <span>{key.replaceAll("_", " ")}</span>
                          <strong>{passed ? "Passed" : "Failed"}</strong>
                        </div>
                      ))}
                  </div>
                  <p className="note">
                    Minimum eigenvalue:{" "}
                    {summary.kernel_validation.minimum_eigenvalue.toExponential(4)}
                  </p>
                </Panel>

                <Panel title="Research Limitations">
                  <p className="muted">
                    This study uses a small public dataset, four PCA components,
                    one train-test split, and exact statevector simulation.
                    Results do not establish clinical validity or quantum
                    computational advantage. Physical quantum hardware may
                    introduce noise and additional execution overhead.
                  </p>
                </Panel>
              </>
            )}
{page === "About" && (
  <ResearchAbout summary={summary} />
)}
            <footer className="footer">
              <ShieldCheck size={21} />
              <div>
                <strong>Educational Research Only</strong>
                <p>Not intended for clinical diagnosis or medical decisions.</p>
              </div>
              <Info size={18} />
            </footer>
          </>
        )}
      </main>
    </div>
  );
}

export default App;
