from fastapi import APIRouter, Depends
from app.schemas.student_schema import StudentInput
from app.schemas.prediction_schema import PredictionOutput
from app.controllers.prediction_controller import PredictionController
from app.services.ml_service import ml_service

router = APIRouter()

@router.get("/health")
async def health_check():
    """
    Checks the status of the API and the ML model.
    """
    model_status = ml_service.model is not None
    return {
        "status": "ok", 
        "model_loaded": model_status
    }

@router.post("/predict", response_model=PredictionOutput)
async def predict(input_data: StudentInput):
    """
    Predicts the probability of student evasion based on socio-economic and academic data.
    """
    return PredictionController.predict_evasion(input_data)

