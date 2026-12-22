"""MKR + I.G FINISHER 2: CROSS CUT. Iki yandan ayni anda atilip rakibin icinden capraz gecerler; bir an sessizlik; ust yarisi kayar."""
from ikili import *  # noqa: F401,F403

P, KES, KAY, DUS, END = 34, 46, 58, 76, 112
CX, CY = -2, -112                                              # kesik noktasi


def scene():
    K = mkr(-300, "t", sx=24, sy=-16, sa=128, yan=-1, sl=-34)
    G = ig(300, "g", sx=32, sy=-68, sa=90, sl=-34)
    V = bitkin(0)
    v = V.k
    for F, s in ((K, 1), (G, -1)):
        f, w = F.k, (lambda a, s=s: a if s > 0 else 180 - a)   # I.G icin aynalanmis dunya acisi
        F.hold(4, *POZ, "sx", "sy", "sa", "iki")
        F.step("rf", 6, 13, -s * 356, lift=7)
        f(11, x=-s * 306, h=84, lean=10, chest=8, neck=-10, sa=w(150), sy=-4, sx=6, yan=0)
        f(21, x=-s * 312, h=64, lean=32, chest=16, neck=-34, sa=w(176), sx=-14, sy=-22, iki=1, yan=1)
        f(P - 4, x=-s * 316, h=60, lean=35, chest=17, neck=-37, sa=w(172), sx=-18, sy=-22)
        F.hold(P - 4, "rf", "lf", "air")
        f(P - 3.5, air=1)
        f(P - 3, x=-s * 262, h=66, lean=42, chest=14, neck=-40, sa=w(164), sy=-6, ra=(-72, -56, 0), la=(40, -62, 0))
        f(P, "l", x=-s * 8, h=70)
        f(P, sa=w(80), sx=16, sy=22, lean=40, ra=(-40, -66, 0), la=(-10, -70, 0))
        f(P + 2, "l", x=s * 172, h=64)
        f(P + 2, sa=w(8), sx=36, sy=-6, lean=30, ra=(-66, -58, 0), la=(46, -58, 0))
        f(P + 3, x=s * 192, h=60, ra=(-66, -60, 0), la=(48, -60, 0))
        f(P + 3, rf=(s * 130, 0, 0), lf=(s * 240, 0, 0), air=1)
        f(P + 3.01, air=0)
        f(P + 9, x=s * 214, h=58, lean=26, chest=12, neck=-22, sa=w(24), sx=36, sy=2, rf=(s * 156, 0, 0), lf=(s * 266, 0, 0))
        f(DUS - 2, x=s * 215, h=58, lean=26, chest=12, neck=-22, sa=w(22), sx=36, sy=2)
        F.hold(DUS - 2, "rf", "lf", "iki")
        F.step("rf", DUS + 2, DUS + 11, s * 206, lift=7)
        F.step("lf", DUS + 8, DUS + 14, s * 252, lift=5)
        f(DUS + 14, x=s * 229, h=94, lean=6, chest=9, neck=-4, iki=0)
    K.k(DUS - 2, yan=1)
    K.k(DUS + 14, yan=-1, sa=128, sx=24, sy=-16, lh=(24, -52, 0))
    G.k(DUS + 14, sa=90, sx=32, sy=-68, lh=(10, -64, 0))
    # ---- rakip: gectikleri an ruzgarla hafif savrulur, sonra dondugu yerde kalir
    v(16, neck=4)
    V.hold(P, *POZ)
    v(P + 2, lean=9, neck=4, rh=(12, -56, 0))
    v(P + 9, lean=11, chest=12, neck=10, rh=(17, -50, 0), h=88)
    return K, G, V


def ust(t):
    """Ust yarinin kaymasi: (dx, dy, aci). Once kesik boyunca agir agir, sonra devrilip duser."""
    if t < KAY:
        return 0, 0, 0
    d = 24 * smooth(KAY, KAY + 10, t) ** 1.5
    x, y, a = -.84 * d, .54 * d, 0
    if t > KAY + 8:
        u = min(1, (t - KAY - 8) / (DUS - KAY - 8))
        x += -16 * u
        a = -math.radians(76 * u ** 1.6)
        y += (-CY - 11 - 13) * u ** 2.2
        if t > DUS:
            e = t - DUS
            y -= 9 * math.sin(math.pi * e / 5) if e < 5 else 0
            a -= math.radians(5 * min(1, e / 5))
    return x, y, a


