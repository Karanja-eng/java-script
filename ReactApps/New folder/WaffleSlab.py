import math

class WaffleSlab:
    def __init__(self, inputs):
        self.l = inputs['span']  # Span (square, m)
        self.b_rib = inputs['rib_width']  # Rib width (mm)
        self.h = inputs['thickness']  # Total slab thickness (m)
        self.h_top = inputs['topping_thickness']  # Topping thickness (mm)
        self.cover = inputs.get('cover', 25)  # Cover (mm)
        self.bar_dia = inputs.get('bar_dia', 12)  # Bar diameter (mm)
        self.f_c = inputs['f_c']  # Concrete strength (MPa)
        self.f_y = inputs['f_y']  # Steel strength (MPa)
        self.q_d = inputs['dead_load']  # Dead load (kN/m²)
        self.q_l = inputs['live_load']  # Live load (kN/m²)
        self.rib_spacing = inputs['rib_spacing']  # Rib spacing c/c (mm)
        self.d = self.h * 1000 - self.cover - self.bar_dia / 2  # Effective depth (mm)
        self.validate_inputs()

    def validate_inputs(self):
        if self.l <= 0 or self.h <= 0 or self.b_rib <= 0 or self.f_c <= 0 or self.f_y <= 0:
            raise ValueError("Invalid input: Dimensions and material strengths must be positive.")
        if self.h_top < 50 or self.h_top < (self.rib_spacing / 10):
            raise ValueError("Topping thickness must be at least 50mm or 1/10 of rib spacing (Table 3.17).")
        if self.q_l / self.q_d > 1.25 or self.q_l > 5:
            raise ValueError("Load conditions exceed BS 8110 simplified rules.")

    def calculate_loads(self):
        n = 1.4 * self.q_d + 1.6 * self.q_l  # Ultimate load (kN/m²)
        w_rib = n * self.rib_spacing / 1000  # Load per rib (kN/m)
        return w_rib

    def calculate_moments(self):
        w_rib = self.calculate_loads()
        # Moment coefficients for square slab, continuous (Table 5, simplified)
        m_s = 0.063 * w_rib * self.l ** 2  # Mid-span moment per rib (kNm)
        return m_s

    def design_reinforcement(self):
        m_s = self.calculate_moments()
        phi = 0.95
        k = m_s * 1e6 / (self.b_rib * self.d ** 2 * self.f_c)
        if k > 0.156:
            raise ValueError("Rib section under-reinforced, increase depth.")
        z_d = 0.5 + math.sqrt(0.25 - k / 0.9)
        z = min(z_d, 0.95) * self.d
        A_s = m_s * 1e6 / (phi * self.f_y * z)  # Required reinforcement per rib (mm²)
        A_s_min = 0.0013 * self.b_rib * self.h * 1000 if self.f_y == 460 else 0.0024 * self.b_rib * self.h * 1000
        A_s_top = 0.0012 * 1000 * self.h_top  # Min 0.12% of topping area (mm²/m)
        return {'rib': max(A_s, A_s_min), 'topping': A_s_top}

    def check_shear(self):
        w_rib = self.calculate_loads()
        V_u = w_rib * self.l / 2  # Max shear per rib (kN)
        v = V_u * 1e3 / (self.b_rib * self.d)  # Shear stress (N/mm²)
        v_c = 0.79 * ((100 * self.design_reinforcement()['rib'] / (self.b_rib * self.d)) ** (1/3)) * (400 / self.d) ** (1/4) / 1.25
        v_c = min(v_c, 0.8 * math.sqrt(self.f_c))
        return {'v': v, 'v_c': v_c, 'shear_ok': v <= v_c}

    def check_deflection(self):
        A_s = self.design_reinforcement()['rib']
        fs = 2/3 * self.f_y * (A_s / A_s)  # Service stress
        mod_factor = min(0.55 + (477 - fs) / (120 * (0.9 + self.calculate_moments() * 1e6 / (self.b_rib * self.d ** 2))), 2.0)
        span_d_ratio = 20.8 * mod_factor  # Table 3.9, continuous
        actual_ratio = self.l * 1000 / self.d
        return {'allowable': span_d_ratio, 'actual': actual_ratio, 'deflection_ok': actual_ratio <= span_d_ratio}

    def run_design(self):
        return {
            'moment': self.calculate_moments(),
            'reinforcement': self.design_reinforcement(),
            'shear': self.check_shear(),
            'deflection': self.check_deflection()
        }

if __name__ == "__main__":
    inputs = {
        'span': 8.0,
        'rib_width': 125,
        'thickness': 0.3,
        'topping_thickness': 50,
        'f_c': 30,
        'f_y': 460,
        'dead_load': 6.5,
        'live_load': 2.5,
        'cover': 25,
        'bar_dia': 12,
        'rib_spacing': 500
    }
    slab = WaffleSlab(inputs)
    print(slab.run_design())