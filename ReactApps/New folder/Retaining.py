import math


class RetainingWall:
    """Base class for retaining walls."""

    def __init__(
        self, height, soil_unit_weight, angle_friction, surcharge, safe_bearing_capacity
    ):
        self.height = height  # Height of the wall (m)
        self.soil_unit_weight = soil_unit_weight  # Soil unit weight (kN/m^3)
        self.angle_friction = angle_friction  # Angle of internal friction (degrees)
        self.surcharge = surcharge  # Surcharge load (kN/m^2)
        self.safe_bearing_capacity = (
            safe_bearing_capacity  # Safe bearing capacity of soil (kN/m^2)
        )
        self.concrete_unit_weight = 24  # kN/m^3 (default for concrete)
        self.ka = self.calculate_ka()  # Coefficient of active earth pressure

    def calculate_ka(self):
        """Calculate the coefficient of active earth pressure (Ka)."""
        phi = math.radians(self.angle_friction)
        return (1 - math.sin(phi)) / (1 + math.sin(phi))

    def horizontal_earth_pressure(self, z):
        """Calculate horizontal earth pressure at depth z (kN/m^2)."""
        return self.ka * (self.soil_unit_weight * z + self.surcharge)

    def total_horizontal_force(self):
        """Calculate total horizontal force per unit length (kN/m)."""
        pressure_base = self.horizontal_earth_pressure(self.height)
        pressure_top = self.horizontal_earth_pressure(0)
        return 0.5 * (pressure_base + pressure_top) * self.height

    def check_stability_overturning(self, stabilizing_moment, disturbing_moment):
        """Check stability against overturning."""
        factor_safety = stabilizing_moment / (
            disturbing_moment * 1.4
        )  # Partial safety factor 1.4
        return factor_safety >= 1.5  # Typical minimum factor of safety

    def check_stability_sliding(self, friction_force, horizontal_force):
        """Check stability against sliding."""
        factor_safety = friction_force / (
            horizontal_force * 1.4
        )  # Partial safety factor 1.4
        return factor_safety >= 1.5  # Typical minimum factor of safety

    # def calculate_bar_spacing(self, effective_depth, area_steel, bar_diameter, concrete_area):
    #     """Calculate bar spacing and number of bars based on reinforcement requirements."""
    #     # Minimum reinforcement area (0.1% of concrete area as per document)
    #     min_area_steel = 0.001 * concrete_area  # 0.1% of bh
    #     if area_steel < min_area_steel:
    #         area_steel = min_area_steel

    #     # Maximum spacing as per clause 3.12.1.2.7 (not exceeding 3d)
    #     max_spacing = min(3 * effective_depth, 300)  # Assuming 300 mm as typical limit

    #     # Area of one bar
    #     area_one_bar = math.pi * (bar_diameter / 2) ** 2

    #     # Number of bars
    #     num_bars = math.ceil(area_steel / area_one_bar)

    #     # Spacing calculation (for 1m width)
    #     spacing = 1000 / num_bars  # Spacing in mm

    #     # Ensure spacing does not exceed maximum
    #     if spacing > max_spacing:
    #         spacing = max_spacing
    #         num_bars = math.ceil(1000 / spacing)

    #     return num_bars, spacing
