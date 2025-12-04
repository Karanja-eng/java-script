from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from datetime import timedelta
from typing import List
import jwt
from models import Patient
from crud import (
    get_user_by_email,
    create_user,
    get_patients,
    get_patient_by_user_id,
    create_patient,
    update_patient,
    delete_patient,
    create_booking,
    get_all_bookings,
    get_user_bookings,
    confirm_booking,
    create_message,
    get_user_messages,
    create_payment,
    get_payments,
    get_patient_count,
    get_unpaid_bills_count,
)
from .auth import (
    UserCreate,
    UserLogin,
    authenticate_user,
    create_access_token,
    get_current_user,
    verify_admin,
    PatientCreate,
    BookingCreate,
    MessageCreate,
    PaymentCreate,
)
from .database import SessionLocal, engine


app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# Routes
@app.post("/users")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return create_user(db, user)


@app.post("/login")
def login(form_data: UserLogin, db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.email, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    access_token = create_access_token(
        data={"sub": user.email, "role": user.role}, expires_delta=timedelta(minutes=30)
    )
    return {"access_token": access_token, "token_type": "bearer", "role": user.role}


@app.get("/patients/me")
def get_current_patient(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
):
    user = get_current_user(token, db)
    patient = get_patient_by_user_id(db, user.id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


@app.get("/patients", response_model=List[Patient])
def get_patients(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    verify_admin(token, db)
    return get_patients(db)


@app.post("/patients")
def create_patient(
    patient: PatientCreate,
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    verify_admin(token, db)
    return create_patient(patient, db)


@app.put("/patients/{patient_id}")
def update_patient(
    patient_id: int,
    patient: PatientCreate,
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    verify_admin(token, db)
    db_patient = update_patient(patient_id, patient, db)
    if not db_patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return db_patient


@app.delete("/patients/{patient_id}")
def delete_patient(
    patient_id: int, token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
):
    verify_admin(token, db)
    if not delete_patient(patient_id, db):
        raise HTTPException(status_code=404, detail="Patient not found")
    return {"detail": "Patient deleted"}


@app.post("/bookings")
def create_booking(
    booking: BookingCreate,
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    user = get_current_user(token, db)
    return create_booking(booking, user.id, db)


@app.get("/bookings")
def get_bookings(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    user = get_current_user(token, db)
    if user.role == "admin":
        return get_all_bookings(db)
    return get_user_bookings(db, user.id)


@app.put("/bookings/{booking_id}/confirm")
def confirm_booking(
    booking_id: int, token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
):
    verify_admin(token, db)
    db_booking = confirm_booking(booking_id, db)
    if not db_booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return db_booking


@app.post("/messages")
def create_message(
    message: MessageCreate,
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    verify_admin(token, db)
    return create_message(message, db)


@app.get("/messages")
def get_messages(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    user = get_current_user(token, db)
    return get_user_messages(db, user.id)


@app.post("/payments")
def create_payment(
    payment: PaymentCreate,
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    user = get_current_user(token, db)
    return create_payment(payment, db)


@app.get("/payments")
def get_payments(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    verify_admin(token, db)
    return get_payments(db)


@app.get("/admin/stats")
def get_admin_stats(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    verify_admin(token, db)
    return {
        "total_patients": get_patient_count(db),
        "unpaid_bills": get_unpaid_bills_count(db),
    }


if __name__ == "__main__":
    app.run(debug=True)