def frames():
    K, G, V = scene()
    L = bitkin(0)                                              # alt yari: ayakta kalir, dizleri cozulur
    V.hold(P + 9, *POZ)
    for n in POZ:
        for m in ([n + "_" + a for a in VEC_[n]] if n in VEC_ else [n]):
            L.ch[m] = list(V.ch[m])
    V.hold(KAY + 6, "rh", "lh", "chest", "neck", "lean")          # ust yari duserken kollar one uzanir
    V.k(DUS, rh=(-2, 74, 0), lh=(10, 70, 0), chest=3, neck=0)
    L.hold(DUS + 3, "h", "x", "rf", "lf")
    L.k(DUS + 11, h=50, x=6, rf=(48, 0, 0), lf=(40, 0, 0))
    L.k(DUS + 13, h=52)
    L.k(DUS + 20, h=26, x=22)

    def yari(dr, t):
        c = dr.mono[0] if dr.mono else DUM
        R = L.pose(t)
        q = lerp(R["hip"], R["belly"], .72)
        for n in "lr":
            dr.seg(R["p" + n], R["k" + n], 14, c)
            dr.seg(R["k" + n], R["f" + n], 14, c)
        dr.seg(R["hip"], q, 14, c)
        x, y, a = ust(t)
        U = dondur(V.pose(t), (CX, CY), a)
        U = kaydir(U, (x, y, 0))
        for n in "lr":
            dr.seg(U["s" + n], U["e" + n], 14, c)
            dr.seg(U["e" + n], U["h" + n], 14, c)
        dr.seg(lerp(U["belly"], U["chest"], .1), U["chest"], 14, c)
        dr.seg(U["chest"], lerp(U["chest"], U["head"], .7), 14, c)
        dr.seg(U["head"], add(U["head"], (.01, 0, 0)), 40, c)

    def ciz(dr, t):
        if dr.mono:                                            # siyah-beyaz: yalniz rakip ve X
            dr.foe(V.pose(P))
            ink, inv = dr.mono
            for s in (1, -1):
                X = [(-s * 330, 30, 0), (-s * 120, -50, 0), (0, CY, 0), (s * 130, -180, 0), (s * 350, -290, 0)]
                dr.yol(X, (2, 22, 34, 22, 2), inv)
                dr.yol(X, (1, 12, 20, 12, 1), ink)
            return
        if t < KES:
            dr.foe(V.pose(t))
        else:
            yari(dr, t)
        dr.er(G, t)
        dr.er(K, t)

    def ek(dr, t, i, tl):
        e = t - P
        if 0 < e < 5:                                          # X izi, 4 karede incelir
            k = 1 - e / 5
            for s, c in ((-1, IGB), (1, BLACK)):
                X = [(-s * 300, 20, 0), (-s * 110, -54, 0), (0, CY, 0), (s * 120, -176, 0), (s * 320, -270, 0)]
                dr.yol(X, (1, 12 * k, 20 * k, 12 * k, 1), c)
        if P - 3 <= t < P + 5:
            for F, s, c in ((K, 1, BLACK), (G, -1, IGB)):
                dr.iz(F.v("x", t) - s * 50, -90, 200, 5, int(t) + (3 if s > 0 else 9), s, 6, 60, c)
        if P + 3 <= t < P + 9:
            for F, s in ((K, 1), (G, -1)):
                dr.scuff(F.vec("lf", t)[0] - s * 20, i, 4, -s, size=1.4)
        if KES <= t < KAY:                                     # kesik: ince beyaz cizgi belirir
            u = min(1, (t - KES) / 3)
            c = L.pose(t)["belly"]
            dr.seg((c[0] + 13, c[1] + 1, 0), (c[0] + 13 - 25 * u, c[1] + 1 + 16 * u, 0), 3.2, WHITE)
        if DUS <= t < DUS + 4:
            dr.scuff(-110, 3, 4, -1, size=1.4)
    return sahne([], END, "CROSS CUT FINISHER", lambda t: (0, -146, 1.0), [(P, 3)], (P, 3), ciz=ciz, ek=ek,
                 hits=[(P, lambda t: (0, CY, 0), 1, 0, 14), (DUS, lambda t: (-80, 6, 0), 1, 0, 6)])


VEC_ = {"rh": "fus", "lh": "fus", "rf": "xyz", "lf": "xyz"}
