from sqlalchemy import Column, Integer, Float, String, Boolean, JSON, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class FlatSlabDesignInputRecord(Base):
    __tablename__ = "flat_slab_design_inputs"

    id = Column(Integer, primary_key=True, index=True)
    span = Column(Float, nullable=False)
    thickness = Column(Float, nullable=False)
    drop_thickness = Column(Float, default=0)
    cover = Column(Float, default=25)
    bar_dia = Column(Float, default=12)
    f_c = Column(Float, nullable=False)
    f_y = Column(Float, nullable=False)
    dead_load = Column(Float, nullable=False)
    live_load = Column(Float, nullable=False)
    column_dia = Column(Float, nullable=False)


class FlatSlabDesignOutputRecord(Base):
    __tablename__ = "flat_slab_design_outputs"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("flat_slab_design_inputs.id"), nullable=False)

    moments = Column(JSON, nullable=False)
    reinforcement = Column(JSON, nullable=False)
    punching_shear = Column(JSON, nullable=False)
    deflection = Column(JSON, nullable=False)

    input_record = relationship("FlatSlabDesignInputRecord")


class OneWaySlabInputRecord(Base):
    __tablename__ = "one_way_slab_inputs"

    id = Column(Integer, primary_key=True, index=True)
    length = Column(Float, nullable=False)
    thickness = Column(Float, nullable=False)
    f_c = Column(Float, nullable=False)
    f_y = Column(Float, nullable=False)
    dead_load = Column(Float, nullable=False)
    live_load = Column(Float, nullable=False)
    cover = Column(Float, default=20)
    bar_dia = Column(Float, default=10)


class OneWaySlabOutputRecord(Base):
    __tablename__ = "one_way_slab_outputs"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("one_way_slab_inputs.id"), nullable=False)

    moment = Column(Float, nullable=False)
    reinforcement = Column(Float, nullable=False)
    shear = Column(JSON, nullable=False)
    deflection = Column(JSON, nullable=False)

    input_record = relationship("OneWaySlabInputRecord")


class RibbedSlabInputRecord(Base):
    __tablename__ = "ribbed_slab_inputs"

    id = Column(Integer, primary_key=True, index=True)
    span = Column(Float, nullable=False)
    rib_width = Column(Float, nullable=False)
    thickness = Column(Float, nullable=False)
    topping_thickness = Column(Float, nullable=False)
    f_c = Column(Float, nullable=False)
    f_y = Column(Float, nullable=False)
    dead_load = Column(Float, nullable=False)
    live_load = Column(Float, nullable=False)
    cover = Column(Float, default=25)
    bar_dia = Column(Float, default=12)
    rib_spacing = Column(Float, nullable=False)


class RibbedSlabOutputRecord(Base):
    __tablename__ = "ribbed_slab_outputs"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("ribbed_slab_inputs.id"), nullable=False)

    moment = Column(Float, nullable=False)
    reinforcement = Column(JSON, nullable=False)
    shear = Column(JSON, nullable=False)
    deflection = Column(JSON, nullable=False)

    input_record = relationship("RibbedSlabInputRecord")


class WaffleSlabInputRecord(Base):
    __tablename__ = "waffle_slab_inputs"

    id = Column(Integer, primary_key=True, index=True)
    span = Column(Float, nullable=False)
    rib_width = Column(Float, nullable=False)
    thickness = Column(Float, nullable=False)
    topping_thickness = Column(Float, nullable=False)
    f_c = Column(Float, nullable=False)
    f_y = Column(Float, nullable=False)
    dead_load = Column(Float, nullable=False)
    live_load = Column(Float, nullable=False)
    cover = Column(Float, nullable=True, default=25)
    bar_dia = Column(Float, nullable=True, default=12)
    rib_spacing = Column(Float, nullable=False)


class WaffleSlabOutputRecord(Base):
    __tablename__ = "waffle_slab_outputs"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("waffle_slab_inputs.id"), nullable=False)

    moment = Column(Float, nullable=False)
    rib_reinforcement = Column(Float, nullable=False)
    topping_reinforcement = Column(Float, nullable=False)
    shear_ok = Column(Boolean, nullable=False)
    v = Column(Float, nullable=False)
    v_c = Column(Float, nullable=False)
    deflection_ok = Column(Boolean, nullable=False)
    allowable_span_to_depth = Column(Float, nullable=False)
    actual_span_to_depth = Column(Float, nullable=False)

    input_record = relationship("WaffleSlabInputRecord")


from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class TwoWaySlabInputRecord(Base):
    __tablename__ = "two_way_slab_inputs"

    id = Column(Integer, primary_key=True, index=True)
    short_span = Column(Float)
    long_span = Column(Float)
    thickness = Column(Float)
    f_c = Column(Float)
    f_y = Column(Float)
    dead_load = Column(Float)
    live_load = Column(Float)
    cover = Column(Float)
    bar_dia = Column(Float)


class TwoWaySlabOutputRecord(Base):
    __tablename__ = "two_way_slab_outputs"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(Integer, ForeignKey("two_way_slab_inputs.id"))
    msx = Column(Float)
    msy = Column(Float)
    As_short = Column(Float)
    As_long = Column(Float)
    shear_v = Column(Float)
    shear_vc = Column(Float)
    shear_ok = Column(Float)
    deflection_actual = Column(Float)
    deflection_allowable = Column(Float)
    deflection_ok = Column(Float)
