import numpy as np
from scipy.interpolate import interp1d

class Column:
    """
    Base class for column design per BS 8110, containing shared properties and validation.
    """
    def __init__(self, inputs):
        self.b = inputs['width']  # Column width (mm)
        self.h = inputs['depth']  # Column depth (mm)
        self.f_c = inputs['f_c']  # Concrete strength (MPa)
        self.f_y = inputs['f_y']  # Steel strength (MPa)
        self.cover = inputs.get('cover')  # Cover (mm)
        self.bar_dia = inputs.get('bar_dia')  # Bar diameter (mm)
        self.link_dia = inputs.get('link_dia')  # Link diameter (mm)
        self.l_clear = inputs.get('clear_height')  # Clear height (mm)
        self.braced = inputs.get('braced')  # Braced or unbraced
        self.end_condition_top = inputs.get('end_condition_top')  # BS 8110 Table 3.19/3.20
        self.end_condition_bottom = inputs.get('end_condition_bottom')
        self.d_prime = self.cover + self.link_dia + self.bar_dia / 2  # Distance to compression steel (mm)
        self.d = self.h - self.d_prime  # Effective depth (mm)
        self.validate_inputs()

    def validate_inputs(self):
        """Validate input parameters per BS 8110 requirements."""
        if self.b <= 0 or self.h <= 0 or self.f_c <= 0 or self.f_y <= 0:
            raise ValueError("Dimensions and material strengths must be positive.")
        if self.link_dia < 6 or self.link_dia < self.bar_dia / 4:
            raise ValueError("Link diameter must meet BS 8110 clause 3.12.7.")

    def check_slenderness(self):
        """Check slenderness per BS 8110 section 3.8."""
        beta = {1: 0.75, 2: 0.80, 3: 0.90, 4: 1.0} if self.braced else {1: 1.2, 2: 1.3, 3: 1.6, 4: 2.2}
        l_ex = beta[self.end_condition_top] * self.l_clear
        l_ey = beta[self.end_condition_bottom] * self.l_clear
        slenderness_x = l_ex / self.h
        slenderness_y = l_ey / self.b
        limit = 15 if self.braced else 10
        is_slender = slenderness_x > limit or slenderness_y > limit
        return {'slenderness_x': slenderness_x, 'slenderness_y': slenderness_y, 'is_slender': is_slender}