
from .datasets import get_number_of_bars ,get_spacing



def design_beam(L, h, b, fcu, fy, fyv, cover, comp, tens, link, Gk, Qk):
    #Design load W
    W = ((1.4*Gk) + (1.6*Qk)) * L
    print(f'{W} KN/mm')

    #Moment M
    M = W * L / 8
    print(f'M is {M} KN/mm')

    #Shear force V (N)
    V = W * L / 2
    print(f'V is {V} KN')

    #Effective depth d 
    d = h - cover - tens/2 
    print(f'effective depth {d} mm')

    #Ultimate moment Mu 
    Mu = 0.156 * fcu * b * (d**2) *(10**-6)
    print(f'Mu is {Mu}')

    #Moment coefficient K
    def lever_arm():
        K = (M * (10**6))/ (fcu * b * d **2)
        #Lever arm factor Z 
        zd = 0.5 + ((0.25 - K/0.9)**(1/2) )
        if zd < 0.95:
            Z = zd * d
        else:
            Z = 0.95 * d
        return Z 

    
    
    def compression_reinforcement():
        di = cover + comp/2
        zd = 0.5 + (0.25 - 0.156/0.9)**(1/2) 
        if zd < 0.95:
            Z = zd * d
        else:
            Z = 0.95 * d
     


        
        
        x = (d-Z)/0.45
        print(f'x is ({x})')
        
        if di/x < 0.37:
            print(f'compression steel has yielded')
        Asi = ((M-Mu)*10**6)/(0.87 * fy * (d - di))
        

        print(f'Asi is {Asi}')
        
        if Asi < 402:
            Asi = 402
        else:
            Asi = Asi
        num_bars , diameter, area = get_number_of_bars(comp, Asi)
        

        print(f'compression reinforcement data {num_bars, diameter, area}')

        return num_bars, diameter, area

    def tension_reinforcement():
        lever = lever_arm()
        print(f"lever arm is {lever}")
        
        di = cover + comp/2
        
        Asi = ((M-Mu)*10**6)/(0.87 * fy * (d - di))
        area = (Mu * (10 ** 6)) / (0.87 * fy * lever )
        
        print(f'Area is {area}')
        num_bars , diameter, area = get_number_of_bars(tens, area)
        print(f'tension reinforcement data {num_bars, diameter, area}')
        return num_bars, diameter, area


    


    if M > Mu :
        print('Compression reinforcement required.')
        compression_reinforcement()
        tension_reinforcement()
        
    else:
        
        print('Compression reinforcement not required.')
        print(tension_reinforcement())
        
    
    

    def links():
        shear_stress =( V * 10 **3) / (b * d)
        print(f'Shear stress : {shear_stress} N/mm')
        
        y = ((0.632 * (100 * 943.8/( 250*560 ))) *(1/3)) * ((400/560)*(1/4))  
        Va = y *(fcu/25)**(1/3)
        
        
        def check_for_links():
            if shear_stress< 0.5 * Va:
                print('''No links required but nominal links to
                be provided for structural importance''')
            elif (0.5 *Va) < shear_stress < (Va + 4):
                print('nominal links for whole length of beam')
                asv_v = (0.4 * b ) / (0.95 * fyv)
                print(asv_v)
                
            else:
                print('design links')
                asv_v = (b * ( shear_stress-Va)) / (0.95 * 250)
                print(asv_v)
                
            return asv_v
        spacing = get_spacing(link,check_for_links())
        
        
        
        
    
        print(f'Stirrups : provide  D{link} {spacing}mm c/c value {check_for_links()}')
        return link, spacing, check_for_links()
    link_diameter, link_spacing, link_value = links()
    tens_num_bars, tens_diameter, tens_area = tension_reinforcement()
    comp_num_bars, comp_diameter, comp_area = compression_reinforcement()

    return {'comp_num_bars':comp_num_bars,
            'comp_diameter': comp_diameter,
             'comp_area':comp_area,
            'tens_num_bars': tens_num_bars,
              'tens_diameter': tens_diameter, 
               'tens_area':tens_area, 
               'link_diameter':link_diameter, 
              'link_spacing': link_spacing,
                  'link_value':  link_value}
 
#, ,,, tens_diameter, , , , = design_beam(L=9, h=370, b=230, fcu=35, fy=500, fyv=500, cover=40, comp=16, tens=25, link=8, Gk=4, Qk=5)