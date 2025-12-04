def design_column(fy, fcu, Gk, Qk, width, depth):
    Ag = width * depth
    import numpy as np
    import pandas as pd

    N = (1.4 * Gk) + (1.6 * Qk)
    N1 = 0.4 * fcu * Ag
    Asc = ((N * (10**3)) - (N1)) / ((0.75 * fy) - (0.4 * fcu))
    print(Asc)

    bars = pd.read_csv(
        "C:/Users/HP/Documents/programming/Java script/ReactApps/Milen2/src/Backend/calculations/area of group of reinforcement.csv"
    )
    bars.index = [6, 8, 10, 12, 16, 20, 25, 32, 40]
    bars = bars[["4", "6", "8"]]

    def number_of_bars():
        for diameter in bars.index:
            if diameter >= 12:
                for num_bars in bars.columns:
                    area = bars.at[diameter, num_bars]
                    if area >= Asc:
                        return num_bars, diameter, area

    num_bars, diameter, area = number_of_bars()

    def diameter_links():
        x = diameter / 4
        y = 6
        if x > y:
            x = x
        else:
            x = y
        return x

    diam = diameter_links()

    def spacing_links():
        a = 12 * diameter
        b = width
        if a < b:
            b = a
        else:
            b = width
        return b

    spacing = spacing_links()
    return num_bars, diameter, area, spacing, diam
