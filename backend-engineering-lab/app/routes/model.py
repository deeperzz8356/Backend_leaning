
from urllib import response

from fastapi import APIRouter, HTTPException, Query
from app.schemas import models, ModelInput,ModelOutput

router = APIRouter(prefix="/api/v1", tags=["models"])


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


@router.put("/models/{model_id}",response_output=ModelOutput)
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
