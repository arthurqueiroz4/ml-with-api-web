import csv
import random
import numpy as np
from dataclasses import dataclass, asdict
from typing import List, Literal
from pathlib import Path

# Type aliases for sanity in this untyped language
SexType = Literal["M", "F"]
SchoolType = Literal["publica", "privada"]

@dataclass
class StudentData:
    """
    Strongly typed representation of a student record.
    I refuse to work with loose dictionaries.
    """
    idade: int
    sexo: SexType
    tipo_escola_medio: SchoolType
    nota_enem: float
    renda_familiar: float
    trabalha: int
    horas_trabalho_semana: int
    reprovacoes_1_sem: int
    bolsista: int
    distancia_campus_km: float
    evasao_ate_1ano: int

class DatasetGenerator:
    def __init__(self, num_samples: int = 1000, seed: int = 42):
        self.num_samples = num_samples
        random.seed(seed)
        np.random.seed(seed)
    
    def _generate_single_student(self) -> StudentData:
        # Basic demographics
        idade: int = int(np.random.gamma(shape=2.0, scale=2.0) + 17)
        if idade > 60: idade = 60
        
        sexo: SexType = random.choice(["M", "F"])
        tipo_escola_medio: SchoolType = random.choice(["publica", "privada"])
        
        # Socioeconomic factors
        # Renda familiar correlated with school type
        base_renda = 1.5 if tipo_escola_medio == "publica" else 4.0
        renda_familiar: float = round(max(0.5, np.random.normal(base_renda, 2.0)), 2)
        
        # Academic background
        # Higher income slightly correlates with higher ENEM
        base_enem = 500 + (renda_familiar * 10)
        nota_enem: float = round(min(1000, max(0, np.random.normal(base_enem, 80))), 2)
        
        # University life
        distancia_campus_km: float = round(max(0.5, np.random.exponential(15)), 1)
        
        bolsista: int = 1 if (tipo_escola_medio == "publica" or renda_familiar < 3.0) and random.random() > 0.3 else 0
        
        # Work
        # Older students or lower income more likely to work
        work_prob = 0.2
        if idade > 20: work_prob += 0.3
        if renda_familiar < 2.0: work_prob += 0.3
        
        trabalha: int = 1 if random.random() < work_prob else 0
        horas_trabalho_semana: int = 0
        if trabalha:
            horas_trabalho_semana = random.choice([20, 30, 40, 44])
            
        # Academic performance in 1st semester
        # Working and long commute hurts performance
        fail_prob = 0.1
        if trabalha: fail_prob += 0.2
        if distancia_campus_km > 30: fail_prob += 0.1
        if nota_enem < 500: fail_prob += 0.1
        
        reprovacoes_1_sem: int = 0
        if random.random() < fail_prob:
            reprovacoes_1_sem = random.randint(1, 5)
            
        # Target: Evasão
        # Logic for evasion risk to make the model learnable
        # We need strong signals to reach AUC > 0.75
        risk_score = -2.0 # Base log-odds (baseline survival)

        # Strong factors
        if reprovacoes_1_sem > 0:
            risk_score += 2.5 * reprovacoes_1_sem  # Failing is bad
        
        if renda_familiar < 1.5:
            risk_score += 1.5  # Low income risk
        
        if trabalha == 1:
             risk_score += 1.0  # Working adds pressure
             if horas_trabalho_semana > 30:
                 risk_score += 1.0 # Too much work
        
        # Protective factors
        if bolsista == 1:
            risk_score -= 1.5 # Financial aid helps
            
        if nota_enem > 700:
            risk_score -= 1.0 # Good students stay
            
        risk_score += (distancia_campus_km / 50.0) # Long commute slightly bad
        
        # Add some noise
        risk_score += np.random.normal(0, 0.5)
        
        # Sigmoid
        probability = 1 / (1 + np.exp(-risk_score))
        evasao_ate_1ano: int = 1 if random.random() < probability else 0

        return StudentData(
            idade=idade,
            sexo=sexo,
            tipo_escola_medio=tipo_escola_medio,
            nota_enem=nota_enem,
            renda_familiar=renda_familiar,
            trabalha=trabalha,
            horas_trabalho_semana=horas_trabalho_semana,
            reprovacoes_1_sem=reprovacoes_1_sem,
            bolsista=bolsista,
            distancia_campus_km=distancia_campus_km,
            evasao_ate_1ano=evasao_ate_1ano
        )

    def generate(self, output_path: str) -> None:
        students: List[StudentData] = [self._generate_single_student() for _ in range(self.num_samples)]
        
        # Ensure directory exists
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = list(asdict(students[0]).keys())
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for student in students:
                writer.writerow(asdict(student))
        
        print(f"Successfully generated {self.num_samples} records at {output_path}")

if __name__ == "__main__":
    generator = DatasetGenerator(num_samples=5000)
    generator.generate("app/data/alunos.csv")

