# reinforced_concrete_wall_axial.py
import math

class Wall:
    def __init__(self, thickness, length, height, f_ck, f_yk):
        self.thickness = thickness / 1000  # Convert mm to m
        self.length = length / 1000       # Convert mm to m
        self.height = height / 1000       # Convert mm to m
        self.f_ck = f_ck                  # Concrete strength (N/mm²)
        self.f_yk = f_yk                  # Reinforcement strength (N/mm²)
        self.gamma_c = 1.5                # Partial safety factor for concrete
        self.gamma_s = 1.15               # Partial safety factor for steel
        self.cover = 40 / 1000           # Cover in meters

    def validate_inputs(self):
        """Validate input parameters."""
        if any(x <= 0 for x in [self.thickness, self.length, self.height, self.f_ck, self.f_yk]):
            raise ValueError("All dimensions and material strengths must be positive.")
        if self.thickness > 1.0 or self.length > 50.0 or self.height > 50.0:
            raise ValueError("Dimensions exceed reasonable limits.")

    def calculate_slenderness(self, braced=True):
        """Calculate slenderness ratio."""
        effective_height = 0.75 * self.height if braced else self.height
        slenderness = effective_height / self.thickness
        return slenderness

class ReinforcedConcreteWall(Wall):
    def __init__(self, thickness, length, height, f_ck=30, f_yk=460):
        super().__init__(thickness, length, height, f_ck, f_yk)
        self.min_reinforcement_ratio = 0.004  # 0.4% per clause 3.12.5
        self.horizontal_reinforcement_ratio = 0.0025 if f_yk == 460 else 0.003

    def design_axial_load(self, dead_load, imposed_load):
        """Design for axial load (stocky wall, section 10.3.3(a))."""
        self.validate_inputs()
        slenderness = self.calculate_slenderness(braced=True)
        if slenderness > 15:
            raise ValueError(f"Slenderness ratio {slenderness:.2f} exceeds 15. Wall is not stocky.")

        # Calculate design load
        design_load = 1.4 * dead_load + 1.6 * imposed_load  # kN
        print(f"Design axial load: {design_load:.2f} kN")

        # Axial load capacity per unit length (kN/m)
        A_c = self.thickness * 1000  # Concrete area per meter (mm²)
        A_s_min = self.min_reinforcement_ratio * A_c  # Minimum steel area (mm²/m)
        n_d = (0.35 * self.f_ck * A_c + 0.67 * A_s_min * self.f_yk) / 1000  # kN/m
        total_capacity = n_d * self.length
        print(f"Axial load capacity: {total_capacity:.2f} kN")
        print(f"Minimum vertical reinforcement: {A_s_min:.2f} mm²/m")

        # Horizontal reinforcement
        A_s_horizontal = self.horizontal_reinforcement_ratio * A_c
        print(f"Horizontal reinforcement: {A_s_horizontal:.2f} mm²/m")

        # Check capacity
        if design_load > total_capacity:
            print("Warning: Design load exceeds wall capacity!")
        else:
            print("Axial load capacity check passed.")

        # Reinforcement arrangement
        bar_dia = 10  # Assume 10 mm bars
        spacing = math.floor(1000 / (A_s_min / (math.pi * (bar_dia / 2)**2)))
        spacing = max(100, min(300, spacing))
        print(f"Provide T{bar_dia} bars at {spacing} mm centers on both faces vertically.")
        print(f"Provide T{bar_dia} bars at {spacing} mm centers horizontally.")

        return A_s_min, A_s_horizontal

if __name__ == "__main__":
    print("Design of Stocky Reinforced Concrete Wall (Axial Load)")
    thickness = float(input("Enter wall thickness (mm): "))
    length = float(input("Enter wall length (mm): "))
    height = float(input("Enter wall height (mm): "))
    dead_load = float(input("Enter total dead load (kN): "))
    imposed_load = float(input("Enter total imposed load (kN): "))

    wall = ReinforcedConcreteWall(thickness, length, height)
    wall.design_axial_load(dead_load, imposed_load)