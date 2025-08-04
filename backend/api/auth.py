"""
API router for authentication operations.

This module includes minimal user registration and login endpoints.
The implementation is skeletal and should be replaced with a secure
authentication mechanism using hashed passwords and JWT tokens.
"""

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from ..services.user_service import authenticate_user, create_user
from ..utils.token_utils import create_token

router = APIRouter()


class UserCredentials(BaseModel):
    username: str
    password: str


@router.post("/login")
async def login(credentials: UserCredentials) -> dict:
    user = authenticate_user(credentials.username, credentials.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_token(user_id=user["id"])
    return {"access_token": token}


@router.post("/register")
async def register(credentials: UserCredentials) -> dict:
    user = create_user(credentials.username, credentials.password)
    return {"user": user}