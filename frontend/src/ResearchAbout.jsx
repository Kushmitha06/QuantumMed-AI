
import { useState } from "react";
import {
  Database, Layers, Cpu, Atom,
  GitBranch, BarChart3, Monitor,
  BookOpen, Download, GraduationCap,
  ShieldCheck
} from "lucide-react";

const API = "http://127.0.0.1:5001/api";

const architecture = [
  {
    title: "Dataset Collection",
    icon: Database,
    description:
      "Load the Wisconsin Breast Cancer Diagnostic Dataset containing 569 samples and 30 numerical features."
  },
  {
    title: "Data Preprocessing",
    icon: Layers,
    description:
      "Perform stratified splitting, standardization, PCA dimensionality reduction and feature scaling. Fit preprocessing only on training data."
  },
  {
    title: "Classical Machine Learning",
    icon: Cpu,
    description:
      "Train a Support Vector Machine using the classical RBF kernel on four preprocessed components."
  },
  {
    title: "Quantum Machine Learning",
    icon: Atom,
    description:
      "Encode four components using a four-qubit ZZ feature map and calculate quantum state fidelities."
  },
  {
    title: "Hybrid Classification",
    icon: GitBranch,
    description:
      "Use the quantum fidelity kernel matrix with a classical Support Vector Classifier."
  },
  {
    title: "Experimental Evaluation",
    icon: BarChart3,
    description:
      "Compare accuracy, precision, recall, F1 score, ROC AUC, confusion matrices and execution times."
  },
  {
    title: "Application Interface",
    icon: Monitor,
    description:
      "Connect saved models and research results to the React frontend through Flask REST APIs."
  }
];

const technologies = [
  ["Python", "Core programming"],
  ["Qiskit", "Quantum circuit simulation"],
  ["Qiskit Machine Learning", "Quantum fidelity kernels"],
  ["Scikit-learn", "Machine learning and PCA"],
  ["NumPy", "Numerical computation"],
  ["Pandas", "Dataset processing"],
  ["Matplotlib", "Research visualization"],
  ["Seaborn", "Statistical graphs"],
  ["Flask", "REST API development"],
  ["React", "Interactive user interface"],
  ["Vite", "Frontend development"],
  ["Joblib", "Model persistence"]
];

