from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import logging

logger = logging.getLogger(__name__)

from .database import get_db
from .ColumnClasses import (
    ColumnInput,
    ColumnOutput,
    AxiallyLoadedOutput,
    BiaxiallyLoadedColumnInput,
    UniaxiallyLoadedColumnInput,
    BiaxiallyLoadedColumnOutput,
    UniaxiallyLoadedColumnOutput,
    AxiallyLoadedColumnInput,
    InclinedColumnInput,
    InclinedColumnOutput,
)
from .ColumnDatabases import (
    ColumnDesignRecordInput,
    ColumnDesignRecordOutput,
    BiaxiallyLoadedColumnInputRecords,
    BiaxiallyLoadeedColumnOutputRecords,
    UniaxiallyLoadedColumnInputRecords,
    UniaxiallyLoadeedColumnOutputRecords,
)
from .column import design_column
from .AxiallyLoaded import AxiallyLoadedColumn
from .UniAxially import UniaxiallyLoadedColumn
from .BiAxially import BiaxiallyLoadedColumn
from .Inclined import Column

router = APIRouter()


@router.post("/axially_loaded_Design", response_model=AxiallyLoadedOutput)
def design_axially_loaded_column_API(
    data: AxiallyLoadedColumnInput, db: Session = Depends(get_db)
):
    logger.info("Endpoint Hit: axially_loaded_Design")
    # Save Input
    input_record = ColumnDesignRecordInput(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # Design Logic
    column = AxiallyLoadedColumn(data)

    # Assuming design_axially_loaded_column is a method of AxiallyLoadedColumn
    num_bars, diameter, area, diam, spacing, side, cover = column.design()

    # Save output to database
    output_record = ColumnDesignRecordOutput(
        input_id=input_record.id,
        rebar_count=num_bars,
        bar_diameter=diameter,
        area=area,
        stirrup_diameter=diam,
        spacing=spacing,
        height=side,
        width=side,
        cover=cover,
    )
    db.add(output_record)
    db.commit()

    logger.info(
        f"num_bars={num_bars}, diameter={diameter}, area={area}, diam={diam}, spacing={spacing}, side={side}, cover={cover}"
    )

    return AxiallyLoadedOutput(
        rebar_count=int(num_bars),
        bar_diameter=int(diameter),
        area=int(area),
        stirrup_diameter=int(diam),
        spacing=int(spacing),
        height=int(side),
        width=int(side),
        cover=int(cover),
    )


@router.post("/column_Design", response_model=ColumnOutput)
def design_column_API(data: ColumnInput):

    number_of_bars, diameter_bars, area_steel, spacing_links, diameter_links = (
        design_column(data.fy, data.fcu, data.Gk, data.Qk, data.width, data.depth)
    )

    return ColumnOutput(
        number_of_bars=int(number_of_bars),
        diameter_bars=int(diameter_bars),
        area_steel=int(area_steel),
        spacing_links=int(spacing_links),
        diameter_links=int(diameter_links),
    )


@router.post("/biaxially_loaded_Design", response_model=BiaxiallyLoadedColumnOutput)
def design_biaxially_loaded_column_API(
    data: BiaxiallyLoadedColumnInput, db: Session = Depends(get_db)
):
    logger.info("Endpoint Hit: biaxially_loaded_Design")
    # Save Input
    input_record = BiaxiallyLoadedColumnInputRecords(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # Design Logic
    column = BiaxiallyLoadedColumn(data)
    A_s, diameter, number, link_spacing, link_dia, slenderness, chart_data = (
        column.design()
    )

    # Save output to database
    output_record = BiaxiallyLoadeedColumnOutputRecords(
        input_id=input_record.id,
        rebar_count=number,
        bar_diameter=diameter,
        area=A_s,
        stirrup_diameter=link_dia,
        spacing=link_spacing,
        slenderness=slenderness,
        design_chart=chart_data,
    )
    db.add(output_record)
    db.commit()

    return BiaxiallyLoadedColumnOutput(
        Number_bars=int(number),
        Bar_diameter=int(diameter),
        A_s=int(A_s),
        link_spacing=int(link_spacing),
        link_dia=int(link_dia),
        slender=slenderness,
        design_chart=list(chart_data),
    )


@router.post("/uniaxially_loaded_Design", response_model=UniaxiallyLoadedColumnOutput)
def design_uniaxially_loaded_column_API(
    data: UniaxiallyLoadedColumnInput, db: Session = Depends(get_db)
):
    logger.info("Endpoint Hit: uniaxially_loaded_Design")
    # Save Input
    input_record = UniaxiallyLoadedColumnInputRecords(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # Design Logic
    column = UniaxiallyLoadedColumn(data)
    A_s, Bar_diameter, Number_bars, link_spacing, link_dia, slender, design_chart = (
        column.design()
    )

    # Save output to database
    output_record = UniaxiallyLoadeedColumnOutputRecords(
        input_id=input_record.id,
        rebar_count=Number_bars,
        bar_diameter=Bar_diameter,
        area=A_s,
        stirrup_diameter=link_dia,
        spacing=link_spacing,
    )
    db.add(output_record)
    db.commit()

    return UniaxiallyLoadedColumnOutput(
        Number_bars=int(Number_bars),
        Bar_diameter=int(Bar_diameter),
        A_s=int(A_s),
        link_dia=int(link_dia),
        link_spacing=int(link_spacing),
        slender=bool(slender),
        design_chart=list(design_chart),
    )


@router.post("design_inclined_column", response_model=InclinedColumnOutput)
def design_inclined_column_input_API(data: InclinedColumnInput):
    column = Column(
        length=data.length,
        width=data.width,
        height=data.height,
        inclination_angle=data.inclination_angle,
        fy=data.fy,
        fc=data.fc,
        cover=data.fc,
        axial_load=data.axial_load,
    )
    result = column.design_summary()

    return result
