def calculate_tributary_load(panel, building_type):
    LIVE_LOADS = {
        'residential': 1.5,
        'commercial': 2.5,
        'industrial': 5.0
    }
    live_load = LIVE_LOADS.get(building_type, 1.5)
    dead_load = 25 * 0.15  # 150mm slab thickness
    total_load = dead_load + live_load
    return total_load * panel['length'] * panel['width'] / 2  # Tributary area load

def calculate_loads(grid_config, building_type):
    rows = grid_config['rows']
    cols = grid_config['cols']
    panels = grid_config['panels']

    beam_results = {}
    column_results = []

    for key, panel in panels.items():
        row, col = map(int, key.split('-'))
        tributary_load = calculate_tributary_load(panel, building_type)
        if row < rows - 1:
            beam_results[f'B{row + 1}'] = beam_results.get(f'B{row + 1}', 0) + tributary_load / 2
        if col < cols - 1:
            beam_results[f'C{col + 1}'] = beam_results.get(f'C{col + 1}', 0) + tributary_load / 2

    for i in range(rows + 1):
        for j in range(cols + 1):
            if i < rows and j < cols:
                continue
            col_load = 0
            if f'B{i + 1}' in beam_results:
                col_load += beam_results[f'B{i + 1}'] / (cols + 1)
            if f'C{j + 1}' in beam_results:
                col_load += beam_results[f'C{j + 1}'] / (rows + 1)
            if col_load > 0:
                column_results.append({'row': i, 'col': j, 'load': col_load})

    return {
        'beamResults': {
            k: {'load': v / sum(p['width'] for p in panels.values()) if 'B' in k else v / sum(p['length'] for p in panels.values()),
                'length': sum(p['width'] for p in panels.values()) if 'B' in k else sum(p['length'] for p in panels.values()),
                'totalLoad': v}
            for k, v in beam_results.items()
        },
        'columnResults': column_results
    }

def calculate_beam_load(grid_config, beam_type, beam_index):
    rows = grid_config['rows']
    cols = grid_config['cols']
    panels = grid_config['panels']

    if beam_type == 'row':
        length = cols * (panels.get('0-0', {'width': 1})['width'] if cols > 0 else 1)
        load = sum(calculate_tributary_load(panels.get(f'{beam_index}-{j}', {'length': 1, 'width': 1}), 'residential') / 2 for j in range(cols)) / length
        total_load = load * length
        return {'type': 'row', 'index': beam_index, 'length': length, 'load': load, 'totalLoad': total_load}
    else:  # beam_type == 'col'
        length = rows * (panels.get('0-0', {'length': 1})['length'] if rows > 0 else 1)
        load = sum(calculate_tributary_load(panels.get(f'{i}-{beam_index}', {'length': 1, 'width': 1}), 'residential') / 2 for i in range(rows)) / length
        total_load = load * length
        return {'type': 'col', 'index': beam_index, 'length': length, 'load': load, 'totalLoad': total_load}

def get_bending_moment_coefficients(slab_type, ly_lx):
    base_coefficients = {
        'interior': {'bsx': [0.032, 0.028, 0.024], 'bsy': [0.024, 0.020, 0.016]},
        'one_short_edge': {'bsx': [0.040, 0.036, 0.032], 'bsy': [0.030, 0.026, 0.022]},
        'one_long_edge': {'bsx': [0.046, 0.042, 0.038], 'bsy': [0.034, 0.030, 0.026]},
        'two_adjacent_edges': {'bsx': [0.056, 0.052, 0.048], 'bsy': [0.044, 0.040, 0.036]},
        'one_span_continuous': {'bsx': [0.024, 0.020, 0.016], 'bsy': [0.018, 0.014, 0.010]}
    }
    ly_lx_ratios = [1.0, 1.5, 2.0]
    if ly_lx <= 1.0:
        return {k: v[0] for k, v in base_coefficients[slab_type].items()}
    elif ly_lx >= 2.0:
        return {k: v[2] for k, v in base_coefficients[slab_type].items()}
    else:
        idx = 1
        factor = (ly_lx - 1.0) / (2.0 - 1.0)
        return {
            k: v[idx - 1] + (v[idx] - v[idx - 1]) * factor
            for k, v in base_coefficients[slab_type].items()
        }

def get_shear_force_coefficients(slab_type, ly_lx):
    base_coefficients = {
        'interior': {'bvx': [0.33, 0.30, 0.27], 'bvy': [0.33, 0.30, 0.27]},
        'one_short_edge': {'bvx': [0.36, 0.33, 0.30], 'bvy': [0.40, 0.37, 0.34]},
        'one_long_edge': {'bvx': [0.40, 0.37, 0.34], 'bvy': [0.36, 0.33, 0.30]},
        'two_adjacent_edges': {'bvx': [0.45, 0.42, 0.39], 'bvy': [0.45, 0.42, 0.39]}
    }
    ly_lx_ratios = [1.0, 1.5, 2.0]
    if ly_lx <= 1.0:
        return {k: v[0] for k, v in base_coefficients.get(slab_type, {'bvx': [0.33], 'bvy': [0.33]}).items()}
    elif ly_lx >= 2.0:
        return {k: v[2] for k, v in base_coefficients.get(slab_type, {'bvx': [0.27], 'bvy': [0.27]}).items()}
    else:
        idx = 1
        factor = (ly_lx - 1.0) / (2.0 - 1.0)
        return {
            k: v[idx - 1] + (v[idx] - v[idx - 1]) * factor
            for k, v in base_coefficients.get(slab_type, {'bvx': [0.33, 0.30, 0.27], 'bvy': [0.33, 0.30, 0.27]}).items()
        }

