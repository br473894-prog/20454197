"""KJ rework 8: STOIC BOMB – goge cikar, iki kolunu kaldirir, gogsunde kavusturur; bacaklari sari-turuncu parlar; isik iziyle dalar.
Sari patlama, siyah ustune beyaz cizgiler, dev krater, kalkan yer parcalari, sari sok halkasi; KJ ortada, kollari bagli, yarasiz."""
import math
import random

from kj_motor import *  # noqa: F401,F403

JUMP, SKY, UNDER, DIVE, FALL, GROUND = 32, 46, 98, 122, 125, 139
HIT = GROUND + 5
END = HIT + 90
SX = 30                                                        # dustugu yer
R0, DEEP = 235, 66                                             # krater yaricapi, derinligi
YEL, ORA, SOIL = (0xFF, 0xD8, 0x2A), (0xFF, 0x86, 0x0E), (0x2C, 0x2C, 0x30)
BG_SKY = 10                                                    # kullanicinin 'stoic bomb' gecisi
Y0 = 1500


def scene():
    K = Fig(KJ_RED, x=-70, h=97, lean=3, chest=7, neck=6, rh=(10, -70, 0))
    V = Fig(BLACK, x=112, h=90, yaw=180, lean=9, chest=8, neck=2, rf=(138, 0, 0), lf=(88, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4))
    k, v = K.k, V.k
    K.hold(16, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    k(24, h=58, lean=30, chest=14, neck=-26, rh=(-30, -52, 8), lh=(-26, -54, -8))
    k(JUMP - 2, h=54, lean=32, chest=15, neck=-28, rh=(-34, -50, 8), lh=(-30, -52, -8))
    K.hold(JUMP - 1, "x", "rf", "lf")
    k(JUMP - 1, air=0, ra=(-10, -96, 0), la=(6, -96, 0))
    k(JUMP, "l", air=1, h=112, lean=0, chest=0, neck=6, rh=(20, 60, 6), lh=(24, 58, -6))
    k(JUMP + 1, "l", h=190)
    k(JUMP + 6, "l", h=560)
    # ---- gokte: yavaslayarak yukselir; kollar once yana-yukari acilir, sonra gogusde kavusur
    k(SKY, "l", h=Y0 - 210, x=0, lean=0, chest=0, neck=4, rh=(12, -66, 22), lh=(12, -66, -22), ra=(-8, -94, 0), la=(10, -88, 0))
    k(SKY + 20, h=Y0)
    k(SKY + 8, rh=(12, -66, 22), lh=(12, -66, -22))
    k(SKY + 22, rh=(8, 62, 44), lh=(8, 62, -44), lean=-3, chest=-5, neck=-8, ra=(-4, -98, 0), la=(6, -96, 0))
    k(SKY + 28, rh=(6, 64, 45), lh=(6, 64, -45))
    k(SKY + 38, rh=(27, -8, -13), lh=(24, -15, 13), lean=2, chest=6, neck=10, ra=(-1, -99, 0), la=(3, -99, 0))
    k(DIVE - 5, h=Y0 + 10, neck=10, ra=(-1, -99, 0), la=(3, -99, 0))
    k(DIVE - 1, h=Y0 + 34, ra=(16, -86, 0), la=(28, -78, 0))
    k(DIVE, h=Y0 + 34)
    k(DIVE + 5, "l", h=Y0 - 700, ra=(-1, -99, 0), la=(3, -99, 0))
    K.hold(HIT + 24, "rh", "lh")
    # ---- kraterin dibinde
    k(HIT, x=SX, h=-DEEP + 60, lean=20, chest=10, neck=-10)
    k(HIT + 24, x=SX, h=-DEEP + 60, lean=20, chest=10, neck=-10)
    k(HIT + 40, h=-DEEP + 97, lean=2, chest=5, neck=0)
    k(HIT + 58, neck=0, lean=2, chest=5, rh=(27, -8, -13), lh=(24, -15, 13))
    k(HIT + 72, h=-DEEP + 97, lean=3, chest=7, neck=7, rh=(10, -70, 0), lh=(3, -73, 0))
    k(HIT - .5, air=1)
    k(HIT, air=0, rf=(SX - 18, DEEP, 0), lf=(SX + 19, DEEP, 0))
    k(HIT - .5, rf=(SX - 18, DEEP, 0), lf=(SX + 19, DEEP, 0))
    # ---- rakip: basini kaldirip izler, geri kacmaya calisir
    V.hold(JUMP + 1, *("x h lean chest neck rh lh rf lf".split()))
    v(JUMP + 6, h=92, lean=-3, chest=-10, neck=-42, rh=(22, -40, 4), lh=(28, -34, -4))
    V.hold(GROUND - 1, *("x h lean chest neck rh lh rf lf".split()))
    v(GROUND + 4, h=74, lean=8, chest=14, neck=-20, rh=(36, 34, 4), lh=(34, 42, -4))
    v(HIT, air=0, ra=(20, -80, 0), la=(36, -70, 0))
    v(HIT + .5, air=1)
    v(HIT, x=112, h=74, pitch=0)
    v(HIT + 5, x=220, h=190, pitch=-60, lean=-4, chest=-8, neck=-10, rh=(58, 26, 0), lh=(60, 8, 0), ra=(38, -80, 0), la=(54, -62, 0))
    v(HIT + 12, x=330, h=232, pitch=-150, lean=20, chest=16, neck=20, rh=(50, 0, 0), lh=(54, -12, 0), ra=(48, -60, 0), la=(40, -72, 0))
    v(HIT + 21, x=410, h=60, pitch=-262, lean=10, chest=8, neck=10, ra=(10, -92, 0), la=(30, -82, 0), rh=(50, 26, 0), lh=(56, 10, 0))
    v(HIT + 24, x=424, h=16, pitch=-268, lean=2, chest=2, neck=-6, rh=(46, 50, 0), lh=(20, 66, 0), ra=(-6, -96, 0), la=(2, -98, 0))
    v(HIT + 28, x=434, h=20, pitch=-272, ra=(-14, -94, 0), la=(-4, -97, 0))
    v(HIT + 33, x=440, h=8, pitch=-270, lean=0, chest=0, neck=-6, rh=(4, 70, 0), lh=(3, -74, 0), ra=(1, -99, 0), la=(3, -98, 0))
    V.above(HIT + 18, HIT + 40)
    return K, V


def bowl(x):
    """Krater kesiti: x'teki yer yuksekligi (asagi +)."""
    d = abs(x - SX) / R0
    if d >= 1.25:
        return 0.0
    if d >= 1:
        return -20 * math.sin(math.pi * (d - 1) / .25)         # kabaran kenar
    return DEEP * (1 - d ** 2.4)


def crater(dr, a):
    u = min(1, (a + 1) / 2)
    r = random.Random(6)
    X = [-900, SX - R0 * 1.25] + [SX - R0 * 1.25 + R0 * 2.5 * q / 34 for q in range(1, 34)] + [SX + R0 * 1.25, 1100]
    P = [(x, bowl(x) * u + 8.5 + (r.uniform(-4, 4) if 2 <= q < len(X) - 2 else 0), 0) for q, x in enumerate(X)]
    for q in range(len(P) - 1):
        dr.seg(P[q], P[q + 1], 3 if q in (0, len(P) - 2) else 5.5, (0xB4, 0xB4, 0xB8) if q in (0, len(P) - 2) else SOIL)
    for q in range(17):                                        # tabandan asagi-disa giden catlaklar
        x = SX + R0 * 1.12 * (-1 + 2 * (q + r.uniform(.2, .8)) / 17)
        an = math.radians(90) - (x - SX) / R0 * .9 + r.uniform(-.2, .2)
        p, L = (x, bowl(x) * u + 10), r.uniform(26, 84)
        for m in range(3):
            an += r.uniform(-.45, .45)
            e = (p[0] + L / 3 * math.cos(an), p[1] + L / 3 * math.sin(an))
            dr.seg((*p, 0), (*e, 0), 5 * (1 - m / 3), SOIL, wb=5 * (1 - (m + 1) / 3) + .8, parts=2)
            p = e


def slabs():
    r, out = random.Random(21), []
    for i in range(20):
        s = 1 if i % 2 else -1
        big = i < 8
        L = r.uniform(58, 104) if big else r.uniform(18, 40)
        x0, T = 34 + (R0 * .92) * ((i // 2 * 7) % 10 + r.uniform(0, .8)) / 10, r.uniform(38, 52) if big else r.uniform(30, 46)
        x1 = min(268, x0 + r.uniform(20, 130))                 # son yeri: kenari asmasin
        out.append(dict(x=SX + s * x0, vx=s * (x1 - x0) / T, seed=i, up=r.uniform(130, 330) if big else r.uniform(200, 440), L=L,
                        w=L * r.uniform(.42, .62), d0=r.uniform(-.5, .5), dw=s * r.uniform(.02, .06), T=T))
    return out


SLAB = slabs()


def chunk(dr, x, y, L, w, d, seed=0):
    """Kose koseli kaya: duzensiz cokgen, uzun ekseni boyunca ince seritlerle doldurulur; ustte acik renk kirik yuz."""
    r = random.Random(seed)
    v, n = (math.cos(d), math.sin(d)), (-math.sin(d), math.cos(d))
    p = lambda a, b: (x + v[0] * a + n[0] * b, y + v[1] * a + n[1] * b, 0)
    P = [(-L * r.uniform(.42, .5), w * r.uniform(-.1, .4)), (-L * r.uniform(.15, .34), -w * .5), (L * r.uniform(.18, .36), -w * r.uniform(.36, .5)),
         (L * .5, w * r.uniform(-.2, .15)), (L * r.uniform(.1, .32), w * .5), (-L * r.uniform(.16, .3), w * r.uniform(.4, .5))]
    m = max(4, int(w / 6))
    h = w / m
    for q in range(m):
        b = -w / 2 + h * (q + .5)
        X = [A[0] + (B[0] - A[0]) * (b - A[1]) / (B[1] - A[1]) for A, B in zip(P, P[1:] + P[:1]) if (A[1] - b) * (B[1] - b) < 0]
        if len(X) >= 2 and max(X) - min(X) > h:
            dr.seg(p(min(X) + h / 2, b), p(max(X) - h / 2, b), h + 1.6, SOIL)
    G = (0x80, 0x80, 0x88)
    c = (L * r.uniform(-.1, .1), -w * .12)
    for q in (0, 2, 4):                                        # yuzleri ayiran ic cizgiler
        dr.seg(p(*c), p(P[q][0] * .8, P[q][1] * .8), 2.6, G, wb=.8, parts=2)


def draw_slabs(dr, a):
    for q in SLAB:
        u = a / q["T"]
        if u < 1:                                              # firlar, tepede asili kalir, agir duser
            y = -q["up"] * (1 - abs(1 - 2 * u) ** 2.3)
            x, d = q["x"] + q["vx"] * a, q["d0"] + q["dw"] * a
            y += bowl(q["x"]) * (1 - u) + (bowl(x) - q["w"] * .3) * u
        else:
            a1 = q["T"]
            x, d = q["x"] + q["vx"] * a1, q["d0"] + q["dw"] * a1
            y = bowl(x) - q["w"] * .3
        chunk(dr, x, y, q["L"], q["w"], d, q["seed"])


def halo(dr, x, y, rad, w, col, front, squash=.2, seed=0):
    r = random.Random(seed)
    n, ph = 30, r.uniform(0, 6)
    for i in range(n):
        u, v = math.pi * i / n, math.pi * (i + 1) / n
        if not front:
            u, v = u + math.pi, v + math.pi
        dr.seg((x + rad * math.cos(u), y + rad * squash * math.sin(u), 0), (x + rad * math.cos(v), y + rad * squash * math.sin(v), 0),
               max(1, w * (.4 + .6 * abs(math.sin(u * 1.5 + ph)))), col)


def leg_fire(dr, R, f, g, up=(0, -1, 0)):
    """Bacaklardan kopan sari-turuncu diller; up: aktiklari yon (dalista izin tersi)."""
    if g <= .02:
        return
    r = random.Random(17)
    k = dr.cam.f / dr.cam.view(R["hip"])[2]
    for m in range(22):
        a, b = (("kr", "fr"), ("kl", "fl"), ("pr", "kr"), ("pl", "kl"))[m % 4]
        off, sp, sx = r.random(), r.uniform(.1, .17), r.uniform(-1, 1)
        ph = (f // 2 * 2 * sp + off) % 1
        p0 = lerp(R[a], R[b], r.random())
        p = dr.cam.scr(add(p0, up, 46 * ph * g))
        q = dr.cam.scr(add(p0, up, (46 * ph + 34 + 30 * math.sin(math.pi * ph)) * g))
        o = sx * 15 * k * g
        dr.needle((p[0] + o, p[1]), (q[0] + o * .5, q[1]), 20 * k * g * math.sin(math.pi * min(1, ph + .15)), ORA if m % 3 else YEL, 5, 1, .35)


def frames():
    K, V = scene()
    tl = Timeline(END)
    tl.stop(HIT, 5)
    T = tl.build()
    I = {e: tl.idx(e) for e in (JUMP, SKY, UNDER, DIVE, FALL, GROUND, HIT, HIT + 24)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        b = since(HIT)
        kick = (0, 0)
        for e, a, d in ((JUMP, 7, 0), (HIT, 26, 5), (HIT + 24, 5, 0)):
            q = shake(since(e) - d, a, 12)
            kick = (kick[0] + q[0], kick[1] + q[1])
        if t < SKY:                                            # ---- sicrayis
            dr = Draw(Cam((52, -124), 1.24, kick=kick))
            ground(dr)
            title(dr, "STOIC BOMB", i - 3, 22, size=52)
            RK, RV = K.pose(t), V.pose(t)
            dr.fig(RV, BLACK)
            if JUMP <= t < JUMP + 9:
                a = t - JUMP
                for m, x in enumerate((-22, -8, 6, 20)):       # yukari kopan izler
                    dr.seg((-70 + x, -10 - 34 * a, 0), (-70 + x * .8, max(-600, RK["hip"][1] + 120), 0), 1, KJ_RED if m % 2 else BLACK, wb=max(1, 11 - 1.4 * a), parts=5)
                for s in (-1, 1):
                    dr.scuff(-70 + 8 * s, i + s, 8 - int(a * .8), s, size=1.8)
            if t >= JUMP:
                r = random.Random(3)
                for m in range(7):
                    s = 1 if m % 2 else -1
                    L = r.uniform(24, 70)
                    dr.seg((-70 + s * 8, 10, 0), (-70 + s * L, 10 + r.uniform(1, 12), 0), 4, SOIL, wb=.8, parts=3)
            if t < JUMP + 6:
                dr.fig(RK, KJ_RED)
            out.append(make(dr.items))
            continue
        if t < FALL:                                           # ---- gokte
            g = back(SKY + 38, SKY + 56, t)
            f = since(SKY)
            if t < UNDER:
                cam = Cam((0, -Y0 - 24, 0), 1.45 + .12 * smooth(SKY + 40, UNDER, t), 28, -6, 560)
            else:                                              # alttan: parlayan ayaklar one gelir
                cam = Cam((0, -Y0 + 22 - 24 * smooth(DIVE - 5, DIVE - 1, t), 0), 1.95, 34, -50, 330, 6)
            R = K.pose(t, 1)
            dr = Draw(cam)
            r = random.Random(f)
            n = 13 if t < SKY + 18 else 0                      # yukselis: asagi akan cizgiler
            for m in range(n):
                x, y, L = r.uniform(0, W), r.uniform(-60, H), r.uniform(80, 280) * (1 - smooth(SKY + 4, SKY + 20, t) * .8)
                dr.needle((x, y), (x, y + L), r.uniform(2, 6), (0xC4, 0xC4, 0xCA), 4, .8)
            if g > .05:                                        # enerji bacaklara toplanir
                c = cam.scr(lerp(R["kr"], R["fr"], .3))
                q = random.Random(f // 2)
                for m in range(int(3 + 11 * g)):
                    a, d = q.uniform(0, math.tau), q.uniform(170, 330)
                    L = q.uniform(40, 110)
                    dr.needle((c[0] + (d + L) * math.cos(a), c[1] + (d + L) * math.sin(a)), (c[0] + d * math.cos(a), c[1] + d * math.sin(a)), 4 + 6 * g, ORA if m % 3 else BLACK, 5, 1, .75)
            leg_fire(dr, R, f, g * (1.25 if t >= UNDER else 1))
            dr.fig(R, KJ_RED, 2.0, (YEL, ORA, 14 * g) if g > .02 else None)
            out.append(make(dr.items, BG_SKY if t >= SKY + 38 else BG_WHITE))
            continue
        if t < GROUND:                                         # ---- dalis: KJ kadrajda sabit, dunya akar
            f = since(FALL)
            z = 1.35 - .3 * smooth(0, GROUND - FALL, f)
            R = K.pose(DIVE - 6)
            hx, hy = R["hip"][0], R["hip"][1]
            an = math.radians(-24)                             # govde, gidis yonunde (sag-asagi) yatik
            rot = lambda p: (hx + (p[0] - hx) * math.cos(an) - (p[1] - hy) * math.sin(an), hy + (p[0] - hx) * math.sin(an) + (p[1] - hy) * math.cos(an), p[2])
            R = {n: (rot(p) if n not in "FUS" else p) for n, p in R.items()}
            dr = Draw(Cam((hx + 26, hy + 14), z))
            d = (math.sin(-an), math.cos(an), 0)               # gidis yonu
            r = random.Random(f)
            for m in range(24):
                x, y, L = r.uniform(-200, W + 100), r.uniform(-200, H + 60), r.uniform(120, 420)
                dr.needle((x, y), (x + L * d[0], y + L * d[1]), r.uniform(3, 12), (ORA, BLACK, YEL)[m % 3], 5, .8, .6)
            for w, c, L in ((150, ORA, 620), (92, YEL, 520), (40, WHITE, 400)):       # isik izi: ayaktan geriye acilan kama
                e = add(lerp(R["fr"], R["fl"], .5), d, 26)
                dr.seg(e, add(e, d, -90), 12, c, wb=w, parts=6)
                dr.seg(add(e, d, -90), add(e, d, -L), w, c, wb=w * .5, parts=5)
            dr.fig(R, KJ_RED, 4.0, (YEL, ORA, 10))
            p = dr.cam.scr(add(lerp(R["fr"], R["fl"], .5), d, 20))
            for s in (-1, 1):                                  # onunde yarilan hava
                for m in range(3):
                    a = math.atan2(d[1], d[0]) + math.pi + s * (.42 + .14 * m)
                    dr.needle((p[0] + 8 * m * d[0], p[1] + 8 * m * d[1]), (p[0] + (300 - 50 * m) * math.cos(a), p[1] + (300 - 50 * m) * math.sin(a)), 13 - 4 * m, (0xC8, 0x50, 0x00) if m == 1 else ORA, 8, 1, .3)
            out.append(make(dr.items, BG_SKY))
            continue
        cam = Cam((96, -150), .92, kick=kick)
        RV = V.pose(t)
        if t < HIT:                                            # ---- yerden: rakip yukari bakar, iz gelir
            dr = Draw(cam)
            ground(dr)
            u = (t - GROUND) / (HIT - GROUND)
            A, B = (SX - 330, -620, 0), (SX, 0, 0)
            if u > 0:
                e = lerp(A, B, u)
                for w, c in ((58, ORA), (34, YEL), (12, WHITE)):
                    dr.seg(A, e, 2, c, wb=w, parts=9)
            dr.fig(RV, BLACK)
            out.append(make(dr.items))
            continue
        RK = K.pose(t)
        if b == 0:                                             # sari patlama: silueti kalir
            dr = Draw(Cam((96, -150), .92))
            dr.flat((-20, H / 2), (W + 20, H / 2), 700, YEL)
            p = dr.cam.scr((SX, 0, 0))
            dr.rays(p, 90, 800, 26, WHITE, 4, 34)
            dr.fig(RV, BLACK)
            out.append(make(dr.items))
            continue
        if b <= 4:                                             # siyah ustune beyaz cizgiler; birer kare
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE), (WHITE, BLACK), (WHITE, BLACK))[b - 1]
            dr = Draw(Cam((96, -150), .92), (ink, inv))
            p = dr.cam.scr((SX, 20, 0))
            if b == 1:
                dr.rays(p, 60, 800, 60, ink, 2, 13)
            elif b == 2:
                for q in range(15):
                    a = math.radians(-90 + (q - 7) * 12.4)
                    dr.needle((p[0] + 60 * math.cos(a), p[1] + 30 * math.sin(a)), (p[0] + 760 * math.cos(a), p[1] + 620 * math.sin(a)), (60, 16, 34)[q % 3], ink, 12, 1, .4)
            else:
                rr = random.Random(b)
                for q in range(16):                            # sutun: yukari fiskiran cizgiler + yerde acilan halka
                    x = p[0] + rr.gauss(0, 95 + 40 * (b - 3))
                    dr.needle((x, p[1] + 10), (x + (x - p[0]) * .7, p[1] - rr.uniform(200, 520)), rr.uniform(6, 34), ink, 10, 1, .3)
                for q in range(2 + b - 3):
                    halo(dr, SX, 0, 230 + 170 * q + 60 * (b - 3), 16 - 4 * q, ink, True, .16, q)
                    halo(dr, SX, 0, 230 + 170 * q + 60 * (b - 3), 16 - 4 * q, ink, False, .16, q)
            dr.fig(RV, BLACK)
            if b != 2:
                dr.fig(K.pose(HIT), KJ_RED)
            out.append(make(dr.items, BG_BLACK if inv == BLACK else BG_WHITE))
            continue
        # ---- krater
        a = b - 5
        dr = Draw(cam)
        rings = [(210 + 560 * (1 - math.exp(-(a - d) / 4.5)), w * math.exp(-(a - d) / 5), c, q) for q, (d, w, c) in enumerate(((0, 52, ORA), (1, 34, YEL), (3.5, 14, ORA))) if d <= a < 17]
        for rad, w, c, q in rings:
            halo(dr, SX, -6, rad, w, c, False, .2, q)
        crater(dr, a)
        r = random.Random(40)
        for m in range(26):                                    # kisa kalem darbeleri: yukari atilan toprak
            an, v0, L = math.radians(-90 + r.gauss(0, 36)), r.uniform(26, 62), r.uniform(14, 46)
            e = a + .5
            if e < 13:
                D = v0 * 6 * (1 - math.exp(-e / 6))
                x, y = SX + r.uniform(-120, 120) + D * math.cos(an), 20 + D * math.sin(an) + .7 * e * e
                dr.seg((x, y, 0), (x + L * math.cos(an), y + L * math.sin(an), 0), 9 * (1 - e / 13), (SOIL, ORA, SOIL)[m % 3], wb=1, parts=3)
        draw_slabs(dr, a)
        dr.fig(RV, BLACK)
        hot = 1 - smooth(HIT + 8, HIT + 40, t)
        leg_fire(dr, RK, i, .7 * hot)
        dr.fig(RK, KJ_RED, 3.0 if hot > .05 else 0, (YEL, ORA, 8 * hot) if hot > .05 else None)
        for rad, w, c, q in rings:
            halo(dr, SX, -6, rad, w, c, True, .2, q)
        if 0 <= since(HIT + 24) < 5:
            dr.scuff(RV["hip"][0], i, 7 - since(HIT + 24), 1, size=1.6)
        out.append(make(dr.items))
    return out


def back(a, b, t):
    u = min(1.0, max(0.0, (t - a) / (b - a)))
    return 1 + 2.3 * (u - 1) ** 3 + 1.3 * (u - 1) ** 2
