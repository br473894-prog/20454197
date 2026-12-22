"""KJ rework 1: M1 "WEAK SEASONS" – 3 yumruk + 1 tekme. KJ umursamaz: ilk vuruslarda obur eli sarkik kalir."""
import math

from kj_motor import *  # noqa: F401,F403

J1, J2, J3, KICK, END = 24, 33, 44, 61, 104
GUARD = dict(rh=(30, -10, 4), lh=(40, -2, -4))


def scene():
    K = Fig(KJ_RED, x=-112, h=97, lean=3, chest=7, neck=6, rh=(10, -70, 0))
    V = Fig(BLACK, x=62, h=91, yaw=180, lean=9, chest=8, neck=2, rf=(88, 0, 0), lf=(38, 0, 0), **GUARD)
    k, v = K.k, V.k
    # ---- 1: gelisiguzel sol direk; sag el sarkik
    k(9, neck=6)
    k(14, neck=-5)                                             # basini kaldirir, rakibe bakar
    k(17, x=-112, h=97, lean=3, chest=7)
    K.hold(17, "lh", "rh", "rf", "lf")
    K.step("lf", 17, J1 - 1, -46, lift=7)
    k(J1 - 3, x=-100, h=92, lean=-3, chest=1, neck=-1, tw=-25)
    k(J1 - 3, lh=(16, -26, 0))
    k(J1, x=-79, h=91, lean=11, chest=9, neck=-9, tw=25)
    k(J1, "hit", lh=(74, 10, 0))
    k(J1 + 2, x=-77, lean=12, chest=9, neck=-9, h=91, lh=(74, 9, 0))
    k(J1, rh=(-4, -72, 0))
    # ---- 2: sag direk, arka ayak suruklenir
    K.step("rf", J1 + 1, J1 + 6, -92, lift=6)
    k(J1 + 6, x=-82, h=89, lean=0, chest=-3, neck=-2, tw=-30, lh=(20, -34, 0), rh=(-8, -30, 0))
    k(J2, x=-62, h=88, lean=17, chest=12, neck=-14, tw=35)
    k(J2, "hit", rh=(76, 6, 0))
    k(J2 + 2, x=-58, lean=18, chest=12, neck=-14, h=88, rh=(75, 5, 0), lh=(8, -56, 0))
    # ---- 3: karna sol, alcaktan
    K.step("lf", J2 + 3, J2 + 8, -20, lift=7)
    k(J3 - 4, x=-56, h=78, lean=14, chest=4, neck=-8, tw=-30, rh=(14, -40, 0), lh=(-22, -50, 0))
    k(J3, x=-34, h=78, lean=20, chest=10, neck=-14, tw=30)
    k(J3, "hit", lh=(60, -34, 0))
    k(J3 + 3, x=-34, h=79, lean=20, chest=10, neck=-14, lh=(58, -32, 0), rh=(4, -60, 0))
    # ---- 4: tekme: diz toplanir, kalca doner, bacak kafaya acilir
    k(J3 + 10, x=-42, h=92, lean=2, chest=0, neck=0, tw=0, lh=(20, -44, 0), rh=(18, -40, 0))
    k(KICK - 9, rf=(-92, 0, 0))
    k(KICK - 5, rf=(-52, -66, 0))
    k(KICK - 3, x=-46, h=96, lean=-9, chest=-4, neck=6, rf=(-30, -92, 0), rh=(-6, -48, 0), lh=(34, -26, 0))
    k(KICK, x=-46, h=95, lean=-27, chest=-10, neck=14, rh=(-38, -44, 0), lh=(26, -46, 0))
    k(KICK, "hit", rf=(86, -146, 0))
    k(KICK + 5, x=-46, h=95, lean=-27, chest=-10, neck=14, rf=(92, -150, 0), rh=(-36, -48, 0), lh=(24, -48, 0))
    k(KICK + 11, x=-42, h=97, lean=-10, chest=0, neck=4, rf=(30, -70, 0), rh=(-10, -68, 0), lh=(10, -68, 0))
    k(KICK + 18, x=-40, h=96, lean=4, chest=6, neck=0, rf=(-60, 0, 0), rh=(8, -73, 0), lh=(4, -72, 0))
    k(KICK + 30, x=-40, h=97, lean=3, chest=7, neck=7, rh=(10, -70, 0), lh=(2, -73, 0))
    K.touch(J1, J1 + 1.5, "lh", lambda t: face_pt(V, -1, t))
    K.touch(J2, J2 + 1.5, "rh", lambda t: face_pt(V, -1, t))
    K.touch(J3, J3 + 2.5, "lh", lambda t: belly_pt(V, -1, t))
    K.touch(KICK, KICK + .6, "rf", lambda t: face_pt(V, -1, t, 24, 4), 2.5)

    # ---- rakip: once kafa gider, govde ve ayak arkadan gelir
    V.hold(J1, *("x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf"))
    v(J1 + 2, neck=-34, chest=-2, lean=0, x=67)
    v(J1 + 4, lean=-3, x=69, chest=0, neck=-24, rh=(26, -26, 0), lh=(34, -20, 0))
    v(J2 - 1, neck=-6, chest=6, lean=5, x=70, h=90)
    v(J2, neck=-6, chest=6, lean=5, x=70, h=90)
    v(J2 + 2, neck=-38, chest=-12, lean=-9, x=80, rh=(10, -44, 0), lh=(24, -40, 0))
    V.hold(J2 + 1, "rf")
    V.step("rf", J2 + 1, J2 + 6, 122, lift=8)
    v(J2 + 6, neck=-20, chest=-4, lean=-6, x=90, h=89)
    v(J3 - 1, neck=0, chest=6, lean=4, x=88, h=89, rh=(18, -46, 0), lh=(26, -44, 0))
    v(J3, neck=0, chest=6, lean=4, x=88, h=89)
    v(J3 + 2, lean=36, chest=22, neck=16, x=106, h=88)
    v(J3 + 4, rh=(30, -64, 0), lh=(36, -62, 0))
    V.hold(J3, "lf")
    V.step("lf", J3, J3 + 4, 72, lift=6)
    v(J3 + 8, lean=30, chest=20, neck=20, x=118, h=86, rh=(14, -56, 0), lh=(18, -52, 0))
    v(KICK, lean=26, chest=18, neck=14, x=117, h=87, rh=(16, -56, 0), lh=(20, -52, 0), pitch=0, air=0)
    # ---- ucus: kafadan savrulur, sirt ustu duser, bir kez seker, kayarak durur
    f = KICK
    V.hold(f, "rf", "lf")
    v(f, ra=(-8, -86, 0), la=(24, -80, 0))
    v(f + 2, air=1, lean=-8, chest=-14, neck=-30, pitch=-18, x=138, h=112, rh=(48, 14, 0), lh=(56, -8, 0))
    v(f + 6, x=178, h=122, pitch=-52, lean=-6, chest=-10, neck=-14, rh=(60, 26, 0), lh=(62, 8, 0), ra=(26, -84, 0), la=(46, -74, 0))
    v(f + 12, x=232, h=14, pitch=-92, lean=2, chest=2, neck=8, ra=(40, -80, 0), la=(58, -64, 0), rh=(40, 40, 0), lh=(48, 30, 0))
    v(f + 16, x=258, h=28, pitch=-98, lean=6, chest=8, neck=14, ra=(30, -84, 0), la=(16, -92, 0), rh=(30, -20, 0), lh=(36, 4, 0))
    v(f + 20, x=278, h=8, pitch=-90, lean=2, chest=6, neck=24, ra=(8, -97, 0), la=(26, -84, 0), rh=(26, 44, 0), lh=(26, -70, 0))
    v(f + 27, x=290, h=8, pitch=-90, lean=2, chest=6, neck=24, ra=(3, -99, 0), la=(12, -96, 0), rh=(26, 40, 0), lh=(12, -75, 0))
    return K, V


