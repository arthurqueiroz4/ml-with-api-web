from pydantic import BaseModel, Field, ConfigDict
from typing import Literal

class StudentInput(BaseModel):
    idade: int = Field(..., ge=16, le=100, description="Idade do aluno")
    sexo: Literal["M", "F"] = Field(..., description="Sexo biológico")
    tipo_escola_medio: Literal["publica", "privada"] = Field(..., description="Tipo de escola do ensino médio")
    nota_enem: float = Field(..., ge=0, le=1000, description="Nota do ENEM")
    renda_familiar: float = Field(..., ge=0, description="Renda familiar em salários mínimos")
    trabalha: int = Field(..., ge=0, le=1, description="1 se trabalha, 0 caso contrário")
    horas_trabalho_semana: int = Field(..., ge=0, description="Horas de trabalho semanal")
    reprovacoes_1_sem: int = Field(..., ge=0, description="Número de reprovações no 1º semestre")
    bolsista: int = Field(..., ge=0, le=1, description="1 se é bolsista, 0 caso contrário")
    distancia_campus_km: float = Field(..., ge=0, description="Distância da residência ao campus em km")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "idade": 19,
                "sexo": "F",
                "tipo_escola_medio": "publica",
                "nota_enem": 650.5,
                "renda_familiar": 2.0,
                "trabalha": 1,
                "horas_trabalho_semana": 30,
                "reprovacoes_1_sem": 2,
                "bolsista": 0,
                "distancia_campus_km": 12.3
            }
        }
    )

