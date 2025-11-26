from pydantic import BaseModel, Field

class PredictionOutput(BaseModel):
    prob_evasao: float = Field(..., description="Probabilidade de evasão (0.0 a 1.0)")
    classe_prevista: int = Field(..., description="1 para evasão prevista, 0 para permanência")
    threshold: float = Field(0.5, description="Limiar de decisão utilizado")

