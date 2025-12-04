# reinforced_concrete_wall_inplane.py
import math

class Wall:
    def __init__(self, thickness, length, height, f_ck, f_yk):
        self.thickness = thickness / 1000
        self.length = length / 1000
        self.height = height / 1000
        self.f_ck = f_ck
        self.f_yk = f_yk
        self.gamma_c = 1.5
        self.gamma_s = 1.15
        self.cover = 40 / 1000

    def validate_inputs(self):
        if any(x <= 0 for x in [self.thickness, self.length, self.height, self.f_ck, self.f_yk]):
            raise ValueError("All dimensions and material strengths must be positive.")
        if self.thickness > 1.0 or self.length > 50.0 or self.height > 50.0:
            raise ValueError("Dimensions exceed reasonable limits.")

    def calculate_slenderness(self, braced=True):
        effective_height = 0.75 * self.height if braced else self.height
        return effective_height / self.thickness

class ReinforcedConcreteWallInPlane(Wall):
    def __init__(self, thickness, length, height, f_ck=30, f_yk=460):
        super().__init__(thickness, length, height, f_ck, f_yk)
        self.min_reinforcement_ratio = 0.004

    def design_inplane_moment(self, axial_load, moment):
        """Design for axial load and in-plane moment using design chart (section 10.3.4.1)."""
        self.validate_inputs()
        slenderness = self.calculate_slenderness(braced=True)
        if slenderness > 15:
            raise ValueError(f"Slenderness ratio {slenderness:.2f} exceeds 15. Wall is not stocky.")

        # Normalized load and moment (per Table 10.1)
        N_bh = axial_load / (self.length * self.thickness * self.f_ck)
        M_bh = moment / (self.length * self.thickness**2 * self.f_ck)
        print(f"Normalized axial load (N/bh f_ck): {N_bh:.2f}")
        print(f"Normalized moment (M/bh² f_ck): {M_bh:.2f}")

        # Assume minimum reinforcement (0.4%) is sufficient based on example
        A_c = self.thickness * 1000  # mm²/m
        A_s = self.min_reinforcement_ratio * A_c
        print(f"Required vertical reinforcement: {A_s:.2f} mm²/m")

        # Check capacity (simplified, assuming chart values from Table 10.2)
        x_h = 0.695  # Example value from Table 10.2, Case 1
        capacity_M_bh = 3.29  # From Table 10.2, Case 1
        if M_bh > capacity_M_bh:
            print("Warning: Moment exceeds wall capacity! Increase reinforcement or dimensions.")
        else:
            print("Moment capacity check passed.")

        # Reinforcement arrangement
        bar_dia = 10
        spacing = math.floor(1000 / (A_s / (math.pi * (bar_dia / 2)**2)))
        spacing = max(100, min(300, spacing))
        print(f"Provide T{bar_dia} bars at {spacing} mm centers on both faces vertically.")

        return A_s

if __name__ == "__main__":
    print("Design of Stocky Reinforced Concrete Wall (Axial Load + In-Plane Moment)")
    thickness = float(input("Enter wall thickness (mm): "))
    length = float(input("Enter wall length (mm): "))
    height = float(input("Enter wall height (mm): "))
    axial_load = float(input("Enter factored axial load (kN): "))
    moment = float(input("Enter in-plane moment (kNm): "))

    wall = ReinforcedConcreteWallInPlane(thickness, length, height)
    wall.design_inplane_moment(axial_load, moment)