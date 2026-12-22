"""KJ rework 3: SWIFT SWEEP – one egilir, donerek bacaklari supurur; ayni donusle kalkar, kafaya tekme. Ritim: alcak, sonra yuksek."""
import math

from kj_motor import *  # noqa: F401,F403

COIL, SW, KK, END = 26, 32, 45, 98
CUT3 = 24                                                      # 3B supurme cekiminin basi


def scene():
    K = Fig(KJ_RED, x=-128, h=97, lean=3, chest=7, neck=6, rh=(10, -70, 0))
    V = Fig(BLACK, x=62, h=91, yaw=180, lean=9, chest=8, neck=2, rf=(84, 0, 0), lf=(42, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4))
    k, v = K.k, V.k
    k(12, neck=6)
    k(16, neck=-4)
    k(17, x=-128, h=97, lean=3, chest=7, yaw=0)
    K.hold(17, "rh", "lh", "rf", "lf")
    # ---- one egilip dalar; sol ayak eksen olur
    K.step("lf", 18, 24, -66, lift=5, z=4)
    k(22, x=-104, h=70, lean=38, chest=16, neck=-22, rh=(20, -48, 8), lh=(26, -50, -8), yaw=-10)
    k(COIL, x=-66, h=40, lean=44, chest=18, neck=-30, yaw=-74, lh=(22, -62, -14), rh=(-10, -56, 22))
    # ---- supurme: sag bacak dumduz, govdeyle birlikte doner (aci: 180 geri, 270 kameraya, 360 rakip)
    yaws = [(COIL, -74), (SW, 90), (SW + 4, 190), (KK - 5, 285), (KK, 360), (END, 360)]
    for t, y in yaws:
        k(t, yaw=y)
    k(SW, x=-52, h=36, lean=36, chest=14, neck=-20, lh=(16, -66, -18), rh=(-4, -40, 34))
    X = -52
    for i in range(0, 25):
        t = COIL - 3 + (SW + 3 - COIL + 3) * i / 24
        a = math.radians(D_curve([(COIL - 3, 196), (COIL, 200), (SW, 360), (SW + 3, 428)], t))
        x = K.v("x", t)
        k(t, rf=(x + 96 * math.cos(a), -3, 96 * math.sin(a)))
    k(COIL - 5, rf=(-143, 0, 0))
    # ---- kalkis: donus surer, tekme bacagi toplanip yukari acilir
    K.hold(SW + 5, "lf")
    k(SW + 6, x=-60, h=66, lean=16, chest=8, neck=-4, rh=(20, -44, 12), lh=(18, -48, -12), rf=(-46, -20, 26))
    k(KK - 4, x=-68, h=92, lean=-6, chest=-4, neck=4, rf=(-52, -76, 6), rh=(30, -34, 10), lh=(-6, -50, -10))
    k(KK, x=-72, h=96, lean=-26, chest=-9, neck=12, rh=(-30, -52, 0), lh=(36, -38, 0))
    k(KK, "hit", rf=(8, -96, 0))
    k(KK + 3, x=-72, h=96, lean=-30, chest=-10, neck=14, rf=(16, -150, 0), rh=(-34, -50, 0), lh=(32, -42, 0))
    k(KK + 12, x=-72, h=96, lean=-29, chest=-10, neck=13, rf=(15, -148, 0), rh=(-34, -51, 0), lh=(30, -44, 0))
    k(KK + 20, x=-74, h=97, lean=-8, chest=0, neck=4, rf=(-32, -66, 0), rh=(2, -72, 0), lh=(8, -70, 0))
    k(KK + 27, x=-80, h=96, lean=4, chest=6, neck=0, rf=(-98, 0, 0), rh=(10, -70, 0), lh=(2, -73, 0))
    k(KK + 38, x=-80, h=97, lean=3, chest=7, neck=7)
    K.touch(KK, KK + .5, "rf", lambda t: face_pt(V, -1, t, 18, 18), 2)

    # ---- rakip: ayaklari arkaya kacar, havada yuzustu kalir
    V.hold(SW)
    v(SW, ra=(-14, -86, 6), la=(14, -84, -6))
    v(SW + 1.5, air=1)
    v(SW + 3, x=74, h=80, pitch=28, lean=14, chest=6, neck=-10, ra=(-34, -80, 8), la=(-14, -92, -8), rh=(52, 14, 10), lh=(56, 0, -10))
    v(KK - 5, x=96, h=74, pitch=70, lean=6, chest=2, neck=-22, ra=(-16, -94, 8), la=(-34, -82, -8), rh=(54, 34, 10), lh=(60, 18, -10))
    v(KK, x=106, h=62, pitch=84, lean=2, chest=0, neck=-26, ra=(-10, -96, 8), la=(-26, -88, -8), rh=(44, 44, 10), lh=(54, 30, -10))
    # tekme: kafa geri kirpilir, govde onun ardindan devrilir
    v(KK + 2, x=112, h=84, pitch=46, lean=-14, chest=-18, neck=-44, ra=(10, -92, 8), la=(-4, -92, -8), rh=(56, 6, 10), lh=(60, -6, -10))
    v(KK + 6, x=140, h=112, pitch=-38, lean=-14, chest=-16, neck=-30, ra=(34, -80, 8), la=(20, -88, -8), rh=(58, 20, 10), lh=(60, 4, -10))
    v(KK + 11, x=180, h=52, pitch=-128, lean=18, chest=22, neck=26, ra=(56, -44, 8), la=(48, -56, -8), rh=(44, -26, 10), lh=(48, -16, -10))
    # omuz ustunden takla: toplanir, yuvarlanir
    v(KK + 15, x=214, h=50, pitch=-200, lean=40, chest=34, neck=30, ra=(50, -22, 8), la=(54, -14, -8), rh=(38, -44, 10), lh=(40, -40, -10))
    v(KK + 20, x=250, h=26, pitch=-292, lean=40, chest=32, neck=26, ra=(48, -26, 8), la=(40, -40, -8), rh=(40, -44, 10), lh=(44, -38, -10))
    v(KK + 25, x=272, h=44, pitch=-350, lean=34, chest=20, neck=10, ra=(24, -34, 8), la=(4, -44, -8), rh=(36, -50, 10), lh=(26, -60, -10))
    # dizinin ustunde, bir eli yerde kalir
    v(KK + 27, air=1, ra=(26, -36, 8), la=(-34, -40, -8))
    v(KK + 30, x=280, h=46, pitch=-360, lean=44, chest=20, neck=16, ra=(22, -46, 0), la=(-40, -46, 0), rh=(20, -74, 0), lh=(12, -58, 0))
    v(KK + 36, x=281, h=45, pitch=-360, lean=46, chest=22, neck=22, ra=(21, -45, 0), la=(-41, -45, 0), rh=(18, -74, 0), lh=(14, -56, 0))
    V.above(KK + 9, KK + 30)
    return K, V


