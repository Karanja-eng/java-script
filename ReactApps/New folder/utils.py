# utils.py
"""
Utility functions for BS 8110 beam design.
References: Tables 3.6, 3.7, 3.9, 3.11, 3.16.
"""

def get_concrete_strength(exposure_class):
    """
    Get minimum concrete strength class (Table 3.7, Page 3).
    """
    strength_classes = {
        "XF1": {"air_entrained": "C28/35", "no_air": "RC25/30"},
        "XF2": {"air_entrained": "C32/40", "no_air": "RC25/30"},
        "XF3": {"air_entrained": "C40/50", "no_air": "RC25/30"},
        "XF4": {"air_entrained": "C40/50", "no_air": "RC28/35"},
        "XC2": {"no_air": "C25/30"}
    }
    return strength_classes.get(exposure_class, {"no_air": "C25/30"})["no_air"]

def get_nominal_cover(exposure_class, fire_resistance=0.5):
    """
    Get nominal cover (Table 3.6, Page 2; Table 3.9, Page 6).
    """
    if exposure_class == "XC2":
        return 35
    return 20

def get_shear_stress(fcu, As, b, d):
    """
    Get design concrete shear stress (Table 3.11, Page 13).
    """
    if fcu == 25:
        As_bd = 100 * As / (b * d)
        if As_bd <= 0.5:
            return 0.45
        elif As_bd <= 1.0:
            return 0.55
        elif As_bd <= 1.5:
            return 0.65
        else:
            return 0.75
    return 0.65 * (fcu / 25)**0.5

def get_modification_factor(service_stress, M_bd2):
    """
    Get deflection modification factor (Table 3.16, Page 20).
    """
    if service_stress <= 100:
        return 2.00
    elif service_stress <= 150:
        return 1.86 if M_bd2 <= 1.0 else 1.63
    else:
        return 1.36 if M_bd2 <= 2.0 else 1.08