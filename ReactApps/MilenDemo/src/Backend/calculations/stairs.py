import math
import numpy as np
import pandas as pd



def design_stairs(fcu, fy, finishes, Qk, th ,ris,  cvr,l , bar ):
    import math
    import numpy as np
    import pandas as pd

    UW = 24
    theta = (math.atan(ris/th))
    

    y = 150/(math.cos(theta))
    
    waist = (y/1000) * 24
    
    step = (1/2) *(ris/1000)*(th/1000)*(10/3)*24
    
    Gk = waist + step + finishes
    
    W = (1.4 * Gk)+ (1.6 * Qk)
    
    m = (W*(l**2))/8
    
    d = ris - bar/2 - cvr
   
    mu = (m * 10**3)/ (0.156 * fcu * 1000*10**(-6)* (d**2))
    def compression_reinf_determinant(mu, m):
        if mu> m:
            print('no compression reinforcement required')
        else:
            print('Design for compression reinforcement')
        
    k = (m * (10**6)) / (fcu * 1000 * (d**2))
    

    zd  = 0.5 + ((0.25-(k/0.9))**(1/2))
    
    if zd > 0.95:
        Z = 0.95 * d
        
    elif zd <= 0.95:
        Z = zd * d
        

    As = (m * 10**6) / (0.87 * fy * Z)
    
   
    Spacing = pd.read_csv('src/Backend/calculations/bar areas for various bar spacing.csv')
    Spacing .index = [6,8,10,12,16,20,25,32,40]


    def number_of_bars():
        for diameter in Spacing.index:
        
                for spacing in reversed(Spacing.columns):
                    area = Spacing.at[diameter,spacing]
                    if area >= As :
                        return area,spacing,diameter
                        
    area_pri, spacing_pri,diameter_pri = number_of_bars()
    asmi= 0.24 * 1000 * ris /100
    
    spac = Spacing.drop([6,8])
    def number_of_bars():
        for diameter in spac.index:
        
                for spacing in reversed(spac.columns):
                    area = spac.at[diameter,spacing]
                    if area >= asmi :
                        return area,spacing,diameter
                        
    area, spacing,diameter = number_of_bars()
    
   
    return  {'primary_bar':int(diameter),
            'Primary_spacing':int(spacing_pri),
            'primary-area':int(area_pri),
            'secondary_bar':int(diameter),
            'secondatu-spacing':int(spacing),
            'secondary_area':int(area)
            }
         
    

                