from fastapi import FastAPI
from app.routes.model import router as models_router

app = FastAPI(
    title="Backend Engineering Lab",
    description="Practice REST APIs, validation, and authentication.",
    version="1.0.0",
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


app.include_router(models_router)