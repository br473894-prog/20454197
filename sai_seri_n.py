"""Saitama 3: CONSECUTIVE PUNCHES. Oldugu yerde seri yumruk, sonda tek dolu vurus; rakip geri geri tokezleyip kicustu duser."""
import sai_seri as f
from sade import *  # noqa: F401,F403

S0, S1, F, KX = f.S0, 50, 60, f.KX
OT, END = F + 17, F + 52


def scene():
    K, V = f.scene(S1, F, gard)
    v = V.k
    kirp(V, F)
    v(F + 2, x=106, h=88, lean=8, chest=14, neck=22, rh=(58, -14, 0), lh=(62, -24, 0))
    v(F + 6, x=138, h=88, lean=-8, chest=-6, neck=4, rh=(44, 34, 0), lh=(20, 60, 0))
    v(F + 10, x=186, h=89, lean=-12, chest=-8, neck=10, rh=(-10, 70, 0), lh=(56, 20, 0))
    v(F + 14, x=236, h=89, lean=-12, chest=-8, neck=12, rh=(52, 34, 0), lh=(4, 70, 0))
    v(OT, x=262, h=86, lean=-12, chest=-6, neck=14, rh=(20, 66, 0), lh=(54, 30, 0))
    V.step("rf", F + 1, F + 5, 184, lift=9)
    V.step("lf", F + 3, F + 8, 208, lift=10)
    V.step("rf", F + 8, F + 13, 274, lift=10)
    V.step("lf", F + 12, F + 17, 246, lift=8)
    otur(V, OT, 7, 292, True)
    return K, V


def frames():
    K, V = scene()

    def ek(dr, t, i, tl):
        if S0 <= t < S1 + 1:
            f.kollar2(dr, K, V, t, i)
        if OT + 7 <= t < OT + 11:
            dr.scuff(310, 3, 4, 1, size=1.4)
            dr.scuff(280, 4, 3, -1, size=1.2)
    wind = lambda t: (-13, -5, 0) if S0 <= t < S1 else ((-40 * math.exp(-(t - F) / 8), 1, 0) if F - 1 <= t < F + 24 else (0, 0, 0))
    return cek(K, V, END, "CONSECUTIVE PUNCHES", lambda t: (30 + 80 * smooth(F + 2, OT + 6, t), -128, 1.2), [(F, 3)], wind, None,
               [(F, lambda t: K.pose(F)["hr"], 70, 0, 10), (OT + 7, lambda t: (300, 6, 0), 1, 0, 5)], ek)
