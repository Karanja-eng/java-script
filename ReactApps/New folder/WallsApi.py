from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import math


from .Walldatabase import (
    SlenderWallInputRecord,
    SlenderWallOutputRecord,
    StockyWallInputRecord,
    StockyWallOutputRecord,
    ReinforcedWallInputRecord,
    ReinforcedWallOutputRecord,
    PlainWallUnbracedInputRecord,
    PlainWallUnbracedOutputRecord,
    RCWallCombinedInputRecord,
    RCWallCombinedOutputRecord,
)
from .WallsClasses import (
    SlenderWallInput,
    SlenderWallOutput,
    StockyWallInput,
    StockyWallOutput,
    ReinforcedWallInput,
    ReinforcedWallOutput,
    PlainWallUnbracedInput,
    PlainWallUnbracedOutput,
    RCWallCombinedInput,
    RCWallCombinedOutput,
)

from .PlainSlender import PlainConcreteWallSlender

from .database import get_db

router = APIRouter()


@router.post("/plain_concrete_wall_slender", response_model=SlenderWallOutput)
def design_plain_concrete_wall(data: SlenderWallInput, db: Session = Depends(get_db)):
    # Save input
    input_record = SlenderWallInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    wall = PlainConcreteWallSlender(
        thickness=data.thickness, length=data.length, height=data.height, f_ck=data.f_ck
    )

    slenderness = wall.calculate_slenderness(braced=True)
    n_u, A_s = wall.design_slender_braced(
        axial_load=data.axial_load, eccentricity=data.eccentricity
    )

    # Redo internal calculations (avoid print)
    e_a = (data.height) ** 2 / (2500 * data.thickness) / 1000
    e_x = max(data.eccentricity / 1000, data.thickness / 1000 / 20, 0.02)
    total_e = 1.2 * e_x + 2 * e_a
    total_capacity = n_u * data.length / 1000
    bar_dia = 10
    spacing = int(1000 / (A_s / (math.pi * (bar_dia / 2) ** 2)))
    spacing = max(100, min(300, spacing))
    passed = data.axial_load <= total_capacity

    result = {
        "slenderness": slenderness,
        "slenderness_eccentricity": e_a,
        "total_eccentricity": total_e,
        "axial_capacity_per_meter": n_u,
        "total_capacity": total_capacity,
        "axial_check_passed": passed,
        "reinforcement_area": A_s,
        "bar_diameter": bar_dia,
        "bar_spacing": spacing,
    }

    # Save output
    output_record = SlenderWallOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return SlenderWallOutput(**result)


from .PlainConcStocky import PlainConcreteWall


@router.post("/plain_concrete_wall_stocky", response_model=StockyWallOutput)
def design_stocky_concrete_wall(data: StockyWallInput, db: Session = Depends(get_db)):
    # Save input
    input_record = StockyWallInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    wall = PlainConcreteWall(
        thickness=data.thickness, length=data.length, height=data.height, f_ck=data.f_ck
    )

    slenderness = wall.calculate_slenderness(braced=True)
    n_u, A_s = wall.design_stocky_braced(
        axial_load=data.axial_load, eccentricity=data.eccentricity
    )

    # Redo internal calculations (avoid print outputs)
    e_x = max(data.eccentricity / 1000, data.thickness / 1000 / 20, 0.02)
    total_capacity = n_u * data.length / 1000
    passed = data.axial_load <= total_capacity
    bar_dia = 10
    spacing = int(1000 / (A_s / (math.pi * (bar_dia / 2) ** 2)))
    spacing = max(100, min(300, spacing))

    result = {
        "slenderness": slenderness,
        "resultant_eccentricity": e_x,
        "axial_capacity_per_meter": n_u,
        "total_capacity": total_capacity,
        "axial_check_passed": passed,
        "reinforcement_area": A_s,
        "bar_diameter": bar_dia,
        "bar_spacing": spacing,
    }

    # Save output
    output_record = StockyWallOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return StockyWallOutput(**result)


from .RCSleneder import ReinforcedConcreteWall


@router.post("/reinforced_concrete_wall_axial", response_model=ReinforcedWallOutput)
def design_reinforced_wall(data: ReinforcedWallInput, db: Session = Depends(get_db)):
    # Save input
    input_record = ReinforcedWallInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    wall = ReinforcedConcreteWall(
        thickness=data.thickness,
        length=data.length,
        height=data.height,
        f_ck=data.f_ck,
        f_yk=data.f_yk,
    )

    slenderness = wall.calculate_slenderness(braced=True)
    if slenderness > 15:
        raise ValueError(
            f"Slenderness ratio {slenderness:.2f} exceeds 15. Wall is not stocky."
        )

    A_s_min, A_s_horizontal = wall.design_axial_load(
        dead_load=data.dead_load, imposed_load=data.imposed_load
    )

    A_c = wall.thickness * 1000
    design_load = 1.4 * data.dead_load + 1.6 * data.imposed_load
    n_d = (0.35 * data.f_ck * A_c + 0.67 * A_s_min * data.f_yk) / 1000
    total_capacity = n_d * data.length / 1000
    passed = design_load <= total_capacity

    bar_dia = 10
    spacing = int(1000 / (A_s_min / (math.pi * (bar_dia / 2) ** 2)))
    spacing = max(100, min(300, spacing))

    result = {
        "slenderness": slenderness,
        "design_load": design_load,
        "axial_capacity_per_meter": n_d,
        "total_capacity": total_capacity,
        "axial_check_passed": passed,
        "vertical_reinforcement": A_s_min,
        "horizontal_reinforcement": A_s_horizontal,
        "bar_diameter": bar_dia,
        "bar_spacing": spacing,
    }

    # Save output
    output_record = ReinforcedWallOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return ReinforcedWallOutput(**result)


