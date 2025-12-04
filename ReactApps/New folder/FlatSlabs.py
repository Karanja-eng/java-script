import math

class FlatSlab:
    def __init__(self, inputs):
        self.l = inputs['span']  # Span (m)
        self.h = inputs['thickness']  # Slab thickness (m)
        self.h_drop = inputs.get('drop_thickness', 0)  # Drop panel thickness (mm)
        self.cover = inputs.get('cover', 25)  # Cover (mm)
        self.bar_dia = inputs.get('bar_dia', 12)  # Bar diameter (mm)
        self.f_c = inputs['f_c']  # Concrete strength (MPa)
        self.f_y = inputs['f_y']  # Steel strength (MPa)
        self.q_d = inputs['dead_load']  # Dead load (kN/m²)
        self.q_l = inputs['live_load']  # Live load (kN/m²)
        self.col_dia = inputs['column_dia']  # Column diameter (mm)
        self.d = (self.h_drop if self.h_drop > 0 else self.h) * 1000 - self.cover - self.bar_dia / 2  # Effective depth (mm)
        self.validate_inputs()

    def validate_inputs(self):
        if self.l <= 0 or self.h <= 0 or self.f_c <= 0 or self.f_y <= 0 or self.col_dia <= 0:
            raise ValueError("Invalid input: Dimensions and material strengths must be positive.")
        if self.q_l / self.q_d > 1.25 or self.q_l > 5:
            raise ValueError("Load conditions exceed BS 8110 simplified rules.")

    def calculate_loads(self):
        n = 1.4 * self.q_d + 1.6 * self.q_l  # Ultimate load (kN/m²)
        return n

    def calculate_moments(self):
        n = self.calculate_loads()
        # Table 3.12 for internal panels, continuous
        m_neg = -0.086 * n * self.l ** 2  # Negative moment (kNm/m)
        m_pos = 0.063 * n * self.l ** 2  # Positive moment (kNm/m)
        # Moment distribution (Table 3.18)
        m_neg_col = 0.75 * m_neg  # Column strip
        m_neg_mid = 0.25 * m_neg  # Middle strip
        m_pos_col = 0.55 * m_pos  # Column strip
        m_pos_mid = 0.45 * m_pos  # Middle strip
        return {'neg_col': m_neg_col, 'neg_mid': m_neg_mid, 'pos_col': m_pos_col, 'pos_mid': m_pos_mid}

    def design_reinforcement(self):
        moments = self.calculate_moments()
        phi = 0.95
        reinforcements = {}
        for key, M_u in moments.items():
            k = abs(M_u) * 1e6 / (1000 * self.d ** 2 * self.f_c)
            if k > 0.156:
                raise ValueError(f"{key} section under-reinforced, increase depth.")
            z_d = 0.5 + math.sqrt(0.25 - k / 0.9)
            z = min(z_d, 0.95) * self.d
            A_s = abs(M_u) * 1e6 / (phi * self.f_y * z)
            A_s_min = 0.0013 * 1000 * self.h * 1000 if self.f_y == 460 else 0.0024 * 1000 * self.h * 1000
            reinforcements[key] = max(A_s, A_s_min)
        return reinforcements

    def check_punching_shear(self):
        n = self.calculate_loads()
        V_f = 1.15 * n * (self.l ** 2 - (self.col_dia / 1000) ** 2)  # Factored load (kN)
        u_col = 4 * self.col_dia  # Column perimeter (mm)
        v_max = V_f * 1e3 / (u_col * self.d)  # Max shear stress (N/mm²)
        v_max_limit = 0.8 * math.sqrt(self.f_c)
        # Shear perimeter at 1.5d
        u_1_5d = 4 * (self.col_dia + 3 * self.d)  # Perimeter at 1.5d (mm)
        V_eff = 1.15 * n * (self.l ** 2 - (self.col_dia + 3 * self.d) / 1000 ** 2)  # Effective shear (kN)
        v = V_eff * 1e3 / (u_1_5d * self.d)  # Shear stress (N/mm²)
        v_c = 0.79 * ((100 * self.design_reinforcement()['pos_col'] / (1000 * self.d)) ** (1/3)) * (400 / self.d) ** (1/4) / 1.25
        v_c = min(v_c, 0.8 * math.sqrt(self.f_c))
        return {'v_max': v_max, 'v_max_limit': v_max_limit, 'v': v, 'v_c': v_c, 'punching_ok': v_max <= v_max_limit and v <= v_c}

    def check_deflection(self):
        A_s = self.design_reinforcement()['pos_mid']
        fs = 2/3 * self.f_y * (A_s / A_s)  # Service stress
        mod_factor = min(0.55 + (477 - fs) / (120 * (0.9 + self.calculate_moments()['pos_mid'] * 1e6 / (1000 * self.d ** 2))), 2.0)
        span_d_ratio = 26 * mod_factor  # Table 3.9, flat slab
        actual_ratio = self.l * 1000 / self.d
        return {'allowable': span_d_ratio, 'actual': actual_ratio, 'deflection_ok': actual_ratio <= span_d_ratio}

    def run_design(self):
        return {
            'moments': self.calculate_moments(),
            'reinforcement': self.design_reinforcement(),
            'punching_shear': self.check_punching_shear(),
            'deflection': self.check_deflection()
        }

if __name__ == "__main__":
    inputs = {
        'span': 6.0,
        'thickness': 0.2,
        'drop_thickness': 250,
        'f_c': 30,
        'f_y': 250,
        'dead_load': 6.0,
        'live_load': 3.5,
        'cover': 25,
        'bar_dia': 12,
        'column_dia': 450
    }
    slab = FlatSlab(inputs)
    print(slab.run_design())