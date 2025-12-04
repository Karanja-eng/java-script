import math


class TwoWaySlab:
    def __init__(self, inputs):
        self.l1 = inputs["short_span"]  # Shorter span (m)
        self.l2 = inputs["long_span"]  # Longer span (m)
        self.h = inputs["thickness"]  # Slab thickness (m)
        self.cover = inputs.get("cover", 20)  # Cover (mm)
        self.bar_dia = inputs.get("bar_dia", 10)  # Bar diameter (mm)
        self.f_c = inputs["f_c"]  # Concrete strength (MPa)
        self.f_y = inputs["f_y"]  # Steel strength (MPa)
        self.q_d = inputs["dead_load"]  # Dead load (kN/m²)
        self.q_l = inputs["live_load"]  # Live load (kN/m²)

        self.d_short = self.h * 1000 - self.cover - self.bar_dia / 2
        self.d_long = self.d_short - self.bar_dia

        self.validate_inputs()

    def validate_inputs(self):
        if any(val <= 0 for val in [self.l1, self.l2, self.h, self.f_c, self.f_y]):
            raise ValueError("Dimensions and material strengths must be positive.")
        if self.q_l / self.q_d > 1.25 or self.q_l > 5:
            raise ValueError("Load conditions exceed BS 8110 simplified rules.")
        if self.l2 / self.l1 > 2:
            raise ValueError(
                "Slab acts as one-way (l2/l1 > 2). Use one-way slab design."
            )

    def calculate_loads(self):
        return 1.4 * self.q_d + 1.6 * self.q_l

    def calculate_moments(self):
        n = self.calculate_loads()
        asx, asy = 0.104, 0.046  # Mid-span coefficients
        msx = asx * n * self.l1**2
        msy = asy * n * self.l1**2
        return {"msx": msx, "msy": msy}

    def design_reinforcement(self):
        msx, msy = self.calculate_moments().values()
        phi = 0.95

        # Short span
        kx = msx * 1e6 / (1000 * self.d_short**2 * self.f_c)
        if kx > 0.156:
            raise ValueError("Short span section under-reinforced.")
        zx = min(0.5 + math.sqrt(0.25 - kx / 0.9), 0.95) * self.d_short
        Asx = msx * 1e6 / (phi * self.f_y * zx)

        # Long span
        ky = msy * 1e6 / (1000 * self.d_long**2 * self.f_c)
        if ky > 0.156:
            raise ValueError("Long span section under-reinforced.")
        zy = min(0.5 + math.sqrt(0.25 - ky / 0.9), 0.95) * self.d_long
        Asy = msy * 1e6 / (phi * self.f_y * zy)

        A_s_min = (
            0.0013 * 1000 * self.h * 1000
            if self.f_y == 460
            else 0.0024 * 1000 * self.h * 1000
        )

        return {"short_span": max(Asx, A_s_min), "long_span": max(Asy, A_s_min)}

    def check_shear(self):
        n = self.calculate_loads()
        V = n * self.l1 / 2
        v = V * 1e3 / (1000 * self.d_long)

        As_long = self.design_reinforcement()["long_span"]
        v_c = (
            0.79
            * ((100 * As_long / (1000 * self.d_long)) ** (1 / 3))
            * (400 / self.d_long) ** (1 / 4)
            / 1.25
        )
        v_c = min(v_c, 0.8 * math.sqrt(self.f_c))

        return {"v": v, "v_c": v_c, "shear_ok": v <= v_c}

    def check_deflection(self):
        As = self.design_reinforcement()["short_span"]
        fs = 2 / 3 * self.f_y
        mod_factor = min(
            0.55
            + (477 - fs)
            / (
                120
                * (
                    0.9
                    + self.calculate_moments()["msx"] * 1e6 / (1000 * self.d_short**2)
                )
            ),
            2.0,
        )
        span_d_ratio = 20 * mod_factor
        actual_ratio = self.l1 * 1000 / self.d_short
        return {
            "allowable": span_d_ratio,
            "actual": actual_ratio,
            "deflection_ok": actual_ratio <= span_d_ratio,
        }

    def run_design(self):
        return {
            "moments": self.calculate_moments(),
            "reinforcement": self.design_reinforcement(),
            "shear": self.check_shear(),
            "deflection": self.check_deflection(),
        }
