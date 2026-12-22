"""Saitama 9: OMNI-DIRECTIONAL PUNCH. Doner, yere basar, her sey havalanir; kayadan kayaya ziplar; rakibi dort bir yandan yumruklar sarar."""
from sade import *  # noqa: F401,F403

P, COK, SIC, HAVA, YAL, YUMR, VUR, YER, END = 15, 28, 37, 44, 104, 122, 172, 176, 238
VX = 190
BOY = 7                                                        # dusus animasyonu


def scene():
    K, V = dur(BLACK, -70), gard(VX)
    k, v = K.k, V.k
    K.hold(3, "x", "h", "lean", "chest", "neck", "rh", "lh", "yaw", "rf", "lf")
    k(5, yaw=-40, h=86, lean=8, chest=8, rh=(16, -44, 22), lh=(18, -46, -22))
    K.step("rf", 5, P, -52, lift=62)
    k(9, yaw=130, h=99, lean=-2, chest=0, neck=4, rh=(6, -30, 46), lh=(6, -30, -46))
    k(P - 2, yaw=338, h=101, lean=-3, chest=-2, neck=4, rh=(8, -20, 54), lh=(8, -20, -54))
    k(P, yaw=360, h=80, lean=14, chest=10, neck=-12, rh=(4, -56, 34), lh=(6, -58, -34))
    k(P + 3, h=76, lean=15, chest=11, neck=-13)
    k(COK, h=86, lean=4, chest=0, neck=-28, rh=(-6, -66, 14), lh=(4, -66, -14))
    k(COK + 6, h=58, lean=24, chest=14, neck=-34, rh=(-40, -52, 8), lh=(-34, -56, -8))
    k(SIC, h=56, lean=24, chest=14, neck=-36, rh=(-44, -50, 8), lh=(-38, -54, -8))
    K.hold(SIC, "rf", "lf", "x")
    k(SIC, air=0)
    k(SIC + .5, air=1)
    k(SIC + 1.5, h=170, lean=2, chest=-4, neck=-8, rh=(6, -70, 0), lh=(2, -72, 0), ra=(-8, -98, 0), la=(-2, -99, 0))
    k(HAVA, "l", h=1500)
    # ---- rakip havalanir
    V.hold(P, "x", "h", "rf", "lf", "rh", "lh", "lean", "chest", "neck", "pitch", "air")
    v(P + .5, air=1)
    v(P + 2, h=128, lean=10, chest=10, neck=10, rh=(20, -70, 0), lh=(40, -58, 0), ra=(16, -84, 0), la=(40, -64, 0))
    v(P + 5, h=250, pitch=-24, rh=(50, 30, 0), lh=(52, -18, 0))
    v(P + 10, "l", h=620, pitch=-90)
    return K, V


def kayalar3():
    """Havada asili kayalar: (konum, yaricap)."""
    r = random.Random(12)
    L = []
    cam = Cam((0, -560, 0), .6, -12, 38, 900)
    while len(L) < 15:                                         # ekranda esit dagilsin, rakibin onu bos kalsin
        an, d = r.uniform(0, math.tau), r.uniform(180, 560)
        p = (d * math.cos(an), -600 + r.uniform(-170, 170), d * math.sin(an))
        x, y = cam.scr(p)
        o = [cam.scr(q[0]) for q in L]
        if 60 < x < W - 60 and 95 < y < H - 40 and math.hypot(x - W / 2, (y - H / 2 + 10) * 1.2) > 118 and all(math.dist((x, y), q) > 105 - len(L) for q in o):
            L.append((p, r.uniform(36, 58), len(L)))
    return L


def yol():
    """Atilis plani: (kalkis ani, kaya). Once okunur ziplama, sonra hizlanir."""
    r = random.Random(5)
    cam = Cam((0, -560, 0), .6, -12, 38, 900)
    orta = [q for p, _, q in KAYA if abs(cam.scr(p)[0] - W / 2) < 130]      # rakibin onu: orada durmaz
    t, L, son = HAVA, [], -1
    for d in [9, 8, 7, 5, 4, 4, 3, 3, 3] + [2] * 5 + [1] * 14:
        q = r.choice([x for x in range(15) if x != son and (son < 0 or math.dist(KAYA[x][0], KAYA[son][0]) > 330) and (x not in orta or len(L) > 14)])
        L.append((t, q))
        son = q
        t += d
    return L


KAYA = kayalar3()
YOL = yol()


