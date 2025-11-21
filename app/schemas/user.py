from typing import Optional
from pydantic import BaseModel, EmailStr, ConfigDict


class UserBase(BaseModel):
    nome: str
    email: EmailStr


class UserCreate(UserBase):
    senha: str


class UserLogin(BaseModel):
    email: EmailStr
    senha: str


class UserResponse(UserBase):
    id: int

    # Pydantic v2 – substitui orm_mode = True
    model_config = ConfigDict(from_attributes=True)
