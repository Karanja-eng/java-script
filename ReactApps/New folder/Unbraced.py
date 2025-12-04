# plain_concrete_wall_unbraced.py
import math

class Wall:
    def __init__(self, thickness, length, height, f_ck):
        self.thickness = thickness / 1000
        self.length = length / 1000
        self.height = height / 1000
        self.f_ck = f_ck
        self.cover = 40 / 1000

    def validate_inputs(self):
        if any(x <= 0 for x in [self.thickness, self.length, self.height, self.f_ck]):
            raise ValueError("All dimensions and material strengths must be positive.")
        if self.thickness > 1.0 or self.length > 50.0 or self.height > 50.0:
            raise ValueError("Dimensions exceed reasonable limits.")

    def calculate_slenderness(self, braced=True):
        effective_height = 0.75 * self.height if braced else 2 * self.height
        return effective_height / self.thickness

class PlainConcreteWallUnbraced(Wall):
    def __init__(self, thickness, length, height, f_ck=25):
        super().__init__(thickness, length, height, f_ck)
        self.min_reinforcement_ratio = 0.0025

    def design_unbraced(self, axial_load, eccentricity_top, eccentricity_bottom):
        """Design for unbraced plain concrete wall (section 10.4.1(l))."""
        self.validate_inputs()
        slenderness = self.calculate_slenderness(braced=False)
        if slenderness > 30:
            raise ValueError(f"Slenderness ratio {slenderness:.2f} exceeds 30.")
        if slenderness > 10:
            print("Warning: Slenderness ratio exceeds 10. Wall is not stocky.")

        # Eccentricities
        e_top = max(eccentricity_top / 1000, self.thickness / 20, 0.02)  # m
        e_bottom = max(eccentricity_bottom / 1000, self.thickness / 20, 0.02)  # m
        print(f"Top eccentricity: {e_top*1000:.2f} mm")
        print(f"Bottom eccentricity: {e_bottom*1000:.2f} mm")

        # Axial load capacity per unit length
        n_u_top = 0.3 * (self.thickness - 2 * e_top) * self.f_ck * 1000  # kN/m
        n_u_bottom = 0.3 * (self.thickness - 2 * e_bottom) * self.f_ck * 1000  # kN/m
        n_u = min(n_u_top, n_u_bottom)
        total_capacity = n_u * self.length
        print(f"Axial load capacity: {total_capacity:.2f} kN")

        # Check capacity
        if axial_load > total_capacity:
            print("Warning: Axial load exceeds wall capacity!")
        else:
            print("Axial load capacity check passed.")

        # Cracking control reinforcement
        A_c = self.thickness * 1000
        A_s = self.min_reinforcement_ratio * A_c
        print(f"Cracking control reinforcement: {A_s:.2f} mm²/m")

        # Reinforcement arrangement
        bar_dia = 10
        spacing = math.floor(1000 / (A_s / (math.pi * (bar_dia / 2)**2)))
        spacing = max(100, min(300, spacing))
        print(f"Provide T{bar_dia} bars at {spacing} mm centers for cracking control.")

        return n_u, A_s

if __name__ == "__main__":
    print("Design of Unbraced Plain Concrete Wall")
    thickness = float(input("Enter wall thickness (mm): "))
    length = float(input("Enter wall length (mm): "))
    height = float(input("Enter wall height (mm): "))
    axial_load = float(input("Enter factored axial load (kN): "))
    eccentricity_top = float(input("Enter top eccentricity (mm): "))
    eccentricity_bottom = float(input("Enter bottom eccentricity (mm): "))

    wall = PlainConcreteWallUnbraced(thickness, length, height)
    wall.design_unbraced(axial_load, eccentricity_top, eccentricity_bottom)