from sqlalchemy import Column, Integer, Float, String, TIMESTAMP, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
import datetime

Base = declarative_base()


class ColumnDesignRecordInput(Base):
    __tablename__ = "column_inputs"

    id = Column(Integer, primary_key=True, index=True)

    # Inputs
    Load = Column(Float)
    Fcu = Column(Float)
    Fy = Column(Float)
    AreaP = Column(Float)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class ColumnDesignRecordOutput(Base):
    __tablename__ = "column_outputs"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(
        Integer, ForeignKey("Axially_Loaded_Inputs.id", ondelete="CASCADE")
    )

    # Outputs
    rebar_count = Column(Integer)
    bar_diameter = Column(Integer)
    area = Column(Integer)
    stirrup_diameter = Column(Integer)
    spacing = Column(Integer)
    height = Column(Integer)
    width = Column(Integer)
    cover = Column(Integer)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class AxiallyLoadedClumnInputRecords(Base):
    __tablename__ = "Axially_Loaded_Inputs"

    id = Column(Integer, primary_key=True, index=True)
    width = Column(Integer)
    depth = Column(Integer)
    f_c = Column(Float)
    f_y = Column(Float)
    cover = Column(Integer)
    bar_dia = Column(Integer)
    link_dia = Column(Integer)
    axial_load = Column(Float)
    clear_height = Column(Integer)
    braced = Column
    end_condition_top = Column(Integer)
    end_condition_bottom = Column(Integer)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class AxiallyLoadedColumnOutputRecords(Base):
    __tablename__ = "Axially_Loaded_outputs"

    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(
        Integer, ForeignKey("Axially_Loaded_Inputs.id", ondelete="CASCADE")
    )
    A_s = Column(Float)
    Bar_diameter = Column(Integer)
    Number_bars = Column(Integer)
    link_spacing = Column(Integer)
    link_dia = Column(Integer)
    N_u = Column(Float)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class BiaxiallyLoadedColumnInputRecords(Base):
    __tablename__ = "Biaxially_Loaded_inputs"
    id = Column(Integer, primary_key=True, index=True)
    width = Column(Integer)
    depth = Column(Integer)
    f_c = Column(Float)
    f_y = Column(Float)
    cover = Column(Integer)
    bar_dia = Column(Integer)
    link_dia = Column(Integer)
    axial_load = Column(Float)
    Mx = Column(Float)
    My = Column(Float)
    clear_height = Column(Integer)
    braced = Column
    end_condition_top = Column(Integer)
    end_condition_bottom = Column(Integer)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class BiaxiallyLoadeedColumnOutputRecords(Base):

    __tablename__ = "Biaxially_Loaded_outputs"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(
        Integer, ForeignKey("Biaxially_Loaded_inputs.id", ondelete="CASCADE")
    )
    width = Column(Integer)
    depth = Column(Integer)
    f_ = Column(Float)
    f_y = Column(Float)
    cover = Column(Integer)
    bar_dia = Column(Integer)
    link_dia = Column(Integer)
    axial_load = Column(Float)
    Mx = Column(Float)
    My = Column(Float)
    clear_height = Column(Integer)
    from sqlalchemy import Boolean

    braced = Column(Boolean)
    end_condition_top = Column(Integer)
    end_condition_bottom = Column(Integer)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class UniaxiallyLoadedColumnInputRecords(Base):
    __tablename__ = "Uniaxially_Loaded_inputs"
    id = Column(Integer, primary_key=True, index=True)
    width = Column(Integer)
    depth = Column(Integer)
    f_c = Column(Float)
    f_y = Column(Float)
    cover = Column(Integer)
    bar_dia = Column(Integer)
    link_dia = Column(Integer)
    axial_load = Column(Float)
    Mx = Column(Float)

    clear_height = Column(Integer)
    from sqlalchemy import Boolean

    braced = Column(Boolean)
    end_condition_top = Column(Integer)
    end_condition_bottom = Column(Integer)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


class UniaxiallyLoadeedColumnOutputRecords(Base):

    __tablename__ = "Uniaxially_Loaded_outputs"
    id = Column(Integer, primary_key=True, index=True)
    input_id = Column(
        Integer, ForeignKey("Uniaxially_Loaded_inputs.id", ondelete="CASCADE")
    )
    width = Column(Integer)
    depth = Column(Integer)
    f_ = Column(Float)
    f_y = Column(Float)
    cover = Column(Integer)
    bar_dia = Column(Integer)
    link_dia = Column(Integer)
    axial_load = Column(Float)
    Mx = Column(Float)
    My = Column(Float)
    clear_height = Column(Integer)
    from sqlalchemy import Boolean

    braced = Column(Boolean)
    end_condition_top = Column(Integer)
    end_condition_bottom = Column(Integer)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
