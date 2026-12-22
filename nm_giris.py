"""Naoya vs MKR 1: MKR dalar, Naoya kareleri atlayarak ustunden asar, kancadan kacar; tekme, cene alti, donerek tekme."""
from nm import *  # noqa: F401,F403

A, B, C, D, E, L, END = 46, 84, 95, 110, 124, 136, 168


def scene():
    K, N = mkr(-250), nao(150)
    k, n = K.k, N.k
    # ================================================= MKR kosar, yumruk bosa
    K.hold(9, *POZ)
    k(16, x=-256, h=82, lean=22, chest=16, neck=-18, rh=(-22, -56, 0), lh=(34, -34, 0))
    run(K, 18, 38, -250, 0, 1, 5)
    K.hold(38, "rf", "lf")
    k(41, x=16, h=90, lean=2, chest=0, neck=0, rh=(-32, -30, 0), lh=(38, -16, 0))
    K.step("lf", 38, A - 1, 84, lift=10)
    K.step("rf", 40, A, 4, lift=5)
    k(A, x=52, h=88, lean=17, chest=10, neck=-13, lh=(-10, -48, 0))
    k(A, "hit", rh=(76, 6, 0))
    # tokezler, kollariyla dengesini bulur
    K.step("rf", A + 1, A + 8, 146, lift=12)
    k(A + 4, x=82, lean=32, chest=18, neck=-10, rh=(70, -6, 0))
    k(A + 9, x=112, h=82, lean=30, chest=16, neck=-12, rh=(52, -30, 0), lh=(-58, -8, 0))
    K.step("lf", A + 9, A + 15, 176, lift=8)
    k(A + 14, x=136, h=88, lean=10, chest=8, neck=0, rh=(34, -36, 0), lh=(-34, -46, 0))
    k(A + 19, x=138, h=94, lean=4, chest=8, neck=-2, rh=(14, -60, 0), lh=(22, -56, 0))
    k(A + 23, neck=-14)                                        # "nereye gitti?"
    K.hold(A + 25, *POZ, "yaw")
    # ---- doner, genis kanca
    k(B - 9, yaw=180, h=88, lean=6, chest=4, neck=2)
    K.step("lf", B - 13, B - 8, 108, lift=6)
    k(B - 5, x=112, h=86, lean=-4, chest=-6, neck=8, rh=(-40, -10, 0), lh=(34, -24, 0))
    K.step("lf", B - 6, B - 1, 18, lift=9)
    K.step("rf", B - 3, B + 2, 100, lift=6)
    k(B, x=58, h=84, lean=18, chest=12, neck=-14, lh=(-14, -44, 0))
    k(B, "hit", rh=(74, 14, 0))
    k(B + 4, rh=(58, -28, 0), x=50, lean=24)
    k(C - 1, x=50, h=84, lean=22, chest=14, neck=-12, rh=(44, -44, 0))
    k(C, lean=22, chest=14, neck=-12, x=50, h=84)
    # ---- karina tekme: ikiye katlanip geri kayar
    k(C + 2, x=62, h=80, lean=40, chest=30, neck=20, rh=(44, -34, 0), lh=(50, -26, 0))
    K.hold(C, "rf", "lf")
    k(C + 8, x=92, h=80, lean=34, chest=26, neck=16, rf=(142, 0, 0), lf=(58, 0, 0), rh=(24, -50, 0), lh=(30, -46, 0))
    K.hold(D, *POZ, "air", "pitch")
    # ---- cene alti: havaya kalkar
    k(D + .5, air=1)
    yay(K, D, E, 136, 150, 156)
    k(D + 2, lean=-14, chest=-20, neck=-44, pitch=-8, rh=(26, -56, 0), lh=(34, -46, 0), ra=(6, -96, 0), la=(18, -92, 0))
    k(D + 9, lean=-6, chest=-12, neck=-26, pitch=-14, rh=(34, 20, 0), lh=(46, 6, 0))
    K.hold(E, "lean", "chest", "neck", "rh", "lh", "ra", "la", "pitch")
    # ---- donerek tekme: ucar, ayaklarinin ustunde kayarak durur
    yay(K, E, L, 432, 70, 176)
    k(E + 2, lean=20, chest=22, neck=28, pitch=-26, rh=(60, 14, 0), lh=(64, 0, 0), ra=(46, -74, 0), la=(60, -60, 0))
    k(L - 4, pitch=-10, lean=22, chest=16, neck=6, ra=(8, -70, 0), la=(40, -60, 0))
    k(L, pitch=0, lean=30, chest=18, neck=-10)
    k(L, air=1, rf=(462, 0, 0), lf=(396, 0, 0))
    k(L + .01, air=0)
    k(L + 1, h=56, lean=50, chest=26, neck=-30, rh=(20, -72, 0), lh=(-44, 22, 0))
    k(L + 13, x=508, rf=(538, 0, 0), lf=(472, 0, 0), h=58)
    K.touch(L + 1, END, "rh", lambda t: (K.v("x", t) - 66, 1, 0), 2)
    K.hold(L + 13, "lh", "lean", "chest", "neck", "x", "h")
    k(L + 20, neck=-46, lh=(-40, 6, 0))
    # ================================================= NAOYA
    N.hold(8, *POZ)
    n(16, neck=-6, chest=1)                                    # cenesini kaldirir
    N.hold(A - 4, *POZ, "pitch", "air")
    n(A - 2, h=80, lean=10, chest=8, neck=-8, lh=(20, -60, 0), rh=(14, -56, 0))
    n(A - 1.9, air=1, ra=(-6, -82, 0), la=(16, -78, 0))
    n(A, "l", x=116, h=196)
    n(A + 2, "l", x=60, h=268)
    n(A + 4, "l", x=-2, h=232)
    n(A + 6, "l", x=-52, h=120)
    n(A + 8, "l", x=-74, h=82)
    n(A - 2, "l", pitch=0)
    for q, p in ((A, 60), (A + 2, 165), (A + 4, 265), (A + 6, 338), (A + 8, 360)):
        n(q, "l", pitch=p)
    n(A, ra=(30, -62, 0), la=(44, -50, 0), rh=(30, -44, 0), lh=(36, -38, 0), lean=20, chest=18, neck=6)
    n(A + 4, ra=(34, -60, 0), la=(46, -48, 0), lean=20, chest=18, neck=6)
    n(A + 6, ra=(6, -88, 0), la=(26, -78, 0), lean=12, chest=8, neck=-4, rh=(-30, -30, 0), lh=(30, -30, 0))
    n(A + 8, air=1, rf=(-52, 0, 0), lf=(-98, 0, 0))
    n(A + 8.01, air=0)
    n(A + 8, lean=26, chest=14, neck=-14, rh=(-34, -36, 0), lh=(26, -50, 0))
    n(A + 10, h=64, lean=28)
    n(A + 19, x=-76, **NAO)
    n(A + 8.02, pitch=0)
    atla(N, A - 2, A + 8, 2)
    N.hold(A + 25, *POZ, "yaw")
    N.step("rf", B - 13, B - 7, -98, lift=5)
    N.step("lf", B - 9, B - 4, -58, lift=5)
    n(B - 6, yaw=0, x=-78, neck=0)                             # doner: yumruk geliyor
    N.hold(B - 5, *POZ)
    n(B - .5, x=-88, h=90, lean=-30, chest=-22, neck=2, lh=(-10, -72, 0), rh=(4, -54, 0))
    n(B + 4, x=-88, h=89, lean=-33, chest=-22, neck=6)
    n(B + 7, x=-80, h=95, lean=-12, chest=-6, neck=8, lh=(26, -40, 0), rh=(-20, -44, 0))
    N.hold(B + 4, "rf")
    n(C - 4, rf=(-66, -46, 0))
    n(C - 2, rf=(-58, -82, 0), x=-76)
    n(C, x=-58, h=96, lean=-22, chest=-8, neck=18, lh=(36, -30, 0), rh=(-34, -30, 0))
    n(C, "hit", rf=(26, -108, 0))
    n(C + 3, rf=(30, -106, 0))
    n(C + 7, rf=(-34, -40, 0), lean=-6, x=-56)
    n(C + 9, x=-50, h=86, lean=10, chest=8, neck=-4, rh=(-10, -58, 0), lh=(30, -40, 0))
    n(C + 9, rf=(-76, 0, 0))
    # ---- iki kare atlayip icine girer: alttan avuc
    N.hold(C + 9, "lf", "rf", "x")
    n(D - 3, "l", x=-26, rf=(-66, 0, 0), lf=(-4, 0, 0))
    n(D - 3, h=66, lean=24, chest=16, neck=-18, rh=(-16, -52, 0), lh=(20, -50, 0))
    atla(N, C + 9, D - 3, 2)
    n(D, x=-16, h=94, lean=6, chest=0, neck=-12, lh=(-20, -50, 0))
    n(D, "hit", rh=(46, 40, 0))
    n(D + 3, h=98, rh=(38, 58, 0), lean=0, chest=-4)
    # ---- ziplayip doner
    n(D + 6, h=82, x=0, lean=14, chest=8, neck=-6, rh=(-20, -40, 0), lh=(30, -40, 0))
    N.step("lf", D + 3, D + 6, 18, lift=5)
    n(D + 6.5, air=0)
    n(D + 7, air=1, ra=(-10, -86, 0), la=(12, -84, 0))
    n(D + 6, yaw=0)
    n(E, yaw=-360)
    yay(N, D + 7, E, 76, 142, 146)
    n(D + 11, ra=(26, -56, 0), la=(-10, -84, 0), lean=4, chest=2, neck=0, rh=(16, -46, 0), lh=(16, -40, 0))
    n(E - 1, lean=-18, chest=-8, neck=12)
    n(E, lean=-26, chest=-8, neck=16, la=(-8, -78, 0), rh=(-44, -20, 0), lh=(30, -50, 0))
    n(E, "hit", ra=(98, -4, 0))
    n(E + 2, ra=(97, -14, 0), yaw=-360)
    yay(N, E, E + 9, 88, 74, 143)
    n(E + 6, ra=(26, -70, 0), la=(-22, -76, 0), lean=4, chest=4, neck=0)
    n(E + 9, air=1, rf=(116, 0, 0), lf=(64, 0, 0))
    n(E + 9.01, air=0)
    n(E + 9, lean=20, chest=12, neck=-16, rh=(-34, -40, 0), lh=(30, -46, 0))
    n(E + 11, h=66)
    n(E + 22, x=90, **NAO)
    n(E + 30, neck=-4)
    N.touch(C, C + 2, "rf", lambda t: belly_pt(K, -1, min(t, C + 2), 14), 2)
    N.touch(D, D + 1.5, "rh", lambda t: add(K.pose(min(t, D))["head"], (-16, 18, 0)), 2)
    N.touch(E, E + 1, "rf", lambda t: add(K.pose(E)["head"], (-20, 14, 0)), 2)
    return K, N


