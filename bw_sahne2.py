"""Black vs White 2 – 15 fps / 10 dakika surumu icin eklenen sahneler: her biri ayri bir fikir."""
from bw_sahne import *  # noqa: F401,F403
from bw_sahne import top_
from bw import BEYAZ, BLU, B_, G_, S_, T_SORU, T_UNL, T_COM, GR


def koy(f, t, x, d=None, **kw):
    """Goze gorunmeden yer degistir (karanlik, kesme, ekran disi)."""
    kes(f, t)
    dx = x - f.v("x", t)
    P = {n: f.vec(n, t) for n in ("rf", "lf")}
    f.k(t + .5, "l", **{"x": x, **{n: (p[0] + dx, p[1], 0) for n, p in P.items()}, **kw})
    if d:
        don(f, t + 1, d)
    return t + 1


def hop(f, t, n, x1, z1, tepe=170, tur=0):
    """Baska yukseklige sicrar."""
    z0 = f.v("zem", t)
    e = zipla(f, t, n, x1, tepe, tur)
    f.k(t + 5, "l", zem=z0)
    f.k(t + 4 + n, "l", zem=z1)
    return e


def carp(S, t, p, z=70, amp=10, s=1, bw=0, stop=1):
    S.hits.append((t, (*p[:2], 0), z, amp, s))
    if bw:
        S.bw[t] = bw
    if stop:
        S.stops[t] = stop


def ust(S, t, f, tip, n=18):
    S.efk.append(("ustunde", t, f, tip, n))


def bas(k, w, seed):
    S = Sahne(k, w, seed=seed)
    gard(S.K, 0, 1), gard(S.W, 0, 1)
    return S, S.K, S.W


def karanlik():
    """Isigi kapatinca siyah gorunmez, acinca (beyaz zemin) beyaz gorunmez olur."""
    S, K, B = bas(-170, 190, 3)
    S.hiz = 26
    ip = lambda t: -300 + (26 if 20 <= t < 26 or 330 <= t < 336 else 0)
    S.efk.append(lambda dr, t, n: (dr.seg((-120, -1200, 0), (-120, ip(t), 0), 3, dr.mk), dr.seg((-120, ip(t), 0), (-119.9, ip(t), 0), 14, dr.mk)) if t < 470 else None)
    S.koyu = lambda t: S_ if 24 <= t < 334 else B_ if 334 <= t < 520 else None
    K.k(8, neck=-20)
    zipla(K, 8, 14, -140, 190)
    K.k(17, rh=(26, 72, 0))
    K.k(22, rh=(26, 72, 0))
    ust(S, 34, B, T_SORU, 20)
    t = 44
    for q, d in ((44, 1), (56, -1)):
        don(B, q, d)
        B.k(q + 4, neck=-8, lean=10)
    # gorunmeyen vuruslar
    for q, d, tur in ((72, -1, "kros"), (92, 1, "karin"), (112, -1, "alcak"), (130, 1, "dirsek")):
        koy(K, q - 14, B.v("x", q - 14) + d * 170, -d)
        S.vur(K, B, q, tur, w=8)
    koy(K, 140, -330, 1)
    # bosluga savurur
    for q, uz, d in ((158, "rh", -1), (172, "lh", 1), (186, "rh", -1)):
        kes(B, q - 8)
        don(B, q - 7, d)
        B.k(q - 3, lean=-4, **{uz: (-20, -20, 0)})
        B.k(q, "hit", **{uz: (76, 4, 0)})
        B.k(q, lean=20, chest=10, neck=-8)
    gard(B, 196, 8)
    # isik yapar: topun onunde siyahin silueti
    B.k(214, lh=(50, 10, 0))
    koy(K, 206, B.v("x", 206) - 118, 1)
    top_(S, 210, 262, lambda t: (B.v("x", 210) - 104, -146, 0), lambda t: 92 * smooth(210, 224, t), on=0)
    K.k(224, neck=14)
    ust(S, 232, B, T_UNL, 20)
    S.vur(B, K, 260, "kros", (260, 130, 20), w=8, agir=1)
    # beyaz ipe yuruyup isigi acar: bembeyaz
    don(B, 286, -1)
    kes(B, 288)
    b = B.v("x", 288)
    kos(B, 288, -20)
    zipla(B, 316, 16, -86, 190)
    B.k(327, rh=(26, 72, 0))
    B.k(332, rh=(26, 72, 0))
    koy(K, 300, 130, -1, pitch=0, air=0, h=88, lean=8, chest=8, neck=-4, rf=(155, 0, 0), lf=(105, 0, 0))
    gard(K, 304, 6, 130)
    ust(S, 344, K, T_SORU, 18)
    for q, d, tur in ((368, -1, "tersel"), (386, 1, "diz"), (402, -1, "kafa")):
        koy(B, q - 13, K.v("x", q - 13) + d * 170, -d)
        S.vur(B, K, q, tur, "karin" if tur == "diz" else "", w=8)
    # siyah cizme gibi murekkep sicratir: beyaz gorunur
    kes(K, 412)
    d = 1 if B.v("x", 412) > K.v("x", 412) else -1
    don(K, 413, d)
    K.k(420, rh=(-30, -40, 0), h=80, lean=-6)
    K.k(426, "hit", rh=(74, 10, 0))
    r = random.Random(4)
    L = [(r.choice(("head", "chest", "belly", "hip", "kr", "kl", "er", "el")), r.uniform(-9, 9), r.uniform(-9, 9), r.uniform(8, 20)) for _ in range(34)]

    def leke(dr, t, n):
        if 426 <= t < 434:
            for j in range(14):
                u = (t - 426) / 8
                x0, x1 = K.v("x", 426) + d * 70, B.v("x", 426)
                dr.top((x0 + (x1 - x0) * u + (j % 5) * 9, -150 + (j * 37 % 90) - 45, 0), 5 + j % 4, BLACK)
        if 434 <= t < 520:
            R = B.pose(t)
            for j, a, b, w in L:
                dr.top(add(R[j], (a, b, 0)), w / 2, BLACK)
    S.efk.append(leke)
    ust(S, 436, B, T_UNL, 14)
    t = S.seri(K, B, 440, [("omuz",), ("balta",), ("cift", (240, 120, 18), dict(agir=1))], 16)
    S.bw[t] = 2
    S.efk.append(lambda dr, q, n: dr.seg((-120, min(0, -1200 + (q - 470) * 60), 0), (-60, min(-4, -900 + (q - 470) * 60), 0), 4, dr.mk) if 470 <= q else None)
    S.cek = [(0, dict(x=-10, s=1.35)), (140, dict(x=0, s=1.2)), (276, dict(x=0, s=1.1)), (344, dict(max=1.3))]
    return S.kareler(530), S.hata


def dev():
    """Beyaz dev olur."""
    S, K, B = bas(-300, 250, 4)
    S.hiz = 27
    kes(B, 6)
    B.k(14, h=80, lean=20, chest=20, neck=10, rh=(10, -50, 0), lh=(16, -46, 0))
    for i, (t, k) in enumerate(((18, 1), (22, 1.6), (28, 1.5), (32, 2.4), (38, 2.25), (42, 3.4))):
        B.k(t, olc=k)
    B.k(44, h=96, lean=-2, chest=-6, neck=-6, rh=(-30, -40, 0), lh=(36, -40, 0))
    ust(S, 34, K, T_UNL, 20)
    kes(K, 30)
    K.k(40, neck=-34, lean=-4)
    x = 250
    o = 3.4

    ay = {"rf": x + 25 * o, "lf": x - 25 * o}                 # ayaklarin ekrandaki yeri

    def bas_(t, X, ft, y1=0.0):
        """X'e basar; govde pesinden gelir."""
        x0, x1 = B.v("x", t - 14), X + 60 * o
        ob = "lf" if ft == "rf" else "rf"
        Xf, Xs = ay[ft], ay[ob]
        for q in range(t - 14, t + 5):
            u = smooth(t - 14, t, q)
            xx = x0 + (x1 - x0) * u
            yy = -62 * math.sin(math.pi * min(1, ((q - t + 14) / 14)) ** 1.6) + y1 * u
            B.k(q, "l", x=xx, **{ob: (xx + (Xs - xx) / o, 0, 0), ft: (xx + (Xf + (X - Xf) * u - xx) / o, yy, 0)})
        B.k(t - 7, h=88, lean=-8)
        B.k(t, h=74, lean=8)
        ay[ft] = X
        carp(S, t, (X, y1 * o), 90, 16)
        S.efk.append(("toz", t, X, 1))
        return x1
    kos(K, 48, -70)
    zipla(K, 60, 12, -250, 150, -1)
    bas_(74, -70, "rf")
    zipla(K, 92, 14, -60, 150, 1)
    bas_(106, -250, "lf")
    don(K, 116, 1)
    gard(K, 118, 5)
    kos(K, 122, -300) if 0 else None
    # ucuncu: siyah altinda tutar
    t0 = 146
    koyx = -60
    zipla(K, 122, 14, -330, 200, -1)
    x = bas_(t0, -330, "rf", -46)
    X = -330
    K.k(t0 - 2, rh=(6, 74, 0), lh=(14, 74, 0), h=92, lean=0, chest=0, neck=4)
    K.k(t0 + 6, h=60, lean=6, rh=(6, 70, 0), lh=(14, 70, 0))
    K.k(t0 + 34, h=54, rh=(6, 68, 0), lh=(14, 68, 0))
    d = (X - x) / o
    B.k(t0 + 6, rf=(x + d, -36, 0)), B.k(t0 + 34, rf=(x + d, -33, 0), lean=12, h=72)
    K.k(t0 + 42, h=98, rh=(6, 76, 0))
    B.k(t0 + 44, rf=(x + d + 6, -72, 0), lean=-20, chest=-10, h=84)
    B.k(t0 + 58, rf=(x + 24, 0, 0), lean=-6, h=90)
    B.k(t0 + 66, lean=2, h=90)
    # tirmanir: diz -> omuz
    kes(K, 200)
    t = kos(K, 202, x - 190)
    t = hop(K, t, 10, B.pose(226)["kl"][0], -B.pose(226)["kl"][1], 150)
    hs = B.pose(t)["chest"]
    t = hop(K, t - 5, 13, hs[0] - 24, -hs[1] + 10, 200, 1)
    hd = B.pose(t)["head"]
    don(K, t, 1)
    kes(K, t)
    for i in range(7):
        q = t + 6 + i * 6
        uz, ob = ("rh", "lh") if i % 2 == 0 else ("lh", "rh")
        K.k(q - 3, **{uz: (-14, -20, 0)}, lean=2)
        K.k(q, "hit", **{uz: (74, 4, 0)})
        K.k(q, lean=16, **{ob: (20, -30, 0)})
        q += q % 2
        carp(S, q, (hd[0] - 60, hd[1] + 6), 44, 4, stop=0)
        B.k(q, neck=-4)
        B.k(q + 2, neck=8)
    t = t + 50
    t += t % 2
    # beyaz kendine vurur
    B.k(t - 14, rh=(-34, 0, 0))
    B.k(t, "hit", rh=(12, 18, 0))
    kes(K, t - 8)
    e = hop(K, t - 9, 26, x - 330, 0, 260, -1)
    carp(S, t, (hd[0] - 30, hd[1]), 140, 18, -1, bw=3, stop=2)
    B.k(t + 6, neck=-30, lean=-16, rh=(40, -20, 0))
    ust(S, t + 12, B, T_SORU, 12)
    for q, k in ((t + 10, 3.4), (t + 16, 2.4), (t + 20, 2.7), (t + 26, 1.5), (t + 30, 1.7), (t + 34, 1)):
        B.k(q, olc=k)
    gard(B, t + 34, 6)
    z = kos(K, max(e, t + 36), x - 150)
    z = S.seri(K, B, z - 4, [("kafa",), ("aparkat", (110, 190, 22), dict(agir=1))], 14)
    S.cek = [(0, dict(x=0, s=.98)), (20, dict(x=-20, s=.86)), (200, dict(x=-40, s=.92)), (t + 22, dict(max=1.2))]
    return S.kareler(z + 34), S.hata


