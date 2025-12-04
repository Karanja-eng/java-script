import numpy as np
from scipy.interpolate import interp1d

def generate_design_chart(column, d_h=0.85, A_s_percentages=[0.4, 1, 2, 3, 4, 6]):
    """
    Generate uniaxial design chart for N/bh vs M/bh².
    Returns chart data for Recharts compatibility.
    """
    x_h_values = np.linspace(0.1, 2.0, 50)
    chart_data = []
    for A_s_p in A_s_percentages:
        A_s_total = A_s_p / 100
        N_bh = []
        M_bh2 = []
        for x_h in x_h_values:
            result = uniaxial_design_rectangular_stress(column, x_h, A_s_total)
            N_bh.append(result['N_bh'])
            M_bh2.append(result['M_bh2'])
        chart_data.append({'A_s_percent': A_s_p, 'data': [{'x': n, 'y': m} for n, m in zip(N_bh, M_bh2)]})
    return chart_data

def interpolate_design_chart(column, N, M, d_h=0.85):
    """Interpolate required reinforcement from design chart."""
    chart = generate_design_chart(column, d_h)
    N_bh = N * 1e3 / (column.b * column.h)
    M_bh2 = M * 1e6 / (column.b * column.h ** 2)
    A_s_percentages = []
    for data in chart:
        interp_func = interp1d([point['x'] for point in data['data']], [point['y'] for point in data['data']], bounds_error=False, fill_value="extrapolate")
        M_pred = interp_func(N_bh)
        if abs(M_pred - M_bh2) < 0.1:
            A_s_percentages.append(data['A_s_percent'])
    if not A_s_percentages:
        raise ValueError("No suitable reinforcement ratio found.")
    A_s_p = min(A_s_percentages)
    A_s = A_s_p / 100 * column.b * column.h
    A_s_min = 0.004 * column.b * column.h
    A_s_max = 0.06 * column.b * column.h if not column.braced else 0.08 * column.b * column.h
    return max(A_s_min, min(A_s, A_s_max))

def uniaxial_design_rectangular_stress(column, x_h, A_s_total):
    """Helper function for stress block calculation."""
    A_s_prime = A_s_total * column.b * column.h / 2
    A_s = A_s_prime
    x = x_h * column.h
    C_c = 0.45 * column.f_c * column.b * 0.9 * x * 1e-3
    eps_s_prime = 0.0035 * (x - column.d_prime) / x
    eps_s = 0.0035 * (column.d - x) / x
    f_s_prime = min(200000 * eps_s_prime, 0.95 * column.f_y) if eps_s_prime > 0 else -min(200000 * abs(eps_s_prime), 0.95 * column.f_y)
    f_s = min(200000 * eps_s, 0.95 * column.f_y) if eps_s > 0 else -min(200000 * abs(eps_s), 0.95 * column.f_y)
    C_s = A_s_prime * f_s_prime * 1e-3
    T_s = A_s * f_s * 1e-3
    N = C_c + C_s - T_s
    M = C_c * (0.5 * column.h - 0.45 * x) + C_s * (0.5 * column.h - column.d_prime) - T_s * (column.d - 0.5 * column.h)
    return {'N_bh': N / (column.b * column.h), 'M_bh2': M / (column.b * column.h ** 2)}