def classify_structural_elements(grid_config):
    rows = grid_config['rows']
    cols = grid_config['cols']
    panels = grid_config['panels']
    slab_classifications = {}
    column_classifications = {}

    for key, panel in panels.items():
        row, col = map(int, key.split('-'))
        lx = min(panel['length'], panel['width'])
        ly = max(panel['length'], panel['width'])
        ly_lx = ly / lx

        if row > 0 and row < rows - 1 and col > 0 and col < cols - 1:
            slab_classifications[key] = 'interior'
        elif (row == 0 or row == rows - 1) and (col == 0 or col == cols - 1):
            slab_classifications[key] = 'two_adjacent_edges'
        elif row == 0 or row == rows - 1:
            slab_classifications[key] = 'one_long_edge'
        elif col == 0 or col == cols - 1:
            slab_classifications[key] = 'one_short_edge'
        else:
            slab_classifications[key] = 'one_span_continuous'

        total_load = calculate_tributary_load(panel, 'residential') / (panel['length'] * panel['width'])
        coeffs = get_bending_moment_coefficients(slab_classifications[key], ly_lx)
        mx = coeffs['bsx'] * total_load * lx**2
        my = coeffs['bsy'] * total_load * ly**2

        if row == 0 and col == 0:
            column_classifications[f'({row},{col})'] = 'axial_load' if mx == 0 and my == 0 else 'axial_load_with_uniaxial_bending'
        elif row == 0 and col == cols - 1:
            column_classifications[f'({row},{col})'] = 'axial_load' if mx == 0 and my == 0 else 'axial_load_with_uniaxial_bending'
        elif row == rows - 1 and col == 0:
            column_classifications[f'({row},{col})'] = 'axial_load' if mx == 0 and my == 0 else 'axial_load_with_uniaxial_bending'
        elif row == rows - 1 and col == cols - 1:
            column_classifications[f'({row},{col})'] = 'axial_load' if mx == 0 and my == 0 else 'axial_load_with_uniaxial_bending'

    return {
        'slabClassifications': slab_classifications,
        'columnClassifications': column_classifications
    }

def moment_distribution(grid_config, beam_type, beam_index, load_data):
    # Assume spans from panel widths for horizontal beams
    spans = [panel['width'] for panel in grid_config.panels.values()] if beam_type == 'row' else [panel['length'] for panel in grid_config.panels.values()]
    n_spans = len(spans)
    if n_spans < 1:
        return {'finalMoments': [], 'error': 'No spans defined'}

    # Initial fixed-end moments for UDL and point load (simplified)
    fixed_end_moments = [0] * (n_spans + 1)  # Extra for end supports
    for i in range(n_spans):
        L = spans[i]
        # UDL contribution (e.g., 10 kN/m over 4m as per image)
        udl_moment = (load_data['load'] * L**2) / 12 if i == 0 else 0  # First span example
        # Point load contribution (e.g., 50 kN at 6m)
        point_moment = 0
        if i == 1 and load_data['length'] >= 6:  # Second span example
            point_moment = 50 * (6 - 4) * (L - (6 - 4)) / L
        fixed_end_moments[i] = udl_moment + point_moment
        fixed_end_moments[i + 1] = -udl_moment - point_moment  # Negative at support

    # Release end moments (simply supported ends)
    fixed_end_moments[0] = -fixed_end_moments[0] / 2  # Release first support
    fixed_end_moments[-1] = -fixed_end_moments[-1] / 2  # Release last support
    fixed_end_moments[1] += fixed_end_moments[0] / 2  # Distribute half to next
    fixed_end_moments[-2] += fixed_end_moments[-1] / 2  # Distribute half to previous

    # Initial moments
    distribution = [fixed_end_moments.copy()]
    current_moments = fixed_end_moments.copy()

    # Stiffness factors (3/L for end spans, 4/L for interior)
    stiffness = [3 / L if i == 0 or i == n_spans else 4 / L for i, L in enumerate(spans)]
    carry_over_factor = 0.5  # For continuous beams

    # Moment distribution iteration
    max_iterations = 10
    for _ in range(max_iterations):
        for i in range(1, n_spans):  # Interior supports
            if abs(current_moments[i]) < 0.01: continue
            distribution_factor = stiffness[i] / sum(stiffness[max(0, i-1):min(n_spans, i+2)])
            carry_over = current_moments[i] * carry_over_factor
            current_moments[i-1] += carry_over * distribution_factor
            current_moments[i+1] += carry_over * distribution_factor
            current_moments[i] = 0
        distribution.append(current_moments.copy())

    return {'finalMoments': current_moments, 'distributions': distribution}