from sqlalchemy import Column, Integer, Float, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class SlenderWallInputRecord(Base):
    __tablename__ = "slender_wall_input"

    id = Column(Integer, primary_key=True, index=True)
    thickness = Column(Float)
    length = Column(Float)
    height = Column(Float)
    f_ck = Column(Float)
    axial_load = Column(Float)
    eccentricity = Column(Float)


class SlenderWallOutputRecord(Base):
    __tablename__ = "slender_wall_output"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("slender_wall_input.id"))
    slenderness = Column(Float)
    slenderness_eccentricity = Column(Float)
    total_eccentricity = Column(Float)
    axial_capacity_per_meter = Column(Float)
    total_capacity = Column(Float)
    axial_check_passed = Column(Boolean)
    reinforcement_area = Column(Float)
    bar_diameter = Column(Integer)
    bar_spacing = Column(Integer)


class StockyWallInputRecord(Base):
    __tablename__ = "stocky_wall_input"

    id = Column(Integer, primary_key=True, index=True)
    thickness = Column(Float)
    length = Column(Float)
    height = Column(Float)
    f_ck = Column(Float)
    axial_load = Column(Float)
    eccentricity = Column(Float)


class StockyWallOutputRecord(Base):
    __tablename__ = "stocky_wall_output"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("stocky_wall_input.id"))
    slenderness = Column(Float)
    resultant_eccentricity = Column(Float)
    axial_capacity_per_meter = Column(Float)
    total_capacity = Column(Float)
    axial_check_passed = Column(Boolean)
    reinforcement_area = Column(Float)
    bar_diameter = Column(Integer)
    bar_spacing = Column(Integer)


class ReinforcedWallInputRecord(Base):
    __tablename__ = "reinforced_wall_input"

    id = Column(Integer, primary_key=True, index=True)
    thickness = Column(Float)
    length = Column(Float)
    height = Column(Float)
    f_ck = Column(Float)
    f_yk = Column(Float)
    dead_load = Column(Float)
    imposed_load = Column(Float)


class ReinforcedWallOutputRecord(Base):
    __tablename__ = "reinforced_wall_output"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("reinforced_wall_input.id"))
    slenderness = Column(Float)
    design_load = Column(Float)
    axial_capacity_per_meter = Column(Float)
    total_capacity = Column(Float)
    axial_check_passed = Column(Boolean)
    vertical_reinforcement = Column(Float)
    horizontal_reinforcement = Column(Float)
    bar_diameter = Column(Integer)
    bar_spacing = Column(Integer)


# class PlainWallUnbracedInputRecord(Base):
#     __tablename__ = "plain_wall_unbraced_input"

#     id = Column(Integer, primary_key=True, index=True)
#     thickness = Column(Float)
#     length = Column(Float)
#     height = Column(Float)
#     f_ck = Column(Float)
#     axial_load = Column(Float)
#     eccentricity_top = Column(Float)
#     eccentricity_bottom = Column(Float)

# class PlainWallUnbracedOutputRecord(Base):
#     __tablename__ = "plain_wall_unbraced_output"

#     id = Column(Integer, primary_key=True, index=True)
#     input_id = Column(Integer, ForeignKey("plain_wall_unbraced_input.id"))
#     slenderness = Column(Float)
#     top_eccentricity = Column(Float)
#     bottom_eccentricity = Column(Float)
#     axial_capacity_per_meter = Column(Float)
#     total_capacity = Column(Float)
#     axial_check_passed = Column(Boolean)
#     cracking_reinforcement = Column(Float)
#     bar_diameter = Column(Integer)
#     bar_spacing = Column(Integer)


class PlainWallUnbracedInputRecord(Base):
    __tablename__ = "plain_wall_unbraced_inputs"

    id = Column(Integer, primary_key=True, index=True)
    thickness = Column(Float)
    length = Column(Float)
    height = Column(Float)
    f_ck = Column(Float)
    axial_load = Column(Float)
    eccentricity_top = Column(Float)
    eccentricity_bottom = Column(Float)


class PlainWallUnbracedOutputRecord(Base):
    __tablename__ = "plain_wall_unbraced_outputs"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("plain_wall_unbraced_inputs.id"))

    slenderness = Column(Float)
    top_eccentricity = Column(Float)
    bottom_eccentricity = Column(Float)
    axial_capacity_per_meter = Column(Float)
    total_capacity = Column(Float)
    axial_check_passed = Column(Boolean)
    cracking_reinforcement = Column(Float)
    bar_diameter = Column(Integer)
    bar_spacing = Column(Integer)


class RCWallCombinedInputRecord(Base):
    __tablename__ = "rc_wall_combined_inputs"

    id = Column(Integer, primary_key=True, index=True)
    thickness = Column(Float)
    length = Column(Float)
    height = Column(Float)
    f_ck = Column(Float)
    f_yk = Column(Float)
    axial_load = Column(Float)
    inplane_moment = Column(Float)
    transverse_moment = Column(Float)
    end_zone_length = Column(Float)


class RCWallCombinedOutputRecord(Base):
    __tablename__ = "rc_wall_combined_outputs"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("rc_wall_combined_inputs.id"))

    axial_reinforcement = Column(Float)
    transverse_reinforcement = Column(Float)
    bar_diameter = Column(Integer)
    bar_spacing = Column(Integer)
