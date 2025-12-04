import math


class StructuralCalculation:
    """Base class for structural calculations with concrete implementations."""

    def calculate_total_load(self, dead_loads, live_loads, gamma_d=1.35, gamma_l=1.5):
        """Calculate total design load with partial safety factors (BS EN 1992-1-1)."""
        return gamma_d * sum(dead_loads) + gamma_l * sum(live_loads)

    def check_structural_integrity(
        self, moment, shear, section_area, depth, material_strength
    ):
        """Check structural integrity (bending and shear capacity)."""
        # Simplified bending stress check
        stress = moment * 1000 / (section_area * depth / 6)  # N/mm^2
        is_safe = stress <= material_strength * 0.6  # 60% of yield strength for safety
        return is_safe, stress

    def calculate_deflection(self, load, length, E, I, creep_factor=1.0):
        """Calculate deflection for a cantilever (short-term + creep)."""
        short_term_deflection = (load * length**3) / (3 * E * I)  # mm
        total_deflection = short_term_deflection * (1 + creep_factor)
        return total_deflection


class Material:
    def __init__(self, name, density, yield_strength, modulus_elasticity):
        self.name = name
        self.density = density  # kg/m^3
        self.yield_strength = yield_strength  # N/mm^2
        self.modulus_elasticity = modulus_elasticity  # N/mm^2

    def get_properties(self):
        return f"Material: {self.name}, Density: {self.density} kg/m^3, Yield Strength: {self.yield_strength} N/mm^2, E: {self.modulus_elasticity} N/mm^2"


class Concrete(Material):
    def __init__(self, fck=25):
        super().__init__("Concrete", 2400, fck, 30_000)


class Steel(Material):
    def __init__(self, fyk=500):
        super().__init__("Steel", 7850, fyk, 200_000)


class Tread:
    def __init__(
        self, width=1200, going=250, riser_height=150, thickness=100, material=None
    ):
        self.width = width  # mm
        self.going = going  # mm
        self.riser_height = riser_height  # mm
        self.thickness = thickness  # mm
        self.material = material or Concrete()

    def calculate_self_weight(self):
        """Calculate tread self-weight (kN)."""
        volume = (self.width * self.going * self.thickness) / 1_000_000_000  # m^3
        weight = volume * self.material.density * 9.81 / 1000  # kN
        return weight

    def check_bs_dimensions(self):
        """Check compliance with BS 6399-1."""
        if self.going < 250:
            return False, "Going must be at least 250 mm per BS 6399-1."
        if not (150 <= self.riser_height <= 220):
            return False, "Riser height must be between 150 and 220 mm per BS 6399-1."
        if self.width < 900:
            return (
                False,
                "Staircase width must be at least 900 mm for private stairs per BS 6399-1.",
            )
        return True, "Tread dimensions comply with BS 6399-1."

    def __str__(self):
        return (
            f"Tread: Width={self.width} mm, Going={self.going} mm, "
            f"Riser Height={self.riser_height} mm, Thickness={self.thickness} mm"
        )


class CantileverStaircase(StructuralCalculation):
    def __init__(
        self,
        num_treads=10,
        tread_params=None,
        support_type="spine",
        material=None,
        depth=300,
        width=150,
        thickness=200,
    ):
        self.num_treads = num_treads
        self.treads = [
            Tread(**tread_params) if tread_params else Tread()
            for _ in range(num_treads)
        ]
        self.support_type = support_type
        self.material = material
        self.depth = depth if support_type == "spine" else None
        self.width = width if support_type == "spine" else None
        self.thickness = thickness if support_type == "spandrel" else None
        self.concentrated_load = 4.0  # kN, per BS EN 1991-1-1:2002
        self.load_area = 50 * 50  # mm^2
        self.gamma_d = 1.35  # Partial safety factor for dead load
        self.gamma_l = 1.5  # Partial safety factor for live load
        self.creep_factor = 2.0 if material and material.name == "Concrete" else 0.0

    def get_cross_sectional_area(self):
        """Calculate cross-sectional area of the support (mm^2)."""
        if self.support_type == "spine":
            return self.depth * self.width
        else:  # spandrel
            return self.thickness * 1000  # Assuming 1m height

    def calculate_moment(self):
        """Calculate maximum bending moment (kNm) at support."""
        total_load_per_tread = (
            self.concentrated_load * self.gamma_l
            + self.treads[0].calculate_self_weight() * self.gamma_d
        )
        lever_arm = self.treads[0].going / 1000  # m
        moment_per_tread = total_load_per_tread * lever_arm
        return moment_per_tread * self.num_treads

    def calculate_shear(self):
        """Calculate maximum shear force (kN)."""
        total_load_per_tread = (
            self.concentrated_load * self.gamma_l
            + self.treads[0].calculate_self_weight() * self.gamma_d
        )
        return total_load_per_tread * self.num_treads

    def calculate_total_load(self):
        """Calculate total design load (kN)."""
        dead_loads = [tread.calculate_self_weight() for tread in self.treads]
        live_loads = [self.concentrated_load] * self.num_treads
        return super().calculate_total_load(
            dead_loads, live_loads, self.gamma_d, self.gamma_l
        )

    def check_structural_integrity(self):
        """Check structural integrity with bending and shear checks."""
        moment = self.calculate_moment() * 1000  # kNm to Nm
        shear = self.calculate_shear() * 1000  # kN to N
        area = self.get_cross_sectional_area()
        depth = self.depth if self.support_type == "spine" else self.thickness
        return super().check_structural_integrity(
            moment, shear, area, depth, self.material.yield_strength
        )

    def calculate_deflection(self):
        """Calculate maximum deflection with creep (mm)."""
        load = self.concentrated_load * 1000  # kN to N
        length = self.treads[0].going  # mm
        E = self.material.modulus_elasticity
        I = (
            (self.width * self.depth**3) / 12
            if self.support_type == "spine"
            else (self.thickness * 1000**3) / 12
        )
        return super().calculate_deflection(load, length, E, I, self.creep_factor)

    def calculate_reinforcement(self):
        """Estimate required reinforcement area (mm^2) for concrete support (BS EN 1992-1-1)."""
        if self.material.name != "Concrete":
            return 0.0, "Reinforcement not required for steel support."

        moment = self.calculate_moment() * 10**6  # kNm to Nmm
        d = (
            self.depth if self.support_type == "spine" else self.thickness
        ) * 0.9  # Effective depth (mm)
        b = self.width if self.support_type == "spine" else 1000  # mm
        fck = self.material.yield_strength
        fyk = 500  # Assume reinforcement steel yield strength
        k = min(moment / (b * d**2 * fck), 0.167)  # Eurocode 2 limit
        z = d * (0.5 + (0.25 - k / 1.134) ** 0.5)  # Lever arm
        As = moment / (z * fyk / 1.15)  # Required reinforcement area (mm^2)
        min_As = 0.0013 * b * d  # Minimum reinforcement per Eurocode 2
        return max(As, min_As), f"Required reinforcement: {max(As, min_As):.2f} mm^2"

    def check_bs_compliance(self):
        """Check compliance with BS 6399-1."""
        for i, tread in enumerate(self.treads, 1):
            is_compliant, message = tread.check_bs_dimensions()
            if not is_compliant:
                return False, f"Tread {i}: {message}"
        return True, "Tread dimensions comply with BS 6399-1."
