from .Retaining import RetainingWall
import math
from .datasets import get_bar_spacing


class CantileverRetainingWall(RetainingWall):
    """Class for Cantilever Retaining Wall."""

    def __init__(
        self,
        bar_diameter,
        height,
        soil_unit_weight,
        angle_friction,
        surcharge,
        safe_bearing_capacity,
        base_width,
        stem_thickness,
        toe_width,
        heel_width,
        concrete_grade,
    ):
        super().__init__(
            height, soil_unit_weight, angle_friction, surcharge, safe_bearing_capacity
        )

        self.base_width = base_width
        self.bar_diameter = bar_diameter
        self.stem_thickness = stem_thickness
        self.toe_width = toe_width
        self.heel_width = heel_width
        self.concrete_grade = concrete_grade

        self.fy = 500  # Yield strength of steel (N/mm^2, typical value)

    def calculate_stability(self):
        """Calculate stability for cantilever retaining wall."""
        # Total gravity load (approximate, ignoring toe slab weight as per document)
        wall_weight = (
            self.stem_thickness * (self.height - 0.3) * 1 * self.concrete_unit_weight
        )  # Stem weight
        base_weight = (
            self.base_width * 0.3 * 1 * self.concrete_unit_weight
        )  # Base slab weight
        soil_weight = (
            self.heel_width * (self.height - 0.3) * 1 * self.soil_unit_weight
        )  # Soil on heel
        total_weight = wall_weight + base_weight + soil_weight

        # Moment about toe (stabilizing moment)
        centroid_wall = self.toe_width + self.stem_thickness / 2
        centroid_soil = self.toe_width + self.heel_width / 2
        stabilizing_moment = (
            wall_weight * centroid_wall
            + base_weight * self.base_width / 2
            + soil_weight * centroid_soil
        )

        # Horizontal force and disturbing moment
        horizontal_force = self.total_horizontal_force()
        disturbing_moment = (
            horizontal_force * self.height / 3
        )  # Triangular load centroid at h/3

        # Stability checks
        overturning_safe = self.check_stability_overturning(
            stabilizing_moment, disturbing_moment
        )
        friction_force = total_weight * 0.5  # Assuming coefficient of friction = 0.5
        sliding_safe = self.check_stability_sliding(friction_force, horizontal_force)
        return (
            overturning_safe,
            sliding_safe,
            stabilizing_moment,
            disturbing_moment,
            friction_force,
            horizontal_force,
        )
        # return {
        #     "overturning_safe": overturning_safe,
        #     "sliding_safe": sliding_safe,
        #     "stabilizing_moment": stabilizing_moment,
        #     "disturbing_moment": disturbing_moment,
        #     "friction_force": friction_force,
        #     "horizontal_force": horizontal_force
        # }

    def design(self, effective_depth):
        """Design reinforcement for stem, heel, and toe."""
        # Moment at stem base (example calculation)
        (
            overturning_safe,
            sliding_safe,
            stabilizing_moment,
            disturbing_moment,
            friction_force,
            horizontal_force,
        ) = self.calculate_stability()
        pressure_base = self.horizontal_earth_pressure(self.height)
        moment_stem = (
            0.5 * pressure_base * self.height * (self.height / 3) * 1.4
        )  # Factored moment

        # Reinforcement area (simplified, using M = 0.138 fck b d^2 for concrete)
        fck = self.concrete_grade
        bd2 = 1000 * effective_depth**2  # b = 1000 mm (1m length)
        area_steel = (
            moment_stem * 10**6 / (0.87 * self.fy * 0.95 * effective_depth)
        )  # Simplified lever arm
        spacing, area = get_bar_spacing(area_steel, self.bar_diameter)
        num_bars = area_steel / (math.pi * ((self.bar_diameter / 2) ** 2))
        # Calculate bar spacing and number of bars
        # concrete_area = 1000 * effective_depth  # bh for 1m length
        # num_bars, spacing = self.calculate_bar_spacing(effective_depth, area_steel, self.bar_diameter, concrete_area)

        results = {
            "area_used": area,
            "moment_stem": moment_stem,
            "area_steel": area_steel,
            "num_bars": num_bars,
            "spacing": spacing,
        }
        return results
