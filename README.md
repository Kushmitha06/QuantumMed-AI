
# QuantumMed AI

### Hybrid Quantum-Classical Machine Learning for Breast Cancer Classification

**Quantum Computing Virtual Internship | Independent Project | Advanced Difficulty**

**Developed by Kondapalli Kushmitha**

---

## Project Overview

QuantumMed AI is an interactive full-stack research platform that investigates the application of Quantum Machine Learning to breast cancer dataset classification.

The project compares a conventional Support Vector Machine (SVM) with a hybrid quantum-classical Support Vector Machine using quantum fidelity kernels. It integrates quantum computing, machine learning, data visualization and full-stack web development into a single research platform.

> This project is developed exclusively for educational and research purposes. It is not intended for clinical diagnosis or medical decision-making. All quantum experiments are performed using a local statevector simulator.

![QuantumMed AI Dashboard](screenshots/01_Overview.png)

---

## Project Objectives

- Understand and implement fundamental quantum computing concepts.
- Encode classical data into quantum states.
- Implement a four-qubit ZZ quantum feature map.
- Calculate quantum fidelity kernels using Qiskit.
- Develop a hybrid quantum-classical classifier.
- Compare classical and quantum machine learning performance.
- Validate quantum kernel properties.
- Build an interactive quantum circuit simulator.
- Develop a complete full-stack research application.

---

## Key Features

### 1. Overview Dashboard

- Classical and quantum model accuracy.
- Dataset statistics.
- Experimental performance comparison.
- Research findings.

### 2. Dataset Explorer

- Dataset composition and statistics.
- Benign and malignant class distribution.
- Data preprocessing pipeline.
- Principal Component Analysis.
- Original numerical features.

![Dataset Explorer](screenshots/02_Dataset_Explorer.png)

### 3. Quantum Laboratory

- Four-qubit ZZ quantum feature map.
- Quantum circuit visualization.
- Quantum gate distribution.
- Bell State demonstration.
- Quantum fidelity kernel heatmap.

![Quantum Laboratory](screenshots/03_Quantum_Laboratory.png)

### 4. Interactive Quantum Circuit Playground

- Custom two-qubit circuit construction.
- Eight supported quantum gates: H, X, Y, Z, S, T, CX and CZ.
- Up to 24 quantum gate operations.
- Live quantum statevector simulation.
- Measurement probability visualization.
- Complex quantum state amplitudes.
- Entanglement entropy calculation.
- Undo and reset functionality.
- Preconfigured quantum experiments.

![Quantum Playground](screenshots/04_Quantum_Playground.png)

### 5. Live Classification

- Select from 114 held-out test samples.
- Classical SVM predictions.
- Quantum SVM predictions.
- Actual dataset labels.
- Prediction correctness.
- Live execution time.
- Quantum fidelity statistics.

![Live Classification](screenshots/07_Live_Classification.png)

### 6. Research Analytics

- Accuracy, precision, recall and F1 score.
- ROC AUC comparison.
- Confusion matrices.
- Computational performance.
- Quantum kernel mathematical validation.

![Research Analytics](screenshots/08_Research_Analytics.png)

### 7. About the Research

- Project objectives.
- Interactive system architecture.
- Technology stack.
- Research conclusions.
- Downloadable experimental results.
- References and future scope.

---

## System Architecture

```mermaid
flowchart TD
    A[Wisconsin Breast Cancer Dataset] --> B[Stratified Train-Test Split]
    B --> C[Data Standardization]
    C --> D[PCA Dimensionality Reduction]
    D --> E[Feature Scaling]
    E --> F[Classical RBF SVM]
    E --> G[Quantum ZZ Feature Map]
    G --> H[Quantum Fidelity Kernel]
    H --> I[Quantum Kernel SVM]
    F --> J[Model Evaluation]
    I --> J
    J --> K[Flask REST API]
    L[Quantum Circuit Simulator] --> K
    K --> M[React Frontend]
    M --> N[Interactive Research Platform]
```

