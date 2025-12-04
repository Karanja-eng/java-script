# core/engine/stairs.py

import math
from .datasets import get_bar_spacing


class StairDesigner:
    def __init__(self, fcu, fy, finishes, Qk, th, ris, cvr, l, bar):
        self.fcu = fcu
        self.fy = fy
        self.finishes = finishes
        self.Qk = Qk
        self.th = th
        self.ris = ris
        self.cvr = cvr
        self.l = l
        self.bar = bar

    def design(self):
        UW = 24
        theta = math.atan(self.ris / self.th)
        y = 150 / math.cos(theta)

        waist = (y / 1000) * UW
        step = 0.5 * (self.ris / 1000) * (self.th / 1000) * (10 / 3) * UW
        Gk = waist + step + self.finishes
        W = 1.4 * Gk + 1.6 * self.Qk
        m = (W * self.l**2) / 8

        d = self.ris - self.bar / 2 - self.cvr
        mu = (m * 10**3) / (0.156 * self.fcu * 1000 * 1e-6 * d**2)

        k = (m * 1e6) / (self.fcu * 1000 * d**2)
        zd = 0.5 + ((0.25 - (k / 0.9)) ** 0.5)
        Z = 0.95 * d if zd > 0.95 else zd * d

        As = (m * 1e6) / (0.87 * self.fy * Z)
        spacing, area = get_bar_spacing(As, self.bar)

        return {"bar_spacing": spacing, "area_used": area, "bar_diameter": self.bar}