def blok():
    """Tepelerine bloklar yagar; ustlerine sicrayip kulenin tepesinde dovusurler."""
    S, K, B = bas(-92, 92, 5)
    A = 96
    r = random.Random(8)
    L = []                                                      # (inis, sutun, sira, renk)
    t = 20
    sir = [(0, -1, 2, -2, 1), (1, -2, 0, 2, -1), (-1, 1, 0, -2, 2), (0, 2, -1, 1, -2)]
    J = []
    for s_, R_ in enumerate(sir):
        T0 = t + 14
        for i, c in enumerate(R_):
            L.append((T0 + 2 * i, c, s_, (BLU, BEYAZ, (0x50, 0x50, 0x58), BLACK, (0x90, 0x90, 0x9A))[(c + s_ * 2) % 5]))
        J.append(T0)
        kx, bx_ = K.v("x", t), B.v("x", t)
        for f, u in ((K, 0), (B, 1)):                           # inerken sicrayip ustune basarlar
            don(f, t, 1 if (kx < bx_) == (f is K) else -1)
            hop(f, t, 18 + u, (-1 if (kx < bx_) == (f is K) else 1) * (92 if s_ % 2 else 80), A * (s_ + 1), 250, (1, 0, -1, 0)[s_] if u == s_ % 2 else 0)
        t += 34
        kw = [[("K", "tersel", "blok"), ("B", "alcak", ""), ("K", "omuz", "")], [("B", "cift", "blok"), ("K", "dirsek", ""), ("B", "kroki", "!")],
              [("K", "balta", "blok"), ("B", "karin", ""), ("K", "kafa", "")], [("B", "dirsek", "blok"), ("K", "karin2", ""), ("B", "yuksek", "blok"), ("K", "kros", "")]][s_]
        for kim, tur, tep in kw:
            a, d = (K, B) if kim == "K" else (B, K)
            t += 12
            t += t % 2
            S.vur(a, d, t, tur, "egil" if tep == "!" else tep, w=7, bos=tep == "!", it=10)
        t += 12
    # kule yikilir
    Y = t + 6
    kes(K, t - 2)
    K.k(t + 3, rf=(K.v("x", t) + 10, -60, 0), h=97)
    K.k(Y, "hit", rf=(K.v("x", t) + 10, 0, 0))
    Y += Y % 2
    carp(S, Y, (0, -A * 4), 100, 16, bw=2)
    z = A * 4

    def ciz(dr, t, n):
        for i, (T, c, s_, col) in enumerate(L):
            y = A * s_ + max(0, (T - t) * 46)
            if y > 1500:
                continue
            x, an = c * A, 0
            if t > Y:
                a = t - Y
                q = random.Random(i)
                y = y + (q.uniform(4, 14) * a - .9 * a * a)
                if y < -300:
                    continue
                b = a
                x += (c + q.uniform(-.8, .8)) * 5 * b
                an = q.uniform(-.12, .12) * b
            h = A / 2 - 2
            P = [(x + h * u * math.cos(an) - h * v * math.sin(an), -(y + A / 2) + 8 + h * u * math.sin(an) + h * v * math.cos(an), 0) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            from sade import cokgen
            cokgen(dr, [dr.cam.scr(p) for p in P], col, BLACK, 5)
    S.arka_.append(ciz)
    for f, x1, tur in ((K, -250, -1), (B, 230, 0)):
        kes(f, Y)
        f.k(Y + 26, "l", zem=0)
        f.k(Y, air=0)
        f.k(Y + 1, air=1, ra=(-20, -80, 0), la=(30, -70, 0), rh=(-30, 60, 0), lh=(40, 60, 0), lean=-6)
        yay(f, Y, Y + 26, x1, 70, 140)
        in_(f, Y + 26, x1, yon(f, Y))
    # son blok beyazin kafasina
    ust(S, Y + 44, B, T_SORU, 14)
    q = Y + 62
    L.append((q, 2.4, 0, BLU))
    S.arka_.append(lambda dr, t, n: None)
    kes(B, Y + 40)
    B.k(Y + 48, neck=-30)
    carp(S, q, (230, -20), 110, 16, 1, bw=2)
    B.k(q - 3, h=90)
    B.k(q, h=26, lean=40, chest=30, neck=30, rh=(20, -50, 0), lh=(30, -50, 0))
    L2 = L[-1]
    kes(K, q + 8)
    K.k(q + 14, rh=(24, -30, 0), lh=(30, -26, 0), neck=8, lean=-2)
    S.cek = [(0, dict(x=0, s=1, zy=690)), (J[1] - 14, dict(x=0, s=1, y=-330)), (J[2] - 14, dict(x=0, s=1, y=-430)), (J[3] - 14, dict(x=0, s=1, y=-530)), (Y + 4, dict(x=0, s=.9, zy=690))]
    # yikimdan sonra inen blok hesabi: son blok kendi zamaninda duser
    L.pop()

    def son(dr, t, n):
        if t > Y:
            from sade import cokgen
            y = max(0, (q - t) * 46)
            P = [(230 + u * 46, -(y + 48) + 8 + v * 46 - (0 if t < q else 0), 0) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            cokgen(dr, [dr.cam.scr(p) for p in P], BLU, BLACK, 5)
    S.efk.append(son)
    return S.kareler(q + 30), S.hata


def egim():
    """Ekran egilir, kayarlar; sonunda ters doner ve ikisi goge duser."""
    S, K, B = bas(-150, 150, 6)
    A = [(0, 0), (16, 0), (30, 22), (86, 22), (104, -26), (160, -26), (180, 34), (236, 34), (262, 0), (300, 0), (330, 180), (400, 180)]
    ro = lambda t: curve_(A, t)
    kes(B, 4)
    B.k(12, rf=(180, -60, 0), h=96)
    B.k(16, "hit", rf=(180, 0, 0))
    carp(S, 16, (180, 0), 80, 14)

    def kay(t0, t1, d, lean):
        for f in (K, B):
            kes(f, t0)
            x = f.v("x", t0)
            s = yon(f, t0)
            f.k(t0 + 5, h=62, lean=lean * -s * d, chest=6, neck=0, rh=(-40, 20, 0), lh=(50, 30, 0))
            for q in range(t0, t1 + 1, 2):
                xx = x + d * 170 * smooth(t0, t1, q)
                f.k(q, "l", x=xx, rf=(xx - s * 34, 0, 0), lf=(xx + s * 34, 0, 0))
    kay(18, 40, 1, 24)
    t = S.seri(K, B, 40, [("dirsek", "blok"), ("alcak",)], 14)
    t = S.vur(B, K, t + 14, "omuz", w=7)
    kay(92, 114, -1, 24)
    t = S.seri(B, K, 114, [("balta", "blok"), ("tersel",)], 14)
    t = S.vur(K, B, t + 14, "cift", w=7, it=20)
    kay(168, 192, 1, 30)
    t = S.vur(K, B, 206, "kafa", w=7)
    t = S.vur(B, K, t + 14, "diz", "karin", w=7)
    gard(K, 244, 10, K.v("x", 244) - 50), gard(B, 244, 10, B.v("x", 244) + 50)
    ust(S, 268, K, T_SORU, 26), ust(S, 268, B, T_SORU, 26)
    kes(K, 270), kes(B, 270)
    K.k(278, neck=-24), B.k(280, neck=-26)
    # ters: ayaklari yerden kopar
    for f, d in ((K, 0), (B, 5)):
        T = 326 + d
        kes(f, T)
        x, s = f.v("x", T), yon(f, T)
        f.k(T, air=0)
        f.k(T + 1, air=1, ra=(-20, -92, 0), la=(26, -90, 0))
        for q in range(0, 60, 2):
            f.k(T + q, "l", h=f.v("h", T) + .55 * q * q)
        f.k(T + 10, rh=(-40, 50, 0), lh=(50, 50, 0), pitch=-20, lean=-10)
        f.k(T + 30, pitch=-150, rh=(-50, 20, 0), lh=(40, 60, 0), ra=(-40, -70, 0), la=(40, -80, 0))

    def yer(dr, t, n):
        for i in range(-24, 24):
            dr.seg((i * 60, 12, 0), (i * 60 - 30, 52, 0), 4, BLACK)
    S.arka_.append(yer)
    ort = lambda t: (K.v("x", t) + B.v("x", t)) / 2
    m = [sum(ort(max(0, min(326, q + j))) for j in range(-14, 15, 4)) / 8 for q in range(0, 420)]
    S.cek = [(0, dict(zy=0, yol=lambda t: (m[int(t)] + (t - int(t)) * (m[int(t) + 1] - m[int(t)]), -110, 1.15, ro(t))))]
    return S.kareler(372), S.hata


def curve_(A, t):
    from deneme import curve
    return curve([(a, b, "m") for a, b in A], t)


def dusus():
    """Serbest dusus: bulutlarin arasindan gecerken dovusurler; siyah beyazi sorf tahtasi yapar."""
    S, K, B = bas(-120, 120, 7)
    v, Y = 44, 330
    bz = lambda t: (Y - t) * v
    dK, dB = {}, {}
    hav = [dict(rh=(40, 60, 0), lh=(54, 40, 0), ra=(-34, -84, 0), la=(-10, -94, 0)), dict(rh=(30, 68, 0), lh=(60, 30, 0), ra=(-44, -70, 0), la=(-20, -90, 0))]
    for f in (K, B):
        f.k(0, air=1, pitch=76, lean=-8, chest=-10, neck=-26, **hav[0])
        for q in range(10, 60, 10):
            f.k(q, **hav[q // 10 % 2])
    yk = [(0, 60), (40, 0), (52, 6), (300, 40)]
    yb = [(0, -40), (40, 0), (300, 0)]
    # yaklasip vururlar
    K.k(40, x=-66, pitch=20, lean=0)
    B.k(40, x=66, pitch=20, lean=0)
    olay = [(52, K, B, "rh"), (64, B, K, "lh"), (76, K, B, "rf"), (90, B, K, "rh"), (102, K, B, "lh")]
    for t, a, d, uz in olay:
        s = yon(a, t)
        k = a.k
        if uz == "rf":
            k(t - 5, ra=(20, -44, 0), pitch=-10)
            k(t, "hit", ra=(98, -10, 0))
            k(t + 7, ra=(-30, -80, 0), pitch=20)
        else:
            k(t - 5, **{uz: (-24, -20, 0)})
            k(t, "hit", **{uz: (77, 0, 0)})
            k(t + 6, **{uz: (30, 40, 0)})
        d.k(t, neck=-10, pitch=20)
        d.k(t + 3, neck=-40, pitch=-14, chest=-20)
        d.k(t + 10, neck=-10, pitch=20, chest=-6)
        S.efk.append(lambda dr, q, n, t=t, d=d, s=s: dr.vurus(add(d.pose(q)["head"], (-s * 20, 0, 0)), int((q - t) / 2), 60, t) if t <= q < t + 6 else None)
        S.stops[t] = 1
    # beyaz siyahi tutup cevirir
    A = 118
    for q in range(A, A + 41, 2):
        an = (q - A) * math.tau * 1.5 / 40
        for f, g in ((K, math.pi), (B, 0)):
            f.k(q, "l", x=70 * math.cos(an + g), pitch=math.degrees(an) * (1 if yon(f, 0) > 0 else -1) + 20)
        yk.append((q, 70 * math.sin(an + math.pi) * -1)), yb.append((q, 70 * math.sin(an) * -1))
    for f in (K, B):
        f.k(A, rh=(66, 20, 0), lh=(66, 6, 0), neck=-6, chest=0)
        f.k(A + 40, rh=(66, 20, 0), lh=(66, 6, 0))
        f.k(A + 40, "l", pitch=560)
        f.k(A + 40.01, "l", pitch=200)
    T = A + 40
    B.k(T + 14, x=0, pitch=96, lean=0, chest=-4, neck=-20, rh=(20, 74, 0), lh=(40, 64, 0), ra=(0, -99, 0), la=(-14, -96, 0))
    B.k(T + 100, x=0, pitch=92)
    yb.append((T + 14, -40)), yb.append((Y - 10, -40))
    K.k(T + 14, x=30, pitch=360, lean=10, chest=0, neck=0)
    K.k(T + 14.01, "l", pitch=0)
    K.k(T + 24, x=26, lean=14, chest=-4, neck=-6, rh=(-54, 30, 0), lh=(56, 20, 0), ra=(-44, -60, 0), la=(46, -56, 0))
    for i in range(6):
        K.k(T + 36 + i * 16, lean=14 + 12 * (-1) ** i, rh=(-54, 30 + 20 * (-1) ** i, 0), lh=(56, 20 - 20 * (-1) ** i, 0), x=26 + 10 * (-1) ** i)
        B.k(T + 36 + i * 16, pitch=92 + 8 * (-1) ** i, x=8 * (-1) ** i)
    yk += [(T + 14, 90), (T + 24, 36), (Y - 10, 36)]
    ust(S, T + 60, B, T_UNL, 24)
    yk.sort(), yb.sort()
    kk, bb = (lambda t: curve_(yk, t)), (lambda t: curve_(yb, t))
    for q in range(0, Y + 1):
        K.k(q, "l", h=max(76, bz(q) + kk(q) + 40)), B.k(q, "l", h=max(13, bz(q) + bb(q) + 40))
    E = Y
    K.k(E, "l", h=74)
    carp(S, E, (0, 0), 140, 24, 1, bw=4, stop=2)
    B.k(E - 1, pitch=92), B.k(E, pitch=90, h=11, neck=-10)
    S.efk.append(("toz", E, 0, 1))

    def dunya(dr, t, n):
        r = random.Random(3)
        for i in range(20):
            x, y = r.choice((-1, 1)) * r.uniform(150, 520), 900 + i * 700
            z = r.uniform(80, 150)
            p = dr.cam.scr((x, -y, 0))
            if -200 < p[1] < H + 200:
                bulut(dr, p[0], p[1], z, i)
        if t < E:
            q = random.Random(n)
            for _ in range(12):
                x, y = q.uniform(0, W), q.uniform(-100, H)
                dr.needle((x, y), (x, y + q.uniform(80, 260)), q.uniform(3, 8), BLACK, 5, 1, .5)
        if t >= E:
            cracks(dr, 0, (t - E) / 2, 13, 240, 5, BLACK, 9)
            a = (t - E) * .55
            if a < 24:
                ucan(dr, 0, a, 18, 9, 0, 1.2, (8, 26), (0x9A, 0x9A, 0x9E))
    S.arka_.append(dunya)
    # siyah ustunden inip yurur gider
    kes(K, E + 1)
    K.k(E + 6, h=66, ra=(-24, -54, 0), la=(24, -54, 0), lean=30, chest=16, neck=-10, rh=(-20, -50, 0), lh=(30, -40, 0), x=20)
    K.k(E + 22, h=110, ra=(-14, -96, 0), la=(12, -96, 0), lean=4, chest=4, neck=0, rh=(-8, -72, 0), lh=(10, -72, 0))
    K.k(E + 26, h=110, x=20)
    yay(K, E + 28, E + 40, -120, 70, 130)
    in_(K, E + 40, -120, 1)
    cy = lambda t: -max(230, bz(t) + 60) if t < E else -230
    S.cek = [(0, dict(zy=0, yol=lambda t: (0, cy(t), 1.15)))]
    return S.kareler(E + 64), S.hata


def masa():
    """Bilek guresi."""
    S = Sahne(-92, 92, seed=8)
    S.hiz = 24
    K, B = S.K, S.W
    TH = [(0, 0), (30, 0), (44, 14), (58, -10), (72, 22), (92, -26), (112, -18), (126, -46), (140, -40), (156, -58), (176, -54), (190, -62), (206, -30), (214, 40), (222, 88)]
    a = lambda t: math.radians(curve_(TH, t))
    el = lambda t: (42 * math.sin(a(t)), -84 - 48 * math.cos(a(t)), 0)
    for f in (K, B):
        s = yon(f, 0)
        x = f.v("x", 0)
        f.k(0, h=80, lean=14, chest=16, neck=-10, lh=(20, -60, 0), rh=(50, -30, 0), rf=(x - s * 40, 0, 0), lf=(x + s * 18, 0, 0))
        f.touch(14, 222, "rh", el, 3)
        f.touch(14, 222, "lh", lambda t, s=s: (-s * 44, -80, 0), 3)
    for t, k, b in ((44, 24, 4), (58, 8, 22), (72, 30, 0), (92, 6, 26), (126, 0, 30), (156, -4, 32), (190, -2, 32), (214, 34, 0)):
        K.k(t, lean=k), B.k(t, lean=b)
    for t in range(40, 200, 14):
        K.k(t, neck=-10 + 14 * (t // 14 % 2)), B.k(t, neck=4 - 14 * (t // 14 % 2))
    # beyaz masanin altindan tekmeler
    B.k(112, rf=B.vec("rf", 112))
    B.k(118, rf=(40, -24, 0))
    B.k(124, "hit", rf=(-58, -40, 0))
    B.k(134, rf=(132, 0, 0))
    carp(S, 124, (-62, -42), 60, 7)
    ust(S, 126, K, T_UNL, 18)
    K.k(126, h=80), K.k(130, h=72), K.k(180, h=72)
    # siyah: goz goze, sonra kafasiyla masaya, tersine cevirir
    ust(S, 182, B, T_SORU, 18)
    V = 222
    carp(S, V, (70, -80), 130, 20, 1, bw=3, stop=2)

    def ciz(dr, t, n):
        c = (0x50, 0x50, 0x58)
        if t < V:
            dr.seg((-62, -72, 0), (62, -72, 0), 12, c)
            for x in (-46, 46):
                dr.seg((x, -70, 0), (x, -4, 0), 10, c)
        else:
            q = min(1, (t - V) / 9)
            for g in (1, -1):
                an = g * 58 * q
                x, y = g * (50 + 60 * q), -72 + 40 * q * q
                u, w = math.cos(math.radians(an)) * 48, math.sin(math.radians(an)) * 48
                dr.seg((x - u, y - w, 0), (x + u, y + w, 0), 12, c)
                dr.seg((g * (90 + 90 * q), min(-6, -60 + 60 * q), 0), (g * (90 + 90 * q) + 50, min(-6, -20 - 90 * math.sin(math.pi * q)), 0), 10, c)
        if 44 < t < V:
            r = random.Random(n // 2)
            p = el(t)
            for i in range(5):
                an = r.uniform(-math.pi, 0)
                dr.seg((p[0] + 26 * math.cos(an), p[1] + 26 * math.sin(an), 0), (p[0] + 44 * math.cos(an), p[1] + 44 * math.sin(an), 0), 4, BLACK)
    S.arka_.append(ciz)
    kes(B, V)
    B.k(V + .5, air=1)
    yay(B, V, V + 22, 300, 13, 200)
    B.k(V + 10, pitch=200 * -1, lean=20, chest=20, neck=20, rh=(40, 0, 0), lh=(50, 10, 0), ra=(40, -50, 0), la=(50, -44, 0))
    S.yere(B, V + 22, 300, 1, 40, 360)
    kes(K, V + 6)
    K.k(V + 16, h=97, lean=-6, chest=-8, neck=-4, rh=(20, 70, 0), lh=(-6, 72, 0))
    K.k(V + 22, rh=(20, 50, 0), lh=(-6, 52, 0))
    K.k(V + 28, rh=(20, 72, 0), lh=(-6, 74, 0))
    K.k(V + 34, rh=(20, 50, 0), lh=(-6, 52, 0))
    K.k(V + 40, rh=(20, 72, 0), lh=(-6, 74, 0))
    S.cek = [(0, dict(x=0, s=1.9)), (88, dict(x=0, s=2.3)), (V + 1, dict(x=90, s=1.2))]
    return S.kareler(V + 54), S.hata


def dans():
    """Dans kapismasi."""
    S, K, B = bas(-170, 170, 9)
    S.hiz = 24
    P = [dict(h=84, lean=-6, chest=-6, neck=8, rh=(40, 60, 0), lh=(-30, -40, 0), rf=(-46, 0, 0), lf=(26, 0, 0)),
         dict(h=84, lean=8, chest=6, neck=-8, rh=(-30, -40, 0), lh=(40, 62, 0), rf=(-26, 0, 0), lf=(46, 0, 0)),
         dict(h=94, lean=0, chest=-4, neck=0, rh=(56, 0, 0), lh=(-56, 0, 0), rf=(-10, 0, 0), lf=(36, -50, 0)),
         dict(h=94, lean=0, chest=4, neck=0, rh=(-56, 0, 0), lh=(56, 0, 0), rf=(-36, -50, 0), lf=(10, 0, 0)),
         dict(h=60, lean=20, chest=-10, neck=0, rh=(30, -50, 0), lh=(36, -44, 0), rf=(-40, 0, 0), lf=(40, 0, 0)),
         dict(h=97, lean=-8, chest=-10, neck=-14, rh=(8, 76, 0), lh=(-10, 74, 0), rf=(-24, 0, 0), lf=(24, 0, 0)),
         dict(h=74, lean=-20, chest=-6, neck=20, rh=(-40, -56, 0), lh=(60, 30, 0), rf=(-20, 0, 0), lf=(70, 0, 0)),
         dict(h=88, lean=24, chest=10, neck=-24, rh=(-20, 40, 0), lh=(-34, 34, 0), rf=(-50, 0, 0), lf=(20, 0, 0))]
    Q = [dict(h=92, lean=0, chest=0, neck=0, rh=(48, -40, 0), lh=(48, 20, 0), rf=(-20, 0, 0), lf=(30, 0, 0)),
         dict(h=92, lean=0, chest=0, neck=0, rh=(48, 20, 0), lh=(48, -40, 0), rf=(-30, 0, 0), lf=(20, 0, 0)),
         dict(h=70, lean=4, chest=0, neck=-6, rh=(-50, -30, 0), lh=(50, -30, 0), rf=(-60, 0, 0), lf=(54, 0, 0)),
         dict(h=98, lean=-4, chest=-6, neck=4, rh=(-34, 54, 0), lh=(34, 54, 0), rf=(-6, 0, 0), lf=(8, 0, 0)),
         dict(h=86, lean=-22, chest=0, neck=16, rh=(50, 30, 0), lh=(20, -60, 0), rf=(-30, 0, 0), lf=(80, -60, 0)),
         dict(h=54, lean=30, chest=10, neck=-20, rh=(40, -50, 0), lh=(20, 40, 0), rf=(-60, 0, 0), lf=(16, 0, 0)),
         dict(h=90, lean=12, chest=20, neck=14, rh=(-44, -36, 0), lh=(-30, -50, 0), rf=(-16, 0, 0), lf=(24, 0, 0)),
         dict(h=96, lean=-10, chest=-14, neck=-10, rh=(64, 10, 0), lh=(-60, 24, 0), rf=(-30, -30, 0), lf=(10, 0, 0))]

    def adim(f, t, p):
        x, s = f.v("x", t), yon(f, t)
        kes(f, t)
        q = dict(p)
        for n in ("rf", "lf"):
            q[n] = (x + s * p[n][0], p[n][1], 0)
        f.k(t + 4, **q)
        f.k(t + 7, h=q["h"] - 5)
        f.k(t + 9, h=q["h"])
    t = 10
    for i in range(8):
        adim(K, t + i * 11, P[i])
    kes(B, 16)
    B.k(24, lean=-4, chest=0, rh=(30, -34, 0), lh=(34, -38, 0), neck=4)
    ust(S, 30, B, T_SORU, 26)
    # siyah doner
    for q in range(4):
        K.k(98 + q * 3, "l", yaw=0 if q % 2 == 0 else 180)
        K.k(100.9 + q * 3, "l", yaw=0 if q % 2 == 0 else 180)
    K.k(111, "l", yaw=0)
    adim(K, 112, dict(h=80, lean=-24, chest=-10, neck=10, rh=(-40, -40, 0), lh=(66, 30, 0), rf=(-30, 0, 0), lf=(60, 0, 0)))
    t = 122
    for i in range(8):
        adim(B, t + i * 11, Q[i])
    kes(K, 134)
    gard(K, 134, 8, lean=-4, neck=6)
    # ikisi ayni anda, hizlanarak
    t = 214
    for i in range(12):
        d = 10 if i < 6 else 7
        adim(K, t, (P + Q)[(i * 5) % 16])
        adim(B, t, (Q + P)[(i * 5 + 3) % 16])
        t += d
    kes(K, t), kes(B, t)
    S.vur(K, B, t + 12, "donen", "yok", w=8)
    v = t + 12
    kes(B, t + 2)
    don(B, t + 3, -1)
    B.k(t + 6, h=95, lean=-8, rf=(B.v("x", t) - 40, -80, 0))
    B.k(v, "hit", rf=(B.v("x", t) - 92, -150, 0))
    B.k(v, lean=-30, neck=20)
    S.bw[v] = 3
    for f, s in ((K, -1), (B, 1)):
        S.firlat(f, v + 1, s, 150, 130, 18)

    def isik(dr, q, n):
        """Vurusta yanip sonen dans zemini kareleri."""
        i = int(q // 11)
        if 10 <= q < v:
            for j in range(-6, 6):
                if (i + j) % 2:
                    dr.seg((j * 90, 22, 0), (j * 90 + 90, 22, 0), 26, BLU if (i + j) % 4 == 1 else BLACK)
                else:
                    dr.seg((j * 90, 22, 0), (j * 90 + 90, 22, 0), 26, BEYAZ)
    S.arka_.append(isik)
    S.cek = [(0, dict(x=0, s=1.45, zy=660)), (30, dict(kim="K", s=1.9, zy=660)), (72, dict(x=0, s=1.45, zy=660)), (122, dict(kim="W", s=1.9, zy=660)), (166, dict(x=0, s=1.45, zy=660)), (v + 1, dict(x=0, s=1.15, zy=660))]
    return S.kareler(v + 46), S.hata


def zaman():
    """Beyaz zamani durdurur, siyahin yumrugunu kendi yuzune cevirir. Ikincide siyah numara yapar."""
    S, K, B = bas(-300, 160, 10)
    S.hiz = 26
    dur_ = [(40, 190), (262, 330)]
    don_ = lambda t: next((a for a, b in dur_ if a <= t < b), None)

    def saat(dr, t, n):
        z = t - sum(max(0, min(t, b) - a) for a, b in dur_ if t > a)
        c = (W / 2, 150)
        P = [(c[0] + 74 * math.cos(math.tau * i / 28), c[1] + 74 * math.sin(math.tau * i / 28)) for i in range(29)]
        col = BLU if don_(t) is not None else BLACK
        for a, b in zip(P, P[1:]):
            dr.flat(a, b, 9, col)
        for L, w, v in ((56, 7, .22), (36, 9, .03)):
            an = z * v - 1.57
            dr.flat(c, (c[0] + L * math.cos(an), c[1] + L * math.sin(an)), w, col)
    S.arka_.append(saat)
    kos(K, 4, 0)
    kes(K, 30)
    K.k(34, rh=(-20, -30, 0), lean=0, x=10)
    K.k(39, rh=(40, 0, 0), lean=12, x=20, rf=(-20, -10, 0), lf=(54, 0, 0), h=88)
    B.k(32, lh=(40, 30, 0))
    B.k(40, lh=(44, 24, 0))
    kes(K, 40)
    B.k(46, lh=(16, -40, 0))
    # etrafinda dolasir
    gard(B, 52, 6, h=95, lean=0, rh=(-10, -66, 0), lh=(10, -66, 0))
    t = yuru(B, 60, 146, 9, 40)
    B.k(t + 6, neck=16, lean=10)
    # yumrugu tutup cevirir
    kes(B, t + 8)
    a, b = t + 16, t + 44
    ev = K.pose(40)["hr"]
    hd = K.pose(40)["head"]
    yol = lambda q: lerp(ev, (hd[0] + 30, hd[1] - 4, 0), smooth(a, b - 6, q))
    yol2 = lambda q: add(yol(q), (0, -36 * math.sin(math.pi * smooth(a, b - 6, q)), 0))
    B.k(a - 2, lean=20, x=138)
    B.touch(a, b, "rh", yol2, 4)
    K.touch(a, 196, "rh", yol2, 1)
    gard(B, b + 6, 8, h=95, lean=-2, rh=(20, -40, 0), lh=(24, -44, 0))
    # geri cekilir, izler
    don(B, b + 18, 1)
    t = yuru(B, b + 20, 210, 8, 40)
    don(B, t + 2, -1)
    dur_[0] = (40, t + 22)
    V = t + 22
    V += V % 2
    dur_[0] = (40, V)
    B.k(V - 10, lh=(40, 30, 0))
    B.k(V - 2, lh=(44, 24, 0))
    kes(K, V)
    K.k(V + 1, rh=(26, 20, 0))
    carp(S, V, (hd[0] + 26, hd[1]), 90, 14, -1, bw=3, stop=2)
    K.pins = [(p[0], min(p[1], V), *p[2:]) for p in K.pins]
    S.firlat(K, V + 1, -1, 170, 110, 16, 40)
    ust(S, V + 26, K, T_SORU, 18)
    kes(B, V + 6)
    B.k(V + 12, lean=-10, chest=-10, neck=-14, rh=(10, -50, 0), lh=(16, -50, 0))
    for i in range(4):
        B.k(V + 16 + i * 6, chest=-2, neck=-4), B.k(V + 19 + i * 6, chest=-12, neck=-16)
    e = S.kalk(K, V + 40, "yan")
    gard(B, V + 44, 8)
    # ikinci deneme
    g = kos(K, e, B.v("x", e) - 190)
    B.k(g - 6, lh=(40, 30, 0))
    B.k(g, lh=(44, 24, 0))
    kes(K, g)
    dur_[1] = (g, g + 74)
    B.k(g + 6, lh=(16, -40, 0))
    q = yuru(B, g + 14, B.v("x", g) - 60, 9, 34)
    kes(B, q)
    for i in range(4):                                         # elini yuzune sallar
        B.k(q + 4 + i * 8, lh=(50, 26, 0), lean=10), B.k(q + 8 + i * 8, lh=(54, -4, 0))
    B.k(q + 36, neck=20, lean=18)
    U = g + 74
    U += U % 2
    dur_[1] = (g, U)
    K.k(U - 14, neck=K.v("neck", g))
    K.k(U - 10, neck=-20)                                      # basi oynar: hic donmamis
    ust(S, U - 10, B, T_UNL, 14)
    B.k(U - 8, neck=-8, lean=0)
    kes(K, U - 4), gard(K, U - 4, 4)
    t = S.seri(K, B, U, [("karin",), ("tersel",), ("cekic",), ("aparkat", (120, 230, 24), dict(agir=1))], 13)
    S.bw[t] = 2
    S.cek = [(0, dict(x=-20, s=1.15)), (a - 6, dict(x=60, s=2.0)), (b + 14, dict(x=-20, s=1.15)), (g + 8, dict(max=1.5)), (U + 4, dict(max=1.15))]
    return S.kareler(t + 36), S.hata


def duvar():
    """Duvar kenari: duvarda kosma, sonra duvar devrilir; siyah pencere boslugunda kalir."""
    S, K, B = bas(80, -150, 11)
    don(K, 1, -1), don(B, 1, 1)
    X = 300
    V = [0]
    t = S.seri(B, K, 6, [("cift", "blok"), ("omuz", "karin", dict(it=70))], 14)
    # yumruk duvara
    kes(K, t + 8)
    xk = K.v("x", t + 8)
    t = S.vur(B, K, t + 24, "kros", "egil", w=8, bos=1)
    kes(B, t)
    B.k(t, "hit", rh=(77, 5, 0))
    B.k(t, x=X - 104)
    ayak(B, t - 6, t, X - 104, 1, 30)
    koy(K, t - 9, X - 72, None)
    S.kac(K, t, "egil", 1)
    carp(S, t, (X - 6, -160), 60, 8)
    D = t
    B.k(t + 6, rh=(30, -20, 0), lean=0)
    for i in range(3):                                          # elini sallar
        B.k(t + 10 + i * 5, rh=(34, 10, 0)), B.k(t + 12 + i * 5, rh=(30, -24, 0))
    ust(S, t + 6, B, T_UNL, 16)
    t = S.vur(K, B, t + 20, "karin", "karin", it=60, w=7)
    # siyah duvara kosup geri takla
    don(K, t + 8, 1)
    t = t + 10
    kes(K, t)
    s0 = K.v("x", t)
    K.k(t + 4, x=X - 90, h=94, lean=0, lf=(X - 60, -40, 0), rf=(X - 110, 0, 0))
    K.k(t + 8, h=140, x=X - 80, pitch=-24, air=0, lf=(X - 10, -120, 0), rf=(X - 30, -60, 0))
    K.k(t + 12, h=176, pitch=-50, rf=(X - 10, -170, 0), lf=(X - 12, -118, 0))
    K.k(t + 12, air=0), K.k(t + 14, air=1, ra=(10, -70, 0), la=(26, -66, 0))
    xb = B.v("x", t)
    kes(B, t)
    kos(B, t, X - 190)
    yay(K, t + 12, t + 30, X - 330, 70, 260)
    K.k(t + 30, "l", pitch=-360), K.k(t + 30.01, "l", pitch=0)
    K.k(t + 20, lean=24, chest=20, neck=10, rh=(30, -30, 0), lh=(36, -30, 0), ra=(30, -44, 0), la=(40, -40, 0))
    in_(K, t + 30, X - 330, 1)
    don(B, t + 34, -1)
    t = S.vur(K, B, t + 46, "itme", "yok", w=8)
    kes(B, t)                                                   # duvara yapisir
    B.k(t + 6, x=X - 26, h=100, lean=-4, chest=-4, neck=-10, rh=(-10, 60, 0), lh=(40, 50, 0), rf=(X - 60, 0, 0), lf=(X - 90, 0, 0))
    q = t + 6
    q += q % 2
    carp(S, q, (X - 12, -140), 90, 14, 1, bw=2)
    B.k(q + 24, h=30, lean=6, chest=16, neck=24, rh=(10, -60, 0), lh=(20, -56, 0))
    # siyah duvarin onunde nefeslenir; duvar devrilir
    t = q + 40
    kes(B, t - 6)
    e = t + 10
    gard(B, t - 6, 12, X - 60)
    don(B, e, 1)
    zipla(B, e, 16, X + 110, 330)                               # duvarin arkasina atlar
    don(B, e + 26, -1)
    kes(B, e + 32)
    B.k(e + 38, rh=(-10, -20, 0), lh=(-6, -10, 0), lean=0, x=X + 104)
    B.k(e + 44, "hit", rh=(74, 10, 0), lh=(74, 24, 0))
    B.k(e + 44, lean=26)
    V[0] = e + 44
    F = e + 72
    Hd = 480
    kes(K, e + 20)
    kx = X - 250
    rahat(K, e + 20, 8)
    t2 = K.v("x", e + 30)
    K.k(e + 34, neck=-14)
    ust(S, e + 40, K, T_SORU, 16)
    G0 = X - t2 - 44

    def wall(dr, t, n):
        a = 0 if t < V[0] else math.pi / 2 * min(1, ((t - V[0]) / (F - V[0])) ** 2.2)
        P = lambda u: (X - u * math.sin(a), 6 - u * math.cos(a) - (10 if a > 1.5 else 0), 0)
        c = (0x50, 0x50, 0x58)
        dr.seg(P(0), P(G0), 24, c), dr.seg(P(G0 + 92), P(max(Hd, G0 + 170)), 24, c)
        for u in range(20, int(max(Hd, G0 + 170)), 40):
            if not G0 - 6 < u < G0 + 98:
                dr.seg(P(u), add(P(u), (1, 0, 0)), 7, BEYAZ)
        if D <= t < V[0]:
            for i in range(5):
                an = -1.57 + (i - 2) * .6
                dr.seg((X - 8, -160, 0), (X - 8 + 14 * math.cos(an), -160 + 40 * math.sin(an), 0), 4, BLACK)
    S.arka_.append(wall)
    F += F % 2
    carp(S, F, (t2 + 60, 0), 1, 22, 1, bw=2)
    S.efk.append(("toz", F, t2, 1)), S.efk.append(("toz", F, t2 - 160, 1))
    ust(S, F + 8, B, T_UNL, 24)
    kes(K, F)
    K.k(F + 14, neck=20)
    K.k(F + 24, neck=-4)
    K.k(F + 32, rh=(34, -30, 0), lh=(40, -26, 0), lean=-2)
    K.k(F + 44, rh=(-8, -70, 0), lh=(10, -70, 0))
    S.cek = [(0, dict(x=40, s=1.35, zy=690)), (t - 6, dict(x=80, s=1.0, zy=690))]
    return S.kareler(F + 52), S.hata


def portal():
    """Ekranin kenarindan cikan obur taraftan girer."""
    S, K, B = bas(60, 210, 12)
    E = 590
    t = S.vur(B, K, 18, "tersel", "blok", w=8)
    t = S.vur(K, B, t + 14, "omuz", "yok", w=8)
    # beyaz sagdan ucar, soldan girip siyahin sirtina carpar
    kes(B, t)
    B.k(t + .5, air=1)
    x0 = B.v("x", t)
    B.k(t + 3, lean=10, chest=16, neck=20, pitch=-50, rh=(50, 10, 0), lh=(56, 0, 0), ra=(40, -70, 0), la=(50, -60, 0), h=120)
    B.k(t, "l", x=x0)
    B.k(t + 16, "l", x=E + 30)
    B.k(t + 16.1, "l", x=-E - 30)
    xk = K.v("x", t + 30)
    V = t + 34
    V += V % 2
    B.k(V, "l", x=xk - 40)
    B.k(t + 16, h=130, pitch=-80), B.k(V, h=110, pitch=-90)
    kes(K, t + 6), rahat(K, t + 6, 8)
    K.k(t + 18, rh=(30, -40, 0), lh=(34, -36, 0))
    ust(S, t + 18, K, T_SORU, 12)
    carp(S, V, (xk - 20, -130), 80, 13, 1, bw=2)
    kes(K, V)
    K.k(V + 3, x=xk + 60, lean=-24, chest=-20, neck=-30, rh=(-40, 20, 0), lh=(-30, 30, 0), h=80)
    K.k(V + 14, x=xk + 120, lean=30, chest=10, neck=-10, h=80)
    ayak(K, V, V + 12, xk + 120, 1)
    kes(B, V)
    yay(B, V, V + 14, xk - 130, 13, 120)
    S.yere(B, V + 14, xk - 130, -1, 20)
    don(K, V + 24, -1)
    e = S.kalk(B, V + 30, "kip")
    # siyah kovalar; beyaz soldan kacar sagdan gelir: siyah arkasini donup kolunu uzatir
    don(B, e, -1)
    t = kos(B, e + 1, -E - 20, 5, 66)
    koy(B, t, E + 20, None)
    gard(K, V + 26, 6)
    kos(K, e + 4, K.v("x", e + 4) - 180)
    f0 = e + 24
    kes(K, f0)
    gard(K, f0, 6)
    don(K, f0 + 10, 1)
    ust(S, f0 + 2, K, T_UNL, 14)
    xk = K.v("x", f0 + 10)
    K.k(f0 + 20, rh=(74, 12, 0), lean=4, h=90, lh=(-20, -40, 0))
    kos(B, t + 2, xk + 60, 5, 66)
    n = max(1, round(abs(xk + 60 - E - 20) / 66)) * 5
    V = t + 2 + n
    V += V % 2
    carp(S, V, (xk + 74, -160), 90, 14, 1, bw=2, stop=2)
    kes(B, V)                                                   # ayaklari onden gider
    B.k(V + .5, air=1)
    B.k(V + 6, pitch=-90, h=130, x=xk + 60, lean=10, chest=10, neck=20, rh=(40, 40, 0), lh=(50, 30, 0), ra=(20, -92, 0), la=(40, -84, 0))
    B.k(V + 14, "l", h=13)
    S.yere(B, V + 14, xk + 60, 1, 20)
    # siyah asagidan cikar: alttan duser, ustten gelir
    t = V + 30
    kes(K, t)
    kes(B, t), S.kalk(B, t - 6, "takla")
    K.k(t + 5, h=60, lean=20)
    K.k(t + 6, air=0), K.k(t + 7, air=1, ra=(0, -98, 0), la=(6, -98, 0), pitch=0)
    K.k(t + 10, h=140, lean=0, chest=0, neck=0, rh=(6, 76, 0), lh=(-4, 76, 0))
    K.k(t + 12, "l", h=130)
    K.k(t + 22, "l", h=-260)
    K.k(t + 22.1, "l", h=960)
    ust(S, t + 24, B, T_SORU, 16)
    xb = B.v("x", t + 40)
    K.k(t + 22.1, "l", x=xb - 10), K.k(t + 22, "l", x=xk)
    Z = t + 46
    K.k(t + 24, pitch=0)
    K.k(Z - 8, "l", h=560)
    K.k(Z, "l", h=236)
    K.k(Z - 6, ra=(10, -98, 0), la=(-6, -96, 0), rh=(-50, 30, 0), lh=(50, 30, 0))
    carp(S, Z, (xb, -190), 110, 18, 1, bw=3, stop=2)
    kes(B, Z)
    B.k(Z + 3, h=30, lean=40, chest=30, neck=30, rh=(20, -50, 0), lh=(30, -50, 0))
    don(B, Z, -1)
    B.k(Z + 12, h=12, pitch=88, lean=0, chest=0, neck=-6, air=1, ra=(0, -99, 0), la=(-8, -98, 0), rh=(4, 76, 0), lh=(20, 70, 0))
    kes(K, Z)
    yay(K, Z, Z + 20, xb - 200, 70, 330)
    K.k(Z + 20, "l", pitch=-360), K.k(Z + 20.01, "l", pitch=0)
    K.k(Z + 10, ra=(30, -44, 0), la=(40, -40, 0), lean=20, chest=20)
    in_(K, Z + 20, xb - 200, 1)
    S.cek = [(0, dict(x=0, s=1))]
    return S.kareler(Z + 46), S.hata


def mac():
    """Mavi topla sut kapismasi: her vurus baska turlu, top hizlanir."""
    S, K, B = bas(-300, 300, 13)
    P = []                                                      # (t, nokta)

    def tekme(f, t, tur):
        s, x = yon(f, t), f.v("x", t)
        k = f.k
        kes(f, t - 9)
        if tur == "sut":
            k(t - 4, rf=(x - s * 70, -40, 0), lean=-10, h=92, rh=(40, 0, 0), lh=(-40, -10, 0))
            k(t, "hit", rf=(x + s * 74, -44, 0))
            k(t, lean=-16, h=94, rh=(-40, -20, 0), lh=(50, 0, 0))
            p = (x + s * 98, -48, 0)
            k(t + 8, rf=(x - s * 24, 0, 0), **GR(f))
        elif tur == "kafa":
            k(t - 5, lean=-22, chest=-14, neck=-10, h=90)
            k(t, "hit", neck=20)
            k(t, lean=20, chest=16, h=94)
            R = f.pose(t)["head"]
            p = (R[0] + s * 42, R[1], 0)
            k(t + 8, **GR(f))
        elif tur == "topuk":
            don(f, t - 8, -s)
            k(t - 4, rf=(x - s * 30, -20, 0), lean=20, neck=-20)
            k(t, "hit", rf=(x + s * 66, -70, 0))
            k(t, lean=34, h=92)
            p = (x + s * 92, -78, 0)
            k(t + 6, rf=(x + s * 22, 0, 0), lean=8, h=90)
            don(f, t + 8, s)
        elif tur == "gogus":
            k(t - 3, lean=-24, chest=-14, neck=10, h=84, rh=(-40, -20, 0), lh=(-34, -10, 0))
            k(t, h=94, lean=-6)
            R = f.pose(t)["chest"]
            p = (R[0] + s * 34, R[1] + 6, 0)
            k(t + 8, **GR(f))
        elif tur == "makas":                                    # geri dususte makas vurusu
            k(t - 8, h=66, lean=10), k(t - 7, air=0), k(t - 6, air=1, ra=(-20, -80, 0), la=(10, -86, 0))
            k(t - 6, "l", h=80), k(t, "l", h=150), k(t + 10, "l", h=16)
            k(t - 6, pitch=0), k(t, pitch=-100), k(t + 10, pitch=-92)
            k(t, "hit", ra=(60, -78, 0))
            k(t, la=(-10, -90, 0), rh=(-40, 40, 0), lh=(40, 40, 0), lean=-10)
            R = f.pose(t)["fr"]
            p = (R[0] + s * 24, R[1] - 18, 0)
            k(t + 16, h=9, pitch=-90, lean=2, chest=3, neck=8, ra=(4, -99, 0), la=(-2, -76, 0))
            S.kalk(f, t + 20, "kip")
        elif tur == "ucan":
            k(t - 8, h=66, lean=20), k(t - 7, air=0), k(t - 6, air=1, ra=(-30, -70, 0), la=(10, -70, 0))
            yay(f, t - 7, t, x + s * 40, 130, 134), yay(f, t, t + 10, x + s * 70, 70, 134)
            k(t, "hit", ra=(97, 0, 0))
            k(t, lean=-20, la=(20, -50, 0), rh=(-40, 0, 0), lh=(40, 20, 0))
            p = add(f.pose(t)["fr"], (s * 26, 0, 0))
            in_(f, t + 10, x + s * 70, s)
        P.append((t, p))
        carp(S, t, p, 44, 4, s)
    t = 20
    sira = [("sut", 26), ("gogus", 24), ("kafa", 22), ("topuk", 24), ("sut", 20), ("ucan", 22), ("makas", 24), ("kafa", 18), ("sut", 17), ("topuk", 18), ("sut", 15), ("gogus", 14), ("sut", 14)]
    sira = [q for q in sira]
    kim = [K, B]
    for i, (tur, n) in enumerate(sira):
        f = kim[i % 2]
        if i > 6 and f is K and P[6][0] + 40 > t and i % 2 == 0:
            pass
        tekme(f, t, tur)
        t += n + n % 2
    # son: siyah topu ayaginda zıplatir, sonra ok gibi vurur
    z = t + 4
    f = B
    kes(K, z - 4)
    g = B.v("x", z)
    SON = P[-1][0]
    v = SON + 12
    v += v % 2
    hd = B.pose(v)["head"]
    P.append((v, (hd[0] - 40, hd[1], 0)))

    def yer(q):
        for i, ((a, p), (b, r_)) in enumerate(zip(P, P[1:])):
            if a <= q < b:
                u = (q - a) / (b - a)
                x, y, _ = lerp(p, r_, u)
                return (x, y - (110 - 8 * i if i < 11 else 0) * math.sin(math.pi * u), 0)
        return P[0][1]
    top_(S, 0, v + 4, yer, lambda q: 25)
    kes(B, v)
    don(B, v, -1)
    S.bw[v] = 3
    carp(S, v, (hd[0] - 20, hd[1]), 90, 16)
    S.firlat(B, v, 1, 200, 130, 20, 60, 1)

    def iz_(dr, q, n):
        if P[6][0] < q < v:
            for j in range(1, 6):
                a, b = yer(max(0, q - j)), yer(max(0, q - j - 1))
                dr.seg(a, b, 26 - 4 * j, BLU)
    S.arka_.append(iz_)
    # siyah gol sevinci: kosup diz ustu kayar
    kes(K, v + 14)
    m = kos(K, v + 14, K.v("x", v + 14) + 130)
    kes(K, m)
    x = K.v("x", m)
    for q in range(0, 21, 2):
        xx = x + 190 * (1 - (1 - q / 20) ** 2)
        K.k(m + q, "l", x=xx, rf=(xx - 52, 0, 0), lf=(xx - 40, 0, 0))
    K.k(m + 5, h=52, lean=-14, chest=-14, neck=-10, rh=(-6, 74, 0), lh=(40, 62, 0))
    K.k(m + 20, h=52)
    S.cek = [(0, dict(x=0, s=1.15)), (P[5][0] + 10, dict(x=0, s=1.05)), (v + 1, dict(max=1.15))]
    return S.kareler(m + 34), S.hata


def ip():
    """Halat cekme; sonra halat kement olur."""
    S, K, B = bas(-190, 190, 14)
    TH = [(0, 0), (20, 0), (36, -46), (50, -30), (66, 34), (80, 10), (96, 74), (112, 56), (126, 90), (140, 20), (150, 60), (160, 60)]
    kay = lambda t: curve_(TH, t)
    for f in (K, B):
        s, x = yon(f, 0), f.v("x", 0)
        kes(f, 8)
        for q in range(12, 161, 2):
            xx = x + kay(q)
            f.k(q, "l", x=xx - s * 10)
        n = 0
        for q in range(12, 160, 10):                            # ayaklari yer degistirir
            xx = x + kay(q + 5)
            f.k(q, **{("rf", "lf")[n % 2]: f.vec(("rf", "lf")[n % 2], q)})
            f.k(q + 8, **{("rf", "lf")[n % 2]: (xx + s * (46 if n % 2 else 10), 0, 0)})
            f.k(q + 4, **{("rf", "lf")[n % 2]: (xx + s * (30 if n % 2 else 10), -8, 0)})
            n += 1
        for i, q in enumerate(range(20, 160, 16)):
            a = (i % 2 == 0) == (f is K)
            f.k(q, h=66 if a else 80, lean=-34 if a else -14, chest=-8, neck=10, rh=(30, -20, 0) if a else (60, -6, 0), lh=(60, -10, 0) if a else (72, 4, 0))
    V = 160                                                     # siyah birakir
    kes(K, V)
    K.k(V + 3, rh=(30, 40, 0), lh=(44, 40, 0), lean=0, h=92)
    kes(B, V)
    xb = B.v("x", V)
    S.firlat(B, V + 2, 1, 120, 90, 14, 40, 1)
    kes(K, V + 14)
    K.k(V + 20, lean=16, chest=20, neck=10, rh=(20, -60, 0), lh=(26, -58, 0))
    for i in range(4):
        K.k(V + 24 + 6 * i, chest=12, neck=0), K.k(V + 27 + 6 * i, chest=24, neck=14)
    e = S.kalk(B, V + 34, "takla")
    gard(K, V + 50, 8)
    # beyaz ipi basinin ustunde cevirir, kement atar
    kes(B, e)
    B.k(e + 6, rh=(10, 70, 0), lh=(30, -40, 0), lean=0)
    B.k(e + 34, rh=(-10, 74, 0))
    B.k(e + 42, "hit", rh=(74, 10, 0))
    B.k(e + 42, lean=16)
    A = e + 52
    kx = K.v("x", A)
    ust(S, e + 16, K, T_SORU, 18)
    B.k(A + 6, rh=(30, -30, 0), lh=(50, -20, 0), lean=-20, h=80)
    kes(K, A)
    bx = B.v("x", A)
    K.k(A + 4, rh=(4, -40, 0), lh=(8, -40, 0), lean=20, neck=-20)
    for q in range(A + 6, A + 23):
        K.k(q, "l", x=kx + (bx - 110 - kx) * ((q - A - 6) / 16) ** 1.4)
    K.k(A + 6, air=0), K.k(A + 8, air=1, ra=(-60, -70, 0), la=(-50, -78, 0), pitch=30, h=96)
    K.k(A + 22, pitch=20, h=100)
    # ama siyah bu hizi kullanir: iki ayakla gogsune
    Z = A + 22
    K.k(Z - 5, ra=(40, -40, 0), la=(46, -36, 0), pitch=-20)
    K.k(Z, "hit", ra=(97, -8, 0), la=(97, 4, 0))
    K.k(Z, pitch=-50, h=130)
    kes(B, Z)
    carp(S, Z, (bx - 14, -130), 100, 16, 1, bw=3, stop=2)
    S.firlat(B, Z, 1, 130, 120, 16, 30)
    yay(K, Z, Z + 16, bx - 200, 13, 140)
    S.yere(K, Z + 16, bx - 200, -1, 10)
    # kalkar, ipten tutup cevirir ve firlatir
    e = S.kalk(K, Z + 26, "kip")
    kes(K, e)
    K.k(e + 6, rh=(50, -10, 0), lh=(60, -6, 0), lean=-10)
    kes(B, e + 6)
    xk = K.v("x", e)
    x1 = B.v("x", e + 6)
    TT = e + 80
    ac = lambda q: 1.2 * math.pi * 2 * (max(0, q - e - 16) / 60) ** 1.7 * 2.2
    r0 = max(230, x1 - xk)
    B.k(e + 14, air=1, pitch=B.v("pitch", e + 14))
    for q in range(e + 16, TT + 1):
        a, rr = ac(q), 250
        u = smooth(e + 16, e + 30, q)
        X = x1 + (xk + rr * math.cos(a) - x1) * u
        hh = 13 + (130 + 60 * math.sin(a * .5) - 13) * smooth(e + 18, e + 40, q)
        B.k(q, "l", x=X, h=hh)
        s = 1 if math.cos(a) >= 0 else -1
        K.k(q, "l", yaw=0 if s > 0 else 180)
        B.k(q, "l", yaw=180 if s > 0 else 0, pitch=-90)
    B.k(e + 30, rh=(20, -60, 0), lh=(30, -60, 0), ra=(0, -99, 0), la=(14, -90, 0), lean=0, chest=0, neck=10)
    K.k(e + 20, h=74, lean=-20, chest=-6, rh=(60, 0, 0), lh=(66, 8, 0)), K.k(TT, h=74, lean=-24)
    kes(B, TT), kes(K, TT)
    don(K, TT, 1)
    K.k(TT + 6, h=90, lean=20, rh=(70, 10, 0), lh=(70, 20, 0))
    B.k(TT, "l", x=xk + 200), B.k(TT + 14, "l", x=xk + 1300, h=330)

    def halat(dr, t, n):
        def egri(p, q, sark, m=10):
            Q = [(p[0] + (q[0] - p[0]) * i / m, p[1] + (q[1] - p[1]) * i / m + sark * math.sin(math.pi * i / m), 0) for i in range(m + 1)]
            for a, b in zip(Q, Q[1:]):
                dr.seg(a, b, 6, (0x7A, 0x4A, 0x2A))
        RK, RB = K.pose(t), B.pose(t)
        if 10 <= t < V:
            egri(RK["hl"], RB["hl"], 0), egri(RK["hr"], RK["hl"], 0, 2), egri(RB["hr"], RB["hl"], 0, 2)
            m = lerp(RK["hl"], RB["hl"], .5)
            dr.seg(add(m, (0, -12, 0)), add(m, (0, 26, 0)), 9, BLU)
        elif V <= t < e0:
            egri(RB["hr"], add(RB["hr"], (-150, 0, 0))[:1] + (-4, 0), 10, 6) if t < e0 - 10 else None
        elif t < 10:
            pass
        elif t < A:
            if t < e0 + 40:                                     # bas ustunde halka
                c = add(RB["hr"], (0, -26, 0))
                P_ = [(c[0] + 74 * math.cos(math.tau * i / 12), c[1] + 17 * math.sin(math.tau * i / 12) + 6 * math.sin(t * .8 + i), 0) for i in range(13)]
                for a, b in zip(P_, P_[1:]):
                    dr.seg(a, b, 6, (0x7A, 0x4A, 0x2A))
                dr.seg(RB["hr"], P_[int(t * 1.2) % 12], 6, (0x7A, 0x4A, 0x2A))
            else:
                u = (t - e0 - 40) / (A - e0 - 40)
                q = lerp(RB["hr"], RK["belly"], u)
                egri(RB["hr"], q, -50 * (1 - u))
        elif t < Z:
            egri(RB["hl"], RK["belly"], 6)
            dr.seg(add(RK["belly"], (-14, 0, 0)), add(RK["belly"], (14, 0, 0)), 10, (0x7A, 0x4A, 0x2A))
        elif e + 8 <= t < TT:
            egri(RK["hl"], RB["fr"], 8)
    e0 = V + 34 + 20
    S.efk.append(halat)
    ust(S, TT + 14, K, T_UNL, 1)
    S.cek = [(0, dict(x=0, s=1.45)), (V + 1, dict(max=1.1)), (Z + 20, dict(x=xk + 60, s=1.15)), (e + 14, dict(x=xk, s=1.15))]
    return S.kareler(TT + 26), S.hata


def yagmur():
    """Mavi top yagmuru: siyah beyazi semsiye yapar."""
    S, K, B = bas(-120, 220, 15)
    S.hiz = 26
    kes(B, 6)
    B.k(16, rh=(10, 74, 0), lh=(-6, 74, 0), lean=-6, neck=-20)
    B.k(26, rh=(16, 76, 0))
    ust(S, 22, K, T_SORU, 16)
    r = random.Random(12)
    L = []
    # siyahin kacislari
    D = [(48, "geri"), (62, "egil"), (78, "geri"), (94, "egil")]
    for t, tur in D:
        S.kac(K, t, tur, -1)
        L.append((t, K.v("x", t) + (70 if tur == "geri" else -60), 18))
    for i in range(70):
        t = 40 + i * 4.6 + r.uniform(-1.5, 1.5)
        x = r.uniform(-520, 520)
        L.append((t, x, r.uniform(9, 17)))
    # siyah beyazin altina kosar, havaya kaldirir
    B.k(100, rh=(16, 76, 0))
    t = kos(K, 108, 150)
    kes(K, t), kes(B, t)
    gard(B, t, 4)
    K.k(t + 6, h=60, lean=26, rh=(50, -30, 0), lh=(56, -20, 0), x=150)
    A = t + 16
    K.k(A, h=97, lean=0, chest=-4, neck=0, rh=(-16, 72, 0), lh=(24, 72, 0))
    ust(S, t + 2, B, T_UNL, 12)
    B.k(t + 6, x=200)
    kes(B, t + 6)
    B.k(t + 7, air=1)
    E = A + 190
    # semsiyeyle yurur
    n = yuru(K, A + 6, -230, 9, 40, rh=(-16, 72, 0), lh=(24, 72, 0), lean=0, chest=-2, neck=2)
    don(K, n + 2, 1)
    kes(K, n + 4)
    K.k(n + 8, rh=(-16, 72, 0), lh=(24, 72, 0), h=95)
    n2 = yuru(K, n + 10, 60, 8, 42, rh=(-16, 72, 0), lh=(24, 72, 0), lean=0, chest=-2, neck=2)
    E = n2 + 6
    for q in range(t + 8, E + 1):
        u = smooth(t + 8, A, q)
        c = K.pose(q)["chest"]
        B.k(q, "l", x=200 + (c[0] + 4 - 200) * u, h=70 + (-c[1] + 84 - 70) * u, pitch=-90 * u)
    B.k(A, lean=-6, chest=-10, neck=-20, rh=(-40, 60, 0), lh=(30, 66, 0), ra=(-20, -96, 0), la=(-34, -90, 0))
    vur_ = []
    for i, q in enumerate(range(A + 10, E - 6, 11)):            # semsiyeye inen toplar
        x = B.v("x", q) + r.uniform(-60, 70)
        y = B.v("h", q) + 12
        L.append((q, x, 15, y))
        vur_.append((q, x, y))
        B.k(q, neck=-20, rh=(-40, 60, 0)), B.k(q + 3, neck=16, rh=(-30, 30, 0), lh=(50, 30, 0), ra=(20, -92, 0)), B.k(q + 8, neck=-20, ra=(-20, -96, 0), lh=(30, 66, 0))

    def ciz(dr, q, n_):
        for p in L:
            T, x, w = p[:3]
            y1 = p[3] if len(p) > 3 else 0
            if T - 26 < q < T:
                dr.top((x - (T - q) * 5, -y1 - (T - q) * 34 - w, 0), w)
            elif T <= q < T + 5:
                a = (q - T) / 5
                for g in (-1, 0, 1):
                    dr.seg((x + g * 26 * a, -y1 - 10 - 30 * a * (2 - abs(g)), 0), (x + g * 40 * a, -y1 - 14 - 44 * a * (2 - abs(g)), 0), 6 * (1 - a) + 1, BLU)
    S.arka_.append(ciz)
    # semsiyeyi atar
    kes(K, E), kes(B, E)
    K.k(E + 5, h=70, lean=-12, rh=(-30, 60, 0), lh=(10, 66, 0))
    K.k(E + 10, "hit", rh=(66, 40, 0), lh=(70, 30, 0))
    K.k(E + 10, h=92, lean=24)
    B.k(E + 5, x=B.v("x", E) - 20)
    yay(B, E + 10, E + 34, 380, 13, 330)
    B.k(E + 10, pitch=-90), B.k(E + 34, "l", pitch=-450), B.k(E + 34.01, "l", pitch=-90)
    B.k(E + 22, lean=26, chest=26, neck=20, ra=(40, -44, 0), la=(46, -40, 0), rh=(40, -20, 0), lh=(46, -24, 0))
    S.yere(B, E + 34, 380, 1, 40)
    # siyah elini uzatip bakar: yagmur dinmis; tam o an son top kafasina
    kes(K, E + 40)
    K.k(E + 48, rh=(52, -10, 0), lh=(-10, -70, 0), lean=0, chest=-4, neck=-20, h=97)
    F = E + 72
    F += F % 2
    hd = K.pose(F)["head"]
    L.append((F, hd[0], 26, -hd[1] + 18))
    kes(K, F)
    K.k(F + 3, h=70, lean=24, chest=24, neck=30)
    K.k(F + 12, h=80, lean=14, chest=16, neck=16, rh=(4, 20, 0))
    carp(S, F, (hd[0], hd[1] - 20), 70, 8)
    S.cek = [(0, dict(x=0, s=1)), (E + 12, dict(max=1.1)), (E + 42, dict(kim="K", max=1.7))]
    return S.kareler(F + 24), S.hata


def merdiven():
    """Merdivenden asagi inerek dovus; sonunda ikisi yuvarlanir."""
    S, K, B = bas(-150, 40, 16)
    BW_, BH = 74, 44
    z = lambda x, t=0: -BH * math.floor(max(-6 * BW_, min(x, 27 * BW_)) / BW_)
    ys = lambda x, t=0: -BH * (max(-6 * BW_, min(x, 27 * BW_)) / BW_ - .5)

    def yer(x, t):                                              # basamak: govde egimle, ayak basamaga
        return z(x)
    K.yer = B.yer = yer
    t = 6
    for a, d, tur, tep, kw in ((K, B, "kros", "", dict(it=60)), (K, B, "alcak", "", dict(it=40)), (B, K, "kroki", "egil", dict(bos=1)), (K, B, "cift", "karin", dict(it=90)), (K, B, "tersel", "", dict(it=80)),
                               (B, K, "karin", "", dict(it=-40)), (B, K, "yuksek", "blok", dict(it=10)), (K, B, "kafa", "", dict(it=70)), (K, B, "balta", "tepe", {}), (K, B, "omuz", "karin", dict(it=110)), (K, B, "dirsek", "", dict(it=70))):
        t += 14 + (6 if tur in ("cift", "yuksek", "balta") else 0)
        t += t % 2
        S.vur(a, d, t, tur, tep, w=8, **kw)
    # beyaz siyahi yakalar, birlikte yuvarlanirlar
    A = t + 14
    kes(B, A - 8), kes(K, A - 8)
    x0 = (K.v("x", A) + B.v("x", A)) / 2
    B.k(A, x=x0 + 34, rh=(50, -10, 0), lh=(54, 0, 0), lean=20)
    K.k(A, x=x0 - 34, rh=(50, -10, 0), lh=(54, 0, 0), lean=20)
    B.k(A + 4, lean=-20)
    N = 96
    for f, g in ((K, 0), (B, math.pi)):
        f.k(A + 6, air=0), f.k(A + 8, air=1, ra=(26, -46, 0), la=(34, -40, 0), rh=(44, -10, 0), lh=(48, -20, 0), lean=26, chest=20, neck=10)
        s = yon(f, A)
        for q in range(A + 8, A + N + 1):
            u = q - A - 8
            a = u * .27
            xx = x0 + 11.5 * u
            hop_ = 26 * abs(math.sin(a * 1.5))
            f.k(q, "l", x=xx - 34 * math.cos(a + g), pitch=s * math.degrees(a))
            f.k(q, "l", h=74 + hop_ + 40 * math.sin(a + g) + ys(xx) - z(xx - 34 * math.cos(a + g)))
        f.k(A + N, "l", pitch=f.v("pitch", A + N))
    for i, q in enumerate(range(A + 18, A + N, 12)):
        q += q % 2
        xx = x0 + 11.5 * (q - A - 8)
        carp(S, q, (xx, -ys(xx)), 50, 6, stop=0)
        S.efk.append(lambda dr, t_, n, q=q, xx=xx: dr.scuff(xx, n, 1, -1) if 0 else None)
    E = A + N
    X = x0 + 11.5 * (N - 8)
    for f, d in ((K, -150), (B, 150)):
        kes(f, E)
        p = f.v("pitch", E)
        s = yon(f, E)
        f.k(E, "l", pitch=p % 360 - 360 if s < 0 else p % 360 - 360)
        yay(f, E, E + 14, X + 60 + d, 12 , 90)
        f.k(E + 14, pitch=-90 if s * d < 0 else 90)
        f.k(E + 14, rh=(6, 70, 0), lh=(30, 40, 0), ra=(4, -99, 0), la=(-2, -76, 0) if s * d < 0 else (-20, -94, 0), lean=0, chest=0, neck=0)
    E2 = E + 14 + (E % 2)
    carp(S, E2, (X + 60, -z(X)), 110, 18, bw=3)

    def bas_ciz(dr, t_, n):
        for i in range(-6, 27):
            x, y = i * BW_, BH * i
            if abs(x - dr.cam.C[0]) < 760:
                dr.seg((x, y + 9, 0), (x + BW_, y + 9, 0), 5, BLACK)
                dr.seg((x + BW_, y + 9, 0), (x + BW_, y + BH + 9, 0), 5, BLACK)
        dr.seg((27 * BW_, 27 * BH + 9, 0), (27 * BW_ + 1500, 27 * BH + 9, 0), 5, BLACK)
    S.arka_.append(bas_ciz)
    # yatarken ikisi de yumrugunu kaldirip birbirine uzatir, yetismez
    for f in (K, B):
        f.k(E2 + 16, neck=10)
        f.k(E2 + 24, lh=(50, 30, 0)), f.k(E2 + 34, lh=(50, 30, 0)), f.k(E2 + 40, lh=(10, 70, 0))
    ort = [(K.v("x", q) + B.v("x", q)) / 2 for q in range(0, int(E2) + 60)]
    m = [sum(ort[max(0, min(len(ort) - 1, i + j))] for j in range(-14, 15, 4)) / 8 for i in range(len(ort))]
    xm = lambda t_: m[int(t_)] + (t_ - int(t_)) * (m[min(len(m) - 1, int(t_) + 1)] - m[int(t_)])
    S.cek = [(0, dict(zy=0, cizgisiz=1, yol=lambda t_: (xm(t_), -ys(min(xm(t_), 27 * BW_)) - 70, 1.2)))]
    S.zemsiz = 1
    return S.kareler(E2 + 46), S.hata


def tahta():
    """Tahterevalli: her inis oburunu daha yuksege firlatir."""
    S, K, B = bas(-176, 176, 17)
    TH = [(0, 0)]
    ac = lambda t: curve_(TH, t)
    PY, HL = 46, 215
    zz = lambda x, t: max(0, PY - x * math.tan(math.radians(ac(t))) + 6) if abs(x) < HL + 8 else 0
    K.yer = B.yer = lambda x, t: zz(x, t)
    mx = 12
    # olaylar: (t, inen, tepe)
    kes(K, 4)
    zipla(K, 6, 16, -180, 230)
    t = 26
    f, o, tepe = K, B, 330
    TH += [(24, 0)]
    olay = []
    for i in range(6):
        sgn = -1 if f is K else 1                               # inen taraf asagi: solda -aci
        TH += [(t, TH[-1][1]), (t + 3, sgn * mx)]
        carp(S, t + t % 2, (f.v("x", t), -40), 56, 9, stop=0)
        S.efk.append(("toz", t, sgn * 200, 1))
        kes(f, t)
        f.k(t + 3, h=56, lean=26, chest=16, neck=-14, rh=(-30, -40, 0), lh=(-20, -50, 0), pitch=0)
        f.k(t + 14, h=90, lean=2, chest=0, neck=-24, rh=(20, -40, 0), lh=(30, -40, 0))
        kes(o, t + 1)
        N = 24 + 6 * i
        x = o.v("x", t)
        o.k(t + 2, air=0), o.k(t + 3, air=1, ra=(-16, -90, 0), la=(14, -90, 0))
        d = yon(o, t)
        yay(o, t + 2, t + 2 + N, -sgn * 180, 70, tepe)
        poz_ = [dict(rh=(-40, 50, 0), lh=(40, 50, 0), lean=-6, chest=-6), dict(rh=(30, -30, 0), lh=(36, -34, 0), lean=26, chest=26, ra=(30, -44, 0), la=(40, -40, 0)), dict(rh=(60, 0, 0), lh=(-60, 0, 0), ra=(50, -70, 0), la=(-50, -70, 0))][i % 3]
        o.k(t + 2 + N // 2, **poz_)
        o.k(t + 2, "l", pitch=0), o.k(t + 2 + N, "l", pitch=(0, 360, 0, -360, 720, -720)[i])
        o.k(t + 2 + N + .01, "l", pitch=0)
        o.k(t + 2 + N, air=1, ra=(-25, -70, 0), la=(25, -70, 0), rf=(-sgn * 180 - d * 25, 0, 0), lf=(-sgn * 180 + d * 25, 0, 0))
        o.k(t + 2 + N + .01, air=0)
        t = t + 2 + N
        t += t % 2
        f, o = o, f
        tepe += 110
    # simdi beyaz yukarida kalir; siyah cekilir, tahtayi kendi basar
    # (f: az once inen, o: firlayacak olan)
    S.efk.append(lambda dr, q, n: None)
    sgn = -1 if f is K else 1
    TH += [(t, TH[-1][1]), (t + 3, sgn * mx * 1.2)]
    kes(f, t), kes(o, t + 1)
    f.k(t + 3, h=50, lean=30, chest=16, neck=-14)
    f.k(t + 14, h=92, lean=0, neck=-30, chest=0, rh=(20, -40, 0), lh=(30, -40, 0))
    x = o.v("x", t)
    o.k(t + 2, air=0), o.k(t + 3, air=1, ra=(-10, -96, 0), la=(10, -96, 0), rh=(-20, 70, 0), lh=(20, 72, 0))
    o.k(t + 2, "l", h=80), o.k(t + 16, "l", h=1300)
    Z = t + 78
    Z += Z % 2
    fx = f.v("x", t)
    ust(S, t + 26, f, T_SORU, 24)
    kes(f, t + 54)
    f.k(t + 60, neck=-34)
    ust(S, t + 56, f, T_UNL, 18)
    o.k(Z - 14, "l", x=x, h=1300), o.k(Z - 13, "l", x=fx, h=1200), o.k(Z, "l", h=200)
    o.k(Z - 12, pitch=0, ra=(20, -96, 0), la=(-30, -60, 0), rh=(-40, 40, 0), lh=(40, 50, 0))
    TH += [(Z, sgn * mx * 1.2), (Z + 2, 0)]
    carp(S, Z, (fx, -150), 130, 22, bw=4, stop=2)
    KIR = [Z]
    kes(f, Z)
    f.k(Z + 3, h=12, pitch=-90 if 1 else 0, air=1, ra=(4, -99, 0), la=(-2, -76, 0), rh=(-30, 60, 0), lh=(40, 50, 0), lean=0, chest=0, neck=8)
    kes(o, Z)
    yay(o, Z, Z + 20, 0, 70, 240)
    o.k(Z + 20, "l", pitch=360 * yon(o, Z)), o.k(Z + 20.01, "l", pitch=0)
    o.k(Z + 10, lean=26, chest=20, ra=(30, -44, 0), la=(40, -40, 0))
    in_(o, Z + 20, 0, yon(o, Z))
    K.yer = B.yer = lambda x, t: zz(x, t) if t < Z else 0

    def ciz(dr, q, n):
        c = (0x50, 0x50, 0x58)
        if q < Z:
            a = math.radians(ac(q))
            dr.seg((-HL * math.cos(a), -PY - HL * math.sin(a) + 4, 0), (HL * math.cos(a), -PY + HL * math.sin(a) + 4, 0), 13, c)
            dr.seg((0, -PY + 10, 0), (-26, 0, 0), 9, BLACK), dr.seg((0, -PY + 10, 0), (26, 0, 0), 9, BLACK)
        else:
            u = min(1, (q - Z) / 10)
            for g in (-1, 1):
                dr.seg((g * (30 + 150 * u), -4 - 90 * math.sin(math.pi * u), 0), (g * (150 + 210 * u), -4 - 60 * math.sin(math.pi * u), 0), 13, c)
            dr.seg((0, -PY + 10, 0), (-26, 0, 0), 9, BLACK), dr.seg((0, -PY + 10, 0), (26, 0, 0), 9, BLACK)
    S.arka_.append(ciz)
    S.cek = [(0, dict(x=0, s=1.35)), (64, dict(x=0, s=1.0)), (124, dict(x=0, s=.78)), (t + 18, dict(x=0, s=1.25))]
    return S.kareler(Z + 44), S.hata


def kalem():
    """Siyah kalemle cizer: bomba, ors. Beyaz mavi kalemle karsilik verir."""
    S, K, B = bas(-270, 205, 18)
    S.hiz = 26

    def cizgi(P, t0, t1, col, w=7, son=9999, kay=None):
        """P'yi t0..t1 arasi uctan uca cizer."""
        D = [0]
        for a, b in zip(P, P[1:]):
            D.append(D[-1] + math.dist(a, b))

        def fn(dr, t, n):
            if not t0 <= t < son:
                return
            m = D[-1] * min(1, (t - t0) / (t1 - t0))
            d = kay(t) if kay else (0, 0)
            for i, (a, b) in enumerate(zip(P, P[1:])):
                if D[i] < m:
                    u = min(1, (m - D[i]) / max(1e-6, D[i + 1] - D[i]))
                    dr.seg((a[0] + d[0], a[1] + d[1], 0), (a[0] + (b[0] - a[0]) * u + d[0], a[1] + (b[1] - a[1]) * u + d[1], 0), w, col)
        S.efk.append(fn)

        def uc(t):
            m = D[-1] * max(0, min(1, (t - t0) / (t1 - t0)))
            for i, (a, b) in enumerate(zip(P, P[1:])):
                if m <= D[i + 1]:
                    u = (m - D[i]) / max(1e-6, D[i + 1] - D[i])
                    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, 0)
            return (*P[-1], 0)
        return uc
    daire = lambda c, r, n=22, a0=-1.57: [(c[0] + r * math.cos(a0 + math.tau * i / n), c[1] + r * math.sin(a0 + math.tau * i / n)) for i in range(n + 1)]
    kal = []

    def kalem_(f, col, t0, t1):
        def fn(dr, t, n):
            if t0 <= t < t1:
                h, s = f.pose(t)["hr"], yon(f, t)
                a, b = add(h, (s * 22, -14, 0)), add(h, (-s * 30, 20, 0))
                dr.seg(add(h, (s * 14, -9, 0)), b, 10, (0xF0, 0xB4, 0x20)), dr.seg(add(h, (s * 14, -9, 0)), a, 10, col, wb=2, parts=3)
        S.efk.append(fn)
    kalem_(K, BLACK, 10, 330)
    elk = lambda uc, s: (lambda t: add(uc(t), (-s * 22, 14, 0)))
    # bomba
    c = (-196, -110)
    u1 = cizgi(daire(c, 34), 18, 40, BLACK, 7, 66)
    u2 = cizgi([(c[0] + 10, c[1] - 34), (c[0] + 16, c[1] - 50), (c[0] + 30, c[1] - 58)], 42, 50, BLACK, 5, 66)
    K.touch(18, 40, "rh", elk(u1, 1), 1), K.touch(42, 50, "rh", elk(u2, 1), 2)
    K.k(20, lean=10, h=88), K.k(50, lean=6)
    ust(S, 30, B, T_SORU, 22)
    # icini doldurup firlatir; beyaz mavi kalemle kalkan cizer
    top_(S, 52, 66, lambda t: (*c, 0), lambda t: 37 * smooth(52, 56, t), BLACK)
    kes(K, 56)
    K.k(62, rh=(20, 10, 0), lean=-10)
    K.k(66, "hit", rh=(74, 10, 0)), K.k(66, lean=20)
    K.k(76, **GR(K))
    V = 92
    top_(S, 66, V, lambda t: lerp((*c, 0), (120, -120, 0), (t - 66) / (V - 66))[:1] + (-120 - 170 * math.sin(math.pi * (t - 66) / (V - 66)), 0), lambda t: 37, BLACK)
    kalem_(B, BLU, 58, 330)
    u3 = cizgi([(150, -226), (130, -120), (150, -14)], 72, 86, BLU, 13, V + 2)
    B.touch(72, 86, "rh", elk(u3, -1), 2)
    B.k(72, lean=14), B.k(90, lean=-6)
    carp(S, V, (118, -120), 120, 18, bw=3, stop=1)
    kes(B, V)
    B.k(V + 8, x=215, h=80, lean=-10)
    ayak(B, V, V + 8, 215, -1)
    # beyaz siyahin ustune ors cizer
    kes(B, V + 14)
    t = V + 18
    os = [(-60, 0), (60, 0), (40, -22), (22, -22), (22, -48), (64, -60), (64, -78), (-78, -78), (-40, -54), (-22, -48), (-22, -22), (-40, -22), (-60, 0)]
    OY, OX = -330, -262
    B.k(t, rh=(40, 50, 0), neck=-14)
    B.k(t + 26, rh=(56, 44, 0))
    for i in range(6):
        B.k(t + 3 + i * 4, rh=(44 + 14 * (i % 2), 54 - 16 * (i % 2), 0))
    D0 = t + 32
    yer_ = lambda q: OY + max(0, q - D0) ** 2 * 1.4
    Zt = D0 + 14
    kx = K.v("x", D0)
    cizgi([(OX + a, OY + b) for a, b in os], t + 2, t + 26, BLU, 8, Zt, lambda q: (0, yer_(q) - OY))

    def dolgu(dr, q, n):
        if t + 26 <= q < Zt:
            y = yer_(q)
            dr.seg((OX - 40, y - 8, 0), (OX + 40, y - 8, 0), 22, BLU), dr.seg((OX, y - 14, 0), (OX, y - 60, 0), 44, BLU), dr.seg((OX - 60, y - 66, 0), (OX + 54, y - 66, 0), 26, BLU)
    S.efk.append(dolgu)
    ust(S, t + 8, K, T_SORU, 14)
    kes(K, t + 24)
    K.k(t + 28, neck=-34)
    # siyah son anda ustune yay (trambolin) cizer, ors geri seker
    kes(K, t + 30)
    K.touch(t + 31, D0 + 8, "rh", lambda q: (OX - 60 + 120 * (q - t - 31) / 9, -232, 0), 2)
    Zt += Zt % 2
    yay_ = [(OX - 66 + 11 * i, -238 + (14 if i % 2 else -6)) for i in range(13)]
    cizgi(yay_, t + 31, t + 40, BLACK, 7, Zt + 18)
    carp(S, Zt, (OX, -240), 80, 10)
    W_ = Zt + 26
    W_ += W_ % 2
    bx = B.v("x", W_)

    def sek(dr, q, n):
        if Zt <= q < W_:
            v = (q - Zt) / (W_ - Zt)
            x, y = OX + (bx - OX) * v, -250 + (-190 + 250) * v - 260 * math.sin(math.pi * v)
            a = v * 9
            P = [(x + (px * math.cos(a) - (py + 40) * math.sin(a)), y + px * math.sin(a) + (py + 40) * math.cos(a)) for px, py in os]
            for p, r_ in zip(P, P[1:]):
                dr.seg((*p, 0), (*r_, 0), 12, BLU)
            dr.seg(((P[7][0] + P[2][0]) / 2, (P[7][1] + P[2][1]) / 2, 0), (x, y, 0), 48, BLU)
    S.efk.append(sek)
    ust(S, Zt + 8, B, T_UNL, 14)
    kes(B, Zt + 6), B.k(Zt + 14, neck=-30, lean=-8, rh=(10, 60, 0))
    carp(S, W_, (bx, -180), 130, 20, bw=3, stop=1)
    kes(B, W_)
    B.k(W_ + 4, h=11, pitch=-90, air=1, ra=(4, -99, 0), la=(40, -70, 0), rh=(-40, 40, 0), lh=(50, 30, 0), lean=0, chest=0, neck=4)
    # siyah kapi cizip icinden gecer, beyazin arkasinda acilir
    e = W_ + 22
    kes(K, e - 10), gard(K, e - 10, 6)
    kp = lambda x: [(x, 4), (x, -200), (x + 96, -200), (x + 96, 4)]
    x1 = K.v("x", e) + 50
    u4 = cizgi(kp(x1), e, e + 20, BLACK, 7, e + 78)
    K.touch(e, e + 20, "rh", elk(u4, 1), 2)
    S.arka_.append(lambda dr, q, n: dr.seg((x1 + 48, -160, 0), (x1 + 48, -34, 0), 82, BLACK) if e + 22 <= q < e + 78 else None)
    g = yuru(K, e + 24, x1 + 48, 8, 40)
    S.gizli.append((K, g, g + 18))
    b = S.kalk(B, e + 8, "takla")
    ust(S, g + 2, B, T_SORU, 14)
    x2 = min(395, B.v("x", g) + 90)
    cizgi(kp(x2), g + 6, g + 12, BLACK, 7, e + 110)
    S.arka_.append(lambda dr, q, n: dr.seg((x2 + 48, -160, 0), (x2 + 48, -34, 0), 82, BLACK) if g + 12 <= q < e + 110 else None)
    koy(K, g + 14, x2 + 48, -1)
    gard(K, g + 18, 4)
    q = S.vur(K, B, g + 34, "itme", (260, 120, 20), agir=1, w=9)
    S.bw[q] = 2
    S.cek = [(0, dict(x=0, s=1.05))]
    return S.kareler(q + 36), S.hata


def boks():
    """Ringde uc kisa raunt; ipten sekme."""
    S, K, B = bas(-330, 330, 19)
    RX = 455
    ses = lambda t, s: S.efk.append(("satir", t, s, (0, -430, 0), 54, 24))
    gX = {}

    def ring(dr, t, n):
        for y in (70, 116, 162):
            P = []
            for g in (-1, 1):
                e = 0
                for T, s_ in ger:
                    if s_ == g and T <= t < T + 14:
                        e = 74 * math.sin(math.pi * (t - T) / 14)
                P.append((g * (RX + e), e))
            dr.seg((-RX, -y, 0), (P[0][0], -y + 4, 0), 4, BLU), dr.seg((P[1][0], -y + 4, 0), (RX, -y, 0), 4, BLU)
            dr.seg((-RX, -y, 0), (RX, -y, 0), 4, BLU)
        for g in (-1, 1):
            dr.seg((g * RX, 6, 0), (g * RX, -186, 0), 15, BLACK)
    ger = []
    S.arka_.append(ring)
    ses(4, "ROUND 1")
    t1 = kos(K, 26, -80)
    kos(B, 26, 80)
    t = S.seri(K, B, t1 - 4, [("jab",), ("jab", "blok"), ("kros",), ("karin",)], 12)
    t = S.seri(B, K, t, [("dirsek", "blok"), ("aparkat", "yuz", dict(it=60)), ("kroki",), ("jab",)], 12)
    t = S.vur(B, K, t + 14, "cift", "yok", w=8)
    # siyah iplere: gerilir, geri firlar
    d = yon(B, t)
    kes(K, t)
    x0 = K.v("x", t)
    g = 1 if d > 0 else -1
    n = max(8, int(abs(g * RX - x0) / 26))
    K.k(t + 3, lean=26, chest=20, neck=10, h=84, rh=(50, -10, 0), lh=(56, -4, 0))
    K.k(t + n, x=g * (RX - 10), lean=-4, chest=-6, h=90, rf=(g * (RX - 60), 0, 0), lf=(g * (RX - 90), 0, 0))
    ger.append((t + n - 2, g))
    K.k(t + n + 5, x=g * (RX + 48), lean=-16, chest=-14, neck=-10)
    v = t + n + 12
    xb = B.v("x", v)
    K.k(v, "l", x=g * (RX - 40), lean=20, h=84)
    kes(K, v)
    v2 = kos(K, v, xb + g * 110, 4, 74)
    v2 += v2 % 2
    kes(B, v2 - 10)
    B.k(v2 - 6, lean=-4, rh=(-30, -10, 0))
    S.vur(K, B, v2 + 4, "omuz", (170, 90, 12), agir=1, w=5)
    S.bw[v2 + 4] = 2
    # sayim
    c = v2 + 24
    for i in range(3):
        S.efk.append(("satir", c + i * 12, str(i + 1), (0, -430, 0), 64, 10))
    e = S.kalk(B, c + 22, "diz")
    # ikinci raunt: beyaz ipe cikar, ustune atlar
    r2 = e + 4
    ses(r2, "ROUND 2")
    gard(K, c, 8)
    xk0 = K.v("x", r2)
    s = 1 if B.v("x", r2) > xk0 else -1
    don(B, r2, s)
    q = kos(B, r2 + 2, s * (RX - 50), 5, 70)
    q = hop(B, q, 10, s * RX, 186, 130)
    don(B, q - 4, -s)
    kes(B, q)
    B.k(q + 6, h=95, lean=0, chest=-4, neck=0, rh=(-20, 70, 0), lh=(20, 72, 0))
    ust(S, q, K, T_UNL, 16)
    kes(B, q + 14)
    xk = xk0
    gard(K, q - 6, 6, xk)
    J = q + 14
    B.k(J + 4, h=66, lean=20), B.k(J + 5, air=0), B.k(J + 6, air=1)
    L_ = J + 24
    yay(B, J + 5, L_, xk + s * 30, 60, 190)
    B.k(J + 5, "l", zem=186), B.k(L_, "l", zem=0)
    B.k(J + 14, pitch=60, rh=(40, 60, 0), lh=(-30, 60, 0), ra=(-30, -90, 0), la=(-10, -96, 0), lean=-6, chest=-10, neck=-20)
    B.k(L_, pitch=84)
    # siyah kenara cekilir: beyaz yere yapisir
    S.kac(K, L_ - 4, "adim", -s)
    kes(K, L_ - 14)
    K.k(L_ - 4, x=xk - s * 150, h=88, lean=0)
    ayak(K, L_ - 14, L_ - 4, xk - s * 150, yon(K, L_ - 14))
    B.k(L_ + 2, h=11, pitch=90, neck=-6, rh=(20, 74, 0), lh=(-30, 66, 0))
    L_ += L_ % 2
    carp(S, L_, (xk, 0), 100, 16, bw=2)
    S.efk.append(("toz", L_, xk, 1))
    # ucuncu
    B.k(L_ + 14, neck=-20)
    r3 = L_ + 18
    kes(B, r3)
    x = B.v("x", r3)
    sb = yon(B, r3)
    B.k(r3 + 8, h=30, pitch=70, chest=-8, neck=-24, rh=(66, -8, 0), lh=(68, -2, 0), ra=(4, -96, 0), la=(-4, -96, 0))
    B.k(r3 + 16, air=1, rf=(x - sb * 30, 0, 0), lf=(x + sb * 30, 0, 0), pitch=20, h=46, ra=(-34, -40, 0), la=(20, -42, 0), rh=(34, -62, 0), lh=(20, -66, 0), lean=20)
    B.k(r3 + 18, air=0)
    B.k(r3 + 26, pitch=0, **GR(B))
    ses(r3 + 4, "ROUND 3")
    don(B, r3 + 28, 1 if K.v("x", r3 + 28) > B.v("x", r3 + 28) else -1)
    t = r3 + 24
    t = S.seri(B, K, t, [("tersel",), ("alcak",), ("kroki", "egil", dict(bos=1))], 13)
    t = S.seri(K, B, t, [("dirsek",), ("karin2",), ("jab",), ("jab",), ("jab",), ("kros",), ("aparkat", (40, 230, 24), dict(agir=1))], 11)
    S.bw[t] = 3
    ses(t + 30, "K.O.!")
    kes(K, t + 28)
    K.k(t + 36, h=96, lean=-4, chest=-6, neck=-6, rh=(6, 76, 0), lh=(-10, -66, 0))
    S.cek = [(0, dict(x=0, s=1.0, zy=680))]
    return S.kareler(t + 58), S.hata


def imlec():
    """Pivot'un kendi imleci figurleri cekistirir; ikisi birlesip imleci doverler."""
    S, K, B = bas(-150, 170, 20)
    S.hiz = 26
    C = [(0, (700, -500)), (20, (700, -500)), (40, (-138, -176))]
    im = lambda t: (curve_([(a, p[0]) for a, p in C], t), curve_([(a, p[1]) for a, p in C], t), 0)
    ust(S, 34, K, T_SORU, 14)
    kes(K, 30), K.k(36, neck=-24)
    don(B, 30, -1)
    sec = [(42, 128, K), (166, 236, B)]                         # secili figur: eklemlerde kirmizi noktalar

    def tut(f, t0, t1, yol, kol="head"):
        """Imlec kafadan tutar: figur altinda sallanir."""
        kes(f, t0)
        f.k(t0, air=0), f.k(t0 + 3, air=1, ra=(-6, -96, 0), la=(12, -92, 0), rh=(4, -76, 0), lh=(16, -72, 0), lean=0, chest=0, neck=0)
        for q in range(t0, t1 + 1):
            p, p0 = yol(q), yol(q - 5)
            sal = max(-50, min(50, (p[0] - p0[0]) * 1.6)) * yon(f, t0)
            a = math.radians(sal)
            u = smooth(t0, t0 + 4, q)
            X = p[0] - 87 * math.sin(a) * yon(f, t0)
            Y_ = -p[1] - 87 * math.cos(a)
            f.k(q, "l", x=f.v("x", t0) * (1 - u) + X * u if q < t0 + 4 else X, h=max(20, 91 * (1 - u) + Y_ * u if q < t0 + 4 else Y_), pitch=sal * u)
    C += [(44, (-138, -176)), (56, (-138, -430)), (66, (-330, -380)), (78, (120, -420)), (90, (-300, -400)), (102, (-60, -440)), (112, (-60, -430))]
    yk = lambda q: im(q)
    tut(K, 44, 128, yk)
    C.sort()
    # kolunu bacagini tek tek cevirir (Pivot'ta poz verir gibi)
    C += [(116, (-20, -360)), (122, (-60, -430)), (128, (-60, -430))]
    tut(K, 44, 112, yk)
    kes(K, 112)
    K.k(116, lh=(74, 20, 0)), K.k(119, lh=(74, 20, 0)), K.k(121, rh=(-74, 20, 0)), K.k(124, rh=(-74, 20, 0)), K.k(126, ra=(-90, -40, 0)), K.k(128, ra=(-90, -40, 0))
    C += [(132, (40, -500)), (166, (170, -190))]
    S.firlat(K, 130, -1, 60, K.v("h", 130) + 4, 16, 20)
    # beyaz guler, sira ona gelir
    kes(B, 60)
    B.k(66, rh=(60, 30, 0), lean=-6, neck=-10)
    for i in range(5):
        B.k(72 + i * 8, chest=-10, neck=-18), B.k(76 + i * 8, chest=6, neck=0)
    gard(B, 134, 8, neck=-14)
    ust(S, 150, B, T_UNL, 14)
    C += [(170, (170, -178)), (184, (170, -420)), (196, (-40, -300)), (208, (330, -440)), (220, (60, -240)), (236, (260, -430)), (240, (260, -430))]
    C.sort()
    tut(B, 168, 236, yk)
    for i, q in enumerate(range(176, 236, 10)):
        B.k(q, rh=(-60 + 120 * (i % 2), 20, 0), lh=(60 - 120 * (i % 2), 10, 0), ra=(-50 + 90 * (i % 2), -80, 0))
    S.firlat(B, 238, 1, 40, B.v("h", 238) + 4, 18, 10)
    C += [(262, (60, -470)), (300, (30, -430)), (330, (60, -450))]
    # goz goze gelirler: ortak dusman
    e1 = S.kalk(K, 176, "otur")
    e2 = S.kalk(B, 270, "kip")
    gard(K, e2 - 10, 6)
    don(K, e2, 1), don(B, e2, -1)
    for f in (K, B):
        kes(f, e2 + 4)
        f.k(e2 + 10, neck=4), f.k(e2 + 18, neck=-26), f.k(e2 + 24, neck=-26)
    # siyah beyazi basamak yapip firlatir, beyaz imleci yakalayip asagi ceker
    t = e2 + 28
    kes(K, t)
    K.k(t + 8, h=66, lean=24, rh=(40, -56, 0), lh=(46, -56, 0), neck=-20, x=-60)
    ayak(K, t, t + 8, -60, 1, 34)
    q = kos(B, t, 10, 5, 66)
    q = max(q, t + 10)
    kes(B, q)
    B.k(q + 4, h=90, rf=(-16, -44, 0), lean=10, x=2)
    K.k(q + 4, h=62, rh=(40, -56, 0)), K.k(q + 9, h=97, lean=-8, rh=(40, 50, 0), lh=(46, 50, 0))
    B.k(q + 6, air=0), B.k(q + 8, air=1, ra=(0, -96, 0), la=(-10, -90, 0))
    G = q + 22
    C = [c for c in C if c[0] < q]
    C += [(q, (60, -450)), (G, (70, -470)), (G + 16, (70, -110)), (G + 20, (70, -120))]
    B.k(G, "l", x=60, h=330)
    B.k(q + 8, "l", h=110)
    B.k(G, rh=(8, 76, 0), lh=(-4, 74, 0))
    for j in range(G, G + 17):
        B.k(j, "l", x=im(j)[0] + 40, h=max(74, -im(j)[1] - 140))
    V = G + 16
    V += V % 2
    carp(S, V, (70, -40), 90, 14, bw=2)
    kes(B, V)
    in_(B, V + 1, 110, yon(B, V), 74)
    # sirayla tekme tokat: top gibi atarlar
    kes(K, V)
    gard(K, V, 6, -90)
    t = V + 16
    don(B, t - 6, -1)
    D = [(K, "yuksek"), (B, "kros"), (K, "kros"), (B, "yuksek"), (K, "cift"), (B, "dirsek"), (K, "aparkat")]
    C += [(t - 4, (30, -130))]
    for i, (f, tur) in enumerate(D):
        q = t + i * 11
        q += q % 2
        s = yon(f, q)
        x = f.v("x", q - 8)
        kes(f, q - 7)
        if tur == "yuksek":
            f.k(q - 3, rf=(x + s * 40, -80, 0), lean=-10), f.k(q, "hit", rf=(x + s * 88, -138, 0)), f.k(q, lean=-28, h=97), f.k(q + 8, rf=(x - s * 25, 0, 0), **GR(f))
        else:
            f.k(q - 3, rh=(-20, -30, 0), lean=-6), f.k(q, "hit", rh=(74, 4, 0) if tur != "aparkat" else (40, 50, 0), lh=(70, -10, 0) if tur == "cift" else (10, -40, 0)), f.k(q, lean=18), f.k(q + 8, **GR(f))
        carp(S, q, im(q - 2) if 0 else (x + s * 100, -140), 56, 6, s, stop=1)
        C += [(q, (x + s * 104, -140 if tur != "aparkat" else -150))]
        t_ = q
    x = C[-1][1][0]
    C += [(t_ + 12, (30, -520)), (t_ + 26, (20, -180))]
    # birlikte: iki yandan ayni anda
    Z = t_ + 26
    for f in (K, B):
        s = yon(f, Z)
        kes(f, Z - 10)
        f.k(Z - 5, rh=(-30, -20, 0), lean=-10, x=20 - s * 118)
        f.k(Z, "hit", rh=(77, 5, 0)), f.k(Z, lean=16, chest=9, neck=-8)
        ayak(f, Z - 10, Z - 2, 20 - s * 118, s, 34)
    Z += Z % 2
    carp(S, Z, (20, -160), 140, 22, bw=5, stop=2)

    def ok(dr, t, n):
        p = im(t)
        PP = [(0, 0), (0, 74), (17, 58), (29, 84), (42, 78), (30, 53), (53, 53)]
        if t < Z:
            for a, b, f in sec:
                if a <= t < b:
                    R = f.pose(t)
                    for j in ("hip", "belly", "chest", "er", "hr", "el", "hl", "kr", "fr", "kl", "fl"):
                        dr.seg(R[j], add(R[j], (.1, 0, 0)), 11, (0xE6, 0x20, 0x20) if j != "hip" else (0xF0, 0x90, 0x20))
            c = dr.cam.scr(p)
            k = dr.cam.f / 6000 * .95
            from sade import cokgen
            an = 0 if t < V else .5 * math.sin(t)
            Q = [(c[0] + k * (x_ * math.cos(an) - y_ * math.sin(an)), c[1] + k * (x_ * math.sin(an) + y_ * math.cos(an))) for x_, y_ in PP]
            for tr in ((0, 1, 6), (2, 3, 4, 5)):
                cokgen(dr, [Q[i] for i in tr], BEYAZ, BEYAZ, 2)
            for a, b in zip(Q, Q[1:] + Q[:1]):
                dr.flat(a, b, 5, BLACK)
        elif t < Z + 40:
            r = random.Random(5)
            a = t - Z
            for i in range(14):
                vx, vy, w = r.uniform(-16, 16), r.uniform(8, 30), r.uniform(10, 26)
                x_, y_ = 20 + vx * a, -160 - vy * a + 1.1 * a * a
                if y_ < 0:
                    dr.seg((x_, y_, 0), (x_ + w * math.cos(a * .3 + i), y_ + w * math.sin(a * .3 + i), 0), w, BLACK)
                    dr.seg((x_, y_, 0), (x_ + w * math.cos(a * .3 + i), y_ + w * math.sin(a * .3 + i), 0), w - 6, BEYAZ)
    C.sort(key=lambda c: c[0])
    S.efk.append(ok)
    # cak! sonra ayni anda birbirlerine vururlar
    for f in (K, B):
        kes(f, Z + 12), rahat(f, Z + 12, 8)
        f.k(Z + 28, rh=(30, 40, 0))
    H_ = Z + 34
    for f in (K, B):
        s = yon(f, Z)
        f.touch(H_, H_ + 8, "rh", lambda q: (20, -196, 0), 3)
        f.k(H_ - 4, x=20 - s * 70)
        ayak(f, H_ - 14, H_ - 4, 20 - s * 70, s)
    carp(S, H_, (20, -200), 50, 0)
    for f in (K, B):
        kes(f, H_ + 14)
        f.k(H_ + 20, neck=8), f.k(H_ + 26, neck=-6)
    t = H_ + 38
    S.vur(K, B, t, "tersel", "yok", w=8)
    s = -1
    kes(B, t - 7)
    B.k(t - 3, lh=(-20, -20, 0), lean=-4), B.k(t, "hit", lh=(76, 6, 0)), B.k(t, lean=16)
    S.bw[t] = 3
    S.firlat(K, t + 1, -1, 160, 110, 16), S.firlat(B, t + 1, 1, 160, 130, 18)
    S.cek = [(0, dict(x=0, s=1.0)), (e2, dict(x=0, s=1.05)), (V + 6, dict(x=10, s=1.35)), (Z + 8, dict(x=20, s=1.4)), (t + 1, dict(max=1.15))]
    return S.kareler(t + 40), S.hata


def ayna():
    """Ayna oyunu: beyaz siyahin her hareketini aninda taklit eder, ta ki yakalanana kadar."""
    S, K, B = bas(-300, 300, 21)
    S.hiz = 24
    k = K.k
    t = yuru(K, 6, -120, 8, 45)
    P = [dict(rh=(30, 50, 0), lean=4, neck=0), dict(rh=(50, 34, 0)), dict(rh=(30, 50, 0)), dict(rh=(-10, -72, 0), neck=20, lean=16), dict(neck=-30, lean=-14, chest=-10),
         dict(neck=0, lean=0, chest=0, rh=(60, 0, 0), lh=(-60, 0, 0)), dict(rh=(-60, 0, 0), lh=(60, 0, 0)), dict(h=52, rh=(30, 60, 0), lh=(30, 60, 0), lean=10), dict(h=97, rh=(0, 76, 0), lh=(10, 76, 0), lean=0)]
    kes(K, t)
    q = t + 4
    for i, p in enumerate(P):
        k(q + 5, **p)
        q += (7, 7, 7, 14, 12, 9, 9, 10, 12)[i]
        K.hold(q, "rh", "lh", "h", "lean", "chest", "neck")
    # ziplar, doner, bacagini kaldirir
    q = zipla(K, q, 12, -120, 150, 1)
    kes(K, q)
    k(q + 5, rf=(-60, -70, 0), lean=-14, rh=(40, 20, 0), lh=(-40, 20, 0), h=97)
    k(q + 12, rf=(-60, -74, 0))
    k(q + 18, rf=(-145, 0, 0), lean=4, rh=(20, -30, 0), lh=(30, -30, 0))
    q += 20
    # yaklasir, burun buruna
    q = yuru(K, q, -58, 7, 32)
    kes(K, q)
    k(q + 6, lean=14, chest=10, neck=0)
    k(q + 16, neck=14), k(q + 22, neck=-10), k(q + 28, neck=0)
    q += 30
    q = yuru(K, q, -128, 7, 35)
    q = max(q, S.K.ch["x"][-1][0])
    # yumruk: iki yumruk tam camda bulusur
    kes(K, q)
    V = q + 12
    V += V % 2
    k(V - 5, rh=(-24, -26, 0), lean=-6, h=88)
    k(V, "hit", rh=(77, 5, 0)), k(V, lean=15, chest=10, neck=-8, x=-97)
    ayak(K, V - 8, V, -97, 1, 32)
    carp(S, V, (0, -158), 60, 8)
    k(V + 10, x=-120, h=92, lean=2, chest=4, neck=0, rh=(10, -50, 0), lh=(20, -46, 0))
    ust(S, V + 8, K, T_SORU, 18)
    # arkasini doner... beyaz da
    D = V + 34
    don(K, D, -1)
    yuru(K, D + 2, -210, 8, 45)
    F = D + 26
    kes(K, F)
    # ---- buraya kadar beyaz = aynalanmis siyah
    for n in list(K.ch):
        g = (lambda v: -v) if n in ("x", "rf_x", "lf_x") else (lambda v: 180 - v) if n == "yaw" else (lambda v: v)
        B.ch[n] = [(a, g(v), c) for a, v, c in K.ch[n]]
    B.pins = []
    # siyah hizla geri doner; beyaz hala arkasi donuk
    don(K, F + 4, 1)
    gard(K, F + 4, 5)
    kes(B, F)
    rahat(B, F, 8)
    ust(S, F + 10, K, T_UNL, 14)
    don(B, F + 24, -1)
    B.k(F + 26, neck=-10)
    ust(S, F + 26, B, T_UNL, 12)
    g = kos(K, F + 18, -130, 5, 60)
    Z = g + 14
    Z += Z % 2
    kes(K, g)
    k(g + 4, h=66, lean=20), k(g + 5, air=0), k(g + 7, air=1, ra=(20, -50, 0), la=(-10, -70, 0))
    x1 = B.v("x", F + 30)
    yay(K, g + 5, Z, x1 - 112, 120, 150)
    k(Z, "hit", ra=(98, -6, 0)), k(Z, lean=-24, neck=20)
    kir = g + 9
    carp(S, Z, (x1 - 10, -124), 100, 16, bw=3, stop=2)
    S.firlat(B, Z, 1, 200, 140, 20)
    yay(K, Z, Z + 14, x1 - 130, 66, 124)
    in_(K, Z + 14, x1 - 130, 1, 66)

    def cam(dr, q_, n):
        if q_ < kir:
            for x in (-7, 7):
                dr.seg((x, 0, 0), (x, -330, 0), 3, BLU)
            dr.seg((-14, -330, 0), (14, -330, 0), 10, BLACK), dr.seg((-14, 0, 0), (14, 0, 0), 10, BLACK)
        elif q_ < kir + 50:
            r, a = random.Random(6), q_ - kir
            for i in range(24):
                y0, vx, vy, L = r.uniform(10, 320), r.uniform(2, 17), r.uniform(-4, 10), r.uniform(12, 44)
                T = min(a, (vy + math.sqrt(vy * vy + 3.2 * y0)) / 1.6)
                x, y, an = vx * T, -y0 - vy * T + .8 * T * T, i + .35 * T
                dr.seg((x, y, 0), (x + L * math.cos(an), min(0, y + L * math.sin(an)), 0), 5, BLU)
    S.arka_.append(cam)
    S.cek = [(0, dict(x=0, s=1.35)), (D - 2, dict(x=0, s=1.3)), (Z + 1, dict(max=1.25))]
    return S.kareler(Z + 44), S.hata


def yuvarla():
    """Dev top ikisini de kovalar; kosarken bile birbirlerine vururlar, sonunda topa yapisirlar."""
    S, K, B = bas(-60, 70, 22)
    don(B, 4, 1)
    v, R = 62 / 5, 175
    N = 30
    TX = lambda t: -620 + v * 1.0 * t + 26 * smooth(0, 40, t) + 90 * smooth(60, 170, t)
    ust(S, 6, B, T_UNL, 12), ust(S, 10, K, T_UNL, 12)
    kes(K, 8), kes(B, 8)
    run(K, 10, 10 + 5 * N, K.v("x", 8), K.v("x", 8) + 62 * N, 1, 5)
    run(B, 10, 10 + 5 * N, B.v("x", 8), B.v("x", 8) + 62 * N, 1, 5)
    # kosarken itis kakis
    for t, a, d, kw, tep in ((40, K, B, dict(rh=(76, 0, 0)), -30), (58, B, K, dict(rh=(-74, 6, 0)), -40), (76, K, B, dict(lh=(74, 14, 0)), -34), (92, B, K, dict(lh=(-70, -20, 0)), 40), (106, B, K, dict(rh=(-72, 10, 0)), -40), (118, K, B, dict(rh=(70, -30, 0)), 30)):
        a.k(t, "hit", **kw)
        d.k(t, neck=-10), d.k(t + 2, neck=tep), d.k(t + 8, neck=-10)
        S.stops[t] = 0
        S.efk.append(lambda dr, q, n, t=t, d=d, a=a: dr.vurus(add(d.pose(q)["head"], (18 if a.v("x", q) > d.v("x", q) else -18, 0, 0)), int((q - t) / 2), 50, t) if t <= q < t + 6 else None)
    # siyah celme takar: beyaz kapaklanir, top alir
    A = 130
    kes(B, A)
    xb = B.v("x", A)
    K.k(A, lf=K.vec("lf", A))
    B.k(A + 2, air=0), B.k(A + 4, air=1, ra=(-60, -74, 0), la=(-40, -86, 0))
    B.k(A + 8, x=xb + 90, h=60, pitch=60, rh=(60, 20, 0), lh=(64, 10, 0), lean=0, chest=-6, neck=-20)
    B.k(A + 14, x=xb + 130, h=12, pitch=88)

    def yapis(f, t0, son, faz):
        """Topa yapisip onunla doner."""
        a0 = math.pi / 2 - .35 + faz
        s = yon(f, t0)
        for q in range(int(t0), int(son) + 1):
            an = a0 + (TX(q) - TX(t0)) / R
            c, d = math.cos(an), math.sin(an)
            if d < -.72:                                       # topun altinda ezilirken gorunmez
                S.gizli.append((f, q, q + 1))
            f.k(q, "l", x=TX(q) + (R + 10) * c, h=R + 6 - (R + 10) * d, pitch=s * math.degrees(an + math.pi))
        f.k(t0 + 3, rh=(10, 70, 0), lh=(-10, 74, 0), ra=(20, -92, 0), la=(-24, -90, 0), lean=-14, chest=-14, neck=-10)
    # temas anlari
    tb = next(q for q in range(A, 400) if TX(q) + 60 > B.v("x", q))
    son = tb + 116
    kes(B, tb)
    yapis(B, tb, son, 0)
    S.gizli.clear()
    carp(S, tb + tb % 2, (B.v("x", tb), -20), 60, 10)
    # siyah arkaya bakip guler, onune bakmaz: takilir
    kes(K, 160)
    xk = K.v("x", 160)
    M = 7
    run(K, 160, 160 + 5 * M, xk, xk + 60 * M, 1, 5)
    K.k(166, neck=-60), K.k(180, neck=-60), K.k(186, neck=0)
    tk = 160 + 5 * M
    kes(K, tk)
    K.k(tk + 2, air=0), K.k(tk + 4, air=1, ra=(-50, -80, 0), la=(-30, -90, 0))
    K.k(tk + 9, x=xk + 60 * M + 80, h=50, pitch=70, rh=(50, 40, 0), lh=(60, 20, 0))
    K.k(tk + 13, x=xk + 60 * M + 110, h=12, pitch=88)
    t2 = next(q for q in range(tk, 500) if TX(q) + 60 > K.v("x", q))
    kes(K, t2)
    son = max(son, t2 + 60)
    yapis(B, tb, son, 0), yapis(K, t2, son, 0)
    carp(S, t2 + t2 % 2, (K.v("x", t2), -20), 60, 10)
    # duvar: top parcalanir
    WX = TX(son) + R + 14
    son += son % 2
    carp(S, son, (WX, -R), 160, 24, bw=4, stop=2)
    for f, x1, tp in ((K, WX - 420, 330), (B, WX - 640, 260)):
        kes(f, son)
        yay(f, son, son + 26, x1, 13, max(tp, f.v("h", son) + 20))
        p = f.v("pitch", son)
        s = yon(f, son)
        f.k(son + 26, "l", pitch=(math.floor(p / 360) * 360) - 90)
        f.k(son + 27, "l", pitch=-90), f.k(son + 26, h=13, lean=2, chest=2, neck=6, rh=(-6, 74, 0), lh=(30, -50, 0), ra=(4, -99, 0), la=(-2, -76, 0))
        S.efk.append(("toz", son + 26, x1, 1))

    def ciz(dr, t, n):
        c0 = dr.cam.C[0]
        r = random.Random(2)
        for i in range(-10, 70):
            x, L, y = i * 90 + r.uniform(-20, 20), r.uniform(20, 60), r.uniform(26, 66)
            if abs(x - c0) < 800:
                dr.seg((x, y, 0), (x + L, y, 0), 4, BLACK)
        dr.seg((WX + 14, 6, 0), (WX + 14, -900, 0), 28, (0x50, 0x50, 0x58))
        if t < son:
            X = TX(t)
            a = X / R
            c = (X, -R + 6, 0)
            dr.top(c, R, BLACK), dr.top(c, R - 6, (0x90, 0x90, 0x9A))
            for i in range(5):
                b = a + math.tau * i / 5
                p = add(c, (math.cos(b) * R * .62, math.sin(b) * R * .62, 0))
                dr.top(p, 24, (0x70, 0x70, 0x78))
        elif t < son + 60:
            q = random.Random(8)
            a = t - son
            for i in range(16):
                vx, vy, w = -q.uniform(2, 22), q.uniform(4, 26), q.uniform(16, 44)
                y = -R - vy * a + 1.0 * a * a
                if y < 0:
                    dr.top((WX - 120 + vx * a, y, 0), w, BLACK), dr.top((WX - 120 + vx * a, y, 0), w - 5, (0x90, 0x90, 0x9A))
    S.arka_.append(ciz)
    S.cek = [(0, dict(zy=640, yol=lambda t: (min(TX(t) + 330, WX - 330), -(640 - H / 2) / .92, .92)))]
    return S.kareler(son + 50), S.hata


def sarkac():
    """Sallanan agir topun altinda dovus."""
    S, K, B = bas(-120, 120, 23)
    PV, L = (0, -760, 0), 640
    per = 72.0
    aci = lambda t: math.radians(46) * math.cos(math.tau * t / per)
    ek = []

    def yer(t):
        a = aci(t)
        return (PV[0] + L * math.sin(a), PV[1] + L * math.cos(a), 0)

    def ciz(dr, t, n):
        p = yer(t)
        dr.seg((PV[0], -1400, 0), p, 7, (0x50, 0x50, 0x58))
        dr.top(p, 54, BLACK)
        dr.seg(add(p, (-24, -20, 0)), add(p, (-10, -34, 0)), 8, BEYAZ)
        for j in range(1, 4):
            q = yer(max(0, t - j * 1.6))
            if math.dist(p, q) > 40 * j:
                for g in (-1, 1):
                    dr.seg(add(q, (0, g * 30, 0)), add(yer(max(0, t - j * 1.6 - 1.4)), (0, g * 30, 0)), 5, BLACK)
    S.arka_.append(ciz)
    # top ortadan 18 + 36k aninda gecer: ikisi de egilir
    gec = [18 + 36 * k for k in range(9)]
    D = [[(K, B, "tersel", "blok"), (B, K, "dirsek", "")], [(B, K, "alcak", ""), (K, B, "kros", "")], [(K, B, "omuz", ""), (B, K, "kafa", "")], [(B, K, "cift", "blok"), (K, B, "karin", "")], [(K, B, "kroki", ""), (B, K, "balta", "blok")], [(B, K, "tersel", ""), (K, B, "alcak", "")], [(K, B, "cift", "karin"), (B, K, "jab", "")]]
    for i, g in enumerate(gec[:8]):
        for f in (K, B):
            kes(f, g - 9)
            s = yon(f, g)
            f.k(g - 3, h=(46, 40, 50, 36, 44, 48, 38, 42)[i], lean=(44, 30, 50, 24, 40, 46, 28, 52)[i], chest=26, neck=-10, rh=(18, -44, 0), lh=(30, -36, 0) if i % 2 else (10, 30, 0))
            f.k(g + 3, h=44)
            f.k(g + 7, h=84, lean=14, chest=10, neck=-6)
        if i < 7:
            for j, (a, d, tur, tep) in enumerate(D[i]):
                q = g + 13 + j * 11
                q += q % 2
                S.vur(a, d, q, tur, tep, w=6, it=12)
    # siyah beyazin arkasina gecip tutar; top beyaza gelir
    kes(K, gec[7] + 6), kes(B, gec[7] + 6)
    c = gec[7] + 6
    gard(B, c, 6, 40), gard(K, c, 6, -90)
    zipla(K, c + 4, 14, 128, 200, 1)
    don(K, c + 19, -1)
    kes(K, c + 22)
    K.k(c + 26, x=100, h=92, lean=8, rh=(50, 0, 0), lh=(54, -10, 0), neck=0)
    B.k(c + 26, h=95, lean=-4, chest=0, neck=-8, rh=(-30, 20, 0), lh=(-26, 40, 0), x=46)
    ust(S, c + 20, B, T_UNL, 10)
    hit = next(q for q in range(c + 20, c + 70) if yer(q)[0] > -30 and yer(q)[0] > yer(q - 1)[0] or (yer(q)[0] < 70 and yer(q)[0] < yer(q - 1)[0] and q > c + 26))
    hit += hit % 2
    s = 1 if yer(hit)[0] > yer(hit - 1)[0] else -1
    p = yer(hit)
    carp(S, hit, (p[0] + s * 50, -140), 130, 22, s, bw=3, stop=2)
    B_x = B.v("x", hit)
    don(B, hit, -s)
    S.firlat(B, hit, s, 460, 170, 18, 30)
    kes(K, hit)
    if s > 0:                                                   # siyah da beraber gitmesin: yana kacar
        K.k(hit + 4, x=150, h=60, lean=30)
    gard(K, hit + 5, 6, 60)
    rahat(K, hit + 14, 8)
    K.k(hit + 24, rh=(34, -46, 0), lh=(28, -52, 0)), K.k(hit + 28, rh=(28, -52, 0), lh=(34, -46, 0)), K.k(hit + 32, rh=(34, -46, 0), lh=(28, -52, 0))
    # top geri gelir ve onu da alir
    h2 = next(q for q in range(hit + 30, hit + 120) if abs(yer(q)[0] - 60) < 45 and yer(q)[1] > -190)
    h2 += h2 % 2
    s2 = 1 if yer(h2)[0] > yer(h2 - 1)[0] else -1
    carp(S, h2, (60 - s2 * 20, -140), 130, 22, s2, bw=3, stop=2)
    don(K, h2, -s2)
    S.firlat(K, h2, s2, 380, 190, 20, 30)
    S.cek = [(0, dict(x=0, s=1.2)), (c - 2, dict(x=0, s=1.05)), (hit + 1, dict(x=0, s=.95))]
    return S.kareler(h2 + 40), S.hata


def ucb():
    """3B kameralarla kisa dovus; tekmede zaman donar, kamera cevrelerinde doner."""
    S, K, B = bas(-160, 160, 24)
    S.hiz = 26
    t1 = kos(K, 6, -90)
    t = S.seri(K, B, t1 - 2, [("tersel", "blok"), ("alcak",)], 15)
    t = S.seri(B, K, t, [("cift", "blok"), ("dirsek",), ("balta", "blok")], 15)
    t = S.seri(K, B, t, [("kafa",), ("karin2",)], 15)
    t = S.seri(B, K, t, [("kroki", "egil", dict(bos=1)), ("omuz",), ("yuksek", "blok")], 15)
    t = S.seri(K, B, t, [("cekic",), ("jab",), ("tersel",)], 15)
    V = t + 18
    V += V % 2
    S.vur(K, B, V, "donen", "yuz", w=9)
    kes(B, V - 8)
    # beyaz da ayni anda ucan tekme
    don(B, V - 7, -1)
    xb = B.v("x", V - 8)
    B.k(V - 6, h=70, lean=16), B.k(V - 5, air=0), B.k(V - 3, air=1, ra=(30, -40, 0), la=(-20, -60, 0))
    B.k(V, "l", x=xb + 4, h=150)
    B.k(V, "hit", ra=(92, -30, 0)), B.k(V, lean=-30, chest=-10, neck=24, la=(16, -48, 0), rh=(-40, 0, 0), lh=(50, 20, 0))
    K.pins = [p for p in K.pins if p[0] < V - 1]
    S.stops[V] = 44
    S.hits = [h for h in S.hits if h[0] != V]
    carp(S, V, ((K.v("x", V) + xb) / 2, -170), 90, 0, stop=0)
    S.stops[V] = 44
    for f, s in ((K, -1), (B, 1)):
        S.firlat(f, V + 1, s, 190, 190, 20)
    say = [None]

    def kare(cam):
        def fn(q, n):
            dr = Cz(cam(q, n))
            L = [(f, f.pose(q, 1)) for f in (K, B)]
            L.sort(key=lambda p: -dr.cam.view(p[1]["chest"])[2])
            for f, R in L:
                dr.fig3(R, f.col)
            for T, p, z, amp, sg in S.hits:
                if z and T <= q < T + 6 and T != V:
                    dr.vurus(p, int((q - T) / 2), z * 14, int(T))
            return make(dr.items, G_)
        return fn
    mx = lambda q: (K.v("x", q) + B.v("x", q)) / 2
    don_ = [0]

    def orbit(q, n):
        if q < V:
            return Cam((mx(q), -120, 0), 1.7, -30, 10, 380)
        if q == V:
            don_[0] = don_[0] + 1
            u = min(1, don_[0] / 46)
            return Cam((mx(V), -140, 0), 1.7 + .3 * math.sin(math.pi * u), -30 + 360 * smooth(0, 1, u), 10 + 22 * math.sin(math.pi * u), 380)
        return Cam((mx(V), -130, 0), 1.5, -30, 10, 420)
    H1 = sorted(h[0] for h in S.hits)
    c1, c2, c3 = H1[1] + 6, H1[3] + 6, H1[5] + 4
    S.cek = [(0, dict(kare=kare(lambda q, n: Cam((0, -120, 0), 1.5, -28, 6, 430)))),
             (t1 - 4, dict(kare=kare(lambda q, n: Cam((mx(q) + 20, -140, 0), 1.7, -58, 16, 330)))),
             (c1, dict(kare=kare(lambda q, n: Cam((mx(q), -120, 0), 1.7, 34, -12, 350)))),
             (c2, dict(kare=kare(lambda q, n: Cam((mx(q), -120, 0), 1.6, 8, 48, 400)))),
             (c3, dict(kare=kare(lambda q, n: Cam((mx(q), -130, 0), 1.6, -20, -8, 300)))),
             (H1[7] + 5, dict(kare=kare(lambda q, n: Cam((mx(q), -120, 0), 1.6, 62, 20, 340)))),
             (H1[-2] + 5, dict(kare=kare(orbit))),
             (V + 8, dict(max=1.2))]
    return S.kareler(V + 46), S.hata