def foe_hava(t, h=600, w=1):
    """Havada savrulan rakip: donusu gitgide yavaslar, sonunda durup etrafina bakar."""
    a = t - HAVA
    s = math.sin(.42 * a) * math.exp(-max(0, t - YAL) / 6)
    u = smooth(YAL, YAL + 8, t)
    b = 26 * (smooth(YAL + 4, YAL + 8, t) - 2 * smooth(YAL + 11, YAL + 15, t))
    return Fig(DUM, x=0, h=h, z=0, yaw=200 - 1.3 * min(a, 60) + b * .7, air=1, pitch=(-70 - 9 * a) * (1 - u) + (-720 + 12) * u if a < 80 else -708, lean=-6 + 14 * u, chest=-8 + 14 * u, neck=-8 + 10 * u, tw=b,
               rh=(34 - 6 * u, 24 + 24 * s - 40 * u, 44 - 8 * u), lh=(26 - 4 * u, 34 - 20 * s - 40 * u, -46 + 8 * u), ra=(22 + 12 * s, -86, 12), la=(34 - 14 * s, -78, -12)).pose(0, w)


def yumruklar():
    """Kubbe: (ekran acisi, uzaklik, boy, egim, ayna, giris ani). Once uzaktakiler."""
    r = random.Random(21)
    L = []
    for n, d, s, w0 in ((9, 178, 47, 0), (11, 288, 74, 14), (11, 420, 112, 25)):
        for q in range(n):
            a = math.tau * (q + r.uniform(-.16, .16) + (.5 if d == 288 else 0)) / n
            L.append([a, d * r.uniform(.94, 1.08), s * r.uniform(.9, 1.12), r.uniform(-.32, .32), r.choice((-1, 1)), w0])
    o = 0
    for g in (0, 14, 25):                                      # tek tek, sonra saganak
        I = [q for q in L if q[5] == g]
        r.shuffle(I)
        for m, q in enumerate(I):
            q[5] = [0, 7, 11, 13, 14, 15, 16, 17, 18][m] if g == 0 else g + 3 + m * .8
    return L


KUBBE = yumruklar()


