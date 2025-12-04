
from pydantic import BaseModel

##############################Inputs
class BeamInput(BaseModel):
    Span : float
    depth : float
    breadth : float
    Fcu : float
    Fy : float 
    fyv : float
    cover : float
    comp  : float
    tens  : float
    link  : float
    Gk  : float
    Qk : float

class SimplySupportedBeamInput(BaseModel):
    span: float
    dead_load: float
    imposed_load: float
    fcu: float
    fy: float
    exposure_class: str

class ContinuousBeamInput(BaseModel):
    spans: list[float]
    dead_loads: list[float]
    imposed_loads: list[float]
    fcu: float
    fy: float
    exposure_class: str

class CantileverBeamInput(BaseModel):
    span: float
    dead_load: float
    imposed_load: float
    fcu: float
    fy: float
    exposure_class: str

class CurvedBeamInput(BaseModel):
    radius: float
    arc_length: float
    dead_load: float
    imposed_load: float
    fcu: float
    fy: float
    exposure_class: str
    support_type: str
    comp : float # Optional, for curved beam reinforcement
    tens : float   # Optional, for curved beam reinforcement




    ################################
    #######Outputs
class SimplySupportedBeamOutput(BaseModel):
    ultimate_load_kN_m: float
    effective_depth_mm: float
    width_mm: float
    nominal_cover_mm: float
    design_moment_kNm: float
    shear_force_kN: float
    shear_stress_N_mm2: float
    vc_N_mm2: float
    Asv_sv_mm2_mm: float
    As_tens_mm2: float
    As_comp_mm2: float
    deflection_passed: bool
    anchorage_length_mm: float

class ContinuousBeamOutput(BaseModel):
    ultimate_loads_kN_m: list[float]
    effective_depth_mm: float
    width_mm: float
    nominal_cover_mm: float
    end_moments_kNm: list[float]
    reactions_kN: list[float]
    max_moments_kNm: list[float]
    shear_force_kN: float
    shear_stress_N_mm2: float
    vc_N_mm2: float
    Asv_sv_mm2_mm: float
    reinforcement: list[tuple[float, float]]
    deflection_passed: bool
    anchorage_length_mm: float

class CantileverBeamOutput(BaseModel):
    ultimate_load_kN_m: float
    effective_depth_mm: float
    width_mm: float
    nominal_cover_mm: float
    design_moment_kNm: float
    shear_force_kN: float
    shear_stress_N_mm2: float
    vc_N_mm2: float
    Asv_sv_mm2_mm: float
    As_tens_mm2: float
    As_comp_mm2: float
    deflection_passed: bool
    anchorage_length_mm: float

class CurvedBeamOutput(BaseModel):
    ultimate_load_kN_m: float
    effective_depth_mm: float
    width_mm: float
    nominal_cover_mm: float
    design_moment_kNm: float
    shear_force_kN: float
    shear_stress_N_mm2: float
    vc_N_mm2: float
    torsional_moment_kNm: float
    torsional_shear_stress_N_mm2: float
    Asv_sv_mm2_mm: float
    As_tens_mm2: float
    Diameter_tens_bars_mm: float
    num_tens_bars: float
    As_comp_mm2: float
    Diameter_comp_bars_mm: float
    num_comp_bars: float
    deflection_passed: bool
    anchorage_length_mm: float

class beamOutput(BaseModel):
    comp_num_bars : float
    comp_diameter: float
    comp_area: float
    tens_num_bars: float
    tens_diameter: float
    tens_area: float
    link_diameter: float
    link_spacing: float
    link_value: float



    ###########################
    #######BeamRecords
from datetime import datetime


class BeamRecordOutput(BeamInput, beamOutput):
    id: int
    created_at: datetime

    class config:
        orm_mode = True