def frames():
    K, V = scene()
    tl = Timeline(END)
    for t, n in ((J1, 1), (J2, 2), (J3, 2), (KICK, 3)):
        tl.stop(t + 1, n)
    T = tl.build()
    I = {n: tl.idx(n) for n in (J1, J2, J3, KICK, KICK + 12, KICK + 20)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        kick = (0, 0)
        for e, a, d in ((J1, 3, 0), (J2, 4, 0), (J3, 5, 0), (KICK, 12, 2), (KICK + 12, 6, 0)):
            q = shake(since(e) - d, a)
            kick = (kick[0] + q[0], kick[1] + q[1])
        cam = Cam((94, -122), 1.36, kick=kick)
        RK, RV = K.pose(t), V.pose(t)
        # impact frame: tekmede tek kare, siyah zemin beyaz; kamera sabit
        if since(KICK) == 1:
            dr = Draw(Cam((94, -122), 1.36), (WHITE, BLACK))
            p = cam.scr(RK["fr"])
            dr.rays(Cam((94, -122), 1.36).scr(RK["fr"]), 120, 620, 30, WHITE, 3, 9)
            dr.fig(RV, BLACK)
            dr.fig(RK, KJ_RED)
            out.append(make(dr.items, BG_BLACK))
            continue
        dr = Draw(cam)
        ground(dr)
        title(dr, "WEAK SEASONS", i - 4, 34)
        if 2 < since(KICK) < 8:
            dr.lines(i, 9, (0xC8, 0xC8, 0xCC), 40, 380, 6)
        dr.fig(RV, BLACK)
        prev = [K.pose(max(0, t - q)) for q in (1.5, 1.0, .5)]
        for e, lb, w in ((J1, "hl", 14), (J2, "hr", 15), (J3, "hl", 15), (KICK, "fr", 20)):
            if -1.6 <= t - e <= 0 and since(e) <= 0:
                dr.tail([p[lb] for p in prev] + [RK[lb]], w, shade(KJ_RED, .5 if lb[1] == "l" else 0), 3)
        dr.fig(RK, KJ_RED)
        for e, lb, s, d in ((J1, "hl", 44, 0), (J2, "hr", 58, 0), (J3, "hl", 62, -.3), (KICK, "fr", 100, -.25)):
            a = since(e) - (2 if e == KICK else 0)
            if e == KICK and since(e) == 0:
                a = 0
            if 0 <= a < 4:
                dr.burst(K.pose(e)[lb], a, s, e, d=d)
        for q in (KICK + 12, KICK + 20):
            if 0 <= since(q) < 5:
                x = V.pose(t)["hip"][0]
                dr.scuff(x - 30, q + i, 7 - since(q), -1, size=1.2)
                dr.scuff(x + 30, q + i + 50, 6 - since(q), 1, size=1.2)
        if KICK + 20 < t < KICK + 27:
            dr.scuff(RV["hip"][0] - 60, i, 3, -1)
        if J1 - 5 <= t <= J1 - 2:
            dr.scuff(RK["fr"][0], i, 2, -1)
        out.append(make(dr.items))
    return out
