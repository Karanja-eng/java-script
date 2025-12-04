from .Retaining import RetainingWall
import math


class CounterfortRetainingWall(RetainingWall):
    """Class for Counterfort Retaining Wall."""

    def __init__(
        self,
        height,
        soil_unit_weight,
        angle_friction,
        surcharge,
        safe_bearing_capacity,
        base_width,
        counterfort_spacing,
        wall_thickness,
        concrete_grade=30,
    ):
        super().__init__(
            height, soil_unit_weight, angle_friction, surcharge, safe_bearing_capacity
        )
        self.base_width = base_width
        self.counterfort_spacing = counterfort_spacing
        self.wall_thickness = wall_thickness
        self.concrete_grade = concrete_grade
        self.fy = 500  # Yield strength of steel (N/mm^2)

    def calculate_stability(self):
        """Calculate stability for counterfort retaining wall."""
        # Stability calculations adjusted for counterfort spacing
        area = self.base_width * self.counterfort_spacing
        section_modulus = self.base_width**2 * self.counterfort_spacing / 6

        # Total gravity load
        wall_weight = (
            self.wall_thickness
            * self.height
            * self.counterfort_spacing
            * self.concrete_unit_weight
        )
        base_weight = (
            self.base_width * 0.3 * self.counterfort_spacing * self.concrete_unit_weight
        )
        soil_weight = (
            (self.base_width - self.wall_thickness)
            * (self.height - 0.3)
            * self.counterfort_spacing
            * self.soil_unit_weight
        )
        total_weight = wall_weight + base_weight + soil_weight

        # Stabilizing moment about toe
        centroid_wall = self.base_width / 2
        centroid_soil = (self.base_width + self.wall_thickness) / 2
        stabilizing_moment = (
            wall_weight * centroid_wall
            + base_weight * self.base_width / 2
            + soil_weight * centroid_soil
        )

        # Horizontal force and disturbing moment
        horizontal_force = self.total_horizontal_force() * self.counterfort_spacing
        disturbing_moment = horizontal_force * self.height / 3

        # Stability checks
        overturning_safe = self.check_stability_overturning(
            stabilizing_moment, disturbing_moment
        )
        friction_force = total_weight * 0.5  # Coefficient of friction = 0.5
        sliding_safe = self.check_stability_sliding(friction_force, horizontal_force)

        return {
            "overturning_safe": overturning_safe,
            "sliding_safe": sliding_safe,
            "stabilizing_moment": stabilizing_moment,
            "disturbing_moment": disturbing_moment,
            "friction_force": friction_force,
            "horizontal_force": horizontal_force,
        }

    def design_reinforcement_yield_line(self, effective_depth, bar_diameter):
        """Design reinforcement using yield line method for wall slab."""
        # Simplified yield line analysis for wall slab
        pressure_base = self.horizontal_earth_pressure(self.height)
        moment = (
            0.5 * pressure_base * self.height * (self.height / 3) * 1.4
        )  # Factored moment

        # Reinforcement area
        area_steel = moment * 10**6 / (0.87 * self.fy * 0.95 * effective_depth)

        # Calculate bar spacing and number of bars
        concrete_area = self.counterfort_spacing * 1000 * effective_depth
        num_bars, spacing = self.calculate_bar_spacing(
            effective_depth, area_steel, bar_diameter, concrete_area
        )

        return {
            "moment": moment,
            "area_steel": area_steel,
            "num_bars": num_bars,
            "spacing": spacing,
        }

    def design(self, effective_depth, bar_diameter=12):
        stability = self.calculate_stability()
        reinforcement = self.design_reinforcement_yield_line(
            effective_depth, bar_diameter
        )

        return {**stability, **reinforcement}
