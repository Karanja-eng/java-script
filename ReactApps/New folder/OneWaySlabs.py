import math


class OneWaySlab:
    def __init__(self, inputs):
        self.L = inputs["length"]  # Effective span (m)
        self.b = 1000  # 1m strip (mm)
        self.h = inputs["thickness"]  # Slab thickness (m)
        self.cover = inputs.get("cover", 20)  # Cover (mm)
        self.bar_dia = inputs.get("bar_dia", 10)  # Bar diameter (mm)
        self.f_c = inputs["f_c"]  # Concrete strength (MPa)
        self.f_y = inputs["f_y"]  # Steel strength (MPa)
        self.q_d = inputs["dead_load"]  # Dead load (kN/m²)
        self.q_l = inputs["live_load"]  # Live load (kN/m²)
        self.d = self.h * 1000 - self.cover - self.bar_dia / 2  # Effective depth (mm)
        self.validate_inputs()

    def validate_inputs(self):
        if self.L <= 0 or self.h <= 0 or self.f_c <= 0 or self.f_y <= 0:
            raise ValueError(
                "Invalid input: Dimensions and material strengths must be positive."
            )
        if self.q_l / self.q_d > 1.25 or self.q_l > 5:
            raise ValueError(
                "Load conditions exceed BS 8110 simplified rules (clause 3.5.2.3)."
            )

    def calculate_loads(self):
        w_u = 1.4 * self.q_d + 1.6 * self.q_l  # Factored load (kN/m²)
        return w_u

    def calculate_moment(self):
        w_u = self.calculate_loads()
        M_u = w_u * (self.L**2) / 8  # Max moment for simply supported slab (kNm/m)
        return M_u

    def design_reinforcement(self):
        M_u = self.calculate_moment()
        phi = 0.95
        k = M_u * 1e6 / (self.b * self.d**2 * self.f_c)  # BS 8110
        if k > 0.156:
            raise ValueError("Section under-reinforced, increase depth.")
        z_d = 0.5 + math.sqrt(0.25 - k / 0.9)
        z = min(z_d, 0.95) * self.d
        A_s = M_u * 1e6 / (phi * self.f_y * z)  # Required reinforcement (mm²/m)
        A_s_min = (
            0.0013 * self.b * self.h * 1000
            if self.f_y == 460
            else 0.0024 * self.b * self.h * 1000
        )  # Table 3.25
        return max(A_s, A_s_min)

    def check_shear(self):
        w_u = self.calculate_loads()
        V_u = w_u * self.L / 2  # Max shear (kN/m)
        v = V_u * 1e3 / (self.b * self.d)  # Shear stress (N/mm²)
        v_c = (
            0.79
            * ((100 * self.design_reinforcement() / (self.b * self.d)) ** (1 / 3))
            * (400 / self.d) ** (1 / 4)
            / 1.25
        )  # Table 3.8
        v_c = min(v_c, 0.8 * math.sqrt(self.f_c))
        return {"v": v, "v_c": v_c, "shear_ok": v <= v_c}

    def check_deflection(self):
        M_u = self.calculate_moment()
        A_s = self.design_reinforcement()
        fs = 2 / 3 * self.f_y * (A_s / A_s)  # Service stress
        mod_factor = min(
            0.55 + (477 - fs) / (120 * (0.9 + M_u * 1e6 / (self.b * self.d**2))), 2.0
        )
        span_d_ratio = 20 * mod_factor  # Table 3.9, simply supported
        actual_ratio = self.L * 1000 / self.d
        return {
            "allowable": span_d_ratio,
            "actual": actual_ratio,
            "deflection_ok": actual_ratio <= span_d_ratio,
        }

    def run_design(self):
        return {
            "moment": self.calculate_moment(),
            "reinforcement": self.design_reinforcement(),
            "shear": self.check_shear(),
            "deflection": self.check_deflection(),
        }


if __name__ == "__main__":
    inputs = {
        "length": 5.0,
        "thickness": 0.2,
        "f_c": 30,
        "f_y": 460,
        "dead_load": 2.0,
        "live_load": 3.0,
        "cover": 20,
        "bar_dia": 10,
    }
    slab = OneWaySlab(inputs)
    print(slab.run_design())