---

## Dataset Description

The project uses the Wisconsin Breast Cancer Diagnostic Dataset available through scikit-learn.

| Dataset Property | Value |
|---|---:|
| Total Samples | 569 |
| Benign Samples | 357 |
| Malignant Samples | 212 |
| Original Features | 30 |
| PCA Components | 4 |
| Training Samples | 455 |
| Testing Samples | 114 |
| Missing Values | 0 |
| Explained Variance | 79.32% |
| Random State | 42 |

### Data Preprocessing

The preprocessing pipeline consists of:

1. Dataset loading.
2. Binary class label mapping.
3. Stratified 80:20 train-test split.
4. Feature standardization using StandardScaler.
5. Dimensionality reduction using PCA.
6. Feature scaling between 0 and π using MinMaxScaler.

Preprocessing is fitted exclusively on training data to prevent data leakage.

---

## Quantum Computing Concepts Used

| Concept | Application |
|---|---|
| Qubits | Quantum information representation |
| Superposition | Quantum feature encoding |
| Entanglement | Multi-qubit interactions |
| Hadamard Gate | Superposition generation |
| Pauli Gates | Quantum state manipulation |
| Controlled-NOT Gate | Controlled operations and entanglement |
| Phase Gates | Quantum phase manipulation |
| Quantum Interference | Amplitude reinforcement and cancellation |
| Quantum Statevector | Quantum state representation |
| Quantum Fidelity | Similarity between quantum states |
| Quantum Kernel | Hybrid machine learning classification |
| Entanglement Entropy | Quantification of two-qubit entanglement |

---

## Machine Learning Implementation

### Classical Support Vector Machine

The classical baseline is implemented using scikit-learn's Support Vector Classifier with a Radial Basis Function kernel.

Configuration:

- Kernel: RBF
- Regularization parameter: C = 1
- Gamma: scale
- Input features: 4

### Quantum Support Vector Machine

The quantum classifier uses a four-qubit ZZ feature map to encode classical features into quantum states.

| Quantum Configuration | Value |
|---|---|
| Number of Qubits | 4 |
| Feature Map | ZZ Feature Map |
| Repetitions | 2 |
| Entanglement | Linear |
| Circuit Depth | 19 |
| Total Quantum Gates | 34 |
| Hadamard Gates | 8 |
| Controlled-NOT Gates | 12 |
| Phase Gates | 14 |
| Simulation Method | Exact Statevector |
| Kernel | FidelityStatevectorKernel |

The quantum fidelity kernel is defined as:

**K(x, y) = |⟨Φ(x)|Φ(y)⟩|²**

The quantum kernel measures similarity between encoded quantum states.

The calculated kernel matrix is subsequently supplied to a classical Support Vector Classifier using a precomputed kernel.

Training kernel dimensions: **455 × 455**

Testing kernel dimensions: **114 × 455**

---

## Experimental Results

Both classifiers were evaluated using the same held-out dataset containing 114 samples.

| Performance Metric | Classical SVM | Quantum SVM |
|---|---:|---:|
| Accuracy | **95.61%** | 85.09% |
| Precision | **97.44%** | 82.05% |
| Recall | **90.48%** | 76.19% |
| F1 Score | **93.83%** | 79.01% |
| ROC AUC | **0.9960** | 0.9157 |
| Correct Predictions | 109 | 97 |
| Incorrect Predictions | 5 | 17 |

Precision, recall and F1 score are reported for the malignant class.

### Performance Comparison

![Performance Comparison](results/graphs/performance_comparison.png)

### Confusion Matrix Comparison

![Confusion Matrix](results/graphs/confusion_matrix_comparison.png)

### Computational Performance

![Execution Time Comparison](results/graphs/execution_time_comparison.png)

### Quantum Kernel Heatmap

![Quantum Kernel Heatmap](results/graphs/quantum_kernel_heatmap.png)

### Research Findings

The classical SVM achieved approximately 10.53 percentage points higher accuracy than the quantum classifier in this experimental configuration.

