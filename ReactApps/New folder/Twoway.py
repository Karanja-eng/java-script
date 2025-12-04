
from datasets import get_bar_spacing
class TwoWayUnRestrainedSlab:
    def __init__(self,inputs):
         self.fcu = inputs['cube_strength']
         self.fy = inputs['streel_strngth']
         self.Ly = inputs['Length_Ly']
         self.Lx = inputs['Length_Lx']
         self.Qk = inputs['Imposed_loads']
         self.h = inputs['depth_slab']
         self.distribution = inputs['distribution_steel']
         self.cover = inputs['concrete_cover']
         self.span = inputs['span']
         self.main = inputs['main']
         self.finishes = inputs['finishes']
         self.imposed= inputs['imposed']
    import pandas as pd 
    def Moments_coeficients(self,type):
                Interior_panels = {1.0 :[0.031,0.024], 1.1:[ 0.037,0.028] ,1.2:[0.042,0.032] ,1.3:[0.046,0.035], 1.4:[0.050,0.037] ,1.5:[0.053,0.040], 1.75:[0.059,0.044] ,2.0:[0.063,0.048]}
                interior_panels = pd.DataFrame(Interior_panels)
                interior_panels.index =['Negative moment at continuous edge','Positive moment at mid-span ']
            
                One_long_edge_discontinuous = {1.0: [0.039,0.030], 1.1:[0.049,0.036], 1.2:[0.056,0.042], 1.3:[0.062,0.047], 1.4:[0.068,0.051], 1.5:[0.073,0.055], 1.75:[0.082,0.062], 2.0:[0.089,0.067]}
                one_long_edge_discontinuous = pd.DataFrame(One_long_edge_discontinuous)
                one_long_edge_discontinuous.index = ['Negative moment at continuous edge','Positive moment at mid-span ' ]
            
        
                Two_adjacent_edges_discontinuous = {1.0:[0.047,0.036], 1.1:[0.056,0.042], 1.2:[0.063,0.047], 1.3:[0.069,0.051], 1.4:[0.074,0.055], 1.5:[0.078,0.059] ,1.75:[0.087,0.065], 2.0:[0.093,0.070]}
                two_adjacent_edges_discontinuous =pd.DataFrame(Two_adjacent_edges_discontinuous)
                two_adjacent_edges_discontinuous.index = ['Continuous edge' ,'Discontinuous edge' ]
                if  type == 1:
                    moments_Coefficients = interior_panels
                elif type == 2:
                    moments_Coefficients = one_long_edge_discontinuous
                elif type == 3:
                    moments_Coefficients = two_adjacent_edges_discontinuous
                return moments_Coefficients
    

    def shear_force_coeficients(self,type):
            Four_edges_continuous = {1.0 :[0.33], 1.1:[0.36 ] ,1.2:[0.39] ,1.3:[0.41], 1.4:[0.43] ,1.5:[0.45], 1.75:[0.48] ,2.0:[0.50]}
            four_edges_continuous = pd.DataFrame(Four_edges_continuous)
            four_edges_continuous.index =['Continuous edge ']
            One_long_edge_discontinuous = {1.0: [0.36,0.24], 1.1:[0.40,0.27], 1.2:[0.44 ,0.29], 1.3:[0.47,0.31], 1.4:[0.49,0.32], 1.5:[0.51,0.34], 1.75:[0.55,0.36], 2.0:[0.59,0.38]}
            one_long_edge_discontinuous = pd.DataFrame(One_long_edge_discontinuous)
            one_long_edge_discontinuous.index = ['Continuous edge','Discontinuous edge' ]
            Two_adjacent_edges_discontinuous = {1.0:[0.40,0.26], 1.1:[0.44,0.29], 1.2:[0.47,0.31], 1.3:[ 0.50 ,0.33], 1.4:[0.52,0.34], 1.5:[0.54,0.35] ,1.75:[0.57,0.38], 2.0:[0.60,0.40]}
            two_adjacent_edges_discontinuous =pd.DataFrame(Two_adjacent_edges_discontinuous)
            two_adjacent_edges_discontinuous.index = ['Continuous edge' ,'Discontinuous edge' ]
            
            if  type == 1:
                shear_Coefficients = four_edges_continuous
            elif type == 2:
                shear_Coefficients = one_long_edge_discontinuous
            elif type == 3:
                shear_Coefficients = two_adjacent_edges_discontinuous
            return shear_Coefficients
    

    def long_span_coefficints(self):
        Moments = {1.0: [0.032,0.024,0.037,0.028,0.045,0.034]
                }
        moments_coefficints = pd.DataFrame(Moments)
        moments_coefficints.index = ['Negative moment at continuous-edge','Positive moment at mid-span ','Negative moment at continuous edge','Positive moment at mid span ','Negative moment at continuous_edge','Positive moment at mid_span ']
        return moments_coefficints
    

    def calculate_load(self):
        Gk = self.finishes + (self.h/1000 * 24)
        
        W = (1.4 * Gk) + (1.6 * self.Qk)
        return W
    
    def effective_depth(self):
        d_main = self.h - self.main/2 - self.cover
        d_distribution = self.h - self.main - self.distribution/2 - self.cover
        return d_main,d_distribution
    

    def lever_arm_Z(self,moment,depth):
        K = (moment * (10**6))/ (self.fcu * 1000 * depth **2)
        zd = 0.5 + (0.25 - K/0.9)**(1/2) 
        if zd < 0.95:
            Z = zd * depth
        else:
            Z = 0.95 * depth
        return Z  

    def area_steel(self,moment,lever_arm,fy):
        As = (moment * (10 ** 6)) / (0.87 * fy * lever_arm )
    def minimum_area_steel(self):
        d_main,d_distr=self.effective_depth()
        d= d_main
        As_min = 0.13 * 1000 * d  /100
        return As_min

    
    def find_value(self,data,Ratio,Type):
        ratio = self.Ly/self.Lx
        for type in data.index:
            if type == Type:
                for ratio in (data.columns):
                    if ratio  >= Ratio:
                        values = data.at[type,ratio]
                        return values
    

    def moment_reinf(self):
        atio = self.Ly/self.Lxr
        d_main, d_dist = self.effective_depth()
    def continuous_support(self,data,type):
                W = self.calculate_load()
                
                ratio = self.Ly/self.Lx
                d_main,d_dist = self.effective_depth()
                values = self.find_value(data,ratio,type)
                Moments = values * W * (self.Lx**2)
                lever_arm = self.lever_arm_Z(Moments,d_main)
                As = (Moments * (10 ** 6)) / (0.87 * self.fy * lever_arm )
                min_area = self.minimum_area_steel()
                if As < min_area:
                    As = min_area
                else:
                    As = As
                diameter,spacing,area = get_bar_spacing(As,main)
                return diameter,spacing,area
    
        
    def mid_span(self,values):
                Moments = values * W * (self.Lx**2)
                lever_arm = self.lever_arm_Z(Moments,d_dist)
                As = (Moments * (10 ** 6)) / (0.87 * self.fy * lever_arm )
                min_area = self.minimum_area_steel(d_main)
                if As < min_area:
                    As = min_area
                else:
                    As = As
                diameter,spacing,area = get_bar_spacing(As,self.main)
                return diameter,spacing,area
   
   
   
    
    def long_span_shear(self):
    
        Shear = {1: [0.33,0.36,0,0.40,0.26]}
        shear_Coefficients = pd.DataFrame(Shear)
        shear_Coefficients.index = ['Continuous_edge ','Continuous edge','Discontinuous edge' ,'Continuous-edge' ,'Discontinuous edge']
        return shear_Coefficients
    


    def shear_reinf(self):
        ratio = self.Ly/self.Lx
        W  = self.calculate_load()
        Continuous_edge = self.find_value(self.long_span_shear(),1,'Continuous_edge ')
        Continuous_Edge = self.find_value(self.shear_force_coeficients(1),ratio,'Continuous edge ')
        beam_d_L_1 = Continuous_edge * W * self.Lx
        beam_d_l_2 = Continuous_Edge * W * self.Lx
        if beam_d_L_1> beam_d_l_2:
            shear = beam_d_L_1
        else:
            shear = beam_d_l_2
        
        V = (shear * 1000) / (1000 * d_main)
        y = ((0.632 * (100 * Area1/(1000 * d_main)))**(1/3)) * ((400/d_main)**(1/4))
        Vc = (self.fcu/25)**(1/3)
        if  Vc > V :
            print('No shear reinforcement required')
        else :
            print('Design for shear reinforcement')
        
   

    
    def mod_factor(self):
                ratio = self.Ly/self.Lx
                W = self.calculate_load()
                positivemement =  self.find_value(self.Moments_coeficients(1),ratio,'Positive moment at mid-span ')
                Moments = positivemement * W * (self.Lx**2)
                EDR = self.Lx*1000 / self.d_main
                lever_ARM = self.lever_arm_Z(Moments,self.d_main)
                As = (Moments * (10 ** 6)) / (0.87 * self.fy * lever_ARM )
                fs = (5/8) * self.fy * (As/Area2)
                mod = 0.55 + ((477-fs)/(120*(0.9 + ((Moments * 10**6) /(1000* d_main**2)))))
                permissible = 26 * mod
                if permissible > 31.25 :
                    print(f' Modification factor assumed is OK.Depth will satisfy deflection requirements')
                else:
                    print(f'Modification factor assumed is WRONG!!.Revise design')
        
    def design_slab(self):
        value2 = self.find_value(self.long_span_coefficints(),1,'Positive moment at mid_span ')
        value1 = self.find_value(self.long_span_coefficints(),1,'Negative moment at continuous edge')
        diameter_secondary_long_top ,spacing_secondary_long_top,area_secondary_long_top = self.mid_span(value1)   
        print(f'\nprovide  D {diameter_secondary_long_top} {spacing_secondary_long_top} mm c/c area {area_secondary_long_top} mm^2 as secondary steel in long span direction  in top face of slab')
        diameter_secondary_long_bottom ,spacing_secondary_long_bottom,area_secondary_long_bottom =self.mid_span(value2)   
        print(f'\nprovide  D {diameter_secondary_long_bottom} {spacing_secondary_long_bottom} mm c/c area {area_secondary_long_bottom} mm^2 as main steel in long span direction  in bottom face of slab')
        diameter_secondary_short_top ,spacing_secondary_short_top,Area1_secondary_short_top =self.continuous_support(self.Moments_coeficients(1),'Negative moment at continuous edge')   
        print(f'\nprovide  D {diameter_secondary_short_top} {spacing_secondary_short_top} mm c/c area {Area1_secondary_short_top} mm^2 as main steel in short span direction  in top face of slab')
        diameter_main_short_bottom ,spacing_main_short_bottom,Area1_main_short_bottom=self.continuous_support(self.Moments_coeficients(1),'Positive moment at mid-span ')   
        print(f'\nprovide  D {diameter_main_short_bottom} {spacing_main_short_bottom} mm c/c area {Area1_main_short_bottom} mm^2 as main steel in short span direction  in bottom face of slab')    
        return diameter_main_short_bottom,spacing_main_short_bottom,Area1_main_short_bottom
    
if __name__ == '__main':
    inputs = {
    
        'cube_strength': 35,
        'steel_strength': 460,
        'Length_Ly': 5,
        'Length_Lx': 4,
        'Imposed_loads': 3,
        'depth_slab': 180,
        'distribution_steel':8,
        'concrete_cover':25,
        'main': 10,
        'finishes':1.25,
        'imposed': 4
    }
    slab = TwoWayUnRestrainedSlab(inputs)
    slab.design_slab()
