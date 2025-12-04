from pydantic import BaseModel


class ColumnInput(BaseModel):
    fy: float
    fcu: float
    Gk: float
    Qk: float
    width: int
    depth: int


class ColumnOutput(BaseModel):
    number_of_bars: int
    diameter_bars: int
    area_steel: int
    spacing_links: int
    diameter_links: int


class AxiallyLoadedOutput(BaseModel):
    rebar_count: int
    bar_diameter: int
    area: int
    stirrup_diameter: int
    spacing: int
    height: int
    width: int
    cover: int


class UniaxiallyLoadedColumnOutput(BaseModel):
    A_s: float
    Bar_diameter: int
    Number_bars: int
    link_spacing: float
    link_dia: int
    slender: bool
    design_chart: list


class UniaxiallyLoadedColumnInput(BaseModel):
    width: int
    depth: int
    f_c: float
    f_y: float
    cover: int
    bar_dia: int
    link_dia: int
    axial_load: float
    Mx: float
    clear_height: int
    braced: bool
    end_condition_top: int
    end_condition_bottom: int


class AxiallyLoadedColumnInput(BaseModel):
    width: int
    depth: int
    f_c: float
    f_y: float
    cover: int
    bar_dia: int
    link_dia: int
    axial_load: float
    clear_height: int
    braced: bool
    end_condition_top: int
    end_condition_bottom: int


class AxiallyLoadedColumnOutput(BaseModel):
    A_s: float
    Bar_diameter: int
    Number_bars: int
    link_spacing: int
    link_dia: int
    N_u: float


class BiaxiallyLoadedColumnOutput(BaseModel):
    A_s: float
    Bar_diameter: int
    Number_bars: int
    link_spacing: float
    link_dia: int
    slender: str
    design_chart: list


class BiaxiallyLoadedColumnInput(BaseModel):
    width: int
    depth: int
    f_c: float
    f_y: float
    cover: int
    bar_dia: int
    link_dia: int
    axial_load: float
    Mx: float
    My: float
    clear_height: int
    braced: bool
    end_condition_top: int
    end_condition_bottom: int


class InclinedColumnInput(BaseModel):
    length: float
    width: float
    height: float
    axial_load: float
    cover: float
    inclination_angle: float
    fy: float
    fc: float


class InclinedColumnOutput(BaseModel):
    effective_length_mm: float
    axial_load_KN: float
    moment_KNm: float
    reinforcement_area_mm2: float
