# material_properties.py
"""
Material properties and design constants for BS 8110 beam design.
"""

# Concrete properties
CONCRETE_DENSITY = 24  # kN/m³ (Page 27, Example 3.6)
GAMMA_M_CONCRETE = 1.5  # Partial safety factor for concrete (Page 9)
GAMMA_M_STEEL = 1.15  # Partial safety factor for steel (Page 9)

# Steel properties
MAX_NEUTRAL_AXIS_FACTOR = 0.8  # Maximum x/d ratio (Page 9)
LEVER_ARM_FACTOR = 0.9  # For moment calculations (Page 10)

# Exposure and durability (Table 3.7, Page 3)
EXPOSURE_CLASSES = ["XC2", "XF1", "XF2", "XF3", "XF4"]

# Fire resistance cover (Table 3.9, Page 6)
FIRE_RESISTANCE_COVER = {
    0.5: 20,  # mm
    1.0: 20,
    2.0: 40
}