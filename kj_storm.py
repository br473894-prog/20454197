"""KJ rework 5: SPIRALING STORM – karsi saldiri. "COME AT ME!" diye bekler; yumrugun altindan gecer, gogse iki hizli vurus,
kollarindan tutar, firtina gibi dondurur, firlatir."""
import math

from kj_motor import *  # noqa: F401,F403
from kj_ruin import run

RUN = 56
PUNCH = RUN + 26
H1, H2, GRAB = PUNCH + 6, PUNCH + 12, PUNCH + 20
SPIN = GRAB + 4
REL = SPIN + 40
CUT = REL + 4
END = REL + 56
KX = -48
YAW = [(SPIN, 0), (SPIN + 6, -20), (SPIN + 18, 120), (SPIN + 29, 360), (REL, 630), (REL + 8, 708), (REL + 14, 720)]
DARK = (0x1C, 0x04, 0x06)


def yaw_at(t):
    return curve([(a, b, "m") for a, b in YAW], t)


def when(y):
    """Donus acisi y'ye ilk varilan an."""
    t = SPIN + 6
    while yaw_at(t) < y and t < REL + 14:
        t += .25
    return t


def spin_feet(K):
    """Yerinde donus: ayaklar sirayla basar; biri yerdeyken oteki yarim tur one adim atar."""
    q = lambda a, r=17, y=0: (KX + r * math.cos(math.radians(a)), y, r * math.sin(math.radians(a)))
    pos = {"rf": -90, "lf": 90}
    y0 = 0
    while y0 < 700:
        for ft, s in (("lf", 0), ("rf", 90)):
            a, b = when(y0 + s), when(y0 + s + 90)
            K.k(a, **{ft: q(pos[ft])})
            K.k((a + b) / 2, **{ft: q(pos[ft] + 90, 24, -9)})
            pos[ft] += 180
            K.k(b, **{ft: q(pos[ft])})
        y0 += 180


