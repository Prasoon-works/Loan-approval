from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import Dict, Any
import pandas as pd
import joblib
import json
import numpy as np
from pathlib import Path

from api.document_parser import extract_fields_from_pdf

MODELS_DIR = Path(__file__).resolve().parent.parent / "models"

app = FastAPI(title="Loan Risk Scoring API", version="1.1.0")

# Load artifacts once at startup
preprocessor = joblib.load(MODELS_DIR / "preprocessor.pkl")
calibrated = joblib.load(MODELS_DIR / "calibrated_classifier.pkl")
with open(MODELS_DIR / "threshold.json") as f:
    THRESHOLD_CONFIG = json.load(f)

THRESHOLD = THRESHOLD_CONFIG["cost_optimal_threshold"]
EXPECTED_COLS = list(preprocessor.feature_names_in_)


class LoanApplication(BaseModel):
    features: Dict[str, Any]


class PredictionResponse(BaseModel):
    default_probability: float
    decision: str
    threshold_used: float
    risk_band: str


def score_features(features: dict) -> dict:
    # 1. Hard business rule: Debt-to-Income sanity check
    income = features.get("AMT_INCOME_TOTAL")
    credit = features.get("AMT_CREDIT")
    if income is not None and credit is not None:
        try:
            income_f = float(income)
            credit_f = float(credit)
            if income_f > 0 and (credit_f / income_f) > 20:
                return {
                    "default_probability": 0.99,
                    "decision": "REJECT",
                    "threshold_used": THRESHOLD,
                    "risk_band": "VERY_HIGH",
                }
        except (TypeError, ValueError):
            pass

    # 2. Align incoming partial features to the exact training columns.
    #    Missing ones become NaN and are imputed by the saved preprocessor.
    aligned = {col: features.get(col, np.nan) for col in EXPECTED_COLS}

    df = pd.DataFrame([aligned])
    X_transformed = preprocessor.transform(df)
    proba = float(calibrated.predict_proba(X_transformed)[:, 1][0])

    decision = "REJECT" if proba >= THRESHOLD else "APPROVE"
    if proba < 0.08:
        band = "LOW"
    elif proba < THRESHOLD:
        band = "MEDIUM"
    elif proba < 0.35:
        band = "HIGH"
    else:
        band = "VERY_HIGH"

    return {
        "default_probability": round(proba, 4),
        "decision": decision,
        "threshold_used": THRESHOLD,
        "risk_band": band,
    }


@app.get("/")
def root():
    return {"message": "Loan Risk API is running. Visit /docs for Swagger UI."}


@app.get("/health")
def health():
    return {"status": "ok", "threshold": THRESHOLD}


@app.post("/predict", response_model=PredictionResponse)
def predict(application: LoanApplication):
    try:
        return PredictionResponse(**score_features(application.features))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction failed: {str(e)}")


@app.post("/predict-from-document")
async def predict_from_document(file: UploadFile = File(...)):
    try:
        content = await file.read()
        extracted = extract_fields_from_pdf(content)
        if not extracted:
            raise HTTPException(
                status_code=400,
                detail="Could not extract fields from document. Ensure PDF contains text like 'Income: 50000'.",
            )
        result = score_features(extracted)
        return {"extracted_fields": extracted, **result}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Document processing failed: {str(e)}")
