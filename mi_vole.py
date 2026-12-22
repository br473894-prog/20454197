"""MKR + I.G 2: VOLLEY. MKR aparkatla rakibi I.G'ye atar, I.G havada tekmeyle geri yollar, MKR kolunu uzatip durdurur."""
from ikili import *  # noqa: F401,F403

A, B, C_, L, END = 20, 38, 49, 58, 100


def scene():
    K, G, V = mkr(-170), ig(352), gard(20)
    k, g, v = K.k, G.k, V.k
    # ---- MKR: coker, aparkat
    K.hold(4, *POZ)
    K.step("lf", 4, 10, -56, lift=9)
    K.step("rf", 8, 15, -100, lift=6)
    k(10, x=-112, h=82, lean=12, chest=8, neck=-8, rh=(0, -66, 0), lh=(30, -34, 0))
    k(A - 3, x=-80, h=58, lean=22, chest=12, neck=-18, rh=(-16, -74, 0), lh=(34, -24, 0))
    k(A, x=-60, h=86, lean=10, chest=4, neck=-12, lh=(-12, -48, 0))
    k(A, "hit", rh=(32, 6, 0))
    k(A + 2, h=95, lean=3, chest=-4, neck=-12, rh=(26, 72, 0), lh=(-12, -58, 0))
    k(A + 8, x=-60, h=95, lean=3, chest=-3, neck=-14)
    # ---- MKR: bir adim geri, kolunu yana acar
    K.hold(A + 9, "rf", "lf")
    k(A + 17, x=-104, h=93, lean=2, chest=6, neck=-4, rh=(34, -30, 0), lh=(16, -58, 0))
    K.step("rf", A + 10, A + 16, -134, lift=6)
    K.step("lf", A + 14, A + 20, -72, lift=6)
    k(C_ - 6, x=-108, h=91, lean=-2, chest=2, neck=2, rh=(-6, -46, 0), lh=(18, -56, 0))
    k(C_ - 1, x=-98, h=90, lean=8, chest=8, neck=-8)
    k(C_ - 1, "hit", rh=(77, 6, 0))
    k(C_ + 3, x=-104, h=89, lean=1, chest=4, neck=-2, rh=(74, 14, 0))
    k(C_ + 9, x=-100, h=90, lean=6, chest=8, neck=-6, rh=(76, 0, 0))
    K.hold(C_ + 10, "rf", "lf")
    K.step("rf", C_ + 11, C_ + 17, -206, lift=7)
    K.step("lf", C_ + 15, C_ + 21, -160, lift=7)
    k(C_ + 22, x=-182, h=94, lean=7, chest=12, neck=10, rh=(16, -58, 0), lh=(24, -52, 0))    # geri cekilip asagi bakar
    # ---- I.G: bekler, dizini ceker, yuksek tekme
    G.hold(A - 2, *POZ)
    g(A + 6, neck=-14, chest=2)
    G.step("lf", B - 13, B - 7, 344, lift=7)
    G.hold(B - 10, "rf")
    g(B - 8, x=356, h=93, lean=-3, chest=-3, neck=-2, rh=(22, -40, 0), lh=(30, -30, 0), rf=(362, -42, 0))
    g(B - 4, x=358, h=97, lean=-14, chest=-4, neck=8, rf=(316, -92, 0))
    g(B - 2, rf=(314, -94, 0), lean=-15)
    g(B, x=344, h=98, lean=-30, chest=-8, neck=26, rh=(-26, -48, 0), lh=(36, -40, 0))
    g(B, "hit", rf=(262, -148, 0))
    g(B + 3, rf=(258, -150, 0), lean=-29)
    g(B + 9, x=350, h=95, lean=-8, chest=0, neck=6, rf=(318, -54, 0), rh=(4, -56, 0), lh=(26, -46, 0))
    g(B + 16, x=356, h=95, lean=3, chest=5, neck=0, rf=(380, 0, 0))
    g(B + 25, x=356, h=95, lean=3, chest=5, neck=2, rh=(12, -62, 0), lh=(18, -60, 0))
    # ---- rakip: top gibi gider gelir
    V.hold(A, *POZ, "pitch", "air")
    v(A + .5, air=1)
    v(A + 2, x=34, h=140, lean=-6, chest=-16, neck=-40, pitch=-14, rh=(20, -70, 0), lh=(30, -64, 0), ra=(4, -96, 0), la=(16, -92, 0))
    yay(V, A + 2, B, 202, 140, 268)
    v(A + 10, pitch=-60, lean=8, chest=8, neck=6, rh=(50, 40, 0), lh=(58, 20, 0), ra=(40, -80, 0), la=(56, -62, 0))
    v(B, pitch=-104, lean=6, chest=6, neck=4, rh=(46, 46, 0), lh=(56, 26, 0), ra=(38, -80, 0), la=(54, -64, 0))
    v(B + 1, pitch=-100, lean=-22, chest=-24, neck=-26)
    yay(V, B + 1, C_, -14, 92, 158)
    v(B + 5, pitch=-60, lean=-10, chest=-10, neck=-10, rh=(24, 60, 0), lh=(40, 50, 0), ra=(-10, -92, 0), la=(6, -90, 0))
    v(C_, pitch=-6, lean=4, chest=4, neck=4, rh=(-34, 40, 0), lh=(-20, 58, 0), ra=(-26, -88, 0), la=(-12, -92, 0))
    v(C_ + 3, x=-52, h=122, pitch=-62, lean=14, chest=12, neck=26, rh=(40, 50, 0), lh=(50, 36, 0), ra=(20, -92, 0), la=(36, -84, 0))
    v(C_ + 5, h=118, pitch=-82, x=-54)
    dus(V, L, -50, 8)
    V.hold(L + 16, "neck", "chest", "lh")
    v(L + 23, neck=52, chest=16, lh=(30, -56, 0))
    v(L + 28, neck=50, chest=15)
    v(L + 33, neck=14, chest=3, lh=(10, -74, 0))
    K.touch(A, A + .6, "rh", lambda t: add(V.pose(A)["head"], (-5, 25, 0)), 1.4)
    G.touch(B, B + .8, "rf", lambda t: add(V.pose(B)["chest"], (6, 14, 0)), 2)
    K.touch(C_, C_ + .6, "rh", lambda t: add(V.pose(C_)["chest"], (-14, -4, 0)), 2.5)
    return K, G, V


