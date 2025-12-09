from app.database import Base
from sqlalchemy.orm import relationship
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Enum
import enum

class Role_Choices(str, enum.Enum):
    patient = "patient"
    admin = "admin"
    doctor = "doctor"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(64), unique=True, index=True, nullable=False)
    email = Column(String(120), unique=True, index=True, nullable=False)
    password = Column(String(256), nullable=False)
    role = Column(Enum(Role_Choices), default=Role_Choices.patient)
    created_at = Column(DateTime, default=datetime.utcnow)

