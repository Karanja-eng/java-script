# FoundationApi.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import get_db

# databse Import
from .FoundationDatabases import (
    CombinedFootingInputRecord,
    CombinedFootingOutputRecord,
    ContinuousStripInputRecord,
    ContinuousStripOutputRecord,
    SquarePadInputRecord,
    SquarePadOutputRecord,
    IsolatedPadAxialInputRecord,
    IsolatedPadEccentricInputRecord,
    PileCapInputRecord,
    PileCapOutputRecord,
)


# Inputs / Outputs import
from .FoundationClasses import (
    CombinedFootingInput,
    CombinedFootingOutput,
    ContinuousStripInput,
    ContinuousStripOutput,
    SquarePadInput,
    SquarePadOutput,
    IsolatedPadAxialInput,
    IsolatedPadEccentricInput,
    PileCapInput,
    PileCapOutput,
)

# Calculation Logic Import
from .CombinedFooting import calculate_combined_footing
from .CombinedStrip import calculate_continuous_strip_footing
from .foundation import design_foundation
from .IsolatedBase import design_isolated_pad_axial
from .IsolatedEccentric import design_isolated_pad_eccentric
from .PileCaps import design_pile_cap


router = APIRouter(prefix="/foundation", tags=["foundation"])


@router.post("/combined_footing", response_model=CombinedFootingOutput)
def design_combined_footing_api(
    data: CombinedFootingInput, db: Session = Depends(get_db)
):
    input_record = CombinedFootingInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    result = calculate_combined_footing(data)
    output_record = CombinedFootingOutputRecord(input_id=input_record.id)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)
    return CombinedFootingOutput(**result)


@router.post("/combined_strip", response_model=ContinuousStripOutput)
def design_combined_strip_api(
    data: ContinuousStripInput, db: Session = Depends(get_db)
):
    input_record = ContinuousStripInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    result = calculate_continuous_strip_footing(data)

    output_record = ContinuousStripOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return ContinuousStripOutput(**result)


@router.post("/isolated_pad", response_model=SquarePadOutput)
def design_isolated_pad_api(data: SquarePadInput, db: Session = Depends(get_db)):
    input_record = SquarePadInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)
    result = design_foundation(
        data.Gk,
        data.Qk,
        data.B_capacity,
        data.h,
        data.S_c,
        data.c,
        data.b_D,
        data.fcu,
        data.fy,
        data.bar_diameter,
    )
    output_record = SquarePadOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)
    return SquarePadOutput(**result)


@router.post("/isolated_pad_axial", response_model=IsolatedPadAxialInput)
def design_pad_axial(data: IsolatedPadAxialInput, db: Session = Depends(get_db)):
    input_record = IsolatedPadAxialInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    result = design_isolated_pad_axial(
        data.Gk,
        data.Qk,
        data.safe_bearing_pressure,
        data.f_ck,
        data.f_yk,
        data.cover,
        data.bar_dia,
    )

    output_record = IsolatedPadAxialInputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return IsolatedPadAxialInput(**result)


@router.post("/isolated_pad_eccentric", response_model=IsolatedPadEccentricInput)
def design_pad_eccentric(
    data: IsolatedPadEccentricInput, db: Session = Depends(get_db)
):
    input_record = IsolatedPadEccentricInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    result = design_isolated_pad_eccentric(
        data.f_ck,
        data.f_yk,
        data.cover,
        data.Gk,
        data.Qk,
        data.M,
        data.bar_dia,
        data.safe_bearing_pressure,
        data.column_size,
    )

    output_record = IsolatedPadEccentricInputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return IsolatedPadEccentricInput(**result)


@router.post("/pile_cap", response_model=PileCapOutput)
def design_pile_cap(data: PileCapInput, db: Session = Depends(get_db)):
    input_record = PileCapInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    result = design_pile_cap(
        data.axial_load,
        data.num_piles,
        data.pile_diameter,
        data.pile_capacity,
        data.f_ck,
        data.f_yk,
        data.cover,
        data.bar_dia,
    )

    output_record = PileCapOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return PileCapOutput(**result)