from .Unbraced import PlainConcreteWallUnbraced


@router.post("/plain_concrete_wall_unbraced", response_model=PlainWallUnbracedOutput)
def design_plain_wall_unbraced(
    data: PlainWallUnbracedInput, db: Session = Depends(get_db)
):
    # Save input
    input_record = PlainWallUnbracedInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    wall = PlainConcreteWallUnbraced(
        thickness=data.thickness, length=data.length, height=data.height, f_ck=data.f_ck
    )

    slenderness = wall.calculate_slenderness(braced=False)
    if slenderness > 30:
        raise ValueError(f"Slenderness ratio {slenderness:.2f} exceeds 30.")

    e_top = max(data.eccentricity_top / 1000, wall.thickness / 20, 0.02)
    e_bottom = max(data.eccentricity_bottom / 1000, wall.thickness / 20, 0.02)

    n_u_top = 0.3 * (wall.thickness - 2 * e_top) * wall.f_ck * 1000
    n_u_bottom = 0.3 * (wall.thickness - 2 * e_bottom) * wall.f_ck * 1000
    n_u = min(n_u_top, n_u_bottom)
    total_capacity = n_u * wall.length
    passed = data.axial_load <= total_capacity

    A_c = wall.thickness * 1000
    A_s = wall.min_reinforcement_ratio * A_c
    bar_dia = 10
    spacing = int(1000 / (A_s / (math.pi * (bar_dia / 2) ** 2)))
    spacing = max(100, min(300, spacing))

    result = {
        "slenderness": slenderness,
        "top_eccentricity": e_top * 1000,
        "bottom_eccentricity": e_bottom * 1000,
        "axial_capacity_per_meter": n_u,
        "total_capacity": total_capacity,
        "axial_check_passed": passed,
        "cracking_reinforcement": A_s,
        "bar_diameter": bar_dia,
        "bar_spacing": spacing,
    }

    # Save output
    output_record = PlainWallUnbracedOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return PlainWallUnbracedOutput(**result)


# routes.py


@router.post("/plain_concrete_wall_unbraced", response_model=PlainWallUnbracedOutput)
def design_plain_wall_unbraced(
    data: PlainWallUnbracedInput, db: Session = Depends(get_db)
):
    # Save input
    input_record = PlainWallUnbracedInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    # Perform design
    wall = PlainConcreteWallUnbraced(
        thickness=data.thickness, length=data.length, height=data.height, f_ck=data.f_ck
    )

    slenderness = wall.calculate_slenderness(braced=False)
    if slenderness > 30:
        raise ValueError(f"Slenderness ratio {slenderness:.2f} exceeds 30.")

    e_top = max(data.eccentricity_top / 1000, wall.thickness / 20, 0.02)
    e_bottom = max(data.eccentricity_bottom / 1000, wall.thickness / 20, 0.02)

    n_u_top = 0.3 * (wall.thickness - 2 * e_top) * wall.f_ck * 1000
    n_u_bottom = 0.3 * (wall.thickness - 2 * e_bottom) * wall.f_ck * 1000
    n_u = min(n_u_top, n_u_bottom)
    total_capacity = n_u * wall.length
    passed = data.axial_load <= total_capacity

    A_c = wall.thickness * 1000
    A_s = wall.min_reinforcement_ratio * A_c
    bar_dia = 10
    spacing = int(1000 / (A_s / (math.pi * (bar_dia / 2) ** 2)))
    spacing = max(100, min(300, spacing))

    result = {
        "slenderness": slenderness,
        "top_eccentricity": e_top * 1000,
        "bottom_eccentricity": e_bottom * 1000,
        "axial_capacity_per_meter": n_u,
        "total_capacity": total_capacity,
        "axial_check_passed": passed,
        "cracking_reinforcement": A_s,
        "bar_diameter": bar_dia,
        "bar_spacing": spacing,
    }

    # Save output
    output_record = PlainWallUnbracedOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return PlainWallUnbracedOutput(**result)


from .WallCombinedLoads import ReinforcedConcreteWallCombined


@router.post("/rc_wall_combined", response_model=RCWallCombinedOutput)
def design_rc_wall_combined(data: RCWallCombinedInput, db: Session = Depends(get_db)):
    # Save input
    input_record = RCWallCombinedInputRecord(**data.dict())
    db.add(input_record)
    db.commit()
    db.refresh(input_record)

    wall = ReinforcedConcreteWallCombined(
        thickness=data.thickness,
        length=data.length,
        height=data.height,
        f_ck=data.f_ck,
        f_yk=data.f_yk,
    )

    # Perform design
    A_s, A_s_trans = wall.design_combined_loads(
        axial_load=data.axial_load,
        inplane_moment=data.inplane_moment,
        transverse_moment=data.transverse_moment,
        end_zone_length=data.end_zone_length,
    )

    bar_dia = 10
    spacing = floor(1000 / (A_s / (pi * (bar_dia / 2) ** 2)))
    spacing = max(100, min(300, spacing))

    result = {
        "axial_reinforcement": round(A_s, 2),
        "transverse_reinforcement": round(A_s_trans, 2),
        "bar_diameter": bar_dia,
        "bar_spacing": spacing,
    }

    # Save output
    output_record = RCWallCombinedOutputRecord(input_id=input_record.id, **result)
    db.add(output_record)
    db.commit()
    db.refresh(output_record)

    return RCWallCombinedOutput(**result)
