from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
import enum
class Role_Choices(str, enum.Enum):
    patient = "patient"
    admin = "admin"
    doctor = "doctor"

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=64)
    email: EmailStr
    password: str = Field(..., min_length=6)
    role: Role_Choices = Role_Choices.patient

class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: Role_Choices
    created_at: datetime

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str