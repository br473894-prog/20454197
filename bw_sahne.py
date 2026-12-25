from bw import *  # noqa
import sys


def s1():
    """Beyaz kazandigini sanir; siyah kalkar."""
    S = Sahne(-300, 326, 1, -1, seed=30)
    S.hiz = 23
    K, B = S.K, S.W
    # son kare: siyah yerde, basi solda, sirtustu; beyaz el sallar
    K.k(0, x=-371, h=9, pitch=-90, lean=2, chest=3, neck=2, rh=(6, -73, 0), lh=(10, -72, 0), ra=(4, -99, 0), la=(12, -98, 0), air=1)
    B.k(0, lh=(48, 46, 0))
    for q in range(3):
        B.k(4 + q * 8, lh=(30, 62, 0))
        B.k(8 + q * 8, lh=(56, 42, 0))
    S.efk.append(("yazi", 0, 15, (365, 399), 3.005, 30))
    t = rahat(B, 30, 8)
    t = yuru(B, t + 6, -190, 9, 47)
    t = rahat(B, t, 6, neck=24, chest=10) + 8                  # egilip bakar
    for q in range(2):                                         # ayagiyla durter
        kes(B, t)
        B.k(t + 5, rf=(-196, -26, 0), h=95, lean=-3)
        B.k(t + 9, rf=(-252, -16, 0), lean=-6)
        B.k(t + 11, rf=(-250, -16, 0))
        kes(K, t + 9)
        K.k(t + 11, x=K.v("x", t) - 6, neck=8)
        K.k(t + 17, neck=2)
        B.k(t + 18, rf=(-166, 0, 0), lean=2, h=97)
        t += 24
    kes(B, t)
    B.k(t + 6, rh=(34, -30, 0), lh=(42, -26, 0), neck=-6, chest=2)      # omuz silker
    B.k(t + 16, rh=(36, -26, 0), lh=(44, -22, 0))
    t = rahat(B, t + 20, 7)
    don(B, t + 6, 1)
    t1 = t + 8
    te = yuru(B, t1, 330, 10, 50)
    # siyahin eli, basi
    kes(K, t1 + 20)
    K.k(t1 + 24, lh=(34, -62, 0))
    K.k(t1 + 28, lh=(12, -72, 0))
    K.k(t1 + 38, lh=(36, -58, 0))
    e = S.kalk(K, t1 + 46)
    te = max(te, e)
    S.efk.append(("ustunde", te + 4, B, T_SORU, 24))
    B.k(te, x=330)
    kes(B, te + 4)
    B.k(te + 9, neck=-10)
    t = te + 26
    don(B, t, -1)
    S.efk.append(("ustunde", t + 2, B, T_UNL, 18))
    gard(B, t + 2, 4, 350, lean=-6, chest=-4, neck=-6)
    # siyah boynunu oynatir, "gel"
    kes(K, t + 10)
    K.k(t + 16, neck=26)
    K.k(t + 22, neck=-24)
    K.k(t + 28, neck=-3)
    K.k(t + 34, lh=(62, -8, 0), rh=(8, -56, 0))
    for q in range(2):
        K.k(t + 38 + 8 * q, lh=(44, 14, 0))
        K.k(t + 42 + 8 * q, lh=(62, -8, 0))
    gard(B, t + 30, 8)
    S.cek = [(0, dict(x=0, s=1)), (t1, dict(x=0, s=1)), (te + 3, dict(kim="W", max=1.9, min=1.9)), (t + 12, dict(kim="K", max=1.9)), (t + 52, dict(x=0, s=1))]
    return S.kareler(t + 64), S.hata


def s2():
    """Ilk raunt: siyah ofkeli."""
    S = Sahne(-335, 350, seed=31)
    K, B = S.K, S.W
    gard(K, 0, 1), gard(B, 0, 1)
    t = kos(K, 6, 120)
    S.vur(K, B, t + 6, "kros", "geri", bos=1)
    S.vur(B, K, t + 18, "karin", "karin")
    S.vur(B, K, t + 32, "kroki", "", bos=1)
    c1 = t + 24
    t = S.seri(K, B, t + 32, [("dirsek",), ("jab",), ("kafa",), ("alcak",), ("yuksek", "blok"), ("omuz",), ("tersel",), ("aparkat", (120, 215, 22), dict(agir=1, w=10))], 14)
    c2 = t - 12
    S.bw[t] = 2
    e = S.kalk(B, t + 40, "takla")
    g = gard(K, t + 14, 10)
    c3 = t + 36
    t = kos(K, max(e, g) - 6, B.v("x", e) - 170)
    S.vur(B, K, t + 6, "itme", "blok")
    S.vur(K, B, t + 20, "supur", "egil", bos=1) if 0 else None
    t = S.seri(B, K, t + 8, [("alcak",), ("dirsek",), ("kroki", "egil", dict(bos=1))], 13)
    t = S.seri(K, B, t, [("diz", "karin"), ("cift", (210, 130, 18), dict(agir=1, w=10))], 14)
    S.bw[t] = 2
    e = S.kalk(B, t + 36)
    rahat(K, t + 16, 10)
    S.cek = [(0, dict()), (c1, dict(max=1.55)), (c2, dict(max=1.3)), (c3, dict(max=1.25)), (t - 8, dict(max=1.4)), (t + 34, dict(max=1.9, kim="W"))]
    return S.kareler(e + 4), S.hata


def top_(S, t0, t1, p, r, col=BLU, on=1):
    """Mavi top. p(t), r(t)."""
    (S.efk if on else S.arka_).append(lambda dr, t, n: dr.top(p(t), r(t), col) if t0 <= t < t1 and r(t) > 0 else None)


def dolu(S, t0, t1, col):
    S.efk.append(lambda dr, t, n: dr.flat((-40, H / 2), (W + 40, H / 2), H + 80, col) if t0 <= t < t1 else None)


def s3():
    """Beyazin gozleri acilir: mavi dash ile ustunluk."""
    S = Sahne(-160, 190, seed=32)
    K, B = S.K, S.W
    gard(K, 0, 1), gard(B, 0, 1)
    B.k(8, neck=26, chest=14)
    B.k(16, neck=24)
    B.k(20, neck=-4, chest=6)
    S.efk.append(("goz", 20, B, 900))
    t = 34
    S.vur(K, B, t, "kros", "geri", w=8, bos=1)
    t = S.isinlan(B, t + 8, K.v("x", t) - 128, d=1)
    c1 = t - 14
    kes(K, t)
    K.k(t + 4, neck=-20)
    S.vur(B, K, t + 8, "donen", (150, 120, 14), w=6)          # arkadan: siyah one ucar
    a = t + 8
    S.isinlan(B, a + 12, K.v("x", a + 22) + 130, d=-1)
    e = S.kalk(K, a + 32, "kip")
    c2 = a + 26
    t = S.seri(B, K, e - 4, [("tersel",), ("kros",), ("balta",), ("jab",), ("dirsek",), ("itme", (190, 105, 14))], 12)
    c3 = t + 6
    e = S.kalk(K, t + 34, "takla")
    t = kos(K, e, B.v("x", e) + 150 if K.v("x", e) > B.v("x", e) else B.v("x", e) - 150)
    S.vur(K, B, t + 6, "kroki", "egil", bos=1)
    t = S.isinlan(B, t + 18, K.v("x", t + 6) + (132 if B.v("x", t) < K.v("x", t) else -132), d=-1 if B.v("x", t) < K.v("x", t) else 1)
    t = S.seri(B, K, t - 4, [("cift", "karin", dict(it=20)), ("karin2",), ("alcak",), ("cekic",), ("donen", (170, 190, 22), dict(agir=1, w=8))], 13)
    S.bw[t] = 2
    K.k(t + 40, neck=30)
    kes(K, t + 60)
    K.k(t + 66, neck=6)
    rahat(B, t + 18, 10)
    B.k(t + 50, lh=(44, 14, 0))
    S.cek = [(0, dict(max=1.5)), (12, dict(kim="W", min=2.0, max=2.0)), (28, dict(max=1.4)), (c2, dict(max=1.25)), (c3, dict(max=1.2)), (t - 12, dict(max=1.25)), (t + 34, dict(max=1.5))]
    return S.kareler(t + 76), S.hata