def scene():
    K = Fig(KJ_RED, x=KX, h=97, lean=3, chest=7, neck=6, rh=(10, -70, 0))
    V = Fig(BLACK, x=262, h=90, yaw=180, lean=9, chest=8, neck=2, rf=(288, 0, 0), lf=(236, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4))
    k, v = K.k, V.k
    # ---- bekleme durusu: on el acik, arka el belde; iki kez "gel" der, sonra hic kimildamaz
    K.hold(13, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    K.step("rf", 14, 20, KX - 34, lift=6)
    K.step("lf", 17, 23, KX + 22, lift=5)
    k(25, h=90, lean=-2, chest=1, neck=5, rh=(64, -2, 0), lh=(-16, -52, 0))
    k(29, rh=(65, -4, 0))
    for q in (32, 39):
        k(q, rh=(50, 26, 0))
        k(q + 4, rh=(65, -4, 0))
    K.hold(PUNCH - 7, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    # ---- rakip: yarim adim geri cekilir, sonra dayanamaz kosar
    V.hold(33, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    V.step("rf", 34, 40, 306, lift=5)
    v(41, x=274, h=88, lean=2, chest=4, neck=-2)
    V.hold(RUN - 6, "x", "h", "lean", "chest", "neck", "rh", "lh", "lf", "rf")
    v(RUN - 1, x=274, h=82, lean=16, chest=8, neck=-10)
    run(V, RUN, RUN + 20, 274, 74, -1)
    v(RUN, rf=(306, 0, 0), lf=(236, 0, 0))
    v(RUN + 2.75, lf=(236, 0, 0))
    # ---- rakibin sag yumrugu; KJ altindan iceri girer
    V.step("rf", RUN + 20, PUNCH - 1, 102, lift=4)
    v(PUNCH - 4, x=76, h=84, lean=6, chest=0, neck=-4, rh=(-28, -2, 0), lh=(36, -20, 0))
    v(PUNCH, x=72, h=88, lean=15, chest=8, neck=-12, rh=(70, 32, 0), lh=(8, -44, 0))
    v(PUNCH + 4, x=71, h=87, lean=18, chest=9, neck=-13, rh=(71, 30, 0), lh=(4, -46, 0))
    k(PUNCH - 4, h=89, lean=-6, chest=-2, neck=6)
    k(PUNCH, x=KX - 8, h=54, lean=24, chest=14, neck=-2, rh=(6, -40, 0), lh=(20, -34, 0))
    k(PUNCH + 2, x=KX - 8, h=52, lean=25, chest=14, neck=-8, rh=(-22, -34, 0), lh=(24, -34, 0), tw=-20)
    # ---- iki hizli vurus
    k(H1, x=KX + 2, h=76, lean=14, chest=8, neck=-10, tw=25, lh=(4, -34, 0))
    k(H1, "hit", rh=(66, 6, 0))
    k(H1 + 3, x=KX + 2, h=78, lean=8, chest=4, neck=-6, tw=-20, rh=(6, -34, 0), lh=(-10, -36, 0))
    k(H2, x=KX + 4, h=84, lean=14, chest=8, neck=-10, tw=20, rh=(-6, -36, 0))
    k(H2, "hit", lh=(66, 4, 0))
    K.touch(H1, H1 + .6, "rh", lambda t: add(V.pose(t)["chest"], (-9, 12, 0)), 2)
    K.touch(H2, H2 + .6, "lh", lambda t: add(V.pose(t)["chest"], (-9, 12, 0)), 2)
    v(H1, x=74, h=86, lean=16, chest=10, neck=-12, rh=(50, -20, 0), lh=(10, -44, 0))
    v(H1 + 3, x=86, h=82, lean=16, chest=30, neck=22, rh=(44, -34, 0), lh=(38, -36, 0))
    v(H2, x=86, h=83, lean=14, chest=22, neck=14)
    v(H2 + 3, x=96, h=80, lean=18, chest=34, neck=26, rh=(40, -40, 0), lh=(44, -34, 0))
    V.hold(H2, "rf", "lf")
    V.step("rf", H2 + 1, H2 + 5, 132, lift=5)
    # ---- iki kolundan tutar
    k(H2 + 4, x=KX + 2, h=88, lean=8, chest=6, neck=-6, tw=0, rh=(22, -20, 6), lh=(34, -14, -6))
    k(GRAB, x=KX, h=88, lean=8, chest=6, neck=-4, rh=(62, -14, 9), lh=(62, -14, -9))
    v(GRAB, x=98, h=84, lean=16, chest=18, neck=14, z=0)
    k(SPIN + 6, x=KX, h=80, lean=2, chest=2, neck=0, rh=(58, -10, 9), lh=(58, -10, -9))
    k(SPIN + 18, x=KX, h=88, lean=-13, chest=-3, neck=8, rh=(68, 0, 9), lh=(68, 0, -9))
    k(REL, h=90, lean=-15, chest=-4, neck=10, rh=(70, 4, 9), lh=(70, 4, -9))
    for a, b in YAW:
        k(a, yaw=b)
    K.hold(SPIN - 2, "rf", "lf")
    K.step("rf", SPIN - 2, SPIN + 2, KX, lift=5, z=-17)
    K.step("lf", SPIN + 2, SPIN + 6, KX, lift=5, z=17)
    spin_feet(K)
    # ---- savrulan rakip: KJ'nin cevresinde, bas iceride, ayaklar disarida
    v(SPIN, air=0)
    V.hold(SPIN, "x", "z", "h", "rf", "lf")
    rad = [(SPIN, 146), (SPIN + 6, 136), (SPIN + 18, 176), (REL, 190)]
    for q in range(int((REL - SPIN) * 2) + 1):
        t = SPIN + q / 2
        y, r = math.radians(yaw_at(t)), curve([(a, b, "m") for a, b in rad], t)
        v(t, "l", x=KX + r * math.cos(y), z=r * math.sin(y), yaw=180 + math.degrees(y))
    v(SPIN + 4, air=0)
    v(SPIN + 9, air=1)
    v(SPIN + 6, h=80, pitch=6, lean=14, chest=8, neck=4, ra=(-16, -84, 4), la=(18, -80, -4))
    v(SPIN + 18, h=122, pitch=66, lean=4, chest=0, neck=-14, ra=(-8, -92, -28), la=(10, -88, -34))
    v(SPIN + 29, h=126, pitch=78, lean=0, chest=-2, neck=-18, ra=(-4, -92, -34), la=(12, -86, -40))
    v(REL, h=134, pitch=82, lean=0, chest=-2, neck=-18, ra=(-4, -92, -30), la=(12, -86, -36), rh=(30, 70, 8), lh=(34, 68, -8))
    V.touch(GRAB, REL, "rh", lambda t: K.pose(t, 1)["hl"], 1.5)
    V.touch(GRAB, REL, "lh", lambda t: K.pose(t, 1)["hr"], 1.5)
    # ---- firlatma: teget dogrultuda saga; ayaklar yere takilir, sirt ustu devrilir
    for q, x, z in ((2, 58, -184), (4, 128, -150), (7, 206, -70), (10, 252, -14), (12, 268, 0), (18, 296, 0), (24, 306, 0)):
        v(REL + q, x=x, z=z)
    v(REL + 5, h=128, pitch=64, yaw=900, ra=(6, -90, 0), la=(24, -80, 0), rh=(50, 44, 0), lh=(54, 34, 0))
    v(REL + 10, h=84, pitch=24, lean=-6, chest=-8, neck=-14, ra=(30, -80, 0), la=(44, -66, 0), rh=(58, 20, 0), lh=(60, 4, 0))
    v(REL + 15, h=40, pitch=-62, lean=2, chest=4, neck=6, ra=(50, -62, 0), la=(60, -46, 0), rh=(48, 30, 0), lh=(54, 10, 0))
    v(REL + 18, h=16, pitch=-96, lean=2, chest=3, neck=10, ra=(36, -84, 0), la=(24, -90, 0), rh=(40, 26, 0), lh=(40, -20, 0))
    v(REL + 21, h=22, pitch=-94, lean=4, chest=6, neck=14)
    v(REL + 25, h=8, pitch=-90, lean=2, chest=6, neck=24, ra=(3, -99, 0), la=(12, -96, 0), rh=(26, 40, 0), lh=(12, -75, 0))
    V.above(REL + 8, REL + 28)
    # ---- KJ: kollar acilir, donus soner, umursamaz durus
    k(REL + 4, x=KX, h=86, lean=4, chest=2, neck=0, rh=(48, 6, 46), lh=(54, 0, -30))
    k(REL + 14, h=88, lean=8, chest=6, neck=-6, rh=(20, -56, 30), lh=(24, -52, -24))
    k(REL + 26, x=KX, h=97, lean=3, chest=7, neck=2, rh=(10, -70, 0), lh=(3, -73, 0))
    k(REL + 40, neck=7)
    K.hold(REL + 15, "rf", "lf")
    K.step("rf", REL + 15, REL + 20, KX - 17, lift=5)
    K.step("lf", REL + 19, REL + 24, KX + 16, lift=5)
    return K, V


def arc(dr, y, rad, a0, a1, w, col, front, c, taper=1.2):
    """Firtina yayi: yatay cember parcasi, a1 ucunda kalin; KJ'nin onunde/arkasinda kalan yarisi ayri cizilir."""
    n = max(3, int(abs(a1 - a0) / 12))
    d0 = dr.cam.view(c)[2]
    q = lambda a, r: (c[0] + r * math.cos(math.radians(a)), y, c[2] + r * math.sin(math.radians(a)))
    for i in range(n):
        u, v = i / n, (i + 1) / n
        A, B = q(a0 + (a1 - a0) * u, rad), q(a0 + (a1 - a0) * v, rad)
        if (dr.cam.view(lerp(A, B, .5))[2] < d0) == front:
            dr.seg(A, B, max(1, w * v ** taper), col)


def frames():
    K, V = scene()
    tl = Timeline(END)
    for t, n in ((PUNCH, 3), (H1 + 1, 2), (H2 + 1, 3), (REL, 2)):
        tl.stop(t, n)
    T = tl.build()
    I = {e: tl.idx(e) for e in (PUNCH, H1, H2, GRAB, REL, REL + 10, REL + 18)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        kick = (0, 0)
        for e, a, d in ((H1, 5, 0), (H2, 8, 0), (REL + 18, 9, 0)):
            q = shake(since(e) - d, a)
            kick = (kick[0] + q[0], kick[1] + q[1])
        three = SPIN <= t < CUT
        w = 1.0 if three else .03
        zo = smooth(SPIN + 5, SPIN + 17, t)                    # firtina buyudukce kamera geri acilir
        cam = Cam((KX + 46 * (1 - zo), -112 - 16 * zo, 0), 1.62 - .64 * zo, -8, 12 + 12 * zo, 760, 0, kick) if three else Cam((104, -122), 1.24, kick=kick)
        RK, RV = K.pose(t, w), V.pose(t, w)
        dr = Draw(cam)
        if three:
            c, y = (KX, 0, 0), yaw_at(t)
            g = smooth(SPIN + 8, SPIN + 26, t) * (1 - .55 * smooth(REL, CUT, t))
            ST = [(-8, 74, 250, 15, KJ_RED), (-44, 112, 210, 9, DARK), (-86, 150, 290, 20, KJ_RED), (-128, 196, 190, 8, DARK), (-168, 226, 260, 17, KJ_RED), (-214, 262, 200, 9, KJ_RED)]

            def storm(front):
                if g <= 0:
                    return
                for m, (yy, rd, ln, wd, col) in enumerate(ST):
                    s = min(1.0, max(0.0, g * 1.9 - m * .16))
                    if s > 0:
                        arc(dr, yy, rd * (.72 + .28 * s), y - 30 * m - ln * s, y - 30 * m, wd * s, col, front, c)
            storm(False)
            for _, R_, col in sorted([(cam.view(RV["hip"])[2], RV, BLACK), (cam.view(RK["chest"])[2], RK, KJ_RED)], key=lambda q: -q[0]):
                dr.fig(R_, col, 2.0)
            storm(True)
        else:
            ground(dr)
            title(dr, "SPIRALING STORM", i - 3, 21, size=44)
            if 28 <= t < RUN + 4:                              # konusma: sinema seritleri + soz
                u = smooth(28, 33, t) * (1 - smooth(RUN - 1, RUN + 4, t))
                if u > 0:
                    dr.flat((-20, 48 * u - 40), (W + 20, 48 * u - 40), 80, BLACK)
                    dr.flat((-20, H + 40 - 48 * u), (W + 20, H + 40 - 48 * u), 80, BLACK)
                if t < RUN - 2:
                    p = cam.scr(RK["head"])
                    text(dr, "COME AT ME!", p[0] + 44, p[1] - 62, 30, KJ_RED, reveal=min(1, (t - 28) / 9))
            if -1 <= t - PUNCH <= 1.5:                         # bosa giden yumrugun izi
                dr.tail([V.pose(t - q)["hr"] for q in (3, 2.2, 1.4, .7)] + [RV["hr"]], 16, (0x3A, 0x3A, 0x42), 3)
            dr.fig(RV, BLACK)
            for e, lb in ((H1, "hr"), (H2, "hl")):
                if -1.6 <= t - e <= .5:
                    dr.tail([K.pose(t - q)[lb] for q in (2, 1.5, 1, .5)] + [RK[lb]], 18, KJ_RED, 3)
            dr.fig(RK, KJ_RED)
            for e, lb, s in ((H1, "hr", 62), (H2, "hl", 84)):
                if 0 <= since(e) < 4:
                    dr.burst(K.pose(e)[lb], since(e), s, e, d=-.1)
            if CUT <= t < REL + 13:
                dr.lines(i, 7, (0xC4, 0xC4, 0xCA), 90, 330, 6)
            for q, s in ((REL + 10, 1.2), (REL + 18, 1.7)):
                if 0 <= since(q) < 6:
                    x = RV["hip"][0]
                    dr.scuff(x, i + q, 8 - since(q), -1, size=s)
                    dr.scuff(x + 20, i + q + 50, 7 - since(q), 1, size=s)
            if RUN + 2 < t < RUN + 20 and int(t) % 5 < 2:
                dr.scuff(RV["hip"][0] + 14, i // 2, 3, 1)
        if three and 0 <= since(REL) < 4:
            dr.burst(K.pose(REL, 1)["hr"], since(REL), 120, 6, d=0)
        out.append(make(dr.items))
    return out
