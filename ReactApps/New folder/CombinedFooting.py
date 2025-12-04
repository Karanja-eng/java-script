# combined_footing_calculator.py
from .FoundationClasses import CombinedFootingInput
import math
from .datasets import get_bar_spacing

def calculate_combined_footing(data: CombinedFootingInput):
    # Extract inputs
    G_list = data.dead_loads
    Q_list = data.imposed_loads
    positions = data.positions
    sbp = data.safe_bearing_pressure
    column_size_mm = data.column_size

    num_columns = len(G_list)
    assert len(G_list) == len(Q_list) == len(positions), "Input lists must have same length"

    # Constants
    f_ck = data.f_ck
    f_yk = data.f_yk
    cover = data.cover
    bar_dia = data.bar_dia # Assuming a standard bar diameter of 20 mm
    gamma_c = 1.5
    gamma_s = 1.15

    # Design loads
    column_loads = [1.4 * G + 1.6 * Q for G, Q in zip(G_list, Q_list)]

    total_load = sum(column_loads)
    cg_load = sum(load * pos for load, pos in zip(column_loads, positions)) / total_load
    length = max(positions) + 1.0  # Add overhang
    width = math.ceil(total_load / (sbp * length) * 100) / 100

    moment = sum(load * (pos - length / 2) for load, pos in zip(column_loads, positions))
    section_modulus = (width * length**2) / 6
    max_pressure = total_load / (length * width) + moment / section_modulus
    min_pressure = total_load / (length * width) - moment / section_modulus

    # Thickness
    assumed_thickness = max(0.3, width / 4)
    d = assumed_thickness - cover / 1000 - 0.016

    # Longitudinal moment and shear
    max_moment = 0
    max_shear = 0
    for i in range(num_columns):
        moment = 0
        for j in range(num_columns):
            dist = abs(positions[i] - positions[j])
            if j != i:
                moment += column_loads[j] * dist
        moment = moment / 2 - max_pressure * width * (positions[i] ** 2) / 2
        max_moment = max(max_moment, abs(moment))

        shear = sum(column_loads[:i]) - max_pressure * width * (positions[i] - d)
        max_shear = max(max_shear, abs(shear))

    # Longitudinal reinforcement
    K = max_moment * 10**6 / (width * 1000 * d**2 * f_ck)
    z = d * (0.5 + math.sqrt(0.25 - K / 0.9)) if K < 0.225 else 0.95 * d
    As = max_moment * 10**6 / (f_yk / gamma_s * z)
    As_min = 0.0013 * width * 1000 * assumed_thickness * 1000
    As_provided = max(As, As_min)
    long_spacing, long_area = get_bar_spacing(As_provided, bar_dia)

    # Transverse reinforcement
    column_size = column_size_mm / 1000
    lever_arm = (width - column_size) / 2
    moment_trans = max_pressure * lever_arm ** 2 / 2
    K_trans = moment_trans * 10**6 / (1000 * d**2 * f_ck)
    z_trans = d * (0.5 + math.sqrt(0.25 - K_trans / 0.9)) if K_trans < 0.225 else 0.95 * d
    As_trans = moment_trans * 10**6 / (f_yk / gamma_s * z_trans)
    As_trans_min = 0.0013 * 1000 * assumed_thickness * 1000
    As_trans_provided = max(As_trans, As_trans_min)
    trans_spacing,trans_area_used = get_bar_spacing(As_trans_provided,bar_dia)

    # Shear checks
    v = max_shear * 10**3 / (width * 1000 * d)
    v_c = 0.79 * (100 * As_provided / (width * 1000 * d))**0.333 * (f_ck / 25)**0.333 / gamma_c
    long_shear_status = "OK" if v <= v_c else "Reinforcement required"

    perimeter = 4 * (column_size + 3 * d) * 1000
    punching_shear = column_loads[0] * 10**3 / perimeter
    punch_shear_status = "OK" if punching_shear <= v_c else "Reinforcement required"

    # Arrangement
    
    spacing_long = max(100, min(300, math.floor(width * 1000 / (As_provided / (math.pi * (bar_dia / 2)**2)))))
    spacing_trans = max(100, min(300, math.floor(1000 / (As_trans_provided / (math.pi * (bar_dia / 2)**2)))))

    results =  {
            'long_provided' :As_provided,
            'long_bar_dia': bar_dia,
            'long_spacing' : long_spacing,
            'long_area' : long_area,
            'trans_provided':As_trans_provided,
            'trans_bar_dia' :bar_dia,
            'trans_spacing' : trans_spacing,
            'trans_area_used' : trans_area_used,
            
        }
    return results

