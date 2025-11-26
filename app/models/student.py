from dataclasses import dataclass

@dataclass
class Student:
    """
    Domain entity representing a Student.
    Decouples the business logic from the API schema.
    """
    idade: int
    sexo: str
    tipo_escola_medio: str
    nota_enem: float
    renda_familiar: float
    trabalha: int
    horas_trabalho_semana: int
    reprovacoes_1_sem: int
    bolsista: int
    distancia_campus_km: float

