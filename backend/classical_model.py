
from pathlib import Path
from time import perf_counter
import json

import numpy as np
import joblib

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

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

for directory in [MODEL_DIR, METRICS_DIR, GRAPH_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Load preprocessed dataset
data = np.load(DATA_DIR / "processed_data.npz")

X_train = data["X_train"]
X_test = data["X_test"]
y_train = data["y_train"]
y_test = data["y_test"]

print("\nCLASSICAL MACHINE LEARNING")
print("=" * 45)

# Create Support Vector Machine model
model = SVC(
    kernel="rbf",
    C=1.0,
    gamma="scale",
    random_state=42
)

# Train model and calculate training time
print("\nTraining Classical SVM...")

start = perf_counter()

model.fit(X_train, y_train)

training_time = perf_counter() - start

# Generate predictions
start = perf_counter()

y_pred = model.predict(X_test)

prediction_time = perf_counter() - start

# Evaluate model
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

roc_auc = roc_auc_score(
    y_test, model.decision_function(X_test)
)

cm = confusion_matrix(
    y_test, y_pred, labels=[0, 1]
)

# Store evaluation metrics
metrics = {
    "model": "Classical SVM",
    "accuracy": float(accuracy),
    "precision": float(precision),
    "recall": float(recall),
    "f1_score": float(f1),
    "roc_auc": float(roc_auc),
    "training_time": float(training_time),
    "prediction_time": float(prediction_time),
    "training_samples": len(X_train),
    "testing_samples": len(X_test),
    "features": X_train.shape[1],
    "confusion_matrix": cm.tolist()
}

# Display results
print("\nMODEL PERFORMANCE")
print("-" * 45)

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

# Save trained model
joblib.dump(
    model,
    MODEL_DIR / "classical_svm.joblib"
)

# Save performance metrics
with open(
    METRICS_DIR / "classical_metrics.json", "w"
) as file:
    json.dump(metrics, file, indent=4)

# Save predictions for future comparison
np.savez(
    METRICS_DIR / "classical_predictions.npz",
    y_test=y_test,
    y_pred=y_pred
)

# Generate confusion matrix graph
plt.figure(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Benign", "Malignant"],
    yticklabels=["Benign", "Malignant"]
)

plt.title("Classical SVM - Confusion Matrix")
plt.xlabel("Predicted Class")
plt.ylabel("Actual Class")
plt.tight_layout()

plt.savefig(
    GRAPH_DIR / "classical_confusion_matrix.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nClassical model saved successfully!")
print("Performance metrics saved successfully!")
print("Predictions saved successfully!")
print("Confusion matrix graph saved successfully!")

print("\nCLASSICAL MODEL DEVELOPMENT COMPLETED!")
