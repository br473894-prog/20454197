"""KJ rework 11: UNLIMITED FLEX WORKS (sira kullanicinin ikinci tarifinden).
KJ ayaga kalkar; "BECAUSE WITH THIS... IT'S OVER!"; alkis, her yer kararir; default dance ("KJ'S 21 SERIES"); alkisla biter,
her yer aydinlanir ve uzaya doner; doner, durur; gercekligi cam gibi kirar; isim karti; onune cikan her seyi yok eden dev yumruk."""
import math
import random

from kj_motor import *  # noqa: F401,F403
from kj_awaken import bars, wave
from kj_bomb import chunk
from kj_ravage import eyes
from kj_ruin import zap
from kj_seasons import fist
from kj_storm import arc

B, NB = 10, 16                                                 # dans: vurus basina kare, vurus sayisi
EYE, OVER = 48, 82
OPEN = OVER + 24
CLAP1 = OPEN + 15
D0 = CLAP1 + 16
VSEE, VSEE_E = D0 + 10 * B + 5, D0 + 12 * B + 5                # rakibin bakisi: iki vurusluk kesme
CLAP2 = D0 + NB * B + 4
SPIN = CLAP2 + 14
STOP = SPIN + 34
SIDE = STOP + 15
P1 = SIDE + 9
BRK = P1 + 26
CARD = BRK + 20
CHG = CARD + 32
SEE = CHG + 42
DASH = SEE + 11
P2 = DASH + 13
WIDE = P2 + 1
CALM = P2 + 66
TURN = CALM + 30
WALK = TURN + 10
END = WALK + 74
TURQ, DARK, SOIL = (0x35, 0xF0, 0xE6), (0x1C, 0x04, 0x06), (0x2C, 0x2C, 0x30)
BG_SPACE, BG_CHG = 17, 15
SPD = 48                                                       # sok cephesinin kare basina yolu
VX = 196
KX = -150
HITP = (72, -150, 0)                                           # yumrugun "gerceklige" carptigi yer


def dance():
    """Default dance, onden: 1) iki kol birlikte yana savrulur 2) kol-diz pompasi 3) comelip dizler acik/kapali, eller capraz
    4) yana tekme; son vurusta kollar acilir ve alkis. s ekseni KJ'nin SAGI (+), dunyada -z."""
    K = Fig(KJ_RED, x=0, h=92, lean=2, chest=4, neck=0, rh=(42, 6, 5), lh=(42, 6, -5), rf=(-2, 0, -12), lf=(4, 0, 12))
    k = K.k
    foot = {"rf": (-2, 0, -12), "lf": (4, 0, 12)}

    def go(ft, t0, t1, to, lift=9):
        p = foot[ft]
        k(t0, **{ft: p})
        k((t0 + t1) / 2, **{ft: ((p[0] + to[0]) / 2, min(p[1], to[1]) - lift, (p[2] + to[2]) / 2)})
        k(t1, **{ft: to})
        foot[ft] = to

    def pose(t, hold=3, **kw):
        k(t, **kw)
        k(t + hold, **kw)
    k(D0 - 5, h=92, z=0, tw=0, lean=2, chest=4, neck=0, rh=(42, 6, 5), lh=(42, 6, -5), yaw=0)
    for q in range(4):                                         # 1) savrulma
        t, s = D0 + q * B, 1 if q % 2 == 0 else -1
        pose(t + 4, 2, h=80, z=-13 * s, tw=-24 * s, lean=8, chest=5, neck=-4, yaw=-10 * s,
             rh=(26, -8 if s > 0 else -30, 62 if s > 0 else -26), lh=(26, -30 if s > 0 else -8, 26 if s > 0 else -62))
        k(t + 9, h=92, z=0, rh=(30, -48, 16), lh=(30, -48, -16), tw=0)
        ft = "lf" if s > 0 else "rf"                           # bos ayak yana dokunur
        go(ft, t - 1, t + 4, (4, 0, 34 * s), 6)
        go(ft, t + 5, t + 9, (4 if s > 0 else -2, 0, 12 * s), 6)
    for q in range(4):                                         # 2) kol yukari, karsi diz yukari
        t, s = D0 + (4 + q) * B, 1 if q % 2 == 0 else -1
        up, dn = (16, 66, 26 * s), (30, -26, -34 * s)
        pose(t + 4, 2, h=90, z=-8 * s, tw=12 * s, lean=0, chest=-2, neck=2, yaw=8 * s, rh=up if s > 0 else dn, lh=dn if s > 0 else up)
        k(t + 9, h=82, z=0, tw=0, rh=(34, 8, 24), lh=(34, 8, -24), lean=4)
        ft = "lf" if s > 0 else "rf"
        go(ft, t - 1, t + 4, (34, -44, 16 * s), 4)
        go(ft, t + 6, t + 9, (4 if s > 0 else -2, 0, 12 * s), 0)
    for q in range(8):                                         # 3) comelis: yarim vurusta bir acik/kapali
        t, op = D0 + 8 * B + q * B / 2, q % 2 == 0
        w = 38 if op else 13
        sd = 34 if op else -13
        k(t + 3, h=62 if op else 58, z=0, lean=34, chest=14, neck=-34, yaw=0, tw=0, rh=(16, -62, sd), lh=(20, -62, -sd))
        go("rf", t, t + 3, (0, 0, -w), 5)
        go("lf", t, t + 3, (0, 0, w), 5)
        k(t + 4, h=62 if op else 58)
    for q in range(3):                                         # 4) yana tekme, kollar karsi yana
        t, s = D0 + (12 + q) * B, 1 if q % 2 == 0 else -1
        pose(t + 4, 2, h=91, z=14 * s, lean=2, chest=2, neck=0, tw=-14 * s, yaw=6 * s,
             rh=(18, 26 if s < 0 else -6, 60 if s < 0 else -34), lh=(18, -6 if s < 0 else 26, 34 if s < 0 else -60))
        k(t + 9, h=80, z=0, tw=0, rh=(34, -14, 22), lh=(34, -14, -22), lean=8)
        ft, o = ("rf", "lf") if s > 0 else ("lf", "rf")
        go(o, t - 1, t + 2, (0, 0, 9 * s), 4)
        go(ft, t, t + 4, (6, -46, -74 * s), 0)
        go(ft, t + 6, t + 9, (0, 0, -12 * s), 0)
    # son vurus: kollar iki yana acilir, alkis
    k(CLAP2 - 6, h=82, z=0, lean=-4, chest=-6, neck=6, yaw=0, tw=0, rh=(6, 26, 70), lh=(6, 26, -70))
    k(CLAP2 - 3, h=80, lean=-5, chest=-7, rh=(2, 28, 72), lh=(2, 28, -72))
    go("lf", D0 + 15 * B - 1, D0 + 15 * B + 3, (4, 0, 16), 4)
    k(CLAP2, "hit", rh=(46, 8, 4), lh=(46, 8, -4))
    k(CLAP2, h=84, lean=10, chest=8, neck=-8)
    k(CLAP2 + 5, h=88, lean=6, chest=6, neck=-3)
    k(SPIN, h=88, lean=6, chest=6, neck=-3, rh=(46, 8, 4), lh=(46, 8, -4))
    return K


