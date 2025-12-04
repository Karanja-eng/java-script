# simply_supported_beam.py
"""
Design simply supported reinforced concrete beams per BS 8110.
References: Clauses 3.4.4, 3.9.1; Tables 3.6, 3.9, 3.11, 3.12, 3.16, 3.18; Examples 3.4, 3.6.
"""

from .utils import get_nominal_cover, get_shear_stress, get_modification_factor
from .material_props import GAMMA_M_STEEL

def design_simply_supported_beam(span, dead_load, imposed_load, fcu, fy, exposure_class):
    """
    Design a simply supported beam.

    Parameters:
    - span (float): Effective span (m)
    - dead_load (float): Characteristic dead load (kN/m)
    - imposed_load (float): Characteristic imposed load (kN/m)
    - fcu (float): Concrete strength (N/mm²)
    - fy (float): Steel yield strength (N/mm²)
    - exposure_class (str): Exposure class (e.g., XC2)

    Returns:
    - dict: Design results
    """
    # Step 1: Ultimate load (clause 3.4.4)
    ultimate_load = 1.4 * dead_load + 1.6 * imposed_load

    # Step 2: Sizing (Table 3.12, span-to-depth ratio = 20)
    span_to_depth_ratio = 20
    effective_depth = span * 1000 / span_to_depth_ratio
    width = effective_depth / 2
    nominal_cover = get_nominal_cover(exposure_class, fire_resistance=0.5)

    # Step 3: Moment calculation (M = wL^2/8)
    design_moment = (ultimate_load * span**2) / 8 * 1000  # kNm

    # Step 4: Reinforcement (Equations 3.7–3.10, Page 9)
    K = design_moment * 10**6 / (fcu * width * effective_depth**2)
    K_max = 0.156
    if K > K_max:
        z = effective_depth * (0.5 + (0.25 - K_max / 0.9)**0.5)
        As_comp = (design_moment * 10**6 - K_max * fcu * width * effective_depth**2) / (0.87 * fy * (effective_depth - 50))
        As_tens = K_max * fcu * width * effective_depth**2 / (0.87 * fy * z) + As_comp
    else:
        z = effective_depth * (0.5 + (0.25 - K / 0.9)**0.5)
        As_tens = design_moment * 10**6 / (0.87 * fy * z)
        As_comp = 0

    # Step 5: Shear (clause 3.9.1.3, Table 3.11)
    shear_force = ultimate_load * span / 2 * 1000  # kN
    shear_stress = shear_force * 1000 / (width * effective_depth)
    vc = get_shear_stress(fcu, As_tens, width, effective_depth)
    Asv_sv = (shear_stress - vc) * width / (0.87 * fy) if shear_stress > vc + 0.4 else 0

    # Step 6: Deflection (clause 3.9.1.4, Table 3.16)
    service_stress = (5/8) * fy
    modification_factor = get_modification_factor(service_stress, design_moment / (width * effective_depth**2))
    allowable_span_depth = span_to_depth_ratio * modification_factor
    actual_span_depth = span * 1000 / effective_depth
    deflection_passed = actual_span_depth <= allowable_span_depth

    # Step 7: Anchorage (clause 3.9.1.5, Table 3.18)
    bar_dia = 16
    num_bars = As_tens / (3.14159 * (bar_dia/2)**2)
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
        "Asv_sv_mm2_mm": Asv_sv,
        "As_tens_mm2": As_tens,
        "As_comp_mm2": As_comp,
        "deflection_passed": deflection_passed,
        "anchorage_length_mm": anchorage_length
    }

    # Print for console
    print(f"Simply Supported Beam Design:")
    print(f"Ultimate load: {ultimate_load:.2f} kN/m")
    print(f"Beam sizing: Effective depth = {effective_depth:.0f} mm, Width = {width:.0f} mm")
    print(f"Nominal cover: {nominal_cover} mm")
    print(f"Design moment: {design_moment:.2f} kNm")
    print(f"Shear force: {shear_force:.2f} kN")
    print(f"Shear stress: {shear_stress:.2f} N/mm², Concrete shear resistance: {vc:.2f} N/mm²")
    print(f"Shear links: Asv/sv = {Asv_sv:.3f} mm²/mm" if Asv_sv > 0 else "Minimum shear links required.")
    print(f"Tension reinforcement: As = {As_tens:.0f} mm²")
    print(f"Compression reinforcement: As' = {As_comp:.0f} mm²")
    print(f"Deflection check: {'Passed' if deflection_passed else 'Failed'}")
    print(f"Anchorage length: {anchorage_length:.0f} mm")

    return results
