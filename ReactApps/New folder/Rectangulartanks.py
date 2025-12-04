from .retainingsections import RCSection


class RectangularTank:
    """A class to design a rectangular water tank per BS 8007."""

    def __init__(
        self,
        length,
        width,
        height,
        wall_thickness,
        slab_thickness,
        concrete_grade="C35A",
        steel_grade=460,
        max_crack_width=0.2,
    ):
        """
        Initialize the rectangular tank with geometric and material properties.

        Args:
            length (float): Tank length (m)
            width (float): Tank width (m)
            height (float): Tank height (m)
            wall_thickness (float): Wall thickness (mm)
            slab_thickness (float): Slab thickness (mm)
            concrete_grade (str): Concrete grade (default 'C35A')
            steel_grade (int): Steel grade (default 460 N/mm²)
            max_crack_width (float): Maximum allowable crack width (mm, default 0.2)
        """
        self.length = length
        self.width = width
        self.height = height
        self.wall_thickness = wall_thickness
        self.slab_thickness = slab_thickness
        self.concrete_grade = concrete_grade
        self.steel_grade = steel_grade
        self.max_crack_width = max_crack_width
        self.gamma = 10  # Unit weight of water (kN/m³)

        # Initialize sections (per meter width)
        self.wall_section = RCSection(
            b=1000,
            h=wall_thickness,
            cover=40,
            concrete_grade=concrete_grade,
            steel_grade=steel_grade,
        )
        self.slab_section = RCSection(
            b=1000,
            h=slab_thickness,
            cover=40,
            concrete_grade=concrete_grade,
            steel_grade=steel_grade,
        )

    def design_walls(self, M_wall, N_wall=0):
        """
        Design wall reinforcement based on bending moment and axial force.

        Args:
            M_wall (float): Design bending moment in wall (kNm/m)
            N_wall (float): Axial force in wall (kN/m, default 0)

        Returns:
            dict: Wall reinforcement details
        """
        return self.wall_section.design_reinforcement(
            M_wall, N_wall, self.max_crack_width
        )

    def design_slab(self, M_slab, N_slab=0):
        """
        Design slab reinforcement based on bending moment and axial force.

        Args:
            M_slab (float): Design bending moment in slab (kNm/m)
            N_slab (float): Axial force in slab (kN/m, default 0)

        Returns:
            dict: Slab reinforcement details
        """
        return self.slab_section.design_reinforcement(
            M_slab, N_slab, self.max_crack_width
        )

    def calculate_wall_moment(self):
        """
        Calculate maximum bending moment in wall (simplified cantilever).

        Returns:
            float: Maximum bending moment (kNm/m)
        """
        p = self.gamma * self.height  # Pressure at base (kN/m²)
        M = (p * self.height**2) / 6  # Cantilever moment (kNm/m)
        return M

    def design(self):
        # Calculate wall moment and reinforcement
        M_wall = self.calculate_wall_moment()
        wall_reinforcement = self.design_walls(M_wall)

        # Estimate slab moment (assuming simply supported slab on short span)
        w = self.gamma * self.height  # hydrostatic pressure at bottom (kN/m²)
        L = min(self.length, self.width)  # use shorter span for worst-case
        M_slab = (w * L**2) / 8  # simply supported slab moment

        slab_reinforcement = self.design_slab(M_slab)

        return {
            "wall_moment": M_wall,
            "wall_area_steel": wall_reinforcement["area_steel"],
            "wall_num_bars": wall_reinforcement["num_bars"],
            "wall_spacing": wall_reinforcement["spacing"],
            "slab_moment": M_slab,
            "slab_area_steel": slab_reinforcement["area_steel"],
            "slab_num_bars": slab_reinforcement["num_bars"],
            "slab_spacing": slab_reinforcement["spacing"],
        }