SPINY = [(SPIN, 0), (SPIN + 7, -34), (SPIN + 16, 250), (SPIN + 24, 690), (STOP - 2, 1040), (STOP + 2, 1092), (STOP + 6, 1080)]


def spin_yaw(t):
    return curve([(a, b, "m") for a, b in SPINY], t)


def scene():
    # ---- 1) kalkis: tek diz ustunde, basi egik
    A = Fig(KJ_RED, x=KX, h=54, lean=16, chest=16, neck=30, rh=(30, -44, 0), lh=(24, -58, 0), rf=(KX - 52, 0, 0), lf=(KX + 26, 0, 0))
    a = A.k
    A.hold(13, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    a(17, h=50, lean=24, chest=18, neck=30)
    a(28, x=KX + 4, h=84, lean=12, chest=12, neck=22, rh=(18, -64, 0), lh=(10, -70, 0))
    A.step("rf", 24, 33, KX - 14, lift=6)
    a(38, x=KX + 2, h=97, lean=3, chest=8, neck=16, rh=(10, -70, 0), lh=(3, -73, 0))
    a(44, neck=6, chest=6)
    # alkis hazirligi (onden)
    a(OPEN - 1, x=KX + 2, h=97, lean=3, chest=6, neck=2, rh=(10, -70, 0), lh=(3, -73, 0))
    a(OPEN + 11, h=94, lean=-4, chest=-6, neck=6, rh=(4, 26, 70), lh=(4, 26, -70))
    a(CLAP1 - 3, h=93, lean=-5, chest=-7, rh=(0, 28, 72), lh=(0, 28, -72))
    a(CLAP1, "hit", rh=(46, 8, 4), lh=(46, 8, -4))
    a(CLAP1, h=90, lean=9, chest=8, neck=-8)
    a(CLAP1 + 7, h=93, lean=5, chest=6, neck=-2, rh=(44, 7, 4), lh=(44, 7, -4))
    D = dance()
    # ---- 2) donus, kirma, dev yumruk
    K = Fig(KJ_RED, x=KX, h=88, lean=6, chest=6, neck=-3, rh=(46, 8, 4), lh=(46, 8, -4), rf=(KX, 0, -12), lf=(KX + 4, 0, 16), pitch=0)
    V = Fig(BLACK, x=VX, h=88, yaw=180, lean=13, chest=12, neck=4, rf=(VX + 26, 0, 0), lf=(VX - 24, 0, 0), rh=(28, -16, 4), lh=(38, -10, -4), pitch=0)
    k, v = K.k, V.k
    K.hold(SPIN, *K.ch)
    k(SPIN + 7, h=76, lean=10, chest=8, rh=(30, -14, -30), lh=(20, -20, -62), tw=-20)
    k(SPIN + 14, h=94, lean=0, chest=2, neck=0, rh=(6, 4, 74), lh=(6, 4, -74), tw=0)
    k(STOP - 6, h=95, rh=(4, 8, 75), lh=(4, 8, -75), lean=-2)
    for t_, y in SPINY:
        k(t_, yaw=y)
    # ayaklar: donerken ayak uclarinda kucuk adimlar
    ang, y0 = {"rf": -90, "lf": 90}, 0
    q_ = lambda an, r=13, y=0: (KX + r * math.cos(math.radians(an)), y, r * math.sin(math.radians(an)))
    when = lambda y: next((SPIN + 7 + e * .25 for e in range(400) if spin_yaw(SPIN + 7 + e * .25) >= y), STOP + 6)
    while y0 < 1000:
        for ft, s in (("lf", 0), ("rf", 90)):
            t0, t1 = when(y0 + s), when(y0 + s + 90)
            if t1 > STOP - 3:
                continue
            k(t0, **{ft: q_(ang[ft])})
            k((t0 + t1) / 2, **{ft: q_(ang[ft] + 90, 18, -7)})
            ang[ft] += 180
            k(t1, **{ft: q_(ang[ft])})
        y0 += 180
    # durus: genis basar, sag yumruk geride
    K.hold(STOP - 3, "rf", "lf")
    k(STOP - 1, rf=(KX - 26, -8, 6), lf=(KX + 26, -8, -6))
    k(STOP + 1, rf=(KX - 42, 0, 10), lf=(KX + 46, 0, -8))
    k(STOP + 2, h=68, lean=-8, chest=-10, neck=12, tw=-32, rh=(-56, 10, 30), lh=(62, 8, -12))
    k(STOP + 7, h=74, lean=-9, chest=-11, neck=14, tw=-34, rh=(-60, 14, 30), lh=(64, 10, -12))
    k(P1 - 5, x=KX - 4, h=71, lean=-11, chest=-13, neck=15, tw=-38, rh=(-63, 16, 30), lh=(64, 10, -12))
    K.hold(P1 - 6, "lf", "rf")
    K.step("lf", P1 - 5, P1 - 1, 6, lift=9)
    k(P1 - 1, rf=(-124, -8, 0))
    k(P1, x=-40, h=80, lean=24, chest=12, neck=-20, tw=32, lh=(-24, -40, -14), rf=(-97, 0, 0))
    k(P1, "hit", rh=(78, 6, 0))
    K.touch(P1, BRK - 3, "rh", lambda t: HITP, 2)
    k(P1 + 3, x=-38, h=79, lean=26, chest=13, neck=-21)
    k(BRK - 4, x=-38, h=79, lean=26, chest=13, neck=-21, tw=32, lh=(-26, -38, -14), rh=(77, 6, 0))
    k(BRK - 2, x=-44, h=78, lean=22, tw=24, rh=(66, 4, 0))     # yumrugu iterek kirar
    k(BRK, x=-30, h=78, lean=28, chest=14, neck=-23, tw=34, rh=(78, 4, 0))
    k(CARD - 1, x=-30, h=78, lean=28, chest=14, neck=-23, tw=34, rh=(77, 2, 0), lh=(-26, -38, -14))
    # dev yumruk hazirligi
    k(CHG - 1, x=-30, h=78, lean=20, chest=10, neck=-14, tw=20, rh=(60, 0, 6), lh=(-10, -40, -14))
    k(CHG + 9, x=-50, h=70, lean=-9, chest=-11, neck=14, tw=-34, rh=(-60, 14, 30), lh=(64, 10, -12))
    k(CHG + 14, h=72, lean=-8, chest=-10, tw=-32, rh=(-58, 13, 29))
    k(P2 - 5, x=-54, h=68, lean=-12, chest=-14, neck=16, tw=-40, rh=(-64, 17, 30), lh=(64, 10, -12))
    K.hold(P2 - 6, "rf", "lf")
    K.step("rf", P2 - 5, P2 - 1, 40, lift=9)
    K.step("lf", P2 - 4, P2, 136, lift=6)
    k(P2, x=84, h=80, lean=27, chest=13, neck=-22, tw=32, lh=(-24, -38, -14))
    k(P2, "hit", rh=(78, 6, 0))
    K.touch(P2, P2 + .8, "rh", lambda t: add(V.pose(t)["chest"], (-9, 6, 0)), 1.6)
    k(P2 + 4, x=90, h=79, lean=29, chest=14, neck=-23, rh=(77, 2, 0))
    k(CALM + 8, x=90, h=79, lean=28, chest=14, neck=-23, tw=32, rh=(77, 1, 0), lh=(-22, -40, -14))
    # ---- sonrasi: kol iner, dogrulur, doner ve yurur gider (yaw 1080 = 0)
    K.hold(CALM + 12, "rf", "lf")
    K.step("rf", CALM + 13, CALM + 20, 78, lift=5)
    k(CALM + 23, x=102, h=97, lean=3, chest=7, neck=2, tw=0, rh=(10, -70, 0), lh=(3, -73, 0))
    k(TURN, x=102, h=97, neck=8, yaw=1080, lean=3, chest=7)
    K.hold(TURN - 2, "rf", "lf")
    K.step("lf", TURN, TURN + 5, 98, lift=5, z=10)
    K.step("rf", TURN + 4, TURN + 9, 108, lift=5)
    k(TURN + 9, yaw=1260, x=100)
    K.step("lf", TURN + 5, WALK - .5, 78, lift=5)
    n, d, st = 8, 66, 9
    foot = {"rf": 108, "lf": 78}
    for q in range(n):
        t_ = WALK + q * st
        ft = "rf" if q % 2 == 0 else "lf"
        foot[ft] = 100 - d * (q + 1) - 24
        K.hold(t_, "rf", "lf")
        K.step(ft, t_, t_ + st - .5, foot[ft], lift=8)
        s = 1 if q % 2 == 0 else -1
        k(t_ + st * .5, h=97)
        k(t_ + st, x=100 - d * (q + 1), h=93, rh=(4 - 15 * s, -71, 0), lh=(4 + 15 * s, -71, 0))
    # ---- rakip: dansa bakarken gardi iner; sonra anlar
    V.hold(VSEE + 2, "h", "lean", "chest", "neck", "rh", "lh")
    v(VSEE + 9, h=96, lean=2, chest=6, neck=6, rh=(10, -70, 4), lh=(6, -72, -4))
    V.hold(P1 - 4, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    v(P1, h=92, lean=0, chest=2, neck=-4, rh=(20, -50, 6), lh=(26, -44, -6))
    v(P1 + 5, x=VX + 6, h=80, lean=2, chest=6, neck=2, rh=(34, 24, 6), lh=(38, 14, -6))
    V.hold(P2 - 1, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    v(P2, air=0, ra=(20, -80, 0), la=(36, -70, 0))
    v(P2 + .5, air=1)
    v(P2 + 2, x=VX + 40, h=88, lean=26, chest=20, neck=18, rh=(66, -4, 0), lh=(64, -18, 0), ra=(48, -72, 0), la=(58, -58, 0))
    v(P2 + 9, "l", x=VX + 1300, h=130, pitch=-20)
    return K, V, A, D


# ---------------------------------------------------------------- catlayan gerceklik
def web(seed=5, n=15, rings=(26, 74, 150, 262, 420, 640, 980)):
    r = random.Random(seed)
    A = [math.tau * (i + r.uniform(-.44, .44)) / n for i in range(n)]
    return [[(d * r.uniform(.84, 1.16) * math.cos(a + (b := r.uniform(-.13, .13))), d * r.uniform(.84, 1.16) * math.sin(a + b)) for d in rings] for a in A]


WEB = web()
REACH = [9, 4, 9, 5, 3, 9, 6, 4, 9, 3, 9, 5, 4, 9, 6]               # isinlar farkli yerde biter: ag degil kirik
FALL_ = [(2, 0), (9, 1), (5, 1), (12, 0), (0, 2), (7, 2), (13, 2), (3, 2)]   # sirayla dokulen gozler


def glass(dr, c, u, col=TURQ, core=WHITE, k=1.0):
    """Cam catlagi: isinlar u ile disa kosar, aralarini kisa kenarlar baglar."""
    m = len(WEB[0])
    lim = u * m
    for w0, cc in ((11, col), (4, core)):
        for i, ray in enumerate(WEB):
            q = (0.0, 0.0)
            for j, p in enumerate(ray):
                if j >= min(lim, REACH[i]):
                    break
                e = min(1, lim - j)
                b = (q[0] + (p[0] - q[0]) * e, q[1] + (p[1] - q[1]) * e)
                dr.flat((c[0] + q[0], c[1] + q[1]), (c[0] + b[0], c[1] + b[1]), max(1.2, k * w0 * (1 - j / (m + .6)) ** 1.2), cc)
                if e >= 1 and (i * 7 + j * 3) % 5 < 2 and j < min(REACH[i], REACH[(i + 1) % len(WEB)]):
                    o = WEB[(i + 1) % len(WEB)][j]
                    dr.flat((c[0] + p[0], c[1] + p[1]), (c[0] + o[0], c[1] + o[1]), max(1.2, k * w0 * .6 * (1 - j / (m + 2))), cc)
                q = p


def shards(dr, c, a):
    """Kirilan uzay parcalari: her goz ayri ucar, doner, duser."""
    pal = ((0x2B, 0x12, 0x40), (0x47, 0x1E, 0x5E), (0x18, 0x0C, 0x2C), (0x6A, 0x2C, 0x74), (0x1E, 0x24, 0x4A))
    for i in range(len(WEB)):
        for j in range(1, len(WEB[0]) - 1):
            A, B = WEB[i], WEB[(i + 1) % len(WEB)]
            P = [A[j], B[j], B[j + 1], A[j + 1]]
            m = (sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4)
            r = random.Random(i * 31 + j)
            d = math.hypot(*m)
            v = r.uniform(16, 44)
            x = c[0] + m[0] + (m[0] / d * v + 13) * a
            y = c[1] + m[1] + m[1] / d * v * .8 * a + .55 * a * a
            z = max(0, 1 - a / r.uniform(17, 30))
            if z <= .06 or not (-160 < x < W + 160 and -160 < y < H + 160):
                continue
            z *= .86
            t, sq = r.uniform(-.13, .13) * a, math.cos(r.uniform(.05, .2) * a)
            Q = []
            for p in P:
                px, py = (p[0] - m[0]) * z * sq, (p[1] - m[1]) * z
                Q.append((x + px * math.cos(t) - py * math.sin(t), y + px * math.sin(t) + py * math.cos(t)))
            fill(dr, Q, pal[(i * 3 + j) % 5])
            dr.flat(Q[0], Q[1], 3, TURQ)
            dr.flat(Q[1], Q[2], 2, WHITE)


def fill(dr, P, col, step=9):
    y0, y1 = min(p[1] for p in P), max(p[1] for p in P)
    n = max(1, min(16, int((y1 - y0) / step)))
    h = (y1 - y0) / n
    for q in range(n):
        y = y0 + h * (q + .5)
        X = [A[0] + (B[0] - A[0]) * (y - A[1]) / (B[1] - A[1]) for A, B in zip(P, P[1:] + P[:1]) if (A[1] - y) * (B[1] - y) < 0]
        if len(X) >= 2 and max(X) - min(X) > 2:
            w = min(h + 1.5, max(X) - min(X))
            dr.flat((min(X) + w / 2, y), (max(X) - w / 2, y), w, col)


# ---------------------------------------------------------------- yarilan yer
def trench(x, front):
    if x < 168 or x > front + 60:
        return 0.0
    if x > front:                                              # onunde kabaran toprak
        return -46 * math.sin(math.pi * (x - front) / 60)
    return 84 * min(1, (x - 168) / 90) ** .7 * (1 + .12 * math.sin(x * .031) + .07 * math.sin(x * .11))


def land(dr, front):
    r = random.Random(4)
    dr.seg((-900, 8.5, 0), (168, 8.5, 0), 3.4, (0xB4, 0xB4, 0xB8))
    X = [168 + 24 * q for q in range(50)]
    P = [(x, trench(x, front) + 8.5 + (r.uniform(-6, 6) if trench(x, front) else 0 * r.random()), 0) for x in X]
    for a, b in zip(P, P[1:]):
        fl = trench(a[0], front) == 0 and trench(b[0], front) == 0
        dr.seg(a, b, 3.4 if fl else 8, (0xB4, 0xB4, 0xB8) if fl else SOIL)
    for q in range(30):
        x = 190 + 36 * q + r.uniform(-9, 9)
        an, L, y = math.radians(90 - r.uniform(-28, 52)), r.uniform(26, 96), 0
        if x < front:
            p = (x, trench(x, front) + 12)
            for m in range(2):
                an += r.uniform(-.4, .4)
                e = (p[0] + L / 2 * math.cos(an), p[1] + L / 2 * math.sin(an))
                dr.seg((*p, 0), (*e, 0), 7 * (1 - m / 2), SOIL, wb=7 * (1 - (m + 1) / 2) + 1, parts=2)
                p = e


def rocks():
    r, out = random.Random(15), []
    for i in range(30):
        x = 215 + 27 * i + r.uniform(-14, 14)
        big = i % 3 == 0
        L = r.uniform(76, 136) if big else r.uniform(28, 62)
        out.append((x, (x - 190) / SPD, r.uniform(8, 42), r.uniform(190, 420) if big else r.uniform(260, 640), r.uniform(38, 54), L, L * r.uniform(.5, .7), r.uniform(-1, 1), r.uniform(-.05, .05), i))
    return out


ROCKS = rocks()


def draw_rocks(dr, a, front):
    for x0, t0, dx, up, T, L, w, d0, dw, i in ROCKS:
        e = a - t0
        if e < 0:
            continue
        u = min(1, e / T)
        x = x0 + dx * u * 2.4
        y = -up * (1 - abs(1 - 2 * u) ** 2.3) + (trench(x, front) - w * .28) * u + trench(x0, front) * (1 - u)
        chunk(dr, x, y, L, w, d0 + dw * min(e, T), i)



# ---------------------------------------------------------------- yolundaki sehir
def city():
    r, out, x = random.Random(9), [], 478
    for i in range(8):
        w = r.uniform(52, 92)
        h = r.uniform(150, 390)
        bits = [(r.uniform(-.4, .4) * w, -h * (m + .5) / 6, r.uniform(62, 110), r.uniform(30, 54), r.uniform(9, 24), r.uniform(-17, -3), r.uniform(0, 3), r.uniform(-.16, .16)) for m in range(6)]
        out.append((x + w / 2, w, h, bits, i))
        x += w + r.uniform(8, 34)
    return out


CITY = city()


def draw_city(dr, a, front):
    """Uzakta duran binalar; cephe degince parcalanir, molozu saga savrulur."""
    G, L = (0x9A, 0x9A, 0xA2), (0x4C, 0x4C, 0x54)
    for x, w, h, bits, i in CITY:
        e = a - (x - w / 2 - 190) / SPD
        if front < x - w / 2:
            n = max(4, int(w / 11))
            b = w / n
            for q in range(n):
                X = x - w / 2 + b * (q + .5)
                dr.seg((X, -b / 2, 0), (X, -h + b / 2, 0), b + 1.5, G)
            P = [(x - w / 2, 0, 0), (x - w / 2, -h, 0), (x + w / 2, -h, 0), (x + w / 2, 0, 0)]
            for A, B_ in zip(P, P[1:]):
                dr.seg(A, B_, 5, L)
            r = random.Random(i)
            for q in range(int(h / 34)):
                for m in (-.25, .22):
                    if r.random() < .7:
                        dr.seg((x + m * w - 6, -24 - 34 * q, 0), (x + m * w + 6, -24 - 34 * q, 0), 9, L)
        elif e >= 0:
            for dx, y, L_, w_, vx, vy, d, dw in bits:
                Y = y + vy * e + .62 * e * e
                if Y < 40:
                    chunk(dr, x + dx + vx * e, Y, L_, w_, d + dw * e, i * 9 + int(-y))


def floor(dr, u, c=(0, 0)):
    """Karanlikta dans yeri: koyu kirmizi isik lekesi, vurusta hafif genisler."""
    if u <= 0:
        return
    p = (c[0], 9, c[1])
    m, k = dr.cam.scr(p), dr.cam.f / dr.cam.view(p)[2]
    rx, ry = 150 * u * k, 17 * u * k
    for q in range(-6, 7):
        L = rx * math.sqrt(1 - (q / 6.6) ** 2)
        y = m[1] + q * ry / 6.6
        dr.flat((m[0] - L, y), (m[0] + L, y), ry / 3.3 + 1.5, (0x2C, 0x07, 0x0B))


def clap(dr, p, a, col, n=9):
    """Alkis sesi: ellerin cevresinde uc karelik kisa, esit olmayan cizgiler."""
    if not 0 <= a < 4:
        return
    r = random.Random(3)
    c = dr.cam.scr(p)
    for q in range(n):
        an = math.tau * (q + r.uniform(-.3, .3)) / n
        r0, L = 34 + 22 * a, r.uniform(24, 62) * (1, 1, .7, .4)[int(a)]
        d = (math.cos(an), math.sin(an))
        dr.needle((c[0] + d[0] * r0, c[1] + d[1] * r0), (c[0] + d[0] * (r0 + L), c[1] + d[1] * (r0 + L)), 9 - 1.6 * a, col, 5, 1)


def mid(R):
    return lerp(R["hr"], R["hl"], .5)


def spin_trail(dr, K, t, R, front):
    sp = spin_yaw(t) - spin_yaw(t - 1)
    if sp < 9 or t >= STOP - 1:
        return
    a = spin_yaw(t)
    n = min(210, 3.4 * sp)
    for m, (off, j) in enumerate(((-90, "hr"), (90, "hl"))):
        for dy, rad, w, col, k in ((0, 0, 17, KJ_RED, 1), (13, -9, 8, WHITE, .7), (-16, 7, 6, TURQ, .85)):
            q = math.hypot(R[j][0] - R["hip"][0], R[j][2] - R["hip"][2]) + rad
            arc(dr, R[j][1] + dy, q, a + off - n * k, a + off - 6, w, col, front, R["hip"])


def frames():
    K, V, A, D = scene()
    tl = Timeline(END)
    tl.stop(P1, 5)
    tl.stop(BRK, 4)
    tl.stop(P2, 7)
    T = tl.build()
    I = {e: tl.idx(e) for e in (EYE, OVER, OPEN, CLAP1, D0, VSEE, CLAP2, SPIN, STOP, SIDE, P1, BRK, CARD, CHG, SEE, DASH, P2, CALM)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        if t < EYE:                                            # ---- KJ ayaga kalkar
            dr = Draw(Cam((22, -128), 1.06))
            ground(dr)
            dr.fig(V.pose(t), BLACK)
            dr.fig(A.pose(t), KJ_RED)
            out.append(make(dr.items))
            continue
        if t < OPEN:                                           # ---- bakis + soz
            a = since(EYE)
            dr = Draw(Cam((0, 0)))
            eyes(dr, a, 40, 2, 8, 0, WHITE if t >= OVER else None)
            if t < OVER:
                bars(dr, smooth(0, 5, a))
                s = "BECAUSE WITH THIS..."
                if a >= 5:
                    text(dr, s, W / 2 - text_w(s, 26) / 2, 443, 26, WHITE, w=5, reveal=min(1, (a - 4) / 18))
            else:
                s, z = "IT'S OVER!", 1 + .4 * (1 - min(1, since(OVER) / 3)) ** 2
                size = 84 * z
                for c, w in ((BLACK, .36), (WHITE, .2)):
                    text(dr, s, W / 2 - text_w(s, size) / 2 + 8, 400 - size / 2, size, c, w=size * w)
            out.append(make(dr.items))
            continue
        if t < D0:                                             # ---- alkis: her yer kararir
            a = since(CLAP1)
            R = A.pose(t, 1)
            dr = Draw(Cam((KX, -122, 0), 1.3, 90, -5, 640))
            c = dr.cam.scr(mid(R))
            if 1 <= a < 5:                                     # karanlik ellerden yayilir
                dr.flat(c, (c[0] + .1, c[1]), (0, 170, 460, 900, 1300)[a], BLACK)
            if a >= 7:
                floor(dr, smooth(7, 13, a), (KX, 0))
            dr.fig(R, KJ_RED, 3.0)
            clap(dr, mid(R), a, KJ_RED if a < 1 else WHITE)
            out.append(make(dr.items, BG_BLACK if a >= 5 else BG_WHITE))
            continue
        if VSEE <= t < VSEE_E:                                 # ---- rakip bakakalir
            dr = Draw(Cam((VX - 6, -140, 0), 1.7, -58, 3, 420))
            dr.fig(V.pose(t, 1), (0x26, 0x26, 0x2C), 3.0)
            out.append(make(dr.items, BG_BLACK))
            continue
        if t < SPIN:                                           # ---- default dance
            f, a = t - D0, since(CLAP2)
            R = D.pose(t, 1)
            sec = min(3, int(f // (4 * B)))
            cam = (Cam((0, -112, 0), 1.3, 90, -6, 640), Cam((0, -112, 0), 1.45, 52, -4, 560, 2), Cam((0, -86, 0), 1.6, 90, -14, 480), Cam((0, -112, 0), 1.3, 90, -6, 640))[sec]
            dr = Draw(cam)
            c = cam.scr(mid(R))
            if a < 4:
                floor(dr, 1 + .07 * max(0, 1 - ((f - 4) % B) / 5))
            if f < 4 * B:
                s = "KJ'S 21 SERIES"
                size = 50 * (1 + .4 * (1 - min(1, f / 3)) ** 2)
                text(dr, s, W / 2 - text_w(s, size) / 2 + 6, 50 - size / 2, size, WHITE, w=size * .19, shadow=((4, 4), KJ_RED))
            if 1 <= a < 5:                                     # aydinlik ellerden yayilir
                dr.flat(c, (c[0] + .1, c[1]), (0, 200, 520, 1000, 1400)[a], WHITE)
            if a >= 5:
                dr.rays(c, 60 + 110 * (a - 5), 1000, 44, WHITE, 3, max(6, 120 - 22 * (a - 5)))
            dr.fig(R, KJ_RED, 3.0)
            clap(dr, mid(R), a, WHITE if a < 1 else BLACK, 11)
            out.append(make(dr.items, BG_SPACE if a >= 5 else BG_BLACK))
            continue
        if t < SIDE:                                           # ---- donus ve durus
            R = K.pose(t, 1)
            e = since(STOP)
            u = smooth(SPIN, STOP, t)
            dr = Draw(Cam((KX, -112, 0), 1.3 + .12 * u, 90 - 22 * u, -6, 640, 0, shake(e - 1, 9, 7)))
            spin_trail(dr, K, t, R, False)
            dr.fig(R, KJ_RED, 3.0)
            spin_trail(dr, K, t, R, True)
            if 0 <= e < 7:                                     # sert durus: havayi savurur
                r = random.Random(5)
                for m in range(9):
                    y, sd = -20 - 21 * m, (1, -1)[m % 2]
                    z0 = sd * (70 + 26 * e + r.uniform(0, 30))
                    dr.seg((KX, y, z0), (KX, y + r.uniform(-9, 9), z0 + sd * r.uniform(40, 110) * (1 - e / 7)), 9 * (1 - e / 7) + 1, (WHITE, KJ_RED, TURQ)[m % 3], wb=1, parts=4)
            out.append(make(dr.items, BG_SPACE))
            continue
        base = Cam((40, -142), 1.18)
        if t < CARD:                                           # ---- gercekligi kirar
            b1, bk = since(P1), since(BRK)
            RK, RV = K.pose(t), V.pose(t)
            c = base.scr(HITP)
            if b1 in (1, 2, 3) or bk in (1, 2):
                n = b1 if bk < 0 else 3 + bk
                ink, inv = ((WHITE, BLACK), (BLACK, WHITE), (WHITE, BLACK), (BLACK, WHITE), (WHITE, BLACK))[n - 1]
                dr = Draw(base, (ink, inv))
                glass(dr, c, (.35, .6, .8, 1, 1)[n - 1], ink, ink, 1.5 if n < 4 else 2.4)
                if n in (1, 4):
                    dr.rays(c, 150, 760, 30, ink, 2, 10)
                dr.fig(RV, BLACK)
                dr.fig(RK, KJ_RED)
                out.append(make(dr.items, BG_BLACK if inv == BLACK else BG_WHITE))
                continue
            cam = Cam((40, -142), 1.18, kick=shake(b1 - 4, 17, 14) if bk < 0 else shake(bk - 3, 20, 14))
            dr = Draw(cam)
            c1 = cam.scr(HITP)
            if bk < 3:
                if P1 - 5 < t <= P1:
                    dr.tail([K.pose(t - q)["hr"] for q in (3.5, 2.6, 1.8, .9)] + [RK["hr"]], 34, KJ_RED, 4)
                if b1 >= 4:                                    # catlak uc hamlede buyur, gozler dokulur
                    n = 0 if b1 < 9 else 3 if b1 < 16 else 5 if b1 < 23 else 8
                    for q, j in FALL_[:n]:
                        A_, B_ = WEB[q], WEB[(q + 1) % len(WEB)]
                        fill(dr, [(c1[0] + p[0], c1[1] + p[1]) for p in (A_[j], B_[j], B_[j + 1], A_[j + 1])], WHITE, 8)
                    glass(dr, c1, .5 if b1 < 9 else .66 if b1 < 16 else .84 if b1 < 23 else 1)
                dr.fig(RV, BLACK, 3.0)
                dr.fig(RK, KJ_RED, 3.0)
                if 4 <= b1 < 14:
                    r = random.Random(i // 2)
                    for m in range(7):
                        an = r.uniform(0, math.tau)
                        zap(dr, add(HITP, (30 * math.cos(an), 30 * math.sin(an), 0)), an, r.uniform(60, 160), 7, (TURQ, WHITE)[m % 2], r)
                if b1 == 0:
                    dr.burst(HITP, 0, 190, 5, TURQ)
                out.append(make(dr.items, BG_SPACE))
                continue
            ground(dr)                                         # uzay dokulur, arkasindan gercek dunya cikar
            dr.fig(RV, BLACK)
            dr.fig(RK, KJ_RED)
            shards(dr, c1, (bk - 3) * .9)
            out.append(make(dr.items))
            continue
        if t < CHG:                                            # ---- isim karti: kirik uzay
            a = since(CARD)
            z = 1 + .45 * (1 - min(1, a / 3)) ** 2
            dr = Draw(Cam((0, 0)))
            c = (W / 2 + 40, H / 2 - 6)
            for q, j in FALL_:
                if j:
                    A_, B_ = WEB[q], WEB[(q + 1) % len(WEB)]
                    fill(dr, [(c[0] + p[0], c[1] + p[1]) for p in (A_[j + 1], B_[j + 1], B_[j + 2], A_[j + 2])], BLACK, 8)
            glass(dr, c, 1, k=.8)
            for m, (s, y, size) in enumerate((("UNLIMITED", 118, 84), ("FLEX WORKS", 262, 80))):
                sz = size * z
                if m == 0:
                    dr.needle((-60, 236), (W + 60, 216), 40, KJ_RED, 14, 2, .4)
                x = W / 2 - text_w(s, sz) / 2 + 6
                text(dr, s, x, y - (sz - size) / 2, sz, BLACK, w=sz * .3)
                text(dr, s, x, y - (sz - size) / 2, sz, WHITE, w=sz * .2, shadow=((6, 6), KJ_RED))
            out.append(make(dr.items, BG_SPACE))
            continue
        if t < SEE:                                            # ---- dev yumruk hazirligi
            a = since(CHG)
            R = K.pose(t, 1)
            dr = Draw(Cam((-68 + 6 * smooth(8, 42, a), -122, 0), 1.42 + .2 * smooth(8, 42, a), -34, 7, 420, -3))
            p = R["hr"]
            for m, d in enumerate((0, 3)):                     # yere basinca yayilan beyaz halka
                e = a - 8 - d
                if 0 <= e < 15:
                    dr.ring((-50, -4, 0), 50 + 620 * (1 - math.exp(-e / 5)), (38, 16)[m] * math.exp(-e / 6), WHITE, (1, 0, 0), (0, 0, 1), n=34, seed=m)
            g = smooth(9, 26, a)
            f2 = a // 2
            for m in range(4):                                 # yumrugun cevresinde donen kirmizi iz
                if g > .1:
                    a0 = f2 * 1.1 + m * 1.9
                    dr.ring(add(p, (-16 * m + 10, 0, 0)), (24 + 13 * m) * (.6 + .4 * g), (15 - 2 * m) * g, KJ_RED if m % 2 == 0 else (0xFF, 0x5A, 0x48), (.35, 1, 0), (0, 0, 1), a0, a0 + 3.6, n=15, seed=m)
            dr.fig(R, KJ_RED, 3.0)
            r = random.Random(f2 + 7)
            for m in range(int(2 + 9 * g)):
                if a > 10:
                    an = r.uniform(.55 * math.pi, 1.72 * math.pi)
                    q = add(p, (12 * math.cos(an), 12 * math.sin(an), r.uniform(-12, 12)))
                    L = r.uniform(50, 150) * (.5 + .5 * g)
                    st = r.getstate()
                    zap(dr, q, an, L, 8, TURQ, r)
                    r.setstate(st)
                    zap(dr, q, an, L, 3, WHITE, r)
            out.append(make(dr.items, BG_CHG))
            continue
        if t < DASH:                                           # ---- rakip anlar
            dr = Draw(Cam((VX - 14, -142, 0), 1.75, -52, 4, 420, 4))
            r = random.Random(since(SEE) // 2)
            for m in range(5):
                q = (r.uniform(-20, 60), r.uniform(30, H - 30))
                for s in range(5):
                    e = (q[0] + r.uniform(30, 70), q[1] + r.uniform(-34, 34))
                    dr.flat(q, e, 7 - s, TURQ)
                    dr.flat(q, e, 2.5, WHITE)
                    q = e
            dr.fig(V.pose(t, 1), BLACK, 3.0)
            out.append(make(dr.items, BG_CHG))
            continue
        b2 = since(P2)
        RK = K.pose(t)
        if b2 < 7:                                             # ---- atilis ve darbe
            RV = V.pose(t)
            if 1 <= b2 <= 6:
                n = b2
                ink, inv = ((BLACK, WHITE), (WHITE, BLACK), (BLACK, WHITE), (WHITE, BLACK), (BLACK, WHITE), (WHITE, BLACK))[n - 1]
                dr = Draw(base, (ink, inv))
                p = base.scr(RK["hr"])
                if n in (1, 3):
                    dr.rays(p, 80, 900, 58, ink, n, 24)
                elif n == 2:
                    glass(dr, p, 1, ink, ink, 2.4)
                else:
                    for m in range(19):                        # saga bosalan ekran
                        y = (m - 9) * 24
                        dr.needle((p[0] - 150 + 11 * abs(m - 9), p[1] + y * .4), (W + 320, p[1] + y * 1.9), (36, 10, 22, 7)[(m + n) % 4], ink, 12, 1, .5)
                    for m in range(3):
                        dr.ring(add(RK["hr"], (30 + 60 * m, 0, 0)), 100 + 62 * m + 26 * (n - 4), 24 - 5 * m, ink, (.25, 0, 0), (0, 1, 0), seed=m)
                dr.fig(RV, BLACK)
                dr.fig(RK, KJ_RED)
                out.append(make(dr.items, BG_BLACK if inv == BLACK else BG_WHITE))
                continue
            dr = Draw(base)
            ground(dr)
            dr.fig(RV, BLACK)
            f = since(DASH)
            r = random.Random(f // 2)
            for m in range(8):
                zap(dr, RK["hr"], r.uniform(.5, 1.5) * math.pi, r.uniform(40, 120), 6, (TURQ, KJ_RED)[m % 2], r)
            if t > P2 - 5:
                dr.tail([K.pose(t - q)["hr"] for q in (3.5, 2.6, 1.8, .9)] + [RK["hr"]], 36, KJ_RED, 4)
            dr.fig(RK, KJ_RED)
            if b2 == 0:
                dr.burst(RK["hr"], 0, 190, 5, TURQ)
            out.append(make(dr.items))
            continue
        a = b2 - 7                                             # ---- dev yumruk her seyi siler
        calm = t >= CALM
        cam = Cam((170, -136), .82) if calm else Cam((330, -226), .62, kick=shake(a, 30, 20))
        front = 190 + SPD * a if not calm else 1500
        dr = Draw(cam)
        if not calm:
            for m, (d, w, col, h) in enumerate(((2, 80, DARK, 320), (4, 50, TURQ, 280), (6, 62, KJ_RED, 240), (9, 26, DARK, 200), (12, 24, TURQ, 160))):
                e = a - d
                if 0 <= e < 26:
                    wave(dr, RK["hr"][0] + 30 + SPD * e, -190, h * (.5 + .5 * min(1, e / 5)) + 9 * e, w * math.exp(-e / 15), col, .32, m)
        land(dr, front)
        draw_city(dr, a, front)
        draw_rocks(dr, a, front)
        if not calm and b2 < 13:
            dr.fig(V.pose(t), BLACK)
        if not calm and a < 27:                                # yumrugun kendisi: sehirden buyuk
            g = min(1, (a + 1) / 5)
            fist(dr, (RK["hr"][0] + 70 + 150 * g + SPD * a, -190 - 10 * g), 0, 90 + 230 * g, BLACK, .9 + .7 * g, i // 2)
        dr.fig(RK, KJ_RED, 3.0 if a < 14 else 0)
        if not calm and a < 16:
            for m in range(5):
                dr.scuff(60 - 26 * m, i + m, 4, -1, size=2.6 * math.exp(-a / 7))
        out.append(make(dr.items))
    return out
