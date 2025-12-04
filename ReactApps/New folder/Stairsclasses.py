from pydantic import BaseModel, Field
from typing import Optional, Dict


# models/stairs.py
from pydantic import BaseModel


class StairInput(BaseModel):
    fcu: float
    fy: float
    finishes: float
    Qk: float
    th: float
    ris: float
    cvr: float
    l: float
    bar: float


class StairOutput(BaseModel):
    bar_spacing: float
    area_used: float
    bar_diameter: float


class CantileverStairInput(BaseModel):
    num_treads: int = Field(..., gt=0)
    tread_params: Optional[Dict] = None
    support_type: str = Field(..., regex="^(spine|spandrel)$")
    depth: Optional[float] = None
    width: Optional[float] = None
    thickness: Optional[float] = None
    material_type: str = Field(..., regex="^(Concrete|Steel)$")


class CantileverStairOutput(BaseModel):
    total_load: float
    moment: float
    shear: float
    deflection: float
    is_safe: bool
    stress: float
    reinforcement: float
    bs_compliant: bool
    compliance_msg: str
