
from pathlib import Path
from time import perf_counter
import json

import numpy as np
import joblib

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

from qiskit.circuit.library import zz_feature_map

from qiskit_machine_learning.kernels import (
    FidelityStatevectorKernel
)

from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    roc_auc_score
)

# Project directories
ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT / "data"
MODEL_DIR = ROOT / "results" / "models"
METRICS_DIR = ROOT / "results" / "metrics"
GRAPH_DIR = ROOT / "results" / "graphs"
CIRCUIT_DIR = ROOT / "results" / "circuits"

for directory in [
    MODEL_DIR,
    METRICS_DIR,
    GRAPH_DIR,
    CIRCUIT_DIR
]:
    directory.mkdir(parents=True, exist_ok=True)

# Load the same dataset used by Classical SVM
data = np.load(DATA_DIR / "processed_data.npz")

X_train = data["X_train"]
X_test = data["X_test"]
y_train = data["y_train"]
y_test = data["y_test"]

NUM_QUBITS = X_train.shape[1]
REPS = 2
ENTANGLEMENT = "linear"

print("\nQUANTUM MACHINE LEARNING")
print("=" * 50)

# Create quantum feature map
feature_map = zz_feature_map(
    feature_dimension=NUM_QUBITS,
    reps=REPS,
    entanglement=ENTANGLEMENT
)

print("\nQuantum Circuit Information")
print("-" * 50)
print("Number of qubits:", NUM_QUBITS)
print("Circuit repetitions:", REPS)
print("Entanglement:", ENTANGLEMENT)
print("Circuit depth:", feature_map.depth())
print("Total gates:", feature_map.size())
print("Gate distribution:", dict(feature_map.count_ops()))

# Save quantum circuit visualization
figure = feature_map.draw(
    output="mpl",
    fold=20
)

figure.savefig(
    CIRCUIT_DIR / "quantum_feature_map.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(figure)

print("\nQuantum feature map saved successfully!")

# Create exact statevector quantum kernel
quantum_kernel = FidelityStatevectorKernel(
    feature_map=feature_map,
    shots=None,
    enforce_psd=False,
    auto_clear_cache=False
)

# Generate training kernel matrix
print("\nCalculating quantum training kernel...")

start = perf_counter()

K_train = quantum_kernel.evaluate(
    x_vec=X_train
)

kernel_training_time = perf_counter() - start

print("Training kernel shape:", K_train.shape)
print(f"Kernel calculation time: {kernel_training_time:.4f}s")

# Train quantum kernel SVM
print("\nTraining Quantum SVM...")

model = SVC(
    kernel="precomputed",
    C=1.0,
    random_state=42
)

start = perf_counter()

model.fit(K_train, y_train)

svm_training_time = perf_counter() - start

training_time = (
    kernel_training_time + svm_training_time
)

# Generate testing kernel matrix
print("\nCalculating quantum testing kernel...")

start = perf_counter()

K_test = quantum_kernel.evaluate(
    x_vec=X_test,
    y_vec=X_train
)

# Generate predictions
y_pred = model.predict(K_test)

prediction_time = perf_counter() - start

scores = model.decision_function(K_test)

print("Testing kernel shape:", K_test.shape)

# Evaluate performance
accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(
    y_test, y_pred, zero_division=0
)

recall = recall_score(
    y_test, y_pred, zero_division=0
)

f1 = f1_score(
    y_test, y_pred, zero_division=0
)

roc_auc = roc_auc_score(y_test, scores)

cm = confusion_matrix(
    y_test, y_pred, labels=[0, 1]
)

# Store performance metrics
metrics = {
    "model": "Quantum SVM",
    "accuracy": float(accuracy),
    "precision": float(precision),
    "recall": float(recall),
    "f1_score": float(f1),
    "roc_auc": float(roc_auc),
    "training_time": float(training_time),
    "prediction_time": float(prediction_time),
    "kernel_training_time": float(kernel_training_time),
    "svm_training_time": float(svm_training_time),
    "training_samples": len(X_train),
    "testing_samples": len(X_test),
    "features": NUM_QUBITS,
    "qubits": NUM_QUBITS,
    "circuit_depth": feature_map.depth(),
    "total_gates": feature_map.size(),
    "gate_distribution": dict(feature_map.count_ops()),
    "repetitions": REPS,
    "entanglement": ENTANGLEMENT,
    "simulator": "Exact statevector",
    "confusion_matrix": cm.tolist()
}

# Display results
print("\nQUANTUM MODEL PERFORMANCE")
print("=" * 50)

print(f"Accuracy: {accuracy * 100:.2f}%")
print(f"Precision: {precision * 100:.2f}%")
print(f"Recall: {recall * 100:.2f}%")
print(f"F1 Score: {f1 * 100:.2f}%")
print(f"ROC AUC: {roc_auc:.4f}")

print(f"\nTraining Time: {training_time:.6f} seconds")
print(f"Prediction Time: {prediction_time:.6f} seconds")

print("\nClassification Report:")

print(classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["Benign", "Malignant"],
    zero_division=0
))

print("Confusion Matrix:")
print(cm)

# Save trained model and quantum configuration
joblib.dump(
    {
        "model": model,
        "X_train": X_train,
        "num_qubits": NUM_QUBITS,
        "reps": REPS,
        "entanglement": ENTANGLEMENT
    },
    MODEL_DIR / "quantum_svm.joblib"
)

# Save performance metrics
with open(
    METRICS_DIR / "quantum_metrics.json", "w"
) as file:
    json.dump(metrics, file, indent=4)

# Save predictions
np.savez(
    METRICS_DIR / "quantum_predictions.npz",
    y_test=y_test,
    y_pred=y_pred
)

# Save quantum kernel matrices
np.savez_compressed(
    METRICS_DIR / "quantum_kernel_matrices.npz",
    K_train=K_train,
    K_test=K_test
)

# Generate confusion matrix graph
plt.figure(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Purples",
    xticklabels=["Benign", "Malignant"],
    yticklabels=["Benign", "Malignant"]
)

plt.title("Quantum SVM - Confusion Matrix")
plt.xlabel("Predicted Class")
plt.ylabel("Actual Class")
plt.tight_layout()

plt.savefig(
    GRAPH_DIR / "quantum_confusion_matrix.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# Generate quantum kernel heatmap
plt.figure(figsize=(9, 7))

sns.heatmap(
    K_train,
    cmap="viridis",
    vmin=0,
    vmax=1
)

plt.title("Quantum Training Kernel Matrix")
plt.xlabel("Training Sample")
plt.ylabel("Training Sample")
plt.tight_layout()

plt.savefig(
    GRAPH_DIR / "quantum_kernel_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

quantum_kernel.clear_cache()

print("\nQuantum model saved successfully!")
print("Quantum performance metrics saved successfully!")
print("Quantum kernel matrices saved successfully!")
print("Quantum graphs saved successfully!")

print("\nQUANTUM MODEL DEVELOPMENT COMPLETED!")
