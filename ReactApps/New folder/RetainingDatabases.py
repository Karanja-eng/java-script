from sqlalchemy import Column, Integer, Float, String, TIMESTAMP, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
import datetime

Base = declarative_base()


class ContileverRetainingDesignRecordInput(Base):
    __tablename__ = "contilever_retaining_design_input"
    id = Column(Integer, primary_key=True, index=True)
    height = Column(Float)
    soil_unit_weight = Column(Float)
    angle_friction = Column(Float)
    surcharge = Column(Float)
    safe_bearing_capacity = Column(Float)
    base_width = Column(Float)
    stem_thickness = Column(Float)
    toe_width = Column(Float)
    heel_width = Column(Float)
    length = Column(Float)
    thickness = Column(Float)
    material = Column(String)
    surcharge = Column(Float)
    bar_diameter = Column(Integer)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class ContileverRetainingDesignRecordOutput(Base):
    __tablename__ = "contilever_retaining_design_output"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("contilever_retaining_design_input.id"))
    area_used = Column(Float)
    moment_stem = Column(Float)
    area_steel = Column(Float)
    num_bars = Column(Float)
    spacing = Column(Float)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class CircularTankDesignRecordInput(Base):
    __tablename__ = "circular_tank_design_input"
    id = Column(Integer, primary_key=True, index=True)
    radius = Column(Float)
    height = Column(Float)
    wall_thickness = Column(Float)
    concrete_grade = Column(Float)
    steel_grade = Column(Float)
    max_crack_width = Column(Float)
    base_condition = Column(String)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class CircularTankDesignRecordOutput(Base):
    __tablename__ = "circular_tank_design_output"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("circular_tank_design_input.id"))
    circumferential_tension = Column(Float)
    vertical_moment = Column(Float)
    circumferential_reinforcement = Column(String)
    vertical_reinforcement = Column(String)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class CounterfortRetainingWallDesignRecordInput(Base):
    __tablename__ = "counterfort_retaining_wall_design_input"
    id = Column(Integer, primary_key=True, index=True)
    height = Column(Float)
    soil_unit_weight = Column(Float)
    angle_friction = Column(Float)
    surcharge = Column(Float)
    safe_bearing_capacity = Column(Float)
    base_width = Column(Float)
    counterfort_spacing = Column(Float)
    wall_thickness = Column(Float)
    bar_diameter = Column(Integer)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class CounterfortRetainingWallDesignRecordOutput(Base):
    __tablename__ = "counterfort_retaining_wall_design_output"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("counterfort_retaining_wall_design_input.id"))
    overturning_safe = Column(Float)
    sliding_safe = Column(Float)
    disturbing_moment = Column(Float)
    friction_force = Column(Float)
    horizontal_force = Column(Float)
    reinforcement_design = Column(String)


class RectangularTankInputRecord(Base):
    __tablename__ = "rectangular_tank_input"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("rectangular_tank_input.id"))
    length = Column(Float)
    width = Column(Float)
    height = Column(Float)
    wall_thickness = Column(Float)
    concrete_grade = Column(Float)
    steel_grade = Column(Float)
    max_crack_width = Column(Float)
    base_condition = Column(String)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class RectangularTankOutputRecord(Base):
    __tablename__ = "rectangular_tank_output"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("rectangular_tank_input.id"))
    wall_reinforcement = Column(String)
    slab_reinforcement = Column(String)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
