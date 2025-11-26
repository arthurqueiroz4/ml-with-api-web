from fastapi import HTTPException, status
from app.schemas.student_schema import StudentInput
from app.schemas.prediction_schema import PredictionOutput
from app.models.student import Student
from app.services.ml_service import ml_service

class PredictionController:
    
    @staticmethod
    def predict_evasion(input_data: StudentInput) -> PredictionOutput:
        try:
            # 1. Convert Schema to Domain Entity
            student_entity = Student(
                idade=input_data.idade,
                sexo=input_data.sexo,
                tipo_escola_medio=input_data.tipo_escola_medio,
                nota_enem=input_data.nota_enem,
                renda_familiar=input_data.renda_familiar,
                trabalha=input_data.trabalha,
                horas_trabalho_semana=input_data.horas_trabalho_semana,
                reprovacoes_1_sem=input_data.reprovacoes_1_sem,
                bolsista=input_data.bolsista,
                distancia_campus_km=input_data.distancia_campus_km
            )
            
            # 2. Call ML Service
            prob, pred_class = ml_service.predict(student_entity)
            
            # 3. Return Response Schema
            return PredictionOutput(
                prob_evasao=round(prob, 4),
                classe_prevista=pred_class,
                threshold=0.5
            )
            
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Prediction error: {str(e)}"
            )