def frames():
    K, V = scene()
    C = Cape(K, SIC + 2, lambda t: (0, 0, 0))
    # ---- inis
    K2 = dur(BLACK, -150, h=560, air=1, lean=4, chest=4, neck=4, rh=(-10, 40, 20), lh=(10, 46, -20), ra=(6, -86, 0), la=(26, -62, 0))
    j = K2.k
    j(YER, h=560)
    j(YER + 6, "l", h=100)
    j(YER + 6, air=1)
    j(YER + 6.5, air=0)
    j(YER + 9, h=58, lean=26, chest=14, neck=-20, rh=(-10, -56, 26), lh=(26, -50, -22))
    j(YER + 13, h=60, lean=24, chest=13, neck=-18)
    j(YER + 24, h=97, lean=2, chest=6, neck=3, rh=(9, -71, 0), lh=(3, -73, 0))
    C2 = Cape(Sonra(K2, YER), END, lambda t: (-12, -18, 0) if t < YER + 4 else (-46, -30, 0) if t < YER + 10 else (-26, -4, 0) if t < YER + 17 else (0, 0, 0))
    # ---- rakip gokten duser
    D = YER + 30
    V2 = Fig(DUM, x=150, h=900, yaw=180, air=1, pitch=-40, lean=14, chest=14, neck=20, tw=0, rh=(40, 56, 0), lh=(50, 40, 0), ra=(40, -80, 0), la=(54, -66, 0))
    V2.k(D - 13, h=900, pitch=-40)
    V2.k(D, "l", pitch=-86)
    dus(V2, D, 150, 46)
    V2.k(D, "l", h=12)
    tl = Timeline(END)
    tl.stop(P, 2)
    tl.stop(D, 1)
    T = tl.build()
    I = {n: tl.idx(n) for n in (P, SIC, VUR, D)}
    out = []
    for i, t in enumerate(T):
        if t < HAVA:                                           # ---- 2B: don, bas, zipla
            b, s = i - I[P] - 1, i - I[SIC] - 1
            q, q2 = shake(b, 24, 13), shake(s, 14, 8)
            dr = Draw(Cam((60, -128), 1.1, kick=(q[0] + q2[0], q[1] + q2[1])))
            dr.seg((-2600, 9, 0), (2600, 9, 0), 4, BLACK)
            ad(dr, "OMNI DIRECTIONAL PUNCH", i, 34)
            if t >= P:                                         # yerden kopan kayalar
                r = random.Random(3)
                a = t - P
                for m in range(17):
                    x, z, vy = -330 + 52 * m + r.uniform(-16, 16), r.uniform(13, 34), r.uniform(20, 40)
                    e = a - abs(x + 52) / 95
                    if e > 0 and abs(x + 60) > 60:
                        y = 9 + z * .6 - vy * e
                        if y > -520:
                            kaya(dr, dr.cam.scr((x, y, 0)), z * 1.1, 700 + m, r.uniform(0, 6) + r.uniform(-.12, .12) * e)
            dr.foe(V.pose(t))
            if t < SIC + 5:
                dr.hero(K.pose(t), C.at(min(t, SIC + 2)) if t <= SIC + 2 else None)
            dr.vurus((-52, 2, 0), i - I[P], 130, 4, -math.pi / 2)
            if t >= SIC:                                       # ziplama: yerde halka + yukari cizgi
                e = t - SIC
                for m in range(2):
                    if e - 1.4 * m >= 0:
                        dr.ring((-60, 6, 0), 40 + 60 * (e - 1.4 * m), 9 * max(.15, 1 - e / 8), BLACK, (1, 0, 0), (0, .16, 0), 0, math.tau, 26, m)
                ucan(dr, -60, e, 8, 8, 0, .8, (6, 15))
                for m in range(5):
                    dr.needle(dr.cam.scr((-60 + 13 * (m - 2), -30 - 20 * e, 0)), dr.cam.scr((-60 + 9 * (m - 2), -330 - 40 * e, 0)), 9 * (1 - e / 8), BLACK, 6, 1, .6)
            out.append(make(dr.items))
            continue
        if t < YUMR:                                           # ---- siyah gok: beyaz cizgilerle kayadan kayaya
            a = t - HAVA
            w = smooth(YAL - 2, YAL + 9, t)
            dr = Draw(Cam((0, -600 + 40 * (1 - w), 0), .6 + .64 * w, -24 + .42 * a, 38 - 30 * w, 900, 0))
            L = []
            for p, z, q in KAYA:
                vur = [t0 for t0, m in YOL if m == q and t0 <= t]
                e = t - vur[-1] if vur else 99
                g = 14 * math.exp(-e / 3) if e < 20 else 0      # basilinca geri teper
                d = norm(p[:1] + (p[1] + 600,) + p[2:])
                g += 900 * smooth(YAL, YAL + 14, t) ** 2        # sona dogru uzaklasir
                L.append((add(p, d, g), z, q, e))
            F = foe_hava(t)
            zz = dr.cam.view(F["hip"])[2]
            L.sort(key=lambda q: -dr.cam.view(q[0])[2])
            S = []
            for n in range(len(YOL) - 1):                      # izler
                t1, A = YOL[n + 1][0], YOL[n][1]
                e = t - (t1 - 1)
                if 0 <= e < 5:
                    pa, pb = add(KAYA[A][0], (0, -KAYA[A][1] * .8, 0)), add(KAYA[YOL[n + 1][1]][0], (0, -KAYA[YOL[n + 1][1]][1] * .8, 0))
                    S.append((pa, pb, (1, .8, .5, .28, .12)[int(e)]))
            done = False
            for p, z, q, e in L:
                if not done and dr.cam.view(p)[2] < zz:
                    dr.foe3(F, 2.2)
                    done = True
                kaya3(dr, p, z, 30 + q, q + .012 * a, TASK, WHITE)
                if 0 < e < 6:
                    for m in range(4):
                        r = random.Random(q * 9 + m)
                        kaya3(dr, add(p, (r.uniform(-1, 1), r.uniform(-1, .4), r.uniform(-1, 1)), z * (.8 + .35 * e)), r.uniform(5, 11), m, e, TASK, WHITE)
            if not done:
                dr.foe3(F, 2.2)
            for pa, pb, k in S:
                A, B = dr.cam.scr(pa), dr.cam.scr(pb)
                dr.needle(A, B, 26 * k + 1, WHITE, 8, 1, .75)
            cur = [(t0, q) for t0, q in YOL if t0 <= t]
            if cur and t < YOL[14][0]:                         # kayaya tutunan Saitama
                t0, q = cur[-1]
                n = len(cur)
                nx = KAYA[YOL[n][1]][0]
                p = KAYA[q][0]
                e = t - t0
                if e < YOL[n][0] - t0 - 1 or YOL[n][0] - t0 <= 2:
                    y = math.degrees(math.atan2(nx[2] - p[2], nx[0] - p[0]))
                    c = 1 - math.exp(-e / 1.2)
                    k = Fig(BLACK, x=p[0], z=p[2], h=-(p[1] - KAYA[q][1] * .8) + 74 - 30 * c, yaw=y, air=1, lean=20 + 18 * c, chest=16, neck=-22, tw=0, rh=(-20 - 24 * c, -50, 16), lh=(24, -44, -16), ra=(-22, -72 + 26 * c, 6), la=(24, -72 + 28 * c, -6))
                    dr.hero3(k.pose(0, 1), Cape(k, .5, lambda t: (0, 0, 0)).at(0), 2.2)
            out.append(make(dr.items, K_))
            continue
        if t < VUR:                                            # ---- kubbe: kirmizi yumruklar
            a = t - YUMR
            u = a / (VUR - YUMR)
            hz = smooth(VUR - 4, VUR, t)
            dr = Draw(Cam((0, -600, 0), 1.24 - .16 * smooth(0, 14, a), -24 + .42 * (t - HAVA), 8, 900, 0))
            c = (W / 2, H / 2)
            foe = False
            for n, (an, d, s, eg, ay, w0) in enumerate(KUBBE):
                if n == 9:
                    dr.foe3(foe_hava(t), 2.2)
                    foe = True
                e = a - w0
                if e < 0:
                    continue
                g = math.exp(-e / 1.3)
                k = 1 + 1.7 * g - (.16 * math.sin(min(math.pi, e / 1.6)) if e < 5 else 0) - .10 * u - .52 * hz ** 2
                z = s * (1 + .9 * g + .10 * u + .5 * hz ** 2)
                p = (c[0] + 1.28 * d * k * math.cos(an), c[1] + .82 * d * k * math.sin(an))
                if -z * 1.3 < p[0] < W + z * 1.3 and -z * 1.3 < p[1] < H + z * 1.3:
                    yumruk(dr, p, z, eg, BLACK, ay=ay)
            if not foe:
                dr.foe3(foe_hava(t), 2.2)
            out.append(make(dr.items, K_))
            continue
        if t < YER:                                            # ---- 4 kare siyah-beyaz, kamera sabit
            n = i - I[VUR]
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[n % 2]
            dr = Draw(Cam((0, -600, 0), 1.3, -24 + .42 * (VUR - HAVA), 8, 900), (ink, inv))
            yildiz(dr, (W / 2, H / 2), ink, 4 + n)
            F = foe_hava(VUR)
            for m in (22, 0):                                  # etrafinda bosluk, ortada siluet
                dr.mono = (inv, inv) if m else (ink, inv)
                for A, B in (("hip", "belly"), ("belly", "chest"), ("chest", "head"), ("sr", "er"), ("er", "hr"), ("sl", "el"), ("el", "hl"), ("pr", "kr"), ("kr", "fr"), ("pl", "kl"), ("kl", "fl")):
                    dr.seg(F[A], F[B], 14 + m, dr.mono[0])
                dr.seg(F["head"], add(F["head"], (.01, 0, 0)), 40 + m, dr.mono[0])
            out.append(make(dr.items, K_ if inv == BLACK else W_))
            continue
        b, c = i - tl.idx(YER + 6), i - I[D]                   # ---- 2B: iner, rakip arkasindan duser
        q, q2 = shake(b, 8, 7), shake(c - 1, 12, 9)
        dr = Draw(Cam((0, -128), 1.1, kick=(q[0] + q2[0], q[1] + q2[1])))
        dr.seg((-2600, 9, 0), (2600, 9, 0), 4, BLACK)
        for m in range(10):                                    # yagan kaya parcalari, yerde kalir
            r = random.Random(90 + m)
            x, z, t0 = (-430, -330, -290, -60, 20, 60, 270, 330, 400, 460)[m], r.uniform(8, 24), YER + r.uniform(2, 26)
            y = -560 + 40 * (t - t0)
            if t > t0:
                kaya(dr, dr.cam.scr((x, min(y, 9 - z * .75), 0)), z * 1.1, 800 + m, r.uniform(0, 6) + .1 * min(t - t0, 14))
        dr.foe(V2.pose(t))
        dr.hero(K2.pose(t), C2.at(t))
        if 0 <= b < 5:
            dr.scuff(-120, 3, 5, 1, size=1.7)
            dr.scuff(-180, 4, 5, -1, size=1.7)
        dr.vurus((150, 4, 0), c, 90, 5, -math.pi / 2)
        out.append(make(dr.items))
    return out


class Sonra:
    def __init__(self, K, t0):
        self.K, self.t0 = K, t0

    def pose(self, t, w=.03):
        return self.K.pose(max(t, self.t0), w)
