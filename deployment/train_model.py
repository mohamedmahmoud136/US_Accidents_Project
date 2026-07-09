from __future__ import annotations

import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OrdinalEncoder


ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "US_Accidents_March23.csv"
MODEL_DIR = ROOT / "deployment" / "models"
MODEL_PATH = MODEL_DIR / "severity_model.joblib"
METADATA_PATH = MODEL_DIR / "severity_model_metadata.json"

FEATURE_COLUMNS = [
    "Hour",
    "Month",
    "DayOfWeek",
    "State",
    "Weather_Condition",
    "Temperature(F)",
    "Humidity(%)",
    "Pressure(in)",
    "Visibility(mi)",
    "Wind_Speed(mph)",
    "Precipitation(in)",
    "Distance(mi)",
    "Amenity",
    "Bump",
    "Crossing",
    "Give_Way",
    "Junction",
    "Railway",
    "Roundabout",
    "Station",
    "Stop",
    "Traffic_Calming",
    "Traffic_Signal",
    "Is_Night",
    "Is_Weekend",
    "Rush_Hour",
    "Weather_Risk_Score",
    "Infrastructure_Count",
]


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    start_time = pd.to_datetime(df["Start_Time"], errors="coerce")
    df["Hour"] = start_time.dt.hour
    df["Month"] = start_time.dt.month
    df["DayOfWeek"] = start_time.dt.dayofweek
    df["Is_Weekend"] = df["DayOfWeek"].isin([5, 6]).astype("int8")
    df["Is_Night"] = ((df["Hour"] >= 18) | (df["Hour"] < 6)).astype("int8")
    df["Rush_Hour"] = df["Hour"].between(6, 9).astype("int8") | df["Hour"].between(16, 19).astype("int8")
    df["Rush_Hour"] = df["Rush_Hour"].astype("int8")

    weather_text = df["Weather_Condition"].fillna("").str.lower()
    bad_weather = weather_text.str.contains("rain|snow|fog|sleet|hail|storm", regex=True).astype("int8")
    low_visibility = (df["Visibility(mi)"].fillna(99) < 2).astype("int8")
    precipitation = (df["Precipitation(in)"].fillna(0) > 0).astype("int8")
    high_wind = (df["Wind_Speed(mph)"].fillna(0) > 25).astype("int8")
    high_humidity = (df["Humidity(%)"].fillna(0) > 80).astype("int8")
    df["Weather_Risk_Score"] = bad_weather + low_visibility + precipitation + high_wind + high_humidity

    road_cols = [
        "Amenity",
        "Bump",
        "Crossing",
        "Give_Way",
        "Junction",
        "Railway",
        "Roundabout",
        "Station",
        "Stop",
        "Traffic_Calming",
        "Traffic_Signal",
    ]
    for col in road_cols:
        df[col] = df[col].fillna(False).astype("int8")
    df["Infrastructure_Count"] = df[road_cols].sum(axis=1).astype("int8")
    return df


def load_training_rows(nrows: int) -> pd.DataFrame:
    usecols = [
        "Severity",
        "Start_Time",
        "State",
        "Weather_Condition",
        "Temperature(F)",
        "Humidity(%)",
        "Pressure(in)",
        "Visibility(mi)",
        "Wind_Speed(mph)",
        "Precipitation(in)",
        "Distance(mi)",
        "Amenity",
        "Bump",
        "Crossing",
        "Give_Way",
        "Junction",
        "Railway",
        "Roundabout",
        "Station",
        "Stop",
        "Traffic_Calming",
        "Traffic_Signal",
    ]
    return pd.read_csv(CSV_PATH, usecols=usecols, nrows=nrows, low_memory=False)


def train(nrows: int = 300_000) -> None:
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {CSV_PATH}")

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    df = add_features(load_training_rows(nrows))
    df = df.dropna(subset=["Severity", "Hour", "Month", "DayOfWeek"])
    x = df[FEATURE_COLUMNS]
    y = df["Severity"].astype("int8")

    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    categorical_features = ["State", "Weather_Condition"]
    numeric_features = [col for col in FEATURE_COLUMNS if col not in categorical_features]

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categorical",
                Pipeline(
                    steps=[
                        ("imputer", SimpleImputer(strategy="most_frequent")),
                        ("encoder", OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)),
                    ]
                ),
                categorical_features,
            ),
            ("numeric", SimpleImputer(strategy="median"), numeric_features),
        ],
        remainder="drop",
    )

    model = HistGradientBoostingClassifier(
        max_iter=180,
        learning_rate=0.08,
        max_leaf_nodes=31,
        l2_regularization=0.05,
        random_state=42,
        class_weight="balanced",
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model),
        ]
    )
    pipeline.fit(x_train, y_train)
    predictions = pipeline.predict(x_test)

    metadata = {
        "model_type": "HistGradientBoostingClassifier",
        "target": "Severity",
        "training_rows": int(len(df)),
        "test_rows": int(len(x_test)),
        "features": FEATURE_COLUMNS,
        "accuracy": float(accuracy_score(y_test, predictions)),
        "weighted_f1": float(f1_score(y_test, predictions, average="weighted")),
        "macro_f1": float(f1_score(y_test, predictions, average="macro")),
        "classification_report": classification_report(y_test, predictions, output_dict=True, zero_division=0),
    }

    joblib.dump(pipeline, MODEL_PATH)
    METADATA_PATH.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(f"Saved model: {MODEL_PATH}")
    print(f"Saved metadata: {METADATA_PATH}")
    print(f"Accuracy: {metadata['accuracy']:.4f}")
    print(f"Weighted F1: {metadata['weighted_f1']:.4f}")
    print(f"Macro F1: {metadata['macro_f1']:.4f}")


if __name__ == "__main__":
    train()
