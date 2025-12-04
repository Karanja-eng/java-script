
def design_two_way_slab(fcu, fy,Ly, Lx, Qk, h, distribution, cover, span, main, finishes, imposed):
    import pandas as pd 
    def Moments_coeficients(type):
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
    Moments_coeficients(1)

    def shear_force_coeficients(type):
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
    shear_force_coeficients(1)

    def long_span_coefficints():
        Moments = {1.0: [0.032,0.024,0.037,0.028,0.045,0.034]
                }
        moments_coefficints = pd.DataFrame(Moments)
        moments_coefficints.index = ['Negative moment at continuous-edge','Positive moment at mid-span ',
                        'Negative moment at continuous edge','Positive moment at mid span ',
                        'Negative moment at continuous_edge','Positive moment at mid_span ']
        return moments_coefficints
    long_span_coefficints()

    def calculate_load():
        Gk = finishes + (h/1000 * 24)
        Qk = imposed
        W = (1.4 * Gk) + (1.6 * Qk)
        return W
    W = calculate_load()
    def effective_depth():
        d_main = h - main/2 - cover
        d_distribution = h - main - distribution/2 - cover
        return d_main,d_distribution
    d_main,d_distr= effective_depth()

    def lever_arm_Z(moment,depth):
        K = (moment * (10**6))/ (fcu * 1000 * depth **2)
        zd = 0.5 + (0.25 - K/0.9)**(1/2) 
        if zd < 0.95:
            Z = zd * depth
        else:
            Z = 0.95 * depth
        return Z  

    def area_steel(moment,lever_arm,fy):
        As = (moment * (10 ** 6)) / (0.87 * fy * lever_arm )
    def minimum_area_steel(depth):
        As_min = 0.13 * 1000 * h  /100
        return As_min

    minimum_area_steel(d_main)

    Spacing = pd.read_csv('src/Backend/calculations/bar areas for various bar spacing.csv')
    Spacing.index = [6,8,10,12,16,20,25,32,40]

    def spacing_of_bars(Area,Diameter):
        for diameter in Spacing.index:
            if diameter == Diameter:
                for spacing in reversed(Spacing.columns):
                    area = Spacing.at[diameter,spacing]
                    if area >= Area :
                        return diameter,spacing,area

    spacing_of_bars(400,main)


    ratio = Ly/Lx
    d_main, d_dist = effective_depth()
        

    def find_value(data,Ratio,Type):
        for type in data.index:
            if type == Type:
                for ratio in (data.columns):
                    if ratio  >= Ratio:
                        values = data.at[type,ratio]
                        return values
    value2 = find_value(long_span_coefficints(),1,'Positive moment at mid_span ')
    print(value2)
    value1 = find_value(long_span_coefficints(),1,'Negative moment at continuous edge')
    print(value1)

    def moment_reinf():
        ratio = Ly/Lx
        d_main, d_dist = effective_depth()
        def continuous_support(data,type):
                values = find_value(data,ratio,type)
                Moments = values * W * (Lx**2)
                lever_arm = lever_arm_Z(Moments,d_main)
                As = (Moments * (10 ** 6)) / (0.87 * fy * lever_arm )
                min_area = minimum_area_steel(d_main)
                if As < min_area:
                    As = min_area
                else:
                    As = As
                diameter,spacing,area = spacing_of_bars(As,main)
                return diameter,spacing,area
        diameter ,spacing,Area1 =continuous_support(Moments_coeficients(1),'Negative moment at continuous edge')   
        print(f'\nprovide  D {diameter} {spacing} mm c/c area {Area1} mm^2 as main steel in short span direction  in top face of slab')
        diameter ,spacing,Area2 =continuous_support(Moments_coeficients(1),'Positive moment at mid-span ')   
        print(f'\nprovide  D {diameter} {spacing} mm c/c area {Area2} mm^2 as main steel in short span direction  in bottom face of slab')
        
        def mid_span(values):
                Moments = values * W * (Lx**2)
                lever_arm = lever_arm_Z(Moments,d_dist)
                As = (Moments * (10 ** 6)) / (0.87 * fy * lever_arm )
                min_area = minimum_area_steel(d_main)
                if As < min_area:
                    As = min_area
                else:
                    As = As
                diameter,spacing,area = spacing_of_bars(As,main)
                return diameter,spacing,area
        diameter ,spacing,area =mid_span(value1)   
        print(f'\nprovide  D {diameter} {spacing} mm c/c area {area} mm^2 as secondary steel in long span direction  in top face of slab')
        diameter ,spacing,area =mid_span(value2)   
        print(f'\nprovide  D {diameter} {spacing} mm c/c area {area} mm^2 as main steel in long span direction  in bottom face of slab')
        return Area1,Area2
    Area1,Area2 = moment_reinf()

    ratio = Ly/Lx
    def long_span_shear():
    
        Shear = {1: [0.33,0.36,0,0.40,0.26]}
        shear_Coefficients = pd.DataFrame(Shear)
        shear_Coefficients.index = ['Continuous_edge ','Continuous edge','Discontinuous edge' ,'Continuous-edge' ,'Discontinuous edge']
        return shear_Coefficients
    Continuous_edge = find_value(long_span_shear(),1,'Continuous_edge ')
    Continuous_Edge = find_value(shear_force_coeficients(1),ratio,'Continuous edge ')
    positivemement =  find_value(Moments_coeficients(1),ratio,'Positive moment at mid-span ')
    positivemement


    def shear_reinf():
        beam_d_L_1 = Continuous_edge * W * Lx
        beam_d_l_2 = Continuous_Edge * W * Lx
        if beam_d_L_1> beam_d_l_2:
            shear = beam_d_L_1
        else:
            shear = beam_d_l_2
        
        V = (shear * 1000) / (1000 * d_main)
        y = ((0.632 * (100 * Area1/(1000 * d_main)))**(1/3)) * ((400/d_main)**(1/4))
        Vc = (fcu/25)**(1/3)
        if  Vc > V :
            print('No shear reinforcement required')
        else :
            print('Design for shear reinforcement')
        
    shear_reinf()  

    def Modification_factor():
        def mod_factor():
                Moments = positivemement * W * (Lx**2)
                EDR = Lx*1000 / d_main
                lever_ARM = lever_arm_Z(Moments,d_main)
                As = (Moments * (10 ** 6)) / (0.87 * fy * lever_ARM )
                fs = (5/8) * fy * (As/Area2)
                mod = 0.55 + ((477-fs)/(120*(0.9 + ((Moments * 10**6) /(1000* d_main**2)))))
                permissible = 26 * mod
                if permissible > 31.25 :
                    print(f' Modification factor assumed is OK.Depth will satisfy deflection requirements')
                else:
                    print(f'Modification factor assumed is WRONG!!.Revise design')
        mod_factor()
        
    Modification_factor()

