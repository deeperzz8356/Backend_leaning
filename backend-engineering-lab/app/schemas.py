from unittest.mock import Base

from pydantic import BaseModel,Field


class UserCreate(BaseModel):
    username: str =Field(min_length=3,max_length=50)
    password: str =Field(min_length=8,max_length=50)
    
class UserOutput(BaseModel):
    id:int
    username:str
    
class ModelInput(BaseModel):
    name: str
    provider: str
    available: bool
class ModelOutput(BaseModel):
    id:int
    name: str
    provider: str
    available: bool

class UserLogin(BaseModel):
    username: str
    password:str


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