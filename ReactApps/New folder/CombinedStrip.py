# strip_footing_calculator.py
import math
from .datasets import get_bar_spacing
from .FoundationClasses import ContinuousStripInput


def calculate_continuous_strip_footing(data: ContinuousStripInput):
    Gk = data.dead_loads
    Qk = data.imposed_loads
    pos = data.positions
    q_allow = data.safe_bearing_pressure
    f_ck = data.f_ck
    f_yk = data.f_yk
    cover = data.cover
    col_size = data.column_size / 1000  # mm → m
    bar_dia = data.bar_diameter

    gamma_c = 1.5
    gamma_s = 1.15
    n = len(Gk)

    loads = [1.4 * g + 1.6 * q for g, q in zip(Gk, Qk)]
    total_load = sum(loads)
    length = max(pos) + 1.0
    width = math.ceil(total_load / (q_allow * length) * 100) / 100
    pressure = total_load / (length * width)

    # Effective depth
    h = max(0.3, width / 4)
    d = h - cover / 1000 - 0.016

    # Moment and shear
    max_M = 0
    max_V = 0
    for i in range(n):
        M = 0
        for j in range(n):
            if i != j:
                M += loads[j] * abs(pos[i] - pos[j])
        M = M / 2 - pressure * width * (pos[i] ** 2) / 2
        max_M = max(max_M, abs(M))

        V = sum(loads[:i]) - pressure * width * (pos[i] - d)
        max_V = max(max_V, abs(V))

    # Longitudinal steel
    K = max_M * 1e6 / (width * 1000 * d**2 * f_ck)
    z = d * (0.5 + math.sqrt(0.25 - K / 0.9))
    z = min(z, 0.95 * d)
    As = max_M * 1e6 / ((f_yk / gamma_s) * z)
    As_min = 0.0013 * width * 1000 * h * 1000
    As_provided = max(As, As_min)
    long_spacing, long_area = get_bar_spacing(As_provided, bar_dia)

    # Transverse steel (like pad)
    lever_arm = (width - col_size) / 2
    M_trans = pressure * lever_arm**2 / 2
    K_t = M_trans * 1e6 / (1000 * d**2 * f_ck)
    z_t = d * (0.5 + math.sqrt(0.25 - K_t / 0.9))
    z_t = min(z_t, 0.95 * d)
    As_trans = M_trans * 1e6 / ((f_yk / gamma_s) * z_t)
    As_trans_min = 0.0013 * 1000 * h * 1000
    As_trans_provided = max(As_trans, As_trans_min)
    trans_spacing, trans_area_used = get_bar_spacing(As_trans_provided, bar_dia)

    # Spacing

    spacing_long = math.floor(
        width * 1000 / (As_provided / (math.pi * (bar_dia / 2) ** 2))
    )
    spacing_trans = math.floor(
        1000 / (As_trans_provided / (math.pi * (bar_dia / 2) ** 2))
    )
    spacing_long = min(300, max(100, spacing_long))
    spacing_trans = min(300, max(100, spacing_trans))

    # Shear
    v = max_V * 1e3 / (width * 1000 * d)
    v_c = (
        0.79
        * (100 * As_provided / (width * 1000 * d)) ** 0.333
        * (f_ck / 25) ** 0.333
        / gamma_c
    )
    shear_status = "OK" if v <= v_c else "FAIL"

    # Punching shear (first column)
    perimeter = 4 * (col_size + 3 * d) * 1000
    punching_shear = loads[0] * 1e3 / perimeter
    punching_status = "OK" if punching_shear <= v_c else "FAIL"

    results = {
        "Total_load": total_load,
        "Length": length,
        "Width": width,
        "Pressure": pressure,
        "Assumed_thickness": h,
        "Effective_depth": d,
        "Max_moment": max_M,
        "Max_shear": max_V,
        "Long_provided": As_provided,
        "Long_bar_dia": bar_dia,
        "Long_spacing": long_spacing,
        "Long_area": long_area,
        "trans_provided": As_trans_provided,
        "trans_bar_diameter": bar_dia,
        "trans_spacing": trans_spacing,
        "trans_area": trans_area_used,
    }
    return results
