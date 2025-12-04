# isolated_pad_base_eccentric.py
import math
from .datasets import get_bar_spacing


def design_isolated_pad_eccentric(
    f_ck, f_yk, cover, Gk, Qk, M, bar_dia, safe_bearing_pressure, column_size
):

    gamma_c = 1.5
    gamma_s = 1.15

    design_load = 1.4 * Gk + 1.6 * Qk
    design_moment = 1.4 * M

    base_area = design_load / safe_bearing_pressure
    base_side = math.ceil(math.sqrt(base_area) * 100) / 100

    eccentricity = design_moment / design_load
    section_modulus = (base_side**3) / 6
    max_pressure = design_load / (base_side**2) + design_moment / section_modulus
    min_pressure = design_load / (base_side**2) - design_moment / section_modulus
    if max_pressure > safe_bearing_pressure:
        base_side = (
            math.ceil(
                math.sqrt(
                    design_load
                    / (safe_bearing_pressure - design_moment / section_modulus)
                )
                * 100
            )
            / 100
        )
        section_modulus = (base_side**3) / 6
        max_pressure = design_load / (base_side**2) + design_moment / section_modulus
        min_pressure = design_load / (base_side**2) - design_moment / section_modulus

    column_size = column_size / 1000
    assumed_thickness = max(0.3, base_side / 5)
    d = assumed_thickness - cover / 1000 - 0.016

    lever_arm = (base_side - column_size) / 2
    moment = max_pressure * base_side * lever_arm**2 / 2

    K = moment * 10**6 / (1000 * d**2 * f_ck)
    z = d * (0.5 + math.sqrt(0.25 - K / 0.9))
    if z > 0.95 * d:
        z = 0.95 * d
    As = moment * 10**6 / (f_yk / gamma_s * z)
    As_min = 0.0013 * 1000 * assumed_thickness * 1000
    As_provided = max(As, As_min)
    spacing, area_used = get_bar_spacing(As_provided, bar_dia)

    shear_force = max_pressure * base_side * (lever_arm - d)
    v = shear_force * 10**3 / (1000 * d)
    v_c = (
        0.79
        * (100 * As_provided / (1000 * d)) ** 0.333
        * (f_ck / 25) ** 0.333
        / gamma_c
    )
    vertical_shear_check = (
        "Shear reinforcement required!" if v > v_c else "Vertical shear check passed."
    )

    perimeter = 4 * (column_size + 3 * d) * 1000
    punching_shear = design_load * 10**3 / perimeter
    punching_shear_check = (
        "Punching shear reinforcement required!"
        if punching_shear > v_c
        else "Punching shear check passed."
    )

    spacing, area_used = get_bar_spacing(As_provided, bar_dia)

    results = {
        "Bar_diameter": bar_dia,
        "bar_spacing": spacing,
        "area_used": area_used,
        "area_provided": As_provided,
        "base_width": base_side,
        "eccentricity": eccentricity,
        "punching_shear_check": punching_shear_check,
        "vertical_shear_check": vertical_shear_check,
    }
    return results
