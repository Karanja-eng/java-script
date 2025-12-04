# api/endpoints/stairs.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .Stairsclasses import (
    StairInput,
    StairOutput,
    CantileverStairInput,
    CantileverStairOutput,
)
from .StairsDatabase import (
    StairInputRecord,
    StairOutputRecord,
    CantileverStairInputRecord,
    CantileverStairOutputRecord,
)
from .Longitudinal import StairDesigner
from .database import get_db

from .Contilevered import CantileverStaircase, Concrete, Steel

router = APIRouter()


@router.post("/stairs", response_model=StairOutput)
def design_stair_api(data: StairInput, db: Session = Depends(get_db)):
    # Save input
    input_record = StairInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # Run design
    stair = StairDesigner(**data.dict())
    result = stair.design()

    # Save output
    output_record = StairOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    # Return result
    return StairOutput(**result)


import json

router = APIRouter()


@router.post("/cantilever_staircase", response_model=CantileverStairOutput)
def design_cantilever_staircase(
    data: CantileverStairInput, db: Session = Depends(get_db)
):
    # Store input
    input_record = CantileverStairInputRecord(
        num_treads=data.num_treads,
        tread_params=json.dumps(data.tread_params or {}),
        support_type=data.support_type,
        depth=data.depth,
        width=data.width,
        thickness=data.thickness,
        material_type=data.material_type,
    )
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # Prepare material
    material = Concrete() if data.material_type == "Concrete" else Steel()

    # Design instance
    stair = CantileverStaircase(
        num_treads=data.num_treads,
        tread_params=data.tread_params,
        support_type=data.support_type,
        depth=int(data.depth) if data.depth is not None else 300,
        width=int(data.width) if data.width is not None else 150,
        thickness=int(data.thickness) if data.thickness is not None else 200,
        material=material,
    )

    # Perform calculations
    total_load = stair.calculate_total_load()
    moment = stair.calculate_moment()
    shear = stair.calculate_shear()
    deflection = stair.calculate_deflection()
    is_safe, stress = stair.check_structural_integrity()
    reinforcement, _ = stair.calculate_reinforcement()
    bs_compliant, compliance_msg = stair.check_bs_compliance()

    result = {
        "total_load": total_load,
        "moment": moment,
        "shear": shear,
        "deflection": deflection,
        "is_safe": is_safe,
        "stress": stress,
        "reinforcement": reinforcement,
        "bs_compliant": bs_compliant,
        "compliance_msg": compliance_msg,
    }

    # Store output
    output_record = CantileverStairOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return CantileverStairOutput(**result)
