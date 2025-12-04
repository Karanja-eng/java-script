from .Columns import Column
from .DesignCharts import generate_design_chart, interpolate_design_chart
from pydantic import BaseModel
from fastapi import FastAPI
from .ColumnClasses import UniaxiallyLoadedColumnInput
from .datasets import get_number_of_bars



class UniaxiallyLoadedColumn(Column):
    """
    Class for designing uniaxially loaded columns per BS 8110 section 9.3.
    """
    def __init__(self, inputs: UniaxiallyLoadedColumnInput):
        super().__init__(inputs)
        self.N = inputs.axial_load
        self.Mx = inputs.Mx

    def design(self):
        """Design reinforcement with design charts and slenderness effects."""
        slenderness = self.check_slenderness()
        A_s = interpolate_design_chart(self, self.N, self.Mx)
        link_spacing = 12 * self.bar_dia
        
        if slenderness['is_slender']:
            N_uc = 0.45 * self.f_c * (self.b * self.h - A_s) * 1e-3 + 0.95 * self.f_y * A_s * 1e-3
            N_bal = 0.25 * self.f_c * self.b * self.d * 1e-3
            K = min((N_uc - self.N) / (N_uc - N_bal), 1.0)
            beta_a = (1 / 2000) * (slenderness['slenderness_x'] * self.h) ** 2 / min(self.b, self.h)
            M_add = self.N * beta_a * K * min(self.b, self.h) * 1e-3
            M_total = max(self.Mx + M_add, 0.4 * self.Mx + M_add / 2)
            A_s = interpolate_design_chart(self, self.N, M_total)
            diameter, number, area = get_number_of_bars(self.bar_dia, A_s)
        
        chart_data = generate_design_chart(self)
        return {
            'A_s': A_s,
            'Bar_diameter' : diameter,
            'Number_bars' : number,
            'link_spacing': link_spacing,
            'link_dia': self.link_dia,
            'slender': slenderness['is_slender'],
            'design_chart': chart_data

        }

        

      