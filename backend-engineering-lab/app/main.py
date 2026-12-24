

from fastapi import APIRouter, FastAPI

app = FastAPI()
api_router = APIRouter()


@api_router.get("/")
def read_root():
	return {"message": "API is running"}


app.include_router(api_router)



