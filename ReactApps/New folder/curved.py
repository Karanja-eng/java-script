# curved_beam.py
"""
Design curved reinforced concrete beams per BS 8110, including torsion.
References: Clauses 3.4.4, 3.9.1, Part 2 clause 2.4; Tables 3.6, 3.9, 3.11, 3.12, 3.16, 3.18.
"""

from .utils import get_nominal_cover, get_shear_stress, get_modification_factor

GAMMA_M_STEEL = 1.15  # Steel partial safety factor
GAMMA_M_CONCRETE = 1.5  # Concrete partial safety factor

import math
from .datasets import get_number_of_bars


def design_curved_beam(
    tens,
    comp,
    radius,
    arc_length,
    dead_load,
    imposed_load,
    fcu,
    fy,
    exposure_class,
    support_type="fixed",
):
    """
    Design a curved beam (circular arc in plan).

    Parameters:
    - radius (float): Radius of curvature (m)
    - arc_length (float): Arc length (m)
    - dead_load (float): Characteristic dead load (kN/m)
    - imposed_load (float): Characteristic imposed load (kN/m)
    - fcu (float): Concrete strength (N/mm²)
    - fy (float): Steel yield strength (N/mm²)
    - exposure_class (str): Exposure class (e.g., XC2)
    - support_type (str): 'fixed' or 'pinned'

    Returns:
    - dict: Design results
    """
    # Step 1: Ultimate load (clause 3.4.4)
    ultimate_load = 1.4 * dead_load + 1.6 * imposed_load

    # Step 2: Sizing (Table 3.12, approximate span-to-depth ratio = 7 for cantilever-like behavior)
    span_to_depth_ratio = 7  # Conservative, adjusted for curvature
    effective_depth = arc_length * 1000 / span_to_depth_ratio
    width = effective_depth / 2
    nominal_cover = get_nominal_cover(exposure_class, fire_resistance=0.5)

    # Step 3: Moment calculation
    # Approximate as equivalent straight beam with span = arc_length
    if support_type == "fixed":
        design_moment = (
            (ultimate_load * arc_length**2) / 2 * 1000
        )  # kNm, similar to cantilever
    else:  # pinned, approximate as simply supported
        design_moment = (ultimate_load * arc_length**2) / 8 * 1000  # kNm

    # Step 4: Shear calculation
    shear_force = ultimate_load * arc_length * 1000  # kN
    shear_stress = shear_force * 1000 / (width * effective_depth)
    vc = get_shear_stress(fcu, 0, width, effective_depth)  # Conservative
    Asv_sv = (shear_stress - vc) * width / (0.87 * fy) if shear_stress > vc + 0.4 else 0

    # Step 5: Torsion calculation (Part 2, clause 2.4)
    # Torsional moment due to curvature: T = w * R * L / 2 (simplified)
    torsional_moment = ultimate_load * radius * arc_length / 2 * 1000  # kNm
    # Torsional shear stress (clause 2.4.3)
    h_min = min(width, effective_depth)
    h_max = max(width, effective_depth)
    v_t = (
        torsional_moment * 10**6 / (2 * width * effective_depth * (h_min / 2))
    )  # N/mm²
    v_tu = 0.8 * (fcu / 25) ** 0.5  # Table 2.3, Part 2
    if v_t > v_tu:
        raise ValueError(
            "Torsional shear stress exceeds concrete capacity. Redesign section."
        )
    # Torsion reinforcement (clause 2.4.7)
    Asv_torsion = (torsional_moment * 10**6) / (0.87 * fy * 0.8 * effective_depth)
    sv_torsion = 0.8 * effective_depth / (0.87 * fy) if v_t > 0.4 else 0
    Asv_sv = max(Asv_sv, sv_torsion)  # Combine shear and torsion links

    # Step 6: Reinforcement for combined bending and torsion
    K = design_moment * 10**6 / (fcu * width * effective_depth**2)
    K_max = 0.156
    if K > K_max:
        z = effective_depth * (0.5 + (0.25 - K_max / 0.9) ** 0.5)
        As_comp = (
            design_moment * 10**6 - K_max * fcu * width * effective_depth**2
        ) / (0.87 * fy * (effective_depth - 50))
        As_tens = K_max * fcu * width * effective_depth**2 / (0.87 * fy * z) + As_comp
    else:
        z = effective_depth * (0.5 + (0.25 - K / 0.9) ** 0.5)
        As_tens = design_moment * 10**6 / (0.87 * fy * z)
        As_comp = 0
    As_tens += Asv_torsion  # Add longitudinal torsion reinforcement

    # Calculate number of bars
    num_tens_bars, diameter_tens_bars = get_number_of_bars(tens, As_tens)
    num_comp_bars, diameter_comp_bars = get_number_of_bars(comp, As_comp)

    # Step 7: Deflection (clause 3.9.1.4, Table 3.16)
    service_stress = (5 / 8) * fy
    modification_factor = get_modification_factor(
        service_stress, design_moment / (width * effective_depth**2)
    )
    allowable_span_depth = span_to_depth_ratio * modification_factor
    actual_span_depth = arc_length * 1000 / effective_depth
    deflection_passed = actual_span_depth <= allowable_span_depth

    # Step 8: Anchorage (clause 3.9.1.5, Table 3.18)
    bar_dia = 16
    num_bars = As_tens / (3.14159 * (bar_dia / 2) ** 2)
    anchorage_length = 40 * bar_dia

    # Results
    results = {
        "ultimate_load_kN_m": ultimate_load,
        "effective_depth_mm": effective_depth,
        "width_mm": width,
        "nominal_cover_mm": nominal_cover,
        "design_moment_kNm": design_moment,
        "shear_force_kN": shear_force,
        "shear_stress_N_mm2": shear_stress,
        "vc_N_mm2": vc,
        "torsional_moment_kNm": torsional_moment,
        "torsional_shear_stress_N_mm2": v_t,
        "Asv_sv_mm2_mm": Asv_sv,
        "As_tens_mm2": As_tens,
        "Diameter_tens_bars_mm": diameter_tens_bars,
        "num_tens_bars": num_tens_bars,
        "As_comp_mm2": As_comp,
        "Diameter_comp_bars_mm": diameter_comp_bars,
        "num_comp_bars": num_comp_bars,
        "deflection_passed": deflection_passed,
        "anchorage_length_mm": anchorage_length,
    }

    return results
