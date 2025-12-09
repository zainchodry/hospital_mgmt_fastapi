from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class PatientCreate(BaseModel):
    name: str
    age: Optional[int] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None

class PatientOut(BaseModel):
    id: int
    name: str
    age: Optional[int]
    phone: Optional[str]
    email: Optional[EmailStr]
    created_at: datetime

    class Config:
        orm_mode = True
