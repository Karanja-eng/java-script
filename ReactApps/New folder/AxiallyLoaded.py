from .Columns import Column
from pydantic import BaseModel
from fastapi import FastAPI
from .datasets import get_number_of_bars
from .ColumnClasses import AxiallyLoadedColumnInput


class AxiallyLoadedColumn(Column):
    """
    Class for designing axially loaded columns per BS 8110 section 9.2.1.1.
    """

    def __init__(self, inputs: AxiallyLoadedColumnInput):
        super().__init__(inputs)
        self.N = inputs.axial_load
        if self.N < 0:
            raise ValueError("Axial load must be non-negative.")

    def design(self):
        """Design reinforcement for axial load using BS 8110 equation 39."""
        A_s_min = 0.004 * self.b * self.h
        A_s_max = 0.06 * self.b * self.h if not self.braced else 0.08 * self.b * self.h
        A_s = (self.N * 1e3 - 0.35 * self.f_c * self.b * self.h) / (
            0.70 * self.f_y - 0.35 * self.f_c
        )
        A_s = max(A_s_min, min(A_s, A_s_max))
        diameter, number, area = get_number_of_bars(self.bar_dia, A_s)
        link_spacing = 12 * self.bar_dia
        A_c = self.b * self.h - A_s
        N_u = (0.35 * self.f_c * A_c + 0.70 * A_s * self.f_y) * 1e-3
        return {
            "A_s": A_s,
            "Bar_diameter": diameter,
            "Number_bars": number,
            "link_spacing": link_spacing,
            "link_dia": self.link_dia,
            "N_u": N_u,
        }
