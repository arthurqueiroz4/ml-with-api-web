import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Evasão Prediction API"
    VERSION: str = "1.0.0"
    MODEL_PATH: str = os.path.join("app", "model", "logistic_model.pkl")
    
    class Config:
        case_sensitive = True

settings = Settings()

