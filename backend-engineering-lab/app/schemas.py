from pydantic import BaseModel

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
class model(BaseModel):
    name: str
    provider: str
    available: bool