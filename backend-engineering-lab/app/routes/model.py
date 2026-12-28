from  fastapi.security import HTTPBasic,HTTPBasicCredentials,APIKeyHeader
from secrets import compare_digest
from fastapi import APIRouter, HTTPException, Query,Depends,status
from app.schemas import models, ModelInput,ModelOutput
from app.database import get_connection


router = APIRouter(prefix="/api/v1", tags=["models"])
security=HTTPBasic()
api_key_header=APIKeyHeader(name="X-API-key",auto_error=False)
valid_user={ "Username":"student",
                "Password": "labpassword"}
LAB_API_KEY = "lab-secret-key"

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
    if not compare_digest(api_key.encode("utf-8"), LAB_API_KEY.encode('utf-8')):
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
    connection = get_connection()

    cursor = connection.execute("SELECT id, name, provider, available FROM models")
    rows = cursor.fetchall()
    connection.close()
    return [
        {"id": r[0], "name": r[1], "provider": r[2], "available": bool(r[3])}
        for r in rows
    ]

@router.get("/models/{model_id}",response_model=ModelOutput)
def get_model(model_id: int):
        connection=get_connection()
        r=connection.execute(
                """SELECT id,name,provider,available FROM models WHERE id =?""",(model_id,)
            ).fetchone()
        connection.close()
        if r is None:
             raise HTTPException(
                status_code=404,
                detail="Model does not exist",
            )
        return   {"id": r[0], "name": r[1], "provider": r[2], "available": bool(r[3])}
       
       


@router.post("/models", status_code=201)
def add_model(model: ModelInput):
    connection=get_connection()
    try:
        cursor =connection.execute(
            """
            INSERT INTO models(name,provider,available)
            VALUES (?,?,?)
            """,(model.name,model.provider,int(model.available))
            
        )
        connection.commit()
        model_id=cursor.lastrowid
    finally:
        connection.close()
    return {"id":model_id,"name":model.name,"provider":model.provider,"available":model.available}
    


@router.put("/models/{model_id}",response_model=ModelOutput)
def update_model(model_id: int, updated_model: ModelInput):
    connection=get_connection()
    try:
        connection.execute(
            """ UPDATE models SET name=?,provider=?,available=? WHERE id=?""",
            (updated_model.name,updated_model.provider,int(updated_model.available),model_id)
        )
        connection.commit()
    finally:
        connection.close()
    connection=get_connection()
    r=connection.execute(
        """SELECT id,name,provider,available FROM models WHERE id =?""",(model_id,)
    ).fetchone()
    connection.close()
    if r is None:
     raise HTTPException(
        status_code=404,
        detail="Model does not exist",
    )
    return   {"id": r[0], "name": r[1], "provider": r[2], "available": bool(r[3])}



@router.delete("/models/{model_id}")
def delete_model(model_id: int):
    connection=get_connection()
    try:
        cursor=connection.execute(
            """ DELETE FROM models WHERE id=?""",(model_id,)
        )
        connection.commit()
    finally:
        connection.close()
    if cursor.rowcount==0:
        
     raise HTTPException(
        status_code=404,
        detail="Model does not exist",
    )
    return {"Model deleted sucessfully"}
