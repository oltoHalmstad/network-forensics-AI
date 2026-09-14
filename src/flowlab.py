"""Evidence-aware network-flow classification helpers."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

REQUIRED_COLUMNS = {
    "flow_id",
    "scenario_day",
    "duration_ms",
    "src_bytes",
    "dst_bytes",
    "packets",
    "tcp_flags_count",
    "failed_logins",
    "service",
    "label",
}
IDENTIFIERS = ["flow_id", "scenario_day"]
NUMERIC = [
    "duration_ms",
    "src_bytes",
    "dst_bytes",
    "packets",
    "tcp_flags_count",
    "failed_logins",
]
CATEGORICAL = ["service"]


@dataclass(frozen=True)
class Split:
    x_train: pd.DataFrame
    x_test: pd.DataFrame
    y_train: pd.Series
    y_test: pd.Series


def load_flows(path: str | Path) -> pd.DataFrame:
    """Load and validate the teaching flow table without mutating evidence."""
    frame = pd.read_csv(path)
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if frame["flow_id"].duplicated().any():
        raise ValueError("flow_id must be unique")
    if frame.isna().any().any():
        raise ValueError("teaching data must not contain missing values")
    return frame


def holdout_day(frame: pd.DataFrame, day: str = "day4") -> Split:
    """Keep an entire scenario day for testing to expose temporal shift."""
    train = frame.loc[frame["scenario_day"] != day].copy()
    test = frame.loc[frame["scenario_day"] == day].copy()
    if train.empty or test.empty:
        raise ValueError(f"Both train and test rows are required for holdout {day!r}")
    features = NUMERIC + CATEGORICAL
    return Split(train[features], test[features], train["label"], test["label"])


def build_pipeline(seed: int = 42) -> Pipeline:
    """Return a reproducible preprocessing-plus-model pipeline."""
    preprocessing = ColumnTransformer(
        [
            ("numeric", StandardScaler(), NUMERIC),
            ("categorical", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
        ]
    )
    model = RandomForestClassifier(
        n_estimators=150,
        class_weight="balanced",
        random_state=seed,
        min_samples_leaf=2,
    )
    return Pipeline([("preprocess", preprocessing), ("model", model)])


def evaluate(model: Pipeline, split: Split) -> dict:
    """Produce machine-readable metrics and a labeled confusion matrix."""
    predicted = model.predict(split.x_test)
    labels = sorted(set(split.y_test) | set(predicted))
    return {
        "labels": labels,
        "classification_report": classification_report(
            split.y_test, predicted, labels=labels, output_dict=True, zero_division=0
        ),
        "confusion_matrix": confusion_matrix(split.y_test, predicted, labels=labels).tolist(),
        "predictions": predicted.tolist(),
    }

