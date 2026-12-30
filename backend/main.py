from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import HTTPException

from pydantic import BaseModel, Field


try:
    from .prediction import predict
    from .recommendations import generate_recommendations
    from .chatbot import chat

except ImportError:
    from prediction import predict
    from recommendations import generate_recommendations
    from chatbot import chat


# ============================================================
# APPLICATION
# ============================================================

app = FastAPI(
    title="MindBalance AI API",
    description="Digital Wellbeing Machine Learning API",
    version="1.0.0",
)


# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:5501",
        "http://localhost:5501",
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)


# ============================================================
# REQUEST MODELS
# ============================================================

class PredictionRequest(BaseModel):

    Study_Hours: float = Field(
        ...,
        ge=0,
        le=16
    )

    Age: float = Field(
        ...,
        ge=13,
        le=70
    )

    Avg_Daily_Usage_Hours: float = Field(
        ...,
        ge=0,
        le=16
    )

    Daily_Unlocks: int = Field(
        ...,
        ge=0,
        le=300
    )

    Physical_Activity_Hours: float = Field(
        ...,
        ge=0,
        le=8
    )

    Sleep_Hours_Per_Night: float = Field(
        ...,
        ge=2,
        le=12
    )

    Stress_Level: str

    Gender: str

    Academic_Level: str

    Most_Used_Platform: str

    Purpose_Of_Use: str

    Grouped_country: str


class ChatRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=1,
        max_length=1000
    )


# ============================================================
# ROOT
# ============================================================

@app.get("/")
def root():

    return {
        "application": "MindBalance AI",
        "status": "running",
        "message": "Backend API is working."
    }


# ============================================================
# HEALTH
# ============================================================

@app.get("/api/health")
def health():

    return {
        "status": "ok",
        "application": "MindBalance AI"
    }


# ============================================================
# PREDICTION
# ============================================================

@app.post("/api/predict")
def make_prediction(request: PredictionRequest):

    try:

        data = request.model_dump()

        prediction_result = predict(data)

        score = prediction_result["score"]

        recommendations = generate_recommendations(
            data,
            score
        )

        return {
            "success": True,
            "prediction": {
                **prediction_result,
                **recommendations
            }
        }

    except Exception as error:

        print("Prediction error:", error)

        raise HTTPException(
            status_code=500,
            detail="Prediction failed. Please check the model and input data."
        )


# ============================================================
# CHATBOT
# ============================================================

@app.post("/api/chat")
def chatbot(request: ChatRequest):

    try:

        result = chat(request.question)

        return result

    except Exception as error:

        print("Chatbot error:", error)

        return {
            "success": True,
            "label": "general question",
            "source": "local",
            "answer": (
                "I am having trouble reaching the AI service right now, "
                "but I can still help with digital wellbeing, sleep, "
                "screen time, study habits and healthy routines."
            )
        }