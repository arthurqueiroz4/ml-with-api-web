import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, recall_score, precision_score, f1_score, roc_auc_score, roc_curve
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from pathlib import Path
from typing import Tuple, Dict, Any

# Constants for typing and configuration
TEST_SIZE: float = 0.3
RANDOM_STATE: int = 42
MODEL_PATH: str = "app/model/logistic_model.pkl"
DATA_PATH: str = "app/data/alunos.csv"

class ModelTrainer:
    """
    Class responsible for training the logistic regression model.
    Encapsulates the entire ML pipeline.
    """
    
    def __init__(self, data_path: str):
        self.data_path = data_path
        self.model = None
        self.metrics: Dict[str, float] = {}

    def load_data(self) -> pd.DataFrame:
        print(f"Loading data from {self.data_path}...")
        return pd.read_csv(self.data_path)

    def _build_pipeline(self) -> Pipeline:
        """
        Constructs the sklearn pipeline with preprocessing and the model.
        """
        # Numeric features to be scaled
        numeric_features = [
            "idade", "nota_enem", "renda_familiar", 
            "horas_trabalho_semana", "reprovacoes_1_sem", 
            "distancia_campus_km"
        ]
        
        # Categorical features to be encoded
        categorical_features = ["sexo", "tipo_escola_medio"]
        
        # Binary features (already 0/1) can pass through or be scaled. 
        # Scaling binary features is sometimes debated, but standard scaler handles them fine for LogisticRegression.
        # "trabalha", "bolsista" are binary.
        
        numeric_transformer = StandardScaler()
        categorical_transformer = OneHotEncoder(drop="first", handle_unknown="ignore")

        preprocessor = ColumnTransformer(
            transformers=[
                ("num", numeric_transformer, numeric_features),
                ("cat", categorical_transformer, categorical_features),
                ("passthrough", "passthrough", ["trabalha", "bolsista"])
            ]
        )

        clf = Pipeline(
            steps=[
                ("preprocessor", preprocessor),
                ("classifier", LogisticRegression(random_state=RANDOM_STATE))
            ]
        )
        
        return clf

    def train(self) -> None:
        df = self.load_data()
        
        X = df.drop(columns=["evasao_ate_1ano"])
        y = df["evasao_ate_1ano"]
        
        # Stratified split
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y
        )
        
        self.model = self._build_pipeline()
        print("Training model...")
        self.model.fit(X_train, y_train)
        
        # Evaluation
        print("Evaluating model...")
        y_pred = self.model.predict(X_test)
        y_prob = self.model.predict_proba(X_test)[:, 1]
        
        self.metrics = {
            "accuracy": accuracy_score(y_test, y_pred),
            "recall": recall_score(y_test, y_pred),
            "precision": precision_score(y_test, y_pred),
            "f1": f1_score(y_test, y_pred),
            "auc_roc": roc_auc_score(y_test, y_prob)
        }
        
        self._print_metrics()
        self._save_model()

    def _print_metrics(self) -> None:
        print("\nModel Metrics:")
        for k, v in self.metrics.items():
            print(f"{k.upper()}: {v:.4f}")

    def _save_model(self) -> None:
        Path(MODEL_PATH).parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self.model, MODEL_PATH)
        print(f"\nModel saved to {MODEL_PATH}")

if __name__ == "__main__":
    trainer = ModelTrainer(DATA_PATH)
    trainer.train()

