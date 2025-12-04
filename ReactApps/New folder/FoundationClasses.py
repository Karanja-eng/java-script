from pydantic import BaseModel

class CombinedFootingInput(BaseModel):
    dead_loads: list[float]
    imposed_loads: list[float]
    positions: list[float]
    safe_bearing_pressure: float
    f_ck: float
    f_yk: float
    cover: float
    column_size: float  # in mm
    bar_dia: float  # in mm

class CombinedFootingOutput(BaseModel):
    long_provided : float
    long_bar_dia: float
    long_spacing: float
    long_area: float
    trans_provided: float
    trans_bar_dia: float
    trans_spacing: float
    trans_area_used: float

class ContinuousStripInput(BaseModel):
    dead_loads  : list[float]
    imposed_loads  : list[float]
    positions : list[float]
    cover: float
    column_size: float  # in mm
    f_ck: float
    f_yk: float   
    safe_bearing_pressure : float
    bar_diameter : int

class ContinuousStripOutput(BaseModel):
    Total_Load: float
    Length: float
    Width: float
    Pressure: float
    Effective_Depth: float
    Max_Moment: float
    Max_Shear: float
    Long_Provided: float
    Long_bar_dia: float
    Long_spacing: float
    Long_area: float
    trans_provided: float
    trans_bar_dia: float
    trans_spacing: float
    trans_area : float

class SquarePadInput(BaseModel):
    Gk : float
    Qk : float
    B_capacity : float
    h : float
    S_c : float
    c:float
    b_D : float
    fcu : float
    fy : float
    bar_diameter : int

class SquarePadOutput(BaseModel):
    Required_Area: float
    bar_diameter: int
    bar_spacing: float
    Provided_Area: float
    Foundation_Length: float
    Foundation_Depth: float

class IsolatedPadAxialInput(BaseModel):
    Gk : float
    Qk : float
    safe_bearing_pressure : float
    f_ck : float
    f_yk : float
    cover : int
    bar_dia : float

class IsolatedPadAxialOutput(BaseModel):
    bar_diametere : int
    bar_spacing : int
    area_used : int
    area_provided : float
    Length_base : float
    Design_Load : float

class IsolatedPadEccentricInput(BaseModel):
    f_ck : float
    f_yk : float
    cover : int
    Gk : float
    Qk : float
    M : float
    bar_dia : int
    safe_bearing_pressure : float
    column_size : float  # in mm

class IsolatedPadEccentricOutput(BaseModel):
    Bar_diameter : int
    bar_sacing : int
    area_used : int
    area_provided : float
    base_width : float
    eccentricity : float
    punching_shear_check : str
    vertical_shear_check : str

class PileCapInput(BaseModel):
    axial_load: float  # in kN
    num_piles: int
    pile_diameter: float  # in mm
    pile_capacity: float  # in kN
    f_ck: float  # Concrete compressive strength in MPa
    f_yk: float  # Steel yield strength in MPa
    cover: float  # Cover in mm
    bar_dia: float  # Bar diameter in mm

class PileCapOutput(BaseModel):
    cap_side: float  # Side length of the pile cap in m
    bar_diameter: float  # Diameter of the reinforcement bars in mm
    bar_spacing: float  # Spacing of the reinforcement bars in mm
    area_used: float  # Area of reinforcement used in mm²
    Shear_check: str  # Shear check result
    punching_shear_check: str  # Punching shear check result
    pile_capacity_check: str  # Pile capacity check result
    pile_spacing: float  # Spacing between piles in m
    





    
