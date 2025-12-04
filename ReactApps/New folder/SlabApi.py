from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .SlabClasses import (
    FlatSlabInput,
    FlatSlabOutput,
    OneWaySlabInput,
    OneWaySlabOutput,
    RibbedSlabInput,
    RibbedSlabOutput,
    TwoWaySlabInput,
    TwoWaySlabOutput,
    WaffleSlabInput,
    WaffleSlabOutput,
)

from .Slabdatabase import (
    FlatSlabDesignInputRecord,
    FlatSlabDesignOutputRecord,
    OneWaySlabInputRecord,
    OneWaySlabOutputRecord,
    RibbedSlabInputRecord,
    RibbedSlabOutputRecord,
    WaffleSlabInputRecord,
    WaffleSlabOutputRecord,
    TwoWaySlabOutputRecord,
    TwoWaySlabInputRecord,
)


from .database import get_db

from .FlatSlabs import FlatSlab
from .OneWaySlabs import OneWaySlab
from .RibbedSlab import RibbedSlab
from .WaffleSlab import WaffleSlab
from .TwoWayslab import TwoWaySlab


router = APIRouter()


@router.post("/flat_slab", response_model=FlatSlabOutput)
def design_flat_slab(data: FlatSlabInput, db: Session = Depends(get_db)):
    input_record = FlatSlabDesignInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    slab = FlatSlab(data.dict())
    result = slab.run_design()

    output_record = FlatSlabDesignOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return FlatSlabOutput(**result)


@router.post("/one_way_slab", response_model=OneWaySlabOutput)
def design_one_way_slab_api(data: OneWaySlabInput, db: Session = Depends(get_db)):
    input_record = OneWaySlabInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    slab = OneWaySlab(data.dict())
    result = slab.run_design()

    output_record = OneWaySlabOutputRecord(
        input_id=input_record.id,
        moment=result["moment"],
        reinforcement=result["reinforcement"],
        shear=result["shear"],
        deflection=result["deflection"],
    )
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return result


@router.post("/ribbed_slab", response_model=RibbedSlabOutput)
def design_ribbed_slab_api(data: RibbedSlabInput, db: Session = Depends(get_db)):
    input_record = RibbedSlabInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    slab = RibbedSlab(data.dict())
    result = slab.run_design()

    output_record = RibbedSlabOutputRecord(
        input_id=input_record.id,
        moment=result["moment"],
        reinforcement=result["reinforcement"],
        shear=result["shear"],
        deflection=result["deflection"],
    )
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return result


from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

router = APIRouter()


@router.post("/two_way_slab", response_model=TwoWaySlabOutput)
def design_two_way_slab(data: TwoWaySlabInput, db: Session = Depends(get_db)):
    # Save input
    input_record = TwoWaySlabInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # Run design
    slab = TwoWaySlab(data.dict())
    result = slab.run_design()

    # Save output
    output_record = TwoWaySlabOutputRecord(
        input_id=input_record.id,
        msx=result["moments"]["msx"],
        msy=result["moments"]["msy"],
        As_short=result["reinforcement"]["short_span"],
        As_long=result["reinforcement"]["long_span"],
        shear_v=result["shear"]["v"],
        shear_vc=result["shear"]["v_c"],
        shear_ok=float(result["shear"]["shear_ok"]),
        deflection_actual=result["deflection"]["actual"],
        deflection_allowable=result["deflection"]["allowable"],
        deflection_ok=float(result["deflection"]["deflection_ok"]),
    )
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return TwoWaySlabOutput(**result)


@router.post("/waffle_slab", response_model=WaffleSlabOutput)
def design_waffle_slab_api(data: WaffleSlabInput, db: Session = Depends(get_db)):
    input_record = WaffleSlabInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    slab = WaffleSlab(data.dict())
    result = slab.run_design()

    output_record = WaffleSlabOutputRecord(
        input_id=input_record.id,
        moment=result["moment"],
        rib_reinforcement=result["reinforcement"]["rib"],
        topping_reinforcement=result["reinforcement"]["topping"],
        shear_ok=result["shear"]["shear_ok"],
        v=result["shear"]["v"],
        v_c=result["shear"]["v_c"],
        deflection_ok=result["deflection"]["deflection_ok"],
        allowable_span_to_depth=result["deflection"]["allowable"],
        actual_span_to_depth=result["deflection"]["actual"],
    )
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return output_record
