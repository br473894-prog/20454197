"""KJ rework 10: FIVE SEASONS – poz, eline kirmizi-siyah duman dolar, sicrar ve yok olur; tepeden bakis: nisan halkasi rakibi kovalar;
KJ gokte belirir, bes dev yumruk iner; isim karti; sakin inis."""
import math
import random

from kj_motor import *  # noqa: F401,F403
from kj_awaken import card

CHARGE, JUMP, SKY, GONE, TOP = 28, 58, 63, 80, 89
LOCK = TOP + 60
SKY2 = TOP + 90
RAIN = SKY2 + 26
FT = [RAIN + 4, RAIN + 12, RAIN + 19, RAIN + 25, RAIN + 37]    # yumruklarin inis anlari
FX = [-170, 262, -46, 176, 64]
FS = [124, 134, 128, 138, 236]                                 # boylari; besinci en buyuk
CARD = FT[4] + 16
CALM = CARD + 28
END = CALM + 50
KX = -110
DARK, SOIL = (0x24, 0x04, 0x07), (0x2C, 0x2C, 0x30)
LK = [(-150, 60), (165, 96), (-60, -110), (150, -86), (20, 10)]         # tepeden kilit halkalari (x, z)


def scene():
    K = Fig(KJ_RED, x=KX, h=97, lean=3, chest=7, neck=6, rh=(10, -70, 0))
    V = Fig(BLACK, x=112, h=90, yaw=180, lean=9, chest=8, neck=2, rf=(138, 0, 0), lf=(88, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4))
    k, v = K.k, V.k
    # ---- poz: sag yumruk yuzunun onunde yukari, sol el on kolu kavrar
    K.hold(14, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    K.step("rf", 15, 21, KX - 38, lift=6)
    K.step("lf", 18, 24, KX + 30, lift=5)
    k(CHARGE, h=88, lean=-2, chest=2, neck=8, rh=(44, 26, 6), lh=(38, -12, -6))
    k(CHARGE + 4, rh=(43, 25, 6), lh=(37, -13, -6))
    K.hold(JUMP - 8, "x", "h", "lean", "chest", "neck", "rh", "lh")
    k(JUMP - 2, h=54, lean=26, chest=12, neck=-24, rh=(-30, -50, 6), lh=(-24, -52, -6))
    K.hold(JUMP - 1, "x", "rf", "lf")
    k(JUMP - 1, h=54, air=0, ra=(-10, -96, 0), la=(8, -94, 0))
    k(JUMP, "l", h=116, air=1, lean=0, chest=0, neck=4, rh=(14, 64, 6), lh=(4, -72, -6))
    k(JUMP + 4.5, "l", h=560)
    # gokte: yumruk yukarida, duman tasar
    k(SKY, "l", h=1300, x=0, pitch=0, rh=(16, 66, 10), lh=(-26, -58, -12), ra=(-10, -94, 0), la=(26, -70, 0))
    k(SKY + 12, h=1400, rh=(14, 68, 10))
    k(GONE, h=1406)
    # yeniden belirir: govde one egik, sag kol geride
    k(SKY2 - 1, h=1500, x=0)
    k(SKY2, "l", h=1500, x=0, lean=-8, chest=-10, neck=14, tw=-26, rh=(-46, 32, 26), lh=(56, -6, -14), ra=(-20, -88, 6), la=(30, -66, -6))
    k(RAIN - 7, h=1504, lean=-10, chest=-12, rh=(-50, 34, 28))
    k(RAIN - 3, h=1496, lean=26, chest=18, neck=-16, tw=30, rh=(60, -42, 0), lh=(-26, -40, -22))
    k(RAIN - 1, h=1494, lean=28, rh=(61, -44, 0))
    # sakin inis: solda, duzluge
    k(CARD + 2, h=900, x=-322, lean=2, chest=4, neck=6, tw=0, rh=(12, -66, 14), lh=(8, -68, -14), ra=(-6, -96, 4), la=(14, -90, -4))
    k(CALM + 2, h=330, x=-322)
    k(CALM + 14, h=100, x=-322)
    k(CALM + 13.5, air=1, rf=(-340, 0, 0), lf=(-304, 0, 0))
    k(CALM + 14, air=0, rf=(-340, 0, 0), lf=(-304, 0, 0))
    k(CALM + 17, h=84, lean=12, chest=8, neck=-4)
    k(CALM + 26, h=97, lean=3, chest=7, neck=2, rh=(10, -70, 0), lh=(3, -73, 0))
    k(CALM + 38, neck=7)
    # ---- rakip
    V.hold(CHARGE, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    V.step("rf", CHARGE + 4, CHARGE + 11, 162, lift=5)
    v(CHARGE + 13, x=126, h=87, lean=2, chest=4, neck=-4)
    V.hold(JUMP + 1, "x", "h", "lean", "chest", "neck", "rh", "lh")
    v(JUMP + 5, lean=-3, chest=-10, neck=-40)
    # yagmur sahnesi: her inis onu bir yana atar, besinci ustune iner
    v(RAIN - 1, x=64, h=90, yaw=180, pitch=0, air=0, lean=4, chest=0, neck=-38, rh=(30, -20, 4), lh=(36, -10, -4), rf=(90, 0, 0), lf=(38, 0, 0))
    v(RAIN - .5, x=64, h=90, lean=4, chest=0, neck=-38)
    a, b_, c, d, e = FT
    v(a, x=64, h=86, neck=-20)
    v(a + 3, x=92, h=78, lean=-4, chest=-6, neck=-4, rh=(50, 6, 4), lh=(48, -10, -4))
    V.step("rf", a, a + 4, 142, lift=8)
    V.step("lf", a + 3, a + 7, 92, lift=6)
    v(b_ - 1, x=112, h=84, lean=10, chest=8, neck=6)
    v(b_, air=0, ra=(20, -80, 0), la=(-10, -84, 0))
    v(b_ + 1, air=1)
    v(b_ + 4, x=70, h=128, pitch=34, lean=16, chest=10, neck=10, rh=(56, -20, 0), lh=(50, -34, 0), ra=(-34, -80, 0), la=(-8, -90, 0))
    v(c, x=52, h=112, pitch=70)
    v(c + 4, x=84, h=196, pitch=-10, lean=-8, chest=-10, neck=-10, rh=(54, 30, 0), lh=(58, 12, 0), ra=(28, -78, 0), la=(48, -60, 0))
    v(d, x=98, h=212, pitch=-60)
    v(d + 5, x=70, h=286, pitch=-150, lean=14, chest=14, neck=16, rh=(48, 20, 0), lh=(54, 0, 0), ra=(44, -66, 0), la=(24, -84, 0))
    v(e - 2, x=64, h=250, pitch=-268, lean=0, chest=0, neck=-8, rh=(40, 50, 0), lh=(50, 36, 0), ra=(-10, -92, 0), la=(12, -90, 0))
    v(e, "l", x=64, h=24, pitch=-270, lean=0, chest=0, neck=-6)
    v(CALM - 1, x=64, h=-30, pitch=-270, neck=-6, rh=(4, 70, 0), lh=(3, -74, 0), ra=(1, -99, 0), la=(3, -98, 0))
    return K, V


# ---------------------------------------------------------------- tepeden bakis
PATH = [(0, 40, 10), (8, 130, -40), (17, 60, 70), (26, -110, 50), (34, -60, -70), (43, 90, -60), (52, 40, 40), (60, 20, 12), (90, 20, 10)]


def vpos(a):
    return (curve([(t, x, "m") for t, x, _ in PATH], a), curve([(t, z, "m") for t, _, z in PATH], a))


def top_runner():
    F = Fig(BLACK, x=0, h=92, air=1, lean=14, chest=8, neck=-8)
    for q in range(0, 91):
        x, z = vpos(q)
        x2, z2 = vpos(q + .7)
        F.k(q, "l", x=x, z=z)
        sp = math.hypot(x2 - x, z2 - z) / .7
        run_ = min(1, sp / 6)
        p = math.sin(q * 1.25)
        F.k(q, "l", ra=(44 * p * run_, -86, 0), la=(-44 * p * run_, -86, 0), rh=(-42 * p * run_ + 8, -44, 6), lh=(42 * p * run_ + 8, -44, -6))
    prev = None
    for q in list(range(0, 57, 3)) + [58]:
        x, z = vpos(q)
        x2, z2 = vpos(q + 2)
        y = math.degrees(math.atan2(z2 - z, x2 - x))
        if prev is not None:
            y = prev + (y - prev + 180) % 360 - 180
        F.k(q, yaw=y)
        prev = y
    F.k(64, lean=0, chest=-6, neck=-20)                        # durur, yukari bakar
    F.k(60, lean=8, chest=4, neck=-6)
    return F


def aim(a):
    """Nisan: rakibin 8 kare onceki yeri, yumusatilmis."""
    q = [vpos(max(0, a - 2.5 - 1.2 * m)) for m in range(4)]
    return tuple(sum(p[c] for p in q) / 4 for c in (0, 1))


def reticle(dr, x, z, rad, w, col, spin=0.0):
    p = (x, 0, z)
    dr.ring(p, rad, w, col, (1, 0, 0), (0, 0, 1), n=30, seed=2)
    for m in range(4):
        a = spin + math.tau * m / 4
        c, s = math.cos(a), math.sin(a)
        dr.seg((x + c * rad * .72, 0, z + s * rad * .72), (x + c * rad * 1.34, 0, z + s * rad * 1.34), w * 1.1, col, wb=1.5, parts=3)


# ---------------------------------------------------------------- dev yumruk, duman
def smoke(dr, p, f, g, size=1.0, seed=5, n=18, up=(0, -1, 0)):
    """El dumani: kirmizi-siyah kivrik dolu darbeler, yukari yalar."""
    if g <= .04:
        return
    r = random.Random(seed)
    for q in range(n):
        off, sp, a, wob = r.random(), r.uniform(.07, .13), r.uniform(0, math.tau), r.uniform(0, 6)
        ph = (f // 2 * 2 * sp + off) % 1
        b = add(add(p, (math.cos(a), math.sin(a), 0), (16 * (1 - ph * .4)) * size * g), up, 70 * ph * size * g)
        L, w = 40 * size * g * (.5 + ph), 24 * size * g * math.sin(math.pi * min(1, ph * .85 + .15))
        if w < 3:
            continue
        P = [add(add(b, up, L * j / 3), (up[1], -up[0], 0), 9 * size * math.sin(wob + j * 1.3 + ph * 5) * j / 3) for j in range(4)]
        for j in range(3):
            dr.seg(P[j], P[j + 1], w * (1 - j / 3.2), (KJ_RED, DARK, BLACK)[q % 3], wb=max(1, w * (1 - (j + 1) / 3.2)), parts=2)


def fist(dr, p, an, s, line=BLACK, tail=0.0, f=0, col=KJ_RED, z=0.0):
    """Dev yumruk: p parmak eklemlerinin degdigi nokta, an gidis yonu. tail: bilekten geriye uzayan duman kol."""
    u, v = (math.cos(an), math.sin(an)), (-math.sin(an), math.cos(an))
    q = lambda a, b: (p[0] + (u[0] * a + v[0] * b) * s, p[1] + (u[1] * a + v[1] * b) * s, z)
    dk = tuple(int(c * .62) for c in col)
    if tail > 0:
        r = random.Random(3)
        for m in range(9):
            b, L = r.uniform(-.34, .34), tail * r.uniform(.6, 1.15)
            dr.seg(q(-.95, b), q(-1 - L, b * 1.9 + .06 * math.sin(f * .8 + m)), s * r.uniform(.2, .4), (col, dk, DARK)[m % 3], wb=2, parts=7)
    parts = [(q(-.62, 0), q(-1.22, 0), .50, dk), (q(-.52, -.14), q(-.66, -.14), .62, col), (q(-.52, .14), q(-.66, .14), .62, col)]
    for m in range(4):
        b = (-.375 + .25 * m)
        parts.append((q(-.17 + .03 * (m % 3 == 0) * -1, b), q(-.46, b), .27, col))
    th = [(q(-.66, -.40), q(-.50, .02), .22, col), (q(-.50, .02), q(-.44, .14), .20, col)]
    for group in (parts, th):
        for a, b, w, _ in group:
            dr.seg(a, b, w * s, line, rim=.075 * s * dr.cam.f / dr.cam.view(a)[2])
        for a, b, w, c in group:
            dr.seg(a, b, w * s, c)
    for m in range(3):                                         # parmak aralari ve eklem cizgisi
        b = -.25 + .25 * m
        dr.seg(q(-.05, b), q(-.34, b), .035 * s, line, wb=.015 * s, parts=2)


# ---------------------------------------------------------------- yer
def dent(x, t):
    y = 0.0
    for a, c, s in zip(FT, FX, FS):
        if t >= a:
            d = abs(x - c) / (s * .78)
            if d < 1:
                y = max(y, s * .27 * (1 - d ** 2.2))
            elif d < 1.3 and y == 0:
                y = min(y, -9 * math.sin(math.pi * (d - 1) / .3))
    return y


def land(dr, t):
    r = random.Random(7)
    X = [-1000 + 26 * q for q in range(79)]
    P = [(x, dent(x, t) + 8.5, 0) for x in X]
    P = [(x, y + (r.uniform(-4, 4) if abs(y - 8.5) > .5 else 0 * r.random()), z) for x, y, z in P]
    i = 0
    while i < len(P) - 1:
        flat = abs(P[i][1] - 8.5) < .1 and abs(P[i + 1][1] - 8.5) < .1
        j = i + 1
        while flat and j < len(P) - 1 and abs(P[j + 1][1] - 8.5) < .1:
            j += 1
        dr.seg(P[i], P[j], 3 if flat else 5.5, (0xB4, 0xB4, 0xB8) if flat else SOIL)
        i = j
    for a, c, s in zip(FT, FX, FS):
        if t < a:
            continue
        u, q = min(1, (t - a + 1) / 3), random.Random(int(c))
        for m in range(9):
            x = c + s * .9 * (-1 + 2 * (m + q.uniform(.2, .8)) / 9)
            an, L = math.radians(90) - (x - c) / s * .9, q.uniform(.2, .62) * s
            p = (x, dent(x, t) + 10)
            for n in range(3):
                if (n + .4) / 3 > u:
                    break
                an += q.uniform(-.45, .45)
                e = (p[0] + L / 3 * math.cos(an), p[1] + L / 3 * math.sin(an))
                dr.seg((*p, 0), (*e, 0), 5 * (1 - n / 3), SOIL, wb=5 * (1 - (n + 1) / 3) + .8, parts=2)
                p = e


def rubble(dr, a, x, s, seed):
    """Inisle iki yana sicrayan koseli kirintilar ve kalem darbeleri."""
    r = random.Random(seed)
    k = s / 130
    for m in range(13):
        sd = 1 if m % 2 else -1
        vx, vy = sd * r.uniform(3, 15) * k, -r.uniform(9, 26) * k ** .7
        px, py = x + sd * r.uniform(.3, .7) * s + vx * a, vy * a + .95 * a * a
        L, an = r.uniform(8, 26) * k, r.uniform(0, 3) + .22 * a * sd
        if py < 6:
            dr.seg((px, py, 0), (px + L * math.cos(an), py + L * math.sin(an), 0), r.uniform(8, 17) * k ** .5, SOIL, wb=2, parts=3)
    if a < 7:
        for m in range(10):
            sd = 1 if m % 2 else -1
            an, d = r.uniform(.12, 1.0), (.55 + .22 * a) * s
            L = r.uniform(.2, .55) * s
            q = (x + sd * d * math.cos(an), 4 - d * math.sin(an) * .8)
            dr.seg((*q, 0), (q[0] + sd * L * math.cos(an), q[1] - L * math.sin(an), 0), 13 * k ** .5 * (1 - a / 7), (KJ_RED, BLACK)[m % 3 == 0], wb=1, parts=3)


def frames():
    K, V = scene()
    VT = top_runner()
    tl = Timeline(END)
    for e, n in zip(FT, (1, 1, 1, 1, 6)):
        tl.stop(e, n)
    T = tl.build()
    I = {e: tl.idx(e) for e in [CHARGE, JUMP, SKY, GONE, TOP, SKY2, RAIN, CARD, CALM, CALM + 14] + FT}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        g = smooth(CHARGE + 4, CHARGE + 20, t)
        if t < SKY:                                            # ---- poz ve sicrayis
            q = shake(since(JUMP), 7)
            dr = Draw(Cam((8, -124), 1.24, kick=q))
            ground(dr)
            RK, RV = K.pose(t), V.pose(t)
            dr.fig(RV, BLACK)
            if t < JUMP + 4:
                if g > 0:
                    r = random.Random(i // 2)
                    p = RK["hr"]
                    if t < JUMP - 6:
                        for m in range(int(8 * g)):            # ele cekilen darbeler
                            a, d = r.uniform(0, math.tau), r.uniform(70, 130)
                            L = r.uniform(16, 44)
                            dr.seg((p[0] + (d + L) * math.cos(a), p[1] + (d + L) * math.sin(a), 0), (p[0] + d * math.cos(a), p[1] + d * math.sin(a), 0), 1, (KJ_RED, DARK)[m % 2], wb=6, parts=3)
                smoke(dr, RK["hr"], i, g * 1.05)
                dr.fig(RK, KJ_RED, 2.5 if g > .1 else 0)
                smoke(dr, RK["hr"], i + 40, g * .75, seed=8, n=9)
            if JUMP <= t:
                a = t - JUMP
                for m, x in enumerate((-20, -7, 7, 20)):
                    dr.seg((KX + x, -10 - 40 * a, 0), (KX + x, max(-600, RK["hip"][1] + 110), 0), 1, (KJ_RED, DARK)[m % 2], wb=max(1, 12 - 1.6 * a), parts=5)
                for s in (-1, 1):
                    dr.scuff(KX + 8 * s, i + s, 8 - int(a), s, size=1.7)
            out.append(make(dr.items))
            continue
        if t < TOP:                                            # ---- gokte: duman tasar, KJ bir anda yok olur
            a = since(SKY)
            dr = Draw(Cam((6, -1486, 0), 1.16, 30, -14, 520))
            r = random.Random(a)
            for m in range(int(14 * (1 - smooth(0, 14, a)))):
                x, y, L = r.uniform(0, W), r.uniform(-60, H), r.uniform(80, 260)
                dr.needle((x, y), (x, y + L), r.uniform(2, 6), (0xC4, 0xC4, 0xCA), 4, .8)
            R = K.pose(min(t, GONE), 1)
            if t < GONE:
                gg = 1.05 + .9 * smooth(0, 14, a)
                smoke(dr, R["hr"], i, gg, 1.1, n=26)
                dr.fig(R, KJ_RED, 2.5)
                smoke(dr, R["hr"], i + 40, gg * .7, 1.0, seed=8, n=12)
            else:                                              # yerinde yalniz kesik cizgiler ve dagilan duman
                e = t - GONE
                rr = random.Random(11)
                for m in range(15):
                    y = R["head"][1] - 40 + 230 * m / 14
                    L = rr.uniform(20, 95) * (1 - e / 5)
                    if L > 6:
                        x = rr.uniform(-16, 16) + (1 if m % 2 else -1) * 9 * e
                        c1 = dr.cam.scr((x - L, y, 0))
                        c2 = dr.cam.scr((x + L, y, 0))
                        dr.needle(c1, c2, 11 * (1 - e / 5), (KJ_RED, DARK, KJ_RED)[m % 3], 6, 1)
                smoke(dr, add(R["hr"], (0, -12 * e, 0)), i, 1.6 * (1 - e / 8), 1.1, n=20)
            out.append(make(dr.items))
            continue
        if t < SKY2:                                           # ---- tepeden nisan
            a = t - TOP
            dr = Draw(Cam((0, 0, 0), .92, 0, 84, 900))
            r = random.Random(3)
            for m in range(46):                                # yer: yalniz kisa kalem izleri
                x, z, L, an = r.uniform(-520, 520), r.uniform(-300, 300), r.uniform(8, 26), r.uniform(-.3, .3)
                dr.seg((x, 2, z), (x + L, 2, z + L * an), 2.4, (0xB8, 0xB8, 0xBE), wb=.8)
            for m, (x, z) in enumerate(LK):                    # kilitler teker teker oturur
                b = a - 60 - 5 * m
                if b >= 0:
                    s = 1 + .9 * (1 - min(1, b / 3)) ** 2
                    reticle(dr, x, z, (58 if m < 4 else 92) * s, 7 if m < 4 else 10, KJ_RED, math.pi / 4)
            if a < 78:
                x, z = aim(a)
                e = 1 - smooth(0, 10, a)
                reticle(dr, x, z, 62 + 150 * e, 6, KJ_RED, a * .06)
                dr.ring((x, 0, z), 10, 5, KJ_RED, (1, 0, 0), (0, 0, 1), n=10)
            R = VT.pose(a, 1)
            dr.seg((R["hip"][0] + 16, 1, R["hip"][2] + 12), (R["hip"][0] + 18, 1, R["hip"][2] + 12), 40, (0xDC, 0xDC, 0xE0))
            dr.fig(R, BLACK, 2.0)
            out.append(make(dr.items))
            continue
        if t < RAIN:                                           # ---- gokte belirir, ardinda bes yumruk
            a = since(SKY2)
            R = K.pose(t, 1)
            dr = Draw(Cam((0, -1560, 0), 1.06, 32, -20, 520, -3))
            r = random.Random(6)
            for m in range(20):                                # karanlikta yukselen darbeler
                x, off, sp = r.uniform(0, W), r.random(), r.uniform(.02, .05)
                y = H + 40 - ((a // 2 * 2 * sp + off) % 1) * (H + 120)
                dr.needle((x, y), (x, y - r.uniform(20, 70)), r.uniform(3, 8), (0x6A, 0x0C, 0x10), 5, .8)
            push = smooth(RAIN - 6, RAIN - 1, t)
            for m, (x, y, s) in enumerate(((-330, -1700, 92), (235, -1690, 98), (-300, -1540, 84), (205, -1535, 88), (-30, -1770, 128))):
                b = a - 3 - 2 * m
                if b >= 0:
                    z = 1 + .5 * (1 - min(1, b / 3)) ** 2
                    fist(dr, (x + 26 * push, y + 150 * push + 60, 60), math.radians(74), s * z * (1 + .5 * push), (0x2A, 0x04, 0x06), 1.2, i // 2, z=60)
            if a < 3:                                          # belirme: cizgiler toplanir
                for m in range(12):
                    y = R["head"][1] - 30 + 210 * m / 11
                    L = r.uniform(30, 120) * (1 - a / 3)
                    c1, c2 = dr.cam.scr((-L, y, 0)), dr.cam.scr((L, y, 0))
                    dr.needle(c1, c2, 10, WHITE if m % 2 else KJ_RED, 6, 1)
            smoke(dr, R["hr"], i, 1.5, 1.1, n=22)
            dr.fig(R, KJ_RED, 3.0)
            smoke(dr, R["hr"], i + 40, 1.0, 1.0, seed=8, n=10)
            out.append(make(dr.items, BG_BLACK))
            continue
        if CARD <= t < CALM:                                   # ---- isim karti
            a = since(CARD)
            dr = Draw(Cam((0, 0)))
            card(dr, a, "FIVE SEASONS", 68, WHITE if a == 0 else KJ_RED, WHITE if a == 0 else (0x5A, 0x08, 0x0C))
            out.append(make(dr.items, BG_BLACK))
            continue
        kick = (0, 0)
        for e, am, d in [(FT[m], 12, 1) for m in range(4)] + [(FT[4], 28, 5), (CALM + 14, 3, 0)]:
            q = shake(since(e) - d, am, 11)
            kick = (kick[0] + q[0], kick[1] + q[1])
        view = lambda kk: Cam((6, -192), .82, kick=kk)
        b = since(FT[4])
        cam = view(kick)
        RV = V.pose(t)
        if b in (1, 2, 3, 4):
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE), (WHITE, BLACK), (WHITE, BLACK))[b - 1]
            dr = Draw(view((0, 0)), (ink, inv))
            p = dr.cam.scr((FX[4], 0, 0))
            if b < 3:
                dr.rays(p, 120, 860, 56, ink, b, 18)
            else:
                r = random.Random(b)
                for q in range(18):
                    x = p[0] + r.gauss(0, 150 + 60 * (b - 3))
                    dr.needle((x, p[1] + 14), (x + (x - p[0]) * .6, p[1] - r.uniform(180, 520)), r.uniform(6, 36), ink, 10, 1, .3)
            for m in range(5):
                fist(dr, (FX[m], dent(FX[m], t) + 4), math.pi / 2, FS[m], inv, 0, i, ink)
            out.append(make(dr.items, BG_BLACK if inv == BLACK else BG_WHITE))
            continue
        dr = Draw(cam)
        land(dr, t)
        calm = t >= CALM
        if t < FT[4]:
            dr.fig(RV, BLACK)
        if not calm:
            for m in range(5):                                 # yumruklar: iki karede iner, saplanir kalir
                e = t - FT[m]
                if e >= -2.5:
                    y = dent(FX[m], t) + 4 if e >= 0 else -260 * -e
                    fist(dr, (FX[m], y), math.pi / 2, FS[m], BLACK, 3.2 if e < 1 else max(0, 2.2 - e * .1), i // 2)
        else:                                                  # yumruklar dumana doner, rakip cukurda
            dr.fig(RV, BLACK)
            u = 1 - smooth(CALM, CALM + 26, t)
            for m in range(5):
                smoke(dr, (FX[m], dent(FX[m], t) - 10, 0), i + 9 * m, u * 1.0, FS[m] / 74, seed=20 + m, n=11)
        for m in range(5):
            a = since(FT[m]) - (5 if m == 4 else 0)
            if 0 <= a < 26 and not calm:
                rubble(dr, a, FX[m], FS[m], m)
        if calm:
            RK = K.pose(t)
            gg = 1 - smooth(CALM + 14, CALM + 34, t)
            smoke(dr, RK["hr"], i, gg * .9, n=12)
            dr.fig(RK, KJ_RED, 2.5 if gg > .05 else 0)
            if 0 <= since(CALM + 14) < 5:
                for s in (-1, 1):
                    dr.scuff(-322 + 12 * s, i, 6 - since(CALM + 14), s, size=1.2)
        out.append(make(dr.items))
    return out
