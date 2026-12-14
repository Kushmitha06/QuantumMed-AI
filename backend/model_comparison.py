
from pathlib import Path
import json

import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

# Project directories
ROOT = Path(__file__).resolve().parent.parent

METRICS_DIR = ROOT / "results" / "metrics"
GRAPH_DIR = ROOT / "results" / "graphs"

GRAPH_DIR.mkdir(parents=True, exist_ok=True)

# Load classical model results
with open(METRICS_DIR / "classical_metrics.json") as file:
    classical = json.load(file)

# Load quantum model results
with open(METRICS_DIR / "quantum_metrics.json") as file:
    quantum = json.load(file)

print("\nQUANTUMMED AI - MODEL COMPARISON")
print("=" * 55)

sns.set_theme(style="whitegrid")

# Compare classification metrics
metric_keys = [
    "accuracy",
    "precision",
    "recall",
    "f1_score",
    "roc_auc"
]

metric_labels = [
    "Accuracy",
    "Precision",
    "Recall",
    "F1 Score",
    "ROC AUC"
]

classical_values = [
    classical[key] * 100 for key in metric_keys
]

quantum_values = [
    quantum[key] * 100 for key in metric_keys
]

comparison = pd.DataFrame({
    "Metric": metric_labels,
    "Classical SVM": classical_values,
    "Quantum SVM": quantum_values
})

comparison["Difference (percentage points)"] = (
    comparison["Classical SVM"]
    - comparison["Quantum SVM"]
)

print("\nPERFORMANCE COMPARISON")
print(comparison.round(2).to_string(index=False))

comparison.to_csv(
    METRICS_DIR / "model_comparison.csv",
    index=False
)

# Graph 1: Performance comparison
x = np.arange(len(metric_labels))
width = 0.35

fig, ax = plt.subplots(figsize=(11, 6))

bars1 = ax.bar(
    x - width / 2,
    classical_values,
    width,
    label="Classical SVM",
    color="#2563EB"
)

bars2 = ax.bar(
    x + width / 2,
    quantum_values,
    width,
    label="Quantum SVM",
    color="#8B5CF6"
)

ax.bar_label(bars1, fmt="%.2f", padding=3, fontsize=9)
ax.bar_label(bars2, fmt="%.2f", padding=3, fontsize=9)

ax.set_xticks(x)
ax.set_xticklabels(metric_labels)
ax.set_ylabel("Score (%)")
ax.set_ylim(0, 115)
ax.set_title("Classical vs Quantum Machine Learning",
             fontsize=16, fontweight="bold")

ax.legend(loc="upper center", ncol=2)

fig.tight_layout()

