from sqlalchemy.orm import Session
from fastapi import Depends
from models import User, Patient, Booking, Message, Payment
from auth import (
    get_password_hash,
    UserCreate,
    oauth2_scheme,
    PatientCreate,
    MessageCreate,
    BookingCreate,
    PaymentCreate,
)
from .main import get_db


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def create_user(user: UserCreate, db: Session = Depends(get_db)):
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        password=hashed_password,
        role="user",
        name=user.name,
        blood_type=user.blood_type,
        health_conditions=user.health_conditions,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    # Create corresponding patient
    db_patient = Patient(
        user_id=db_user.id,
        name=user.name,
        blood_type=user.blood_type,
        health_conditions=user.health_conditions,
    )
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_user


def get_patient_by_user_id(db: Session, user_id: int):
    return db.query(Patient).filter(Patient.user_id == user_id).first()


def get_patients(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    return db.query(Patient).all()


def create_patient(
    patient: PatientCreate,
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    db_patient = Patient(**patient.__dict__)
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient


def update_patient(
    patient_id: int,
    patient: PatientCreate,
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    db_patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if db_patient:
        for key, value in patient.__dict__.items():
            setattr(db_patient, key, value)
        db.commit()
        db.refresh(db_patient)
    return db_patient


def delete_patient(
    patient_id: int, token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
) -> dict[str, str]:
    db_patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if db_patient:
        db.delete(db_patient)
        db.commit()
        return db_patient
    return db_patient


def create_booking(
    booking: BookingCreate,
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    db_booking = Booking(**booking.__dict__)
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking


def get_user_bookings(db: Session, user_id: int):
    return db.query(Booking).filter(Booking.user_id == user_id).all()


def get_all_bookings(db: Session):
    return db.query(Booking).all()


def confirm_booking(
    booking_id: int, token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
):
    db_booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if db_booking:
        db_booking.status = "confirmed"
        db.commit()
        db.refresh(db_booking)
    return db_booking


def create_message(
    message: MessageCreate,
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    db_message = Message(**message.__dict__)
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message


def get_user_messages(db: Session, user_id: int):
    return db.query(Message).filter(Message.user_id == user_id).all()


def create_payment(
    payment: PaymentCreate,
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    db_payment = Payment(**payment.__dict__)
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment


def get_payments(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    return db.query(Payment).all()


def get_patient_count(db: Session):
    return db.query(Patient).count()


def get_unpaid_bills_count(db: Session):
    return db.query(Payment).filter(Payment.status == "pending").count()