def frames():
    K, G, V = scene()

    def ek(dr, t, i, tl):
        a = t - A - 1
        if 0 <= a < 5:
            r = random.Random(A)
            for q in range(5):
                y = -190 - 36 * a * r.uniform(.7, 1.2)
                dr.needle(dr.cam.scr((-10 + 17 * q, y, 0)), dr.cam.scr((-4 + 20 * q, y - r.uniform(50, 100), 0)), r.uniform(4, 7) * (1 - a / 5), BLACK, 6, 1, .6)
        if B + 2 <= t < C_ - 1:
            dr.iz(V.v("x", t) + 80, -V.v("h", t) - 10, 130, 5, i // 2, -1, 6)
        if L <= t < L + 4:
            dr.scuff(-10, 3, 5, 1, size=1.5)
            dr.scuff(-70, 4, 4, -1, size=1.4)
    return sahne([G, K, V], END, "VOLLEY", lambda t: (84, -146, 1.06), [(A, 2), (B, 3), (C_, 2)], ek=ek,
                 hits=[(A, lambda t: K.pose(A)["hr"], 64, -math.pi / 2, 9), (B, lambda t: G.pose(B)["fr"], 76, math.pi, 12), (C_, lambda t: K.pose(C_)["hr"], 56, 0, 8), (L, lambda t: (-20, 6, 0), 1, 0, 7)])
