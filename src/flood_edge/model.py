from __future__ import annotations
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from .features import build_features, BASE_FEATURES

FEATURE_COLUMNS = BASE_FEATURES + [
    f"{c}_delta" for c in BASE_FEATURES
] + [f"{c}_mean" for c in BASE_FEATURES]

def train_model(training_df: pd.DataFrame, random_state: int = 42):
    required = set(BASE_FEATURES + ["label"])
    if not required.issubset(training_df.columns):
        raise ValueError(f"Training data must contain: {sorted(required)}")
    clean = training_df.copy()
    for col in BASE_FEATURES:
        clean[col] = pd.to_numeric(clean[col], errors="coerce")
    clean = clean.dropna(subset=BASE_FEATURES + ["label"])
    if clean["label"].nunique() < 2:
        raise ValueError("Training data must contain both label classes")
    feats = build_features(clean, window=3)
    model = RandomForestClassifier(
        n_estimators=60, max_depth=5, min_samples_leaf=2,
        class_weight="balanced", random_state=random_state
    )
    model.fit(feats[FEATURE_COLUMNS], clean["label"].astype(int))
    return model

def predict_risk(model, sensor_df: pd.DataFrame) -> pd.DataFrame:
    feats = build_features(sensor_df, window=3)
    result = sensor_df[["timestamp"]].copy()
    result["risk_probability"] = model.predict_proba(feats[FEATURE_COLUMNS])[:, 1]
    return result