fig.savefig(
    GRAPH_DIR / "performance_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

# Graph 2: Execution time comparison
timing_labels = ["Training", "Prediction"]

classical_times = [
    classical["training_time"] * 1000,
    classical["prediction_time"] * 1000
]

quantum_times = [
    quantum["training_time"] * 1000,
    quantum["prediction_time"] * 1000
]

x = np.arange(len(timing_labels))

fig, ax = plt.subplots(figsize=(9, 6))

bars1 = ax.bar(
    x - width / 2,
    classical_times,
    width,
    label="Classical SVM",
    color="#2563EB"
)

bars2 = ax.bar(
    x + width / 2,
    quantum_times,
    width,
    label="Quantum SVM",
    color="#8B5CF6"
)

ax.set_yscale("log")

ax.bar_label(bars1, fmt="%.3f", padding=3)
ax.bar_label(bars2, fmt="%.3f", padding=3)

ax.set_xticks(x)
ax.set_xticklabels(timing_labels)
ax.set_ylabel("Time (milliseconds, log scale)")
ax.set_title("Model Execution Time Comparison",
             fontsize=16, fontweight="bold")

ax.legend()
ax.margins(y=0.15)

fig.tight_layout()

fig.savefig(
    GRAPH_DIR / "execution_time_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

# Graph 3: Confusion matrix comparison
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

for ax, model, name, color in [
    (axes[0], classical, "Classical SVM", "Blues"),
    (axes[1], quantum, "Quantum SVM", "Purples")
]:
    sns.heatmap(
        model["confusion_matrix"],
        annot=True,
        fmt="d",
        cmap=color,
        vmin=0,
        vmax=72,
        xticklabels=["Benign", "Malignant"],
        yticklabels=["Benign", "Malignant"],
        ax=ax
    )

    ax.set_title(name, fontweight="bold")
    ax.set_xlabel("Predicted Class")
    ax.set_ylabel("Actual Class")

fig.suptitle(
    "Confusion Matrix Comparison",
    fontsize=16,
    fontweight="bold"
)

fig.tight_layout()

fig.savefig(
    GRAPH_DIR / "confusion_matrix_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

# Verify both models used the same test labels
with np.load(
    METRICS_DIR / "classical_predictions.npz"
) as predictions:
    y_test = predictions["y_test"]
    classical_pred = predictions["y_pred"]

with np.load(
    METRICS_DIR / "quantum_predictions.npz"
) as predictions:
    quantum_test = predictions["y_test"]
    quantum_pred = predictions["y_pred"]

if not np.array_equal(y_test, quantum_test):
    raise ValueError("Test labels do not match!")

# Compare predictions sample by sample
classical_correct = classical_pred == y_test
quantum_correct = quantum_pred == y_test

both_correct = int(np.sum(
    classical_correct & quantum_correct
))

classical_only = int(np.sum(
    classical_correct & ~quantum_correct
))

quantum_only = int(np.sum(
    ~classical_correct & quantum_correct
))

both_wrong = int(np.sum(
    ~classical_correct & ~quantum_correct
))

print("\nSAMPLE-BY-SAMPLE COMPARISON")
print("-" * 55)
print("Both models correct:", both_correct)
print("Only classical correct:", classical_only)
print("Only quantum correct:", quantum_only)
print("Both models incorrect:", both_wrong)

# Validate quantum kernel
with np.load(
    METRICS_DIR / "quantum_kernel_matrices.npz"
) as kernels:
    K_train = kernels["K_train"]
    K_test = kernels["K_test"]

symmetric = bool(np.allclose(
    K_train, K_train.T, atol=1e-8
))

unit_diagonal = bool(np.allclose(
    np.diag(K_train), 1.0, atol=1e-8
))

valid_range = bool(
    np.all(K_train >= -1e-8)
    and np.all(K_train <= 1.0 + 1e-8)
    and np.all(K_test >= -1e-8)
    and np.all(K_test <= 1.0 + 1e-8)
)

eigenvalues = np.linalg.eigvalsh(
    (K_train + K_train.T) / 2
)

minimum_eigenvalue = float(eigenvalues.min())

positive_semidefinite = bool(
    minimum_eigenvalue >= -1e-8
)

valid_shapes = bool(
    K_train.shape == (
        classical["training_samples"],
        classical["training_samples"]
    )
    and K_test.shape == (
        classical["testing_samples"],
        classical["training_samples"]
    )
)

kernel_validation = {
    "symmetric": symmetric,
    "unit_diagonal": unit_diagonal,
    "valid_range": valid_range,
    "positive_semidefinite": positive_semidefinite,
    "valid_shapes": valid_shapes,
    "minimum_eigenvalue": minimum_eigenvalue
}

print("\nQUANTUM KERNEL VALIDATION")
print("-" * 55)

for key, value in kernel_validation.items():
    print(f"{key}: {value}")

# Identify higher-accuracy model
if classical["accuracy"] > quantum["accuracy"]:
    best_model = "Classical SVM"
elif quantum["accuracy"] > classical["accuracy"]:
    best_model = "Quantum SVM"
else:
    best_model = "Tie"

accuracy_difference = abs(
    classical["accuracy"] - quantum["accuracy"]
) * 100

# Save complete comparison for the dashboard
summary = {
    "classical": classical,
    "quantum": quantum,
    "best_accuracy_model": best_model,
    "accuracy_difference_percentage_points":
        accuracy_difference,
    "prediction_comparison": {
        "both_correct": both_correct,
        "classical_only_correct": classical_only,
        "quantum_only_correct": quantum_only,
        "both_wrong": both_wrong
    },
    "kernel_validation": kernel_validation
}

with open(
    METRICS_DIR / "comparison_summary.json", "w"
) as file:
    json.dump(summary, file, indent=4)

print("\nFINAL RESEARCH SUMMARY")
print("=" * 55)

print("Higher accuracy model:", best_model)

print(
    f"Accuracy difference: "
    f"{accuracy_difference:.2f} percentage points"
)

print("\nPerformance comparison graph saved!")
print("Execution time graph saved!")
print("Confusion matrix comparison saved!")
print("Comparison CSV saved!")
print("Comparison summary JSON saved!")

print("\nMODEL COMPARISON COMPLETED SUCCESSFULLY!")
