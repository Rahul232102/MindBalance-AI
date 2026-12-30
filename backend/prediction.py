from pathlib import Path
import joblib
import pandas as pd


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "trained_model.pkl"


# ============================================================
# LOAD MODEL
# ============================================================

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}\n"
        "Put trained_model.pkl inside the model folder."
    )

model = joblib.load(MODEL_PATH)


# ============================================================
# MODEL FEATURES
# ============================================================

FEATURE_NAMES = [
    "Study_Hours",
    "Age",
    "Avg_Daily_Usage_Hours",
    "Daily_Unlocks",
    "Physical_Activity_Hours",
    "Sleep_Hours_Per_Night",
    "Stress_Level",
    "Gender",
    "Academic_Level",
    "Most_Used_Platform",
    "Purpose_Of_Use",
    "Grouped_country",
]


# ============================================================
# PREDICTION
# ============================================================

def predict(data: dict):

    # Create dataframe using EXACT training feature order
    df = pd.DataFrame(
        [[
            data["Study_Hours"],
            data["Age"],
            data["Avg_Daily_Usage_Hours"],
            data["Daily_Unlocks"],
            data["Physical_Activity_Hours"],
            data["Sleep_Hours_Per_Night"],
            data["Stress_Level"],
            data["Gender"],
            data["Academic_Level"],
            data["Most_Used_Platform"],
            data["Purpose_Of_Use"],
            data["Grouped_country"],
        ]],
        columns=FEATURE_NAMES,
    )

    # Predict
    raw_prediction = float(model.predict(df)[0])

    # --------------------------------------------------------
    # Normalize prediction to 0-10
    # --------------------------------------------------------

    if 0 <= raw_prediction <= 10:
        score = raw_prediction

    elif 0 <= raw_prediction <= 100:
        score = raw_prediction / 10

    else:
        score = max(0.0, min(10.0, raw_prediction))

    score = round(score, 2)

    return {
        "raw_prediction": round(raw_prediction, 4),
        "score": score,
    }