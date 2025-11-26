import joblib
import pandas as pd
import os
from app.core.config import settings
from app.models.student import Student
from typing import Tuple

class MLService:
    def __init__(self):
        self.model = None
        self._load_model()

    def _load_model(self):
        if not os.path.exists(settings.MODEL_PATH):
            raise FileNotFoundError(f"Model file not found at {settings.MODEL_PATH}. Please train the model first.")
        
        try:
            self.model = joblib.load(settings.MODEL_PATH)
            print(f"Model loaded successfully from {settings.MODEL_PATH}")
        except Exception as e:
            raise RuntimeError(f"Failed to load model: {str(e)}")

    def predict(self, student: Student) -> Tuple[float, int]:
        """
        Returns (probability, class)
        """
        if not self.model:
            self._load_model()

        # Convert domain entity to DataFrame expected by the model pipeline
        data = {
            "idade": [student.idade],
            "sexo": [student.sexo],
            "tipo_escola_medio": [student.tipo_escola_medio],
            "nota_enem": [student.nota_enem],
            "renda_familiar": [student.renda_familiar],
            "trabalha": [student.trabalha],
            "horas_trabalho_semana": [student.horas_trabalho_semana],
            "reprovacoes_1_sem": [student.reprovacoes_1_sem],
            "bolsista": [student.bolsista],
            "distancia_campus_km": [student.distancia_campus_km]
        }
        
        df = pd.DataFrame(data)
        
        try:
            # The pipeline handles preprocessing (OneHotEncoder, StandardScaler)
            prob = float(self.model.predict_proba(df)[:, 1][0])
            # We apply threshold manually in controller if needed, but model.predict uses 0.5 by default usually
            # However, let's just return prob and let controller decide or return default class
            pred_class = int(self.model.predict(df)[0])
            
            return prob, pred_class
        except Exception as e:
            raise RuntimeError(f"Prediction failed: {str(e)}")

ml_service = MLService()