Although the quantum model did not outperform the classical baseline, it successfully demonstrated the practical implementation of quantum feature encoding, quantum fidelity kernel computation and hybrid quantum-classical machine learning.

The results do not establish quantum computational advantage or clinical validity.

---

## Quantum Circuit Experiments

The interactive playground supports four predefined experiments.

| Experiment | P(00) | P(01) | P(10) | P(11) | Entanglement Entropy |
|---|---:|---:|---:|---:|---:|
| Bell State | 50% | 0% | 0% | 50% | 1.000 |
| Superposition | 25% | 25% | 25% | 25% | 0.000 |
| Interference | 0% | 100% | 0% | 0% | 0.000 |
| Bit Flip | 0% | 100% | 0% | 0% | 0.000 |

These values represent ideal statevector measurement probabilities rather than finite-shot measurement counts.

Basis labels follow Qiskit's q1 q0 ordering.

### Bell State Experiment

![Bell State](screenshots/05_Bell_State.png)

### Superposition Experiment

![Superposition](screenshots/06_Superposition.png)

---

## Technology Stack

### Quantum Computing

- IBM Qiskit
- Qiskit Machine Learning
- Statevector Simulator

### Machine Learning and Data Processing

- Python
- Scikit-learn
- NumPy
- Pandas
- Joblib

### Data Visualization

- Matplotlib
- Seaborn

### Backend Development

- Flask
- Flask-CORS
- REST API

### Frontend Development

- React.js
- Vite
- JavaScript
- CSS
- Lucide React

### Testing and Development

- Python unittest
- Flask Test Client
- Visual Studio Code
- Git
- GitHub

---

## Repository Structure

