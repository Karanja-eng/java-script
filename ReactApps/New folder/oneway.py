



def one_way_spanning(fcu, fy, Qk, h, secondary, cover, span, main):
    import pandas as pd 

    U_W_C = 24
    self_weight = h/1000 * U_W_C
    f'self weight of slab 1m wide : {self_weight}Kn '
    Gk = self_weight+ finishes
    f'Dead total dead load : {Gk}Kn'
    U_l = (1.4 * Gk + 1.6 * Qk) * 1 * span
    f'Ultimate load : {U_l}Kn '
    def moments():
        Mo = [0, 0.086, -0.086, 0.063, -0.063]
        mom = [x*U_l*span for x in Mo]
        E_s = mom[1]
        p_s = mom[2]
        I_S = mom[3]
        I_Sp = mom[4]
        return E_s,p_s,I_S,I_Sp
    End_s_m,Pen_s_m,I_span_m,I_support_m = moments()
    Pen_s_m = -Pen_s_m
    I_support_m = - I_support_m
    print(f"moment near middle of end span is {End_s_m}")
    print(f"Moment at middle support is {Pen_s_m} ")
    print(f"moment in middle of middle spans is {I_span_m}")
    print(f"moment at end support is {I_support_m}")

    def shear_forces():
        Sf = [0.4, 0, 0.6, 0, 0.5]
        mom = [x*U_l for x in Sf]
        E_s = mom[0]
        p_s = mom[2]
        I_S = mom[3]
        I_Sp = mom[4]
        return E_s,p_s,I_S,I_Sp
    End_s_v,Pen_s_v,I_span_v,I_support_v = shear_forces()

    def lever_arm_Z(moment,fcu,breadth,depth):
        K = (moment * (10**6))/ (fcu * breadth * depth **2)
        zd = 0.5 + (0.25 - K/0.9)**(1/2) 
        if zd < 0.95:
            Z = zd * depth
        else:
            Z = 0.95 * depth
        return Z   

        
    def area_steel(moment,lever_arm,fy):
        As = (moment * (10 ** 6)) / (0.87 * fy * lever_arm )
        return As
    def minimum_area_steel(depth):
        As_min = 0.13 * 1000 * h  /100
        return As_min
    Spacing = pd.read_csv('C:/Users/HP/Documents/programming/Java script/ReactApps/Milen2/src/Backend/calculations/oneway.py')
    Spacing.index = [6,8,10,12,16,20,25,32,40]

    def spacing_of_bars(Area,Diameter):
        for diameter in Spacing.index:
            if diameter == Diameter:
                for spacing in (Spacing.columns):
                    area = Spacing.at[diameter,spacing]
                    if area >= Area :
                        return diameter,spacing,area
    Spacing
    ## STEEL REINFORCEMENT 

    def effective_depth():
        d = h - (main/2) - cover
        return d
    d = effective_depth()
    def tension_compression_reinforcement():
        def distribution_steel():
            min_area = minimum_area_steel(d)
            diameter,spacing,area = spacing_of_bars(min_area,secondary)
            print(f'provide  D {diameter} {spacing} mm c/c area {area} mm^2 as distribution steel ')
        distribution_steel()   
        def main_end_supports(moment):
            lever_ARM = lever_arm_Z(moment,fcu,1000,d)
            Area = area_steel(moment,fy,lever_ARM)
            print(Area)
            min_area = minimum_area_steel(d)
            
            if Area/2 > min_area :
                diameter,spacing,area = spacing_of_bars(Area,main)
                print(f'\nprovide  D {diameter} {spacing} mm c/c area {area} mm^2 in the top of the slab at middle support')
            else:
                diameter,spacing,area = spacing_of_bars(min_area,main)
                print(f'\nprovide  D {diameter} {spacing} mm c/c area {area} mm^2 in the top of the slab at end supports')
            
        main_end_supports(End_s_m)
        def main_reinforcement(moment):
            lever_ARM = lever_arm_Z(moment,fcu,1000,d)
            Area_steel = area_steel(moment,fy,lever_ARM)
            print(Area_steel)
            diameter,spacing,area = spacing_of_bars(Area_steel,main)
            if moment > 0:
                if moment == End_s_m :
                    print(f' \nprovide  D {diameter} {spacing} mm c/c area {area} mm^2 in the bottom of the slab in the middle of end spans')
                else:
                    print(f'\nprovide  D {diameter} {spacing} mm c/c area {area} mm^2 in the bottom of the slab in  the middle of interior spans')
            elif moment <0:
                if moment is Pen_s_m:
                    print(f'\nprovide  D {diameter} {spacing} mm c/c area {area} mm^2in the top of the slab at interior supports ')
                else:
                    print(f'\nprovide  D {diameter} {spacing} mm c/c area {area} mm^2 in the top of the slab at middle support ')
            return area
        main_reinforcement(End_s_m) 
        main_reinforcement(Pen_s_m)
        main_reinforcement(I_span_m)
        main_reinforcement(I_support_m)
        area_end = main_reinforcement(End_s_m)
        area_int = main_reinforcement(I_span_m)
        return area_end,area_int
    area_end,area_int=tension_compression_reinforcement()     


    def shear_reinforcement():
        def design_shear(shear,moment):
            if moment < 0:
            moment =  moment * -1
            lever_ARM = lever_arm_Z(moment,fcu,1000,d)
            Area_steel = area_steel(moment,fy,lever_ARM)
            U = (shear *1000)/(1000 * d)
            y = ((0.632 * (100 * Area_steel/(1000 * d)))**(1/3)) * ((400/d)**(1/4))
            D_C_S_St = y * (fcu/25)**(1/3)
            if D_C_S_St > U:
                if shear == Pen_s_v:
                    print('No shear reinforcement required at interior supports')
                else:
                    print('No shear reinforcement required at middle supports')
            else :
                if shear == Pen_s_v:
                    print('Design for shear reinforcement at interior supports')
                else:
                    print('Design for shear reinforcement at middle supports')
        design_shear(Pen_s_v,Pen_s_m) 
        design_shear(I_support_v,I_support_v ) 
    shear_reinforcement()
        
    def Modification_factor():
        def mod_factor(moment,area):
                EDR = span*1000 / d
                lever_ARM = lever_arm_Z(moment,fcu,1000,d)
                Area = area_steel(moment,fy,lever_ARM)
                fs = (5/8) * fy * (Area/area)
                mod = 0.55 + ((477-fs)/(120*(0.9 + ((moment * 10**6) /(1000* d**2)))))
                permissible = 26 * mod
                if permissible > 31.25 :
                    print(f' Modification factor assumed is OK.Depth will satisfy deflection requirements')
                else:
                    print(f'Modification factor assumed is WRONG!!.Revise design')
        mod_factor(End_s_m,area_end)
        mod_factor(I_span_m,area_int)
    Modification_factor()