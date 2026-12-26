
from urllib import response
from  fastapi.security import HTTPBasic,HTTPBasicCredentials,APIKeyHeader
from secrets import compare_digest
from fastapi import APIRouter, HTTPException, Query,Depends,status
from app.schemas import models, ModelInput,ModelOutput


router = APIRouter(prefix="/api/v1", tags=["models"])
security=HTTPBasic()
api_key_header=APIKeyHeader(name="X-API-key",auto_error=False)
valid_user={ "Username":"student",
                "Password": "labpassword"}
 
def verify_api_key(
    api_key: str | None = Depends(api_key_header),
):
    # 1. Missing key
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )

    # 2. Constant-time comparison, both values as UTF-8 bytes
    if not compare_digest(api_key.encode("utf-8"), valid_user["Password"].encode('utf-8')):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )

    # 3. Valid
    return api_key
@router.get("/api-key-protected")
def api_key_protected(
    api_key: str = Depends(verify_api_key),
):
    return {"message": "Valid API key"}

def verify_cred(credentials:HTTPBasicCredentials=Depends(security)):
    
    correct_username=compare_digest(credentials.username.encode('utf-8'), valid_user.get("Username", "").encode("utf-8"))
    correct_pass=compare_digest(credentials.password.encode("utf-8"),valid_user.get("Password","").encode("utf-8"))
    if not (correct_pass and correct_username):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate":"Basic"},
        )
    return credentials.username
@router.get("/protected")
def auth(username:str=Depends(verify_cred)):
    return f"Hello {username},you are authenticated"
    


@router.get("/models",response_model=list[ModelOutput])
def get_models():
    return models


@router.get("/models/{model_id}",response_model=ModelOutput)
def get_model(model_id: int):
    for item in models:
        if item["id"] == model_id:
            return item

    raise HTTPException(
        status_code=404,
        detail="Model does not exist",
    )


@router.post("/models", status_code=201)
def add_model(model: ModelInput):
    model_id = max(
        (item["id"] for item in models),
        default=0,
    ) + 1

    new_model = {
        "id": model_id,
        **model.model_dump(),
    }

    models.append(new_model)
    return new_model


@router.put("/models/{model_id}",response_model=ModelOutput)
def update_model(model_id: int, updated_model: ModelInput):
    for index, item in enumerate(models):
        if item["id"] == model_id:
            models[index] = {
                "id": model_id,
                **updated_model.model_dump(),
            }
            return models[index]

    raise HTTPException(
        status_code=404,
        detail="Model does not exist",
    )


@router.delete("/models/{model_id}", status_code=204)
def delete_model(model_id: int):
    for index, item in enumerate(models):
        if item["id"] == model_id:
            models.pop(index)
            return

    raise HTTPException(
        status_code=404,
        detail="Model does not exist",
    )
