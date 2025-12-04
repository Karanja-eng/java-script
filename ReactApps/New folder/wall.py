import math
import pandas as pd


class RetainingWall:
    def __init__(
        self,
        Uws,
        u,
        theta,
        BearingP,
        fcu,
        fy,
        C_wall,
        C_base,
        bw,
        h,
        hb,
        bs,
        bah,
        wall_primary,
        wall_secondary,
        spacing_csv_path,
    ):
        self.Uws = Uws
        self.u = u
        self.theta = theta
        self.BearingP = BearingP
        self.fcu = fcu
        self.fy = fy
        self.C_wall = C_wall
        self.C_base = C_base
        self.bw = bw
        self.h = h
        self.hb = hb
        self.bs = bs
        self.bah = bah
        self.wall_primary = wall_primary
        self.wall_secondary = wall_secondary
        self.spacing_csv_path = spacing_csv_path

        self.Uwc = 24
        self.H = h + hb
        self.bb = bs + bah + bw

    def sin_deg(self, angle_deg):
        return math.sin(math.radians(angle_deg))

    def calc_ka(self):
        return (1 - self.sin_deg(self.theta)) / (1 + self.sin_deg(self.theta))

    def design(self):
        ka = self.calc_ka()
        pa = ka * self.Uws * self.H
        Fa = 0.5 * pa * self.H

        WOW = self.bw * self.h * self.Uwc
        WOB = self.bb * self.hb * self.Uwc
        WOS = self.bs * self.h * self.Uws
        TVF = WOW + WOB + WOS
        Ff = self.u * TVF
        FOS_sliding = Ff / Fa

        M_over = Fa * self.H / 3
        M_res = (WOW * 0.9) + (WOB * 2) + (WOS * 2.55)
        FOS_overturning = M_res / M_over

        l_arm_WOW = (self.bb / 2) - (self.bah + (self.bw / 2))
        l_arm_WOS = (self.bs / 2) - (self.bah + (self.bw / 2))
        M_base = (Fa * self.H / 3) + (WOW * l_arm_WOW) - (WOS * l_arm_WOS)
        y = M_base / TVF

        middle_third_ok = y < self.bb / 6

        Ptoe = (TVF / self.bb) + (6 * M_base / (self.bb**2))
        Pheel = (TVF / self.bb) - (6 * M_base / (self.bb**2))

        HF_stem = 0.5 * ka * self.Uws * (self.h**2)
        DM_Bwall = 1.4 * HF_stem * self.h / 3
        dw = (self.hb * 1000) - self.C_wall - (self.wall_primary / 2)
        Mu = 0.156 * self.fcu * 1000 * (dw**2) * 1e-6
        comp = Mu > DM_Bwall

        ps = WOS * 1.4
        p1 = Ptoe * 1.4
        p2 = Pheel * 1.4
        p3 = p2 + ((self.bs * (p1 - p2)) / 4)
        Mc = (
            (ps * self.bs / 2)
            + (self.bs * WOB * 1.4 * 1.45 / 4)
            - (p2 * self.bs**2 / 2)
            - ((p3 - p2) * self.bs**2 / 6)
        )
        Mb = ((p1 * self.bah**2) / 2) - ((self.bah * WOB * 1.4 * self.bah) / 8)
        db = (self.hb * 1000) - self.C_base - (self.wall_primary / 2)

        area_top, spacing_top, dia_top, area_bottom, spacing_bottom, dia_bottom = (
            self.spacing_of_bars(db, Mc, Mb)
        )

        return {
            "ka": ka,
            "pa": pa,
            "Fa": Fa,
            "TVF": TVF,
            "FOS_sliding": FOS_sliding,
            "FOS_sliding_status": "Safe" if FOS_sliding > 1.5 else "Unsafe",
            "FOS_overturning": FOS_overturning,
            "FOS_overturning_status": "Safe" if FOS_overturning > 2 else "Unsafe",
            "eccentricity_y": y,
            "middle_third": middle_third_ok,
            "Ptoe": Ptoe,
            "Pheel": Pheel,
            "HF_stem": HF_stem,
            "DM_Bwall": DM_Bwall,
            "Mu": Mu,
            "compression_required": comp,
            "effective_depth_base": db,
            "top_reinforcement": {
                "area": area_top,
                "spacing": spacing_top,
                "diameter": dia_top,
            },
            "bottom_reinforcement": {
                "area": area_bottom,
                "spacing": spacing_bottom,
                "diameter": dia_bottom,
            },
        }

    def spacing_of_bars(self, effective_depth, Mc, Mb):
        k = (Mc * 1e6) / (self.fcu * 1000 * (effective_depth**2))
        zd = 0.5 + ((0.25 - (k / 0.9)) ** 0.5)
        Z = min(0.95, zd) * effective_depth

        Spacing = pd.read_csv(self.spacing_csv_path)
        Spacing.index = [int(i) for i in Spacing.index]

        def number_of_bars(area, dia):
            for spacing in reversed(Spacing.columns):
                a = Spacing.at[dia, spacing]
                if a >= area:
                    return a, int(spacing), dia
            raise ValueError("Bar spacing not found for required area.")

        As = (Mc * 1e6) / (0.87 * self.fy * Z)
        area_top, spacing_top, dia_top = number_of_bars(As, self.wall_primary)

        Asmin = (0.13 * 1000 * (self.bw * 1000)) / 100
        area_S_B = (Mb * As) / Mc
        area_S_B = max(Asmin, area_S_B)
        area_bottom, spacing_bottom, dia_bottom = number_of_bars(
            area_S_B, self.wall_secondary
        )

        return area_top, spacing_top, dia_top, area_bottom, spacing_bottom, dia_bottom
