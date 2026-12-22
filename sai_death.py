"""Saitama 7: DEATH COUNTER. Yumruk bosluga gider, arkasinda olum belirir. Yumruk yuzune bir parmak kala durur; ruzgari sehri siler."""
import math

from kj_awaken import wave
from kj_ruin import run
from kj_seasons import fist
from sai_motor import *  # noqa: F401,F403

HIT, DARK, TURN, OLU, FIST, WHITE_, REL, MED, FALL, END = 24, 34, 64, 74, 86, 96, 113, 147, 185, 224
KX, VX = -60, 81                                               # karsi vurustan sonra rakip VX'te, Saitama saginda


def scene():
    # A: once sirti donuk Saitama; B: karsi vuran (rakibin arkasinda)
    A = Fig(SUIT, x=KX, h=97, yaw=180, lean=2, chest=6, neck=3, rh=(8, -71, 0), rf=(KX + 14, 0, 0), lf=(KX - 14, 0, 0))
    V = Fig(BLACK, x=390, h=84, yaw=180, lean=20, chest=10, neck=-12, rf=(416, 0, 0), lf=(364, 0, 0), pitch=0, tw=0)
    v = V.k
    run(V, 0, 20, 390, 118, -1, 5)
    V.hold(20, "rf", "lf")
    v(20, tw=-28, rh=(-34, 0, 10), lh=(44, -14, 0), h=80, lean=8, chest=2, neck=-6)
    V.step("lf", 19, 23, 38, lift=8)
    V.step("rf", 20, 24, 128, lift=6)
    v(HIT, x=VX, h=85, lean=19, chest=12, neck=-14, tw=34, lh=(4, -46, 0))
    v(HIT, "hit", rh=(78, 8, 0))
    v(HIT + 4, x=VX - 4, lean=21)
    v(DARK, x=VX - 4, lean=21, chest=12, neck=-14)
    # ---- karanlikta dogrulur, yavasca doner
    v(DARK + 12, x=VX, h=92, lean=5, chest=7, neck=2, tw=0, rh=(24, -44, 6), lh=(22, -46, -6))
    V.hold(DARK + 4, "rf", "lf")
    v(DARK + 14, rf=(VX + 14, 0, 0), lf=(VX - 14, 0, 0))
    v(TURN, yaw=180)
    v(TURN + 7, yaw=360, h=94, lean=0, chest=2, neck=-6, rh=(14, -66, 8), lh=(12, -66, -8))
    v(TURN + 7, rf=(VX - 14, 0, 0), lf=(VX + 14, 0, 0))
    v(REL, lean=-3, chest=-2, neck=-9)
    # ---- kaskati devrilir
    v(FALL, x=VX, h=94, pitch=0, lean=-3, chest=-2, neck=-9)
    V.hold(FALL, "rf", "lf")
    v(FALL, ra=(-10, -93, 0), la=(12, -93, 0), air=0)
    v(FALL + 1, air=1)
    for q in range(1, 11):                                     # topuk cevresinde donen kutuk
        an = math.radians(-88 * (q / 10) ** 2)
        v(FALL + q, "l", pitch=math.degrees(an), x=VX + 94 * math.sin(an), h=max(12, 94 * math.cos(an)))
    v(FALL + 13, x=VX - 95, h=17, pitch=-92)
    v(FALL + 16, x=VX - 96, h=9, pitch=-89, lean=0, chest=2, neck=4)
    # ---- Saitama: yumrugu yuzune bir parmak kala durdurur
    x = VX + 151
    K = Fig(SUIT, x=x, h=86, yaw=180, lean=15, chest=11, neck=-11, tw=32, rh=(77, 4, 0), lh=(4, -56, 0), rf=(x + 42, 0, 0), lf=(x - 36, 0, 0))
    k = K.k
    K.hold(MED + 6, *K.ch)
    k(MED + 15, x=x + 2, h=96, lean=3, chest=6, neck=2, tw=0, rh=(30, -44, 0), lh=(4, -72, 0))
    K.step("lf", MED + 7, MED + 14, x - 10, lift=6)
    k(MED + 20, rh=(8, -71, 0), h=97)
    k(MED + 20, yaw=180)
    K.hold(MED + 20, "rf", "lf")
    K.step("lf", MED + 21, MED + 26, x + 16, lift=5, z=8)
    K.step("rf", MED + 25, MED + 30, x + 24, lift=5)
    k(MED + 29, yaw=360, x=x + 8)
    walk(K, MED + 30, x + 8, 6, 58, 8, "lf", 1)
    return K, V, A


