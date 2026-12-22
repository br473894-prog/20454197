"""KJ rework 9: 20-20-20 DROPKICK – kollar arkada gerilir, cok hizli kosu, yumruk; rakip sendeler, yukari bakar; rakibin gozu
(gozbebeginde buyuyen KJ); kirmizi-beyaz isim karti altinda ucan cift tekme; KJ geri takla atar, kayarak durur."""
import math
import random

from kj_motor import *  # noqa: F401,F403
from kj_awaken import wave
from kj_ruin import run

LEG, SIDE, FRONT, VS = 40, 52, 66, 78
PUNCH = VS + 7
LEAP = PUNCH + 15
EYE = LEAP + 20
CARD = EYE + 16
DIVE = CARD + 30
HIT = DIVE + 6
END = HIT + 60
VX = 150
ARMS = ((-64, -20, 16), (-62, -26, -16))
DARK = (0x1C, 0x04, 0x06)
BG_RUN = 14                                                    # kullanicinin 'KJ dropkick theme' gecisi


def scene():
    K = Fig(KJ_RED, x=-236, h=97, lean=3, chest=7, neck=6, rh=(10, -70, 0))
    V = Fig(BLACK, x=VX, h=90, yaw=180, lean=9, chest=8, neck=2, rf=(176, 0, 0), lf=(126, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4))
    k, v = K.k, V.k
    # ---- kollar arkaya, govde one: yay gibi gerilir, bekler
    K.hold(12, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    K.step("rf", 13, 20, -284, lift=6)
    k(26, x=-238, h=68, lean=42, chest=14, neck=-38, rh=ARMS[0], lh=ARMS[1])
    k(LEG, x=-240, h=65, lean=44, chest=15, neck=-40)
    k(SIDE - 3, x=-240, h=63)
    k(SIDE - 1, x=-206, h=66, lean=50)
    K.hold(SIDE - 4, "rf", "lf")
    k(SIDE - 1, rf=(-276, -12, 0))
    # ---- yumruk: kosunun hiziyla girer
    K.hold(VS - .5, *("x h lean chest neck rh lh rf lf".split()))
    k(VS, "l", x=-520, h=78, lean=36, chest=10, neck=-28, rh=ARMS[0], lh=ARMS[1], rf=(-560, -20, 0), lf=(-480, -8, 0), air=0)
    k(PUNCH - 2, x=-60, h=80, lean=30, rh=(-50, -20, 10), lh=(20, -30, -10), rf=(-126, -10, 0), lf=(18, -10, 0))
    k(PUNCH - 1, lf=(64, 0, 0), rf=(-40, -6, 0))
    k(PUNCH, x=46, h=82, lean=26, chest=12, neck=-22, lh=(-20, -44, -10), rf=(-12, 0, 0), lf=(64, 0, 0), tw=24)
    k(PUNCH, "hit", rh=(74, 12, 0))
    K.touch(PUNCH, PUNCH + .8, "rh", lambda t: face_pt(V, -1, t, 18, 4), 1.6)
    k(PUNCH + 4, x=52, h=80, lean=30, chest=13, neck=-24, rh=(76, 4, 0))
    k(PUNCH + 7, x=52, h=80, lean=29, rh=(74, 2, 0), tw=20)
    # ---- coker ve tepeye firlar
    k(LEAP - 3, x=46, h=52, lean=34, chest=14, neck=-26, rh=(-26, -50, 6), lh=(-28, -48, -6), tw=0)
    K.hold(LEAP - 1, "rf", "lf")
    k(LEAP - 1, h=50, air=0, ra=(-8, -96, 0), la=(8, -94, 0))
    k(LEAP, "l", h=112, air=1, lean=0, chest=0, neck=4, rh=(16, 62, 6), lh=(20, 60, -6), x=44)
    k(LEAP + 6, "l", h=600, x=34, pitch=0)
    # ---- rakip: tam onde durdugunu anlayamaz; yumruk basini geri atar, iki adim sendeler
    V.hold(VS + 1, *("x h lean chest neck rh lh rf lf".split()))
    v(PUNCH - 1, x=VX + 5, h=88, lean=0, chest=0, neck=-6, rh=(34, 2, 4), lh=(40, 8, -4))
    v(PUNCH, x=VX + 5, h=88, lean=0, chest=0, neck=-6)
    v(PUNCH + 3, x=VX + 16, h=87, lean=-14, chest=-16, neck=-34, rh=(54, -6, 0), lh=(48, -26, 0))
    V.hold(PUNCH + .5, "rf", "lf")
    V.step("lf", PUNCH + 2, PUNCH + 6, 212, lift=7)
    V.step("rf", PUNCH + 7, PUNCH + 12, 238, lift=6)
    v(PUNCH + 9, x=196, h=84, lean=2, chest=6, neck=6, rh=(38, -30, 0), lh=(20, -56, 0))
    v(PUNCH + 16, x=214, h=82, lean=22, chest=22, neck=22, rh=(26, 6, 4), lh=(12, -66, 0))      # eli yuzunde, iki buklum
    v(LEAP + 6, x=214, h=82, lean=23, chest=22, neck=22, rh=(27, 6, 4))
    # agir agir basini kaldirir, el duser
    v(LEAP + 15, x=212, h=88, lean=3, chest=-4, neck=-40, rh=(14, -62, 4), lh=(10, -70, 0))
    v(LEAP + 18, x=212, h=88, neck=-42)
    V.hold(DIVE, *("x h lean chest neck rh lh rf lf".split()))
    v(HIT, air=0, ra=(20, -86, 0), la=(36, -76, 0))
    v(HIT + .5, air=1)
    # ---- cift tekme: yukaridan capraz
    k(CARD, x=0, h=900, pitch=-78, air=1, lean=-2, chest=-4, neck=16, rh=(-30, 56, 26), lh=(-26, 58, -26), ra=(6, -98, 3), la=(2, -98, -3), rf=(0, 0, 0), lf=(0, 0, 0))
    k(DIVE - .5, x=0, h=900)
    k(DIVE, "l", x=-330, h=520, pitch=-66, lean=6, chest=6, neck=14, rh=(-34, 40, 10), lh=(-30, 44, -10), ra=(3, -99, 0), la=(1, -99, 0))
    k(HIT, "l", x=104, h=186, pitch=-68)
    K.touch(HIT, HIT + .8, "rf", lambda t: add(V.pose(t)["chest"], (-9, 2, 0)), 2)
    K.touch(HIT, HIT + .8, "lf", lambda t: add(V.pose(t)["chest"], (-9, 16, 0)), 2)
    # geri takla, iner, kayarak durur
    k(HIT + 2, x=108, h=184, pitch=-70, lean=8, chest=8, neck=14)
    k(HIT + 8, x=56, h=222, pitch=-190, lean=36, chest=26, neck=20, ra=(50, -40, 0), la=(54, -30, 0), rh=(38, -46, 0), lh=(40, -42, 0))
    k(HIT + 14, x=4, h=150, pitch=-318, lean=26, chest=18, neck=6, ra=(30, -78, 0), la=(-4, -84, 0), rh=(20, -50, 14), lh=(26, -50, -14))
    k(HIT + 17, x=-22, h=66, pitch=-360, lean=30, chest=14, neck=-26, rh=(-40, -34, 14), lh=(34, -44, -14))
    k(HIT + 16.5, air=1, rf=(-70, 0, 0), lf=(18, 0, 0))
    k(HIT + 17, air=0, rf=(-70, 0, 0), lf=(18, 0, 0))
    k(HIT + 19, h=60, lean=34)
    k(HIT + 30, x=-88, h=66, lean=28, chest=13, neck=-20, rf=(-136, 0, 0), lf=(-48, 0, 0))        # bilerek kayar (tekmenin geri tepmesi)
    K.hold(HIT + 31, "rf", "lf")
    k(HIT + 34, x=-88, h=68)
    K.step("rf", HIT + 35, HIT + 42, -82, lift=5)
    k(HIT + 45, x=-66, h=97, lean=3, chest=7, neck=2, rh=(10, -70, 0), lh=(3, -73, 0))
    k(HIT + 56, neck=7)
    # ---- rakip ufka gider
    v(HIT + 1.5, x=236, h=94, lean=26, chest=20, neck=18, rh=(66, -4, 0), lh=(64, -18, 0), ra=(40, -80, 0), la=(54, -64, 0))
    v(HIT + 4, "l", x=430, h=112, pitch=-20, lean=36, chest=20, rh=(74, 2, 0), lh=(74, -10, 0), ra=(66, -60, 0), la=(74, -46, 0))
    v(HIT + 10, "l", x=1240, h=130, pitch=-30)
    return K, V


def runner():
    """Takip cekimi: KJ kosar, kamera onunla gider."""
    K = Fig(KJ_RED, x=0, h=80, lean=42, chest=12, neck=-36, rh=ARMS[0], lh=ARMS[1])
    run(K, 0, 32, 0, 8 * 100, 1, 4, ARMS, (42, 12, -36))
    return K


def eye_shot(dr, age, n, K):
    """Rakibin gozu: siyah yuz, iri acilmis goz; kuculen gozbebeginin icinde uzerine gelen KJ."""
    c = (W / 2 + 10, H / 2 + 6)
    dr.flat((-40, H / 2), (W + 40, H / 2), 620, BLACK)
    for q in range(-26, 27):                                   # goz aki: badem, sivri kose
        x = q / 26
        h = 176 * (1 - abs(x) ** 2.2) ** .75
        dr.flat((c[0] + x * 292, c[1] - h * .98), (c[0] + x * 292, c[1] + h * .86), 15, WHITE)
    p = 214 - 58 * smooth(0, 4, age)
    dr.flat((c[0], c[1] - 14), (c[0] + .1, c[1] - 14), p + 22, (0x4A, 0x4A, 0x52))
    dr.flat((c[0], c[1] - 14), (c[0] + .1, c[1] - 14), p, BLACK)
    u = smooth(3, n, age)
    if age >= 3:
        z = .30 + 1.15 * u ** 2
        R = K.pose(CARD, 1)
        T = lerp(R["hip"], R["fr"], .55)
        d2 = Draw(Cam(T, z, 74, 4, 420, 0, (c[0] - W / 2, c[1] - 14 - H / 2)))
        d2.fig(R, KJ_RED, 0)
        dr.items += d2.items
    dr.needle((c[0] - 420, c[1] - 208), (c[0] + 400, c[1] - 226), 26, (0x3A, 0x3A, 0x42), 12, 2, .5)


def big_card(dr, a, hide=0.0):
    """Kirmizi-beyaz isim karti: ustte kirmizi serit, beyaz yazi."""
    u = 1 - (1 - min(1, a / 4)) ** 3
    x = -(1 - u) * 1000
    dr.flat((x - 60, 84), (x + W + 60, 68), 210, WHITE)
    dr.flat((x - 60, 80), (x + W + 60, 64), 194, KJ_RED)
    text(dr, "20-20-20", x + 60, 22, 44, WHITE, w=9.5)
    text(dr, "DROPKICK", x + 262, 94, 62, WHITE, w=13, shadow=((5, 5), DARK))


def frames():
    K, V = scene()
    RN = runner()
    tl = Timeline(END)
    tl.stop(PUNCH, 4)
    tl.stop(HIT, 6)
    T = tl.build()
    I = {e: tl.idx(e) for e in (LEG, SIDE, FRONT, VS, PUNCH, LEAP, EYE, CARD, DIVE, HIT, HIT + 17)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        b, pb = since(HIT), since(PUNCH)
        kick = (0, 0)
        for e, a, d in ((PUNCH, 12, 3), (LEAP, 6, 0), (HIT, 24, 4), (HIT + 17, 5, 0)):
            q = shake(since(e) - d, a, 10)
            kick = (kick[0] + q[0], kick[1] + q[1])
        if t < LEG:                                            # ---- gerilme
            dr = Draw(Cam((-42, -128), 1.06))
            ground(dr)
            dr.fig(V.pose(t), BLACK)
            dr.fig(K.pose(t), KJ_RED)
            if 20 <= t < 30:
                dr.scuff(-284, i // 2, 4, -1)
            out.append(make(dr.items))
            continue
        if t < SIDE:                                           # ---- alcaktan bacak cekimi
            a = since(LEG)
            dr = Draw(Cam((-246, -44, 0), 2.35, -40, -5, 420, 3, kick))
            r = random.Random(a // 2)
            if a > 3:
                for m in range(10):                            # ayagin altindan geri savrulan toprak
                    s, L = r.uniform(10, 90), r.uniform(12, 44)
                    an = r.uniform(.1, .75)
                    x0, z0 = -284 - s, r.uniform(-34, 26)
                    dr.seg((x0, 4, z0), (x0 - L * math.cos(an), 4 - L * math.sin(an), z0), 6, (0x6A, 0x6A, 0x70), wb=1, parts=3)
            dr.fig(K.pose(t, 1), KJ_RED, 2.0)
            out.append(make(dr.items))
            continue
        if t < VS:                                             # ---- kosu
            side = t < FRONT
            tt = t - SIDE + 2
            R = RN.pose(tt, .03 if side else 1)
            x = RN.v("x", tt)
            f = since(SIDE)
            if side:
                dr = Draw(Cam((x + 14, -106), 1.42))
                r = random.Random(f)
                for m in range(20):
                    y, L, xx = r.uniform(0, H), r.uniform(200, 700), r.uniform(-300, W)
                    dr.needle((xx, y), (xx + L, y), r.uniform(2, 9), (0xE8, 0x4A, 0x42) if m % 3 else WHITE, 5, .8, .65)
                for lb, w in (("hr", 26), ("hl", 18), ("head", 30)):       # ardinda kalan kirmizi izler
                    p = dr.cam.scr(R[lb])
                    for m in range(3):
                        y = p[1] + (m - 1) * w * .8
                        dr.needle((p[0] - 420 - 60 * m, y + 6 * math.sin(f + m)), (p[0] + 4, y), w * (.9, .6, .4)[m], KJ_RED, 8, 1, .85)
                dr.fig(R, KJ_RED, 3.0)
            else:
                dr = Draw(Cam((x + 22, -98, 0), 1.75, 62, -10, 300, -7))
                c = (W / 2 - 10, H / 2)
                dr.rays(c, 270, 760, 34, (0xE8, 0x4A, 0x42), f, 15)
                dr.rays(c, 330, 760, 12, WHITE, f + 50, 9)
                dr.fig(R, KJ_RED, 3.0)
            out.append(make(dr.items, BG_RUN))
            continue
        if EYE <= t < CARD:
            dr = Draw(Cam((0, 0)))
            eye_shot(dr, since(EYE), CARD - EYE, K)
            out.append(make(dr.items))
            continue
        if CARD <= t < DIVE:                                   # ---- isim karti altinda ucus
            a = since(CARD)
            R = K.pose(CARD, 1)
            z = 1.72 + .14 * smooth(0, DIVE - CARD, a)
            dr = Draw(Cam(add(lerp(R["hip"], R["chest"], .3), (10, -34, 0)), z, 52, 2, 330, -4))
            c = dr.cam.scr(R["chest"])
            dr.rays(c, 170, 860, 30, (0xE8, 0x4A, 0x42), a // 2, 18)
            dr.rays(c, 240, 860, 12, WHITE, a // 2 + 70, 10)
            for m, lb in enumerate(("hr", "hl", "head", "sr", "sl")):       # govdeden geriye akan izler
                p, q = R[lb], add(R[lb], (-1, -.36, 0), 420)
                dr.seg(p, q, (12, 12, 34, 10, 10)[m], (0x9A, 0x12, 0x16), wb=2, parts=6)
            dr.fig(R, KJ_RED, 3.5)
            big_card(dr, a)
            out.append(make(dr.items, BG_RUN))
            continue
        base = Cam((104, -128), 1.24) if t < DIVE else Cam((84, -150), 1.08)
        cam = Cam((104, -128), 1.24, kick=kick) if t < DIVE else Cam((84, -150), 1.08, kick=kick)
        RK, RV = K.pose(t), V.pose(t)
        if pb in (1, 2) or b in (1, 2, 3, 4):                  # impact frame'ler: birer kare, kamera sabit
            n = pb if t < DIVE else b
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE), (WHITE, BLACK), (BLACK, WHITE))[n - 1]
            dr = Draw(base, (ink, inv))
            p = base.scr(RK["hr"] if t < DIVE else RK["fr"])
            if t < DIVE:
                dr.rays(p, 110, 700, 38, ink, n, 13)
            elif n in (1, 4):
                dr.rays(p, 90, 860, 52, ink, n, 20)
            else:
                for q in range(17):                            # tekmenin yonunde saga yarilan ekran
                    y = p[1] + (q - 8) * 25 + 8 * math.sin(q * 3 + n)
                    dr.needle((p[0] - 120 + 13 * abs(q - 8), p[1] + (y - p[1]) * .55), (W + 220, p[1] + (y - p[1]) * 1.5), (44, 12, 26, 9)[q % 4], ink, 12, 1, .45)
                dr.ring(add(RK["fr"], (18, 6, 0)), 104 + 46 * n, 20, ink, (.24, 0, 0), (0, 1, 0), seed=n)
            dr.fig(RV, BLACK)
            dr.fig(RK, KJ_RED)
            out.append(make(dr.items, BG_BLACK if inv == BLACK else BG_WHITE))
            continue
        dr = Draw(cam)
        ground(dr)
        if t < PUNCH:                                          # iz halinde girer
            for m, lb in enumerate(("head", "chest", "hip", "hr")):
                p = RK[lb]
                dr.seg(add(p, (-360, 0, 0)), p, 1, KJ_RED, wb=(26, 16, 12, 12)[m], parts=8)
        if LEAP <= t < LEAP + 9:
            a = t - LEAP
            for m, x in enumerate((24, 38, 52, 66)):
                dr.seg((x, -10 - 34 * a, 0), (x, max(-600, RK["hip"][1] + 120), 0), 1, KJ_RED if m % 2 else BLACK, wb=max(1, 11 - 1.4 * a), parts=5)
            for s in (-1, 1):
                dr.scuff(46 + 8 * s, i + s, 8 - int(a * .8), s, size=1.7)
        if DIVE <= t < HIT:
            for m, (w, c) in enumerate(((64, KJ_RED), (34, DARK))):
                dr.seg(add(RK["hip"], (-440, -340, 0)), RK["hip"], 2, c, wb=w, parts=9)
        if t < HIT + 9:
            if b >= 5:                                         # arkasinda biraktigi yol
                x0, x1 = 236, min(900, RV["hip"][0] - 20)
                for m, (dy, w, c) in enumerate(((-26, 26, KJ_RED), (0, 44, KJ_RED), (24, 16, DARK), (46, 22, KJ_RED))):
                    dr.seg((x0 + 14 * m, -150 + dy, 0), (x1, -128 + dy * 1.2, 0), 1, c, wb=max(1, w * (1 - (b - 5) / 7)), parts=7)
            dr.fig(RV, BLACK)
        if -1.2 <= t - PUNCH <= .5:
            dr.tail([K.pose(t - q)["hr"] for q in (1.5, 1, .5)] + [RK["hr"]], 20, KJ_RED, 3)
        if t < LEAP + 6 or t >= DIVE:
            dr.fig(RK, KJ_RED)
        if pb == 0 or 3 <= pb < 6:
            dr.burst(K.pose(PUNCH)["hr"], 0 if pb == 0 else pb - 2, 105, 12, d=-.1)
        if b == 0 or 5 <= b < 8:
            dr.burst(K.pose(HIT)["fr"], 0 if b == 0 else b - 4, 190, 4, d=.05)
        if 5 <= b < 14:                                        # yandan gorunen sok halkasi + yer boyunca ruzgar
            a = b - 5
            for m, (d, w, c) in enumerate(((0, 40, KJ_RED), (1.5, 18, DARK), (3, 14, KJ_RED))):
                if a >= d:
                    e = a - d
                    dr.ring((206 + 16 * e, -160, 0), 90 + 230 * (1 - math.exp(-e / 3)), max(1, w * math.exp(-e / 3)), c, (.26, 0, 0), (0, 1, 0), seed=m)
            for m in range(6):
                dr.scuff(180 + 52 * m, i + m, 4, 1, size=2 * math.exp(-a / 6))
        if 14 <= b < 32:                                       # uzakta carpar: sag kenardan kirintilar gelir
            a = b - 14
            r = random.Random(9)
            for m in range(12):
                x, y = 470 - r.uniform(4, 15) * a, -r.uniform(30, 190) - r.uniform(2, 11) * a + .75 * a * a
                if y < 2:
                    L, an = r.uniform(8, 26), r.uniform(0, 3) + .2 * a
                    dr.seg((x, y, 0), (x + L * math.cos(an), y + L * math.sin(an), 0), r.uniform(6, 14), (0x2C, 0x2C, 0x30), wb=2, parts=3)
        if HIT + 17 <= t < HIT + 31:                           # kayarak durus: iki ayaktan toprak
            q = 1 - (t - HIT - 17) / 14
            for ft in ("fr", "fl"):
                dr.scuff(RK[ft][0] + 6, i, int(2 + 6 * q), 1, size=.7 + 1.1 * q)
                dr.seg((RK[ft][0], 11, 0), (RK[ft][0] + 90 * (1 - q) + 6, 11, 0), 4, (0x5A, 0x5A, 0x60), wb=1, parts=3)
        out.append(make(dr.items))
    return out
