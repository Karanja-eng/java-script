# continuous_beam.py
"""
Design continuous reinforced concrete beams per BS 8110 using moment distribution.
References: Clauses 3.4.4, 3.9.1; Tables 3.5, 3.6, 3.9, 3.11, 3.12, 3.16, 3.18; Examples 3.8–3.10.
"""

from .utils import get_nominal_cover, get_shear_stress, get_modification_factor
GAMMA_M_Steel = 1.15  # Steel partial safety factor
GAMMA_M_Concrete = 1.5  # Concrete partial safety factor

def design_continuous_beam(spans, dead_loads, imposed_loads, fcu, fy, exposure_class):
    """
    Design a continuous beam.

    Parameters:
    - spans (list): Span lengths (m)
    - dead_loads (list): Characteristic dead loads (kN/m)
    - imposed_loads (list): Characteristic imposed loads (kN/m)
    - fcu (float): Concrete strength (N/mm²)
    - fy (float): Steel yield strength (N/mm²)
    - exposure_class (str): Exposure class (e.g., XC2)

    Returns:
    - dict: Design results for each span
    """
    num_spans = len(spans)
    ultimate_loads = [1.4 * dead + 1.6 * imposed for dead, imposed in zip(dead_loads, imposed_loads)]

    # Step 1: Sizing (Table 3.12, span-to-depth ratio = 16)
    span_to_depth_ratio = 16
    effective_depth = max(spans) * 1000 / span_to_depth_ratio
    width = effective_depth / 2
    nominal_cover = get_nominal_cover(exposure_class, fire_resistance=0.5)

    # Step 2: Moment distribution (Examples 3.8–3.10, Table 3.5)
    stiffness = [4 / span for span in spans]  # Assume constant EI
    distribution_factors = []
    for i in range(num_spans + 1):
        if i == 0 or i == num_spans:
            df = [0, 1] if i == 0 else [1, 0]
        else:
            total_stiffness = stiffness[i-1] + stiffness[i]
            df = [stiffness[i-1] / total_stiffness, stiffness[i] / total_stiffness]
        distribution_factors.append(df)

    fem = [[-loads[i] * spans[i]**2 / 12, loads[i] * spans[i]**2 / 12] for i in range(num_spans)]
    end_moments = [0] * (num_spans + 1)
    max_change = 1.0
    iteration = 0
    while max_change > 0.001 and iteration < 50:
        max_change = 0
        for i in range(num_spans + 1):
            if i == 0:
                balance = -fem[0][0] - end_moments[0]
                correction = balance
                end_moments[0] += correction
                end_moments[1] += correction * 0.5
            elif i == num_spans:
                balance = -fem[num_spans-1][1] - end_moments[num_spans]
                correction = balance
                end_moments[num_spans] += correction
                end_moments[num_spans-1] += correction * 0.5
            else:
                balance = -(end_moments[i] + fem[i-1][1] + fem[i][0])
                correction = balance * distribution_factors[i][0]
                end_moments[i] += correction
                end_moments[i-1] += correction * distribution_factors[i][1] * 0.5
                end_moments[i+1] += correction * distribution_factors[i][0] * 0.5
            max_change = max(max_change, abs(correction))
        iteration += 1

    reactions = []
    max_moments = []
    for i in range(num_spans):
        w, l = ultimate_loads[i], spans[i]
        reaction_left = w * l / 2 + (end_moments[i] - end_moments[i+1]) / l
        reactions.append(reaction_left)
        max_moment = w * l**2 / 8 - (end_moments[i] + end_moments[i+1]) / 2
        max_moments.append(max_moment)
    reactions.append(ultimate_loads[-1] * spans[-1] / 2 + (end_moments[num_spans] - end_moments[num_spans-1]) / spans[-1])

    # Step 3: Reinforcement for critical sections
    reinforcement = []
    for moment in max_moments:
        K = moment * 10**6 / (fcu * width * effective_depth**2)
        K_max = 0.156
        if K > K_max:
            z = effective_depth * (0.5 + (0.25 - K_max / 0.9)**0.5)
            As_comp = (moment * 10**6 - K_max * fcu * width * effective_depth**2) / (0.87 * fy * (effective_depth - 50))
            As_tens = K_max * fcu * width * effective_depth**2 / (0.87 * fy * z) + As_comp
        else:
            z = effective_depth * (0.5 + (0.25 - K / 0.9)**0.5)
            As_tens = moment * 10**6 / (0.87 * fy * z)
            As_comp = 0
        reinforcement.append((As_tens, As_comp))

    # Step 4: Shear at critical support
    max_shear = max(reactions)
    shear_stress = max_shear * 1000 / (width * effective_depth)
    vc = get_shear_stress(fcu, reinforcement[0][0], width, effective_depth)
    Asv_sv = (shear_stress - vc) * width / (0.87 * fy) if shear_stress > vc + 0.4 else 0

    # Step 5: Deflection
    service_stress = (5/8) * fy
    modification_factor = get_modification_factor(service_stress, max(max_moments) / (width * effective_depth**2))
    allowable_span_depth = span_to_depth_ratio * modification_factor
    actual_span_depth = max(spans) * 1000 / effective_depth
    deflection_passed = actual_span_depth <= allowable_span_depth

    # Step 6: Anchorage
    bar_dia = 16
    num_bars = max([As_tens for As_tens, _ in reinforcement]) / (3.14159 * (bar_dia/2)**2)
    anchorage_length = 40 * bar_dia

    # Results
    results = {
        "ultimate_loads_kN_m": ultimate_loads,
        "effective_depth_mm": effective_depth,
        "width_mm": width,
        "nominal_cover_mm": nominal_cover,
        "end_moments_kNm": end_moments,
        "reactions_kN": reactions,
        "max_moments_kNm": max_moments,
        "shear_force_kN": max_shear,
        "shear_stress_N_mm2": shear_stress,
        "vc_N_mm2": vc,
        "Asv_sv_mm2_mm": Asv_sv,
        "reinforcement": reinforcement,
        "deflection_passed": deflection_passed,
        "anchorage_length_mm": anchorage_length
    }

    # Print
    print(f"Continuous Beam Design:")
    print(f"Ultimate loads: {ultimate_loads}")
    print(f"Beam sizing: Effective depth = {effective_depth:.0f} mm, Width = {width:.0f} mm")
    print(f"Nominal cover: {nominal_cover} mm")
    print(f"End moments: {end_moments} kNm")
    print(f"Support reactions: {reactions} kN")
    print(f"Max sagging moments: {max_moments} kNm")
    print(f"Max shear: {max_shear:.2f} kN")
    print(f"Shear stress: {shear_stress:.2f} N/mm², Concrete shear resistance: {vc:.2f} N/mm²")
    print(f"Shear links: Asv/sv = {Asv_sv:.3f} mm²/mm" if Asv_sv > 0 else "Minimum shear links required.")
    for i, (As_tens, As_comp) in enumerate(reinforcement):
        print(f"Span {i+1}: Tension As = {As_tens:.0f} mm², Compression As' = {As_comp:.0f} mm²")
    print(f"Deflection check: {'Passed' if deflection_passed else 'Failed'}")
    print(f"Anchorage length: {anchorage_length:.0f} mm")

    return results