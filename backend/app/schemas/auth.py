from pydantic import BaseModel, EmailStr, Field

from app.schemas.user import UserResponse


class RegisterRequest(BaseModel):
    email: EmailStr
    username: str = Field(
        min_length=3,
        max_length=80,
        examples=["vaanathy"],
    )
    full_name: str | None = Field(
        default=None,
        max_length=120,
        examples=["Vaanathy Thanesh"],
    )
    password: str = Field(
        min_length=8,
        max_length=128,
        examples=["StrongPassword123"],
    )


class RegisterResponse(BaseModel):
    status: str
    message: str
    data: UserResponse


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(
        min_length=8,
        max_length=128,
        examples=["StrongPassword123"],
    )


class TokenData(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class LoginResponse(BaseModel):
    status: str
    message: str
    data: TokenData


class MeResponse(BaseModel):
    status: str
    message: str
    data: UserResponse