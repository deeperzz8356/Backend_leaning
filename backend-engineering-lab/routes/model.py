from fastapi import FastAPI, HTTPException, Query

app = FastAPI()


@app.get('/health')
def health_check():
    return { "status":"ok"}

@app.get("/models")
def get_models():
    return  models

@app.get("/models/{id}")
def get_models(id: int):
    for model in models:
        if model["id"] == id:
            return model
    raise HTTPException(status_code=404, detail="Model does not exist")   


    
@app.post("/models", status_code=201)
def add_model(model: model):
    model_id = max((item["id"] for item in models), default=0) + 1

    new_model = {"id": model_id, **model.model_dump()}
    models.append(new_model)

    return new_model
# @app.put("/model/{id}")
# def update_model(id:int,model:model):
#     matched_id = [item["id"] == id for item in models]
#     models[id].update(model)
#     return model[id]
#     raise HTTPException(
#         status_code=404,
#         detail="Model Doesnt exist"
#     )
@app.put("/model/{id}")
def update_model(id:int,model:model):
    for i,m in enumerate(models):
        if m["id"]==id:
            models[i]=model.model_dump()
    return models[i]

    
    raise HTTPException(
        status_code=404,
        detail="Model Doesnt exist"
    )
        
@app.delete("/delete_model")
def delete_model(id:int | None= Query(None),
                 name:list[str] | None= Query(None),
                 provider:str| None= Query(None)):
    if id is None and name is None and provider is None:
        raise HTTPException(
            status_code=422,
            detail="At least one of 'id', 'name', or 'provider' is required"
        )

    matches = [
        item for item in models
        if (id is None or item["id"] == id)
        and (name is None or item["name"] in name)
        and (provider is None or item["provider"] == provider)
    ]
    for item in matches:
        models.remove(item)
    return f"Models deleted successfully: {len(matches)}"
    

    
    