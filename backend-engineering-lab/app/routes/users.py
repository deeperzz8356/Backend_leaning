import sqlite3
from fastapi import APIRouter,HTTPException
from pwdlib import PasswordHash
from app.database import get_connection
from app.schemas import UserCreate,UserOutput

router=APIRouter(prefix="/api/v1",tags=["users"])
password_hasher=PasswordHash.recommended()

@router.post("/users", response_model=UserOutput, status_code=201)
def create_user(user: UserCreate):
    hashed_password = password_hasher.hash(user.password)
    connection=get_connection()
    try:
        cursor=connection.execute(
            """ INSERT INTO users(username,pass_hash)
                VALUES (?,?)
                """,(user.username,hashed_password)
        )
        connection.commit()
        user_id=cursor.lastrowid
    except sqlite3.IntegrityError:
            raise HTTPException(
                status_code=409,
                detail="Username already exists"
            )
        
    finally:
        connection.close()
    
    return { "id":user_id,"username":user.username}


    