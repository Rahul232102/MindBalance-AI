
from pathlib import Path

import joblib
import pandas as pd


# ============================================================
# PATH CONFIGURATION
# ============================================================

# Location of this prediction.py file
BACKEND_DIR = Path(__file__).resolve().parent

# Main project directory
PROJECT_DIR = BACKEND_DIR.parent


# ============================================================
# MODEL PATH
# ============================================================

# First preference: model folder in project root
# Second preference: model folder inside backend

MODEL_LOCATIONS = [
    PROJECT_DIR / "model" / "trained_model.pkl",
    BACKEND_DIR / "model" / "trained_model.pkl",
]

MODEL_PATH = next(
    (
        path
        for path in MODEL_LOCATIONS
        if path.is_file()
    ),
    None
)


# ============================================================
# CHECK MODEL FILE
# ============================================================

if MODEL_PATH is None:

    searched_paths = "\n".join(
        str(path) for path in MODEL_LOCATIONS
    )

    raise FileNotFoundError(
        "Trained ML model could not be found.\n"
        "Expected trained_model.pkl at one of these locations:\n"
        f"{searched_paths}"
    )


# ============================================================
# LOAD TRAINED MODEL
# ============================================================

try:

    model = joblib.load(MODEL_PATH)

    print("ML model loaded successfully!")
    print(f"Model location: {MODEL_PATH}")

except Exception as error:

    raise RuntimeError(
        f"Failed to load ML model: {error}"
    ) from error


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
# PREDICTION FUNCTION
# ============================================================

def predict(data: dict):

    # Check that all required features are present
    missing_features = [
        feature
        for feature in FEATURE_NAMES
        if feature not in data
    ]

    if missing_features:

        raise ValueError(
            f"Missing input features: {missing_features}"
        )

    # Create DataFrame using exact training feature order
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

    # Generate prediction
    raw_prediction = float(model.predict(df)[0])

    # ========================================================
    # NORMALIZE PREDICTION TO 0-10
    # ========================================================

    if 0 <= raw_prediction <= 10:

        score = raw_prediction

    elif 0 <= raw_prediction <= 100:

        score = raw_prediction / 10

    else:

        score = max(
            0.0,
            min(10.0, raw_prediction)
        )

    score = round(score, 2)

    # ========================================================
    # RETURN RESULT
    # ========================================================

    return {
        "raw_prediction": round(raw_prediction, 4),
        "score": score,
    }
