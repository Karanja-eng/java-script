from pydantic import BaseModel
from datetime import datetime


# Input model for Retaining wall design
class ContileverRetainingInput(BaseModel):
    height: float
    soil_unit_weight: float
    angle_friction: float
    surcharge: float
    safe_bearing_capacity: float
    base_width: float
    stem_thickness: float
    toe_width: float
    heel_width: float
    length: float
    thickness: float
    material: str
    surcharge: float
    bar_diameter: int


# Output model for Retaining wall design
class ContileverRetainingOutput(BaseModel):
    area_used: float
    momet_stem: float
    area_steel: float
    num_bars: float
    spacing: float


class CircularTankInput(BaseModel):
    radius: float
    height: float
    wall_thickness: float
    concrete_grade: float
    steel_grade: float
    max_crack_width: float
    base_condition: str


class CircularTankOutput(BaseModel):
    circumferential_tension: float
    vertical_moment: float
    circ_steel_area: float
    circ_bar_spacing: float
    vert_steel_area: float
    vert_bar_spacing: float


class CounterfortRetainingWallInput(BaseModel):
    height: float
    soil_unit_weight: float
    angle_friction: float
    surcharge: float
    safe_bearing_capacity: float
    base_width: float
    counterfort_spacing: float
    wall_thickness: float
    concrete_grade: float


class CounterfortRetainingWallOutput(BaseModel):
    overturning_safe: bool
    sliding_safe: bool
    stabilizing_moment: float
    disturbing_moment: float
    friction_force: float
    horizontal_force: float
    moment: float
    area_steel: float
    num_bars: int
    spacing: float


class RectangularTankInput(BaseModel):
    length: float
    width: float
    height: float
    wall_thickness: float
    slab_thickness: float
    concrete_grade: str = "C35A"
    steel_grade: int
    max_crack_width: float = 0.2


class RectangularTankOutput(BaseModel):
    wall_moment: float
    wall_area_steel: float
    wall_num_bars: int
    wall_spacing: float
    slab_moment: float
    slab_area_steel: float
    slab_num_bars: int
    slab_spacing: float


# Record output model for API responses
class RetainingRecordOutput(ContileverRetainingOutput, ContileverRetainingInput):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
