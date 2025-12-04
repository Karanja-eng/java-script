from sqlalchemy import Column, Integer, Float, String, TIMESTAMP, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
import datetime

Base = declarative_base()


class BeamDesignRecordInput(Base):
    __tablename__ = "beam_inputs"

    id = Column(Integer, primary_key=True, index=True)

    # Inputs
    span = Column(Float)
    depth = Column(Float)
    breadth = Column(Float)
    fcu = Column(Float)
    fy = Column(Float)
    fyv = Column(Float)
    cover = Column(Float)
    comp = Column(Float)
    tens = Column(Float)
    link = Column(Float)
    gk = Column(Float)
    qk = Column(Float)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class BeamDesignRecordOutput(Base):
    __tablename__ = "beam_outputs"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("beam_inputs.id", ondelete="CASCADE"))
    # Outputs
    comp_num_bars = Column(Float)
    comp_diameter = Column(Float)
    comp_area = Column(Float)
    tens_num_bars = Column(Float)
    tens_diameter = Column(Float)
    tens_area = Column(Float)
    link_diameter = Column(Float)
    link_spacing = Column(Float)
    link_value = Column(Float)

    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class Continuous_BeamRecordInput(Base):
    __tablename__ = "continuous_beam_inputs"
    id = Column(Integer, primary_key=True, index=True)
    num_spans = Column(Integer)
    spans = Column(Integer)  # Assuming spans is a list of integers
    dead_loads = Column
    imposed_load = Column(Float)
    fcu = Column
    fy = Column(Float)
    exposure_class = Column(String)

    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class Continuous_BeamRecordOutput(Base):
    __tablename__ = "continuous_beam_outputs"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(
        Integer, ForeignKey("continuous_beam_inputs.id", ondelete="CASCADE")
    )
    # Outputs
    ultimate_loads = Column(Float)  # Assuming this is a list of floats,
    effective_depth = Column(Float)
    width = Column(Float)
    nominal_cover = Column(Float)
    end_moments = Column(Float)  # Assuming this is a list of floats
    reactions_kN = Column(Float)
    max_moments = Column(Float)
    max_shear = Column(Float)
    shear_stress = Column(Float)
    vc = Column(Float)
    Asv_sv = Column(Float)
    reinforcement = Column(Float)  # Assuming this is a list of tuples or floats
    deflection_passed = Column
    anchorage_length = Column(Float)

    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class CurvedBeamRecordInput(Base):
    __tablename__ = "curved_beam_inputs"
    id = Column(Integer, primary_key=True, index=True)
    radius = Column(Float)
    arc_length = Column(Float)
    dead_load = Column(Float)
    imposed_load = Column(Float)
    fcu = Column(Float)
    fy = Column(Float)
    exposure_class = Column(String)
    support_type = Column(String)  # e.g., 'fixed' or 'pinned'
    comp = Column(Float)  # Assuming this is a float for compression reinforcement
    tens = Column(Float)  # Assuming this is a float for tension reinforcement

    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class CurvedBeamRecordOutput(Base):
    __tablename__ = "curved_beam_outputs"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("curved_beam_inputs.id", ondelete="CASCADE"))
    # Outputs
    ultimate_loads = Column(Float)  # Assuming this is a list of floats
    effective_depth = Column(Float)
    width = Column(Float)
    nominal_cover = Column(Float)
    design_moment = Column(Float)  # Assuming this is a list of floats
    shear_force = Column(Float)
    shear_stress = Column(Float)
    vc = Column(Float)
    torsional_moment = Column(Float)
    vt = Column(Float)
    Asv_sv = Column(Float)
    As_tens = Column(Float)
    diameter_tens_bars = Column(Float)
    num_tens_bars = Column(Float)
    As_comp = Column(Float)
    diameter_comp_bars = Column(Float)
    num_comp_bars = Column(Float)
    deflection_passed = Column
    anchorage_length = Column(Float)

    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class CantileverBeamRecordInput(Base):
    __tablename__ = "cantilever_beam_inputs"
    id = Column(Integer, primary_key=True, index=True)
    span = Column(Float)
    dead_load = Column(Float)
    imposed_load = Column(Float)
    fcu = Column(Float)
    fy = Column(Float)
    exposure_class = Column(String)

    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class CantileverBeamRecordOutput(Base):
    __tablename__ = "cantilever_beam_outputs"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(
        Integer, ForeignKey("cantilever_beam_inputs.id", ondelete="CASCADE")
    )
    # Outputs
    ultimate_load_kN_m = Column(Float)
    effective_depth_mm = Column(Float)
    width_mm = Column(Float)
    nominal_cover_mm = Column(Float)
    design_moment_kNm = Column(Float)
    shear_force_kN = Column(Float)
    shear_stress_N_mm2 = Column(Float)
    vc_N_mm2 = Column(Float)
    Asv_sv_mm2_mm = Column(Float)
    As_tens_mm2 = Column(Float)
    As_comp_mm2 = Column(Float)
    deflection_passed = Column
    anchorage_length_mm = Column(Float)

    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
