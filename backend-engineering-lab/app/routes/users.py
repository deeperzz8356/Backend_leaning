import os
import jwt
from datetime import datetime,timedelta,timezone
import sqlite3
import secrets
import time
from fastapi import APIRouter,HTTPException,Response,Cookie,Depends
from pwdlib import PasswordHash
from app.database import get_connection
from app.schemas import UserCreate,UserOutput,UserLogin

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

@router.post("/login")
def login(user:UserLogin,response:Response):
    connection=get_connection()
    try:
        row=connection.execute("""SELECT id,username,pass_hash FROM  users WHERE username=?""",(user.username,)).fetchone()
        if row is None or not password_hasher.verify(user.password,row[2]):
                raise HTTPException(
                    status_code=401,
                    detail="Invalid username or password"
                )
            
        session_id=secrets.token_urlsafe(32)
        expires_at=int(time.time())+3600
        connection.execute(
            """INSERT INTO sessions(session_id,user_id,expries_at)
            VALUES (?,?,?)
            """,(session_id,row[0],expires_at)
        )
        connection.commit()
    finally:
        connection.close()
    response.set_cookie(
        key="session_id",
        value=session_id,
        max_age=3600,
        httponly=True,
        samesite="lax",
        secure=False,
    )
    
    return  { "message":"Login Successfull","Username":user.username}

def get_current_user(session_id: str |None=Cookie(default=None)):
    if session_id is None:
        raise HTTPException(
            status_code=401,
            detail="Not Authenticated"
        )
    connection=get_connection()
    try:
        row=connection.execute(
            """
            SELECT users.id,users.username
            FROM sessions
            JOIN users ON users.id=sessions.user_id
            WHERE sessions.session_id=? AND sessions.expries_at >? 
            """,(session_id,int(time.time(),))
            
        ).fetchone()
    finally:
        connection.close()
    if row is None:
        raise HTTPException(
            status_code=401,
            detail="Not Authenticated"
        )
    
    return { "id":row[0],"username":row[1]}
        
@router.get("/me")
def get_me(current_user:dict=Depends(get_current_user)):
    return current_user


@router.post("/logout")
def logout_user(response: Response, session_id:str |None=Cookie(default=None)):
    if session_id is None:
        raise HTTPException(
            status_code=401,
            detail="Not Authenticated"
        )
    connection=get_connection()
    try:
        connection.execute(
            "DELETE FROM sessions WHERE session_id = ?",
            (session_id,),
        )
        connection.commit()
    finally:
        connection.close()
    response.delete_cookie(key="session_id")
    return {"message":"User Logged out"}


    