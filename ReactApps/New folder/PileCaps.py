# pile_cap.py
import math
from .datasets import get_bar_spacing


def design_pile_cap(
    axial_load, num_piles, pile_diameter, pile_capacity, f_ck, f_yk, cover, bar_dia
):

    gamma_c = 1.5
    gamma_s = 1.15

    # Step 1: Pile cap dimensions
    pile_spacing = 3 * pile_diameter  # Typical spacing
    cap_side = (
        math.ceil((math.sqrt(num_piles) * pile_spacing + pile_diameter) * 100) / 100
    )
    print(f"Pile cap side length: {cap_side:.2f} m")
    total_pile_capacity = num_piles * pile_capacity

    pile_capacity_check = (
        "Pile capacity check passed."
        if total_pile_capacity >= axial_load
        else "Warning: Pile capacity insufficient!"
    )

    # Step 2: Assume cap thickness
    assumed_thickness = max(0.6, cap_side / 3)  # Minimum 600 mm
    d = assumed_thickness - cover / 1000 - 0.016
    print(f"Assumed cap thickness: {assumed_thickness:.2f} m")
    print(f"Effective depth (d): {d:.3f} m")

    # Step 3: Strut-tie method for reinforcement
    # Assume truss with node at column center and piles
    column_size = float(input("Enter column size (mm): ")) / 1000
    lever_arm = d * 0.9  # Simplified for strut-tie
    force_per_pile = axial_load / num_piles
    tensile_force = (
        force_per_pile * cap_side / (2 * lever_arm)
    )  # Simplified truss model
    As = tensile_force * 10**3 / (f_yk / gamma_s)
    As_min = 0.0013 * cap_side * 1000 * assumed_thickness * 1000
    As_provided = max(As, As_min)
    spacing, area = get_bar_spacing(bar_dia, As_provided)
    print(f"Required reinforcement: {As:.2f} mm²")
    print(f"Minimum reinforcement: {As_min:.2f} mm²")
    print(f"Provided reinforcement: {As_provided:.2f} mm²")

    # Step 4: Shear check
    shear_per_pile = force_per_pile
    critical_distance = pile_diameter / 2  # Inside pile
    v = shear_per_pile * 10**3 / (cap_side * 1000 * d)
    v_c = (
        0.79
        * (100 * As_provided / (cap_side * 1000 * d)) ** 0.333
        * (f_ck / 25) ** 0.333
        / gamma_c
    )
    print(f"Shear stress: {v:.2f} N/mm²")
    print(f"Concrete shear capacity: {v_c:.2f} N/mm²")
    Shear_check = (
        "Warning: Shear reinforcement required!" if v > v_c else "Shear check passed."
    )

    # Step 5: Punching shear
    perimeter = 4 * (column_size + 3 * d) * 1000
    punching_shear = axial_load * 10**3 / perimeter
    print(f"Punching shear stress: {punching_shear:.2f} N/mm")
    print(f"Punching shear capacity: {v_c:.2f} N/mm")
    punching_shear_check = (
        "Warning: Punching shear reinforcement required!"
        if punching_shear > v_c
        else "Punching shear check passed."
    )

    # Step 6: Reinforcement arrangement
    if pile_spacing <= 3 * pile_diameter:

        spacing = math.floor(
            cap_side * 1000 / (As_provided / (math.pi * (bar_dia / 2) ** 2))
        )
        spacing = max(100, min(300, spacing))
        print(f"Provide {bar_dia} mm bars at {spacing} mm centers in both directions.")
    else:
        print("Note: Concentrate reinforcement near piles per code.")

    results = {
        "cap_side": cap_side,
        "bar_diameter": bar_dia,
        "bar_spacing": spacing,
        "area_used": area,
        "Shear_check": Shear_check,
        "punching_shear_check": punching_shear_check,
        "pile_capacity_check": pile_capacity_check,
        "pile_spacing": pile_spacing,
    }
    return results