def dev(dr, f, u):
    """Rakibin ardinda yukselen kapkara Saitama: yalniz kirmizi hatlar ve gozler."""
    G = Fig(SUIT, x=0, h=95, yaw=180, lean=2, chest=2, neck=10, rh=(6, -60, 40), lh=(6, -60, -40), rf=(0, 0, -24), lf=(0, 0, 24))
    C = dev.C = getattr(dev, "C", None) or Cape(G, 60, lambda t: (10, -22 + 5 * math.sin(.4 * t), 9 * math.sin(.3 * t)))
    d = Draw(Cam((0, -150, 0), 3.5 + .3 * u, -90, -8, 520, 0, (0, 20 + 270 * (1 - smooth(0, 16, f)))))
    R = G.pose(f, 1)
    d.hero(R, C.at(f), 5, (0xB4, 0x12, 0x18), False, (BLACK, .97))
    h, k = d.cam.scr(R["head"]), d.cam.f / d.cam.view(R["head"])[2]
    g = smooth(12, 18, f)
    for s in (-1, 1):
        if g > 0:
            for w, c in ((7, (0xB4, 0x12, 0x18)), (3, (0xFF, 0x9A, 0x8A))):
                d.needle((h[0] + s * 3.4 * k, h[1] + 2.4 * k), (h[0] + s * 13 * k, h[1] - 1.6 * k), w * k * .55 * g, c, 7, 1, .5)
    dr.items += d.items


def dip(dr, gap, inv=False):
    """Yakin plan: rakibin yuzu ve bir parmak otede duran yumruk."""
    c = (W * .27, H * .48)
    if inv:
        dr.flat((c[0] - 40, c[1] + 170), (c[0] - 90, H + 160), 128, WHITE)
        dr.flat(c, (c[0] + .1, c[1]), 318, WHITE)
    dr.flat((c[0] - 40, c[1] + 170), (c[0] - 90, H + 160), 118, BLACK)
    dr.flat(c, (c[0] + .1, c[1]), 308, BLACK)
    x = c[0] + 154 + gap
    fist(dr, (x - W / 2, -6), math.pi, 285, OUT, 0, 0, GLOVE)
    q = lambda a: x + 285 * a
    dr.flat((q(1.32), H / 2 - 4), (q(3.2), H / 2 - 4), 176, OUT)
    dr.flat((q(1.32), H / 2 - 4), (q(3.2), H / 2 - 4), 166, GLOVE)


