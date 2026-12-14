
from pathlib import Path
from time import perf_counter
import json

import numpy as np
import pandas as pd
import joblib

from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

from qiskit.circuit.library import zz_feature_map

from qiskit_machine_learning.kernels import (
    FidelityStatevectorKernel
)

# Project directories
ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT / "data"
RESULTS_DIR = ROOT / "results"
MODEL_DIR = RESULTS_DIR / "models"
METRICS_DIR = RESULTS_DIR / "metrics"

# Initialize Flask
app = Flask(__name__)
if __package__:
    from .quantum_playground import playground
else:
    from quantum_playground import playground

app.register_blueprint(playground)

# Allow our local React application
CORS(app, resources={
    r"/api/*": {
        "origins": [
            "http://localhost:5173",
            "http://127.0.0.1:5173"
        ]
    }
})

DISCLAIMER = (
    "Educational research prototype only. "
    "Not intended for clinical diagnosis or medical decisions."
)

print("\nStarting QuantumMed AI Backend...")
print("Loading trained models...")

# Load trained models
classical_model = joblib.load(
    MODEL_DIR / "classical_svm.joblib"
)

quantum_bundle = joblib.load(
    MODEL_DIR / "quantum_svm.joblib"
)

quantum_model = quantum_bundle["model"]
quantum_X_train = quantum_bundle["X_train"]

preprocessor = joblib.load(
    MODEL_DIR / "preprocessor.joblib"
)

# Load processed dataset
with np.load(DATA_DIR / "processed_data.npz") as data:
    X_train = data["X_train"]
    X_test = data["X_test"]
    y_train = data["y_train"]
    y_test = data["y_test"]

# Load original dataset
dataset = load_breast_cancer()
raw_X = dataset.data
raw_y = 1 - dataset.target

df = pd.read_csv(DATA_DIR / "breast_cancer.csv")

# Reconstruct original test sample indices
_, test_indices = train_test_split(
    np.arange(len(raw_y)),
    test_size=0.20,
    random_state=42,
    stratify=raw_y
)

# Check that saved data and model match
if not np.array_equal(raw_y[test_indices], y_test):
    raise ValueError("Test labels do not match.")

if not np.allclose(
    preprocessor.transform(raw_X[test_indices]),
    X_test
):
    raise ValueError("Preprocessed test data does not match.")

if not np.array_equal(quantum_X_train, X_train):
    raise ValueError("Quantum training data does not match.")

# Load comparison results
with open(
    METRICS_DIR / "comparison_summary.json"
) as file:
    summary = json.load(file)

print("All models loaded successfully!")
print("Dataset integrity verified!")


# Convert numerical labels to names
def label_name(value):
    return "Malignant" if int(value) == 1 else "Benign"


# Create the same quantum feature map
# used during model training
def create_quantum_kernel():

    feature_map = zz_feature_map(
        feature_dimension=quantum_bundle["num_qubits"],
        reps=quantum_bundle["reps"],
        entanglement=quantum_bundle["entanglement"]
    )

    return FidelityStatevectorKernel(
        feature_map=feature_map,
        shots=None,
        enforce_psd=False,
        auto_clear_cache=False
    )


# Home route
@app.get("/")
def home():

    return jsonify({
        "application": "QuantumMed AI",
        "description": (
            "Hybrid Quantum-Classical "
            "Machine Learning Research Platform"
        ),
        "status": "Running",
        "disclaimer": DISCLAIMER
    })


# API 1: Backend health
@app.get("/api/health")
def health():

    return jsonify({
        "status": "healthy",
        "classical_model": "loaded",
        "quantum_model": "loaded",
        "simulator": "Exact statevector",
        "disclaimer": DISCLAIMER
    })


# API 2: Model comparison
@app.get("/api/summary")
def get_summary():

    return jsonify(summary)


