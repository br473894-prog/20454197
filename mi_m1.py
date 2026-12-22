"""MKR + I.G 1: M1. Rakip ikisinin arasinda gider gelir: MKR yumruk, I.G yumruk, MKR karina, I.G tekmeyle MKR'nin ustunden ucurur; MKR egilir."""
from ikili import *  # noqa: F401,F403

A, B, C_, D, L, END = 12, 25, 37, 52, 67, 105


def scene():
    K, G, V = mkr(-150), ig(262), gard(40)
    k, g, v = K.k, G.k, V.k
    # ---- MKR: sag yumruk
    K.hold(4, *POZ)
    K.step("lf", 5, 11, -72, lift=9)
    K.step("rf", 8, 13, -136, lift=6)
    k(8, x=-138, h=92, lean=0, chest=4, neck=2, rh=(-14, -34, 0), lh=(28, -28, 0))
    k(A, x=-101, h=89, lean=13, chest=9, neck=-9, lh=(8, -42, 0))
    k(A, "hit", rh=(76, 6, 0))
    k(A + 2, rh=(74, 5, 0), x=-99)
    k(A + 9, x=-116, h=92, lean=6, chest=10, neck=-7, rh=(18, -44, 0), lh=(30, -36, 0))
    # ---- MKR: sol, karina
    K.hold(28, "rf", "lf", *POZ[:7])
    K.step("lf", 28, 34, -36, lift=8)
    K.step("rf", 31, 38, -106, lift=6)
    k(33, x=-100, h=82, lean=6, chest=4, neck=0, lh=(-24, -48, 0), rh=(24, -36, 0))
    k(C_, x=-78, h=77, lean=20, chest=10, neck=-14, rh=(10, -44, 0))
    k(C_, "hit", lh=(66, -26, 0))
    k(C_ + 3, lh=(63, -26, 0), x=-77)
    k(C_ + 10, x=-84, h=82, lean=14, chest=12, neck=-10, rh=(22, -48, 0), lh=(30, -40, 0))
    K.hold(D, "x", "h", "lean", "chest", "neck", "rh", "lh")
    k(D + 4, x=-86, h=44, lean=46, chest=30, neck=4, rh=(18, -42, 0), lh=(30, -34, 0))      # egilir
    k(D + 10, h=46, lean=44)
    k(D + 21, x=-88, h=94, lean=6, chest=11, neck=-7, rh=(14, -60, 0), lh=(24, -54, 0))
    k(D + 13, yaw=0)
    k(D + 20, yaw=180)
    K.step("lf", D + 12, D + 18, -112, lift=8)
    K.step("rf", D + 17, D + 22, -66, lift=6)
    # ---- I.G: sag yumruk
    G.hold(14, *POZ)
    G.step("lf", 17, 23, 168, lift=9)
    G.step("rf", 19, 25, 238, lift=6)
    g(21, x=236, h=92, lean=0, chest=1, neck=4, rh=(-12, -34, 0), lh=(30, -24, 0))
    g(B, x=211, h=90, lean=12, chest=9, neck=-8, lh=(10, -42, 0))
    g(B, "hit", rh=(76, 6, 0))
    g(B + 2, rh=(74, 5, 0))
    g(B + 9, x=212, h=93, lean=4, chest=5, neck=0, rh=(22, -28, 0), lh=(40, -8, 0))
    # ---- I.G: diz, itme tekmesi
    G.hold(38, *POZ)
    G.step("lf", 38, 43, 176, lift=7)
    g(D - 8, x=198, h=92, lean=-2, chest=-3, neck=5, rh=(20, -44, 0), lh=(20, -44, 0))
    g(D - 7, rf=(194, -40, 0))
    g(D - 4, x=196, h=96, lean=-9, chest=0, neck=10, rf=(154, -78, 0))
    g(D - 2, rf=(150, -80, 0), lean=-9)
    g(D, x=170, h=95, lean=-20, chest=-4, neck=18, rh=(-20, -48, 0), lh=(34, -40, 0))
    g(D, "hit", rf=(72, -110, 0))
    g(D + 3, rf=(75, -108, 0), lean=-19)
    g(D + 8, rf=(142, -44, 0), x=178, h=95, lean=-8, chest=0, neck=8)
    g(D + 14, rf=(206, 0, 0), x=188, h=95, lean=3)
    g(D + 22, x=188, h=94, lean=3, chest=5, neck=2, rh=(14, -58, 0), lh=(20, -56, 0))
    # ---- rakip
    V.hold(A, *POZ)
    v(A + 2, x=52, lean=-6, chest=-2, neck=-36, rh=(16, -44, 0), lh=(30, -34, 0))
    v(A + 6, x=62, lean=3, chest=5, neck=-8)
    v(A + 4, yaw=180)
    v(A + 10, yaw=0)
    V.step("rf", A + 1, A + 6, 48, lift=6)
    V.step("lf", A + 4, A + 10, 96, lift=9)
    v(B - 1, x=70, h=91, lean=8, chest=8, neck=0, rh=(24, -24, 0), lh=(38, -16, 0))
    v(B, lean=8, neck=0)
    v(B + 2, x=60, lean=-8, chest=-5, neck=-38, rh=(10, -50, 0), lh=(22, -42, 0))
    v(B + 6, x=50, lean=2, chest=4, neck=-8)
    v(B + 4, yaw=0)
    v(B + 10, yaw=180)
    V.step("rf", B + 1, B + 6, 72, lift=6)
    V.step("lf", B + 4, B + 10, 22, lift=9)
    v(C_ - 1, x=46, h=90, lean=6, chest=8, neck=0)
    v(C_, h=90)
    v(C_ + 2, x=56, h=86, lean=32, chest=26, neck=18, rh=(26, -52, 0), lh=(32, -46, 0))
    V.step("rf", C_ + 1, C_ + 6, 86, lift=6)
    v(C_ + 8, x=60, h=84, lean=26, chest=20, neck=14)
    V.hold(D, *POZ, "pitch", "air")
    v(D + .5, air=1)
    v(D + 2, x=34, h=112, lean=-18, chest=-22, neck=-24, pitch=16, rh=(-32, -48, 0), lh=(-20, -60, 0), ra=(-36, -84, 0), la=(-46, -74, 0))
    yay(V, D + 2, L, -252, 14, 214)
    v(D + 8, pitch=46, lean=-10, chest=-12, neck=-20, rh=(20, 60, 0), lh=(40, 44, 0))
    yuzustu(V, L, -252, -56)
    K.touch(A, A + 1.5, "rh", lambda t: face_pt(V, -1, t))
    G.touch(B, B + 1.5, "rh", lambda t: face_pt(V, 1, t))
    K.touch(C_, C_ + 2.5, "lh", lambda t: belly_pt(V, -1, t))
    G.touch(D, D + 1, "rf", lambda t: add(V.pose(min(t, D))["belly"], (10, -4, 0)), 2)
    return K, G, V


def frames():
    K, G, V = scene()

    def ek(dr, t, i, tl):
        if L <= t < L + 9:
            dr.scuff(V.v("x", t) + 40, i, 4, 1, size=1.4 * (1 - (t - L) / 12))
        if D + 3 <= t < L - 2:
            dr.iz(V.v("x", t) + 90, -V.v("h", t) - 6, 110, 4, i // 2, -1, 5)
    return sahne([G, K, V], END, "M1", lambda t: (56 - 158 * smooth(D + 1, L + 4, t), -128, 1.12), [(A, 1), (B, 1), (C_, 1), (D, 3)], ek=ek,
                 hits=[(A, lambda t: face_pt(V, -1, t), 48, None, 5), (B, lambda t: face_pt(V, 1, t), 48, None, 5), (C_, lambda t: belly_pt(V, -1, t), 50, None, 6),
                       (D, lambda t: G.pose(D)["fr"], 74, math.pi, 12), (L, lambda t: (-262, 6, 0), 1, 0, 6)])
