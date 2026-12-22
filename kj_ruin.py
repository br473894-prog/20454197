"""KJ rework 4: COLLATERAL RUIN – iki rakip iki yandan gelir; eller geri cekilir, govdenin cevresinde kirmizi halka toplanir;
eller ileri itilir, halka patlar. Alan hasari: ikisi de savrulur."""
import math
import random

from kj_motor import *  # noqa: F401,F403

DRAW, CLOSE, WIDE, BOOM, END = 20, 30, 48, 58, 116
DARK = (0x1C, 0x04, 0x06)
AZ = 38


def run(F, t0, t1, x0, x1, s, stride=5, arms=None, lean=(20, 10, -16)):
    """Kosu: her basista bir ayak one atilir, govde one yatik, kollar ters. s: gidis yonu."""
    n = int(round((t1 - t0) / stride))
    F.k(t0, x=x0)
    d = (x1 - x0) / n
    F.k(t0, rf=(x0 - s * 26, 0, 0), lf=(x0 + s * 26, 0, 0))
    for i in range(n):
        a, b = t0 + i * stride, t0 + (i + 1) * stride
        ft, ot = ("rf", "lf") if i % 2 == 0 else ("lf", "rf")
        p = F.vec(ft, a)
        to = x0 + d * (i + 1) + d * .55
        F.k(a, **{ft: p})
        F.k(a + stride * .45, **{ft: (p[0] + (to - p[0]) * .42, -34, 0)})
        F.k(b, **{ft: (to, 0, 0)})
        o = F.vec(ot, a)                                       # basan ayak: govde gecince topuktan kalkar
        F.k(a + stride * .55, **{ot: o})
        F.k(b, x=x0 + d * (i + 1), h=80, **{ot: (o[0] + d * .3, -16, 0)})
        F.k(a + stride * .5, h=88)
        g = 1 if i % 2 == 0 else -1
        if arms:                                               # kollar arkada sabit
            F.k(b, rh=arms[0], lh=arms[1])
        else:
            F.k(b, rh=(-34 if g > 0 else 34, -46 if g > 0 else -34, 0), lh=(34 if g > 0 else -34, -34 if g > 0 else -46, 0))
        F.k(b, lean=lean[0], chest=lean[1], neck=lean[2])


def blown(F, t, x0, s, end, seed=0):
    """Patlamayla sirt ustu savrulma: s yonu (+1 saga), end: durdugu yer."""
    v, D = F.k, end - x0
    v(t + 2, pitch=-24, lean=-10, chest=-16, neck=-30, x=x0 + .12 * D, h=128, rh=(56, 16, 0), lh=(60, -4, 0), ra=(20, -84, 0), la=(36, -72, 0))
    v(t + 7, x=x0 + .45 * D, h=150, pitch=-70, lean=-8, chest=-12, neck=-16, rh=(60, 30, 0), lh=(62, 10, 0), ra=(34, -82, 0), la=(50, -68, 0))
    v(t + 14, x=x0 + .8 * D, h=14, pitch=-94, lean=2, chest=2, neck=8, rh=(40, 40, 0), lh=(48, 28, 0), ra=(44, -78, 0), la=(60, -62, 0))
    v(t + 18, x=x0 + .9 * D, h=30, pitch=-97, lean=6, chest=8, neck=14, ra=(30, -84, 0), la=(18, -92, 0), rh=(30, -20, 0), lh=(36, 4, 0))
    v(t + 22, x=x0 + .97 * D, h=8, pitch=-90, lean=2, chest=6, neck=24, ra=(8, -97, 0), la=(24, -86, 0), rh=(26, 44, 0), lh=(26, -70, 0))
    v(t + 29, x=end, h=8, pitch=-90, lean=2, chest=6, neck=24, ra=(3, -99, 0), la=(12, -96, 0), rh=(26, 40, 0), lh=(12, -75, 0))


