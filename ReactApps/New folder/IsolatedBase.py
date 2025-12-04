# isolated_pad_base_axial.py
import math
from .datasets import get_bar_spacing


def design_isolated_pad_axial(
    Gk, Qk, safe_bearing_pressure, f_ck, f_yk, cover, bar_dia
):

    gamma_c = 1.5  # Partial safety factor for concrete
    gamma_s = 1.15  # Partial safety factor for steel

    # Step 1: Calculate design load
    design_load = 1.4 * Gk + 1.6 * Qk  # Ultimate load (kN)
    print(f"Design load: {design_load:.2f} kN")

    # Step 2: Determine base area
    base_area = design_load / safe_bearing_pressure
    base_side = (
        math.ceil(math.sqrt(base_area) * 100) / 100
    )  # Round up to nearest 100 mm
    print(f"Required base area: {base_area:.2f} m²")
    print(f"Base side length: {base_side:.2f} m (square base)")

    # Step 3: Assume base thickness and check
    column_size = float(input("Enter column size (mm): ")) / 1000  # Convert to meters
    assumed_thickness = max(0.3, base_side / 5)  # Initial guess, minimum 300 mm
    d = assumed_thickness - cover / 1000 - 0.016  # Effective depth (assume 16 mm bars)
    print(f"Assumed base thickness: {assumed_thickness:.2f} m")
    print(f"Effective depth (d): {d:.3f} m")

    # Step 4: Bending moment at column face
    pressure = design_load / (base_side**2)  # Uniform pressure (kN/m²)
    lever_arm = (base_side - column_size) / 2
    moment = pressure * base_side * lever_arm**2 / 2  # Moment per meter width (kNm/m)
    print(f"Design moment at column face: {moment:.2f} kNm/m")

    # Step 5: Reinforcement design
    K = moment * 10**6 / (1000 * d**2 * f_ck)  # Convert moment to Nmm, width to mm
    z = d * (0.5 + math.sqrt(0.25 - K / 0.9))  # Lever arm
    if z > 0.95 * d:
        z = 0.95 * d
    As = moment * 10**6 / (f_yk / gamma_s * z)  # Required steel area (mm²/m)
    As_min = 0.0013 * 1000 * assumed_thickness * 1000  # Minimum steel (0.13% per code)
    As_provided = max(As, As_min)
    spacing, area_provided = get_bar_spacing(As_provided, bar_dia)
    print(f"Required reinforcement: {As:.2f} mm²/m")
    print(f"Minimum reinforcement: {As_min:.2f} mm²/m")
    print(f"Provided reinforcement: {As_provided:.2f} mm²/m")

    # Step 6: Shear checks
    # Vertical shear at d from column face
    shear_force = pressure * base_side * (lever_arm - d)
    v = shear_force * 10**3 / (1000 * d)  # Shear stress (N/mm²)
    v_c = (
        0.79
        * (100 * As_provided / (1000 * d)) ** 0.333
        * (f_ck / 25) ** 0.333
        / gamma_c
    )
    print(f"Vertical shear stress: {v:.2f} N/mm²")
    print(f"Concrete shear capacity: {v_c:.2f} N/mm²")
    if v > v_c:
        print("Warning: Shear reinforcement required!")
    else:
        print("Vertical shear check passed.")

    # Punching shear at 1.5d from column face
    perimeter = 4 * (column_size + 3 * d) * 1000  # Perimeter in mm
    punching_shear = design_load * 10**3 / perimeter  # N/mm
    v_c_punch = v_c  # Simplified, assume same as vertical shear capacity
    print(f"Punching shear stress: {punching_shear:.2f} N/mm")
    print(f"Punching shear capacity: {v_c_punch:.2f} N/mm")
    punching_shear_check = (
        "Punching shear reinforcement required! "
        if punching_shear > v_c
        else "Punching shear check passed."
    )

    # Prepare results dictionary
    results = {
        "bar_diameter": bar_dia,
        "bar_sacing": spacing,
        "area_used": area_provided,
        "area_provided": As_provided,
        "Length_base": round(base_side, 2),
        "Design_Load": design_load,
        "punching_shear_check": punching_shear_check,
    }
    return results
