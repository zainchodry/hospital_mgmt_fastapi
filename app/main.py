from fastapi import FastAPI
from app.database import engine, Base
from app.config import settings
from app.routes import users, doctors, patients, appointments

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(users.router, prefix="/api")
app.include_router(doctors.router, prefix="/api")
app.include_router(patients.router, prefix="/api")
app.include_router(appointments.router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Hospital Management System (FastAPI)"}
