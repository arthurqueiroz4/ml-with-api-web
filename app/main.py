from fastapi import FastAPI
from app.core.config import settings
from app.views import prediction_view

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="API for Student Evasion Prediction using Logistic Regression"
)

# Include Routers
app.include_router(prediction_view.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Evasion Prediction API. Visit /docs for Swagger UI."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

