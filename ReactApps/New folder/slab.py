


def design_slab(fcu, fy, Qk,  secondary, cover, E_span, main):
    density = 24
    mod_fctr = 0.14
    ## depths

    d = E_span/(20 * mod_fctr)
    if d < 150:
        d = 150
    

    h = d + main/2 + cover
    

    ## loading

    Gk = (h/1000) * density
    
    W = ((1.4 * Gk) + (1.6 * Qk)) * 1 * (E_span/1000)
   

    ## moments

    M = (W * (E_span/1000)) / 8
    

    Mu = 0.156 * fcu * 1000 * ((d/1000) ** 2)
    
    def determine_compression():
        if M < Mu :
            print("No compression reinforcement required.")
        else:
            print("Design for compression reinforcement.")

    ## Main steel

    k = (M * (10**6)) / (fcu * 1000 * (d**2))
    

    zd  = 0.5 + ((0.25-(k/0.9))**(1/2))
    
    if zd > 0.95:
        Z = 0.95 * d
        
    elif zd <= 0.95:
        Z = zd * d
        

    As = (M * 10**6) / (0.87 * fy * Z)
   
        

    import numpy as np
    import pandas as pd
    Spacing = pd.read_csv('C:/Users/HP/Documents/programming/Java script/ReactApps/Milen2/src/Backend/calculations/bar areas for various bar spacing.csv')
    Spacing .index = [6,8,10,12,16,20,25,32,40]


    def number_of_bars():
        for diameter in Spacing.index:
            if diameter == main:
                for spacing in reversed(Spacing.columns):
                    area = Spacing.at[diameter,spacing]
                    if area >= As :
                        return area,spacing,diameter
                        
    area, spacing,diameter = number_of_bars()
    

   

    ## Modification factor

    #Design stress 
    fs = (5 * fy * As) / (8 * area)
    
    mf = 0.55 + ((477 - fs)/(120 * (0.9 + ((M * (10 **6))/(1000 *(d**2))))))
    
    new_d = E_span / (20 * mf)
   

    ## secondary steel 

    As_min = (0.13 * 1000 *h)/100
    
   

    import numpy as np
    import pandas as pd
    Spacing = pd.read_csv('C:/Users/HP/Documents/programming/Java script/ReactApps/Milen2/src/Backend/calculations/bar areas for various bar spacing.csv')
    Spacing .index = [6,8,10,12,16,20,25,32,40]


    def number_of_bars():
        for diameter in Spacing.index:
            if diameter == secondary:
                for spacing in reversed(Spacing.columns):
                    area = Spacing.at[diameter,spacing]
                    if area >= As_min :
                        return area,spacing,diameter
                        
    area, spacing,diameter = number_of_bars()
    

    ## Shear reinforcement

    V = W/2
    

    U = (V *1000)/(1000 * d)
    

    y = ((0.632 * (100 * As/(1000 * d)))**(1/3)) * ((400/d)**(1/4))
    D_C_S_St = y * (fcu/25)**(1/3)
   

    if D_C_S_St > U:
        print('No shear reinforcement required.')
    else :
        print('Design for shear reinforcement!')

    return diameter, spacing , area
    