def s4():
    """Mavi toplar: siyah kacar, yakalar, geri atar."""
    S = Sahne(-430, 420, seed=33)
    K, B = S.K, S.W
    gard(B, 0, 1)
    K.k(0, x=-430, h=9, pitch=-90, lean=2, chest=3, neck=8, rh=(6, -73, 0), lh=(-10, -72, 0), ra=(4, -99, 0), la=(20, -90, 0), air=1)
    e = S.kalk(K, 6, "kip")

    def at(t, hed, yer=None, r=34):
        """B topu elinde buyutur, atar; t: atis ani, hed (x, y), varis t+12."""
        kes(B, t - 10)
        B.k(t - 5, lh=(20, 30, 0), rh=(12, -50, 0), lean=-6, chest=-4, neck=4)
        B.k(t, "hit", lh=(76, 6, 0))
        B.k(t, lean=12, chest=9, neck=-6)
        B.k(t + 5, lh=(72, 0, 0))
        el = lambda q: add(B.pose(q)["hl"], (-(r + 4), 0, 0))
        P = el(t)
        n = 12
        top_(S, t - 9, t + n + 8, lambda q: el(q) if q <= t else (P[0] + (hed[0] - P[0]) * (q - t) / n, P[1] + (hed[1] - P[1]) * (q - t) / n, 0), lambda q: r * min(1, (q - t + 10) / 9))
        return t + n
    t = 40
    v = at(t, (-430, -130))                                    # egilir
    S.kac(K, v, "egil", -1)
    v2 = at(t + 26, (-430, -60))                               # ustunden atlar
    x = K.v("x", v2 - 16)
    z = zipla(K, v2 - 14, 22, x + 190, 240, 1)
    v3 = at(v2 + 26, (-260, -40), r=30)
    S.isinlan(K, v3 - 4, -80, c=BLACK)
    # dev top: siyah donerek geri tekmeler
    t = v3 + 26
    kes(B, t - 16)
    B.k(t - 6, lh=(10, 66, 0), rh=(24, 64, 0), lean=-6, neck=-10)
    B.k(t + 16, lh=(12, 68, 0), rh=(26, 66, 0))
    B.k(t + 22, "hit", lh=(74, 14, 0), rh=(74, 0, 0))
    B.k(t + 22, lean=16, chest=10)
    R = 66
    p0 = add(B.pose(t + 14)["head"], (0, -110, 0))
    V = t + 36
    kes(K, t)
    gard(K, t, 6)
    x, s = K.v("x", t), 1
    kes(K, V - 12)
    for q_, y_ in ((V - 8, 0), (V - 7.6, 180), (V - 3.4, 180), (V - 3, 0)):
        K.k(q_, "l", yaw=y_)
    K.k(V - 3, x=x + 10, h=95, lean=-10, rf=(x + 50, -92, 0), rh=(20, -44, 0), lh=(24, -40, 0))
    K.k(V, "hit", rf=(x + 96, -140, 0))
    K.k(V, lean=-32, chest=-8, neck=26, h=98, rh=(-24, -48, 0), lh=(34, -40, 0))
    K.k(V + 8, lean=2, h=93, rf=(x + 40, 0, 0), lf=(x - 14, 0, 0), chest=8, neck=0, rh=(20, -30, 0))
    P1 = (x + 96 + R, -150, 0)
    u_ = V + 10

    def yer(q):
        if q <= t + 22:
            return p0
        if q <= V:
            return lerp(p0, P1, (q - t - 22) / (V - t - 22))
        return lerp(P1, (B.v("x", t), -110, 0), (q - V) / 10)
    top_(S, t - 4, u_ + 2, yer, lambda q: R * min(1, (q - t + 6) / 16))
    S.hits.append((V, P1, 80, 12, 1))
    S.stops[V] = 2
    S.efk.append(("ustunde", V + 1, B, T_UNL, 8))
    kes(B, V - 2)
    t = u_ - 80
    q = t + 80
    S.hits.append((q, (B.v("x", q) - 10, -120, 0), 90, 16, 1))
    S.bw[q] = 3
    S.stops[q] = 1
    S.tepki(B, q, (230, 200, 20), 1, 0)
    rahat(K, q + 14, 10)
    K.k(q + 34, neck=22)                                        # kendi eline bakar
    K.k(q + 34, rh=(34, -34, 0))
    S.cek = [(0, dict(max=1.1)), (v3 + 6, dict(max=1.2)), (t + 24, dict(max=1.2)), (q - 6, dict(max=1.0)), (q + 28, dict(kim="K", max=1.9))]
    return S.kareler(q + 52), S.hata


def s5():
    """'?' ve '!' silah olur."""
    S = Sahne(-250, 260, seed=34)
    K, B = S.K, S.W
    gard(K, 0, 1), gard(B, 0, 1)
    f0, yy = 24, {}

    def isaret(f, tip, t0, tut):
        """Basin ustunde belirir, sallanir, duser."""
        def fn(dr, t, n):
            if not t0 <= t < tut:
                return
            h = f.pose(t0)["head"]
            d = max(0, t - (tut - 7))
            y = h[1] - 40 + (d * d * 1.1 if d else 0)
            an = 90
            a = math.radians(an + (5 * math.sin(t * .8) if t < tut - 7 else 0))
            silah(dr, tip, (h[0] + yon(f, t0) * (0 if not d else 30), y, 0), (math.cos(a), -math.sin(a), 0))
        S.efk.append(fn)
    kes(B, 6)
    B.k(12, rh=(8, -68, 0), lh=(14, -66, 0), lean=0, neck=-6)
    isaret(B, "u", 8, 44)
    isaret(K, "s", 16, 64)
    B.k(26, neck=-34)
    B.k(34, neck=-34, rh=(30, 40, 0))
    kes(K, 16)
    K.k(30, neck=-34, lean=0)
    K.k(56, neck=-32, rh=(30, 40, 0))
    for f, t, a0 in ((B, 44, 90), (K, 64, 90)):
        s = yon(f, t)
        f.k(t - .1, "l", var=0)
        f.k(t, "l", var=1)
        f.k(t, sa=a0, sx=30, sy=34, iki=0)
        f.k(t + 5, sa=20 if s > 0 else 160, sx=36, sy=-20, lean=14, h=84, neck=0)
        f.k(t + 14, sa=58 if s > 0 else 122, sx=26, sy=-34, iki=1, lean=8, chest=9, neck=-3, h=91)
        ayak(f, t, t + 8, f.v("x", t), s, 30)
    t = 96
    for f, x in ((K, -118), (B, 118)):
        kes(f, 82)
        f.k(94, x=x)
        ayak(f, 82, 92, x, yon(f, 82), 30)
    S.tokus(t, "ust", "ust")
    for u, v, n in (("alt", "ust", 18), ("yan", "alt", 16), ("ust", "yan", 14)):
        t += n
        for f, x in ((K, -112), (B, 112)):
            kes(f, t - 9)
            f.k(t - 1, x=x)
        S.tokus(t, u, v, 8, 22)
    c1 = t + 6
    S.sav(B, K, t + 20, "yan", 9, "egil", bos=1)
    S.sav(K, B, t + 36, "alt", 9, it=40)
    S.sav(K, B, t + 52, "ust", 9, it=50)
    S.sav(K, B, t + 70, "yan", 9, "geri", bos=1)
    t = S.sav(B, K, t + 86, "ust", 9, it=40)
    t = S.sav(B, K, t + 16, "alt", 9, (150, 130, 16), agir=1)
    c2 = t + 6
    K.k(t + 14, sa=14 if yon(K, t) > 0 else 166, sx=30, sy=-10)
    # siyah yerde ? ile bacagindan takar
    e = S.kalk(K, t + 34, "kip")
    K.hold(t + 34, "sa", "sx", "sy")
    s = yon(K, t)
    K.k(e, sa=58 if s > 0 else 122, sx=26, sy=-34)
    z = t + 34 - 6
    kes(B, z)
    t = kos(B, z, K.v("x", e) - yon(B, z) * 190)
    t = max(t, e) + 14
    S.sav(B, K, t, "ust", 10, "geri", bos=1)
    t = S.sav(K, B, t + 16, "alt", 10, "dus", agir=1)
    c3 = t - 4
    B.k(t + 10, sa=14 if yon(B, t) > 0 else 166, sx=30, sy=-10)
    e = S.kalk(B, t + 32, "takla")
    s = yon(B, e)
    B.hold(t + 32, "sa", "sx", "sy")
    B.k(e, sa=58 if s > 0 else 122, sx=26, sy=-34)
    # son carpisma: ikisi de kirilir
    t = e + 26
    m = (K.v("x", e) + B.v("x", e)) / 2
    for f in (K, B):
        kes(f, e + 2)
        x = m - yon(f, e) * 112
        f.k(t - 4, x=x)
        ayak(f, e + 4, t - 6, x, yon(f, e), 32)
    S.tokus(t, "ust", "ust", 10, 90)
    S.bw[t] = 4
    S.hits[-1] = (t, (m, -158, 0), 90, 15, 1)
    for f in (K, B):
        f.k(t + .5, "l", var=1)
        f.k(t + 1, "l", var=0)
        kes_ = f.v("x", t + 12)
        gard(f, t + 13, 8, kes_)

    def parca(dr, q, n):
        a = q - t
        if 0 < a < 40:
            r = random.Random(4)
            for i in range(12):
                vx, vy = r.uniform(-11, 11), r.uniform(9, 24)
                L, w0 = r.uniform(12, 34), r.uniform(9, 19)
                T_ = min(a, (vy + math.sqrt(vy * vy + 4 * .9 * 158)) / 1.8)
                x, y, an = m + vx * T_, -158 - vy * T_ + .9 * T_ * T_, r.uniform(0, 6) + .4 * T_
                if a < 26 + i:
                    dr.seg((x, min(-5, y), 0), (x + L * math.cos(an), min(-5, y + L * math.sin(an)), 0), w0, BLACK)
    S.efk.append(parca)
    for f in (K, B):                                            # bos ellerine bakarlar
        f.k(t + 24, neck=-3)
        f.k(t + 32, neck=24, rh=(34, -36, 0), lh=(40, -36, 0))
        f.k(t + 44, neck=22)
        f.k(t + 50, neck=-6, rh=(27, -18, 0), lh=(42, -8, 0))
    S.cek = [(0, dict(max=1.35)), (78, dict(max=1.35)), (c1, dict(max=1.3)), (c2, dict(max=1.2)), (c3, dict(max=1.25)), (e + 2, dict(max=1.4))]
    return S.kareler(t + 58), S.hata


