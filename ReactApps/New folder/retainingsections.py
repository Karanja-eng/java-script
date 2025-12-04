class RCSection:
    """A class to represent a reinforced concrete section and perform design calculations."""
    
    def __init__(self, b, h, cover, concrete_grade, steel_grade):
        """
        Initialize the RCSection with geometric and material properties.
        
        Args:
            b (float): Width of the section (mm)
            h (float): Depth of the section (mm)
            cover (float): Concrete cover to reinforcement (mm)
            concrete_grade (str): Concrete grade (e.g., 'C35A')
            steel_grade (int): Steel yield strength (N/mm², e.g., 460)
        """
        self.b = b
        self.h = h
        self.cover = cover
        self.concrete_grade = concrete_grade
        self.steel_grade = steel_grade
        self.f_ck = 35 if concrete_grade == 'C35A' else float(concrete_grade[1:])  # Characteristic strength (N/mm²)
        self.f_y = steel_grade  # Steel yield strength (N/mm²)
        self.E_s = 200000  # Young's modulus of steel (N/mm²)
        self.As = 0  # Area of tension reinforcement (mm²/m)
        self.d = 0   # Effective depth (mm)
        
    def set_reinforcement(self, As, bar_diameter, spacing):
        """
        Set the reinforcement details for the section.
        
        Args:
            As (float): Area of tension reinforcement (mm²/m)
            bar_diameter (float): Diameter of reinforcement bars (mm)
            spacing (float): Spacing of bars (mm)
        """
        self.As = As
        self.d = self.h - self.cover - bar_diameter / 2
        self.bar_diameter = bar_diameter
        self.spacing = spacing
        
    def calculate_crack_width_tension(self, N):
        """
        Calculate crack width under direct tension per BS 8007.
        
        Args:
            N (float): Axial tensile force (kN/m)
        
        Returns:
            float: Crack width (mm)
        """
        # Convert N from kN/m to N/mm (per mm width)
        N_mm = N * 1000 / self.b
        f_s = min(0.8 * self.f_y, N_mm / (self.As / 1000))  # Stress in steel (N/mm²)
        epsilon_m = f_s / self.E_s  # Average strain
        a_cr = self.spacing / 2  # Distance to nearest bar (simplified)
        w = 3 * a_cr * epsilon_m  # Crack width formula from section 17.2.4
        return w
    
    def calculate_crack_width_flexure(self, M):
        """
        Calculate crack width under pure flexure (simplified).
        
        Args:
            M (float): Bending moment (kNm/m)
        
        Returns:
            float: Crack width (mm)
        """
        # Simplified approach; actual implementation requires neutral axis calculation
        M_Nmm = M * 1e6  # Convert kNm/m to Nmm/m
        # Assume section is cracked, estimate steel stress
        z = 0.9 * self.d  # Lever arm (simplified)
        f_s = min(0.8 * self.f_y, M_Nmm / (self.As * z))
        epsilon_m = f_s / self.E_s
        a_cr = (self.h - self.d) / 2  # Simplified distance to surface
        w = 3 * a_cr * epsilon_m
        return w
    
    def calculate_crack_width_combined(self, M, N):
        """
        Calculate crack width under combined bending and tension (placeholder).
        
        Args:
            M (float): Bending moment (kNm/m)
            N (float): Axial tensile force (kN/m)
        
        Returns:
            float: Crack width (mm)
        """
        # Placeholder: Requires solving for neutral axis and strains (section 17.2.3)
        # For simplicity, combine effects linearly (not fully accurate)
        w_tension = self.calculate_crack_width_tension(N)
        w_flexure = self.calculate_crack_width_flexure(M)
        return max(w_tension, w_flexure)  # Conservative estimate
    
    def design_reinforcement(self, M, N=0, crack_width_limit=0.2):
        """
        Design reinforcement to satisfy strength and crack width limits (simplified).
        
        Args:
            M (float): Bending moment (kNm/m)
            N (float): Axial force (kN/m, default 0)
            crack_width_limit (float): Maximum allowable crack width (mm, default 0.2)
        
        Returns:
            dict: Reinforcement details
        """
        # Minimum reinforcement for thermal cracking (BS 8007)
        rho_min = 0.0035 if self.f_y == 460 else 0.006
        As_min = rho_min * self.b * self.h
        
        # Trial reinforcement (iterative in practice)
        bar_diameter = 12  # mm
        spacing = 150  # mm
        As_trial = (3.14159 * (bar_diameter ** 2) / 4) * (1000 / spacing)
        
        self.set_reinforcement(max(As_trial, As_min), bar_diameter, spacing)
        
        # Check crack width
        if N == 0:
            w = self.calculate_crack_width_flexure(M)
        else:
            w = self.calculate_crack_width_combined(M, N)
            
        # Adjust reinforcement if necessary (simplified)
        if w > crack_width_limit:
            factor = w / crack_width_limit
            self.As *= factor
        
        return {
            'As': self.As,
            'bar_diameter': bar_diameter,
            'spacing': spacing,
            'crack_width': w
        }