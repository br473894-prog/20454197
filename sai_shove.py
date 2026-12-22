"""SHOVE FINISHER. Dirsegiyle vurur; rakip ayakta geri kayar. Finisher (basit): dimdik kalir, sonra kalas gibi arkaya devrilir."""
from sade import *  # noqa: F401,F403

P, DUR, DEV, END = 20, 40, 58, 92
KX = -130


def scene(rakip=bitkin):
    K, V = dur(BLACK, KX), rakip(56)
    k, v = K.k, V.k
    K.hold(5, "x", "h", "lean", "chest", "neck", "rh", "lh", "tw")
    K.step("lf", 6, 12, KX + 76, lift=8)
    K.step("rf", 10, 16, KX + 44, lift=6)
    # ---- dirsek: kol gogse kapanir, dirsek arkadan one savrulur
    k(12, x=KX + 40, h=91, lean=0, chest=-2, neck=4, rh=(8, -24, 0), lh=(26, -30, 0))
    k(P - 3, x=KX + 52, h=86, lean=-3, chest=-5, neck=8, rh=(7, -21, 0), lh=(30, -26, 0))
    k(P - 1.4, rh=(17, -4, 0))
    k(P - .6, rh=(10, 9, 0))
    k(P, x=KX + 90, h=84, lean=19, chest=11, neck=-16, rh=(1, 13, 0), lh=(-14, -46, 0))
    K.hold(P - 3, "lf", "rf")
    K.step("lf", P - 3, P - 1, KX + 134, lift=7)
    K.step("rf", P - 2, P + 1, KX + 48, lift=4)
    k(P + 3, x=KX + 95, lean=22, rh=(0, 13, 0))
    k(P + 16, x=KX + 94, h=84, lean=20, chest=11, neck=-16, rh=(1, 13, 0), lh=(-14, -46, 0))
    k(P + 21, x=KX + 99, h=92, lean=9, chest=8, neck=-4, rh=(22, -14, 0))
    k(P + 27, x=KX + 104, h=97, lean=2, chest=6, neck=3, rh=(9, -71, 0), lh=(3, -73, 0))
    K.hold(P + 16, "rf")
    K.step("rf", P + 17, P + 25, KX + 94, lift=7)
    k(P + 27, lf=(KX + 124, 0, 0))
    # ---- rakip: topuklari yere saplanmis geri kayar, durunca one savrulup toparlanir
    V.hold(P, "x", "h", "rf", "lf", "rh", "lh", "lean", "chest", "neck")
    v(P + 2, x=96, h=84, lean=26, chest=24, neck=14, rh=(64, -6, 0), lh=(66, -18, 0), rf=(136, 0, 0), lf=(84, 0, 0))
    v(DUR - 7, x=290, h=80, lean=24, chest=18, neck=2, rh=(58, 0, 0), lh=(62, -16, 0), rf=(324, 0, 0), lf=(270, 0, 0))
    v(DUR, x=322, h=82, lean=10, chest=8, neck=-8, rh=(40, -30, 0), lh=(46, -30, 0), rf=(352, 0, 0), lf=(298, 0, 0))
    v(DUR + 5, x=325, h=88, lean=12, chest=8, neck=2, rh=(26, -50, 0), lh=(34, -44, 0))
    v(DUR + 12, x=329, h=99, lean=0, chest=0, neck=0, rh=(3, -77, 0), lh=(1, -77, 0), rf=(334, 0, 0), lf=(324, 0, 0))
    V.hold(DEV, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf", "pitch", "air")
    v(DEV + .01, air=1, ra=(5, -99, 0), la=(-5, -99, 0))
    n = 11
    for q in range(1, n + 1):                                  # topuk etrafinda devrilme
        a = 90 * (q / n) ** 2.3
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        v(DEV + q, "l", x=329 + 99 * s, h=max(9, 99 * c), pitch=-a)
    v(DEV + n + 3, h=20, pitch=-92)
    v(DEV + n + 6, h=9, pitch=-90)
    v(DEV + n + 8, h=12)
    v(DEV + n + 10, h=9)
    return K, V


def frames():
    K, V = scene()

    def once(dr, t, i, tl):
        if P + 1 <= t < DUR + 14:                              # topuk izi
            for f in ("rf", "lf"):
                x = V.vec(f, t)[0]
                x0 = max(100 if f == "lf" else 136, V.vec(f, max(P, t - 9))[0]) if t < DUR else x - 90 * max(0, 1 - (t - DUR) / 14)
                if x - x0 > 4:
                    dr.seg((x0, 15, 0), (x, 15, 0), 1, CIZ, wb=5, parts=4)
        if DEV + 11 <= t < DEV + 14:
            dr.scuff(330, 3, 4, -1, size=1.4)
            dr.scuff(560, 5, 4, 1, size=1.4)
        if P + 2 <= t < DUR - 1:
            x = V.vec("rf", t)[0]
            dr.scuff(x - 40, i, 3, -1, size=1.2)
            dr.iz(V.v("x", t) - 46, -150, 130, 4, i // 2, 1, 5)
    wind = lambda t: (-34, 0, 0) if P - 2 <= t < P + 6 else (0, 0, 0)
    return cek(K, V, END, "SHOVE FINISHER", lambda t: (84 + 150 * smooth(P + 3, DUR + 6, t), -128, 1.2), [(P, 2)], wind, None, [(P, lambda t: K.pose(P)["er"], 56, 0, 8), (DEV + 11, lambda t: (490, 6, 0), 1, -math.pi / 2, 7)], once=once)