```text
QuantumMed-AI/
│
├── backend/
│   ├── __init__.py
│   ├── app.py
│   ├── quantum_basics.py
│   ├── preprocessing.py
│   ├── classical_model.py
│   ├── quantum_model.py
│   ├── model_comparison.py
│   └── quantum_playground.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── QuantumPlayground.jsx
│   │   └── ResearchAbout.jsx
│   ├── package.json
│   └── package-lock.json
│
├── data/
│
├── results/
│   ├── circuits/
│   ├── graphs/
│   ├── metrics/
│   └── models/
│
├── notebooks/
├── screenshots/
├── docs/
│
├── tests/
│   └── test_application.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation and Setup

### Prerequisites

- Python 3.11
- A Node.js version compatible with the project's Vite version
- npm
- Git

### Step 1: Download the Repository

Clone or download the repository using the GitHub Code menu.

Open the QuantumMed-AI project folder in Visual Studio Code.

### Step 2: Create a Python Virtual Environment

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Python Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Reproduce the Research Experiments

Run these commands from the project root to regenerate research artifacts if required.

```bash
python backend/quantum_basics.py
python backend/preprocessing.py
python backend/classical_model.py
python backend/quantum_model.py
python backend/model_comparison.py
```

Execution times may vary depending on the system configuration.

Only load serialized Joblib model files from trusted sources.

### Step 5: Start the Flask Backend

```bash
python backend/app.py
```

The backend runs at:

http://127.0.0.1:5001

Keep this terminal running.

### Step 6: Install Frontend Dependencies

Open a second terminal.

```bash
cd frontend
npm ci
```

### Step 7: Start the React Frontend

```bash
npm run dev -- --host 127.0.0.1 --port 5173 --strictPort
```

### Step 8: Open the Application

Visit:

http://127.0.0.1:5173/

Both the frontend and backend servers must remain running for the application to function.

---

## REST API Documentation

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Backend health status |
| GET | `/api/summary` | Model comparison results |
| GET | `/api/dataset` | Dataset information |
| GET | `/api/samples` | Available test samples |
| GET | `/api/predict/<sample_id>` | Live model predictions |
| POST | `/api/simulate` | Quantum circuit simulation |
| GET | `/api/assets/<category>/<filename>` | Research visualizations |
| GET | `/api/download/comparison` | Download research results |

---

## Testing and Validation

### Automated Testing

The application includes 15 automated tests covering:

- Backend health.
- Dataset integrity.
- Model comparison.
- Live prediction consistency.
- Quantum kernel validation.
- Bell State simulation.
- Superposition simulation.
- Quantum interference.
- Bit flip operations.
- Invalid gate handling.
- Invalid qubit handling.
- Invalid sample handling.
- Research downloads.
- Research image availability.
- Test sample availability.

Execute the test suite from the project root:

```bash
python -m unittest discover -s tests -v
```

### Recorded Test Results

| Testing Property | Result |
|---|---|
| Total Tests | 15 |
| Passed | 15 |
| Failed | 0 |
| Execution Time | 0.939 seconds |
| Final Status | PASS |

![Automated Testing](screenshots/12_Automated_Testing.png)

### Quantum Kernel Validation

| Validation Check | Result |
|---|---|
| Kernel Symmetry | PASS |
| Unit Diagonal | PASS |
| Valid Value Range | PASS |
| Positive Semidefiniteness | PASS |
| Matrix Dimensions | PASS |

Positive semidefiniteness is evaluated within numerical floating-point tolerance.

### Frontend Production Build

```bash
cd frontend
npm run build
```

| Build Property | Result |
|---|---|
| Modules Transformed | 2214 |
| Build Time | 273 milliseconds |
| Build Status | Successful |

![Frontend Build](screenshots/13_Frontend_Build.png)

These recorded results demonstrate successful backend automated testing and frontend compilation. They do not constitute comprehensive browser testing or clinical validation.

---

## Research Limitations

- Quantum experiments were performed using an ideal local statevector simulator.
- Physical quantum hardware was not used.
- Hardware noise and decoherence were not evaluated.
- Only four principal components were retained.
- Evaluation was performed using a single held-out dataset split.
- Quantum kernel computation scales quadratically with training dataset size.
- The results do not demonstrate quantum computational advantage.
- The application is not intended for medical diagnosis.

---

## Future Scope

- Execution on physical IBM Quantum hardware.
- Quantum circuit noise analysis.
- Alternative quantum feature maps.
- Variational Quantum Classifiers.
- Projected quantum kernels.
- Training-only hyperparameter optimization.
- Cross-validation and larger datasets.
- Additional quantum machine learning applications.

---

## Project Documentation

The project includes:

- Complete source code.
- Quantum circuit diagrams.
- Experimental results.
- Trained machine learning models.
- Automated testing scripts.
- Application screenshots.
- Project presentation.
- Installation and execution instructions.

The project presentation is available in the `docs` directory.

---

## References

1. [IBM Quantum Documentation](https://quantum.cloud.ibm.com/docs)

2. [Qiskit Machine Learning Documentation](https://qiskit-community.github.io/qiskit-machine-learning/)

3. [Scikit-learn Breast Cancer Dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html)

4. Havlíček et al. (2019). [Supervised Learning with Quantum-Enhanced Feature Spaces](https://doi.org/10.1038/s41586-019-0980-2). Nature, 567, 209–212.

5. Quantum Computing Virtual Internship Handbook — Project 20: Quantum Machine Learning Classifier. Referenced for related concepts and background. QuantumMed AI is an independent project rather than a complete implementation of Project 20.

---

## AI Assistance Acknowledgment

OpenAI ChatGPT was used extensively for project planning, source code generation, implementation guidance, debugging, interface development, testing guidance and documentation assistance.

The project was implemented and executed locally by the intern, who reviewed the experimental outputs and tested the application's functionality.

AI assistance is transparently acknowledged in accordance with the Quantum Computing Virtual Internship submission guidelines.

---

## Developer

**Kondapalli Kushmitha**

Quantum Computing Virtual Internship

IBM SkillsBuild and 1M1B

December 2026

---

**QuantumMed AI — Exploring the intersection of Quantum Computing and Machine Learning.**
