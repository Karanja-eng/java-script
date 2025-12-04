from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import get_db

from .RetainingClasses import (
    ContileverRetainingInput,
    ContileverRetainingOutput,
    CircularTankInput,
    CircularTankOutput,
    CounterfortRetainingWallInput,
    CounterfortRetainingWallOutput,
    RectangularTankInput,
    RectangularTankOutput,
)

from .RetainingDatabases import (
    ContileverRetainingDesignRecordInput,
    ContileverRetainingDesignRecordOutput,
    CircularTankDesignRecordInput,
    CircularTankDesignRecordOutput,
    CounterfortRetainingWallDesignRecordInput,
    CounterfortRetainingWallDesignRecordOutput,
    RectangularTankInputRecord,
    RectangularTankOutputRecord,
)

from .Cantilever import CantileverRetainingWall
from .circularTanks import CircularTank
from .counterfort import CounterfortRetainingWall
from .Rectangulartanks import RectangularTank


router = APIRouter()

from .Retaining import RetainingWall


@router.post("/contilever_retaining", response_model=ContileverRetainingOutput)
def design_retaining_wall(
    data: ContileverRetainingInput, db: Session = Depends(get_db)
):
    # Save input to database
    input_record = ContileverRetainingDesignRecordInput(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # Create CantileverRetainingWall instance from Pydantic input
    wall = CantileverRetainingWall(**data.dict())
    result = wall.design(effective_depth=0.45)

    output_record = ContileverRetainingDesignRecordOutput(
        input_id=input_record.id, **result
    )
    db.add(output_record)
    db.commit()
    db.refresh(output_record)
    # Return result
    return ContileverRetainingOutput(**result)


@router.post("/circular_tank", response_model=CircularTankOutput)
def design_circular_tank_api(data: CircularTankInput, db: Session = Depends(get_db)):
    # 1. Save input to DB
    input_record = CircularTankDesignRecordInput(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # 2. Create CircularTank instance from input
    tank = CircularTank(**data.dict())

    # 3. Run design
    result = tank.design()

    # 4. Save output to DB
    output_record = CircularTankDesignRecordOutput(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    # 5. Return design result
    return CircularTankOutput(**result)


@router.post(
    "/counterfort_retaining_wall", response_model=CounterfortRetainingWallOutput
)
def design_counterfort_wall_api(
    data: CounterfortRetainingWallInput, db: Session = Depends(get_db)
):
    # 1. Save input
    input_record = CounterfortRetainingWallDesignRecordInput(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # 2. Create instance and run design
    wall = CounterfortRetainingWall(**data.dict())
    result = wall.design(effective_depth=0.45)

    # 3. Save output
    output_record = CounterfortRetainingWallDesignRecordOutput(
        input_id=input_record.id, **result
    )
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    # 4. Return response
    return CounterfortRetainingWallOutput(**result)


@router.post("/rectangular_tank", response_model=RectangularTankOutput)
def design_rectangular_tank_api(
    data: RectangularTankInput, db: Session = Depends(get_db)
):
    # Save input
    input_record = RectangularTankInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # Design
    tank = RectangularTank(**data.dict())
    result = tank.design()

    # Save output
    output_record = RectangularTankOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    # Return result
    return RectangularTankOutput(**result)
