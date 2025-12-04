from pydantic import BaseModel
from typing import Dict, Union, Optional


class FlatSlabInput(BaseModel):
    span: float
    thickness: float
    drop_thickness: float
    cover: float
    bar_dia: float
    f_c: float
    f_y: float
    dead_load: float
    live_load: float
    column_dia: float


class FlatSlabOutput(BaseModel):
    moments: Dict[str, float]
    reinforcement: Dict[str, float]
    punching_shear: Dict[str, Union[float, bool]]
    deflection: Dict[str, Union[float, bool]]


class OneWaySlabInput(BaseModel):
    length: float
    thickness: float
    f_c: float
    f_y: float
    dead_load: float
    live_load: float
    cover: float = 20
    bar_dia: float = 10


class OneWaySlabOutput(BaseModel):
    moment: float
    reinforcement: float
    shear: dict
    deflection: dict


class RibbedSlabInput(BaseModel):
    span: float
    rib_width: float
    thickness: float
    topping_thickness: float
    f_c: float
    f_y: float
    dead_load: float
    live_load: float
    cover: float = 25
    bar_dia: float = 12
    rib_spacing: float


class RibbedSlabOutput(BaseModel):
    moment: float
    reinforcement: dict
    shear: dict
    deflection: dict


class TwoWaySlabInput(BaseModel):
    short_span: float
    long_span: float
    thickness: float
    f_c: float
    f_y: float
    dead_load: float
    live_load: float
    cover: float = 20
    bar_dia: float = 10


class TwoWaySlabOutput(BaseModel):
    moments: dict
    reinforcement: dict
    shear: dict
    deflection: dict


class WaffleSlabInput(BaseModel):
    span: float
    rib_width: float
    thickness: float
    topping_thickness: float
    f_c: float
    f_y: float
    dead_load: float
    live_load: float
    cover: float = 25
    bar_dia: float = 12
    rib_spacing: float


class WaffleSlabOutput(BaseModel):
    moment: float
    rib_reinforcement: float
    topping_reinforcement: float
    shear_ok: bool
    v: float
    v_c: float
    deflection_ok: bool
    allowable_span_to_depth: float
    actual_span_to_depth: float
