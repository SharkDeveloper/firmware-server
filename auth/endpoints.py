from fastapi import Depends, HTTPException, status, APIRouter
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import Annotated

from .config import JWT_ACCESS_TOKEN_EXPIRE_MINUTES
from db.database import Database
from models.users import User
from .schemas import UserCreate, UserDelete, StatusResponse, TokenResponse
from .docs.auth_requests import request_register, request_del_user, request_token
from .security import (
    pwd_context,
    create_access_token,
    get_current_user,
    authenticate_user,
)

import datetime


router = APIRouter()


@router.post("/auth/register", **request_register, response_model=StatusResponse)
async def register_user(
    user: UserCreate,
    db: Session = Depends(Database),
    current_user: User = Depends(get_current_user),
) -> dict:
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=403,
            detail="Только суперпользователь может добавлять новых пользователей",
        )
    hashed_password = pwd_context.hash(user.hashed_password)
    result = db.register_user(user, hashed_password)
    if not result:
        raise HTTPException(status_code=400, detail="Такой пользователь уже существует")
    return {
        "status": "Success",
    }


@router.post("/auth/token", **request_token, response_model=TokenResponse)
async def login_for_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Session = Depends(Database),
) -> dict:
    user = await authenticate_user(form_data.username, form_data.password, db)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверное имя пользователя или пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = datetime.timedelta(
        minutes=float(JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    access_token = await create_access_token(
        data={"sub": user.login}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/auth/delelte_user", **request_del_user, response_model=StatusResponse)
async def delete_user(
    user: UserDelete,
    db: Session = Depends(Database),
    current_user: User = Depends(get_current_user),
) -> dict:
    if current_user.is_superuser:
        raise HTTPException(
            status_code=403,
            detail="Только суперпользователь может удалять пользователей",
        )
    db.del_user(user.login)
    return {
        "status": "Success",
    }
