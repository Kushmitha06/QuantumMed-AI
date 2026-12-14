
from pathlib import Path

import numpy as np
import pandas as pd
import joblib

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.decomposition import PCA
from sklearn.pipeline import Pipeline

# Project directories
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
MODEL_DIR = ROOT / "results" / "models"

DATA_DIR.mkdir(parents=True, exist_ok=True)
MODEL_DIR.mkdir(parents=True, exist_ok=True)

# Load breast cancer dataset
dataset = load_breast_cancer()

X = dataset.data

# Use 0 for benign and 1 for malignant
y = 1 - dataset.target

# Create a dataframe
df = pd.DataFrame(X, columns=dataset.feature_names)
df["target"] = y
df["diagnosis"] = np.where(y == 1, "Malignant", "Benign")

# Save original dataset
df.to_csv(DATA_DIR / "breast_cancer.csv", index=False)

print("\nDataset Information")
print("-" * 40)
print("Total samples:", X.shape[0])
print("Original features:", X.shape[1])
print("\nClass distribution:")
print(df["diagnosis"].value_counts())
print("\nMissing values:", df.isnull().sum().sum())

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Preprocessing pipeline
preprocessor = Pipeline([
    ("standardization", StandardScaler()),
    ("pca", PCA(n_components=4)),
    ("scaling", MinMaxScaler(
        feature_range=(0, np.pi),
        clip=True
    ))
])

# Learn preprocessing only from training data
X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

# Save processed data
np.savez(
    DATA_DIR / "processed_data.npz",
    X_train=X_train_processed,
    X_test=X_test_processed,
    y_train=y_train,
    y_test=y_test
)

# Save preprocessing pipeline
joblib.dump(
    preprocessor,
    MODEL_DIR / "preprocessor.joblib"
)

print("\nPreprocessing Results")
print("-" * 40)
print("Training samples:", len(X_train_processed))
print("Testing samples:", len(X_test_processed))
print("Features after PCA:", X_train_processed.shape[1])

variance = preprocessor.named_steps["pca"].explained_variance_ratio_.sum()

print(f"Explained variance: {variance * 100:.2f}%")

print("\nDataset saved successfully!")
print("Preprocessor saved successfully!")
print("Data preprocessing completed!")