# API 3: Dataset information
@app.get("/api/dataset")
def get_dataset():

    return jsonify({
        "name": "Wisconsin Breast Cancer Diagnostic Dataset",
        "total_samples": len(df),
        "original_features": len(dataset.feature_names),
        "processed_features": X_train.shape[1],
        "training_samples": len(X_train),
        "testing_samples": len(X_test),
        "benign_samples": int(np.sum(raw_y == 0)),
        "malignant_samples": int(np.sum(raw_y == 1)),
        "missing_values": int(df.isnull().sum().sum()),
        "explained_variance": float(
            preprocessor.named_steps["pca"]
            .explained_variance_ratio_.sum()
        ),
        "feature_names": dataset.feature_names.tolist()
    })


# API 4: Available demonstration samples
@app.get("/api/samples")
def get_samples():

    samples = []

    for index in range(len(X_test)):

        samples.append({
            "id": index,
            "name": f"Test Sample {index + 1}",
            "actual_class": label_name(y_test[index])
        })

    return jsonify({
        "total": len(samples),
        "samples": samples
    })


# API 5: Live model classification
@app.get("/api/predict/<int:sample_id>")
def predict(sample_id):

    if not 0 <= sample_id < len(X_test):
        return jsonify({
            "error": "Invalid test sample ID."
        }), 404

    # Select an existing held-out research sample
    sample = X_test[sample_id].reshape(1, -1)

    actual = int(y_test[sample_id])

    # Classical model prediction
    start = perf_counter()

    classical_prediction = int(
        classical_model.predict(sample)[0]
    )

    classical_time = perf_counter() - start

    # Live quantum kernel calculation
    start = perf_counter()

    quantum_kernel = create_quantum_kernel()

    K_sample = quantum_kernel.evaluate(
        x_vec=sample,
        y_vec=quantum_X_train
    )

    quantum_prediction = int(
        quantum_model.predict(K_sample)[0]
    )

    quantum_time = perf_counter() - start

    quantum_kernel.clear_cache()

    # Original measurements for display
    original_sample = raw_X[test_indices[sample_id]]

    measurements = {
        str(name): float(value)
        for name, value in zip(
            dataset.feature_names,
            original_sample
        )
    }

    return jsonify({
        "sample_id": sample_id,
        "sample_name": f"Test Sample {sample_id + 1}",
        "actual_class": label_name(actual),

        "classical": {
            "prediction": label_name(classical_prediction),
            "correct": classical_prediction == actual,
            "prediction_time_ms": classical_time * 1000
        },

        "quantum": {
            "prediction": label_name(quantum_prediction),
            "correct": quantum_prediction == actual,
            "prediction_time_ms": quantum_time * 1000,
            "kernel_mean": float(K_sample.mean()),
            "kernel_min": float(K_sample.min()),
            "kernel_max": float(K_sample.max())
        },

        "measurements": measurements,
        "processed_features": sample[0].tolist(),
        "disclaimer": DISCLAIMER
    })


# Allowed research images
ALLOWED_ASSETS = {
    "graphs": {
        "classical_confusion_matrix.png",
        "quantum_confusion_matrix.png",
        "quantum_kernel_heatmap.png",
        "performance_comparison.png",
        "execution_time_comparison.png",
        "confusion_matrix_comparison.png"
    },
    "circuits": {
        "first_quantum_circuit.png",
        "quantum_feature_map.png"
    }
}


# API 6: Graphs and quantum circuit images
@app.get("/api/assets/<category>/<filename>")
def get_asset(category, filename):

    if filename not in ALLOWED_ASSETS.get(category, set()):
        return jsonify({
            "error": "Asset not found."
        }), 404

    return send_from_directory(
        RESULTS_DIR / category,
        filename
    )

# Download research comparison results
@app.get("/api/download/comparison")
def download_comparison():

    return send_from_directory(
        METRICS_DIR,
        "model_comparison.csv",
        as_attachment=True,
        download_name="QuantumMed_AI_Research_Results.csv"
    )


# Start local development server
if __name__ == "__main__":

    print("\n" + "=" * 50)
    print("QUANTUMMED AI BACKEND READY")
    print("Server: http://127.0.0.1:5001")
    print("=" * 50)

    app.run(
        host="127.0.0.1",
        port=5001,
        debug=False
    )
