from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from os import environ

DATABASE_URL = "postgresql://postgres:Karanja78@localhost:5432/hospitalmanagement"


engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