def s6():
    """Gokyuzu: beyaz havaya kaldirir, dash ile vurur, yere cakar."""
    S = Sahne(-210, 200, seed=35)
    K, B = S.K, S.W
    gard(K, 0, 1), gard(B, 0, 1)
    S.efk.append(("goz", 0, B, 900))
    t = S.seri(K, B, 4, [("tersel", "blok"), ("alcak",), ("kroki", "egil", dict(bos=1))], 13)
    t = S.seri(B, K, t, [("dirsek",), ("aparkat", "yok", dict(agir=1, w=8))], 14)
    S.bw[t] = 2
    # siyah dik ucar
    kes(K, t)
    x0 = K.v("x", t)
    K.k(t + .5, air=1)
    K.k(t + 2, lean=-6, chest=-14, neck=-34, pitch=-10, rh=(14, -72, 0), lh=(24, -66, 0), ra=(4, -96, 0), la=(16, -92, 0))
    yay(K, t, t + 16, x0 + 40, 560, 575)
    K.k(t + 16, pitch=-60, lean=8, chest=8, neck=4, rh=(44, 40, 0), lh=(54, 20, 0), ra=(38, -80, 0), la=(54, -62, 0))
    c1 = t + 8
    a = t + 18
    S.isinlan(B, a - 6, x0 - 92, 575)
    B.k(a - 5, "l", air=1, ra=(-20, -80, 0), la=(26, -62, 0))
    # 6 hava vurusu, karsilikli yonlerden
    x, h = x0 + 40, 560
    L = ["rh", "lh", "rh", "rf", "rh", "rf"]
    pit = -60
    for i, uz in enumerate(L):
        d = 1 if i % 2 == 0 else -1
        q = a + 6 + i * 16
        nx, nh = x + d * 120, h + (26 if i < 3 else -6)
        if i:
            S.isinlan(B, q - 10, x - d * 118, h + 22)
        don(B, q - 7, d)
        k = B.k
        k(q - 5, lean=-4, chest=-4, neck=4, h=h + 20, x=x - d * 116, rh=(-20, -26, 0), lh=(28, -20, 0), ra=(-24, -78, 0), la=(24, -60, 0), pitch=0)
        P = add(K.pose(q)["belly"], (-d * 10, 0, 0))
        if uz == "rf":
            k(q - 5, ra=(20, -44, 0))
            k(q, lean=-24, chest=-8, neck=20, x=x - d * 112)
            k(q, "hit", ra=(98, -8, 0))
            k(q + 6, ra=(-20, -80, 0), lean=0)
        else:
            k(q, lean=16, chest=10, neck=-8, x=x - d * 100)
            k(q, "hit", **{uz: (76, -20, 0)})
        S.kes_temas(B, K, q, uz, "karin", "ucus", d)
        S.hits.append((q, P, 56, 7, d))
        S.stops[q] = 1
        kes(K, q)
        f_ = yon(K, q)
        K.k(q + 2, lean=26 * (-1 if d == f_ else 1), chest=22 * (-1 if d == f_ else 1), neck=16)
        pit += -120 * d * f_ * -1
        K.k(q + 14, "m", x=nx, h=nh, pitch=pit, lean=6, chest=6, rh=(44, 30, 0), lh=(50, 10, 0))
        x, h = nx, nh
    # tepeden cekic: yere cakar
    q = a + 6 + 6 * 16 + 8
    S.isinlan(B, q - 14, x - 60, h + 96)
    don(B, q - 11, 1)
    B.k(q - 6, lean=-16, chest=-14, neck=0, rh=(-14, 60, 0), lh=(-4, 62, 0), h=h + 110, x=x - 62, ra=(-10, -70, 0), la=(20, -60, 0))
    B.k(q, "hit", rh=(66, -26, 0), lh=(68, -16, 0))
    B.k(q, lean=34, chest=22, h=h + 86, x=x - 60)
    kes(K, q)
    S.hits.append((q, add(K.pose(q)["belly"], (0, -10, 0)), 90, 14, 1))
    S.stops[q] = 2
    S.bw[q] = 2
    p0 = K.v("pitch", q)
    p1 = round((p0 + 90) / 360) * 360 - 90
    L_ = q + 10
    K.k(q, "l", x=x, h=h)
    K.k(L_, "l", x=x + 30, h=13)
    K.k(q + 4, lean=-10, chest=-10, neck=-20, rh=(20, 60, 0), lh=(30, 56, 0), ra=(20, -90, 0), la=(30, -84, 0))
    K.k(L_, pitch=p1)
    K.k(L_ + 5, h=30)
    K.k(L_ + 10, h=9, pitch=p1, lean=2, chest=3, neck=8, rh=(6, 73, 0), lh=(-10, -72, 0), ra=(4, -99, 0), la=(20, -90, 0))
    X = x + 30
    S.hits.append((L_, (X, 0, 0), 110, 22, 1))
    S.bw[L_] = 2
    S.efk.append(("toz", L_, X, 1))

    def krater(dr, t_, n):
        if t_ >= L_:
            cracks(dr, X, (t_ - L_) / 2, 13, 210, 4, BLACK, 9)
            aa = (t_ - L_) * .55
            if aa < 22:
                ucan(dr, X, aa, 16, 7, 0, 1.15, (8, 24), (0x9A, 0x9A, 0x9E))
    S.efk.append(krater)
    # beyaz iner
    kes(B, q + 10)
    yay(B, q + 10, q + 34, X - 290, 70, h + 90)
    B.k(q + 22, lean=4, chest=4, neck=0, rh=(20, 20, 0), lh=(34, 10, 0), ra=(-18, -80, 0), la=(20, -66, 0))
    e = in_(B, q + 34, X - 290, 1)
    e = rahat(B, e + 6, 8)
    S.cek = [(0, dict(max=1.35)), (t - 4, dict(max=1.0, min=.8)), (c1 + 2, dict(yol=lambda t_: (x0 + 40, -600, 1.0))), (q + 6, dict(zy=520, max=.95, min=.9, x=X - 130)), (e, dict(zy=560, kim="K", max=1.6))]
    # siyahin eli kipirdar
    kes(K, e + 8)
    K.k(e + 14, rh=(26, 66, 0))
    K.k(e + 20, rh=(8, 73, 0))
    K.k(e + 28, neck=34, chest=12)
    return S.kareler(e + 34), S.hata