def scene():
    K = Fig(KJ_RED, x=0, h=97, lean=3, chest=7, neck=6, rh=(10, -70, 0))
    k = K.k
    k(12, neck=6, lean=3, chest=7, h=97, x=0)
    k(15, neck=-2)
    K.hold(15, "rh", "lh", "rf", "lf")
    # ---- iki el yanlardan geri cekilir; dizler cozulur
    K.step("lf", DRAW - 4, DRAW + 2, 40, lift=6)
    K.step("rf", DRAW - 1, DRAW + 5, -36, lift=5)
    k(DRAW + 2, h=92, lean=6, chest=6, neck=-4, rh=(28, -44, 16), lh=(30, -44, -16))
    k(DRAW + 9, x=-4, h=86, lean=-4, chest=-10, neck=8, rh=(-36, -36, 20), lh=(-34, -34, -20))
    k(BOOM - 5, x=-7, h=82, lean=-7, chest=-13, neck=14, rh=(-42, -30, 22), lh=(-40, -28, -22))
    # ---- iter
    k(BOOM, "hit", rh=(74, -2, 12), lh=(72, -12, -12))
    k(BOOM, x=8, h=84, lean=14, chest=10, neck=-12)
    k(BOOM + 14, x=9, h=84, lean=14, chest=10, neck=-12, rh=(74, -3, 12), lh=(72, -13, -12))
    k(BOOM + 26, x=4, h=95, lean=4, chest=6, neck=-2, rh=(12, -68, 0), lh=(12, -70, 0))
    k(BOOM + 40, x=3, h=96, lean=3, chest=7, neck=6, rh=(10, -70, 0), lh=(3, -73, 0))
    out = [K]
    for s, x0, t0, x1 in ((1, 350, 14, 156), (-1, -372, 9, -176)):
        V = Fig(BLACK, x=x0, h=88, yaw=180 if s > 0 else 0, lean=14, chest=9, neck=-10, rh=(30, -20, 0), lh=(36, -14, 0),
                rf=(x0 + s * 26, 0, 0), lf=(x0 - s * 26, 0, 0))
        n = 7 if s > 0 else 8
        run(V, t0, t0 + 5 * n, x0, x1, -s)
        e = t0 + 5 * n
        # sicrar, yumruk geride
        V.k(e, air=0, pitch=0)
        V.k(e + 1.5, air=1)
        V.k(e, ra=(-20, -84, 0), la=(30, -62, 0))
        X = x1 - s * 44
        V.k(BOOM, x=X, h=122, lean=16, chest=8, neck=-16, pitch=4, rh=(-30, -6, 0), lh=(40, -16, 0), ra=(-40, -66, 0), la=(34, -52, 0))
        blown(V, BOOM, X, s, s * 218)
        out.append(V)
    return tuple(out)


def zap(dr, p, a, L, w, col, r):
    """Kirik cizgi: kirmizi-siyah kivilcim."""
    n = 4
    q = p
    for i in range(n):
        a += r.uniform(-.8, .8)
        e = (q[0] + L / n * math.cos(a), q[1] + L / n * math.sin(a), q[2])
        dr.seg(q, e, w * (1 - i / n), col, wb=w * (1 - (i + 1) / n) + .8)
        q = e


def halo(dr, c, rad, tilt, spin, w, col, front, squash=.30, az=None):
    """Govdenin cevresindeki egik halkanin on ya da arka yarisi."""
    ax = (math.cos(tilt), math.sin(tilt), 0)
    up = (-math.sin(tilt) * squash, math.cos(tilt) * squash, 0)
    n = 22
    if az is not None:                                         # 3B cekim: gercek yatay halka
        ax, up = (math.cos(tilt), math.sin(tilt), 0), (0, 0, -1)
    o = -math.radians(az or 0)
    for i in range(n):
        u, v = o + math.pi * i / n, o + math.pi * (i + 1) / n
        if not front:
            u, v = u + math.pi, v + math.pi
        k = .25 + .75 * abs(math.sin((u + spin) * 1.5))        # firca: kalin-ince, donerek akar
        q = lambda a: add(add(c, ax, rad * math.cos(a)), up, rad * math.sin(a))
        dr.seg(q(u), q(v), max(1.0, w * k), col)


