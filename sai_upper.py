"""UPPERCUT FINISHER. Finisher (gosterisli): rakip bulutlara cikar, geri duserken ikinci aparkatla gokyuzune gonderilir."""
from sade import *  # noqa: F401,F403

U, GOK, TEP, U2, YK, END = 24, 31, 47, 67, 72, 106
KX = -130
XV = KX + 118


def scene(rakip=bitkin):
    K, V = dur(BLACK, KX), rakip(56)
    k, v = K.k, V.k
    K.hold(4, "x", "h", "lean", "chest", "neck", "rh", "lh", "tw")
    K.step("lf", 4, 10, KX + 112, lift=8)
    K.step("rf", 7, 15, KX + 66, lift=6)
    k(11, x=KX + 58, h=82, lean=12, chest=8, neck=-8, tw=-16, rh=(0, -66, 0), lh=(30, -34, 0))
    k(17, x=KX + 88, h=60, lean=22, chest=12, neck=-18, tw=-28, rh=(-14, -74, 0), lh=(34, -24, 0))
    k(U - 3, x=KX + 88, h=57, lean=23, chest=13, neck=-19, tw=-30, rh=(-18, -74, 0))
    k(U, x=KX + 106, h=86, lean=10, chest=4, neck=-12, tw=28, lh=(-12, -48, 0))
    k(U, "hit", rh=(32, 6, 0))
    k(U + 2, x=KX + 106, h=94, lean=0, chest=-6, neck=-18, rh=(20, 74, 0), lh=(-12, -58, 0))
    k(TEP, x=KX + 106, h=94, lean=0, chest=-6, neck=-22, rh=(20, 74, 0), lh=(-12, -58, 0), tw=0)
    # ---- ikinci aparkat: dosdogru yukari
    k(U2 - 9, x=KX + 98, h=74, lean=8, chest=2, neck=-34, rh=(6, -40, 18), lh=(26, -34, -18), tw=-24)
    k(U2 - 3, x=KX + 98, h=68, lean=9, chest=2, neck=-36, rh=(4, -44, 20), lh=(28, -30, -18), tw=-28)
    k(U2, x=KX + 102, h=97, lean=1, chest=-2, neck=-24, tw=26, lh=(-8, -60, -14))
    k(U2, "hit", rh=(10, 77, 4))
    k(U2 + 20, x=KX + 102, h=97, lean=1, chest=-2, neck=-24, tw=26, rh=(10, 77, 0), lh=(-8, -60, -8))
    k(U2 + 32, h=97, lean=2, chest=6, neck=3, tw=0, rh=(9, -71, 0), lh=(3, -73, 0), x=KX + 98)
    # ---- rakip
    V.hold(U, "x", "h", "rf", "lf", "rh", "lh", "lean", "chest", "neck", "pitch", "air")
    v(U + .5, air=1)
    v(U + 2, x=60, h=150, lean=-6, chest=-16, neck=-40, pitch=-10, rh=(20, -70, 0), lh=(30, -64, 0), ra=(4, -96, 0), la=(16, -92, 0))
    v(GOK, "l", x=62, h=760, pitch=-50)
    v(TEP - 3, x=30, h=2300, pitch=-420, lean=10, chest=10, neck=14, rh=(50, 34, 20), lh=(58, 14, -20), ra=(40, -80, 10), la=(56, -66, -10))
    v(TEP + 1, h=2320, pitch=-440)
    v(TEP + 9, "l", h=1350)
    v(U2, "l", h=262)
    for q in range(5):                                         # duserken cirpinir
        s = 1 if q % 2 else -1
        v(TEP + 1 + 4 * q, rh=(44, 34 + 26 * s, 26), lh=(52, 20 - 28 * s, -26), ra=(44 + 12 * s, -78, 14), la=(48 - 14 * s, -72, -14), lean=10 + 5 * s, neck=14 - 6 * s)
    v(U2, x=XV - 6, pitch=-450, lean=10, chest=10, neck=14, rh=(50, 40, 22), lh=(58, 20, -22), ra=(40, -80, 12), la=(56, -66, -12))
    v(U2 + 1, h=290, lean=-18, chest=-22, neck=-26, rh=(-20, -66, 20), lh=(-10, -70, -20), ra=(-20, -92, 10), la=(-6, -94, -10))
    v(YK, "l", h=2300, pitch=-470)
    K.touch(U, U + .6, "rh", lambda t: add(V.pose(U)["head"], (-5, 25, 0)), 1.4)
    return K, V


