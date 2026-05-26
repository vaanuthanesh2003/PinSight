from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.core.security import create_access_token
from app.db.database import get_db
from app.models.user import User
from app.schemas.auth import (
    LoginRequest,
    LoginResponse,
    MeResponse,
    RegisterRequest,
    RegisterResponse,
)
from app.services.user_service import UserService


router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


@router.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_user(
    request: RegisterRequest,
    db: Session = Depends(get_db),
):
    user = UserService.register_user(db=db, request=request)

    return {
        "status": "success",
        "message": "User registered successfully",
        "data": user,
    }


@router.post(
    "/login",
    response_model=LoginResponse,
)
def login_user(
    request: LoginRequest,
    db: Session = Depends(get_db),
):
    user = UserService.authenticate_user(db=db, request=request)

    access_token = create_access_token(
        subject=str(user.id),
        additional_claims={
            "email": user.email,
            "username": user.username,
        },
    )

    return {
        "status": "success",
        "message": "User logged in successfully",
        "data": {
            "access_token": access_token,
            "token_type": "bearer",
            "user": user,
        },
    }


@router.get(
    "/me",
    response_model=MeResponse,
)
def get_me(
    current_user: User = Depends(get_current_user),
):
    return {
        "status": "success",
        "message": "Current user retrieved successfully",
        "data": current_user,
    }