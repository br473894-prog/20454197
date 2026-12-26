"""Anlar: sahneler (1. bolum)."""
from an import *  # noqa: F401,F403
from an import T_SORU, T_UNL


def giris():
    """Altisi tek tek gelir, isimleri cikar, birbirlerine bakarlar ve ayni anda dalarlar."""
    S = Grup({"S": (-700, 1), "B": (700, -1), "M": (-250, 1), "I": (250, -1), "KJ": (-85, 1), "JK": (85, -1)}, 1, 26)
    s, b, m, i, k, j = S.hep
    for f, t in ((m, 40), (i, 58), (k, 80), (j, 98)):
        S.gizli.append((f, 0, t))
    # siyah ve beyaz yuruyerek
    yuru(s, 2, -420, 6, 47), yuru(b, 6, 420, 6, 47)
    S.isim(16, s, 50), S.isim(30, b, 50)
    # MKR gokten tirpanla iner
    for f, t, x in ((m, 40, -250), (k, 80, -85)):
        f.k(t - 1, x=x, h=900, air=1, ra=(-20, -80, 0), la=(26, -66, 0), rh=(-30, 50, 0), lh=(40, 50, 0))
        f.k(t, "l", h=900), f.k(t + 10, "l", h=70)
        in_(f, t + 10, x, 1)
        carp(S, t + 10, (x, 0), 60, 12)
        S.duman(t + 10, x, .6)
    m.k(40, var=1, sa=60, sx=20, sy=-40)
    m.k(64, sa=70, iki=1)
    S.isim(56, m, 46), S.isim(96, k, 40)
    S.patla(80 + 10, (-85, 0, 0), .6, KIRM)
    # I.G kosarak, JK dash ile
    koy(i, 56, 700)
    kos(i, 58, 250, 4, 74)
    i.k(58, var=1, sa=120, sx=20, sy=-40)
    S.isim(76, i, 46)
    S.efk += [("dash", 96, 330, -100, MOR), ("dash", 98, 180, -100, MOR)]
    S.dizi(98, ELEK, (85, 0, 0), .55, MOR, 3)
    S.isim(108, j, 34)
    # bakisirlar
    for n, f in enumerate(S.hep):
        kes(f, 122)
        f.k(130 + n * 3, neck=(-10, 8)[n % 2]), f.k(142 + n * 3, neck=(8, -8)[n % 2])
    don(k, 136, -1), don(k, 148, 1), don(j, 142, 1), don(j, 152, -1)
    for f in S.hep:
        S.efk.append(("ustunde", 158, f, T_UNL, 14))
    T = 176
    for f in S.hep:
        kes(f, 170)
        kos(f, 172, f.v("x", 170) * .12, 5, 60)
    # kavga bulutu
    S.dizi(T + 14, SKK[2:7] * 8, (0, 0, 0), 1.5, (0x9A, 0x9A, 0x9E), 3)
    for f in S.hep:
        S.gizli.append((f, T + 20, T + 92))
    r = random.Random(3)

    def kol(dr, t, n):
        if T + 18 <= t < T + 92:
            q = random.Random(int(t / 3))
            for f in S.hep:                                     # buluttan cikan kol, bacak, kafa
                a, L = q.uniform(math.pi, math.tau), q.uniform(150, 270)
                p, u = (120 * math.cos(a), -130 + 70 * math.sin(a), 0), (L * math.cos(a), -130 + L * .8 * math.sin(a), 0)
                dr.seg(p, u, 14, f.col)
                if q.random() < .4:
                    dr.top(u, 20, f.col)
            for g in range(3):
                dr.pk(q.choice((248, 350, 74)), (q.uniform(-260, 260), -q.uniform(40, 330), 0), .6, q.choice((BEYAZ, BLACK, KIRM, MOR)), rot=q.uniform(0, 360))
    S.efk.append(kol)
    P = T + 92
    S.patla(P, (0, 0, 0), 1.6, BLACK)
    carp(S, P, (0, -120), 140, 22, bw=3)
    for n, f in enumerate(S.hep):
        d = (-1, 1)[n % 2]
        koy(f, P - 3, d * 20)
        S.firlat(f, P, d, 110 + 125 * (n // 2), 260 + 60 * (n % 3), 24, 10, n % 2)
    S.yazi(P + 30, "MOMENTS", (0, -420, 0), 90, 70)
    S.cek = [(0, dict(x=0, s=1.0)), (128, dict(x=0, s=1.35)), (170, dict(x=0, s=1.0))]
    return S.son(P + 100)


def patates():
    """MKR ve I.G patates yerken KJ araya girer; her calinan patates bir tokat."""
    S = Grup({"M": (-120, 1), "I": (120, -1), "KJ": (460, -1)}, 2, 25, KUM)
    m, i, k = S.hep
    sandalye(S, -120, 1, t1=300), sandalye(S, 120, -1, t1=300)
    otur_(m, 0, 1), otur_(i, 0, 1)
    masa_(S, 0, t1=300)
    al = []                                                      # (t0, t1, el sahibi)
    say = [9]

    def bardak(dr, t, n):
        if t < 300:
            kalan = 9 - sum(1 for a, b, f in al if t >= a)
            for q in range(max(0, kalan)):
                dr.pk(241, (-14 + q * 3.6, -104 - (q * 7 % 5) * 2, 0), .3, rot=(q - 4) * 5)
            dr.seg((0, -78, 0), (0, -98, 0), 30, (0xAC, 0x12, 0x12), wb=38, parts=4)
        for a, b, f in al:
            if a <= t < b:
                dr.pk(241, add(f.pose(t)["hr"], (0, -8, 0)), .3, rot=20)
    S.efk.append(bardak)

    def ye(f, t):
        s = yon(f, t)
        kes(f, t)
        f.k(t + 6, lean=16), f.touch(t + 6, t + 7, "rh", lambda q: (0, -106, 0), 2)
        al.append((t + 6, t + 18, f))
        f.k(t + 14, lean=4, rh=(20, 14, 0)), f.k(t + 18, rh=(16, 16, 0), neck=8), f.k(t + 22, neck=-4), f.k(t + 26, neck=6, rh=(20, -56, 0))
        return t + 20
    ye(m, 6), ye(i, 24)
    # KJ gelir, bakmadan calar
    yuru(k, 20, 210, 7, 42)
    t = 66
    kes(k, t), k.k(t + 6, lean=14), k.touch(t + 7, t + 8, "rh", lambda q: (6, -106, 0), 2)
    k.k(t + 7, x=104, lean=30), ayak(k, t, t + 6, 120, -1, 34)
    al.append((t + 7, t + 20, k))
    k.k(t + 15, x=200, lean=2, rh=(16, 14, 0)), ayak(k, t + 8, t + 15, 200, -1), k.k(t + 20, neck=10), k.k(t + 26, rh=(-6, -70, 0), neck=0)
    ust(S, t + 12, m, T_SORU, 18), ust(S, t + 14, i, T_SORU, 18)
    don(i, t + 16, 1)
    i.k(t + 20, neck=-8), m.k(t + 18, neck=-8)
    # I.G tokat atar; KJ kipirdamaz
    t = 100
    kes(i, t)
    i.k(t + 4, lh=(-20, 20, 0)), i.k(t + 8, "hit", lh=(70, 40, 0))
    carp(S, t + 8, (178, -160), 50, 5)
    S.dizi(t + 8, [248, 45], (180, -160, 0), .5, BEYAZ)
    k.k(t + 7, neck=0), k.k(t + 9, neck=14), k.k(t + 16, neck=0)
    # KJ ikinciyi alir; ikisi birden ayaga kalkar
    t = 122
    kes(k, t), k.k(t + 7, x=104, lean=30), ayak(k, t, t + 6, 120, -1, 34), k.touch(t + 7, t + 8, "rh", lambda q: (6, -106, 0), 2)
    al.append((t + 7, t + 22, k)), al.append((t + 7, t + 22, k))
    k.k(t + 15, x=200, lean=2, rh=(16, 14, 0)), ayak(k, t + 8, t + 15, 200, -1), k.k(t + 20, neck=10), k.k(t + 26, neck=0)
    for f, x in ((m, -140), (i, 104)):
        ust(S, t + 14, f, T_UNL, 14)
        gard(f, t + 20, 7, x)
    S.aura(m, t + 22, t + 50, .3, (0xC0, 0, 0)), S.aura(i, t + 22, t + 50, .3, (0x91, 0x91, 0))
    t = 172
    S.vur(i, k, t, "kros", "blok", w=7, it=0)
    zipla(m, t, 16, 20, 290, 1)
    S.vur(m, k, t + 28, "cekic", "geri", w=5, bos=1)
    don(k, t + 30, -1)
    # KJ iki kafayi tokusturur
    v = t + 46
    kes(k, v - 10)
    for f, d in ((m, -1), (i, 1)):
        kes(f, v - 8)
        f.k(v - 3, x=150 + d * 100, lean=0), f.k(v, "hit", x=150 + d * 34), f.k(v, lean=10, chest=12, neck=14)
        ayak(f, v - 8, v, 150 + d * 40, yon(f, v))
    don(m, v - 8, 1), don(i, v - 8, -1)
    k.k(v - 4, x=300, rh=(60, 0, 0), lh=(66, 10, 0)), k.k(v, "hit", rh=(60, -4, 0)), ayak(k, v - 10, v - 4, 300, -1)
    carp(S, v, (150, -160), 90, 14, bw=2)
    S.dizi(v, [285, 285, 9], (150, -160, 0), .8, KIRM, 2.4)
    S.firlat(m, v + 1, -1, 260, 60, 14), S.firlat(i, v + 1, 1, 230, 60, 14)
    # masadaki bardagi alir, oturur, yer
    t = v + 26
    kes(k, t)
    q = yuru(k, t, -100, 6, 50)
    don(k, q, 1), otur_(k, q, 8, -120)
    for z in (q + 14, q + 36):
        ye(k, z)
    S.efk[S.efk.index(bardak)] = lambda dr, t_, n: bardak(dr, min(t_, 299), n)
    S.arka_[:] = [lambda dr, t_, n, fn=fn: fn(dr, min(t_, 299), n) for fn in S.arka_]
    S.cek = [(0, dict(x=30, s=1.55)), (170, dict(x=60, s=1.25)), (q - 4, dict(x=-60, s=1.7))]
    return S.son(q + 66)


def sandalyeler():
    """Sandalye kapmaca: muzik durunca oturan kurtulur."""
    S = Grup({n: (x, 1) for n, x in zip(("S", "B", "M", "I", "KJ", "JK"), (-400, -250, -100, 50, 200, 350))}, 3, 26, PEMBE)
    F = S.hep
    X0 = [-240, -120, 0, 120, 240]
    kalan = list(F)
    t = 0
    iskemle = {x: [0, 9999] for x in X0}
    X = list(X0)
    nota = []
    for tur, (disi, sur) in enumerate(((1, 56), (3, 46), (0, 44), (5, 40), (2, 36))):
        # cevrede donerler: sagdakiler arkadan sola
        T0, T1 = t + 4, t + sur
        n = len(kalan)
        for f in kalan:
            kes(f, T0)
        R_, ort = (max(X) - min(X)) / 2 + 150, (max(X) + min(X)) / 2

        def yol(a, q):
            u = (a / n + (q - T0) / 82 + tur * .13) % 1
            return ort + (-R_ + 4 * R_ * u if u < .5 else R_ - 4 * R_ * (u - .5))
        # herkes kendine en yakin siradan girer
        sr = sorted(range(n), key=lambda a: yol(a, T0))
        for a, f in zip(sr, sorted(kalan, key=lambda f: f.v("x", T0))):
            gez(f, T0, T1, lambda q, a=a: yol(a, q), 6)
        nota.append((T0, T1))
        # muzik durur
        kay = F[disi]
        otr = [f for f in kalan if f is not kay]
        otr.sort(key=lambda f: f.v("x", T1))
        S.yazi(T1, "STOP!", (0, -380, 0), 60, 16)
        for f, x in zip(otr, X):
            don(f, T1 + 2, 1 if f.v("x", T1) < x else -1)
            z = kos(f, T1 + 2, x, 4, 80) if abs(f.v("x", T1) - x) > 60 else T1 + 6
            don(f, z, 1)
            otur_(f, z, 5, x)
        kes(kay, T1)
        gard(kay, T1, 6)
        ust(S, T1 + 12, kay, T_UNL, 16)
        # kalan: sandalyelerin arkasindaki KJ gibi tekmelenir
        z = T1 + 28
        d = 1 if kay.v("x", z) > 0 else -1
        kes(kay, z), don(kay, z + 1, -d)
        S.dizi(z, SARJ[-6:], add(kay.pose(z)["belly"], (0, 0, 0)), .5, kay.col, 2)
        S.patla(z + 4, (kay.v("x", z), 0, 0), .5, kay.col, 1.6)
        carp(S, z + 4 + z % 2, (kay.v("x", z), -60), 60, 10)
        S.firlat(kay, z + 4, d, 700, 330, 24, 0, 1)
        kalan = [f for f in kalan if f is not kay]
        t = z + 26
        ck = X.pop(len(X) // 2 if tur % 2 else -1)
        iskemle[ck][1] = t
        for f in kalan:
            kes(f, t - 6), gard(f, t - 6, 6)
    for x, (a, b) in iskemle.items():
        sandalye(S, x, 1, a, b)

    def muzik(dr, q, n):
        for a, b in nota:
            if a <= q < b:
                for g in range(4):
                    u = ((q - a) / 30 + g / 4) % 1
                    x, y = -330 + 220 * g + 30 * math.sin(q * .2 + g), -250 - 170 * u
                    dr.seg((x, y, 0), (x + .1, y, 0), 20, BLACK), dr.seg((x + 9, y, 0), (x + 9, y - 44, 0), 5, BLACK), dr.seg((x + 9, y - 44, 0), (x + 26, y - 34, 0), 6, BLACK)
    S.arka_.append(muzik)
    # tek kalan son sandalyeyi bulamaz: sandalye de yok
    f = kalan[0]
    kes(f, t)
    f.k(t + 6, lean=0, rh=(10, 76, 0), lh=(-6, 74, 0), h=97), f.k(t + 14, h=92), f.k(t + 20, h=97)
    otur_(f, t + 28, 6)
    f.k(t + 38, h=13, lean=-20, neck=30, rh=(-30, 30, 0), lh=(40, 40, 0))
    carp(S, t + 38 + t % 2, (f.v("x", t + 38), 0), 50, 8)
    ust(S, t + 42, f, T_SORU, 24)
    S.duman(t + 38, f.v("x", t + 38), .4)
    S.cek = [(0, dict(x=0, s=1.0)), (t - 2, dict(kim=[f], max=1.7))]
    return S.son(t + 74)


def kirmizi():
    """Kirmizi isik, yesil isik: Saitama arkasini donunce kipirdayan ucar."""
    S = Grup({n: (x, 1) for n, x in zip(("S", "B", "M", "I", "KJ", "JK"), (-520, -442, -364, -286, -208, -130))}, 4, 26, KUM)
    F = S.hep
    SX = 430
    D = [(0, 40), (70, 104), (134, 164), (196, 222), (256, 276)]  # yesil araliklar
    yes = lambda t: any(a <= t < b for a, b in D)

    def sai(dr, t, n):
        g = yes(t)
        dr.pk(218, (SX, -96, 0), 1.0, ayna=0 if g else 1)
        dr.pk(204, (SX - 90, -420, 0), .001) if 0 else None
        dr.seg((SX - 150, -430, 0), (SX - 149.9, -430, 0), 84, BLACK)
        dr.seg((SX - 150, -430, 0), (SX - 149.9, -430, 0), 66, (0x30, 0xB0, 0x40) if g else (0xD0, 0x20, 0x20))
        if g and t % 22 < 12:
            pass
    S.arka_.append(sai)
    dus_ = {F[3]: 1, F[0]: 2, F[5]: 3}                          # hangi aralikta yanar
    hiz = [52, 60, 66, 58, 40, 70]
    for a_, f in enumerate(F):
        x = f.v("x", 0)
        for r_, (a, b) in enumerate(D):
            if f in dus_ and dus_[f] <= r_:
                break
            a2 = a + 3 + a_ % 3
            n = int((b - a2 - 2) // 5)
            hed = SX - 150 - (5 - a_) * 82
            x2 = x + (hed - x) * (.30, .34, .42, .62, 1)[r_]
            if x2 - x > 30:
                e = kos(f, a2, x2, 5, max(24, (x2 - x) / max(1, n)))
            x = f.v("x", b)
            kes(f, b)
            # donar: her biri baska sacma pozda
            f.k(b + 2, **[dict(rh=(60, 20, 0), lh=(-50, 10, 0), lean=9), dict(rh=(20, 60, 0), lh=(30, 56, 0), lean=-4), dict(rh=(-40, 30, 0), lh=(60, -20, 0), lean=12, h=84), dict(rh=(50, -30, 0), lh=(-30, -40, 0), lean=4)][(a_ + r_) % 4])
            f.k(b + 28, h=f.v("h", b + 2))
        if f in dus_:
            r_ = dus_[f]
            b = D[r_ - 1][1]
            z = b + 12
            for q in range(4):                                  # sallanir, dayanamaz
                f.k(z + q * 2, lean=f.v("lean", z) + (8 if q % 2 else -8))
            ust(S, z + 4, f, T_UNL, 10)
            v = z + 12
            p = lambda q, f=f: add(f.pose(v)["belly"], (0, 0, 0))
            S.efk.append(lambda dr, t, n, v=v, f=f: dr.seg((SX - 40, -130, 0), add(f.pose(v)["belly"], (0, 0, 0)), 26 * (1 - (t - v) / 8) + 2, (0xFF, 0xD0, 0x30)) if v - 2 <= t < v + 6 else None)
            carp(S, v, f.pose(v)["belly"], 90, 14, -1, bw=2)
            S.patla(v, (f.v("x", v), 0, 0), .6, f.col, 1.7)
            S.firlat(f, v, -1, 800, 300, 26, 0, 1)
    # sonda KJ yuruyerek (kosmadan) dugmeye basar
    T = 292
    k = F[4]
    kes(k, T)
    x = k.v("x", T)
    e = yuru(k, T, SX - 96, 6, 54)
    k.k(e + 6, rh=(66, -6, 0), lean=10)
    k.touch(e + 7, e + 12, "rh", lambda q: (SX - 26, -140, 0), 2)
    carp(S, e + 8 - e % 2, (SX - 26, -140), 40, 3)
    S.yazi(e + 12, "WIN", lambda q: add(k.pose(q)["head"], (0, -90, 0)), 46, 40)
    D.append((T - 2, 9999))
    for f in (F[1], F[2]):
        kes(f, T), rahat(f, T + 4, 8, neck=12)
        ust(S, e + 10, f, T_SORU, 20)
    S.cek = [(0, dict(x=0, s=1.0))]
    return S.son(e + 50)


def telefon():
    """JK telefona bakar, KJ omzundan bakar, siyah selfieye girer; telefon paramparca."""
    S = Grup({"JK": (0, 1), "KJ": (-330, 1), "S": (430, -1)}, 5, 25, GOK)
    j, k, s = S.hep
    rahat(j, 0, 1)
    j.k(0, rh=(30, -34, 0), lh=(24, -40, 0), neck=20, lean=4, h=96)
    KIR = 210
    tel = lambda dr, t, n: dr.pk(262, add(j.pose(t)["hr"], (6, -10, 0)), .62, rot=-14) if t < KIR else None
    S.efk.append(tel)
    for q in range(10, 120, 14):
        j.k(q, lh=(30, -30, 0)), j.k(q + 5, lh=(26, -40, 0))
    # KJ sessizce arkadan
    yuru(k, 8, -84, 9, 34)
    k.k(74, lean=20, neck=-6, chest=14)
    j.k(82, neck=20), j.k(88, neck=8)
    ust(S, 88, j, T_SORU, 14)
    # JK telefonu saklar, KJ obur yandan; uc kez
    for n, t in enumerate((104, 124, 144)):
        d = -1 if n % 2 == 0 else 1
        don(j, t, d if n < 2 else -1), don(j, t + 1, 1) if n == 2 else None
        kes(k, t + 2)
        x = 92 if n % 2 == 0 else -92
        k.k(t + 6, h=70), k.k(t + 12, x=x, h=90, lean=22, neck=-8)
        ayak(k, t + 2, t + 11, x, -1 if x > 0 else 1)
        don(k, t + 8, -1 if x > 0 else 1)
    kes(j, 160)
    # selfie: kolunu uzatir, poz verirler; siyah atlayip araya girer
    don(j, 162, 1), kes(k, 162)
    j.k(170, rh=(64, 30, 0), lean=-6, neck=-6, lh=(-20, -50, 0))
    k.k(172, x=-92, lean=0, neck=0, lh=(20, 40, 0), rh=(-30, -40, 0)), don(k, 164, 1)
    koy(s, 150, 420)
    kos(s, 152, 190, 4, 60)
    zipla(s, 176, 20, -20, 210)
    s.k(194, rh=(-50, 60, 0), lh=(50, 60, 0), ra=(-60, -60, 0), la=(60, -60, 0), lean=0)
    S.efk.append(lambda dr, t, n: dr.flat((-40, H / 2), (W + 40, H / 2), H + 80, BEYAZ) if 196 <= t < 199 else None)
    # telefon ekrani: foto
    def foto(dr, t, n):
        if 200 <= t < 236:
            z = 1 + .03 * min(4, t - 200)
            dr.fig_(264, (W / 2, H / 2 + 200 * 1.0), 11.0 * z / 2.2, None)
    # siyah telefonun ustune iner
    kes(s, 200)
    carp(S, KIR, (60, -20), 90, 14, bw=2)
    r = random.Random(2)
    S.efk.append(lambda dr, t, n: [dr.pk((262, 263, 264)[q % 3], (60 + (q - 4) * 9 * (t - KIR), -20 - (12 + q % 3 * 6) * (t - KIR) + 1.1 * (t - KIR) ** 2, 0), .25, rot=(t - KIR) * (20 + q * 9)) for q in range(9)] if KIR <= t < KIR + 26 else None)
    kes(j, KIR), j.k(KIR + 4, rh=(20, -30, 0), lh=(26, -34, 0), neck=16, lean=8)
    kes(k, KIR), k.k(KIR + 6, neck=14, lean=8, lh=(10, -60, 0), rh=(-6, -66, 0))
    don(s, KIR + 14, -1), gard(s, KIR + 12, 6, 110)
    s.k(KIR + 30, rh=(34, -30, 0), lh=(40, -26, 0), lean=-4)
    # JK'nin aurasi: ciddi JK
    t = KIR + 26
    j.k(t + 6, neck=-6, lean=-4, chest=-6, rh=(-30, -40, 0), lh=(30, -40, 0), h=92)
    S.aura(j, t, t + 60, .8, MOR)
    S.dongu(t + 6, t + 60, ELEK, lambda q: (0, 0, 0), .7, MOR, 3)
    ust(S, t + 14, s, T_UNL, 18)
    don(s, t + 34, 1), kos(s, t + 36, 560, 4, 70)
    S.isinlan(j, t + 42, 300, d=-1, c=MOR)
    v = t + 54
    kes(s, v - 4)
    s.k(v, x=250), don(s, v - 1, 1)
    S.vur(j, s, v + 2, "aparkat", (-60, 420, 34), w=6, agir=1)
    S.bw[v + 2] = 3
    k.k(v, neck=-20)
    S.cek = [(0, dict(x=0, s=1.9)), (148, dict(x=40, s=1.6)), (t - 4, dict(x=60, s=1.3)), (t + 32, dict(x=80, s=1.05))]
    return S.son(v + 46)


HEPSI = ["giris", "patates", "sandalyeler", "kirmizi", "telefon"]
