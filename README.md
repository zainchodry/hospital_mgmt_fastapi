# Hospital Management System (FastAPI)

This project is a Hospital Management System built using FastAPI. It provides APIs for managing users, doctors, patients, and appointments in a hospital setting. The system includes authentication and role-based access control.

## Features

- User authentication and role-based access control (Admin, Doctor, Patient).
- CRUD operations for:
  - Users
  - Doctors
  - Patients
  - Appointments
- JWT-based authentication.
- SQLite database integration.

## Project Structure

```
hospital_mgmt_fastapi/
├── app/
│   ├── config.py          # Configuration settings
│   ├── database.py        # Database setup
│   ├── main.py            # Application entry point
│   ├── models/            # Database models
│   ├── routes/            # API routes
│   ├── schemas/           # Pydantic schemas
│   └── utils/             # Utility functions (e.g., JWT handler)
├── hospital.db            # SQLite database file
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
└── README.md              # Project documentation
```

## Requirements

- Python 3.10+
- SQLite (default database)

## Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd hospital_mgmt_fastapi
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Set up the environment variables:

   - Create a `.env` file in the root directory with the following content:
     ```env
     SQLALCHEMY_DATABASE_URI=sqlite:///hospital.db
     SECRET_KEY=mysecretkey
     ALGORITHM=HS256
     ```

5. Run the application:

   ```bash
   uvicorn app.main:app --reload
   ```

6. Access the API documentation:
   - Open your browser and navigate to `http://127.0.0.1:8000/docs` for Swagger UI.

## API Endpoints

### Users

- `POST /api/users/register`: Register a new user.
- `POST /api/users/login`: Login and obtain a JWT token.
- `GET /api/users/me`: Get the current user's details.

### Doctors

- `POST /api/doctors`: Create a new doctor.
- `GET /api/doctors`: List all doctors.
- `GET /api/doctors/{doctor_id}`: Get details of a specific doctor.

### Patients

- `POST /api/patients`: Create a new patient.
- `GET /api/patients`: List all patients.
- `GET /api/patients/{patient_id}`: Get details of a specific patient.

### Appointments

- `POST /api/appointments`: Create a new appointment.
- `GET /api/appointments`: List all appointments.
- `GET /api/appointments/{appointment_id}`: Get details of a specific appointment.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Uvicorn](https://www.uvicorn.org/)