def frames():
    K, V, A = scene()
    CA = Cape(A, DARK, lambda t: (6, -2, 0))
    C = Cape(K, END, lambda t: (34 * math.exp(-(t - REL) / 9), -6, 0) if REL <= t < REL + 26 else (0, 0, 0))
    tl = Timeline(END)
    tl.stop(REL, 3)
    T = tl.build()
    I = {n: tl.idx(n) for n in (HIT, DARK, TURN, OLU, FIST, WHITE_, REL, MED, FALL)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        if t < DARK:                                           # ---- yumruk bosluga
            q = since(HIT)
            dr = Draw(Cam((40, -124), 1.36))
            city(dr)
            yer(dr)
            title(dr, "DEATH COUNTER", i - 2, 30)
            RV = V.pose(t)
            if t < HIT - 1:
                dr.hero(A.pose(t), CA.at(t))
            else:                                              # yerinde yalniz savrulan kumas cizgileri
                e = q + 1
                if e < 5:
                    for m in range(7):
                        y = -40 - 24 * m
                        x0 = KX - 10 + 8 * (m % 3)
                        dr.needle(dr.cam.scr((x0 - 14 * e, y, 0)), dr.cam.scr((x0 + 90 + 46 * e, y - 6, 0)), (13, 7, 10)[m % 3] * (1 - e / 5), (OUT, SUIT, GLOVE, GREY)[m % 4], 7, 1, .4)
            dr.foe(RV)
            if q >= 5:                                         # karanlik yanlardan kapanir
                u = (q - 4) / (DARK - HIT - 4)
                w = (W / 2 + 40) * u ** 1.5
                for s in (0, 1):
                    x = w / 2 - 20 if s == 0 else W - w / 2 + 20
                    dr.flat((x, -200), (x, H + 200), w + 40, BLACK)
            out.append(make(dr.items))
            continue
        if OLU <= t < FIST:                                    # ---- tam ekran OLUM
            f = since(OLU)
            dr = Draw(Cam((0, 0)))
            olum(dr, (W / 2, H / 2), 400 * (1 + .35 * (1 - min(1, f / 2)) ** 2), GLOVE, .095)
            out.append(make(dr.items, K_))
            continue
        if t < OLU:                                            # ---- karanlik: arkasinda yukselir
            f = since(DARK)
            dr = Draw(Cam((0, 0)))
            dev(dr, f, smooth(0, 40, f))
            d = Draw(Cam((VX, -196, 0), 1.08, -90, -5, 560))
            d.foe(V.pose(t, 1), 4.0)
            dr.items += d.items
            out.append(make(dr.items, K_))
            continue
        if t < REL:                                            # ---- yumruk yuze bir parmak kala durur
            f = since(FIST)
            gap = (760, 300, 60, 6, 18, 14)[f] if f < 6 else 14
            dr = Draw(Cam((0, 0)))
            if t < WHITE_:
                dip(dr, gap, True)
                if f < 3:
                    for m in range(9):
                        y = H * (.18 + .08 * m)
                        dr.needle((W * .5 + gap * .4, y), (W + 200, y + 6 * (m - 4)), (14, 6, 9)[m % 3], (WHITE, GLOVE)[m % 2], 7, 1, .6)
                out.append(make(dr.items, K_))
            else:                                              # sessizlik
                dip(dr, gap)
                out.append(make(dr.items))
            continue
        b = since(REL)
        if b < 3:
            cam = Cam((150, -138), 1.36)

            def draw(dr):
                q = cam.scr(K.pose(REL)["hr"])
                if b == 1:
                    for m in range(15):
                        y = (m - 7) * 30
                        dr.needle((q[0] - 40 - 9 * abs(m - 7), q[1] + y * .3), (-300, q[1] + y * 1.5), (46, 14, 30, 9)[m % 4], dr.mono[0], 10, 1, .55)
                dr.foe(V.pose(REL))
                dr.hero(K.pose(REL), C.at(REL))
            out.append(impact(cam, b, K.pose(REL)["hr"], draw, 25, 120))
            continue
        RK, RV = K.pose(t), V.pose(t)
        if t < MED:                                            # ---- genis: ruzgar rakibin iki yanindan gecip sehri siler
            a = b - 3
            cam = Cam((-250, -205), .66, kick=shake(a, 26, 18))
            dr = Draw(cam)
            fx = cam.scr((VX - 60 - 120 * a, 0, 0))[0]
            city(dr, gone=lambda X: .94 * smooth(0, 7, (X - fx) / 50) if X < cam.scr((VX, 0, 0))[0] else 0)
            yer(dr)
            for q in range(10):
                X = VX - 90 - 105 * q
                puff(dr, (X, -20 - 30 * (q % 3)), a - (VX - X) / 120, 74, 160 + q, 6, -1, (0xDC, 0xDE, 0xE2), 20)
            for m, (d, w, h, c) in enumerate(((0, 36, 250, OUT), (2.5, 16, 210, GREY), (4, 26, 270, GLOVE), (7, 12, 190, OUT))):
                e = a - d
                if 0 <= e < 17:
                    wave(dr, VX - 60 - 112 * e, -140, h * (.35 + .65 * min(1, e / 4)), w * math.exp(-e / 9), c, -.34, m)
            blast(dr, VX - 50, -150, a, 170, 1.6, 15, 25, 13, -1)
            for q in range(10):
                puff(dr, (VX - 60 - 95 * q, 4), a - q * .75, 44, 130 + q, 5, -1)
            for q in range(18):
                x = VX - 50 - 62 * q
                if a * 120 > VX - x:
                    dr.seg((x, 14 + 3 * (q % 2), 0), (x - 40 - 11 * (q % 3), 14 + 3 * (q % 2), 0), 3, (0x9A, 0x9A, 0xA0), wb=1, parts=2)
            dr.foe(RV)
            dr.hero(RK, C.at(t), 2.6)
            out.append(make(dr.items))
            continue
        f = since(FALL)
        dr = Draw(Cam((150, -126), 1.3, kick=shake(f - 10, 5)))
        city(dr, gone=lambda X: .94 if X < 420 else 0)
        yer(dr)
        for q in range(2):
            puff(dr, (VX - 60 - 90 * q, 4), f - 10, 24, 200 + q, 5, (1, -1)[q])
        dr.foe(RV)
        dr.hero(RK, C.at(t))
        out.append(make(dr.items))
    return out
