from pydantic import BaseModel



class ModelInput(BaseModel):
    name: str
    provider: str
    available: bool
class ModelOutput(BaseModel):
    id:str
    name: str
    provider: str
    available: bool


models = [
    {
        "id": 1,
        "name": "llama-3",
        "provider": "local",
        "available": True,
    },
    {
        "id": 2,
        "name": "gpt-3",
        "provider": "cloud",
        "available": False,
    },
]