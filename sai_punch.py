"""Saitama 10: SERIOUS PUNCH (animedeki Boros sahnesi). Gokten dev isin iner; tek yumruk isini ortadan yirtar, ucunda gokyuzu acilir; bulutlar ikiye ayrilir."""
from sade import *  # noqa: F401,F403

GOK, AT, GEL, KOL, P, BEYAZ, TUN, UZAY, SON, YURU, END = 20, 50, 54, 88, 116, 134, 152, 190, 216, 272, 318
KX, VX = -150, 230
MAV = (0x9C, 0xD4, 0xFF)                                       # isinin kenari


def scene():
    K, V = dur(BLACK, KX), gard(VX)
    k, v = K.k, V.k
    # ---- rakip goge sicrar
    V.hold(3, "x", "h", "lean", "chest", "neck", "rh", "lh")
    v(10, h=62, lean=26, chest=12, neck=-22, rh=(-30, -56, 0), lh=(-20, -60, 0))
    v(12, h=60, lean=27, chest=12, neck=-24, rh=(-34, -56, 0), lh=(-24, -60, 0))
    V.hold(12, "rf", "lf", "x", "air")
    v(12.5, air=1)
    v(14, h=190, lean=2, chest=-2, neck=-8, rh=(6, 72, 0), lh=(12, 70, 0), ra=(-10, -98, 0), la=(2, -99, 0))
    v(20, "l", h=1300)
    # ---- Saitama yukari bakar, sonra agir agir kurulur
    K.hold(9, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf", "tw")
    k(16, chest=0, neck=-26, lean=0)
    K.hold(66, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf", "tw")
    K.step("lf", 66, 74, KX + 56, lift=9)
    K.step("rf", 72, 79, KX - 36, lift=6)
    k(82, x=KX + 6, h=82, lean=-3, chest=-6, neck=2, tw=-34, rh=(-12, -28, 20), lh=(48, 4, -10))
    k(P - 5, x=KX + 3, h=78, lean=-7, chest=-10, neck=7, tw=-42, rh=(-16, -26, 24), lh=(52, 10, -12))
    k(P, x=KX + 44, h=80, lean=18, chest=8, neck=-14, tw=36, lh=(-12, -52, -10))
    k(P, "hit", rh=(75, 20, 0))
    K.hold(P - 5, "lf", "rf")
    K.step("lf", P - 5, P - 1, KX + 98, lift=8)
    K.step("rf", P - 3, P, KX - 2, lift=4)
    # ---- sonra: kolunu indirir, donup gider
    k(SON + 24, x=KX + 44, h=80, lean=18, chest=8, neck=-14, tw=36, rh=(75, 20, 0), lh=(-12, -52, -10))
    K.hold(SON + 24, "rf", "lf")
    K.step("rf", SON + 26, SON + 35, KX + 74, lift=6)
    K.step("lf", SON + 34, SON + 41, KX + 90, lift=5)
    k(SON + 36, x=KX + 82, h=97, lean=2, chest=6, neck=3, tw=0, rh=(9, -71, 0), lh=(3, -73, 0))
    K.hold(YURU - 6, "x", "h", "yaw", "rf", "lf", "rh", "lh", "lean", "chest", "neck")
    k(YURU, yaw=180)
    walk(K, YURU, KX + 112, 7, 58, 9, "rf", -1)
    return K, V


def isin(dr, A, B, w, i, uc=True):
    """Dev isin (ekran): A kaynak, B ucu. Mavi kenar, beyaz ic, kenarda kosan dalga."""
    L = math.dist(A, B)
    d = ((B[0] - A[0]) / L, (B[1] - A[1]) / L)
    n = (-d[1], d[0])
    P_ = lambda s, o: (A[0] + d[0] * s + n[0] * o, A[1] + d[1] * s + n[1] * o)
    for ww, c in ((1.22, MAV), (1.0, WHITE)):
        dr.flat(P_(0, 0), P_(L - w * .5 * ww, 0), w * ww, c)
        for q in range(16):                                    # kenar dalgalari
            s = (L * q / 16 + 46 * i) % L
            r = random.Random(q)
            for sg in (1, -1):
                o = sg * w * (.5 * ww - .06 + .05 * r.random())
                dr.flat(P_(max(0, s - w * .5), o), P_(min(L - w * .4, s + w * .3), o * .97), w * .16, c)
    for q in range(9):                                         # icte akan cizgiler
        r = random.Random(40 + q)
        s = (L * r.random() + 74 * i) % L
        o = w * r.uniform(-.38, .38)
        dr.needle(P_(s, o), P_(min(L - w * .4, s + r.uniform(.6, 1.6) * w), o), w * .05, MAV, 5, .8, .6)


def kenar(dr, X):
    """Isigin on yuzu: sagini beyaz doldurur, kenarini mavi tek cizgiyle ceker. X: yukaridan asagi (x, y)."""
    h = X[1][1] - X[0][1]
    for m in range(len(X) - 1):
        for f in (.25, .75):
            x, y = X[m][0] + (X[m + 1][0] - X[m][0]) * f, X[m][1] + h * f
            if x < W:
                dr.flat((max(x + 12, -20), y), (W + 30, y), h * .72, WHITE)
    vis = [(p, q) for p, q in zip(X, X[1:]) if max(p[0], q[0]) > -60]
    for o, w, c in ((0, 24, MAV), (15, 19, WHITE)):
        for p, q in vis:
            L = math.dist(p, q)
            n = ((q[1] - p[1]) / L * o, (p[0] - q[0]) / L * o)
            dr.flat((p[0] + n[0], p[1] + n[1]), (q[0] + n[0], q[1] + n[1]), w, c)


def frames():
    K, V = scene()

    def wind(t):
        if GEL <= t < P:
            return (-9 - 12 * smooth(GEL, KOL, t), -5 + 3 * math.sin(.8 * t), 0)
        if P <= t < TUN:
            return (-34, -3 + 4 * math.sin(1.1 * t), 0)
        if TUN <= t < UZAY:
            return (-15, -4 + 3 * math.sin(.7 * t), 3 * math.sin(.5 * t))
        if SON <= t < SON + 20:
            return (-8 * (1 - (t - SON) / 20), -1, 0)
        return (0, 0, 0)
    C = Cape(K, END, wind)
    tl = Timeline(END)
    T = tl.build()
    out = []
    for i, t in enumerate(T):
        if t < GOK:                                            # ---- 2B: rakip goge sicrar
            dr = Draw(Cam((30, -128), 1.1, kick=shake(t - 13, 8, 6)))
            dr.seg((-2600, 9, 0), (2600, 9, 0), 4, BLACK)
            ad(dr, "SERIOUS PUNCH", i, 30)
            if 0 <= t - 13 < 5:
                dr.scuff(VX + 6, 5, 6, 1, size=1.8)
                dr.scuff(VX - 6, 6, 6, -1, size=1.8)
                for m in range(4):
                    dr.needle(dr.cam.scr((VX - 24 + 14 * m, -40 - 30 * (t - 13), 0)), dr.cam.scr((VX - 22 + 13 * m, -250 - 50 * (t - 13), 0)), 7 * (1 - (t - 13) / 5), BLACK, 5, 1, .6)
            dr.foe(V.pose(t))
            dr.hero(K.pose(t), C.at(t))
            out.append(make(dr.items))
            continue
        if t < GEL:                                            # ---- alttan: tepesinde isik toplar, firlatir
            a = t - GOK
            u = smooth(0, AT - GOK - 4, a)
            f = smooth(AT - 5, AT - 1, t)
            h = 600 + 5 * math.sin(.2 * a)
            F = Fig(DUM, x=0, h=h, z=0, yaw=212, air=1, pitch=8 - 20 * u + 44 * f, lean=-4 - 6 * u + 20 * f, chest=-6 - 8 * u + 16 * f, neck=10 + 6 * u - 20 * f, tw=0,
                    rh=(20 - 14 * u + 60 * f, 10 + 58 * u - 62 * f, 34 - 22 * u), lh=(20 - 14 * u + 60 * f, 10 + 58 * u - 62 * f, -34 + 22 * u), ra=(10, -88, 8), la=(34, -70, -8))
            R = F.pose(0, 1)
            dr = Draw(Cam((0, -h - 34, 0), 1.25 + .2 * u, -22, -24, 420, -4))
            m = lerp(R["hr"], R["hl"], .5)
            c = dr.cam.scr(add(m, norm(sub(m, R["chest"])), 26 + 20 * u))
            if t < AT:
                r = random.Random(2)
                for q in range(26):                            # iceri akan cizgiler
                    an, of, sp = r.uniform(0, math.tau), r.random(), r.uniform(.06, .1)
                    e = (of + sp * a) % 1
                    if a < 4:
                        continue
                    d = 520 * (1 - e) ** 1.3 + 40
                    dr.needle((c[0] + d * math.cos(an), c[1] + d * math.sin(an)), (c[0] + (d + 40 + 110 * (1 - e)) * math.cos(an), c[1] + (d + 40 + 110 * (1 - e)) * math.sin(an)), 2 + 4 * e, MAV if q % 3 else WHITE, 5, .8, .3)
                z = 10 + 74 * u ** 1.6 * (1 + .05 * math.sin(2.2 * a)) - 20 * f
                dr.foe3(R, 2.2)
                dr.flat(c, (c[0] + .1, c[1]), z * 1.35, MAV)
                dr.flat(c, (c[0] + .1, c[1]), z, WHITE)
            else:                                              # isin kameraya dogru buyur
                e = t - AT
                dr.foe3(R, 2.2)
                z = (150, 420, 900, 1300)[min(3, int(e))]
                dr.flat(c, (c[0] + .1, c[1]), z * 1.2, MAV)
                dr.flat(c, (c[0] + .1, c[1]), z, WHITE)
            out.append(make(dr.items, K_))
            continue
        if t < KOL:                                            # ---- genis: ufacik Saitama, tepeden gelen isin
            a = t - GEL
            u = smooth(0, KOL - GEL, a)
            s = .42 + .5 * u
            dr = Draw(Cam((KX + 250 - 170 * u, -250 + 100 * u, 0), s, 12, 5, 2600, 0))
            dr.seg((-4000, 9, 0), (4000, 9, 0), 7, WHITE)
            g = (a / (KOL - GEL)) ** .55
            B = (W * (1.02 - .42 * g), H * (-.08 + .52 * g))   # uc: sag ustten Saitama'ya
            isin(dr, (B[0] + 1500 * .84, B[1] - 1500 * .54), B, 50 + 120 * g + 60 * u, a)
            r = random.Random(6)
            for q in range(18):                                # yerden kalkan kucuk taslar
                x, sp, z = KX + r.uniform(-700, 900), r.uniform(1, 4.5), r.uniform(8, 24)
                y = 9 - sp * max(0, a - r.uniform(0, 14))
                if abs(x - KX - 10) > 80:
                    kaya3(dr, (x, y, r.uniform(-60, 60)), z, 60 + q, q + .05 * a, TASK, WHITE)
            dr.hero3(K.pose(t, 1), C.at(t), 2.6)
            out.append(make(dr.items, K_))
            continue
        if t < P:                                              # ---- yakin: omuzdan cekilmis yumruga kayar
            a = t - KOL
            u = smooth(2, P - KOL - 6, a)
            R = K.pose(t, 1)
            T_ = lerp(add(R["head"], (30, 26, 0)), add(R["hr"], (16, -8, 0)), u)
            cam = Cam(T_, 2.1 + .5 * u, 14, -3, 330, 4 - 4 * u)
            dr = Draw(cam)
            g = 60 + 250 * (a / (P - KOL)) ** 1.6              # sagdan yaklasan isik
            X = []
            for q in range(18):
                y = -20 + (H + 40) * q / 17
                X.append((W - g * (.6 + .5 * math.sin(math.pi * q / 17)) - 15 * math.sin(a * 1.3 + q * 1.0) - 9 * math.sin(q * 2.3 - a * .9), y))
            kenar(dr, X)
            for q in range(16):                                # soldan akan hava
                r = random.Random(100 + q)
                e = (r.random() + a * r.uniform(.09, .15)) % 1
                y = r.uniform(0, H)
                x = W * (1.1 - 1.5 * e)
                dr.needle((x, y), (x + r.uniform(90, 260), y - 10), r.uniform(1.5, 4), WHITE, 5, .8, .3)
            dr.hero3(R, C.at(t), 2.6)
            out.append(make(dr.items, K_))
            continue
        if t < BEYAZ:                                          # ---- vurus: isin yumrugun iki yanindan yarilir
            a = t - P
            R = uzat(K.pose(t, 1), "r", (1, -.2, 0))
            u = smooth(2, BEYAZ - P, a)
            cam = Cam((KX + 92, -140, 0), 1.75 + .25 * u, 16, -4, 420, 0, kick=shake(a - 3, 18, 14))
            p = cam.scr(add(R["hr"], (10, -2, 0)))
            if a < 3:                                          # 3 kare siyah-beyaz
                ink, inv = ((BLACK, WHITE), (WHITE, BLACK))[int(a) % 2]
                dr = Draw(cam, (ink, inv))
                dr.rays(p, 46, 900, 50, ink, 3 + int(a), 26)
                dr.hero3(R, C.at(P), 2.6)
                out.append(make(dr.items, K_ if inv == BLACK else W_))
                continue
            dr = Draw(cam)
            k = 5.2 + 5.5 * u                                  # oyugun acikligi
            X = []
            for q in range(29):
                y = -20 + (H + 40) * q / 28
                d = y - p[1]
                X.append((p[0] + 30 - (abs(d) / k) ** 2 * (1.0 if d < 0 else 1.12) + 13 * math.sin(2.6 * a + .055 * abs(d)) * min(1, abs(d) / 60), y))
            kenar(dr, X)
            for q in range(26):                                # yumrugun cevresinden akan cizgiler
                r = random.Random(q)
                sg = 1 if q % 2 else -1
                of = (r.random() + a * .085) % 1
                m = r.uniform(12, 210)
                X = []
                for j in range(5):
                    s = of * 1.5 - .3 + j * .07
                    d = sg * (m * .35 + 300 * max(0, s) ** 1.15)
                    X.append((p[0] + 26 + m - (abs(d) / k) ** 2 - 260 * min(0, s), p[1] + d))
                for j in range(4):
                    dr.flat(X[j], X[j + 1], (2, 5, 5, 2.5)[j], MAV if q % 3 else BLACK)
            dr.vurus(add(R["hr"], (8, 0, 0)), a - 3, 110, 5)
            dr.hero3(R, C.at(t), 2.6)
            out.append(make(dr.items, K_))
            continue
        if t < TUN:                                            # ---- bembeyaz + yazi
            a = t - BEYAZ
            dr = Draw(Cam((0, 0)))
            if a >= 3:
                z = 74 + 26 * math.exp(-(a - 3) / 1.3) + .25 * a
                text(dr, "SERIOUS", W / 2 - text_w("SERIOUS", z) / 2 + 8, 128 - (z - 74) * .5, z, BLACK, w=15)
            if a >= 6:
                z = 74 + 26 * math.exp(-(a - 6) / 1.3) + .25 * a
                text(dr, "PUNCH", W / 2 - text_w("PUNCH", z) / 2 + 8, 252 - (z - 74) * .3, z, BLACK, w=15)
            out.append(make(dr.items, W_))
            continue
        if t < UZAY:                                           # ---- arkadan: isigin icinde acilan gokyuzu
            a = t - TUN
            u = 1 - math.exp(-a / 9)
            dr = Draw(Cam((KX + 40, -168 - 14 * u, 0), 1.34 - .24 * u, -90, -9, 330, 0, kick=shake(a, 10, 10)))
            c = (W / 2 + 4, H * .40)
            rad = 58 + 160 * u + 1.1 * a
            r = random.Random(8)
            for q in range(46):                                # disari yirtilan isik
                an = math.tau * (q + r.uniform(-.4, .4)) / 46
                of = (r.random() + a * r.uniform(.05, .09)) % 1
                d0 = rad * 1.04 + 40 + 520 * of
                dr.needle((c[0] + d0 * math.cos(an), c[1] + d0 * math.sin(an)), (c[0] + (d0 + 90 + 190 * of) * math.cos(an), c[1] + (d0 + 90 + 190 * of) * math.sin(an)), 4 + 12 * of, MAV if q % 4 else BLACK, 6, .8, .7)
            dr.flat(c, (c[0] + .1, c[1]), 2 * rad + 24, MAV)
            for q in range(34):                                # disari savrulan sivri parcalar
                an = r.uniform(0, math.tau)
                f, b = rad * (1.06 + .55 * r.random() ** 2.2), an + r.uniform(-.1, .1)
                dr.needle((c[0] + rad * .93 * math.cos(an), c[1] + rad * .93 * math.sin(an)), (c[0] + f * math.cos(b), c[1] + f * math.sin(b)), rad * r.uniform(.05, .17), MAV, 5, 1, .15)
            dr.flat(c, (c[0] + .1, c[1]), 2 * rad, BLACK)
            for q in range(26):                                # kenardaki beyaz disler
                an = r.uniform(0, math.tau) + .01 * a
                f = rad * r.uniform(.74, .95)
                dr.needle((c[0] + f * math.cos(an), c[1] + f * math.sin(an)), (c[0] + rad * 1.06 * math.cos(an), c[1] + rad * 1.06 * math.sin(an)), rad * .06, WHITE, 4, 1, .9)
            for q in range(12):                                # yildizlar
                an, d = r.uniform(0, math.tau), rad * .78 * math.sqrt(r.random())
                dr.flat((c[0] + d * math.cos(an), c[1] + d * math.sin(an)), (c[0] + d * math.cos(an) + .1, c[1] + d * math.sin(an)), r.choice((2, 2.6, 3.4)), WHITE)
            z = .46 * math.exp(-a / 24)                        # uzaklasan rakip
            f = Fig(DUM, x=0, h=0, yaw=180, air=1, pitch=-30 - 9 * a, lean=-12, chest=-16, neck=-18, tw=0, rh=(44, 40, 0), lh=(-30, 52, 0), ra=(36, -78, 0), la=(-24, -86, 0))
            q = Draw(Cam((0, 0), z, kick=(c[0] - W / 2, c[1] - H / 2)))
            q.foe(f.pose(0))
            dr.items += q.items
            dr.hero3(uzat(K.pose(P + 6, 1), "r", (1, -.2, 0)), C.at(t), 2.4)
            out.append(make(dr.items, W_))
            continue
        if t < SON:                                            # ---- uzaydan: gezegenden cikan yarik
            a = t - UZAY
            dr = Draw(Cam((0, 0)))
            r = random.Random(3)
            for q in range(46):
                x, y = r.uniform(0, W), r.uniform(0, H)
                dr.flat((x, y), (x + .1, y), r.choice((1.6, 2.2, 3)), WHITE)
            k = shake(a - 1, 10, 9)
            c, R_ = (W * .40 + k[0], H * 1.02 + k[1]), 268
            an = -math.pi / 2 + .62
            d = (math.cos(an), math.sin(an))
            n = (-d[1], d[0])
            S0 = (c[0] + R_ * d[0], c[1] + R_ * d[1])
            g = 1 - math.exp(-max(0, a) / 3.2)
            P_ = lambda s, o: (S0[0] + d[0] * s + n[0] * o, S0[1] + d[1] * s + n[1] * o)
            dr.flat(c, (c[0] + .1, c[1]), 2 * R_ + 14, MAV)
            dr.flat(c, (c[0] + .1, c[1]), 2 * R_, WHITE)
            for q in range(15):                                # yuzeyde bulut seritleri; ortadan ikiye ayrilir
                L0 = r.uniform(-1.15, .75)
                e, w0 = r.uniform(.3, .93), r.uniform(.12, .3)
                m = L0 + w0 / 2
                sg = 1 if m > 0 else -1
                L0 += sg * .16 * g / (abs(m) + .35)
                for j in range(6):
                    b0, b1 = an + L0 + w0 * j / 6, an + L0 + w0 * (j + 1) / 6
                    dr.flat((c[0] + R_ * e * math.cos(b0), c[1] + R_ * e * math.sin(b0)), (c[0] + R_ * e * math.cos(b1), c[1] + R_ * e * math.sin(b1)), (4, 7, 8, 8, 6, 3)[j], (0xB4, 0xB4, 0xBC))
            T1 = 760 * g                                       # uzaya cikan koni
            for ww, col in ((1.25, MAV), (1.0, WHITE)):
                for q in range(17):
                    f = (q - 8) / 8
                    L = T1 * (1.02 - .22 * abs(f) + .1 * math.sin(q * 1.9)) * (1 if ww > 1 else .96)
                    dr.flat(P_(-30, f * 15 * ww), P_(L, f * ww * (30 + .17 * L)), 13 + 11 * g, col)
            for q in range(13):
                f, of = r.uniform(-.85, .85), (r.random() + .11 * a) % 1
                s0 = T1 * of * .9
                dr.needle(P_(s0, f * (24 + .17 * s0)), P_(s0 + 120, f * (24 + .17 * (s0 + 120))), 5, MAV, 5, .8, .6)
            for m in range(2):                                 # yuzeyde acilan halka
                e = a - 3 * m
                if 0 <= e < 11:
                    rr = 30 + 15 * e
                    X = [P_(-.0015 * (rr * math.cos(b)) ** 2 - rr * .26 * math.sin(b), rr * math.cos(b)) for b in [math.tau * j / 26 for j in range(27)]]
                    for p, q in zip(X, X[1:]):
                        dr.flat(p, q, 6 * (1 - e / 11) + 1, BLACK if m else MAV)
            out.append(make(dr.items, K_))
            continue
        a = t - SON                                            # ---- 2B: ikiye ayrilmis bulutlar, kolunu indirir, gider
        u = smooth(SON, SON + 26, t)
        dr = Draw(Cam((40, -196 + 26 * u), .92 + .06 * u))
        g = 1 - math.exp(-a / 12)
        for q, (x, y, s, sd) in enumerate(((90, 84, 104, 4), (236, 54, 74, 7), (300, 118, 56, 9), (560, 62, 78, 5), (690, 104, 108, 8), (800, 50, 70, 3))):
            sg = -1 if q < 3 else 1
            bulut(dr, x + sg * 26 * g, y + 26, s, sd)
        dr.seg((-2600, 9, 0), (2600, 9, 0), 4, BLACK)
        yarma(dr, 60, 1, 9, 62, 99, 5, 46, 3)                  # yumrugun actigi iz
        D = SON + 18
        if t >= D - 9:                                         # rakip uzaga duser
            F = VSON
            dr.foe(F.pose(t))
        dr.vurus((250, 4, 0), t - D, 70, 5, -math.pi / 2)
        dr.hero(K.pose(t), C.at(t))
        out.append(make(dr.items))
    return out


def _dusen():
    D = SON + 18
    F = Fig(DUM, x=250, h=760, yaw=180, air=1, pitch=-50, lean=14, chest=14, neck=20, tw=0, rh=(40, 56, 0), lh=(50, 40, 0), ra=(40, -80, 0), la=(54, -66, 0))
    F.k(D - 9, h=760, pitch=-50)
    dus(F, D, 250, 30, h=56)
    F.k(D, "l", h=56)
    F.k(D + 3, h=70)
    F.k(D + 7, h=54)
    return F


VSON = _dusen()
