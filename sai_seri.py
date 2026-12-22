"""Saitama 3: CONSECUTIVE PUNCHES. Tek duzeyli bezgin ifade, yuzlerce yumruk; uc ayri kamera, sonda tek noktalama."""
import math

from sai_motor import *  # noqa: F401,F403

S0, POV, ARKA, STOP, FIN, END = 17, 40, 60, 80, 93, 140
KX = -100


def scene():
    K = Fig(SUIT, x=KX, h=97, lean=2, chest=6, neck=3, rh=(8, -71, 0), rf=(KX - 14, 0, 0), lf=(KX + 14, 0, 0), tw=0)
    V = Fig(BLACK, x=66, h=90, yaw=180, lean=9, chest=8, neck=2, rf=(92, 0, 0), lf=(40, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4), pitch=0, air=0, ra=(-8, -88, 0), la=(16, -84, 0))
    k, v = K.k, V.k
    # ---- iki yumrugunu gogsune ceker, bir adim girer
    K.hold(5, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf", "tw")
    k(11, h=92, lean=-2, chest=-2, neck=4, rh=(12, -26, 12), lh=(14, -24, -12))
    K.step("lf", 9, 15, KX + 48, lift=7)
    k(S0, x=KX + 24, h=87, lean=12, chest=9, neck=-8, tw=24)
    k(S0, "hit", rh=(60, 0, 0), lh=(12, -14, -8))
    for q in range(int((STOP - S0) / 2.5)):                    # govde her yumrukta kucuk doner
        t = S0 + 2.5 * q
        s = 1 if q % 2 == 0 else -1
        k(t, tw=20 * s, x=KX + 24 + .5 * q)
        k(t, rh=(58 if s > 0 else 14, -2, 6), lh=(14 if s > 0 else 58, -2, -6))
    x1 = K.v("x", STOP)
    K.hold(S0 + 6, "rf")
    K.step("rf", S0 + 6, S0 + 12, KX - 2, lift=5)
    # ---- durur; son yumruk
    k(STOP + 2, x=x1, tw=0, rh=(16, -26, 10), lh=(16, -26, -10), h=88, lean=8, chest=6, neck=-4)
    k(FIN - 5, x=x1 - 4, h=86, lean=-3, chest=-4, neck=6, tw=-30, rh=(-46, -10, 16), lh=(36, -20, 0))
    k(FIN - 3, x=x1 - 4, tw=-32, rh=(-48, -9, 16))
    k(FIN, x=x1 + 24, h=84, lean=17, chest=12, neck=-13, tw=34, lh=(2, -54, 0))
    k(FIN, "hit", rh=(78, 2, 0))
    K.step("lf", FIN - 4, FIN - 1, KX + 78, lift=6)
    k(FIN + 18, x=x1 + 24, h=84, lean=17, chest=12, neck=-13, tw=34, rh=(77, 1, 0), lh=(2, -54, 0))
    k(FIN + 29, x=x1 + 22, h=96, lean=2, chest=6, neck=2, tw=0, rh=(26, -48, 0), lh=(4, -72, 0))
    K.hold(FIN + 20, "rf")
    K.step("rf", FIN + 21, FIN + 29, KX + 48, lift=6)
    for q in range(3):                                         # elini hafifce silkeler
        k(FIN + 32 + 4 * q, rh=(28, -44 + (10 if q % 2 else -8), 0))
    k(FIN + 48, rh=(8, -71, 0))
    # ---- rakip: ilk yumrukla ayaklari kesilir, havada savrulur
    V.hold(S0, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    v(S0, x=48)
    v(12, x=66)
    v(S0 + 2, air=1)
    P = [(-10, -16, -34, (14, 20, 0), (30, -30, 0), (24, -80, 0), (44, -66, 0)), (16, 14, 26, (44, -30, 0), (10, 10, 0), (10, -88, 0), (30, -78, 0)),
         (-4, -20, 30, (30, 30, 0), (52, -8, 0), (34, -76, 0), (12, -90, 0)), (22, 6, -30, (8, -40, 0), (36, 26, 0), (20, -84, 0), (48, -60, 0)),
         (4, -10, -10, (56, 6, 0), (24, -46, 0), (2, -92, 0), (36, -74, 0))]
    n = int((STOP - S0) / 3)
    for q in range(n):
        a = P[(q * 3) % 5]
        v(S0 + 2 + 3 * q, lean=a[0], chest=a[1], neck=a[2], rh=a[3], lh=a[4], ra=a[5], la=a[6], h=104 + (q * 7 % 5) * 2, x=52 + .8 * q, pitch=-8 - 6 * (q % 2))
    xv = V.v("x", STOP - 1)
    v(STOP + 1, x=xv, h=112, lean=-4, chest=-8, neck=-16, rh=(40, 10, 0), lh=(48, -8, 0), ra=(16, -86, 0), la=(34, -76, 0), pitch=-10)
    v(FIN, x=xv - 8, h=106, lean=-2, chest=-4, neck=-8, rh=(36, 6, 0), lh=(44, -12, 0), pitch=-10)
    v(FIN + 2, x=xv + 90, h=112, lean=30, chest=22, neck=20, rh=(72, 6, 0), lh=(70, -10, 0), ra=(56, -64, 0), la=(66, -50, 0))
    v(FIN + 11, "l", x=xv + 1300, h=170, pitch=-560)
    K.touch(FIN, FIN + .8, "rh", lambda t: add(V.pose(t)["chest"], (-12, 4, 0)), 2)
    return K, V


def frames():
    K, V = scene()

    def wind(t):
        if S0 <= t < STOP:
            return (-20, -7, 0)
        return (-26 * math.exp(-(t - FIN) / 7), -5, 0) if FIN <= t < FIN + 20 else (0, 0, 0)
    C = Cape(K, END, wind)
    tl = Timeline(END)
    tl.stop(S0 + 1, 1)
    tl.stop(FIN, 4)
    T = tl.build()
    I = {n: tl.idx(n) for n in (S0, POV, ARKA, STOP, FIN)}

    def aim2(r):
        return (V.v("x", tt) - 14, -196 + r.uniform(0, 96), r.uniform(-4, 4))
    out = []
    for i, t in enumerate(T):
        tt = t
        since = lambda e: i - I[e]
        b = since(FIN)
        if POV <= t < ARKA:                                    # ---- rakibin gozunden: yumruklar ekrani doldurur
            R = K.pose(t, 1)
            a = since(POV)
            xk = K.v("x", t)
            dr = Draw(Cam((xk + 8, -146, 0), 1.0, 90, -2, 270))
            dr.rays((W / 2, H * .44), 190, 900, 30, OUT, i, 10)
            for q in range(2):                                 # kollarin yolu bos kalmasin diye govde once
                pass
            Rb = dict(R)
            Rb["hr"], Rb["hl"], Rb["er"], Rb["el"] = R["sr"], R["sl"], R["sr"], R["sl"]
            dr.hero(Rb, C.at(t), 4)
            barrage(dr, R, t, lambda r: (xk + r.uniform(196, 236), -146 + r.uniform(-46, 46), r.uniform(-82, 82)), 11, 5.0, 1.25, False, 3)
            out.append(make(dr.items, YEL))
            continue
        if ARKA <= t < STOP:                                   # ---- omuz ustu: pelerin ruzgarda, rakip onunde eziliyor
            R = K.pose(t, 1)
            dr = Draw(Cam((K.v("x", t) + 56, -142, 0), 1.95, -58, 9, 400, -3))
            r = random.Random(i // 2)
            for q in range(16):                                # yumruk ruzgari
                y, z0 = r.uniform(-250, -40), r.uniform(-60, 170)
                x = r.uniform(80, 420)
                dr.seg((x, y, z0), (x + r.uniform(120, 260), y + r.uniform(-8, 8), z0), 7, (OUT, GREY, GLOVE)[q % 3], wb=.8, parts=4)
            dr.foe(V.pose(t, 1), 3.0)
            Rb = dict(R)
            Rb["hr"], Rb["hl"], Rb["er"], Rb["el"] = R["sr"], R["sl"], R["sr"], R["sl"]
            barrage(dr, R, t, lambda r: (V.v("x", t) - 14, -196 + r.uniform(0, 96), r.uniform(-20, 20)), 10, 5.0, 1.0, True, 9)
            dr.hero(Rb, C.at(t), 4)
            out.append(make(dr.items, YEL))
            continue
        if 0 <= b < 4:
            cam = Cam((10, -138), 1.5)

            def draw(dr):
                dr.foe(V.pose(FIN))
                dr.hero(K.pose(FIN), C.at(FIN))
            out.append(impact(cam, b, K.pose(FIN)["hr"], draw, 9, 110))
            continue
        RK, RV = K.pose(t), V.pose(t)
        a = b - 4
        q = shake(a, 20, 14)
        w = shake(int(since(S0) % 2), 3) if S0 < t < POV else (0, 0)
        dr = Draw(Cam((6, -124), 1.36, kick=(q[0] + w[0], q[1])))
        city(dr, gone=(lambda X: .6 * smooth(0, 6, a - 2 - (X - 430) / 80) if 430 < X < 800 else 0) if a >= 0 else None)
        yer(dr)
        title(dr, "CONSECUTIVE PUNCHES", i - 2, 36, size=40)
        if a >= 0:
            blast(dr, K.v("x", FIN) + 96, -142, a, 130, 1.1, 11, 19, 6)
            for q in range(6):
                puff(dr, (60 + 62 * q, 4), a - q * .8, 34, 90 + q, 5, 1)
        if S0 < t < POV:                                       # arkaya bosalan hava
            blast(dr, V.v("x", t) + 30, -148, 1 + (i % 3) * 1.3, 70, .8, 9, 9, i // 3)
            puff(dr, (90, 4), (i - I[S0]) % 9, 22, i // 9, 4, 1)
        dr.foe(RV)
        if S0 + 1 < t < POV:
            Rb = dict(RK)
            Rb["hr"], Rb["hl"], Rb["er"], Rb["el"] = RK["sr"], RK["sl"], RK["sr"], RK["sl"]
            dr.hero(Rb, C.at(t))
            barrage(dr, RK, t, aim2, 9, 5.0, 1.0, True)
        else:
            if FIN - 1.6 <= t < FIN:
                dr.tail([K.pose(t - q)["hr"] for q in (2, 1.4, .7)] + [RK["hr"]], 18, GLOVE, 3)
            dr.hero(RK, C.at(t))
        if since(S0) in (0, 1, 2):
            dr.burst(K.pose(S0)["hr"], since(S0), 60, 4, GLOVE)
        out.append(make(dr.items))
    return out