def rocks():
    r, out = random.Random(12), []
    for i in range(16):
        s = 1 if i % 2 else -1
        out.append((s * r.uniform(14, 90), s * r.uniform(2, 15), -r.uniform(7, 21), r.uniform(14, 34), r.uniform(12, 22), r.uniform(0, 3), r.uniform(-.4, .4)))
    return out


ROCK = rocks()


def draw_rocks(dr, a):
    for x, vx, vy, L, w, d0, dw in ROCK:
        px, t = x + vx * a * (.94 ** (a * .5)), a
        py = vy * t + .62 * t * t
        d = d0 + dw * a
        if py > 4 and a > 2:
            py, d = 4, 0
        v = (math.cos(d) * L / 2, math.sin(d) * L / 2)
        dr.seg((px - v[0], py - v[1], 0), (px + v[0], py + v[1], 0), w, (0x2C, 0x2C, 0x30), wb=2)


def cracks(dr, a):
    """Yerdeki kiriklar: ayaklarinin altindan iki yana, basik perspektifte."""
    r = random.Random(3)
    u = min(1.0, (a + 1) / 3.0)
    for i in range(12):
        an = math.pi * (i + .5) / 12 + r.uniform(-.1, .1)
        s = 1 if i % 2 else -1
        q, L = (s * 10, 10), r.uniform(70, 200)
        for m in range(4):
            if (m + .5) / 4 > u:
                break
            e = (q[0] + s * abs(math.cos(an)) * L / 4 + r.uniform(-6, 6), q[1] + abs(math.sin(an)) * L * .05 + r.uniform(-2, 4))
            dr.seg((*q, 0), (*e, 0), 4.2 * (1 - m / 4), (0x30, 0x30, 0x34), wb=4.2 * (1 - (m + 1) / 4) + .6)
            q = e


