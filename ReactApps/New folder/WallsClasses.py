from pydantic import BaseModel, Field


class SlenderWallInput(BaseModel):
    thickness: float = Field(..., gt=0)
    length: float = Field(..., gt=0)
    height: float = Field(..., gt=0)
    f_ck: float = Field(25, gt=0)
    axial_load: float = Field(..., gt=0)
    eccentricity: float = Field(..., ge=0)


class SlenderWallOutput(BaseModel):
    slenderness: float
    slenderness_eccentricity: float
    total_eccentricity: float
    axial_capacity_per_meter: float
    total_capacity: float
    axial_check_passed: bool
    reinforcement_area: float
    bar_diameter: int
    bar_spacing: int


class StockyWallInput(BaseModel):
    thickness: float = Field(..., gt=0)
    length: float = Field(..., gt=0)
    height: float = Field(..., gt=0)
    f_ck: float = Field(25, gt=0)
    axial_load: float = Field(..., gt=0)
    eccentricity: float = Field(..., ge=0)


class StockyWallOutput(BaseModel):
    slenderness: float
    resultant_eccentricity: float
    axial_capacity_per_meter: float
    total_capacity: float
    axial_check_passed: bool
    reinforcement_area: float
    bar_diameter: int
    bar_spacing: int


from pydantic import BaseModel, Field


class ReinforcedWallInput(BaseModel):
    thickness: float = Field(..., gt=0)
    length: float = Field(..., gt=0)
    height: float = Field(..., gt=0)
    f_ck: float = Field(30, gt=0)
    f_yk: float = Field(460, gt=0)
    dead_load: float = Field(..., gt=0)
    imposed_load: float = Field(..., gt=0)


class ReinforcedWallOutput(BaseModel):
    slenderness: float
    design_load: float
    axial_capacity_per_meter: float
    total_capacity: float
    axial_check_passed: bool
    vertical_reinforcement: float
    horizontal_reinforcement: float
    bar_diameter: int
    bar_spacing: int


# class PlainWallUnbracedInput(BaseModel):
#     thickness: float = Field(..., gt=0)
#     length: float = Field(..., gt=0)
#     height: float = Field(..., gt=0)
#     f_ck: float = Field(25, gt=0)
#     axial_load: float = Field(..., gt=0)
#     eccentricity_top: float = Field(..., gt=0)
#     eccentricity_bottom: float = Field(..., gt=0)


# class PlainWallUnbracedOutput(BaseModel):
#     slenderness: float
#     top_eccentricity: float
#     bottom_eccentricity: float
#     axial_capacity_per_meter: float
#     total_capacity: float
#     axial_check_passed: bool
#     cracking_reinforcement: float
#     bar_diameter: int
#     bar_spacing: int


class PlainWallUnbracedInput(BaseModel):
    thickness: float
    length: float
    height: float
    f_ck: float
    axial_load: float
    eccentricity_top: float
    eccentricity_bottom: float


class PlainWallUnbracedOutput(BaseModel):
    slenderness: float
    top_eccentricity: float
    bottom_eccentricity: float
    axial_capacity_per_meter: float
    total_capacity: float
    axial_check_passed: bool
    cracking_reinforcement: float
    bar_diameter: int
    bar_spacing: int


class RCWallCombinedInput(BaseModel):
    thickness: float
    length: float
    height: float
    f_ck: float
    f_yk: float
    axial_load: float
    inplane_moment: float
    transverse_moment: float
    end_zone_length: float


class RCWallCombinedOutput(BaseModel):
    axial_reinforcement: float
    transverse_reinforcement: float
    bar_diameter: int
    bar_spacing: int
