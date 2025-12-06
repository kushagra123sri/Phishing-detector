from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Literal
import random

# ✅ Correct imports from your ML model module
from model import load_model, predict_url as model_predict

app = FastAPI(
    title="PhishGuard AI Service",
    description="AI microservice for URL phishing detection",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO: restrict in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PredictRequest(BaseModel):
    url: str


class PredictResponse(BaseModel):
    riskLevel: Literal["safe", "low", "medium", "high", "critical"]
    score: int
    explanation: str


# ---------- LOAD MODEL ON STARTUP ----------

MODEL = None
SCALER = None


@app.on_event("startup")
async def load_ml_artifacts():
    global MODEL, SCALER
    try:
        MODEL, SCALER = load_model()
        if MODEL is not None and SCALER is not None:
            print("✅ ML model and scaler loaded successfully on startup")
        else:
            print("⚠️ ML model files not found. Service will use mock predictions.")
    except Exception as e:
        print(f"❌ Error loading ML model: {str(e)}")
        print("⚠️ Service will use mock predictions.")
        MODEL, SCALER = None, None


# ---------- MOCK FALLBACK (USED ONLY IF MODEL NOT LOADED) ----------

def generate_mock_prediction(url: str) -> dict:
    suspicious_keywords = ["free", "win", "verify", "secure", "login", "update", "urgent"]
    has_suspicious = any(w in url.lower() for w in suspicious_keywords)
    has_digits_in_host = any(ch.isdigit() for ch in url)

    if has_suspicious or has_digits_in_host:
        score = random.randint(65, 95)
    else:
        score = random.randint(5, 50)

    if score < 20:
        risk_level = "safe"
        explanation = "Mock: URL appears safe."
    elif score < 40:
        risk_level = "low"
        explanation = "Mock: Low risk indicators."
    elif score < 60:
        risk_level = "medium"
        explanation = "Mock: Moderate risk indicators."
    elif score < 80:
        risk_level = "high"
        explanation = "Mock: High risk indicators."
    else:
        risk_level = "critical"
        explanation = "Mock: Critical risk indicators."

    return {
        "riskLevel": risk_level,
        "score": score,
        "explanation": explanation,
    }


@app.get("/")
async def root():
    return {
        "status": "ok",
        "service": "PhishGuard AI Service",
        "version": "1.0.0"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "modelLoaded": MODEL is not None
    }


@app.post("/predict", response_model=PredictResponse)
async def predict_url_risk(request: PredictRequest):
    try:
        if not request.url or not request.url.strip():
            raise HTTPException(status_code=400, detail="URL is required")

        # ✅ Prefer REAL ML model if loaded
        if MODEL is not None and SCALER is not None:
            try:
                result = model_predict(request.url, MODEL, SCALER)
            except Exception as model_error:
                print(f"⚠️ Model prediction error: {str(model_error)}")
                print("🔁 Falling back to mock prediction")
                result = generate_mock_prediction(request.url)
        else:
            # 🔁 Fallback to mock if model not loaded
            print("⚠️ Using mock prediction (model not loaded)")
            result = generate_mock_prediction(request.url)

        return PredictResponse(**result)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
