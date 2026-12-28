from fastapi import FastAPI
from app.routes.model import router as models_router
from app.routes.users import router as users_router
from app.database import initialize_database

app = FastAPI(
    title="Backend Engineering Lab",
    description="Practice REST APIs, validation, and authentication.",
    version="1.0.0",
)

initialize_database()

@app.get("/health")
def health_check():
    return {"status": "ok"}


app.include_router(models_router)
app.include_router(users_router)