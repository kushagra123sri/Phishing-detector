"""
Training script for PhishGuard phishing URL classifier.

Requirements:
- A CSV dataset with at least:
    - url (str)
    - label (0 for safe, 1 for phishing)

Update DATA_PATH to your dataset location.
"""

import os
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report

from model import extract_features, MODEL_PATH, SCALER_PATH

# TODO: change to your actual dataset path
DATA_PATH = "data/phishing_dataset.csv"


def load_dataset(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Dataset not found at {path}. "
            "Place your CSV there with columns: url, label."
        )
    df = pd.read_csv(path)
    if "url" not in df.columns or "label" not in df.columns:
        raise ValueError("Dataset must have 'url' and 'label' columns.")
    return df


def build_feature_matrix(df: pd.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    urls = df["url"].tolist()
    labels = df["label"].astype(int).to_numpy()

    X_list = []
    for url in urls:
        feats = extract_features(str(url))
        X_list.append(feats[0])

    X = np.vstack(X_list)
    y = labels
    return X, y


def train():
    os.makedirs("models", exist_ok=True)

    print(f"📥 Loading dataset from {DATA_PATH}")
    df = load_dataset(DATA_PATH)

    print("🔧 Building feature matrix...")
    X, y = build_feature_matrix(df)

    print("✂️ Train/test split...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("📏 Scaling features...")
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    print("🤖 Training Logistic Regression model...")
    model = LogisticRegression(max_iter=200, n_jobs=-1)
    model.fit(X_train_scaled, y_train)

    print("📊 Evaluation on test set:")
    y_pred = model.predict(X_test_scaled)
    print(classification_report(y_test, y_pred))

    print("💾 Saving model and scaler...")
    joblib.dump(model, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)
    print(f"✅ Model saved to {MODEL_PATH}")
    print(f"✅ Scaler saved to {SCALER_PATH}")


if __name__ == "__main__":
    train()
