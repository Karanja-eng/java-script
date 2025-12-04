from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import get_db


import logging

# Database Import
from .BeamDatabases import (
    BeamDesignRecordInput,
    BeamDesignRecordOutput,
    Continuous_BeamRecordInput,
    Continuous_BeamRecordOutput,
    CurvedBeamRecordInput,
    CurvedBeamRecordOutput,
    CantileverBeamRecordInput,
    CantileverBeamRecordOutput,
)


# Calculation Logic Import
from .beam import design_beam
from .simplySupportedBeam import design_simply_supported_beam
from .Continuous import design_continuous_beam
from .Contilever import design_cantilever_beam
from .curved import design_curved_beam


# Output and Input  Imports
from .beamClasses import (
    BeamInput,
    SimplySupportedBeamInput,
    ContinuousBeamInput,
    CantileverBeamInput,
    CurvedBeamInput,
)
from .beamClasses import (
    CantileverBeamOutput,
    SimplySupportedBeamOutput,
    ContinuousBeamOutput,
    CurvedBeamOutput,
    beamOutput,
)
from .beamClasses import BeamRecordOutput

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/beam_Design", response_model=beamOutput)
def design_beam_API(data: BeamInput, db: Session = Depends(get_db)):
    # Loggs to check input data recieved in terminal
    print("Endpoint Hit")
    logger.info(
        f"""Received Data : Span={data.Span}, Fcu={data.Fcu},
                 Fy={data.Fy}, depth= {data.depth}, breadth = {data.breadth} ,
                """
    )
    # save Input
    input_record = BeamDesignRecordInput()

    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # Design Logic
    result = design_beam(
        data.Span,
        data.depth,
        data.breadth,
        data.Fcu,
        data.Fy,
        data.fyv,
        data.cover,
        data.comp,
        data.tens,
        data.link,
        data.Gk,
        data.Qk,
    )

    # Save output to databse
    output_record = BeamDesignRecordOutput(
        input_id=input_record.id,
        comp_num_bars=result["comp_num_bars"],
        comp_diameter=result["comp_diameter"],
        comp_area=result["comp_area"],
        tens_num_bars=result["tens_num_bars"],
        tens_diameter=result["tens_diameter"],
        tens_area=result["tens_area"],
        link_diameter=result["link_diameter"],
        link_spacing=result["link_spacing"],
        link_value=result["link_value"],
    )
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return beamOutput(**result)


@router.post("/design_simply_supported_beam", response_model=SimplySupportedBeamOutput)
def design_simply_supported(
    data: SimplySupportedBeamInput, db: Session = Depends(get_db)
):
    input_record = BeamDesignRecordInput()
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # Design Logic

    result = design_simply_supported_beam(
        data.span,
        data.dead_load,
        data.imposed_load,
        data.fcu,
        data.fy,
        data.exposure_class,
    )

    return SimplySupportedBeamOutput(**result)


@router.post("/design_continuous_beam", response_model=ContinuousBeamOutput)
def design_continuous(data: ContinuousBeamInput, db: Session = Depends(get_db)):

    input_records = Continuous_BeamRecordInput()
    db.add(input_records)
    db.commit()
    db.refresh(input_records)

    result = design_continuous_beam(
        data.spans,
        data.dead_loads,
        data.imposed_loads,
        data.fcu,
        data.fy,
        data.exposure_class,
    )
    beamOutput = Continuous_BeamRecordOutput(
        input_id=input_records.id,
        ultimate_loads_kN_m=result["ultimate_loads_kN_m"],
        effective_depth_mm=result["effective_depth_mm"],
        width_mm=result["width_mm"],
        nominal_cover_mm=result["nominal_cover_mm"],
        end_moments_kNm=result["end_moments_kNm"],
        reactions_kN=result["reactions_kN"],
        max_moments_kNm=result["max_moments_kNm"],
        shear_force_kN=result["shear_force_kN"],
        shear_stress_N_mm2=result["shear_stress_N_mm2"],
        vc_N_mm2=result["vc_N_mm2"],
        Asv_sv_mm2_mm=result["Asv_sv_mm2_mm"],
        reinforcement=result["reinforcement"],
        deflection_passed=result["deflection_passed"],
        anchorage_length_mm=result["anchorage_length_mm"],
    )
    db.add(beamOutput)
    db.commit()
    db.refresh(beamOutput)
    # Save output to database
    return ContinuousBeamOutput(**result)


@router.post("/design_cantilever_beam", response_model=CantileverBeamOutput)
def design_cantilever(data: CantileverBeamInput, db: Session = Depends(get_db)):
    input_record = CantileverBeamRecordInput()
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    result = design_cantilever_beam(
        data.span,
        data.dead_load,
        data.imposed_load,
        data.fcu,
        data.fy,
        data.exposure_class,
    )

    output_record = CantileverBeamRecordOutput(
        input_id=input_record.id,
        ultimate_load_kN_m=result["ultimate_load_kN_m"],
        effective_depth_mm=result["effective_depth_mm"],
        width_mm=result["width_mm"],
        nominal_cover_mm=result["nominal_cover_mm"],
        design_moment_kNm=result["design_moment_kNm"],
        shear_force_kN=result["shear_force_kN"],
        shear_stress_N_mm2=result["shear_stress_N_mm2"],
        vc_N_mm2=result["vc_N_mm2"],
        Asv_sv_mm2_mm=result["Asv_sv_mm2_mm"],
        As_tens_mm2=result["As_tens_mm2"],
        As_comp_mm2=result["As_comp_mm2"],
        deflection_passed=result["deflection_passed"],
        anchorage_length_mm=result["anchorage_length_mm"],
    )
    db.add(output_record)
    db.commit()
    db.refresh(output_record)
    return CantileverBeamOutput(**result)


@router.post("/design_curved_beam", response_model=CurvedBeamOutput)
def design_curved(data: CurvedBeamInput, db: Session = Depends(get_db)):

    input_record = CurvedBeamRecordInput()
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    result = design_curved_beam(
        data.comp,
        data.tens,
        data.radius,
        data.arc_length,
        data.dead_load,
        data.imposed_load,
        data.fcu,
        data.fy,
        data.exposure_class,
        data.support_type,
    )
    output_record = CurvedBeamRecordOutput(
        input_id=input_record.id,
        ultimate_loads_kN_m=result["ultimate_loads_kN_m"],
        effective_depth_mm=result["effective_depth_mm"],
        width_mm=result["width_mm"],
        nominal_cover_mm=result["nominal_cover_mm"],
        design_moment_kNm=result["design_moment_kNm"],
        shear_force_kN=result["shear_force_kN"],
        shear_stress_N_mm2=result["shear_stress_N_mm2"],
        vc_N_mm2=result["vc_N_mm2"],
        torsional_moment=result["torsional_moment"],
        vt=result["vt"],
        Asv_sv_mm2_mm=result["Asv_sv_mm2_mm"],
        As_tens_mm2=result["As_tens_mm2"],
        diameter_tens_bars=result["diameter_tens_bars"],
        num_tens_bars=result["num_tens_bars"],
        As_comp_mm2=result["As_comp_mm2"],
        diameter_comp_bars=result["diameter_comp_bars"],
        num_comp_bars=result["num_comp_bars"],
        deflection_passed=result["deflection_passed"],
        anchorage_length_mm=result["anchorage_length"],
    )
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return CurvedBeamOutput(**result)
