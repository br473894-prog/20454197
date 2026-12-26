"""Anlar: sahneler (4. bolum)."""
from an_sahne3 import *  # noqa: F401,F403
from an_sahne3 import T_SORU, T_UNL, KALP

TUR, SARI = (0xF0, 0x78, 0x10), (0xFF, 0xD8, 0x40)
KAHVE = (0x6A, 0x42, 0x20)


def alcal(f, t, x1, n, h, boy=34, **kw):
    """Egilerek / geri yaslanarak yuruyus: kalca h yuksekliginde kalir, ayaklar basar."""
    kes(f, t)
    x0, s = f.v("x", t), yon(f, t)
    d = 1 if x1 > x0 else -1
    m = max(1, round(abs(x1 - x0) / boy))
    for q in range(m):
        a, b, xe = t + q * n, t + q * n + n, x0 + (x1 - x0) * (q + 1) / m
        f.hold(a, "rf", "lf"), f.step("rf" if q % 2 == 0 else "lf", a, b - .5, xe + d * boy * .5, lift=8)
        f.k(b, **{**dict(x=xe, h=h + (3 if q % 2 else 0)), **kw})
    return t + m * n


def tut(f, t, n=4, **kw):
    """Ayaklar yerinde, ust govde yeni duruma."""
    kes(f, t)
    f.k(t + n, **kw)
    return t + n


def alev(S, t0, t1, p, z=1.0, on=1):
    """Paketin alevi, turuncu + icinde sari."""
    S.dongu(t0, t1, ALEV, p, z, TUR, 2.4, on), S.dongu(t0, t1, ALEV, p, (lambda t: z(t) * .55) if callable(z) else z * .55, SARI, 2, on)