def frames():
    K, N = scene()

    def ciz(dr, t):
        if t < B - 7 or C + 9 <= t < E:                                       # ustunden asarken Naoya onde, sonra MKR onde
            dr.er(K, t)
            dr.nao(N, bzaman(N, t))
        else:
            dr.nao(N, bzaman(N, t))
            dr.er(K, t)

    def once(dr, t, i, tl):
        atlama_izi(dr, N, t)
        if 20 <= t < 38:
            dr.iz(K.v("x", t) - 46, -100, 130, 4, i // 2, 1, 5, 50)

    def ek(dr, t, i, tl):
        if L <= t < L + 12:
            dr.scuff(K.v("x", t) - 30, i, 4, -1, size=1.4 * (1 - (t - L) / 14))
        if E + 2 <= t < L - 1:
            dr.iz(K.v("x", t) - 60, -K.v("h", t) - 10, 120, 4, i // 2, 1, 5)
        if C + 1 <= t < C + 8:
            dr.scuff(K.v("x", t) - 44, i, 3, -1)
        if A <= t < A + 3:                                     # bos yumruk: yalniz ruzgar cizgisi
            dr.iz(150 + 10 * (t - A), -178, 90, 3, 3, 1, 5, 14)
    cam = lambda t: ara(t, [(20, (-50, -130, 1.14)), (A - 2, (20, -140, 1.1)), (B, (0, -134, 1.14)), (E - 1, (40, -138, 1.1)), (L + 3, (285, -138, 1.02))])
    return sahne2(END, "NAOYA VS MKR", cam, ciz, [(C, 2), (D, 2), (E, 4)], ek=ek, once=once, ad_=44,
                  hits=[(C, lambda t: belly_pt(K, -1, C), 54, None, 7), (D, lambda t: add(K.pose(D)["head"], (-14, 20, 0)), 52, -math.pi / 2, 7),
                        (E, lambda t: add(K.pose(E)["head"], (-20, 8, 0)), 84, 0, 13)])
