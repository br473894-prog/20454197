"""NORMAL PUNCH FINISHER. Kolunu ceker, bekler, tek yumruk. Finisher (gosterisli): rakip ufuktaki daga kadar ucar, dagi deler."""
from sade import *  # noqa: F401,F403

G, P, U3, D3, SON, END = 14, 32, 37, 51, 74, 112
KX = -150


def scene(rakip=bitkin):
    K, V = dur(BLACK, KX), rakip(66)
    k, v = K.k, V.k
    K.hold(5, "x", "h", "lean", "chest", "neck", "rh", "lh", "tw")
    K.step("lf", 6, 13, KX + 74, lift=9)
    k(G, x=KX + 34, h=88, lean=-4, chest=-6, neck=8, tw=-30, rh=(-14, -32, 0), lh=(36, -26, 0))
    k(P - 3, x=KX + 30, h=85, lean=-7, chest=-8, neck=11, tw=-34, rh=(-20, -34, 0), lh=(40, -22, 0))
    k(P, x=KX + 75, h=84, lean=16, chest=11, neck=-13, tw=34, lh=(-8, -52, 0))
    k(P, "hit", rh=(78, 4, 0))
    K.hold(P - 3, "rf", "lf")
    K.step("lf", P - 3, P - 1, KX + 118, lift=6)
    K.step("rf", P - 2, P + 1, KX + 26, lift=4)
    k(P + 3, x=KX + 78, lean=18)
    k(SON + 10, x=KX + 77, h=84, lean=16, chest=11, neck=-13, tw=34, rh=(77, 3, 0), lh=(-8, -52, 0))
    k(SON + 20, x=KX + 90, h=96, lean=3, chest=6, neck=2, tw=0, rh=(20, -62, 0), lh=(3, -73, 0))
    K.hold(SON + 10, "rf")
    K.step("rf", SON + 11, SON + 19, KX + 80, lift=7)
    k(SON + 25, h=97, rh=(9, -71, 0), lean=2, neck=3)
    V.hold(P, "x", "h", "rf", "lf", "rh", "lh", "lean", "chest", "neck", "pitch", "air")
    v(P + .5, air=1)
    v(P + 1.5, x=130, h=108, lean=34, chest=26, neck=22, rh=(72, 2, 0), lh=(70, -12, 0), ra=(58, -64, 0), la=(66, -52, 0))
    v(P + 6, "l", x=1500, h=150, pitch=-60)
    K.touch(P, P + .6, "rh", lambda t: add(V.pose(P)["chest"], (-11, 2, 0)), 1.5)
    return K, V


