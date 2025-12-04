from sqlalchemy import Column, Integer, Float, TIMESTAMP, ForeignKey,String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.dialects.postgresql import JSON
import datetime

Base = declarative_base()

class CombinedFootingInputRecord(Base):
    __tablename__ = 'combined_footing_inputs'
    
    id = Column(Integer, primary_key=True, index=True)
    
    dead_loads = Column(JSON)         # Stores list[float] as JSON array
    imposed_loads = Column(JSON)
    positions = Column(JSON)
    
    safe_bearing_pressure = Column(Float)
    f_ck = Column(Float)
    f_yk = Column(Float)
    cover = Column(Float)
    column_size = Column(Float)       # in mm
    bar_dia = Column(Float)           # in mm
    
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class CombinedFootingOutputRecord(Base):
    __tablename__ = 'combined_footing_outputs'
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey('combined_footing_inputs.id', ondelete='CASCADE'))

    long_provided = Column(Float)
    long_bar_dia = Column(Float)
    long_spacing = Column(Float)
    long_area = Column(Float)
    trans_provided = Column(Float)
    trans_bar_dia = Column(Float)
    trans_spacing = Column(Float)
    trans_aea_used = Column(Float)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class ContinuousStripInputRecord(Base):
    __tablename__ = 'continuous_strip_inputs'
    
    id = Column(Integer, primary_key=True, index=True)
    
    dead_loads = Column(JSON)         # Stores list[float] as JSON array
    imposed_loads = Column(JSON)
    positions = Column(JSON)
    
    cover = Column(Float)
    column_size = Column(Float)       # in mm
    f_ck = Column(Float)
    f_yk = Column(Float)   
    safe_bearing_pressure = Column(Float)
    bar_diameter = Column(Integer)     # in mm
    
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class ContinuousStripOutputRecord(Base):
    __tablename__ = 'continuous_strip_outputs'
    
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey('continuous_strip_inputs.id', ondelete='CASCADE'))
    
    Total_Load = Column(Float)
    Length = Column(Float)
    Width = Column(Float)
    Pressure = Column(Float)
    Effective_Depth = Column(Float)
    Max_Moment = Column(Float)
    Max_Shear = Column(Float)
    Long_Provided = Column(Float)
    Long_bar_dia = Column(Float)
    Long_spacing = Column(Float)
    Long_area = Column(Float)
    trans_provided = Column(Float)
    trans_bar_dia = Column(Float)
    trans_spacing = Column(Float)
    trans_area = Column(Float)

    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
class SquarePadInputRecord(Base):
    __tablename__ = 'square_pad_inputs'
    
    id = Column(Integer, primary_key=True, index=True)
    
    Gk = Column(Float)
    Qk = Column(Float)
    B_capacity = Column(Float)
    h = Column(Float)
    S_c = Column(Float)
    b_D = Column(Float)
    fcu = Column(Float)
    fy = Column(Float)
    bar_diameter = Column(Integer)  # in mm
    
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
class SquarePadOutputRecord(Base):
    __tablename__ = 'square_pad_outputs'
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey('square_pad_inputs.id', ondelete='CASCADE'))
    required_Area = Column(Float)
    Provided_Area = Column(Float)
    Foundation_Length = Column(Float)
    Foundation_Depth = Column(Float)
    bar_diameter = Column(Integer)  # in mm
    bar_spacing = Column(Float)  # in mm
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class IsolatedPadAxialInputRecord(Base):
    __tablename__ = 'isolated_pad_axial_inputs'
    
    id = Column(Integer, primary_key=True, index=True)
    
    Gk = Column(Float)
    Qk = Column(Float)
    safe_bearing_pressure = Column(Float)
    f_ck = Column(Float)
    f_yk = Column(Float)
    cover = Column(Integer)  # in mm
    bar_dia = Column(Float)  # in mm
    
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
class IsolatedPadAxialOutputRecord(Base):
    __tablename__ = 'isolated_pad_axial_outputs'
    
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey('isolated_pad_axial_inputs.id', ondelete='CASCADE'))
    
    bar_diameter = Column(Integer)  # in mm
    bar_spacing = Column(Integer)  # in mm
    area_used = Column(Integer)  # in mm²
    area_provided = Column(Float)  # in mm²
    Length_base = Column(Float)  # in m
    Design_Load = Column(Float)  # in kN
    
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class IsolatedPadEccentricInputRecord(Base):
    __tablename__ = 'isolated_pad_eccentric_inputs'
    
    id = Column(Integer, primary_key=True, index=True)
    
    f_ck = Column(Float)
    f_yk = Column(Float)
    cover = Column(Integer)  # in mm
    Gk = Column(Float)
    Qk = Column(Float)
    M = Column(Float)  # in kNm
    bar_dia = Column(Integer)  # in mm
    safe_bearing_pressure = Column(Float)
    column_size = Column(Float)  # in mm
    
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class IsolatedPadEccentricOutputRecord(Base):
    __tablename__ = 'isolated_pad_eccentric_outputs'
    
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey('isolated_pad_eccentric_inputs.id', ondelete='CASCADE'))
    
    Bar_diameter = Column(Integer)  # in mm
    bar_spacing = Column(Integer)  # in mm
    area_used = Column(Integer)  # in mm²
    area_provided = Column(Float)  # in mm²
    base_width = Column(Float)  # in m
    eccentricity = Column(Float)  # in m
    punching_shear_check = Column(String)  # e.g., "Passed" or "Failed"
    vertical_shear_check = Column(String)  # e.g., "Passed" or "Failed"
    
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class PileCapInputRecord(Base):
    __tablename__ = 'pile_cap_inputs'
    
    id = Column(Integer, primary_key=True, index=True)
    
    axial_load = Column(Float)  # in kN
    num_piles = Column(Integer)  # Number of piles
    pile_diameter = Column(Float)  # in m
    pile_capacity = Column(Float)  # in kN
    f_ck = Column(Float)  # Concrete compressive strength in MPa
    f_yk = Column(Float)  # Steel yield strength in MPa
    cover = Column(Float)  # Cover in mm
    bar_dia = Column(Float)  # Bar diameter in mm
    
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)

class PileCapOutputRecord(Base):
    __tablename__ = 'pile_cap_outputs'
    
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey('pile_cap_inputs.id', ondelete='CASCADE'))
    
    cap_side = Column(Float)  # Side length of the pile cap in m
    bar_diameter = Column(Float)  # Bar diameter in mm
    bar_spacing = Column(Float)  # Bar spacing in mm
    area_used = Column(Float)  # Area used for reinforcement in mm²
    Shear_check = Column(String)  # e.g., "Passed" or "Failed"
    punching_shear_check = Column(String)  # e.g., "Passed" or "Failed"
    pile_capacity_check = Column(String)  # e.g., "Passed" or "Failed"
    pile_spacing = Column(Float)  # Spacing between piles in m
    
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)