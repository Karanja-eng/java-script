Uws = 19
theta = 30
BearingP = 120
u = 0.4
Uwc=24
fcu = 35
fy = 500
C_wall = 35
C_base = 50
bw =0.4 #breadth of wall
h= 5 #height of wall
 

hb = 0.4 #height of base
 #total Height
bs = 2.9 #breadth of soil
bah = 0.7 #breadth of toe
 #breadth of base
wall_primary =20
wall_secondary = 12
def design_wall(Uws, u, theta,BearingP, Uwc,fcu, 
                fy, C_wall, C_base,bw, h , hb, bs, bah, wall_primary, wall_secondary):
    import math
    H = h + hb
    baw = bw
    bas = bs
    bb =bs + bah + bw
    def sin_degrees(theta):
        return math.sin(math.radians(theta))
    ka = (1 - sin_degrees(theta))/(1 + sin_degrees(theta))
    print(f'Ka is {ka}')
    pa = ka * Uws * H
    print(f'active pressure Pa is {pa}KNm^-2')
    Fa = 0.5 * pa * H
    print(f'Horizontal pressure on wall is  {Fa}KN')
    WOW = bw * h * Uwc
    WOB = bb * hb * Uwc
    WOS = bs * h * Uws
    TVF = WOW + WOB + WOS
    print(f'weight of wall : {WOW}KN')
    print(f'weight of base : {WOB}KN')
    print(f'weight of soil : {WOS}KN')
    print(f'Total vertical force : {TVF}KN')
    Ff = u * TVF
    print(f'Friction force is {Ff}')
    FOS_sliding = Ff/Fa
    print(f'Factor of safety against sliding : {FOS_sliding}')
    if FOS_sliding > 1.5:
        print("Wall is safe from sliding")
    else:
        print('Wall is vulnarable to sliding. Reconsider design')
    M_over = Fa * H / 3
    M_res = (WOW * (0.9))+ (WOB * (2)) + (WOS *(2.55))
    FOS_overturning = M_res/M_over
    print(f'resisting moment : {M_res}')
    print(f'Overturning moment : {M_over} KNm')
    print(f'Factor of safety against overturning : {FOS_overturning}')

    if FOS_overturning > 2:
        print('Wall is safe from overurning')
    else:
        print('Wall is vulnarable to overturning. Reconsider design')
    l_arm_WOW = (bb/2) - (bah +(baw/2))

    L_arm_WOS = (bas/2) - (bah +(baw/2))
    M_base = (Fa * H/3) + (WOW * l_arm_WOW) - (WOS * L_arm_WOS)
    y = M_base/TVF
    if y < bb/6:
        print('load eccentricity lies within the middle third tension unlikely to occur')
    else :
        print ('Tension is likely to occur in wall. Re design the wall')

    print(f"lever arm of weight of soil about centerline of base : {L_arm_WOS}m")
    print(f"lever arm of weight of wall about centerline of base : {l_arm_WOW}m")
    print(f'Moment about centreline of base : {M_base}KNm')
    Ptoe = (TVF/bb) + (6 * M_base/(bb**2))
    Pheel = (TVF/bb) - (6 * M_base/(bb**2))
    print(f'Max ground presssure is at Toe and is {Ptoe}')
    print(f' ground presssure  at Hell and is {Pheel}')

    if Ptoe < BearingP:
        print(f'maximum ground bearing pressure at toe: {Ptoe} < allowable Ground bearing pressure {BearingP}. Design is okay')
    else:
        print(f'max ground bearing pressure{Ptoe} > allowable bearing presure {BearingP} re consider design')
    HF_stem = 0.5 * ka * Uws * (h**2)
    DM_Bwall = 1.4 * HF_stem * h / 3
    print(f'design moment at base of wall :{DM_Bwall}')
    print(f'Horizontal force on stem of wall : {HF_stem}KNm^-1')
    dw = (hb*1000) - C_wall - (wall_primary/2)
    print(f'effective depth of reinforcement in wall is {dw}mm')
    Mu = 0.156 * fcu * 1000 * (dw**2) * (10**-6)
    print(f'Ultimate moment is {Mu}KNm')
    if Mu > DM_Bwall:
        print('Compression reinforcement is required')
    else:
        print('No compression reinforcement required')
    Mu = 0.156 * fcu * 1000 * (dw**2) * (10**-6)
    print(f'Ultimate moment is {Mu}KNm')
    if Mu > DM_Bwall:
        print('Compression reinforcement is required')
    else:
        print('No compression reinforcement required')
    ps = WOS * (1.4)
    p1 = Ptoe * 1.4
    p2 = Pheel * 1.4 
    p3 = p2 + ((bas*(p1-p2))/4)
    Mc = (ps*bas/2)+(bas * WOB * 1.4 * 1.45 / 4)-(p2 * (bas**2)/2)-((p3-p2)* (bas**2) /(2*3))
    print(f'Design moment at base : {Mc}')
    Mb = ((p1 * (bah**2))/2) -((bah * WOB *1.4 * bah)/(4*2))
    print(f'Design moment : {Mb}')
    db = (hb*1000) - C_base - (wall_primary/2)
    print(f'effective depth of reinforcement in base is {db}mm')
    def spacing_of_bars(effective_depth):
        k = (Mc * 10**6)/ (fcu * 1000 * (effective_depth**2))
        zd  = 0.5 + ((0.25-(k/0.9))**(1/2))
        print(f'z/d : {zd}')
        if zd > 0.95:
            Z = 0.95 * effective_depth
            print(f'Z is {Z}')
        elif zd <= 0.95:
            Z = zd * effective_depth
            print(f'Z is {Z}')
        
    
            
        import numpy as np
        import pandas as pd
        Spacing = pd.read_csv('bar areas for various bar spacing.csv')
        Spacing .index = [6,8,10,12,16,20,25,32,40]
        
        
        def number_of_bars(area_of_steel,bar_diameter):
            for diameter in Spacing.index:
                if diameter == bar_diameter:
                    for spacing in reversed(Spacing.columns):
                        area = Spacing.at[diameter,spacing]
                        if area >= area_of_steel :
                            return area,spacing,diameter

        Asmin = (0.13 * 1000 * (bw*1000))/100
        print(f'Minmum area of steel  :{Asmin}mm^2')
        
        As = (Mc * 10**6) / (0.87 * fy * Z)
        print(f'area of steel for Top face : {As}mm^2')
        
        
    
        area, spacing,diameter = number_of_bars(As,wall_primary)
    
        area_S_B = (Mb * As)/ Mc
        if area_S_B < Asmin: 
            area_S_B = Asmin
        else: 
            area_S_B = True
        print(f'Area steel for Bottom face: {area_S_B}')
        area, spacing,diameter = number_of_bars(area_S_B,wall_secondary)
        print(f'provide  D{diameter} {spacing}mm c/c area {area}mm^2 in bottom face (B) of base')
        
    spacing_of_bars(db) 
design_wall(Uws, u, theta,BearingP, Uwc,fcu, 
                fy, C_wall, C_base,bw, h , hb, bs, bah, wall_primary, wall_secondary)