def ates():
    """Kamp atesi: JK'nin arkasi tutusur; kova yanlis kisiye gider."""
    S = Grup({"KJ": (-150, 1), "JK": (74, 1), "S": (290, -1), "I": (800, -1)}, 24, 26, GECE)
    k, j, s, i = S.hep
    S.arka_.append(lambda dr, t, n: (dr.seg((-44, -6, 0), (40, -20, 0), 16, KAHVE), dr.seg((44, -6, 0), (-40, -20, 0), 16, (0x50, 0x30, 0x16))) and None)
    alev(S, 0, 9999, (0, 4, 0), .62, 0)
    for f in (k, j, s):
        rahat(f, 0, 1)
    k.k(0, rh=(56, -26, 0), lh=(60, -14, 0), lean=8), k.k(20, rh=(60, -20, 0), lh=(54, -26, 0)), k.k(40, rh=(54, -28, 0), lh=(60, -14, 0))
    j.k(10, rh=(34, -10, 0)), j.k(16, rh=(40, -24, 0)), j.k(24, rh=(30, 0, 0)), j.k(32, rh=(-6, -66, 0))
    s.k(26, neck=12), s.k(32, neck=-8), s.k(38, neck=10)
    # arkasi tutusur
    A, B = 34, 176
    alev(S, A, B, lambda t: add(j.pose(t)["hip"], (-14 * yon(j, t), 14, 0)), lambda t: .22 + .16 * smooth(A, A + 40, t))
    tut(s, 48, 5, rh=(60, -20, 0), neck=6), ust(S, 48, s, T_UNL, 16), tut(k, 50, 6, neck=10, rh=(-6, -70, 0), lh=(10, -70, 0), lean=2)
    j.k(60, neck=0), j.k(64, neck=-16), ust(S, 60, j, T_SORU, 12), j.k(74, neck=24, lean=14, chest=16)
    ust(S, 76, j, T_UNL, 12)
    kes(j, 82), j.k(85, h=70), j.k(86, air=0), j.k(87, air=1, ra=(-34, -70, 0), la=(34, -70, 0)), yay(j, 86, 100, 74, 72, 300), j.k(92, rh=(-40, 60, 0), lh=(44, 60, 0))
    e = in_(j, 100, 74, 1)
    # siyahin ustunden, sonra geri donup herkesin ustunden
    e = zipla(j, e - 4, 16, 430, 330)
    for f, t in ((s, e - 16),):
        tut(f, t, 5, h=60, lean=30, rh=(10, 40, 0), lh=(20, 44, 0)), f.k(t + 14, h=60), f.k(t + 22, h=95, lean=0, rh=(-6, -70, 0), lh=(10, -70, 0))
    don(s, e, 1)
    don(j, e, -1)
    e = kos(j, e + 1, 330, 4, 60)
    tut(s, e - 2, 5, h=58, lean=30, rh=(10, 44, 0), lh=(20, 44, 0)), s.k(e + 14, h=58), s.k(e + 22, h=95, lean=0, rh=(-6, -70, 0), lh=(10, -70, 0))
    tut(k, e + 2, 6, h=58, lean=30, rh=(10, 44, 0), lh=(20, 44, 0)), k.k(e + 20, h=58), k.k(e + 28, h=95, lean=0, rh=(-6, -70, 0), lh=(10, -70, 0))
    e = zipla(j, e, 24, -380, 400)
    don(s, e - 6, -1), don(k, e - 2, -1)
    # oturup sondurur
    B = e + 10
    kes(j, e), don(j, e + 1, 1), otur_(j, e + 1, 8, h=14, lean=-8, rh=(-30, -40, 0), lh=(-34, -36, 0))
    S.efk[-1:] = S.efk[-1:]
    S.dizi(B, SUI[:7], lambda t: (-390, 8, 0), .3, TOZ, 4)
    sonra = [q for q in S.efk]
    S.efk[:] = sonra
    j.alev_son = B
    j.k(B + 8, neck=-24, chest=-10, lean=-14)
    # I.G kovayla gelir
    dolu = B + 40
    q = kos(i, B - 30, 150, 4, 92)
    kes(i, q), i.k(q + 4, rh=(-30, -40, 0), lh=(-24, -30, 0), lean=-10, h=84)
    Z = q + 9
    i.k(Z, "hit", rh=(66, -4, 0), lh=(62, 4, 0)), i.k(Z, lean=20), i.k(Z + 14, lean=4, h=95, rh=(30, -50, 0), lh=(34, -50, 0))
    don(k, Z - 14, 1), tut(k, Z - 13, 4, neck=0)
    SU = (0x40, 0xA0, 0xF0)

    def kova(dr, t, n):
        if t < Z + 60 and t > B - 30:
            h, u = i.pose(t)["hr"], yon(i, t)
            dr.seg(add(h, (u * 6, -4, 0)), add(h, (u * 6, 30, 0)), 34, (0x9A, 0xA0, 0xAC))
        if Z <= t < Z + 9:                                      # su yayi
            v = (t - Z) / 9
            for g in range(9):
                a = max(0, min(1, v * 1.5 - g * .06))
                x = 0 - 0 + (i.v("x", Z) - 70) + (k.v("x", Z) + 10 - i.v("x", Z) + 70) * a
                dr.top((x, -140 - 60 * math.sin(math.pi * a) + g * 5, 0), 15 - g, SU)
        if Z + 8 <= t < Z + 60 and n % 2:                       # damlar
            r = random.Random(n // 2)
            for g in range(4):
                dr.top((k.v("x", t) + r.uniform(-30, 30), -r.uniform(20, 180), 0), 5, SU)
    S.efk.append(kova)
    carp(S, Z + 8 + Z % 2, (-140, -150), 60, 5), S.tepki(k, Z + 8 + Z % 2, "yuz", -1, 14)
    # KJ yavasca doner; aura; I.G kacar, KJ onunde belirir, poposunu atese yollar
    V = Z + 34
    kes(k, V - 4), rahat(k, V - 4, 8, neck=-10)
    S.aura(k, V, V + 40, .5, KIRM), ust(S, V + 6, i, T_UNL, 14)
    don(i, V + 16, 1)
    kos(i, V + 17, 440, 4, 82)
    S.isinlan(k, V + 28, 440 + 92, d=-1, c=KIRM)
    X = V + 38
    X += X % 2
    kes(i, X - 4), i.k(X, lean=-14)
    S.vur(k, i, X, "itme", None or "yok", w=6, agir=1)
    S.bw[X] = 2
    n = 20
    don(i, X + .5, 1)
    kes(i, X + 1), i.k(X + 1.5, air=1), i.k(X + 4, rh=(-40, 40, 0), lh=(40, 50, 0), ra=(30, -70, 0), la=(50, -50, 0), lean=20), yay(i, X + 1, X + n, 0, 40, 260)
    alev(S, X + n, X + 200, lambda t: add(i.pose(t)["hip"], (-14 * yon(i, t), 14, 0)), .36)
    kes(i, X + n), i.k(X + n + 2, "l", h=36), i.k(X + n + 4, rh=(-40, 60, 0), lh=(44, 60, 0)), yay(i, X + n + 2, X + n + 20, -170, 70, 330)
    e = in_(i, X + n + 20, -170, 1)
    don(i, e - 4, -1), kos(i, e - 3, -760, 4, 84)
    don(j, X + 8, 1), tut(j, X + n + 26, 4, h=14, neck=10), don(s, X + 4, 1), don(s, X + n + 12, -1)
    kes(k, X + 14), rahat(k, X + 14, 8), k.k(X + 34, rh=(-10, -60, 0))
    S.cek = [(0, dict(x=30, s=1.45)), (82, dict(x=20, s=1.0))]
    fr = S.son(e + 34)
    return fr


def bomba():
    """Sicak patates: bomba elden ele; KJ yutar."""
    ADL = ("S", "B", "M", "I", "JK", "KJ")
    X = [-430, -260, -90, 80, 250, 430]
    S = Grup({n: (x, 1 if q < 3 else -1) for q, (n, x) in enumerate(zip(ADL, X))}, 25, 27, KUM)
    F = S.hep
    k = F[5]
    for f in F:
        rahat(f, 0, 1)
    el = lambda q: (lambda t: add(F[q].pose(t)["hr"], (10 * yon(F[q], t), -22, 0)))
    yol = []                                                    # (t0, t1, p0, p1 fn, tepe)
    # yerden siyahin ayaginin dibine yuvarlanir
    t = 26
    s = F[0]
    don(s, 2, -1)
    ust(S, 22, s, T_SORU, 14)
    kes(s, 28), s.k(36, h=66, lean=44, chest=20, rh=(56, -52, 0)), s.k(48, h=95, lean=0, chest=4, rh=(44, -6, 0)), s.k(54, neck=14)
    ust(S, 52, s, T_UNL, 12)
    sira = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 3), (3, 2), (2, 1), (1, 0), (0, 3), (3, 4), (4, 5)]
    t = 60
    don(s, t - 4, 1)
    at = []
    for m, (a, b) in enumerate(sira):
        n = max(8, 11 - m // 3) + (5 if abs(a - b) > 1 else 0)
        A, B = F[a], F[b]
        d = 1 if b > a else -1
        kes(A, t - 4), don(A, t - 3.5, d)
        A.k(t - 2, rh=(-10, -40, 0), lean=-4, h=88), A.k(t, "hit", rh=(66, 24, 0)), A.k(t, lean=12), A.k(t + 7, rh=(6, -60, 0), lean=0, h=94)
        kes(B, t + 1), don(B, t + 2, -d), B.k(t + n - 2, rh=(60, 26, 0), lh=(56, 20, 0), h=94, lean=0), B.k(t + n, rh=(50, 0, 0), lh=(40, -10, 0), h=86)
        B.k(t + n + 4, h=93, neck=12)
        ust(S, t + n + 1, B, T_UNL, 7)
        at.append((t, t + n, a, b, 90 + 70 * (abs(a - b) > 1)))
        t += n + max(6, 13 - m)
    Y = at[-1][1] + 20                                          # KJ yutar

    def bom(dr, q, n):
        if q >= Y:
            return
        if q < 40:
            u = smooth(0, 26, q)
            p = (-900 + (X[0] - 56 + 900) * u, -24, 0)
            if q > 36:
                p = lerp(p, el(0)(q), (q - 36) / 4)
        else:
            p = el(0)(q)
            for a, b, i, j_, tp in at:
                if q >= b:
                    p = el(j_)(q)
                elif q >= a:
                    u = (q - a) / (b - a)
                    P0, P1 = el(i)(a), el(j_)(b)
                    p = add(lerp(P0, P1, u), (0, -tp * 4 * u * (1 - u), 0))
        z = 1.0 if q < Y - 6 else .9
        dr.top(p, 24 * z, BLACK), dr.top(add(p, (-8, -8, 0)), 5, BEYAZ)
        L = 34 * (1 - q / (Y + 30))
        a_ = add(p, (12 + L * .5, -22 - L, 0))
        dr.seg(add(p, (8, -20, 0)), a_, 6, (0x8A, 0x6A, 0x40))
        dr.pk((248, 350)[n % 2], a_, .34, ((0xFF, 0x60, 0x10), SARI)[n % 2], rot=n * 40)
    S.efk.append(bom)
    kes(k, Y - 14), k.k(Y - 8, rh=(30, 20, 0), neck=-10), ust(S, Y - 18, k, T_SORU, 12), k.k(Y - 2, rh=(18, 46, 0), neck=-34, chest=-8), k.k(Y + 6, rh=(10, 30, 0), neck=6, chest=6), k.k(Y + 14, rh=(4, -40, 0), neck=0)
    for q, f in enumerate(F[:5]):
        kes(f, Y - 16), don(f, Y - 14 + q, 1), rahat(f, Y - 13 + q, 5), ust(S, Y + 2 + q, f, T_UNL if q % 2 else T_SORU, 14)
    # karnindan patlama: siser, duman cikarir
    P = Y + 26
    P += P % 2
    k.k(P - 2, h=92), k.k(P + 2, h=100, chest=-16, neck=-20, rh=(-40, -20, 0), lh=(40, -20, 0)), k.k(P + 8, h=95, chest=4, neck=0, rh=(8, -40, 0), lh=(16, -40, 0))
    S.efk.append(lambda dr, q, n: dr.top(k.pose(q)["belly"], 14 + 34 * math.sin(math.pi * min(1, (q - P) / 9)), KIRM) if P <= q < P + 9 else None)
    carp(S, P, (X[5], -110), 1, 16, stop=0)
    S.yazi(P, "BOOM", (X[5] - 20, -300, 0), 34, 18)
    S.dizi(P + 12, SUI[:7], lambda q: add(k.pose(q)["head"], (-24, 4, 0)), .16, TOZ, 4)
    # rahatlarlar... gegirir: hepsi savrulur
    for q, f in enumerate(F[:5]):
        kes(f, P + 16), f.k(P + 24, h=88, chest=14, neck=10), f.k(P + 34, h=95, chest=4, neck=0)
    G = P + 52
    G += G % 2
    kes(k, G - 14), k.k(G - 6, chest=-14, neck=-24, lean=-8, rh=(10, -50, 0)), k.k(G, "hit", neck=20), k.k(G, lean=18, chest=16)
    S.yazi(G, "BUUURP", (120, -330, 0), 80, 40, KIRM)
    S.efk.append(lambda dr, q, n: [dr.pk(ALEV[(n + g) % 8], (X[5] - 50 - 105 * g, -120 + 14 * math.sin(n + g), 0), .3 + .1 * g, (TUR, SARI)[(n + g) % 2], rot=-90) for g in range(int(min(8, (q - G) * 1.4)))] if G <= q < G + 16 else None)
    carp(S, G, (X[5] - 60, -170), 90, 20, -1, bw=3)
    for q, f in enumerate(F[:5]):
        S.firlat(f, G + 2 + (4 - q) * 2, -1, 560, 200 + 60 * (q * 2 % 5), 24, 0, 1 + q % 2)
    rahat(k, G + 18, 8), k.k(G + 36, rh=(18, 24, 0)), k.k(G + 44, rh=(-6, -70, 0))
    S.cek = [(0, dict(x=0, s=1.0))]
    return S.son(G + 66)


def kapilar():
    """Dort kapili koridor: kovalamaca, yanlis kapilar."""
    S = Grup({n: (0, 1) for n in ALTI}, 26, 27, GOK)
    X = [-405, -135, 135, 405]
    s, b, m, i, k, j = S.hep
    ac = []                                                     # (kapi, t)
    gor = {f: [] for f in S.hep}

    def git(f, t, a, c, adim=3, boy=88):
        """a kapisindan cikip c kapisina girer."""
        xa, xc = X[a] if 0 <= a < 4 else -680 if a < 0 else 680, X[c] if 0 <= c < 4 else -680 if c < 0 else 680
        koy(f, t - 2, xa, 1 if xc > xa else -1)
        e = kos(f, t, xc, adim, boy)
        gor[f].append((t, e))
        ac.append((a, t)), ac.append((c, e))
        return e
    # KJ siyahi kovalar; her turda biri daha karisir, roller degisir
    e = git(s, 6, -1, 2)
    e = git(k, 16, -1, 2)
    e = git(s, e + 10, 0, 3)
    e = git(k, e - 18, 0, 3)
    git(b, e + 2, 1, 0, 6, 60)
    e = git(s, e + 14, 3, 1)
    git(m, e - 12, 2, 3, 5, 60)
    e = git(k, e - 12, 3, 1)
    t = e + 8                                                   # siyah KJ'yi kovalar
    e = git(k, t, 0, 2)
    e = git(s, t + 9, 0, 2)
    t = e + 4
    git(i, t, 3, 1), git(j, t + 8, 3, 1), git(b, t + 4, 0, 2)
    t += 30
    git(b, t, 1, 3), git(k, t + 7, 1, 3), git(s, t + 3, 2, 0), git(m, t + 10, 2, 0)
    t += 28
    git(j, t, 3, 0), git(i, t + 5, 0, 3), git(s, t + 14, 1, 2), git(k, t + 20, 1, 2)
    t += 42
    # bir kapi: hepsi ust uste durtusuyor, kapi patlar
    T = t + 10
    for f in S.hep:
        g = sorted(gor[f])
        son = 0
        for a, c in g:
            S.gizli.append((f, son, a))
            son = c
        S.gizli.append((f, son, T + 14))
    zang = lambda q: 5 * math.sin(q * 2.4) if T - 4 <= q < T + 14 else 0

    def kapi(dr, q, n):
        dr.seg((-6000, 10, 0), (6000, 10, 0), 20, (0x7A, 0x90, 0xA0))
        for d, x in enumerate(X):
            yakin = min([abs(q - u) for c, u in ac if c == d] + [99])
            o = max(0, 1 - max(0, yakin - 3) / 4)               # aciklik
            x_ = x + (zang(q) if d == 1 else 0)
            dr.seg((x, 0, 0), (x, -228, 0), 124, (0x3A, 0x2A, 0x1C)), dr.seg((x, 0, 0), (x, -220, 0), 104, (0x16, 0x14, 0x16))
            if d == 1 and q >= T + 14:
                continue
            w = 104 * (1 - .8 * o)
            dr.seg((x_ - 52 + w / 2, 0, 0), (x_ - 52 + w / 2, -220, 0), w, ((0xB0, 0x3A, 0x30), (0x3A, 0x70, 0xB0), (0x3E, 0x90, 0x50), (0xC0, 0x90, 0x30))[d])
            dr.top((x_ - 52 + w * .82, -104, 0), 6, SARI)
    S.arka_.append(kapi)
    for q in range(3):
        S.dizi(T - 2 + q * 5, [350, 349], (X[1] + 40 * (q - 1), -120 - 30 * q, 0), .5, BLACK, 2)
    P = T + 14
    P += P % 2
    carp(S, P, (X[1], -110), 130, 20, bw=2), S.duman(P, X[1], .8)
    S.efk.append(lambda dr, q, n: dr.seg((X[1] + 14 * (q - P), -110 - 12 * (q - P) + (q - P) ** 2 * .7, 0), (X[1] + 14 * (q - P) + 200 * math.cos((q - P) * .5), -110 - 12 * (q - P) + (q - P) ** 2 * .7 + 200 * math.sin((q - P) * .5), 0), 100, (0x3A, 0x70, 0xB0)) if P <= q < P + 40 else None)
    for n, f in enumerate(S.hep):
        d = (1, -1, 1, -1, 1, 1)[n]
        koy(f, P - 3, X[1])
        S.firlat(f, P + n, d, (120, 60, 280, 200, 440, 580)[n], 170 + 40 * (n % 3), 20, 10, n % 2)
    # altilinin ardindan yedinci: kurukafa kapidan bakar
    Z = P + 54
    S.arka_.append(lambda dr, q, n: dr.pk(184, (X[1] - 60 + 60 * smooth(Z, Z + 10, q) - 30, -60, 0), .5) if q >= Z else None)
    ust(S, Z + 10, s, T_UNL, 18), ust(S, Z + 12, k, T_UNL, 18), ust(S, Z + 14, j, T_UNL, 18), ust(S, Z + 14, m, T_UNL, 18)
    S.cek = [(0, dict(x=0, s=.99, zy=706))]
    return S.son(Z + 44)


def tunel():
    """Siyah kayaya tunel cizer: bazisi gecer, bazisi carpar."""
    S = Grup({"S": (120, 1), "I": (-700, 1), "M": (-760, 1), "B": (-820, 1)}, 27, 27, YESIL)
    s, i, m, b = S.hep
    KX = 210
    kap = lambda t: smooth(6, 52, t)
    S.efk_on = None
    TREN = [9999]

    def duv(dr, t, n):
        for x, h in ((KX + 90, 330), (KX + 190, 420), (KX + 300, 380)):
            dr.seg((x, 60, 0), (x, -h, 0), 220, (0x7C, 0x76, 0x70))
        dr.seg((KX - 4, 0, 0), (KX + 8, -260, 0), 26, (0x94, 0x8E, 0x86))
        u = kap(t)                                              # boyanan kemer
        if u > .02:
            dr.seg((KX + 78, 20, 0), (KX + 78, -150 * u, 0), 130, BLACK, wb=130)
            dr.top((KX + 78, -150 * u, 0), 65, BLACK)
            if u > .8:
                for g in (-1, 1):
                    dr.seg((KX + 78 + g * 20, 2, 0), (KX + 78 + g * 60, 40, 0), 6, BEYAZ)
    S.arka_.append(duv)
    # boyar
    s.k(0, x=KX - 60)
    ayak(s, 0, 1, KX - 60, 1)
    firca = lambda dr, t, n: (dr.seg(s.pose(t)["hr"], add(s.pose(t)["hr"], (34 * yon(s, t), -20, 0)), 7, KAHVE), dr.seg(add(s.pose(t)["hr"], (28 * yon(s, t), -18, 0)), add(s.pose(t)["hr"], (40 * yon(s, t), -26, 0)), 16, BLACK)) and None if t < 74 else None
    S.efk.append(firca)
    for q in range(8):
        s.k(4 + q * 6, rh=(66, (-50, 40)[q % 2] + q * 3, 0), lean=(12, 4)[q % 2], h=(84, 95)[q % 2])
    s.k(60, rh=(10, -40, 0), lean=0, h=95), don(s, 62, -1)
    e = kos(s, 63, -390, 4, 86)
    don(s, e, 1), otur_(s, e + 1, 6, h=40, lean=26)
    S.efk.append(lambda dr, t, n: dr.pk(145, (-440, 4, 0), .5, (0x70, 0x70, 0x78)))

    def gec(f, t):
        """Resmin icinden kosarak gecer."""
        e = kos(f, t, KX + 78, 4, 92)
        S.gizli.append((f, e - 2, 9999))
        S.iz_toz(e - 2, KX + 30, -1, .16)
        return e

    def tos(f, t, x=KX - 20):
        e = kos(f, t, x, 4, 92)
        e += e % 2
        S.tepki(f, e, (190, 70, 14), -1, 0)
        carp(S, e, (x + 24, -150), 90, 14, bw=1), S.dizi(e, [350, 349], (x + 24, -150, 0), .8, BLACK, 2.4)
        return e
    e = gec(i, 82)
    ust(S, e + 2, s, T_SORU, 18)
    e = tos(m, e + 8)
    # siyah kikirdar
    for q in range(3):
        s.k(e + 6 + q * 5, chest=-8, neck=-12), s.k(e + 8 + q * 5, chest=10, neck=6)
    e = gec(b, e + 26)
    ust(S, e + 2, s, T_UNL, 14)
    # siyah kalkip duvari yoklar
    kes(s, e + 6), gard(s, e + 6, 6)
    e2 = kos(s, e + 14, KX - 96, 4, 84)
    kes(s, e2), s.k(e2 + 5, rh=(70, -6, 0), lean=10)
    for q in range(3):
        a = e2 + 8 + q * 7
        s.k(a, rh=(56, -6, 0)), s.k(a + 3, rh=(72, -6, 0)), S.dizi(a + 3, [350], (KX - 14, -150, 0), .3, BLACK, 3)
    ust(S, e2 + 26, s, T_SORU, 14)
    # geriler, hizlanip kendi dalar: icinden tren cikar
    z = e2 + 32
    kes(s, z), don(s, z, -1)
    z = kos(s, z + 1, -330, 4, 84)
    don(s, z, 1), kes(s, z + 1), s.k(z + 8, h=66, lean=26, rh=(-30, -40, 0), lh=(34, -30, 0)), ayak(s, z + 1, z + 7, -340, 1, 40)
    S.yazi(z + 6, "CHOO CHOO", (KX + 78, -330, 0), 40, 26)
    v = kos(s, z + 12, 60, 4, 92)
    TR = v - 7
    hiz = 34

    def tren(dr, t, n):
        if TR - 26 <= t < TR:                                   # icerde buyuyen isik
            dr.top((KX + 78, -96, 0), 4 + 34 * (t - TR + 26) / 26, SARI)
        if TR <= t < TR + 60:
            x = KX + 60 - hiz * (t - TR)
            U = 760
            sag = min(x + U, KX + 60)
            if sag > x + 30:
                dr.seg((x + 40, -86, 0), (max(x + 41, sag - 40), -86, 0), 130, (0xA0, 0x20, 0x20)), dr.seg((x + 10, -30, 0), (sag, -30, 0), 30, BLACK)
                dr.seg((x, -30, 0), (x + 40, -30, 0), 50, BLACK, wb=20), dr.top((x + 6, -100, 0), 20, SARI)
                dr.seg((x + 80, -150, 0), (x + 80, -200, 0), 30, BLACK)
                for g in range(8):
                    c = x + 60 + g * 90
                    if c < sag:
                        dr.top((c, -8, 0), 22, (0x30, 0x30, 0x34)), dr.top((c + 14 * math.cos(-t * .8), -8 + 14 * math.sin(-t * .8), 0), 5, BEYAZ)
                    if c + 60 < sag and g:
                        dr.seg((c, -112, 0), (c + 40, -112, 0), 34, (0xF0, 0xE8, 0xC0))
    S.efk.append(tren)
    P = v + v % 2
    carp(S, P, (80, -120), 130, 22, -1, bw=3)
    S.firlat(s, P, -1, 700, 420, 30, 0, 2)
    # trenin penceresinden: I.G ve beyaz el sallar -> tren gecince MKR kalkar, resme bakar
    q = S.kalk(m, P + 34, "otur")
    don(m, q + 2, 1), ust(S, q + 6, m, T_SORU, 18), m.k(q + 12, neck=10)
    kes(m, q + 20), m.k(q + 26, rh=(70, 0, 0), lean=12)
    S.cek = [(0, dict(x=-20, s=1.02))]
    return S.son(q + 44)


def tahta_():
    """Tahterevalli: havaya firlayan, inerken sonrakini firlatir. KJ ise agir."""
    S = Grup({"I": (-190, 1), "S": (640, -1), "B": (-640, 1), "JK": (-720, 1), "KJ": (-800, 1)}, 28, 27, GOK)
    i, s, b, j, k = S.hep
    L, HP = 200, 46
    eg = [(0, 1.0)]                                             # 1: sol asagi, -1: sag asagi

    def egim(t):
        v = eg[0][1]
        for a, c in eg[1:]:
            v += (c - v) * max(0, min(1, (t - a) / 2.2)) if t >= a else 0
        return v
    zl = lambda t: HP * (1 - egim(t))                           # sol ucun yuksekligi
    KIR = [9999]

    def tahta(dr, t, n):
        for x in (-1, 1):
            dr.seg((x * 34, 6, 0), (0, -HP, 0), 14, (0x50, 0x50, 0x58))
        if t < KIR[0]:
            dr.seg((-L - 34, -zl(t) - 0, 0), (L + 34, -2 * HP + zl(t), 0), 13, (0xB0, 0x40, 0x38))
        else:
            u = min(1, (t - KIR[0]) / 5)
            dr.seg((-L - 34, 0, 0), (-10, -HP * (1 - u) - 2, 0), 13, (0xB0, 0x40, 0x38)), dr.seg((L + 34, -HP * 2 * (1 - u), 0), (10, -HP * (1 - u) - 2, 0), 13, (0xB0, 0x40, 0x38))
    S.arka_.append(tahta)
    rahat(i, 0, 1)
    ust(S, 6, i, T_SORU, 12), i.k(12, neck=16)
    for q in range(3):
        i.k(16 + q * 8, h=86), i.k(20 + q * 8, h=97)
    # siyah kosup sag uca ziplar: I.G ucar

    def inis(f, T, x=L):
        """Sag uca duser."""
        eg.append((T, -1)), carp(S, T, (x, -10), 70, 12)
        S.duman(T, x, .3)

    def firlat_(f, T, don_):
        """Sol uctaki T'de dikine ucar; don_ aninda sag uca iner."""
        kes(f, T - .5)
        f.k(T, zem=0), f.k(T + .5, air=1), f.k(T + 4, rh=(-30, 60, 0), lh=(36, 64, 0), ra=(-24, -80, 0), la=(26, -78, 0), lean=0, neck=-14)
        f.k(T, "l", h=95), f.k(T + 9, "l", h=1050)
        f.k(T + 10, "l", x=-L), f.k(T + 11, "l", x=L, rf=(L - 20, 0, 0), lf=(L + 24, 0, 0))
        S.gizli.append((f, T + 9.5, don_ - 10))
        f.k(don_ - 10, "l", h=1050), f.k(don_, "l", h=70)
        S.efk.append(lambda dr, t, n: dr.pk(248, (-L + 40, -640, 0), .6 * (1 - (t - T - 12) / 8), BEYAZ) if T + 12 <= t < T + 20 else None)

    def bas_uca(f, t):
        """Soldan gelip asagidaki sol uca cikar."""
        e = kos(f, t, -L, 4, 84)
        kes(f, e), rahat(f, e, 5)
        return e
    e = kos(s, 24, 330, 4, 80)
    kes(s, e), s.k(e + 4, h=62, lean=24), s.k(e + 4, air=0), s.k(e + 5, air=1, ra=(-20, -80, 0), la=(24, -76, 0))
    T = e + 18
    T += T % 2
    yay(s, e + 4, T, L, 70, 300)
    inis(s, T)
    in_(s, T, L, -1)
    firlat_(i, T, T + 54)
    don(s, T + 12, 1)
    e2 = kos(s, T + 13, 420, 4, 80)
    don(s, e2, -1), rahat(s, e2 + 1, 6)
    s.k(e2 + 8, neck=-30), s.k(e2 + 20, neck=-30)
    eg.append((T + 16, 1))
    # beyaz cikar, yukari bakar; I.G duser
    bas_uca(b, T + 16)
    b.k(T + 42, neck=-30), ust(S, T + 44, b, T_UNL, 9)
    T2 = T + 54
    inis(i, T2)
    in_(i, T2, L, -1) if 0 else (i.k(T2, h=70), i.k(T2 + .1, air=0), i.k(T2 + 4, h=56, lean=26), i.k(T2 + 10, h=94, lean=0, rh=(-8, -70, 0), lh=(10, -70, 0), neck=0))
    firlat_(b, T2, T2 + 52)
    don(i, T2 + 12, 1), zipla(i, T2 + 13, 12, 330, 170)
    kes(i, T2 + 38), don(i, T2 + 39, -1)
    eg.append((T2 + 18, 1))
    # JK cikar; beyaz bagirarak duser
    bas_uca(j, T2 + 14)
    j.k(T2 + 40, neck=-30), ust(S, T2 + 42, j, T_UNL, 9)
    T3 = T2 + 52
    inis(b, T3)
    b.k(T3, h=70), b.k(T3 + .1, air=0), b.k(T3 + 4, h=56, lean=26), b.k(T3 + 10, h=94, lean=0, rh=(-8, -70, 0), lh=(10, -70, 0), neck=0)
    firlat_(j, T3, T3 + 62)
    don(b, T3 + 12, 1), zipla(b, T3 + 13, 12, 250, 150)
    kes(b, T3 + 38), don(b, T3 + 39, -1)
    eg.append((T3 + 20, 1))
    # KJ agir agir gelir, uca basar; JK duser: tahta kipirdamaz, kirilir
    e = yuru(k, T3 + 4, -L, 5, 62)
    kes(k, e), rahat(k, e, 5, h=97)
    T4 = max(T3 + 62, e + 12)
    T4 += T4 % 2
    j.ch["h"] = [q for q in j.ch["h"] if q[0] <= T3 + 9] + [(T4 - 10, 1050, "l"), (T4, 160, "l")]
    S.gizli = [g for g in S.gizli if not (g[0] is j)] + [(j, T3 + 9.5, T4 - 10)]
    KIR[0] = T4
    carp(S, T4, (L, -90), 110, 18, bw=2)
    kes(j, T4), S.firlat(j, T4 + 1, 1, 30, 200, 12, 0), S.patla(T4, (60, 0, 0), .6, (0xB0, 0x40, 0x38))
    k.k(T4 + 8, neck=12), k.k(T4 + 20, neck=0)
    ust(S, T4 + 14, k, T_SORU, 18)
    for f in (i, b, s):
        ust(S, T4 + 10, f, T_UNL, 14)
    don(k, T4 + 34, -1), yuru(k, T4 + 35, -420, 6, 50)
    S.cek = [(0, dict(x=0, s=1.02))]
    return S.son(T4 + 62)


def limbo():
    """Limbo: cubuk her turda alcalir; herkesin yontemi baska."""
    S = Grup({"JK": (-640, 1), "I": (-640, 1), "S": (-640, 1), "KJ": (-640, 1), "B": (-640, 1), "M": (430, -1)}, 29, 27, PEMBE)
    j, i, s, k, b, m = S.hep
    rahat(m, 0, 1), m.k(0, var=1, sa=100, sx=20, sy=-40)
    boy = [(0, 158), (100, 118), (186, 70), (262, 70)]
    KIR = [9999]

    def by(t):
        v = boy[0][1]
        for a, c in boy[1:]:
            v += (c - v) * smooth(a, a + 8, t)
        return v

    def direk(dr, t, n):
        for x in (-14, 14):
            dr.seg((x, 8, 0), (x, -250, 0), 9, (0x70, 0x70, 0x78))
        if t < KIR[0]:
            dr.seg((-44, -by(t), 0), (44, -by(t), 0), 13, (0xE0, 0x40, 0x30)), dr.seg((-16, -by(t), 0), (16, -by(t), 0), 13, BEYAZ)
    S.efk.append(direk)

    def nota(dr, q, n):
        for g in range(5):
            u = ((q / 34) + g / 5) % 1
            x, y = 200 + 60 * g + 20 * math.sin(q * .2 + g), -280 - 160 * u
            dr.top((x, y, 0), 10, BLACK), dr.seg((x + 9, y, 0), (x + 9, y - 40, 0), 5, BLACK)
    S.arka_.append(nota)
    for q in range(0, 330, 12):                                 # MKR tempo tutar
        m.k(q + 4, h=91, lh=(20, -30, 0)), m.k(q + 9, h=96, lh=(26, 10, 0))
    # 1: I.G geriye yaslanip gecer
    e = kos(i, 4, -170, 4, 78)
    kes(i, e), i.k(e + 6, h=66, lean=-50, chest=-20, neck=34, rh=(-30, -30, 0), lh=(30, 30, 0)), ayak(i, e, e + 5, -160, 1, 30)
    e = alcal(i, e + 7, 130, 5, 60, 48, lean=-56, chest=-18, neck=40)
    kes(i, e), rahat(i, e, 6), i.k(e + 12, rh=(10, 76, 0), lh=(-8, 74, 0)), i.k(e + 22, rh=(-8, -70, 0), lh=(10, -70, 0))
    kos(i, e + 24, 640, 4, 70)
    # 2: JK isinlanir
    boy[1] = (e - 4, 118)
    t = e + 6
    q = kos(j, t, -130, 4, 80)
    kes(j, q), j.k(q + 5, neck=16, lean=8), j.k(q + 11, neck=0, lean=0)
    S.isinlan(j, q + 14, 170, c=MOR)
    S.dizi(q + 14, ELEK, (0, 0, 0), .5, MOR, 2)
    kes(j, q + 17), rahat(j, q + 17, 5), ust(S, q + 18, m, T_SORU, 12), kos(j, q + 26, 640, 4, 74)
    # 3: siyah dizustu kayar
    boy[2] = (q + 20, 74)
    t = q + 24
    q = kos(s, t, -260, 4, 88)
    kes(s, q)
    s.k(q + 1, air=0), s.k(q + 5, h=44, air=1, lean=-52, chest=-16, neck=30, ra=(-60, -26, 0), la=(-54, -26, 0), rh=(-40, 50, 0), lh=(40, 60, 0))
    s.k(q + 18, "l", x=210) if 0 else [s.k(q + 5 + g, "l", x=-240 + 450 * (1 - (1 - g / 18) ** 2)) for g in range(0, 19, 2)]
    S.iz_toz(q + 6, -120, 1, .2), S.iz_toz(q + 12, 60, 1, .16)
    s.k(q + 23, h=44, lean=-10), s.k(q + 25, air=1, rf=(180, 0, 0), lf=(232, 0, 0)), s.k(q + 30, h=60, lean=16, ra=(-26, -58, 0), la=(26, -58, 0), chest=8, neck=0), s.k(q + 30.1, air=0)
    s.k(q + 36, h=95, lean=0, rh=(-8, -70, 0), lh=(10, -70, 0)), ust(S, q + 28, m, T_UNL, 12)
    kos(s, q + 40, 640, 4, 74)
    # 4: KJ gelir, egilmez: cubugu kafasiyla degil karniyla kirar
    boy[3] = (q + 30, 110)
    e = yuru(k, q + 26, 130, 6, 60)
    x_ = [t_ for t_ in range(int(q + 26), int(e)) if k.v("x", t_) > -30][0]
    x_ += x_ % 2
    KIR[0] = x_
    carp(S, x_, (0, -110), 70, 8)
    S.efk.append(lambda dr, t, n: [dr.seg((g * 30 + g * 9 * (t - x_) + 16, -110 - 9 * (t - x_) + (t - x_) ** 2, 0), (g * 30 + g * 9 * (t - x_) - 16, -110 - 9 * (t - x_) + (t - x_) ** 2 + g * 14, 0), 13, (0xE0, 0x40, 0x30)) for g in (-1, 1)] if x_ <= t < x_ + 14 else None)
    ust(S, x_ + 4, m, T_UNL, 14)
    e = yuru(k, e, 290, 6, 54)
    # MKR sinirlenir: tirpani limbo cubugu diye uzatir; beyaz kosarak gelir, takilir
    kes(m, x_ + 14), don(m, x_ + 14.5, -1)
    kes(k, e), k.k(e + 1, h=94), zipla(k, e + 2, 14, 660, 360)
    B0 = e + 6
    KIR2 = B0 + 6
    e = kos(m, x_ + 40, 110, 4, 70)
    kes(m, e), m.k(e + 8, sa=184, sx=50, sy=-50, iki=1, lean=10, h=86)
    q = kos(b, e + 6, -60, 4, 96)
    q += q % 2
    ust(S, q - 8, b, T_UNL, 7)
    S.tepki(b, q, (150, 190, 18, 40, 1), -1, 0), carp(S, q, (-40, -150), 100, 14, -1, bw=2)
    S.dizi(q, [285, 9], (-40, -150, 0), .9, BLACK, 2.4)
    kes(m, q + 6), m.k(q + 14, sa=100, sx=20, sy=-40, lean=0, h=95), ust(S, q + 14, m, T_SORU, 18)
    b.k(q + 40, rh=(20, 60, 0)), b.k(q + 60, rh=(20, 60, 0))
    S.cek = [(0, dict(x=0, s=1.05))]
    return S.son(q + 54)


def penalti():
    """KJ kaleci: her sutu tutar; yavas yuvarlanan gol olur."""
    S = Grup({"KJ": (330, -1), "S": (-300, 1), "M": (-600, 1), "I": (-680, 1), "B": (-760, 1)}, 30, 28, YESIL)
    k, s, m, i, b = S.hep
    rahat(k, 0, 1), rahat(s, 0, 1)
    GX = 400

    def kale(dr, t, n):
        for q in range(7):
            dr.seg((GX + 10 + q * 26, 6, 0), (GX + 10 + q * 26, -250, 0), 3, (0xE8, 0xEC, 0xE8)), dr.seg((GX, -250 + q * 42, 0), (GX + 170, -250 + q * 42, 0), 3, (0xE8, 0xEC, 0xE8))
        dr.seg((GX, 6, 0), (GX, -256, 0), 14, BEYAZ), dr.seg((GX, -256, 0), (GX + 170, -256, 0), 14, BEYAZ)
    S.arka_.append(kale)
    P0 = (-170, -18, 0)
    top = [(0, P0)]                                             # (t, nokta|fn, tepe)
    TP = []                                                     # yollar

    def topu(dr, t, n):
        p, d = P0, 0
        for a, c, fn in TP:
            if a <= t < c:
                p = fn(t)
        ates_ = next((1 for a, c in YAN if a <= t < c), 0)
        if ates_:
            for g in range(5):
                dr.pk(ALEV[(n + g) % 8], add(p, (-26 * g - 10, 12, 0)), .34 - .04 * g, (TUR, SARI)[g % 2], rot=-70)
        dr.top(p, 18, BLACK), dr.top(p, 15, BEYAZ)
        a = p[0] / 18
        for g in range(3):
            dr.top(add(p, (9 * math.cos(a + g * 2.1), 9 * math.sin(a + g * 2.1), 0)), 4, BLACK)
    YAN = []
    S.efk.append(topu)

    def sut(f, t, x0=None):
        """Gerilir, kosar, vurur. Vurus ani."""
        e = kos(f, t, -236, 4, 70) if abs(f.v("x", t) + 236) > 40 else t + 4
        kes(f, e)
        V = e + 6
        V += V % 2
        f.hold(e, "lf", "rf")
        f.step("lf", e, e + 3, -206, lift=8), f.k(e + 3, rf=(-300, -50, 0), lean=-6, rh=(40, -20, 0), lh=(-40, -30, 0)), f.k(V, "hit", rf=(-186, -20, 0)), f.k(V, x=-226, lean=-14, h=92), f.k(V + 4, rf=(-150, -100, 0), lean=-20)
        f.k(V + 12, rf=(-240, 0, 0), lean=0, h=95, rh=(-8, -70, 0), lh=(12, -70, 0))
        carp(S, V, (-180, -20), 50, 5)
        return V

    def geri(t, n=20):
        """Top KJ'nin elinden yuvarlanarak geri doner."""
        p = add(k.pose(t)["hr"], (-14, 0, 0))
        TP.append((t, t + n, lambda q: (p[0] + (P0[0] - p[0]) * smooth(t, t + n, q), min(-18, p[1] + 1.4 * (q - t) ** 2), 0)))
    # 1: siyah, KJ bakmadan tek elle tutar
    V = sut(s, 12)
    a = V + 9
    TP.append((V, a, lambda q: lerp(P0, (268, -170, 0), (q - V) / 9)))
    kes(k, V), k.k(a - 3, rh=(40, 0, 0)), k.k(a, "hit", rh=(60, 8, 0)), k.k(a + 10, rh=(56, 0, 0)), k.k(a + 14, rh=(70, 10, 0)), k.k(a + 24, rh=(-8, -70, 0))
    carp(S, a + a % 2, (268, -170), 40, 4)
    TP.append((a, a + 14, lambda q, k=k: add(k.pose(q)["hr"], (-14, 0, 0))))
    geri(a + 14), ust(S, a + 6, s, T_UNL, 14)
    don(s, a + 22, -1), kos(s, a + 23, -640, 4, 76)
    # 2: MKR iki kat hizli; KJ kafayla geri yollar, MKR'ye carpar
    V = sut(m, a + 24)
    a = V + 6
    a += a % 2
    kes(k, V), k.k(a - 2, neck=-14, chest=-10, lean=-8), k.k(a, "hit", neck=20), k.k(a, lean=14, chest=12), k.k(a + 9, lean=0, chest=4, neck=0)
    TP.append((V, a, lambda q, V=V: lerp(P0, (296, -196, 0), (q - V) / (a_ - V))))
    a_ = a
    c = a + 8
    TP.append((a, c, lambda q, a=a: lerp((296, -196, 0), (-204, -180, 0), (q - a) / 8)))
    TP[-2] = (V, a, lambda q, V=V, a=a: lerp(P0, (296, -196, 0), (q - V) / (a - V)))
    carp(S, a, (290, -196), 60, 6), S.tepki(m, c, (330, 170, 18), -1, 0), carp(S, c, (-204, -180), 80, 12, -1, bw=2)
    TP.append((c, c + 18, lambda q, c=c: (-204 + 34 * (q - c) / 18, min(-18, -180 - 12 * (q - c) + 1.6 * (q - c) ** 2), 0)))
    # 3: I.G alevli sut: KJ tutar, kale cizgisine kadar kayar
    t = c + 22
    e = kos(i, t, -330, 4, 80)
    kes(i, e), i.k(e + 6, h=74, lean=20, rh=(-20, -50, 0), lh=(30, -40, 0)), i.k(e + 20, h=70)
    S.aura(i, e, e + 34, .5, (0xC8, 0xC8, 0x20))
    V = sut(i, e + 22)
    S.bw[V] = 2
    a = V + 7
    a += a % 2
    YAN.append((V, a + 12))
    kes(k, V), k.k(a, rh=(62, 0, 0), lh=(60, -14, 0), h=80, lean=16)
    ayak(k, V, a - 1, 330, -1, 40)
    TP.append((V, a, lambda q, V=V, a=a: lerp(P0, (262, -150, 0), (q - V) / (a - V))))
    TP.append((a, a + 22, lambda q: add(k.pose(q)["hr"], (-14, 0, 0))))
    carp(S, a, (262, -150), 110, 16, bw=2)
    k.k(a + 14, x=366, lean=24), k.k(a, rf=(k.v("rf_x", a), 0, 0), lf=(k.v("lf_x", a), 0, 0)), k.step("rf", a + 1, a + 6, 410, lift=6), k.step("lf", a + 7, a + 12, 340, lift=6)
    S.iz_toz(a + 2, 330, 1, .25)
    k.k(a + 24, h=95, lean=0, rh=(30, -30, 0), lh=(20, -60, 0))
    ust(S, a + 16, i, T_UNL, 14)
    geri(a + 22, 22)
    don(i, a + 26, -1), kos(i, a + 27, -680, 4, 80)
    # 4: KJ arkasini doner, omuz silker; beyaz minicik vurur, top agir agir girer
    t = a + 34
    e = yuru(b, t, -240, 5, 62)
    kes(k, t), k.k(t + 6, x=350, rh=(-6, -70, 0), lh=(10, -70, 0)), don(k, t + 10, 1), k.k(t + 20, rh=(16, 20, 0), neck=10), k.k(t + 40, rh=(16, 20, 0))
    kes(b, e), b.k(e + 5, rf=(-236, -10, 0)), b.k(e + 8, rf=(-190, -16, 0)), b.k(e + 14, rf=(-262, 0, 0))
    V = e + 8
    U = 62
    TP.append((V, V + U, lambda q: (P0[0] + (GX + 60 - P0[0]) * (1 - (1 - (q - V) / U) ** 1.4), -18, 0)))
    TP.append((V + U, 9999, lambda q: (GX + 60, -18, 0)))
    ust(S, V + 40, k, T_SORU, 12)
    kes(k, V + U - 8), k.k(V + U - 2, neck=26, lean=10), don(k, V + U + 4, 1), ust(S, V + U, k, T_UNL, 16)
    S.yazi(V + U + 2, "GOAL!", (-60, -350, 0), 110, 60, KIRM)
    kes(b, V + U), b.k(V + U + 5, rh=(12, 76, 0), lh=(-10, 74, 0), h=97, lean=0)
    for q in range(3):
        z = V + U + 6 + q * 14
        b.k(z, air=0, h=86), b.k(z + 1.5, air=1, ra=(-14, -88, 0), la=(16, -86, 0)), b.k(z + 6, h=150), b.k(z + 11, h=92), b.k(z + 12, air=0)
    S.cek = [(0, dict(x=20, s=.98))]
    return S.son(V + U + 58)


def halter():
    """Halter: siyah ve MKR kaldiramaz, KJ tek parmakla goge atar; sonra geri duser."""
    S = Grup({"S": (-60, 1), "M": (330, -1), "KJ": (-680, 1)}, 31, 26, KUM)
    s, m, k = S.hep
    rahat(m, 0, 1), rahat(s, 0, 1)
    BX = 40
    hal = []                                                    # (a, b, fn(t)->(x, y, egri))

    def bar(dr, t, n):
        x, y, e = BX, -44, 0
        for a, b, fn in hal:
            if a <= t < b:
                x, y, e = fn(t)
        if y < -1400:
            return
        dr.seg((x, y, 0), (x + .1, y, 0), 88, (0x2A, 0x2A, 0x30)), dr.seg((x, y, 0), (x + .1, y, 0), 60, (0x44, 0x44, 0x4C)), dr.top((x, y, 0), 9, (0xB0, 0xB0, 0xB8))
        c = dr.cam.scr((x - 25, y - 32 + 24, 0))
        text(dr, "999", c[0], c[1] - 14, 18, BEYAZ, w=4, slant=0)
    S.efk.append(bar)
    # siyah: tutar, ceker, titrer, ayagi kayar
    kes(s, 8), s.k(16, x=-30, h=58, lean=46, chest=20, rh=(34, -64, 0), lh=(30, -66, 0)), ayak(s, 8, 14, -30, 1, 34)
    s.touch(17, 72, "rh", lambda t: (BX - 6, -46, 0), 2), s.touch(17, 72, "lh", lambda t: (BX - 10, -42, 0), 2)
    for q in range(9):
        s.k(22 + q * 5, h=(66, 76)[q % 2], lean=(36, 20)[q % 2], neck=(-10, -30)[q % 2])
    S.efk.append(lambda dr, t, n: [dr.top((-30 + g * 22, -200 - (t * 7 + g * 13) % 50, 0), 5, (0x50, 0xA0, 0xF0)) for g in (-1, 0, 1)] if 30 <= t < 72 else None)
    P = 72
    s.pins = [(a, min(c, P), *z) for a, c, *z in s.pins]
    S.firlat(s, P, -1, 130, 40, 9, 10), ust(S, P + 6, m, T_SORU, 12)
    # MKR: ellerini ovusturur, omuzlar; ayaklari yere gomulur gibi titrer
    q = yuru(m, P + 4, 130, 5, 56)
    kes(m, q), m.k(q + 5, rh=(30, -20, 0), lh=(36, -20, 0)), m.k(q + 8, rh=(40, -20, 0), lh=(26, -20, 0)), m.k(q + 11, rh=(30, -20, 0), lh=(36, -20, 0))
    m.k(q + 18, x=108, h=52, lean=48, rh=(40, -60, 0), lh=(44, -60, 0)), ayak(m, q + 12, q + 17, 112, -1, 34)
    m.touch(q + 19, q + 62, "rh", lambda t: (BX + 8, -44, 0), 2), m.touch(q + 19, q + 62, "lh", lambda t: (BX + 12, -40, 0), 2)
    S.aura(m, q + 28, q + 62, .5, (0xE0, 0x18, 0x18))
    for g in range(7):
        m.k(q + 24 + g * 5, h=(58, 70)[g % 2], lean=(44, 24)[g % 2], neck=(-6, -26)[g % 2])
    e_ = S.kalk(s, P + 24, "otur")
    # KJ gelir; ikisi bakar
    t = q + 62
    kes(m, t), m.k(t + 8, x=230, h=78, lean=30, chest=20, neck=10, rh=(10, -66, 0), lh=(20, -64, 0)), ayak(m, t, t + 8, 230, -1)
    e = yuru(k, t - 34, -40, 5, 62) if 0 else t
    kes(s, t - 30), don(s, t - 29, 1), rahat(s, t - 28, 6)
    # siyah kenara cekilir
    sx = s.v("x", t - 20)
    e = zipla(k, kos(k, t - 24, -330, 4, 80), 16, -20, 330)
    kes(k, e), rahat(k, e, 6)
    ust(S, e, s, T_SORU, 12)
    Z = e + 12
    k.k(Z, rh=(58, -58, 0), lean=20, h=80), k.touch(Z, Z + 6, "rh", lambda q: (BX - 6, -46, 0), 2)
    k.k(Z + 14, rh=(24, 74, 0), lean=0, h=97, neck=-14)
    ust(S, Z + 12, s, T_UNL, 14), ust(S, Z + 12, m, T_UNL, 14)
    tasi = lambda q: (*add(k.pose(q)["hr"], (0, -46, 0))[:2], 0)
    hal.append((Z + 6, Z + 30, lambda q: ((BX + (tasi(q)[0] - BX) * smooth(Z + 6, Z + 12, q)), -44 + (tasi(q)[1] + 44) * smooth(Z + 6, Z + 12, q), 0)))
    kes(m, Z + 10), rahat(m, Z + 12, 6)
    k.k(Z + 24, h=74, rh=(20, 40, 0)), k.k(Z + 29, "hit", rh=(10, 77, 0)), k.k(Z + 29, h=98)
    U = Z + 30
    hal.append((U, 9999, lambda q: (0, -260 - 60 * (q - U), 0) if q < U + 30 else (190, -3000, 0)))
    carp(S, U + U % 2, (0, -250), 80, 8)
    don(k, U + 12, -1), kos(k, U + 14, -720, 4, 70)
    # geri duser: MKR'nin ustune, siyah kenarda
    m.k(U + 10, neck=-34), s.k(U + 10, neck=-34), kes(s, U + 14), s.k(U + 15, neck=-34)
    G = U + 62
    G += G % 2
    MX = m.v("x", G)
    hal.append((G - 9, G, lambda q: (MX, -1000 + (1000 - 230) * (q - G + 9) / 9, 0)))
    hal.append((G, 9999, lambda q: (MX - 4, -52, 0)))
    hal[1] = (U, G - 9, hal[1][2])
    S.efk.append(lambda dr, q, n: dr.seg((MX - 60 * (q - G + 40) / 40, 2, 0), (MX + 60 * (q - G + 40) / 40, 2, 0), 9, (0x8A, 0x7C, 0x60)) if G - 40 <= q < G else None)
    ust(S, G - 14, m, T_UNL, 10)
    kes(m, G), m.k(G + 1.5, "l", h=13, pitch=-88, lean=0), m.k(G + .5, air=1), m.k(G + 2, ra=(10, -96, 0), la=(-6, -98, 0), rh=(30, 60, 0), lh=(20, 70, 0), neck=-20)
    carp(S, G, (MX, -40), 150, 26, bw=4), S.patla(G, (MX, 0, 0), 1.0, BLACK), S.duman(G + 2, MX, 1.0)
    S.arka_.append(lambda dr, q, n: cracks(dr, MX, (q - G) / 2, 12, 260, 4, BLACK, 9) if q >= G else None)
    # siyah parmak ucuyla iter: MKR'nin eli kalkar
    don(s, G + 8, 1), ust(S, G + 8, s, T_UNL, 14)
    m.k(G + 40, rh=(40, 50, 0)), m.k(G + 46, rh=(20, 70, 0)), m.k(G + 52, rh=(40, 50, 0))
    S.cek = [(0, dict(x=20, s=1.35)), (t - 26, dict(x=0, s=1.05))]
    return S.son(G + 60)


def agac():
    """MKR agaci keser: hicbir sey olmaz... KJ yaslanana kadar."""
    S = Grup({"M": (-300, 1), "I": (330, -1), "KJ": (760, -1), "B": (430, -1)}, 32, 27, YESIL)
    m, i, k, b = S.hep
    rahat(i, 0, 1), rahat(b, 0, 1)
    m.k(0, var=1, sa=60, sx=20, sy=-40, iki=1)
    AX, CY = [0, 9999], -120
    DUS = [9999]

    def agac_(dr, t, n):
        ky = lambda x, y: (x, y, 0)
        dr.seg(ky(0, 6), ky(0, CY + 8), 56, KAHVE, wb=50), dr.seg(ky(-40, 8), ky(-10, -40), 20, KAHVE), dr.seg(ky(40, 8), ky(10, -40), 20, KAHVE)
        u = max(0, t - DUS[0])
        kay_ = min(50, u * 5)
        a = -math.radians(min(84, max(0, u - 6) ** 2 * .42))
        px, py = -kay_ * .8, CY + kay_ * .55
        R = lambda x, y: (px + x * math.cos(a) - y * math.sin(a), py + x * math.sin(a) + y * math.cos(a), 0)
        if t < DUS[0] + 90:
            dr.seg(R(0, 0), R(0, -330), 50, KAHVE, wb=44)
            for x, y, w in ((-90, -330, 110), (90, -330, 110), (0, -400, 130), (-50, -470, 90), (56, -460, 90)):
                dr.top(R(x, y), w, (0x2F, 0x6B, 0x35))
            for x, y in ((-60, -350), (40, -420), (100, -320)):
                dr.top(R(x, y), 13, (0xD0, 0x30, 0x30))
        else:
            dr.seg(R(0, 0), R(0, -330), 50, KAHVE, wb=44)
            for x, y, w in ((-90, -330, 110), (90, -330, 110), (0, -400, 130), (-50, -470, 90), (56, -460, 90)):
                dr.top(R(x, y), w, (0x2F, 0x6B, 0x35))
    S.arka_.append(agac_)
    # MKR hazirlanir: kosar, yarar, arkaya gecer
    m.k(10, h=80, lean=16), S.aura(m, 6, 34, .5, (0xE0, 0x18, 0x18))
    ust(S, 14, i, T_SORU, 12)
    e = kos(m, 26, -120, 4, 80)
    V = e + 4
    V += V % 2
    kes(m, V - 2), m.k(V - 2, sa=165, sx=-10, sy=-10), m.k(V, "hit", sa=10), m.k(V, lean=26, h=74, sx=44, sy=-20)
    S.isinlan(m, V + 1, 170, c=(0xE0, 0x18, 0x18))
    kes(m, V + 4), m.k(V + 5, sa=-20, sx=40, sy=-40, h=66, lean=24), ayak(m, V + 3, V + 8, 170, 1, 44)
    carp(S, V, (0, CY), 1, 10, bw=3)
    S.hits[-1] = (V, (0, CY, 0), 90, 10, 1)
    S.efk.append(lambda dr, q, n: dr.needle(dr.cam.scr((-420, CY + 50, 0)), dr.cam.scr((420, CY - 50, 0)), 16 * (1 - (q - V) / 8), BEYAZ, 8, 1, .5) if V <= q < V + 8 else None)
    m.k(V + 24, sa=-20), m.k(V + 34, h=95, lean=0, sa=70, sx=16, sy=-36)
    # hicbir sey olmaz: beyaz gelir, agaca vurur, gulerler
    for f in (i, b):
        f.k(V + 34, neck=0), f.k(V + 40, neck=-20), f.k(V + 52, neck=0)
    S.yazi(V + 40, "...", (0, -620, 0), 60, 30) if 0 else None
    don(m, V + 40, -1), ust(S, V + 44, m, T_SORU, 14)
    t = V + 54
    zipla(i, t, 16, 80 if 0 else 60, 260) if 0 else None
    for f in (i, b):
        for q in range(5):
            f.k(t + 2 + q * 5, chest=-10, neck=-14, rh=(14, -30, 0)), f.k(t + 4 + q * 5, chest=12, neck=6)
        f.k(t + 32, chest=4, neck=0, rh=(-8, -70, 0))
    ust(S, t + 14, m, T_UNL, 14)
    # MKR hiddetle cekip gider (sola, agacin onunden)
    e = yuru(m, t + 30, -260, 5, 56)
    # KJ islik calarak gelir, agaca yaslanir
    a = kos(k, t + 20, 520, 4, 60)
    a = zipla(k, a, 18, 150, 330)
    don(k, a, 1)
    e2 = yuru(k, a + 1, 92, 6, 40)
    kes(k, e2)
    L = e2 + 8
    k.k(L, lean=-14, chest=-4, neck=4, x=76, rh=(20, -40, 0), lh=(30, -40, 0))
    don(m, L - 6, 1) if yon(m, L - 6) < 0 else None
    DUS[0] = L + 4
    S.dizi(L + 4, [350, 349], (0, CY, 0), .6, BLACK, 3)
    ust(S, L + 6, k, T_SORU, 10)
    k.k(L + 9, lean=0, x=92), don(k, L + 14, -1)
    ust(S, L + 10, m, T_UNL, 10)
    don(m, L + 14, -1)
    kos(m, L + 15, -400, 4, 70)
    G = DUS[0] + 20
    G += G % 2
    kes(m, G - 2), m.k(G - 1.5, air=1), m.k(G, "l", h=13, pitch=-88), m.k(G + 2, ra=(6, -97, 0), la=(-6, -98, 0), rh=(30, 60, 0), lh=(20, 70, 0), neck=-24, lean=0)
    carp(S, G, (-330, -30), 120, 24, bw=3), S.duman(G, -380, 1.1), S.duman(G + 2, -200, .8)
    for f in (i, b):
        kes(f, G - 10), rahat(f, G - 8, 5, neck=-6), ust(S, G + 6, f, T_UNL, 14)
    # elma KJ'nin eline duser
    S.efk.append(lambda dr, q, n: dr.top((k.pose(q)["hr"][0], min(k.pose(q)["hr"][1] - 14, -600 + 24 * (q - G - 8)), 0), 13, (0xD0, 0x30, 0x30)) if G + 8 <= q < G + 52 else None)
    kes(k, G + 10), k.k(G + 20, rh=(44, 4, 0), neck=0), k.k(G + 36, rh=(20, 34, 0)), k.k(G + 40, rh=(18, 32, 0), neck=10), k.k(G + 44, neck=-4), k.k(G + 52, neck=8)
    S.cek = [(0, dict(x=20, s=1.0))]
    return S.son(G + 62)
