from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class DoctorCreate(BaseModel):
    name: str
    speciality: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None

class DoctorOut(BaseModel):
    id: int
    name: str
    speciality: Optional[str]
    phone: Optional[str]
    email: Optional[EmailStr]
    created_at: datetime

    class Config:
        orm_mode = True
