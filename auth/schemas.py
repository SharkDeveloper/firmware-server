from pydantic import BaseModel
from typing import Union
from fastapi import status

class TokenData(BaseModel):
    login: Union[str] = None

class UserCreate(BaseModel):
    login: str
    hashed_password: str
    is_superuser: bool = False

class UserDelete(BaseModel):
    login: str

class StatusResponse(BaseModel):
    status: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
