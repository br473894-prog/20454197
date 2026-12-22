"""MKR + I.G FINISHER 1: SANDWICH. Ikisi iki yandan ayni anda kafaya vurur; rakip aradan yigilir, bosta kalan iki yumruk tokusur."""
from ikili import *  # noqa: F401,F403

P, Q, END = 42, 74, 112


def scene():
    K, G, V = mkr(-236), ig(236), bitkin(0)
    v = V.k
    Y = -160                                                   # yumruklarin yuksekligi
    for F, s in ((K, 1), (G, -1)):                             # ayni hareket, birbirinin aynasi; I.G bir iki kare geriden kurulur
        f, o = F.k, 0 if s > 0 else 2
        F.hold(4, *POZ)
        F.step("lf", 5 + o, 11 + o, -s * 128, lift=8)
        F.step("rf", 7 + o, 14 + o, -s * 210, lift=7)
        f(12 + o, x=-s * 184, h=88, lean=2, chest=2, neck=2, rh=(4, -40, 0), lh=(30, -26, 0))
        f(23 + o, x=-s * 184, h=85, lean=-6, chest=-8, neck=11, rh=(-16, -33, 0), lh=(38, -20, 0))
        f(P - 4, x=-s * 188, h=82, lean=-9, chest=-10, neck=14, rh=(-21, -34, 0), lh=(42, -16, 0))
        F.hold(P - 4, "rf", "lf")
        F.step("lf", P - 4, P - 1, -s * 76, lift=7)
        F.step("rf", P - 3, P + 1, -s * 166, lift=4)
        f(P, x=-s * 122, h=86, lean=16, chest=10, neck=-13, lh=(-8, -50, 0))
        f(P, "hit", rh=(76, 6, 0))
        f(Q - 8, x=-s * 122, h=86, lean=16, chest=10, neck=-13, rh=(76, 6, 0), lh=(-8, -50, 0))
        f(Q - 4, x=-s * 130, lean=13)
        f(Q, x=-s * 105, lean=17)                              # tokusma
        f(Q + 4, x=-s * 111, lean=15)
        f(Q + 12, x=-s * 112, lean=15, chest=10, neck=-12, rh=(76, 6, 0))
        F.touch(P, Q - 9, "rh", lambda t, s=s: (-s * 26, Y - 19, 0), 3)
        F.touch(Q, Q + 2, "rh", lambda t, s=s: (-s * 7, Y, 0), 2)
        F.hold(Q + 12, "lh", "h")
        f(Q + 24, x=-s * 150, h=94, lean=6, chest=9, neck=-3, rh=(14, -60, 0), lh=(22, -56, 0))
        F.hold(Q + 12, "rf", "lf")
        F.step("lf", Q + 14, Q + 21, -s * 126, lift=6)
        F.step("rf", Q + 18, Q + 25, -s * 174, lift=5)
    # ---- rakip: birine bakar, otekine bakar, olacagi anlar
    v(12, neck=2, lean=9, h=89)
    v(15, yaw=180)
    v(21, yaw=0, neck=-4, lean=6, h=91)
    v(27, yaw=0, neck=-6)
    v(33, yaw=180, neck=-4)
    v(P - 5, x=0, h=97, lean=1, chest=1, neck=1, rh=(6, -70, 0), lh=(10, -68, 0))
    v(P - 1, h=99, lean=0, chest=0, neck=0, rh=(2, -77, 0), lh=(4, -77, 0))
    V.step("rf", 21, 27, 14, lift=6)
    V.step("lf", 26, 32, -6, lift=6)
    V.hold(P, *POZ, "pitch", "air")
    v(P + 2, rh=(-62, 40, 0), lh=(66, 36, 0), h=99)            # kollar iki yana firlar
    v(P + 7, rh=(-60, 30, 0), lh=(64, 26, 0))
    v(P + 13, rh=(-6, -76, 0), lh=(8, -76, 0), h=98)
    v(P + 16, x=2, h=97, lean=1, chest=3, neck=16)
    v(P + 22, x=16, h=51, lean=6, chest=12, neck=26, rh=(4, -77, 0), lh=(12, -75, 0))
    V.k(P + 15, rf=(14, 0, 0), lf=(-6, 0, 0))
    V.k(P + 21, rf=(60, 0, 0), lf=(52, 0, 0))
    v(P + 24, h=53)
    v(P + 25, lean=8, chest=14, neck=28)
    v(P + 31, x=24, h=50, lean=92, chest=20, neck=6, rh=(26, -34, 0), lh=(38, -32, 0))
    v(P + 34, lean=88)
    v(P + 37, lean=92)
    return K, G, V


def frames():
    K, G, V = scene()

    def ek(dr, t, i, tl):
        if P + 30 <= t < P + 34:
            dr.scuff(-70, 3, 4, -1, size=1.2)
    return sahne([V, K, G], END, "SANDWICH FINISHER", lambda t: (0, -132, 1.12 + .1 * smooth(12, P - 4, t) - .04 * smooth(Q + 12, END, t)), [(P, 7), (Q, 2)], (P, 3), ek=ek,
                 hits=[(P, lambda t: (0, -182, 0), 100, -math.pi / 2, 20), (Q, lambda t: (0, -160, 0), 46, -math.pi / 2, 3)])
