"""KJ rework 7: UYANIS "20 SERIES" – basi egik, sakin bir cumle; bas kalkar, gozler parlar; tam ekran kirmizi yazi;
kirmizi aura; kolunu one iter, sok dalgasi rakibi surer; aura soner."""
import math
import random

from kj_motor import *  # noqa: F401,F403
from kj_ravage import eyes

SAY, HEAD, EYE, CARD, AURA, WIDE = 14, 44, 54, 68, 84, 122
PUSH = WIDE + 24
END = PUSH + 58
KX = -96
A_OUT, A_IN = KJ_RED, (0x4A, 0x06, 0x0A)


def scene():
    K = Fig(KJ_RED, x=KX, h=97, lean=4, chest=12, neck=34, rh=(10, -70, 0), rf=(KX - 17, 0, 0), lf=(KX + 17, 0, 0))
    V = Fig(BLACK, x=112, h=90, yaw=180, lean=9, chest=8, neck=2, rf=(138, 0, 0), lf=(88, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4))
    k, v = K.k, V.k
    K.hold(HEAD, "x", "h", "lean", "chest", "neck", "rh", "lh")
    k(HEAD + 9, lean=2, chest=4, neck=0)
    # ---- aura: yumruklar sikilir, kollar hafif acilir; baska hicbir sey kimildamaz
    k(AURA, lean=2, chest=4, neck=0, h=97, rh=(10, -70, 0), lh=(3, -73, 0))
    k(AURA + 10, lean=0, chest=0, neck=4, h=95, rh=(12, -58, 26), lh=(12, -58, -26))
    K.hold(WIDE + 2, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    # ---- agir agir kolunu kaldirir, bir an durur, kisa geri cekip iter
    k(WIDE + 14, rh=(68, 0, 6), lh=(4, -72, -8), lean=2, chest=3, neck=0, h=95)
    k(PUSH - 5, rh=(69, 0, 6), lean=2, chest=3)
    k(PUSH - 2, rh=(40, -4, 6), lean=-5, chest=-4, neck=5, x=KX - 4)
    k(PUSH - 1, rh=(38, -4, 6), lean=-5, chest=-4, neck=5, x=KX - 4)
    k(PUSH, "hit", rh=(77, 0, 4))
    k(PUSH, x=KX + 8, h=90, lean=13, chest=8, neck=-12)
    k(PUSH + 18, x=KX + 8, h=90, lean=13, chest=8, neck=-12, rh=(76, -2, 4), lh=(-4, -72, -6))
    k(PUSH + 32, x=KX, h=97, lean=3, chest=7, neck=3, rh=(10, -70, 0), lh=(3, -73, 0))
    k(PUSH + 44, neck=7)
    # ---- rakip: isik ve ruzgarda geriye yaslanir, kollarini siper eder
    V.hold(WIDE - 1, *("x h lean chest neck rh lh rf lf".split()))
    V.step("rf", WIDE + 3, WIDE + 9, 160, lift=6)
    v(WIDE + 10, x=122, h=86, lean=2, chest=6, neck=8, rh=(30, 14, 4), lh=(34, 4, -4))
    V.hold(PUSH, *("x h lean chest neck rh lh rf lf".split()))
    # sok dalgasi: ayaklari yeri kazarak surer, dengesi bozulup sirt ustu gider
    v(PUSH, ra=(-30, -80, 0), la=(24, -82, 0))
    v(PUSH + 1, air=0)
    v(PUSH + 2.5, air=1)
    v(PUSH + 4, x=172, h=104, lean=22, chest=18, neck=18, pitch=-8, rh=(60, -8, 0), lh=(62, -20, 0), ra=(42, -78, 0), la=(56, -62, 0))
    v(PUSH + 9, x=232, h=92, lean=6, chest=8, neck=10, pitch=-52, rh=(60, 20, 0), lh=(62, 4, 0), ra=(52, -66, 0), la=(60, -52, 0))
    v(PUSH + 14, x=276, h=14, lean=2, chest=3, neck=10, pitch=-94, rh=(42, 30, 0), lh=(48, 8, 0), ra=(40, -80, 0), la=(28, -88, 0))
    v(PUSH + 18, x=298, h=26, lean=8, chest=10, neck=16, pitch=-96, ra=(34, -84, 0), la=(20, -92, 0))
    v(PUSH + 22, x=310, h=8, lean=2, chest=6, neck=22, pitch=-90, ra=(10, -97, 0), la=(24, -86, 0), rh=(30, 38, 0), lh=(24, -70, 0))
    v(PUSH + 28, x=315, h=8, lean=2, chest=6, neck=24, pitch=-90, ra=(3, -99, 0), la=(12, -96, 0), rh=(26, 40, 0), lh=(12, -75, 0))
    V.above(PUSH + 8, PUSH + 30)
    return K, V


def wave(dr, x, y, h, w, col, bend=.34, seed=1):
    """Ilerleyen hava duvari: one bombeli, kalin-ince firca yayi."""
    r = random.Random(seed)
    P = []
    for j in range(15):
        u = -1 + j / 7
        P.append((x - bend * h * u * u + r.uniform(-3, 3), min(6, y + h * u), 0))
    for j in range(14):
        u = abs(-1 + (j + .5) / 7)
        if P[j] != P[j + 1]:
            dr.seg(P[j], P[j + 1], max(1, w * (1 - u ** 1.6)), col)


def bars(dr, u):
    if u > 0:
        dr.flat((-20, 48 * u - 40), (W + 20, 48 * u - 40), 80, BLACK)
        dr.flat((-20, H + 40 - 48 * u), (W + 20, H + 40 - 48 * u), 80, BLACK)


def card(dr, age, s, size, col, slash, y=None):
    """Tam ekran yazi: 3 karede buyukten yerine oturur, sonra kipirdamaz."""
    z = 1 + .5 * (1 - min(1, age / 3)) ** 2
    y = H / 2 - size / 2 if y is None else y
    L = text_w(s, size * z)
    x, yy = W / 2 - L / 2 + size * .06, y + size / 2 * (1 - z)
    dr.needle((x - 130, yy + size * z + 40), (x + L + 150, yy + size * z + 6), 26, slash, 14, 1, .35)
    dr.needle((x + L + 90, yy - 34), (x - 70, yy - 16), 12, slash, 12, 1, .3)
    text(dr, s, x, yy, size * z, col, w=size * z * .19)


def frames():
    K, V = scene()
    tl = Timeline(END)
    tl.stop(PUSH, 4)
    T = tl.build()
    I = {e: tl.idx(e) for e in (EYE, CARD, AURA, WIDE, PUSH, PUSH + 14)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        b = since(PUSH)
        kick = (0, 0)
        for e, a, d in ((PUSH, 17, 3), (PUSH + 14, 6, 0)):
            q = shake(since(e) - d, a, 9)
            kick = (kick[0] + q[0], kick[1] + q[1])
        if EYE <= t < CARD:
            dr = Draw(Cam((0, 0)))
            eyes(dr, since(EYE), CARD - EYE, 0, 0, 0, (0xFF, 0x2A, 0x1E) if since(EYE) >= 6 else None)
            out.append(make(dr.items))
            continue
        if CARD <= t < AURA:
            a = since(CARD)
            dr = Draw(Cam((0, 0)))
            card(dr, a, "20 SERIES", 88, WHITE if a == 0 else KJ_RED, (0x5A, 0x08, 0x0C) if a else WHITE)
            out.append(make(dr.items, BG_BLACK))
            continue
        if AURA <= t < WIDE:                                   # alcaktan, karanlikta: yalniz KJ ve aura
            a = since(AURA)
            u = a / (WIDE - AURA)
            dr = Draw(Cam((KX, -112 - 8 * u, 0), 1.42 + .2 * u, 34 - 4 * u, -15, 520))
            R = K.pose(t, 1)
            g = back(0, 9, a)
            r = random.Random(4)
            for m in range(22):                                # aurayla birlikte yukselen kirmizi cizikler
                x, off, sp = r.uniform(30, W - 30), r.random(), r.uniform(.02, .05)
                ph = (a // 2 * 2 * sp + off) % 1
                if abs(x - W / 2) > 90 and a > 5:
                    y, L = H + 40 - ph * (H + 120), r.uniform(20, 70)
                    dr.needle((x, y), (x + r.uniform(-4, 4), y - L), r.uniform(3, 8), (0x9A, 0x12, 0x16), 5, .8)
            aura(dr, R, a, g, (KJ_RED, (0x3C, 0x04, 0x08)), 1.0)
            dr.fig(R, KJ_RED, 2.5)
            out.append(make(dr.items, BG_BLACK))
            continue
        cam = Cam((88, -124), 1.18, kick=kick)
        RK, RV = K.pose(t), V.pose(t)
        if b in (1, 2):                                        # impact frame: birer kare, kamera sabit
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[b - 1]
            dr = Draw(Cam((88, -124), 1.18), (ink, inv))
            p = dr.cam.scr(RK["hr"])
            for q in range(15):
                a = math.radians((q - 7) * 9.5)
                dr.needle((p[0] + 34 * math.cos(a), p[1] + 34 * math.sin(a)), (p[0] + 700 * math.cos(a), p[1] + 700 * math.sin(a)), (44, 12, 26)[q % 3], ink, 12, 1, .5)
            for q in range(8):
                a = math.radians(180 + (q - 3.5) * 24)
                dr.needle((p[0] + 90 * math.cos(a), p[1] + 90 * math.sin(a)), (p[0] + 520 * math.cos(a), p[1] + 520 * math.sin(a)), 9, ink, 8, 1, .6)
            dr.fig(RV, BLACK)
            dr.fig(RK, KJ_RED)
            out.append(make(dr.items, BG_BLACK if inv == BLACK else BG_WHITE))
            continue
        dr = Draw(cam)
        ground(dr)
        if t < EYE:
            bars(dr, smooth(4, 10, t))
            if t >= SAY:
                p = cam.scr(K.pose(SAY)["head"])
                text(dr, "ENOUGH WARMING UP.", p[0] + 30, p[1] - 62, 24, KJ_RED, w=6.2, reveal=min(1, (t - SAY) / 13))
        if t >= WIDE:
            g = (1 - smooth(PUSH + 3, PUSH + 24, t)) * (1 + .25 * smooth(PUSH - 6, PUSH - 1, t))
            aura(dr, RK, i, g * .8, (A_OUT, A_IN), 1.0)
            if t < PUSH + 1:                                   # auranin ittigi ruzgar: rakibe dogru
                dr.lines(i // 2, 6, (0xC4, 0xC4, 0xCA), 120, 370, 4)
        dr.fig(RV, BLACK)
        if -1.2 <= t - PUSH <= .5:
            dr.tail([K.pose(t - q)["hr"] for q in (1.6, 1.1, .5)] + [RK["hr"]], 20, KJ_RED, 3)
        dr.fig(RK, KJ_RED, 5.0 if t >= WIDE and t < PUSH + 22 else 0.0)
        if b == 0 or 3 <= b < 6:
            dr.burst(RK["hr"], 0 if b == 0 else b - 2, 130, 5, d=0)
        if 3 <= b < 15:
            a = b - 3
            for m, (dl, w, col, h) in enumerate(((0, 46, KJ_RED, 150), (1.2, 20, (0x1C, 0x04, 0x06), 128), (2.6, 24, KJ_RED, 104), (4, 8, (0x1C, 0x04, 0x06), 84))):
                e = a - dl
                if e >= 0:
                    wave(dr, RK["hr"][0] + 20 + 58 * e, -140, h * (.55 + .45 * min(1, e / 4)) + 5 * e, w * math.exp(-e / 7), col, seed=m)
            for m in range(6):
                dr.scuff(-60 + 62 * m, i + m, 3, 1, size=1.7 * math.exp(-a / 7))
        if 0 <= since(PUSH + 14) < 6:
            dr.scuff(RV["hip"][0], i, 8 - since(PUSH + 14), 1, size=1.5)
        out.append(make(dr.items))
    return out


def back(a, b, t):
    """0->1, hafif tasarak."""
    u = min(1.0, max(0.0, (t - a) / (b - a)))
    return 1 + 2.3 * (u - 1) ** 3 + 1.3 * (u - 1) ** 2