def uzak(K, C, t):
    """3B: Saitama'nin arkasindan; rakip ufka ucar, dagi deler."""
    a, b = t - U3, t - D3
    q = shake(b - 1, 16, 12) if b >= 1 else (0, 0)
    dr = Draw(Cam((KX + 176, -160 + 6 * smooth(U3, SON, t), 0), 1.3, -57, 3, 390, -2, kick=q))
    X, Z = 7200, 1000
    rr = dr.cam.r
    at = lambda u, v: dr.cam.scr((X + rr[0] * 2900 * u, 8 - 2700 * v, Z + rr[2] * 2900 * u))
    dr.flat(at(-5, 0), at(3, 0), 4, BLACK)
    dag(dr, at, b)
    c = at(.02, .47)
    if b < 0:
        u = a / (D3 - U3)
        x = 260 + (X - 260) * u ** 1.7
        y = -150 - (2700 * .47 - 158) * u ** 1.5
        z = Z * u
        F = Fig(DUM, x=x, h=-y, z=z, yaw=180, pitch=-30 - 34 * a, air=1, lean=26, chest=20, neck=18, tw=0, rh=(66, 6, 20), lh=(64, -16, -20), ra=(52, -66, 12), la=(62, -52, -14))
        p = dr.cam.scr((x, y, z))
        r = random.Random(int(t))
        for q in range(26):                                    # kacis noktasina kosan cizgiler
            an = math.tau * (q + r.uniform(-.4, .4)) / 26
            r0, r1 = 60 + 330 * (1 - u) * r.uniform(.6, 1.2), 0
            r1 = r0 + r.uniform(90, 300)
            dr.needle((p[0] + r0 * math.cos(an), p[1] + r0 * math.sin(an)), (p[0] + r1 * math.cos(an), p[1] + r1 * math.sin(an)), r.uniform(3, 8), BLACK, 5, 1, .75)
        for m in range(3):                                     # arkasinda kalan basinc yaylari
            g = a - 2 - 2.6 * m
            if 0 <= g < 7:
                xr = 260 + (X - 260) * max(0, (2 + 2.6 * m) / (D3 - U3)) ** 1.7
                for h in range(2):
                    a0 = 1.3 * m + 3.0 * h
                    dr.ring((xr, -190 - 60 * m, Z * max(0, (2 + 2.6 * m) / (D3 - U3))), 120 + (60 + 40 * m) * g, 15 * (1 - g / 7), BLACK, (0, 0, 1), (0, 1, 0), a0, a0 + 2.3, 14, m)
        dr.foe3(F.pose(0, 1))
    else:
        r = random.Random(12)
        for q in range(15):                                    # delikten savrulan kayalar
            an, sp, z = r.uniform(0, math.tau), r.uniform(9, 26), r.uniform(7, 19)
            x, y = c[0] + sp * math.cos(an) * (b + 1), c[1] + sp * math.sin(an) * (b + 1) * .8 + .8 * b * b
            if y < at(0, 0)[1] + 4:
                dr.flat((x, y), (x + z * .5 * math.cos(q + .3 * b), y + z * .5 * math.sin(q + .3 * b)), z, BLACK)
        if b < 5:
            for q in range(18):
                an = math.tau * (q + r.uniform(-.4, .4)) / 18
                r0, r1 = 40 + 46 * b, (120 + 74 * b) * r.uniform(.8, 1.3)
                dr.needle((c[0] + r0 * math.cos(an), c[1] + r0 * math.sin(an)), (c[0] + r1 * math.cos(an), c[1] + r1 * math.sin(an)), 12 * (1 - b / 5), BLACK, 6, 1, .4)
    dr.hero3(uzat(K.pose(t, 1), "r"), C.at(t))
    return make(dr.items)


def frames():
    K, V = scene()

    def ek(dr, t, i, tl):
        a = t - P - 1
        if 0 <= a < 9:                                         # yumrugun onunden kacan hava
            r = random.Random(5)
            for q in range(9):
                u = (q - 4) / 4
                x = 40 + 118 * a * r.uniform(.8, 1.15)
                L = r.uniform(120, 260)
                y = -140 + u * 74 + u * .12 * x
                dr.needle(dr.cam.scr((x, y, 0)), dr.cam.scr((x + L, y + u * .12 * L, 0)), r.uniform(5, 12) * (1 - a / 9), BLACK, 7, 1, .7)
        if 0 <= a < 14:
            dr.scuff(20 + 26 * a, i, 3, 1, size=1.5 * (1 - a / 16))

    def once(dr, t, i, tl):
        at = lambda u, v: dr.cam.scr((262 + 96 * u, 8 - 74 * v, 0))
        dag(dr, at, 9 if t >= SON else -1, w=2.4, n=26)

    def kes(t, i, tl, C):
        if U3 <= t < SON:
            return uzak(K, C, t)

    def wind(t):
        return (-15 * math.exp(-(t - P) / 26), -1, 0) if P <= t < SON + 6 else (0, 0, 0)
    return cek(K, V, END, "NORMAL PUNCH FINISHER", lambda t: (30, -128, 1.2), [(P, 4)], wind, (P, 2), [(P, lambda t: K.pose(P)["hr"], 90, 0, 18)], ek, once, kes)