def frames():
    K, V1, V2 = scene()
    tl = Timeline(END)
    tl.stop(BOOM, 4)
    T = tl.build()
    I = {e: tl.idx(e) for e in (DRAW + 3, BOOM, BOOM + 14)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        b = since(BOOM)
        kick = (0, 0)
        for e, a, d in ((BOOM, 17, 4), (BOOM + 14, 5, 0)):
            q = shake(since(e) - d, a, 9)
            kick = (kick[0] + q[0], kick[1] + q[1])
        close = CLOSE <= t < WIDE
        cam = Cam((0, -138, 0), 1.75, AZ, 17, 520, -4) if close else Cam((0, -128), 1.16, kick=kick)
        w3 = 1.0 if close else .03
        RK, R1, R2 = K.pose(t, w3), V1.pose(t, w3), V2.pose(t, w3)
        c = lerp(RK["belly"], RK["chest"], .5)
        if b in (1, 2):                                        # impact frame'ler: birer kare, kamera sabit
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[b - 1]
            dr = Draw(Cam((0, -128), 1.16), (ink, inv))
            p = dr.cam.scr(c)
            if b == 1:
                dr.rays(p, 170, 660, 44, ink, 5, 15)
            else:
                for m in range(18):
                    a = math.tau * (m + .3 * math.sin(m * 5)) / 18
                    dr.needle((p[0] + 60 * math.cos(a), p[1] + 50 * math.sin(a)), (p[0] + 560 * math.cos(a), p[1] + 420 * math.sin(a)),
                              (40, 14, 24)[m % 3], ink, 12, 1, .4)
            halo(dr, c, 150, .05, 1, 22, ink, False, .42)
            for R_ in (R1, R2):
                dr.fig(R_, BLACK)
            dr.fig(RK, KJ_RED)
            halo(dr, c, 150, .05, 1, 22, ink, True, .42)
            out.append(make(dr.items, BG_BLACK if inv == BLACK else BG_WHITE))
            continue
        dr = Draw(cam)
        if b >= 3:
            cracks(dr, b - 3)
        if not close:
            ground(dr)
        title(dr, "COLLATERAL RUIN", i - 3, 25, size=48)
        # ---- toplanma: halka once genis ve ince, sonra daralip kalinlasir
        ch = smooth(DRAW + 3, BOOM - 6, t) if DRAW + 3 <= t and b < 0 else 0
        rings = []
        if ch > 0:
            f = i // 2                                         # halka iki karede bir akar
            rings = [(118 - 48 * ch, .16, f * .9, 3 + 11 * ch, KJ_RED), (132 - 74 * ch, -.22, 2 - f * 1.1, 2 + 7 * ch, DARK),
                     (96 - 26 * ch, .42, f * 1.3, 2 + 4 * ch, KJ_RED)]
            r = random.Random(f)
            for m in range(int(3 + 12 * ch)):                  # iceri cekilen darbeler
                a, R0 = r.uniform(0, math.tau), r.uniform(95, 190)
                L = r.uniform(18, 50)
                q = lambda d: (c[0] + d * math.cos(a), min(3, c[1] + d * .8 * math.sin(a)), 0)
                dr.seg(q(R0 + L), q(R0), 1, KJ_RED if m % 3 else DARK, wb=2.5 + 3.5 * ch, parts=4)
        for rad, tl_, sp, w, col in rings:
            halo(dr, c, rad, tl_, sp, w, col, False, az=AZ if close else None)
        # ---- patlama: disa kosan halka
        if 3 <= b < 14:
            a = b - 3
            for m, (dl, w, col) in enumerate(((0, 40, KJ_RED), (1.6, 20, DARK), (3, 9, KJ_RED))):
                if a >= dl:
                    e = a - dl
                    halo(dr, (c[0], c[1] + 26, 0), 120 + 560 * (1 - math.exp(-e / 3.6)), .02 * m, m * 2 + 1, w * math.exp(-e / 3.4), col, False, .20)
        for R_ in (R1, R2):
            dr.fig(R_, BLACK, 2.0 if close else 0.0)
        if -1.6 <= t - BOOM <= .6:
            for lb in ("hr", "hl"):
                dr.tail([K.pose(t - q)[lb] for q in (2, 1.5, 1, .5)] + [RK[lb]], 18, KJ_RED, 3)
        dr.fig(RK, KJ_RED, 2.0 if close else 0.0)
        for rad, tl_, sp, w, col in rings:
            halo(dr, c, rad, tl_, sp, w, col, True, az=AZ if close else None)
        if 3 <= b < 14:
            a = b - 3
            for m, (dl, w, col) in enumerate(((0, 40, KJ_RED), (1.6, 20, DARK), (3, 9, KJ_RED))):
                if a >= dl:
                    e = a - dl
                    halo(dr, (c[0], c[1] + 26, 0), 120 + 560 * (1 - math.exp(-e / 3.6)), .02 * m, m * 2 + 1, w * math.exp(-e / 3.4), col, True, .20)
        if ch > .35:
            r = random.Random(i // 2 + 90)
            for m in range(int(6 * ch)):
                a = r.uniform(0, math.tau)
                zap(dr, (c[0] + 24 * math.cos(a), c[1] + 34 * math.sin(a), 0), a, r.uniform(30, 64), 5, KJ_RED if m % 2 else DARK, r)
        if b == 0 or 3 <= b < 6:
            dr.burst(c, 0 if b == 0 else b - 2, 210, 21, core=None)
        if 3 <= b < 12:
            r = random.Random(i)
            for m in range(9 - (b - 3)):
                a = r.uniform(0, math.tau)
                d = 60 + 34 * (b - 3)
                zap(dr, (c[0] + d * math.cos(a), min(0, c[1] + d * .6 * math.sin(a)), 0), a, r.uniform(40, 90), 6, KJ_RED if m % 2 else DARK, r)
        if b >= 3:
            draw_rocks(dr, b - 3)
        if 0 <= since(BOOM + 14) < 5:
            for R_, s in ((R1, 1), (R2, -1)):
                dr.scuff(R_["hip"][0], i + s, 7 - since(BOOM + 14), s, size=1.3)
        out.append(make(dr.items))
    return out
