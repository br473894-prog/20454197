"""Saitama 8: TABLE FLIP. Elini topraga saplar, catlak rakibin cevresini dolasir; kart; zemini masa gibi kaldirip gezegeni dagitir."""
from sade import *  # noqa: F401,F403

SAP, UST, KART, KAL, FLIP, KIR_, ARA, UZAY, SON, END = 24, 32, 58, 80, 108, 126, 134, 156, 184, 236
KX, VX, EX, PX = -130, 220, -66, 640                           # kahraman, rakip, levhanin ucu, donme ekseni
TILT = 13                                                      # kaldirirken derece


def aci(t):
    if t < FLIP:
        return TILT * smooth(KAL + 3, FLIP - 2, t)
    u = min(1.2, (t - FLIP) / (KIR_ - FLIP))
    return TILT + 74 * u ** 1.7


def scene():
    K, V = dur(BLACK, KX), gard(VX)
    k, v = K.k, V.k
    K.hold(5, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    K.step("lf", 5, 12, KX + 34, lift=7)
    k(13, x=KX + 6, h=94, lean=-6, chest=-8, neck=8, rh=(-6, 76, 0), lh=(20, -50, 0))
    k(SAP - 4, x=KX + 6, h=95, lean=-8, chest=-10, neck=9, rh=(-14, 75, 0), lh=(24, -46, 0))
    k(SAP, x=KX + 14, h=46, lean=52, chest=30, neck=-46, lh=(-4, -46, 0))
    k(SAP, "hit", rh=(20, -72, 0))
    K.touch(SAP, KART, "rh", lambda t: (EX, 12, 0), 1.5)
    # ---- kaldirma: once dizler, sonra sirt
    k(KART, x=KX + 14, h=45, lean=54, chest=30, neck=-46, rh=(20, -72, 0), lh=(-4, -46, 0))
    k(KAL, h=44, x=KX + 8, lean=56, chest=26, neck=-46, rh=(28, -64, 0), lh=(30, -64, 0))
    k(FLIP - 6, h=78, x=KX + 8, lean=20, chest=12, neck=-14, rh=(44, -40, 0), lh=(46, -42, 0))
    k(FLIP - 1, h=74, x=KX + 8, lean=20, chest=14, neck=-14, rh=(40, -44, 0), lh=(42, -46, 0))
    k(FLIP + 4, h=98, x=KX + 16, lean=-6, chest=-10, neck=2)
    k(FLIP + 4, "hit", rh=(16, 76, 0), lh=(24, 73, 0))
    k(UZAY, h=97, lean=-4, chest=-8, neck=0, rh=(15, 76, 0), lh=(23, 73, 0), x=KX + 14)
    tip = lambda t: uc(t)
    K.touch(KAL, FLIP + 1, "rh", lambda t: add(tip(t), (0, 4, 0)), 1.5)
    K.touch(KAL, FLIP + 1, "lh", lambda t: add(tip(t), (8, 2, 0)), 1.5)
    # ---- ellerini silkeler
    k(SON, h=97, lean=2, chest=6, neck=6, x=KX + 10, rh=(34, -22, 0), lh=(34, -30, 0), rf=(KX - 6, 0, 0), lf=(KX + 26, 0, 0))
    for q in range(5):
        s = 1 if q % 2 else -1
        k(SON + 8 + 4 * q, rh=(35, -24 + 9 * s, 0), lh=(35, -26 - 9 * s, 0))
    k(SON + 30, rh=(34, -24, 0), lh=(34, -28, 0))
    k(SON + 38, rh=(9, -71, 0), lh=(3, -73, 0), neck=4)
    k(SON + 46, neck=14, chest=9)
    # ---- rakip: saskin, sonra levhayla birlikte yukari
    v(SAP, neck=0)
    v(SAP + 6, h=88, lean=4, chest=4, neck=16, rh=(26, -40, 0), lh=(34, -36, 0))
    v(KART, h=88, lean=4, chest=4, neck=16)
    v(KAL + 8, h=80, lean=14, chest=6, neck=-4, rh=(50, -24, 0), lh=(-24, -34, 0))
    v(FLIP, h=74, lean=18, chest=8, neck=-6, rh=(56, -10, 0), lh=(-34, -20, 0))
    return K, V


def uc(t):
    a = math.radians(aci(t))
    d = PX - EX
    return (PX - d * math.cos(a), 9 - d * math.sin(a), 0)


def levha(dr, t, w=5.0):
    """Yerden kopan tabla: ustu duz, alti kirik."""
    a = math.radians(aci(t))
    c, s = math.cos(a), math.sin(a)
    q = lambda d, h: dr.cam.scr((PX - d * c - h * s, 9 - d * s + h * c, 0))
    L = PX - EX
    r = random.Random(7)
    n = 22
    B = [r.uniform(46, 92) * (.55 if i in (0, n) else 1) for i in range(n + 1)]
    m = 44
    k = dr.cam.f / 6000
    for i in range(m):
        d = L * (i + .5) / m
        j = min(n - 1, int(d / L * n))
        f = d / L * n - j
        h = B[j] + (B[j + 1] - B[j]) * f
        dr.flat(q(d, 13), q(d, max(14, h - 13)), L / m * 1.35 * k, TAS)
    for i in range(n):
        dr.flat(q(L * i / n, B[i]), q(L * (i + 1) / n, B[i + 1]), w, BLACK)
    dr.flat(q(0, 0), q(L, 0), w, BLACK)
    dr.flat(q(L, 0), q(L, B[n]), w, BLACK)
    for i in range(2, n, 3):                                   # iceride birkac kirik
        dr.flat(q(L * i / n, B[i]), q(L * (i + .5) / n, B[i] * .45), w * .6, BLACK)


def cukur(dr, w=5.0):
    """Levhanin koptugu bosluk: yer cizgisi EX'te biter, kirik kenar asagi iner."""
    P = [(-2600, 9), (EX, 9), (EX + 16, 44), (EX + 6, 78), (EX + 40, 118), (EX + 34, 170), (EX + 90, 260)]
    for a, b in zip(P, P[1:]):
        dr.seg((*a, 0), (*b, 0), w, BLACK)
    P = [(2600, 9), (PX, 9), (PX - 18, 50), (PX - 4, 90), (PX - 44, 140), (PX - 60, 260)]
    for a, b in zip(P, P[1:]):
        dr.seg((*a, 0), (*b, 0), w, BLACK)


def catlak_yolu():
    """Elden cikip rakibin arkasinda birlesen iki kol (yer duzlemi x, z)."""
    out = []
    for s in (1, -1):
        r = random.Random(5 + s)
        P = [(EX, 0), (EX + 26, 34 * s), (EX + 20, 90 * s), (EX + 70, 150 * s)]
        while P[-1][0] < 380:
            P.append((P[-1][0] + r.uniform(34, 66), s * (165 + r.uniform(-24, 24))))
        P += [(410, 110 * s), (432, 56 * s), (424, 0)]
        out.append(P)
    return out


def frames():
    K, V = scene()
    C = Cape(K, END, lambda t: (-44, -26, 0) if SAP - 3 <= t < SAP + 4 else (-30, -6 + 2 * math.sin(.5 * t), 0) if t < FLIP and t >= SAP else (-22, -4, 0) if FLIP <= t < FLIP + 12 else (0, 0, 0))
    tl = Timeline(END)
    tl.stop(SAP, 2)
    T = tl.build()
    I = {n: tl.idx(n) for n in (SAP, UST, KART, KAL, FLIP, KIR_)}
    Y = catlak_yolu()
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        if t < UST:                                            # ---- 2B: el topraga
            b = since(SAP) - 1
            dr = Draw(Cam((60, -120), 1.05, kick=shake(b, 12, 9)))
            dr.seg((-2600, 9, 0), (2600, 9, 0), 4, BLACK)
            ad(dr, "TABLE FLIP", i, 28)
            dr.foe(V.pose(t))
            dr.hero(K.pose(t), C.at(t))
            dr.vurus((EX, 6, 0), since(SAP), 70, 4, -math.pi / 2)
            ucan(dr, EX, b, 8, 3, 0, .6, (4, 9))
            out.append(make(dr.items))
            continue
        if t < KART:                                           # ---- ustten: catlak cevresini dolasir
            a = t - UST
            u = a / (KART - UST - 5)
            dr = Draw(Cam((170, -30, 0), 1.12 + .05 * u, -52, 33, 720, -2))
            for P in Y:
                L = sum(math.dist(p, q) for p, q in zip(P, P[1:])) * min(1, u) ** 1.3
                for p, q in zip(P, P[1:]):
                    d = math.dist(p, q)
                    if L <= 0:
                        break
                    f = min(1, L / d)
                    e = (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
                    dr.seg((p[0], 8, p[1]), (e[0], 8, e[1]), 9, BLACK)
                    L -= d
                    if L <= 0 and u < 1:                       # ucta siçrayan parcalar
                        r = random.Random(int(t))
                        for _ in range(4):
                            kaya3(dr, (e[0] + r.uniform(-14, 14), r.uniform(-34, 0), e[1] + r.uniform(-14, 14)), r.uniform(4, 9), _, a)
            v0 = V.pose(t, 1)
            dr.foe3(v0)
            dr.hero3(K.pose(t, 1), C.at(t))
            out.append(make(dr.items))
            continue
        if t < KAL:                                            # ---- kart: animedeki gibi iki satir
            a = t - KART
            dr = Draw(Cam((0, 0)))
            for q, s in enumerate(("KILLER MOVE", "SERIOUS SERIES")):
                if a >= 2 + 7 * q:
                    text(dr, s, W / 2 - text_w(s, 46) / 2 + 6, 176 + 74 * q, 46, WHITE, w=9.5)
            out.append(make(dr.items, K_))
            continue
        if t < FLIP:                                           # ---- yakin: kenar yavas yavas kalkar
            a = t - KAL
            j = 1.6 * math.sin(2.1 * a) * smooth(0, 8, a)      # yerin direnci
            dr = Draw(Cam((-10, -84), 1.72 - .12 * smooth(0, 28, a), kick=(0, j)))
            cukur(dr)
            levha(dr, t)
            r = random.Random(4)
            for q in range(12):                                # kenardan dokulen parcalar
                e = (a * .8 + q * 3.1) % 14
                x = EX + 8 + 34 * q * .8 + r.uniform(-8, 8)
                y = uc(t)[1] + 70 + .9 * e * e
                if a > 5:
                    kaya(dr, dr.cam.scr((x, y, 0)), r.uniform(4, 9) * 1.6, q, e * .3)
            dr.foe(dondur(V.pose(t), (PX, 9), math.radians(aci(t))))
            dr.hero(K.pose(t), C.at(t))
            out.append(make(dr.items))
            continue
        if t < ARA:                                            # ---- genis: tabla devrilir, dagilir
            a = t - FLIP
            b = t - KIR_
            u = smooth(FLIP, FLIP + 9, t)
            dr = Draw(Cam((40 + 230 * u, -110 - 160 * u), 1.0 - .46 * u, kick=shake(b, 20, 10) if b >= 0 else shake(a - 1, 10, 7)))
            cukur(dr, 7)
            th = math.radians(aci(t))
            if b < 0:
                levha(dr, t, 7 * (1 - .4 * u))
            else:                                              # parcalara ayrilir
                r = random.Random(9)
                for q in range(15):
                    d = (PX - EX) * (q + .5) / 15
                    p = (PX - d * math.cos(th), 9 - d * math.sin(th))
                    vx, vy = r.uniform(-20, 34), -r.uniform(18, 44)
                    kaya(dr, dr.cam.scr((p[0] + vx * b, p[1] + vy * b, 0)), r.uniform(34, 62) * dr.cam.f / 6000, 40 + q, r.uniform(-.1, .1) * b, w=3.4)
                for q in range(16):
                    d = r.uniform(0, PX - EX)
                    p = dr.cam.scr((PX - d * math.cos(th) + r.uniform(-60, 60) * b, 9 - d * math.sin(th) - r.uniform(20, 70) * b, 0))
                    kaya(dr, p, r.uniform(4, 10), 80 + q, .2 * b)
            if a < 6:
                dr.foe(dondur(V.pose(t), (PX, 9), th))
            else:                                              # firlar
                e = a - 6
                th0 = math.radians(aci(FLIP + 6))
                h0 = dondur(V.pose(FLIP), (PX, 9), th0)["hip"]
                F = Fig(DUM, x=h0[0] + 5 * e, h=-h0[1] + 46 * e - .4 * e * e, yaw=180, air=1, pitch=30 + 26 * e, lean=-10, chest=-14, neck=-16, tw=0, rh=(40, 50, 0), lh=(-40, 40, 0), ra=(34, -84, 0), la=(-20, -92, 0))
                dr.foe(F.pose(0))
            for q in range(9):                                 # tablanin arkasindan kalkan cizgiler
                if 3 < a < 14:
                    r = random.Random(30 + q)
                    x = EX + 60 + 62 * q
                    y = 0 - r.uniform(0, 40) - 20 * (a - 3)
                    dr.needle(dr.cam.scr((x, y, 0)), dr.cam.scr((x - 10, y - r.uniform(120, 240), 0)), 5 * (1 - (a - 3) / 11), BLACK, 5, .8, .6)
            dr.hero(K.pose(t), C.at(t))
            for q, s in enumerate(("SERIOUS", "TABLE FLIP")):
                if a > 7 + 3 * q:
                    text(dr, s, 40, 42 + 50 * q, 38, BLACK, w=7.5, reveal=min(1, (a - 7 - 3 * q) / 3))
            out.append(make(dr.items))
            continue
        if t < UZAY:                                           # ---- rakip taslarin arasinda yukari savrulur
            a = t - ARA
            dr = Draw(Cam((0, -300, 0), 1.15, 24 + 1.2 * a, -26, 460, 5))
            r = random.Random(17)
            L = []
            for q in range(34):
                x, z, sp = r.uniform(-520, 520), r.uniform(-330, 620), r.uniform(20, 46)
                y = -300 + ((r.uniform(-700, 700) - sp * a + 700) % 1400 - 700)
                L.append(((x, y, z), r.uniform(16, 74), q, r.uniform(-3, 3) + r.uniform(-.09, .09) * a))
            F = Fig(DUM, x=0, h=300 + 6 * math.sin(.3 * a), z=0, yaw=150, air=1, pitch=-60 - 11 * a, lean=-14, chest=-16, neck=-20, tw=0, rh=(46, 40, 30), lh=(-20, 58, -34), ra=(30, -80, 20), la=(-26, -84, -18))
            zz = dr.cam.view((0, -300, 0))[2]
            L.sort(key=lambda q: -dr.cam.view(q[0])[2])
            done = False
            for p, z, q, rot in L:
                vz = dr.cam.view(p)[2]
                if vz < zz and not done:
                    dr.foe3(F.pose(0, 1))
                    done = True
                if vz < zz and abs(dr.cam.scr(p)[0] - W / 2) < 190:
                    continue                                   # rakibin onunu kapatma
                kaya3(dr, p, z, 200 + q, rot)
            if not done:
                dr.foe3(F.pose(0, 1))
            for q in range(14):
                r = random.Random(int(t) * 20 + q)
                x, y = r.uniform(0, W), r.uniform(-60, H)
                dr.needle((x, y), (x + 4, y + r.uniform(90, 220)), r.uniform(2, 5), BLACK, 5, .8, .3)
            out.append(make(dr.items))
            continue
        if t < SON:                                            # ---- uzaydan: gezegenin yarisi dagilir
            a = t - UZAY
            dr = Draw(Cam((0, 0)))
            r = random.Random(3)
            for q in range(46):
                x, y = r.uniform(0, W), r.uniform(0, H)
                dr.flat((x, y), (x + .1, y), r.choice((1.6, 2.2, 3)), WHITE)
            q = shake(a - 4, 10, 9)
            c, R_ = (W * .56 + q[0], H * .5 + q[1]), 128
            dr.flat(c, (c[0] + .1, c[1]), 2 * R_, WHITE)
            for x, y, z in ((.35, -.4, 26), (.62, .1, 17), (.2, .3, 34), (.42, .62, 15), (-.1, -.62, 14), (.05, -.12, 13)):      # kraterler
                p = (c[0] + x * R_, c[1] + y * R_)
                for m in range(9):
                    an, bn = math.tau * m / 9, math.tau * (m + .8) / 9
                    dr.flat((p[0] + z * math.cos(an), p[1] + z * .8 * math.sin(an)), (p[0] + z * math.cos(bn), p[1] + z * .8 * math.sin(bn)), 3, (0x9A, 0x9A, 0xA2))
            g = 1 - math.exp(-max(0, a - 2) / 7)
            if a >= 2:                                         # sol yarisi kopar: siyah kirik kenar
                for m in range(15):
                    an = math.pi * (.5 + (m + .5) / 15)
                    d0 = R_ * (1.06 - (.16 + .62 * r.random()) * g * (1 - abs((m - 7) / 8) ** 2 * .6))
                    dr.flat((c[0] + d0 * math.cos(an), c[1] + d0 * math.sin(an)), (c[0] + 1.3 * R_ * math.cos(an), c[1] + 1.3 * R_ * math.sin(an)), 34, BLACK)
                for m in range(44):
                    an = math.pi + r.gauss(0, .52)
                    d = R_ * r.uniform(.5, .95) + (40 + 430 * r.random() ** .8) * g + 1.6 * a
                    kaya(dr, (c[0] + d * math.cos(an), c[1] + d * math.sin(an)), r.uniform(5, 25) * (1.1 - .3 * g), 300 + m, r.uniform(0, 6) + .05 * a, WHITE, BLACK, 2.4)
                for m in range(16):
                    an = math.pi + r.uniform(-1.0, 1.0)
                    d = R_ * .9 + 520 * g * r.uniform(.3, 1)
                    dr.needle((c[0] + d * math.cos(an), c[1] + d * math.sin(an)), (c[0] + (d + 90) * math.cos(an), c[1] + (d + 90) * math.sin(an)), 5 * (1 - g) + 1, WHITE, 5, .8, .4)
            out.append(make(dr.items, K_))
            continue
        a = t - SON                                            # ---- ucurumun kenarinda ellerini silkeler; rakip onunden duser
        dr = Draw(Cam((30, -120), 1.15, kick=shake(a - 25, 7, 6)))
        cukur(dr)
        for q in range(9):                                     # yagan taslar
            r = random.Random(60 + q)
            y = -420 + 30 * (a - r.uniform(0, 14)) + .5 * a * a
            if y < 420:
                kaya(dr, dr.cam.scr((60 + 44 * q, y, 0)), r.uniform(8, 24), 500 + q, .1 * a)
        e = a - 11
        if 0 <= e < 16:
            F = Fig(DUM, x=150, h=400 - 44 * e, yaw=180, air=1, pitch=150, lean=8, chest=8, neck=10, tw=0, rh=(40, 46, 0), lh=(30, 60, 0), ra=(20, -90, 0), la=(44, -76, 0))
            dr.foe(F.pose(0))
        dr.hero(K.pose(t), C.at(t))
        out.append(make(dr.items))
    return out
