from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.schemas.patients import *
from app.schemas.doctors import *

class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    date: datetime
    reason: Optional[str] = None

class AppointmentOut(BaseModel):
    id: int
    patient: PatientOut
    doctor: DoctorOut
    date: datetime
    reason: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True
