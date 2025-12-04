from .retainingsections import RCSection


class CircularTank:
    """A class to design a circular water tank per BS 8007."""

    def __init__(
        self,
        radius,
        height,
        wall_thickness,
        concrete_grade,
        steel_grade,
        max_crack_width,
        base_condition,
    ):
        """
        Initialize the circular tank with geometric and material properties.

        Args:
            radius (float): Internal radius (m)
            height (float): Tank height (m)
            wall_thickness (float): Wall thickness (mm)
            concrete_grade (str): Concrete grade (default 'C35A')
            steel_grade (int): Steel grade (default 460 N/mm²)
            max_crack_width (float): Maximum allowable crack width (mm, default 0.2)
            base_condition (str): Base condition ('fixed' or 'hinged', default 'fixed')
        """
        self.radius = radius
        self.height = height
        self.wall_thickness = wall_thickness
        self.concrete_grade = concrete_grade
        self.steel_grade = steel_grade
        self.max_crack_width = max_crack_width
        self.base_condition = base_condition
        self.gamma = 10  # Unit weight of water (kN/m³)

        # Initialize sections for vertical and circumferential directions
        self.vertical_section = RCSection(
            b=1000,
            h=wall_thickness,
            cover=40,
            concrete_grade=concrete_grade,
            steel_grade=steel_grade,
        )
        self.circumferential_section = RCSection(
            b=1000,
            h=wall_thickness,
            cover=40,
            concrete_grade=concrete_grade,
            steel_grade=steel_grade,
        )

    def calculate_circumferential_tension(self):
        """
        Calculate maximum circumferential tension (simplified).

        Returns:
            float: Tension force (kN/m)
        """
        p = self.gamma * self.height  # Pressure at base (kN/m²)
        T = p * self.radius  # T = pR (kN/m)
        return T

    def calculate_vertical_moment(self):
        """
        Calculate maximum vertical bending moment (simplified for fixed base).

        Returns:
            float: Bending moment (kNm/m)
        """
        if self.base_condition == "fixed":
            p = self.gamma * self.height
            # Simplified coefficient from example (h²/Dt = 4 case)
            coeff_M = 0.02  # Placeholder from document tables
            M = coeff_M * p * self.height**2
            return M
        return 0  # Hinged base has no moment

    def design_circumferential_reinforcement(self):
        """
        Design circumferential reinforcement based on tension.

        Returns:
            dict: Reinforcement details
        """
        T = self.calculate_circumferential_tension()
        return self.circumferential_section.design_reinforcement(
            0, T, self.max_crack_width
        )

    def design_vertical_reinforcement(self):
        """
        Design vertical reinforcement based on bending moment.

        Returns:
            dict: Reinforcement details
        """
        M = self.calculate_vertical_moment()
        return self.vertical_section.design_reinforcement(M, 0, self.max_crack_width)

    def design(self):
        T = self.calculate_circumferential_tension()
        M = self.calculate_vertical_moment()
        circ = self.design_circumferential_reinforcement()
        vert = self.design_vertical_reinforcement()

        return {
            "circumferential_tension": T,
            "vertical_moment": M,
            "circ_steel_area": circ["area_steel"],
            "circ_bar_spacing": circ["spacing"],
            "vert_steel_area": vert["area_steel"],
            "vert_bar_spacing": vert["spacing"],
        }