def D_curve(keys, t):
    return curve([(a, b, "m") for a, b in keys], t)


def frames():
    K, V = scene()
    tl = Timeline(END)
    tl.stop(SW, 2)
    tl.stop(KK + 1, 4)
    T = tl.build()
    I = {e: tl.idx(e) for e in (SW, KK, KK + 11, KK + 20)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        kick = (0, 0)
        for e, a, d in ((SW, 7, 0), (KK, 12, 3), (KK + 11, 5, 0)):
            q = shake(since(e) - d, a)
            kick = (kick[0] + q[0], kick[1] + q[1])
        three = CUT3 <= t < SW + 4
        side = lambda kk: Cam((70, -122), 1.36, kick=kk)
        cam = Cam((0, -78, 0), 1.75, -16, 15, 560, 0, kick) if three else side(kick)
        w = 1.0 if three else .03
        RK, RV = K.pose(t, w), V.pose(t, w)
        if since(KK) in (1, 2):                                # impact frame: kamera sabit
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[since(KK) - 1]
            dr = Draw(side((0, 0)), (ink, inv))
            p = dr.cam.scr(RK["fr"])
            for q in range(11):                                # tekmenin yonunde yukari acilan yelpaze
                a = math.radians(-88 + (q - 5) * 11 + 5 * math.sin(q * 4))
                L = 420 + 160 * math.sin(q * 7)
                dr.needle((p[0] - 46 * math.cos(a), p[1] - 46 * math.sin(a)), (p[0] + L * math.cos(a), p[1] + L * math.sin(a)), (30, 12, 20)[q % 3], ink, 12, 1, .35)
            dr.fig(RV, BLACK)
            dr.fig(RK, KJ_RED)
            out.append(make(dr.items, BG_BLACK if inv == BLACK else BG_WHITE))
            continue
        dr = Draw(cam)
        if not three:
            ground(dr)
        title(dr, "SWIFT SWEEP", i - 3, 21, size=52) if t < CUT3 else None
        rim = 2.0 if three else 0.0
        if three:                                              # supuren ayagin izi: yerde, kapanan firca yayi
            pts = [K.pose(max(COIL - 1, t - q / 3), w)["fr"] for q in range(12, -1, -1)]
            for d, wd, c in ((0, 22, KJ_RED), (-16, 9, (0x40, 0x40, 0x46)), (15, 6, KJ_RED)):
                P = [lerp(RK["hip"], p, 1 + d / 96)[0::2] for p in pts]
                for m in range(12):
                    if math.dist(P[m], P[m + 1]) > 1:
                        dr.seg((P[m][0], 2, P[m][1]), (P[m + 1][0], 2, P[m + 1][1]), max(1, wd * (m + 1) / 13), c)
        if 3 <= since(KK) < 9:
            dr.lines(i, 7, (0xC4, 0xC4, 0xCA), 60, 360, 6)
        order = sorted([(cam.view(RV["chest"])[2], RV, BLACK), (cam.view(RK["chest"])[2] - (0 if three else 9), RK, KJ_RED)], key=lambda q: -q[0])
        for _, R_, c in order:
            if c == KJ_RED and -1.6 <= t - KK <= 2 and not three:
                dr.tail([K.pose(max(0, t - q))["fr"] for q in (2.4, 1.8, 1.2, .6)] + [RK["fr"]], 22, KJ_RED, 3)
            dr.fig(R_, c, rim)
        if three and 0 <= since(SW) < 4:
            dr.burst((40, -8, 0), since(SW), 62, 4, d=-.2)
            dr.scuff(44, i, 6, 1, 0, 1.4)
        a = since(KK) - (2 if since(KK) > 0 else 0)
        if 0 <= a < 4:
            dr.burst(K.pose(KK)["fr"], a, 105, 9, d=-1.1)
        if 19 <= t < CUT3:
            dr.scuff(RK["fr"][0], i, 4, -1, size=1.2)
        for q in (KK + 11, KK + 20):
            if 0 <= since(q) < 5:
                dr.scuff(RV["hip"][0], q + i, 7 - since(q), -1, size=1.2)
                dr.scuff(RV["hip"][0] + 20, q + i + 40, 6 - since(q), 1, size=1.2)
        out.append(make(dr.items))
    return out
