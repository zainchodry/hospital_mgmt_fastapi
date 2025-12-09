from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, status, Depends
from app.models.doctors import *
from app.schemas.doctors import *
from app.database import *
from app.utils.jwt_handler import *
from app.models.users import Role_Choices

router = APIRouter(prefix="/doctors", tags=["doctors"])

@router.post("/", response_model=DoctorOut)
def create_doctor(doctor:DoctorCreate, db:Session = Depends(get_db)):
    new_doc = Doctor(**doctor.dict())
    db.add(new_doc)
    db.commit()
    db.refresh()
    return new_doc


@router.get("/", response_model=list[DoctorOut])
def list_doctors(doctor:DoctorCreate, skip:int=0, limit:int=100, db:Session=Depends(get_db), current_user:User=Depends(get_current_user)):
    new_doctor = db.query(Doctor).filter(current_user.role == Role_Choices.doctor).offset(skip).limit(limit).all()
    return new_doctor


@router.get("/{doctor_id}", response_model=DoctorOut)
def get_doctor(doctor:DoctorCreate,doctor_id:int, db:Session=Depends(get_db)):
    check = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not check:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Doctor Will Not Found")
    return check