def s7():
    """3B: yumruk yumruga yagmur."""
    S = Sahne(-95, 95, seed=36)
    K, B = S.K, S.W
    for f in (K, B):
        s = yon(f, 0)
        x = f.v("x", 0)
        f.k(0, h=86, lean=16, chest=10, neck=-12, rh=(24, -20, 0), lh=(36, -14, 0), rf=(x - s * 40, 0, 0), lf=(x + s * 22, 0, 0))
        for q in range(0, 220, 8):
            f.k(q, lean=16 + 3 * (q // 8 % 2), h=86 - 3 * (q // 8 % 2))
    r1 = random.Random(2)

    def kare(cam):
        def fn(t, n):
            dr = Cz(cam(t))
            RK, RB = K.pose(t, 1), B.pose(t, 1)
            z = lambda R: dr.cam.view(R["chest"])[2]
            aim = lambda g: lambda r: (g * r.uniform(-6, 10), -150 + r.uniform(-46, 34), r.uniform(-34, 34))
            for R, f, g in sorted(((RK, K, 1), (RB, B, -1)), key=lambda q: -z(q[0])):
                dr.fig3({**R, "er": R["sr"], "hr": R["sr"], "el": R["sl"], "hl": R["sl"]}, f.col)
                dr.kollar3(R, n, aim(g), 7, f.col, 14, 3 if g > 0 else 9)
            return make(dr.items, G_)
        return fn
    A = [(0, 40, lambda t: Cam((0, -140, 0), 1.9, 0, 6, 520)),
         (40, 76, lambda t: Cam((20, -150, 0), 1.7, -62, 14, 330)),
         (76, 112, lambda t: Cam((-20, -150, 0), 1.7, 62, 14, 330)),
         (112, 160, lambda t: Cam((0, -130, 0), 1.35, -40 + 100 * smooth(112, 160, t), 34, 380)),
         (160, 190, lambda t: Cam((0, -120, 0), 1.5, 12, -24, 300))]
    S.cek = [(a, dict(kare=kare(c))) for a, b, c in A]
    # sonra ayni anda yuze: 2B
    t = 200
    for f in (K, B):
        kes(f, 190)
        s = yon(f, 190)
        f.k(194, rh=(-26, -36, 0), lh=(-20, -40, 0), lean=-18, chest=-18, neck=-20)
        f.k(t, "hit", neck=20)
        f.k(t, lean=26, chest=20, x=-s * 74, rh=(-40, -30, 0), lh=(-34, -36, 0))
    S.hits.append((t, (0, -160, 0), 90, 16, 1))
    S.stops[t] = 6
    S.bw[t] = 4
    for f, d in ((K, B), (B, K)):
        s = yon(f, t)
        S.tepki(f, t, (170, 130, 16), -s, 0)
    e = S.kalk(K, t + 38)
    e2 = S.kalk(B, t + 46)
    S.cek += [(190, dict(max=1.5, x=0, s=1.5)), (t + 1, dict(max=1.1)), (t + 34, dict(max=1.3))]
    return S.kareler(e2 + 6), S.hata


def s8():
    """INFINITY PUNCH: siyah bu kez durdurur ve kendi sonsuzlugunu acar."""
    S = Sahne(-400, 400, seed=37)
    K, B = S.K, S.W
    gard(K, 0, 1), rahat(B, 0, 1)
    S.efk.append(("goz", 14, B, 2000))
    kes(B, 14)
    B.k(26, lh=(76, 8, 0), lean=4)
    S.efk.append(("bas", 28, B, T_INF, 2.0, 40))
    t = 60
    # top buyur, siyahi yutacakken iki eliyle tutar
    kes(K, 34)
    S.efk.append(("ustunde", 34, K, T_UNL, 14))
    K.k(56, h=95, lean=0, chest=3, neck=4, rh=(6, -70, 0), lh=(12, -68, 0))
    K.k(t + 16, h=80, lean=18, chest=10, neck=-12, rh=(60, -8, 0), lh=(62, 18, 0))
    ayak(K, t + 8, t + 16, -400, 1, 40)
    bx = lambda q: 330 - 20 * smooth(t, t + 30, q)
    sag = lambda q: K.v("x", q) + 84
    R = lambda q: (18 + 260 * smooth(t - 10, t + 20, q) ** 1.6) if q < t + 80 else max(0, 278 * (1 - smooth(t + 80, t + 104, q)))
    x = -400
    K.k(t + 24, x=x)
    K.k(t + 46, x=x - 70, h=76, lean=26)
    for q in range(t + 24, t + 48, 2):
        xx = x - 70 * smooth(t + 24, t + 46, q)
        K.k(q, "l", rf=(xx - 44, 0, 0), lf=(xx + 34, 0, 0))
    K.k(t + 66, x=x - 66, h=80, lean=24)
    K.k(t + 100, x=x - 60, h=92, lean=6, chest=6, neck=0, rh=(40, -22, 0), lh=(44, -4, 0))
    p = lambda q: (lerp((bx(q) - 40, -150, 0), (sag(q) + R(q), -max(150, R(q) * .75), 0), smooth(t + 6, t + 24, q)) if q < t + 80 else (sag(q) - 18 * smooth(t + 80, t + 104, q) + R(q), -max(146, R(q) * .75), 0))
    top_(S, t - 10, t + 104, p, R)
    S.efk.append(("ustunde", t + 100, B, T_SORU, 26))
    kes(B, t + 90)
    B.k(t + 98, lh=(12, -70, 0), lean=0, neck=-4)
    u = t + 130
    # siyahin gozleri: ayni gozler, beyaz halka icinde
    S.efk.append(("bas", u, K, T_INF, 2.0, 14))
    kes(K, u - 14)
    K.k(u - 8, neck=20, rh=(6, -70, 0), lh=(12, -70, 0))
    K.k(u + 2, neck=-4, lh=(76, 8, 0), lean=6)
    S.efk.append(("ustunde", u + 14, B, T_UNL, 20))
    v = u + 40
    kes(B, v - 10)
    B.k(v, lh=(76, 10, 0), rh=(70, -6, 0), lean=14, h=84)
    ayak(B, v - 10, v, 400, -1, 40)
    kes(K, v - 6)
    K.k(v, rh=(70, -6, 0), lean=14, h=84)
    ayak(K, v - 8, v, K.v("x", v), 1, 40)
    w = v + 96                                                  # patlama
    m = lambda q: 0 + 120 * math.sin((q - v) * .07) * smooth(v + 14, v + 30, q) - 0

    def alan(dr, q, n):
        """Ekran ikiye bolunur: siyahin sonsuzlugu solda, mavinin sagda; sinir itilip durur."""
        if not v + 4 <= q < w:
            return
        a = smooth(v + 4, v + 14, q)
        c = dr.cam.scr((m(q) + (240 * smooth(w - 16, w, q)), 0, 0))[0]
        r = random.Random(n)
        for x0_, x1_, cc in ((-40, c * a, BLACK), (W + 40 - (W + 40 - c) * a, W + 40, BLU)):
            if x1_ - x0_ > 2:
                dr.flat(((x0_ + x1_) / 2, -W), ((x0_ + x1_) / 2, H + W), x1_ - x0_, cc)
        if a >= 1:
            y = -20
            X0 = c
            while y < H + 20:                                   # kirik sinir
                y1, x1 = y + r.uniform(40, 80), c + r.uniform(-26, 26)
                dr.flat((X0, y), (x1, y1), 16, BEYAZ)
                X0, y = x1, y1
    S.arka_.append(alan)

    def figs(dr, q, n):                                         # siyah zeminde siyah: beyaz kenar
        if v + 4 <= q < w:
            R_ = K.pose(q)
            dr.fgovde(R_, BEYAZ, 5)
            dr.fgovde(R_, BLACK, 0)
    S.efk.append(figs)
    for f, s in ((K, -1), (B, 1)):
        x = f.v("x", v)
        for q in range(v + 10, w, 2):
            g = 34 * smooth(v + 10, v + 50, q) * s
            f.k(q, "l", rf=(x + g + s * 44, 0, 0), lf=(x + g - s * 34, 0, 0), x=x + g)
        f.k(v + 50, h=72, lean=24)
        f.k(w - 14, h=78, lean=30)
    S.hits.append((w, (120, -150, 0), 120, 22, 1))
    S.bw[w] = 5
    S.stops[w] = 0
    dolu(S, w, w + 4, BEYAZ)
    S.firlat(K, w, -1, 10, 130, 14, 10)
    S.firlat(B, w, 1, 10, 170, 16, 10)

    def hat(dr, q, n):                                          # yer boyunca kalan yarik
        if q >= w + 4:
            cracks(dr, 60, 5, 15, 260, 6, BLACK, 9)
    S.efk.append(hat)
    z = w + 60
    S.cek = [(0, dict(x=0, s=1)), (u - 16, dict(kim="K", max=1.8)), (u + 14, dict(kim="W", max=1.8)), (v - 10, dict(x=0, s=1)), (w + 4, dict(x=0, s=.86, zy=560))]
    return S.kareler(z), S.hata


def s9():
    """Yorgun, agir yumruklar."""
    S = Sahne(-300, 300, seed=38)
    K, B = S.K, S.W
    for f in (K, B):
        s, x = yon(f, 0), f.v("x", 0)
        f.k(0, h=9, pitch=-90, lean=2, chest=3, neck=8, rh=(6, 73, 0), lh=(-10, -72, 0), ra=(4, -99, 0), la=(20, -90, 0), air=1)
    a, b = S.kalk(K, 20), S.kalk(B, 38)
    yor = dict(h=84, lean=22, chest=20, neck=8, rh=(14, -66, 0), lh=(24, -62, 0))
    gard(K, a, 8, **yor), gard(B, b, 8, **yor)
    t = b + 16
    yr = dict(lean=16, chest=18, neck=2)
    t1 = yuru(K, t, -72, 13, 40, **yr)
    t2 = yuru(B, t, 72, 13, 40, **yr)
    t = max(t1, t2) + 4
    c1 = t
    y = lambda tur, tep="", **k_: (tur, tep, dict(w=12, **k_))
    t = S.seri(K, B, t, [y("kros", it=34)], 16)
    t = S.seri(B, K, t, [y("kroki", it=34)], 26)
    t = S.seri(K, B, t, [y("karin", it=26)], 26)
    t = S.seri(B, K, t, [y("alcak", it=20), y("dirsek", it=40)], 26)
    t = S.seri(K, B, t, [y("tersel", it=30), y("cift", "karin", it=30)], 26)
    t = S.seri(B, K, t, [y("kafa", it=26)], 26)
    c2 = t + 14
    # siyah bosa savurur, dengesini kaybeder
    S.vur(K, B, t + 28, "kroki", "adim", w=12, bos=1)
    t += 28
    kes(K, t + 4)
    d = yon(K, t)
    x = K.v("x", t)
    K.k(t + 10, x=x + d * 40, h=62, lean=46, chest=24, neck=-20, rh=(20, -70, 0), lh=(-30, -30, 0))
    ayak(K, t + 4, t + 12, x + d * 40, d, 34)
    K.k(t + 30, h=62)
    kes(B, t + 14)
    gard(B, t + 14, 8, **yor)
    gard(K, t + 32, 12, **yor)
    t += 44
    t = S.seri(B, K, t, [y("kafa", it=16), y("omuz", it=30)], 22)
    t = S.seri(K, B, t, [y("aparkat", "yuz", it=50, agir=1)], 30)
    c3 = t + 14
    # ikisi de dizlerine dayanir
    gard(K, t + 14, 12, **yor), gard(B, t + 16, 12, **yor)
    t += 60
    for f in (K, B):
        kes(f, t)
        f.k(t + 10, neck=-14)
    # geri geri acilirlar
    e1 = yuru(K, t + 14, K.v("x", t) - 230 * yon(K, t), 11, 46, lean=10, chest=12)
    e2 = yuru(B, t + 14, B.v("x", t) - 230 * yon(B, t), 11, 46, lean=10, chest=12)
    e = max(e1, e2)
    gard(K, e, 8), gard(B, e, 8)
    S.cek = [(0, dict(max=1.25)), (c1 - 30, dict(max=1.4)), (c2, dict(max=1.25)), (c3, dict(max=1.6)), (t + 12, dict(max=1.3))]
    return S.kareler(e + 16), S.hata


def s10():
    """SERIOUS PUNCH: son yumruk."""
    S = Sahne(-440, 440, seed=39)
    K, B = S.K, S.W
    gard(K, 0, 1), gard(B, 0, 1)
    for f in (K, B):
        f.k(10, h=91)
        f.k(24, h=78, lean=-10, chest=-8, neck=12, rh=(-52, -18, 0), lh=(58, 4, 0))
        ayak(f, 10, 20, f.v("x", 0), yon(f, 0), 44)
        f.k(60, h=74, lean=-14, chest=-10, neck=16, rh=(-60, -10, 0))
    S.efk += [("bas", 34, K, T_SER, 2.2, 32), ("bas", 34, B, T_SER, 2.2, 32)]

    def yakin(f, g):
        def fn(t, n):
            u = smooth(70, 118, t)
            s = yon(f, 0)
            x = f.v("x", 60)
            dr = Cz(Cam((x + s * 6, -120, 0), 2.0, s * (34 - 10 * u), 8, 250))
            R = f.pose(t, 1)
            r = random.Random(n)
            for q in range(9):                                  # yumruga toplanan kisa cizgiler
                a = r.uniform(0, math.tau)
                c = dr.cam.scr(R["hr"])
                d0, d1 = r.uniform(90, 150), r.uniform(190, 300)
                dr.needle((c[0] + d0 * math.cos(a), c[1] + d0 * math.sin(a)), (c[0] + d1 * math.cos(a), c[1] + d1 * math.sin(a)), 9, BLACK if f is K else BLU, 5, 1, .6)
            dr.fig3(R, f.col)
            return make(dr.items, G_)
        return fn
    t0 = 118
    for f in (K, B):
        s = yon(f, 0)
        kes(f, t0)
        run(f, t0, t0 + 20, f.v("x", t0), -s * 150, s, 5, arms=((-56, -16, 0), (40, -24, 0)))
        S.efk.append(("dash", t0, -s * 420, -100, BLACK if f is K else BLU))
    t = t0 + 26
    for f in (K, B):
        s = yon(f, t0)
        kes(f, t0 + 20)
        f.k(t - 3, rh=(-40, -20, 0), lean=-2)
        f.k(t, x=-s * 97, h=86, lean=16, chest=10, neck=-12, lh=(-14, -46, 0))
        f.k(t, "hit", rh=(78, 4, 0))
        ayak(f, t0 + 20, t, -s * 97, s, 40)
    for f in (K, B):
        f.touch(t, t + 3, "rh", lambda q, s=yon(f, t): (-s * 7, -158, 0))
    S.hits.append((t, (0, -158, 0), 130, 24, 1))
    S.bw[t] = 9
    S.stops[t] = 4
    # yumruklar kayar, ikisi de yuze iner
    v = t + 8
    for f in (K, B):
        s = yon(f, t)
        kes(f, t + 2)
        f.k(v, x=-s * 70, lean=20, chest=12, neck=-6)
        f.k(v + 24, x=-s * 70)
    pB, pK = add(B.pose(v)["head"], (-22, 0, 0)), add(K.pose(v)["head"], (22, 4, 0))
    K.touch(v, v + 24, "rh", lambda q: pB, 3)
    B.k(v, rh=(-30, 20, 0), lh=(-34, -30, 0), lean=-10, chest=-14, neck=-24)
    B.k(v + 24, rh=(-26, 10, 0), lh=(-30, -36, 0), lean=-12, chest=-14, neck=-26)
    S.hits.append((v, (0, -168, 0), 80, 12, 1))
    S.bw[v] = 3
    S.stops[v] = 3

    def halka(dr, q, n):
        a = q - v
        if 0 < a < 26:                                          # yer boyunca kosan iki cizgi
            for g in (1, -1):
                dr.iz(g * (120 + a * 34), -20, 160, 4, 3, g, 7, 14, BLACK)
        cracks(dr, 0, a / 2, 13, 220, 9, BLACK, 8)
    S.efk.append(halka)
    # sessizlik; once beyaz dusero, siyah sendeler ama ayakta
    g = v + 30
    kes(B, g)
    xb = B.v("x", g)
    B.k(g + 10, rh=(6, -72, 0), lh=(10, -72, 0), lean=0, chest=2, neck=14, h=92)
    B.k(g + 22, h=94, neck=20)
    kes(B, g + 24)
    S.firlat(B, g + 24, 1, 30, 95, 12, 0)
    B.k(g + 26, lean=2, chest=4, neck=6, pitch=-14, rh=(-10, -70, 0), lh=(4, -72, 0), ra=(4, -96, 0), la=(16, -92, 0))
    kes(K, g + 6)
    K.k(g + 18, rh=(16, -66, 0), lh=(24, -60, 0), h=86, lean=18, chest=16, neck=4)
    K.k(g + 40, neck=16)
    x = K.v("x", g)
    kes(K, g + 48)
    K.k(g + 60, h=62, lean=26, chest=20, neck=20, x=x - 6)
    K.k(g + 74, h=90, lean=10, chest=12, neck=0, x=x - 10)
    K.k(g + 84, h=96, lean=2, chest=5, neck=-8, rh=(-8, -72, 0), lh=(12, -71, 0))
    S.cek = [(0, dict(x=0, s=.98)), (70, dict(kare=yakin(K, 1))), (94, dict(kare=yakin(B, 1))), (t0, dict(x=0, s=.98)), (v - 2, dict(x=0, s=1.5)), (v + 6, dict(x=0, s=1.0, zy=600)), (g, dict(max=1.4))]
    return S.kareler(g + 100), S.hata


def s11():
    """El uzatir... ve ikisi birden: SERIOUS PUNCH."""
    S = Sahne(-90, 200, seed=40)
    S.hiz = 23
    K, B = S.K, S.W
    B.k(0, x=130, h=9, pitch=-90, lean=2, chest=3, neck=8, rh=(6, 73, 0), lh=(-10, -72, 0), ra=(4, -99, 0), la=(20, -90, 0), air=1)
    t = yuru(K, 14, -52, 14, 40, lean=8, chest=9)
    t = rahat(K, t, 6, neck=18) + 8
    # el uzatir
    kes(K, t)
    K.k(t + 12, rh=(54, -52, 0), lean=18, chest=16, neck=6, h=90)
    kes(B, t + 14)
    B.k(t + 22, neck=40, chest=16)
    B.k(t + 36, neck=36)
    S.efk.append(("ustunde", t + 24, B, T_SORU, 20))
    e = S.kalk(B, t + 46)
    kes(B, t + 60)
    xb = B.v("x", t + 60)
    el = lambda q: (30 + 6 * smooth(t + 66, t + 90, q), -112 - 26 * smooth(t + 66, t + 90, q), 0)
    B.k(t + 66, h=14, pitch=-18, lean=26, chest=22, neck=-6, lh=(-8, -60, 0))
    B.k(t + 90, x=112, h=95, pitch=0, lean=5, chest=6, neck=0, lh=(10, -70, 0), air=0)
    B.k(t + 78, air=0, h=48)
    B.k(t + 72, "l", rf=(xb - 20, 0, 0), lf=(xb - 50, 0, 0))
    B.k(t + 90, rf=(136, 0, 0), lf=(xb - 50, 0, 0))
    K.k(t + 60, h=88, lean=24)
    K.k(t + 90, h=97, lean=4, chest=6, neck=0, x=-52)
    B.touch(t + 66, t + 128, "rh", el, 4)
    K.touch(t + 66, t + 128, "rh", el, 4)
    u = t + 98                                                  # tokalasma
    for q in range(3):
        for f in (K, B):
            f.k(u + q * 8, h=97)
            f.k(u + 4 + q * 8, h=93)
    v = u + 34
    for f in (K, B):
        kes(f, v)
        f.k(v + 8, rh=(6, -72, 0), lh=(10, -71, 0), h=97, lean=2, chest=4, neck=2)
    # birbirlerine bakarlar... yavasca gerilirler
    w = v + 28
    for f in (K, B):
        s = yon(f, w)
        kes(f, w)
        f.k(w + 6, neck=-8)
        f.k(w + 30, h=82, lean=-10, chest=-8, neck=12, rh=(-52, -14, 0), lh=(54, 0, 0))
        ayak(f, w + 10, w + 24, f.v("x", w) - s * 26, s, 40)
        f.k(w + 24, x=f.v("x", w) - s * 26)
        f.k(w + 44, h=80, rh=(-56, -10, 0))
    S.efk += [("bas", w + 26, K, T_SER, 1.15, 40), ("bas", w + 26, B, T_SER, 1.15, 40)]
    z = w + 50
    for f in (K, B):
        s = yon(f, w)
        kes(f, z - 4)
        f.k(z, "hit", rh=(78, 4, 0))
        f.k(z, lean=15, chest=9, neck=-8, x=-s * 97 + 30, h=88)
    S.hits.append((z, (30, -158, 0), 130, 0, 1))
    S.bw[z] = 3
    dolu(S, z, z + 150, BLACK)
    S.efk.append(lambda dr, t_, n: dr.fig_(T_COM, (365, 399), 3.005, BEYAZ) if z + 14 <= t_ < z + 150 else None)
    S.cek = [(0, dict(max=1.55)), (u - 6, dict(max=1.55)), (w + 6, dict(max=1.45))]
    return S.kareler(z + 150), S.hata


def klon():
    """Beyaz kopyalarini cikarir; siyah uc kopyayi tek tek yok eder."""
    S = Sahne(-20, 400, seed=41)
    K, B = S.K, S.W
    gard(K, 0, 1), rahat(B, 0, 1)
    kes(B, 6)
    B.k(14, rh=(36, 20, 0), lh=(40, 26, 0), lean=0)
    B.k(22, rh=(40, -4, 0), lh=(44, 2, 0))
    B.k(34, rh=(14, -34, 0), lh=(20, -38, 0))
    C = []
    for i, (x, s) in enumerate(((190, -1), (-230, 1), (-390, 1))):
        T = 24 + 8 * i
        c = Kisi(BEYAZ, None, x=x, yaw=0 if s > 0 else 180, h=91, lean=8, chest=9, neck=-3, tw=0, pitch=0, air=0, rh=(27, -18, 0), lh=(42, -8, 0),
               rf=(x - s * 25, 0, 0), lf=(x + s * 25, 0, 0), ra=(-20, -90, 0), la=(20, -90, 0))
        C.append(c)
        S.ek.append(c)
        S.gizli.append((c, 0, T + 2))
        S.efk.append(("dash", T, x, -100, BLU))
    S.efk.append(("ustunde", 34, K, T_SORU, 22))
    kes(K, 40)
    don(K, 50, -1)
    don(K, 60, 1)

    def bitir(c, L):
        S.gizli.append((c, L, 9999))
        S.efk.append(("dash", L, c.v("x", L), -30, BLU))
    a, b, c = C
    t = S.vur(a, K, 76, "kros", "blok", w=9)
    S.vur(b, K, t + 16, "itme", "yuz", w=9, it=30)
    t = S.seri(K, b, t + 24, [("kafa",), ("dirsek",), ("yuksek", (170, 130, 16), dict(agir=1))], 13)
    bitir(b, t + 26)
    kos(c, t - 10, K.v("x", t) - 150)
    t = S.vur(c, K, t + 18, "kroki", "egil", w=8, bos=1)
    t = S.seri(K, c, t, [("omuz",), ("alcak",), ("aparkat", (60, 300, 26), dict(agir=1))], 13)
    bitir(c, t + 24)
    kos(a, t - 8, K.v("x", t) + 160)
    S.vur(a, K, t + 18, "kros", "geri", w=8, bos=1)
    S.vur(a, K, t + 32, "cekic", "blok", w=8)
    t = S.seri(K, a, t + 34, [("jab",), ("tersel",), ("balta", "tepe"), ("cift", (230, 130, 18), dict(agir=1, w=10))], 13)
    S.bw[t] = 2
    bitir(a, t + 30)
    S.efk.append(("ustunde", t + 22, B, T_UNL, 20))
    kes(B, t + 20)
    gard(B, t + 20, 8, lean=-4, chest=-2)
    z = kos(K, t + 34, B.v("x", t) - 170)
    q = S.vur(K, B, z + 6, "kroki", "geri", bos=1, w=6)
    q = S.vur(B, K, q + 16, "karin")
    q = S.seri(K, B, q, [("kros",), ("itme", (120, 110, 14), dict(agir=1))], 15)
    S.cek = [(0, dict(x=0, s=.98)), (t - 60, dict(max=1.2)), (t + 32, dict(max=1.25))]
    return S.kareler(q + 34), S.hata


def kara():
    """Kraterden kalkar; siyah dash ile beyazin yaptigini ona yapar, bacagindan tutup yere vurur."""
    S = Sahne(130, -290, -1, 1, seed=42)
    K, B = S.K, S.W
    X = 130
    don(K, 1, -1)
    K.k(1, x=X, h=9, pitch=-90, lean=2, chest=3, neck=8, rh=(6, 73, 0), lh=(-10, -72, 0), ra=(4, -99, 0), la=(20, -90, 0), air=1)
    S.efk.append(("goz", 0, B, 118))
    e = S.kalk(K, 12)
    kes(K, e)
    K.k(e + 10, h=80, lean=14, chest=14, neck=10, rh=(-20, -62, 0), lh=(24, -64, 0))
    K.k(e + 40, h=86, lean=0, chest=-4, neck=-8, rh=(-26, -56, 0), lh=(28, -58, 0))

    def guc(dr, t, n):
        cracks(dr, X, 5, 13, 210, 4, BLACK, 9) if t < e + 46 else None
        if e + 6 <= t < e + 46:
            r = random.Random(n)
            for q in range(12):
                x, y = K.v("x", t) + r.uniform(-90, 90), -r.uniform(0, 170)
                dr.needle(dr.cam.scr((x, y, 0)), dr.cam.scr((x, y - r.uniform(50, 130), 0)), r.uniform(5, 13), BLACK, 6, 1, .4)
    S.efk.append(guc)
    kes(B, e)
    gard(B, e + 4, 8)
    S.efk.append(("ustunde", e + 24, B, T_UNL, 20))
    B.k(e + 26, lean=-4, chest=-2)
    t = S.isinlan(K, e + 50, -290 - 126, d=1)
    t = S.seri(K, B, t - 4, [("omuz",), ("dirsek",), ("alcak",)], 12)
    t = S.isinlan(K, t + 12, B.v("x", t + 12) + 130, d=-1)
    t = S.seri(K, B, t - 4, [("kafa",), ("tersel",), ("balta",), ("cekic",)], 12)
    t = S.isinlan(K, t + 14, B.v("x", t + 14) - 130, d=1)
    c1 = t - 2
    t = S.vur(K, B, t + 10, "supur", (60, 60, 9), w=8)
    # bacagindan tutar
    g = t + 26
    kes(K, g - 12)
    bx = B.v("x", g)
    kx = bx - 97 - 74
    K.k(g, x=kx, h=66, lean=40, chest=26, neck=-24)
    ayak(K, g - 12, g - 2, kx, 1, 40)
    kes(B, g)
    A = [(g, 0), (g + 8, 0)]
    q = g + 8
    for i in range(5):
        q += 9 if i > 1 else 11
        A.append((q, 180 if i % 2 == 0 else 0))
        S.hits.append((q, (kx + (-171 if i % 2 == 0 else 171), -6, 0), 80, 12, 1))
        S.efk.append(("toz", q, kx + (-150 if i % 2 == 0 else 150), 1))
        S.stops[q] = 1
        q += 5
        q += q % 2
        A.append((q, A[-1][1]))
        if A[-2][0] % 2:
            z = A[-2][0]
            A[-2] = (z + 1, A[-2][1])
            S.stops.pop(z)
            h_ = S.hits.pop()
            S.hits.append((z + 1, *h_[1:]))
            S.stops[z + 1] = 1
    son = q
    A.append((son + 10, 62))

    def aci(t_):
        for (a, u), (b, v) in zip(A, A[1:]):
            if t_ <= b:
                f = max(0, (t_ - a) / (b - a))
                return u + (v - u) * (f * f if v in (0, 180) else f)
        return A[-1][1]
    el = lambda t_: (kx + 74 * math.cos(math.radians(aci(t_))), -(14 + 176 * math.sin(math.radians(aci(t_)))), 0)
    fb = yon(B, g)
    B.k(g, air=1)
    for t_ in range(g, son + 11):
        th = math.radians(aci(t_))
        p = el(t_)
        B.k(t_, "l", x=p[0] + 97 * math.cos(th), h=max(11, -p[1] + 97 * math.sin(th)), pitch=fb * (90 - math.degrees(th)))
    B.k(g + 6, ra=(0, -98, 0), la=(18, -88, 0), rh=(10, 70, 0), lh=(30, 60, 0), lean=0, chest=0, neck=0)
    for (a, u), (b, v) in zip(A[1:], A[2:]):
        s = 1 if v == 0 else -1
        if u != v:
            m_ = (a + b) // 2
            K.k(m_, h=92, lean=0, chest=-4, neck=0)
            if v in (0, 180):
                y = K.v("yaw", m_ - 1)
                K.k(m_ - .5, "l", yaw=y)
                K.k(m_, "l", yaw=0 if s > 0 else 180)
                K.k(b, h=66, lean=40, chest=26, neck=-24)
        else:
            K.k(b, h=66, lean=40, chest=26, neck=-24)
    for l in ("rh", "lh"):
        K.touch(g, son + 9, l, el, 3)
    r0 = son + 10
    kes(K, r0 + 1)
    kes(B, r0)
    don(K, r0, 1)
    K.k(r0 + 6, h=88, lean=16, chest=12, neck=-8, rh=(70, 10, 0), lh=(66, 20, 0))
    x0 = B.v("x", r0)
    yay(B, r0, r0 + 22, x0 + 330, 13, B.v("h", r0) + 60)
    p = B.v("pitch", r0)
    B.k(r0 + 10, lean=10, chest=10, neck=10, rh=(40, 40, 0), lh=(50, 20, 0), ra=(20, -90, 0), la=(40, -76, 0))
    kes_y = 180 if yon(B, r0) > 0 else 0
    # sola bakarken geriye duser
    if yon(B, r0) > 0:
        B.k(r0 + .5, "l", yaw=0)
        B.k(r0 + 1, "l", yaw=180, pitch=-p)
        p = -p
    B.k(r0 + 1, "l", pitch=p)
    tb = round((-90 - p) / 360) * 360
    S.yere(B, r0 + 22, x0 + 330, 1, 60, 0)
    S.stops[r0] = 1
    rahat(K, r0 + 16, 10)
    K.k(r0 + 36, rh=(30, -50, 0), lh=(34, -50, 0))
    K.k(r0 + 40, rh=(34, -44, 0), lh=(28, -54, 0))
    K.k(r0 + 44, rh=(28, -54, 0), lh=(34, -44, 0))
    K.k(r0 + 48, rh=(34, -44, 0), lh=(28, -54, 0))
    K.k(r0 + 56, rh=(-10, -72, 0), lh=(12, -71, 0))
    S.cek = [(0, dict(zy=560, max=1.0, min=1.0)), (e + 2, dict(zy=560, kim="K", max=1.6)), (e + 24, dict(kim="W", max=1.9)), (e + 46, dict(max=1.2)), (c1, dict(max=1.4)), (g - 2, dict(max=1.15)), (r0, dict(max=1.0))]
    return S.kareler(r0 + 62), S.hata


def hizli():
    """Hizli takas: her vurus bloklanir, aralar kisalir."""
    S = Sahne(-300, 300, seed=43)
    K, B = S.K, S.W
    gard(K, 0, 1), gard(B, 0, 1)
    t1, t2 = kos(K, 6, -80), kos(B, 6, 80)
    t = max(t1, t2)
    L = "K:kros B:kros K:karin B:jab K:jab B:karin2 K:kroki! B:kroki! K:yuksek B:kros K:jab B:jab K:kros B:donen K:dirsek B:tersel K:alcak B:kroki! K:balta B:jab K:tersel B:dirsek K:karin B:alcak K:cift B:kros".split()
    m = 0
    for i, q in enumerate(L):
        kim, tur = q.split(":")
        a, d = (K, B) if kim == "K" else (B, K)
        bos = tur.endswith("!")
        tur = tur.strip("!")
        ara = (12 if i < 8 else 10 if i < 16 else 8) + (6 if tur in ("yuksek", "donen") else 0) + (4 if i and L[i - 1].endswith(("!", "yuksek", "donen")) else 0)
        t += ara
        if bos:
            S.vur(a, d, t, tur, "egil" if i % 4 else "geri", w=6, bos=1)
        else:
            S.vur(a, d, t, tur, "blok", w=6, it=8)
            S.stops[t] = 0
        if i == 15:
            m = t + 8
    c = t + 6
    # ustunden takla, arkadan vurus
    x = B.v("x", t)
    z = zipla(K, t + 10, 20, x + 170, 230, 1)
    don(K, z - 6, -1)
    don(B, z - 4, 1)
    t = S.vur(K, B, z + 10, "kros", "blok", it=10)
    t = S.vur(B, K, t + 14, "supur", "yok", w=8, bos=1)
    zipla(K, t - 8, 14, K.v("x", t), 170)
    t = S.vur(B, K, t + 24, "kroki", "geri", bos=1)
    t = S.vur(K, B, t + 14, "itme", "blok", it=60)
    t = S.isinlan(K, t + 22, B.v("x", t + 22) - 180, d=1) + 4   # yine sola gecer
    don(B, t, -1)
    gard(B, t, 6), gard(K, t, 6)
    t += 14
    S.cek = [(0, dict(max=1.4)), (30, dict(max=1.6)), (m, dict(max=1.6)), (c, dict(max=1.3))]
    return S.kareler(t + 4), S.hata


def mola():
    """Mola: oturup mavi topla oynarlar; biri fazla sert atar."""
    S = Sahne(-190, 190, seed=44)
    S.hiz = 23
    K, B = S.K, S.W
    otr = dict(h=13, pitch=-20, lean=16, chest=18, neck=16, rh=(-22, -52, 0), lh=(34, -34, 0))
    for f in (K, B):
        s, x = yon(f, 0), f.v("x", 0)
        f.k(0, h=9, pitch=-90, lean=2, chest=3, neck=8, rh=(6, 73, 0), lh=(-10, -72, 0), ra=(4, -99, 0), la=(20, -90, 0), air=1)
        d = 10 if f is K else 30
        f.k(d, h=9, pitch=-90, lean=2, chest=3, neck=8, rh=(6, 73, 0), lh=(-10, -72, 0), ra=(4, -99, 0), la=(20, -90, 0))
        f.k(d + 5, neck=36)
        f.k(d + 18, **otr)
        f.k(d + 18, ra=(58, -34, 0), la=(70, -22, 0))
        f.k(d + 18, rf=(x + s * 56, 0, 0), lf=(x + s * 74, 0, 0), air=1)
        f.k(d + 22, air=0)
    for f, d in ((K, 64), (B, 72)):
        f.k(d, neck=16)
        f.k(d + 6, neck=-10)
        f.k(d + 24, neck=-10)
    # beyaz kucuk bir top yapar
    B.k(96, lh=(34, -34, 0))
    B.k(104, lh=(44, 0, 0), neck=0)
    S.efk.append(("ustunde", 106, K, T_SORU, 18))
    P = [(126, B, 18), (148, K, 18), (168, B, 18), (186, K, 18), (202, B, 18), (218, K, 18), (234, B, 18)]
    for t, f, _ in P:
        o = K if f is B else B
        f.k(t - 7, lh=(16, 12, 0), lean=10, neck=0)
        f.k(t, "hit", lh=(66, 6, 0))
        f.k(t, lean=20)
        f.k(t + 7, lh=(44, -12, 0), lean=16)
        o.k(t + 5, lh=(48, -4, 0))
        o.k(t + 12, lh=(48, 0, 0))
    son = 270
    B.k(son - 22, lh=(14, 20, 0), lean=8)
    B.k(son - 6, lh=(4, 34, 0), lean=0, chest=8)

    def yer(t):
        f = B
        if t < 126:
            return add(B.pose(t)["hl"], (0, -22, 0))
        for i, (u, f, _) in enumerate(P):
            o = K if f is B else B
            n = P[i + 1][0] if i + 1 < len(P) else 246
            if u <= t < n:
                if t < u + 12:
                    a, b, w = add(f.pose(u)["hl"], (0, -20, 0)), add(o.pose(u + 12)["hl"], (0, -20, 0)), (t - u) / 12
                    p = lerp(a, b, w)
                    return (p[0], p[1] - 70 * math.sin(math.pi * w), 0)
                return add(o.pose(t)["hl"], (0, -20, 0))
        return None
    # siyah topu geri atar: son tur beyazda buyur
    K.k(239, lh=(48, 0, 0))
    K.k(246, "hit", lh=(66, 6, 0))
    v = 246

    def yer2(t):
        if t < v:
            return yer(t)
        if t < v + 6:
            return lerp(add(K.pose(v)["hl"], (0, -20, 0)), add(B.pose(v + 6)["hl"], (0, -20, 0)), (t - v) / 6)
        if t < son:
            return add(B.pose(t)["hl"], (0, -18 - 40 * smooth(v + 6, son - 6, t), 0))
        return lerp(add(B.pose(son - 1)["hl"], (0, -58, 0)), add(K.pose(son)["head"], (10, 0, 0)), (t - son) / 6)
    B.k(son, "hit", lh=(70, -4, 0))
    B.k(son, lean=26)
    top_(S, 98, son + 6, yer2, lambda t: 17 * smooth(98, 106, t) + 36 * smooth(v + 8, son - 8, t))
    S.efk.append(("ustunde", son - 14, K, T_UNL, 18))
    q = son + 6
    S.hits.append((q, add(K.pose(q)["head"], (12, 0, 0)), 90, 16, 1))
    S.bw[q] = 3
    S.stops[q] = 1
    S.firlat(K, q, -1, 90, 90, 14, 40)
    # beyaz gulerek geriye duser
    B.k(q + 10, neck=-16, chest=6, lean=8)
    for i in range(4):
        B.k(q + 14 + i * 6, neck=-20, chest=2)
        B.k(q + 17 + i * 6, neck=-8, chest=8)
    B.hold(q + 38, "air", "h", "pitch")
    B.k(q + 40, air=1, ra=(58, -34, 0), la=(70, -22, 0))
    B.k(q + 50, h=9, pitch=-90, lean=2, chest=3, neck=8, rh=(6, 73, 0), lh=(-10, -72, 0), ra=(4, -99, 0), la=(20, -90, 0))
    S.cek = [(0, dict(max=1.4)), (60, dict(max=1.7)), (q - 4, dict(max=1.4))]
    return S.kareler(q + 60), S.hata


def kovala():
    """Beyaz kacar, geriye top atar; siyah atlar, kayar, dash atar, ucan tekme."""
    S = Sahne(-210, 210, seed=45)
    K, B = S.K, S.W
    v = 62 / 5
    don(B, 1, 1)
    kos(B, 2, 210 + 62 * 46)
    t = kos(K, 2, -210 + 62 * 8)

    def at(t0, n, hed, r=30):
        B.k(t0 - 5, rh=(-20, 10, 0))
        B.k(t0, "hit", rh=(-72, 6, 0))
        B.k(t0 + 5, rh=(-50, -30, 0))
        el = lambda q: add(B.pose(q)["hr"], (-r, 0, 0))
        p0 = el(t0)
        top_(S, t0 - 9, t0 + n + 6, lambda q: el(q) if q <= t0 else (p0[0] + (hed[0] - p0[0]) * (q - t0) / n, p0[1] + (hed[1] - p0[1]) * (q - t0) / n, 0), lambda q: r * min(1, (q - t0 + 10) / 9))
    # 1: ustunden takla
    x = K.v("x", t)
    z = zipla(K, t, 20, x + v * 24, 230, 1)
    at(t + 4, 10, (x + v * 12, -46))
    kes(K, z - 6)
    t = kos(K, z - 6, x + v * 24 + 62 * 6)
    # 2: altindan kayar
    x = K.v("x", t)
    kes(K, t)
    for q in range(0, 27):
        xx = x + v * 1.05 * q
        K.k(t + q, "l", x=xx)
        if 4 <= q <= 21:
            K.k(t + q, "l", rf=(xx + 84, 0, 0), lf=(xx + 52, 0, 0))
    K.k(t + 5, h=24, lean=-42, chest=-10, neck=30, rh=(-30, -40, 0), lh=(40, -10, 0))
    K.k(t + 20, h=24, lean=-40)
    K.k(t + 26, h=86, lean=18, chest=10, neck=-12, rh=(-30, -40, 0), lh=(30, -34, 0))
    S.efk.append(lambda dr, q, n, a=t: dr.scuff(K.v("x", q) + 40, q, 4, -1, size=1.4) if a + 4 <= q < a + 21 else None)
    at(t + 2, 11, (x + v * 13, -104))
    t = kos(K, t + 26, x + v * 1.05 * 26 + 62 * 6)
    # 3: uc top; dash ile iceri
    x = K.v("x", t)
    for i in range(3):
        at(t - 12 + 8 * i, 9, (x + v * (8 * i - 4) + 30, (-50, -60, -230)[i]), 24)
    S.isinlan(K, t - 8, K.v("x", t - 8) + 150)
    S.isinlan(K, t - 0, K.v("x", t - 0) + 130)
    t = kos(K, t + 3, K.v("x", t + 3) + 62 * 7)
    # ucan tekme
    kes(K, t)
    T = t + 20
    bx = B.v("x", T)
    K.k(t + 4, h=60, lean=26, chest=16, neck=-16, rh=(-34, -40, 0), lh=(-26, -46, 0))
    K.k(t + 4.5, air=0)
    K.k(t + 6, air=1, ra=(-10, -90, 0), la=(6, -90, 0))
    yay(K, t + 5, T, bx - 104, 128, 200)
    K.k(t + 13, ra=(30, -44, 0), la=(-10, -70, 0), lean=0, chest=4, neck=4, rh=(-20, -40, 0), lh=(34, -10, 0))
    K.k(T, "hit", ra=(98, -8, 0))
    K.k(T, lean=-26, chest=-8, neck=22, la=(10, -56, 0))
    don(B, T, -1)
    S.hits.append((T, (bx - 14, -124, 0), 90, 16, 1))
    S.bw[T] = 3
    S.stops[T] = 2
    S.firlat(B, T, 1, 330, 150, 20, 90, 1)
    yay(K, T, T + 14, bx - 60, 66, 132)
    K.k(T + 8, ra=(20, -70, 0), lean=6)
    e = in_(K, T + 14, bx - 60, 1, 66)

    def yer(dr, q, n):
        """Zeminin altinda kisa cizgiler: hiz okunsun."""
        c = dr.cam.C[0]
        r = random.Random(1)
        for i in range(60):
            x, L, y = -700 + i * 90 + r.uniform(-20, 20), r.uniform(20, 60), r.uniform(26, 72)
            if abs(x - c) < 800:
                dr.seg((x, y, 0), (x + L, y, 0), 4, BLACK)
    S.arka_.append(yer)
    orta = lambda q: (K.v("x", q) + B.v("x", q)) / 2
    xs = [sum(orta(max(0, min(T, q + j))) for j in range(-12, 13, 3)) / 9 for q in range(0, T + 2)]
    ara_ = lambda q: xs[min(int(q), T)] + (q - int(q)) * (xs[min(int(q) + 1, T)] - xs[min(int(q), T)])
    yol = lambda q: (ara_(q) + (250 * smooth(T, T + 20, q)), -(630 - H / 2) / 1.05, 1.05)
    S.cek = [(0, dict(zy=630, yol=yol))]
    return S.kareler(e + 22), S.hata
