# reinforced_concrete_wall_combined.py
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

class ReinforcedConcreteWallCombined(Wall):
    def __init__(self, thickness, length, height, f_ck=30, f_yk=460):
        super().__init__(thickness, length, height, f_ck, f_yk)
        self.min_reinforcement_ratio = 0.004

    def design_combined_loads(self, axial_load, inplane_moment, transverse_moment, end_zone_length):
        """Design for axial load, transverse, and in-plane moments (section 10.3.4.3)."""
        self.validate_inputs()
        slenderness = self.calculate_slenderness(braced=True)
        if slenderness > 15:
            raise ValueError(f"Slenderness ratio {slenderness:.2f} exceeds 15. Wall is not stocky.")

        # Elastic analysis for end zone (500 mm long)
        end_zone_length = end_zone_length / 1000  # Convert to m
        A = self.thickness * end_zone_length * 1000  # mm²
        I = self.thickness * (end_zone_length * 1000)**3 / 12  # mm⁴
        stress_axial = axial_load * 1000 / A  # N/mm²
        stress_moment = (inplane_moment * 1000) * (end_zone_length * 1000 / 2) / I  # N/mm²
        total_stress = stress_axial + stress_moment
        print(f"Axial stress: {stress_axial:.2f} N/mm²")
        print(f"Moment stress: {stress_moment:.2f} N/mm²")
        print(f"Total stress in end zone: {total_stress:.2f} N/mm²")

        # Reinforcement for tension (if any)
        if total_stress < 0:
            A_s = abs(total_stress) * A / (self.f_yk / self.gamma_s)
            print(f"Required reinforcement in end zone: {A_s:.2f} mm²")
        else:
            A_s = self.min_reinforcement_ratio * A
            print(f"Minimum reinforcement in end zone: {A_s:.2f} mm²")

        # Transverse moment (treat as column)
        M_trans = transverse_moment / self.length  # kNm/m
        K = M_trans * 10**6 / (1000 * self.thickness**2 * self.f_ck)
        z = self.thickness * (0.5 + math.sqrt(0.25 - K / 0.9))
        if z > 0.95 * self.thickness:
            z = 0.95 * self.thickness
        A_s_trans = M_trans * 10**6 / (self.f_yk / self.gamma_s * z)
        print(f"Transverse reinforcement: {A_s_trans:.2f} mm²/m")

        # Reinforcement arrangement
        bar_dia = 10
        spacing = math.floor(1000 / (A_s / (math.pi * (bar_dia / 2)**2)))
        spacing = max(100, min(300, spacing))
        print(f"Provide T{bar_dia} bars at {spacing} mm centers in end zone.")
        print(f"Provide T{bar_dia} bars at {spacing} mm centers for transverse reinforcement.")

        return A_s, A_s_trans

if __name__ == "__main__":
    print("Design of Stocky Reinforced Concrete Wall (Combined Loads)")
    thickness = float(input("Enter wall thickness (mm): "))
    length = float(input("Enter wall length (mm): "))
    height = float(input("Enter wall height (mm): "))
    axial_load = float(input("Enter factored axial load (kN): "))
    inplane_moment = float(input("Enter in-plane moment (kNm): "))
    transverse_moment = float(input("Enter transverse moment (kNm): "))
    end_zone_length = float(input("Enter end zone length (mm): "))

    wall = ReinforcedConcreteWallCombined(thickness, length, height)
    wall.design_combined_loads(axial_load, inplane_moment, transverse_moment, end_zone_length)