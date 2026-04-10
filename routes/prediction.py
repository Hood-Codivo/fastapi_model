from fastapi import APIRouter
from schemas.prediction import PredictionInput
from services.model_service import (predict_risk, get_model_info)
router = APIRouter()

@router.post("/predict")
def predict(data: PredictionInput):
    result = predict_risk(
        data.age,
        data.salary,
        data.experience
    )

    return {
        "prediction": result
    }

@router.get("/health")
def health_check():
    return{
        "status": "ok",
        "message": "API is healthy"
    }


@router.get("/model-info")
async def model_info():
    return get_model_info()