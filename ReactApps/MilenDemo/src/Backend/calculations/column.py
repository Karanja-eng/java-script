

def design_column(N,fy, fcu, percentage_area):
    import numpy as np
    import pandas as pd
    Ag = 1
    while True: 
        Asc = (percentage_area/100)*Ag
        Ac = Ag - Asc
        N_calculated = 0.4 * fcu *Ac + 0.75 * fy * Asc
        if N_calculated >= N *1000:
            break
        else:
            Ag += 1 
    
    import math
    side1 = (Ag)**(1/2)
    def round_up_to_next_25(number):
        return math.ceil(number/25) * 25
    side = round_up_to_next_25(side1)
    
    As = 2/100 *(side**2)
    

    bars = pd.read_csv('src/Backend/calculations/area of group of reinforcement.csv')
    bars.index = [6,8,10,12,16,20,25,32,40]
    bars = bars[['4','6','8']]
    def number_of_bars():
        for diameter in bars.index:
            if diameter >= 12 :
                for num_bars in bars.columns:
                    area = bars.at[diameter,num_bars]
                    if area >= As :
                        return num_bars, diameter, area

    num_bars, diameter, area = number_of_bars()
    
    def diameter_links():
        x = (1/4) * diameter
        y = 6
        if x > y:
            
                
                return x
        elif x < y:
            
            return y
            
            
    diam = diameter_links()
    def spacing_links():
        a = 12 * diameter
        b = side
        if a > b :
            
                return  b
            
        else:
            if a < b:
                return  b
        
    spacing = spacing_links()
    return {
        'num_bars': int(num_bars),
        'main_diameter':int(diameter) ,
        'area_of_steel': int(area),
        'diameter_links': int(diam),
        'spacing_links': int(spacing),
        'column_side': int(side)}