def gok(V, t, i):
    """Rakibi takip eden plan: kagit beyazi gok, asagi akan kalem bulutlar."""
    h = V.v("h", t)
    dr = Draw(Cam((V.v("x", t) + 10, -h - 10 - 90 * (1 - smooth(GOK, GOK + 9, t))), 1.15))
    r = random.Random(6)
    for q in range(9):
        x, y0, s = (90, 700, 300, 800, 40, 560, 190, 760, 380)[q] + r.uniform(-30, 30), 900 + 215 * q, r.uniform(80, 150)
        X, Y = dr.cam.scr((0, -y0, 0))
        if -200 < Y < H + 200 and not 250 < x < 560:
            bulut(dr, x, Y, s, q)
    sp = V.v("h", t + 1) - h
    if sp > 40:
        q0 = random.Random(int(t))
        for q in range(12):
            x, y, L = q0.uniform(0, W), q0.uniform(-80, H), min(260, sp * 1.7) * q0.uniform(.6, 1.2)
            dr.needle((x, y), (x + 2, y + L), q0.uniform(2, 5), BLACK, 5, .8, .3)
    dr.foe(V.pose(t))
    return make(dr.items)


def kus(K, V, C, t, i):
    """Kus bakisi: kamera dusen rakiple birlikte iner, asagida yumrugunu ceken Saitama buyur."""
    h = V.v("h", min(t, U2))
    u = smooth(TEP, U2, t)
    dr = Draw(Cam((KX + 106, -h + 90, 0), 1.35, -34 + 30 * u, 74, 330, 14 - 14 * u))
    r = random.Random(2)
    for q in range(46):                                        # yerdeki kisa kalem cizgileri: yukseklik hissi
        an, d = r.uniform(0, math.tau), 130 + 1500 * r.random() ** 1.4
        x, z, a = KX + 106 + d * math.cos(an), d * math.sin(an), r.uniform(0, 3)
        L = r.uniform(16, 60)
        dr.seg((x, 8, z), (x + L * math.cos(a), 8, z + L * math.sin(a)), 5, BLACK)
    if t < U2:
        p = dr.cam.scr(K.pose(t, 1)["head"])
        if u > .15:
            dr.hizcizgi(p, 30, i, 260, 8)
    dr.hero3(K.pose(t, 1), C.at(t))
    if V.v("h", t) < h + 150:
        dr.foe3(V.pose(t, 1))
    return dr


def frames():
    K, V = scene()

    def kes(t, i, tl, C):
        if GOK <= t < TEP:
            return gok(V, t, i)
        if TEP <= t < U2:
            return make(kus(K, V, C, t, i).items)

    def ek(dr, t, i, tl):
        for T0 in (U, U2):
            a = t - T0 - 1
            if 0 <= a < 7:                                     # yukari giden hava
                r = random.Random(T0)
                for q in range(6 if T0 == U else 10):
                    x = (20 if T0 == U else XV - 80) + 17 * q
                    y = -190 - 64 * a * r.uniform(.7, 1.2)
                    dr.needle(dr.cam.scr((x, y, 0)), dr.cam.scr((x + (q - 2.5) * 4, y - r.uniform(80, 170), 0)), r.uniform(5, 9) * (1 - a / 7), BLACK, 6, 1, .6)
        e = i - tl.idx(U2) - 4
        if 0 <= e < 5:
            dr.scuff(XV + 20, 9, 5, 1, size=1.8)
            dr.scuff(XV - 40, 10, 5, -1, size=1.8)
    wind = lambda t: (0, -9, 0) if U - 1 <= t < U + 6 or U2 - 1 <= t < U2 + 6 else (0, 0, 0)
    return cek(K, V, END, "UPPERCUT FINISHER", lambda t: (30, -138 if t < U2 else -168, 1.2), [(U, 3), (U2, 3)], wind, (U2, 3),
               [(U, lambda t: K.pose(U)["hr"], 66, -math.pi / 2, 12), (U2, lambda t: K.pose(U2)["hr"], 90, -math.pi / 2, 18)], ek, kes=kes)