export default function ResearchAbout({ summary }) {

  const [activeStep, setActiveStep] = useState(0);

  const ActiveIcon = architecture[activeStep].icon;

  return (
    <>
      <div className="page-heading">
        <div className="eyebrow">
          PROJECT DOCUMENTATION
        </div>
        <h1>About the Research</h1>
        <p>
          Understanding the science, methodology and
          objectives behind QuantumMed AI.
        </p>
      </div>

      <section className="research-cover">

        <div className="eyebrow">
          ADVANCED QUANTUM COMPUTING PROJECT
        </div>

        <BookOpen size={35} />

        <h1>QuantumMed AI</h1>

        <h2>
          Hybrid Quantum-Classical Machine Learning
          for Breast Cancer Classification
        </h2>

        <p>
          A comparative study of classical and quantum
          kernel-based machine learning approaches
          using a public biomedical research dataset.
        </p>

        <div className="research-programme">
          <GraduationCap size={23} />
          IBM SkillsBuild and 1M1B
          Quantum Computing Virtual Internship
        </div>

      </section>

      <section className="panel">

        <h3>Research Objective</h3>

        <p className="muted">
          The objective of this project is to investigate
          how quantum feature encoding and quantum
          fidelity kernels can be integrated with
          classical machine learning algorithms, and
          evaluate their performance against a
          conventional classical baseline.
        </p>

        <div className="research-objectives">

          {[
            "Implement quantum feature encoding",
            "Develop a hybrid quantum-classical classifier",
            "Compare classical and quantum performance",
            "Validate quantum kernel properties",
            "Demonstrate fundamental quantum principles",
            "Build an interactive research platform"
          ].map((objective, i) => (
            <div key={objective}>
              <span>0{i + 1}</span>
              {objective}
            </div>
          ))}

        </div>

      </section>

      <section className="panel">

        <h3>Interactive System Architecture</h3>

        <p className="muted">
          Select a stage to understand how the
          application processes and analyzes information.
        </p>

        <div className="architecture-layout">

          <div className="architecture-navigation">

            {architecture.map((step, index) => {

              const Icon = step.icon;

              return (
                <button
                  key={step.title}
                  className={
                    activeStep === index
                      ? "architecture-step selected"
                      : "architecture-step"
                  }
                  aria-pressed={activeStep === index}
                  onClick={() => setActiveStep(index)}
                >
                  <span>0{index + 1}</span>
                  <Icon size={19} />
                  {step.title}
                </button>
              );

            })}

          </div>

          <div className="architecture-detail">

            <ActiveIcon size={45} />

            <div className="eyebrow">
              STAGE 0{activeStep + 1}
            </div>

            <h2>{architecture[activeStep].title}</h2>

            <p>
              {architecture[activeStep].description}
            </p>

          </div>

        </div>

      </section>

      <section className="panel">

        <h3>Technology Stack</h3>

        <div className="technology-grid">

          {technologies.map(([name, purpose]) => (
            <div key={name}>
              <strong>{name}</strong>
              <small>{purpose}</small>
            </div>
          ))}

        </div>

      </section>

      <section className="panel">

        <h3>Research Conclusion</h3>

        <div className="research-conclusion">

          <div>
            <small>Classical SVM Accuracy</small>
            <strong>
              {(summary.classical.accuracy * 100).toFixed(2)}%
            </strong>
          </div>

          <div>
            <small>Quantum SVM Accuracy</small>
            <strong>
              {(summary.quantum.accuracy * 100).toFixed(2)}%
            </strong>
          </div>

        </div>

        <p className="muted">
          The {summary.best_accuracy_model} achieved the
          higher accuracy in this experiment.
          The accuracy difference was{" "}
          {summary.accuracy_difference_percentage_points.toFixed(2)}
          {" "}percentage points.
        </p>

        <p className="note">
          The experiment demonstrates a functioning
          hybrid quantum-classical machine learning
          pipeline. However, the results do not
          establish quantum computational advantage
          or clinical validity.
        </p>

        <a
          className="primary-button research-download"
          href={`${API}/download/comparison`}
        >
          <Download size={18} />
          Download Research Results
        </a>

      </section>

      <section className="panel">

        <h3>Future Scope</h3>

        <div className="research-objectives">

          {[
            "Execution on physical quantum hardware",
            "Quantum circuit noise analysis",
            "Alternative quantum feature maps",
            "Variational quantum classifiers",
            "Cross-validation and larger datasets",
            "Training-only hyperparameter optimization"
          ].map((item, i) => (
            <div key={item}>
              <span>0{i + 1}</span>
              {item}
            </div>
          ))}

        </div>

      </section>

      <section className="panel">

        <h3>Research References</h3>

        <div className="reference-links">

          <a href="https://quantum.cloud.ibm.com/docs"
            target="_blank" rel="noreferrer">
            IBM Quantum Documentation ↗
          </a>

          <a href="https://qiskit-community.github.io/qiskit-machine-learning/"
            target="_blank" rel="noreferrer">
            Qiskit Machine Learning ↗
          </a>

          <a href="https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html"
            target="_blank" rel="noreferrer">
            Scikit-learn Breast Cancer Dataset ↗
          </a>

          <a href="https://doi.org/10.1038/s41586-019-0980-2"
            target="_blank" rel="noreferrer">
            Supervised Learning with Quantum-Enhanced
            Feature Spaces ↗
          </a>

        </div>

        <p className="note">
          <ShieldCheck size={16} />
          {" "}Developed for educational and research
          purposes only.
        </p>

      </section>

    </>
  );
}
