# db/models/stairs.py
from sqlalchemy import Column, Float, Integer, String, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class StairInputRecord(Base):
    __tablename__ = "stair_input"

    id = Column(Integer, primary_key=True, index=True)
    fcu = Column(Float)
    fy = Column(Float)
    finishes = Column(Float)
    Qk = Column(Float)
    th = Column(Float)
    ris = Column(Float)
    cvr = Column(Float)
    l = Column(Float)
    bar = Column(Float)


class StairOutputRecord(Base):
    __tablename__ = "stair_output"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("stair_input.id"))
    bar_spacing = Column(Float)
    area_used = Column(Float)
    bar_diameter = Column(Float)


class CantileverStairInputRecord(Base):
    __tablename__ = "cantilever_stair_input"

    id = Column(Integer, primary_key=True, index=True)
    num_treads = Column(Integer)
    tread_params = Column(String)  # store JSON as string
    support_type = Column(String)
    depth = Column(Float)
    width = Column(Float)
    thickness = Column(Float)
    material_type = Column(String)


class CantileverStairOutputRecord(Base):
    __tablename__ = "cantilever_stair_output"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("cantilever_stair_input.id"))
    total_load = Column(Float)
    moment = Column(Float)
    shear = Column(Float)
    deflection = Column(Float)
    is_safe = Column(Boolean)
    stress = Column(Float)
    reinforcement = Column(Float)
    bs_compliant = Column(Boolean)
    compliance_msg = Column(String)
