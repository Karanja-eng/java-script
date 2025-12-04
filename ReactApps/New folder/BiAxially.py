from .UniAxially import UniaxiallyLoadedColumn
from .DesignCharts import generate_design_chart, interpolate_design_chart
from .ColumnClasses import BiaxiallyLoadedColumnInput
from .datasets import get_number_of_bars




class BiaxiallyLoadedColumn(UniaxiallyLoadedColumn):
    """
    Class for designing biaxially loaded columns per BS 8110 section 9.5.2.1.
    """
    def __init__(self, inputs: BiaxiallyLoadedColumnInput):
        super().__init__(inputs)
        self.My = inputs.My

    def design(self):
        """Design reinforcement for biaxial bending with design charts."""
        slenderness = self.check_slenderness()
        
        N_bh = self.N * 1e3 / (self.b * self.h * self.f_c)
        beta = {0: 1.0, 0.3: 0.65, 0.6: 0.3}.get(min(N_bh, 0.6), 0.65)
        M_x_prime = self.Mx + beta * (self.h / self.b) * self.My
        
        A_s = interpolate_design_chart(self, self.N, M_x_prime)
        link_spacing = 12 * self.bar_dia
        
        if slenderness['is_slender']:
            N_uc = 0.45 * self.f_c * (self.b * self.h - A_s) * 1e-3 + 0.95 * self.f_y * A_s * 1e-3
            N_bal = 0.25 * self.f_c * self.b * self.d * 1e-3
            K = min((N_uc - self.N) / (N_uc - N_bal), 1.0)
            beta_a_x = (1 / 2000) * (slenderness['slenderness_x'] * self.h) ** 2 / min(self.b, self.h)
            beta_a_y = (1 / 2000) * (slenderness['slenderness_y'] * self.b) ** 2 / min(self.b, self.h)
            M_add_x = self.N * beta_a_x * K * min(self.b, self.h) * 1e-3
            M_add_y = self.N * beta_a_y * K * min(self.b, self.h) * 1e-3
            M_x_prime = max(self.Mx + M_add_x, 0.4 * self.Mx + M_add_x / 2) + beta * (self.h / self.b) * (self.My + M_add_y)
            A_s = interpolate_design_chart(self, self.N, M_x_prime)

            diameter, number, area = get_number_of_bars(self.bar_dia, A_s)
        
        chart_data = generate_design_chart(self)
        return {
            'A_s': A_s,
            'Bar_diameter': diameter,
            'Number_bars' : number,
            'link_spacing': link_spacing,
            'link_dia': self.link_dia,
            'slender': slenderness['is_slender'],
            'design_chart': chart_data
        }


        # Example API function using FastAPI
