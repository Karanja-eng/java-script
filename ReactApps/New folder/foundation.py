from .datasets import get_bar_spacing

def design_foundation(GK,QK, B_capacity, h,S_c, b_D, c, fcu, fy,bar_diameter):
    density = 24
    O_W = (10/100) * (QK + GK)
    print(f'{O_W} KN')

    P = (GK + QK) + O_W
    print(f'{P} KN')

    P_A = P / B_capacity
    print(f'{P_A} m')

    #length of square base 
    S = (P_A) **(1/2) * 1000
    
    import math

    def round_up_to_next_25(number):
        return math.ceil(number/25) * 25
    S = round_up_to_next_25(S) /1000

    print(f'{S} m')

    #check for self weight of base
    def check_self_weight():
        sw = S * S * (h * (10**(-3))) * density
        if sw <= O_W:
            print('assumed self weight correct')
            print(f'{sw} KN')
        else :
            print('Assumed self weight incorrect. Please adjust')
        return sw
        
    check_self_weight()

    W = (1.4 * GK) + (1.6 * QK)
    print(f'{W} KN')

    #Earth pressure Ps
    Ps = W / P_A
    

    x = (S - (S_c * 10**(-3))) / 2
  

    M = Ps * (x ** 2) / 2
   

    d = h - c - (b_D/2)
   

    def Ultimate_Moment(fcu,d):
        Mu = 0.156 * fcu * 1000 * (d ** 3 )
        
        print(f'{Mu} Kn/m')
        if Mu >= M :
            print("No compression reinforcement required")
        else:
            print("Compression reinforcement required")
        return Mu
    Ultimate_Moment(fcu,d)
    def area_of_steel():
        K = (M * (10**6)) / (fcu * 1000 * (d ** 3))
        print(f'k is {K} ')
        
        zd = 0.5 + ((0.25 - (K/0.9))**(1/2))
        if zd <= (0.95 ):
            z = zd * d
           
            
        else:
            z = 0.95 * d
           
            
            
        def a_s():
            nonlocal z
            a_st = (M * 10 **6) / (0.95 * fy * z)
            #print(f"area of steel is {a_st} mm^2 ")
            #print(f'area of steel is {a_st}')
            return a_st
            
        
        return a_s()
       

    # import numpy as np
    # import pandas as pd

    # Spacing = pd.read_csv('C:/Users/HP/Documents/programming/Java script/ReactApps/Milen2/src/Backend/calculations/bar areas for various bar spacing.csv')
    # Spacing.index = [6,8,10,12,16,20,25,32,40]

    # def number_of_bars():
    #     for diameter in Spacing.index:
    #         if diameter == b_D:
    #             for spacing in reversed(Spacing.columns):
                    
    #                 area = Spacing.at[diameter,spacing]
    #                 if area >= area_of_steel() :
                        
    #                     return area,spacing,diameter
                        
                        

    spacing, area_provided = get_bar_spacing(area_of_steel(),bar_diameter)


    P_S_P = (S_c * 4) + (8 * 1.5 * d )
    
    #area within perimeter
    A_W_P = (S_c + (3 *d))**2
    

    #ultimate punching force U_P_F = load on shaded area 
    U_P_F = Ps * (P_A - (A_W_P * 10 ** -6) )
    

    #Design punching shear stress
    D_P_S_T = (U_P_F * 10 ** 3) / (P_S_P * d)
   

    #Design concrete shear stress
    y = ((0.632 * (100 * area_provided/(1000 * d)))**(1/3)) * ((400/d)**(1/4))
    D_C_S_ST = y * (fcu/25)**(1/3)
   
    if D_C_S_ST >D_P_S_T:
        print(f'punching shear stress deph of {h}mm sufficient punching failure unlikely to occur')
    else:
        print('increase depth')

    umax = (W * 10**3)/(S_c*4 *d)
    
    if umax < (0.8 * ((fcu)**(1/2))):
        print ('base is safe against shear')
    else:
        print('Base is not safe against shear! reconsider design')

    C = ((S * 1000)/2) - (S_c/2) - d
    

    #ultimate shear force
    U_S_F = Ps *  ((S) * (C *10**-3))
    
    un = ((S) * (C *10**-3))
    
    
    U = (U_S_F *10**3) / (1000 * d)
    
    if U < D_C_S_ST:
        print('no shear reinforcement required')
    else:
        print('Design for shear reinforcement')
    
    
    S = S * 1000
    result = {
        'Required_area' : area_of_steel(),
        'bar_diameter': bar_diameter,
        'bar_spacing': spacing,
        'Provided_area': area_provided,
        'Foundation_length': S,
        'Foundation_depth': h,



    }
    return result

