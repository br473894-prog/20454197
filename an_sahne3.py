"""Anlar: sahneler (3. bolum)."""
from an_sahne2 import *  # noqa: F401,F403
from an_sahne2 import T_SORU, T_UNL, KALP

ALTI = ("S", "B", "M", "I", "KJ", "JK")
GRI2 = (0x50, 0x50, 0x58)


def sirt(S, f, t, d, n=10, dx=80, yuz=0):
    """Kalas gibi devrilir (d yonune). yuz: yuzustu."""
    kes(f, t)
    s, x = yon(f, t), f.v("x", t)
    f.k(t, pitch=0), f.k(t + 1, air=0), f.k(t + 3, air=1, ra=(0, -96, 0), la=(8, -95, 0), rh=(4, -72, 0), lh=(8, -72, 0), lean=0, chest=0, neck=0)
    f.k(t + n * .5, h=74)
    f.k(t + n, "l", pitch=90 * d * s, h=12, x=x + d * dx)
    f.k(t + n + 4, h=18), f.k(t + n + 7, h=11)
    S.efk.append(("toz", t + n, x + d * (dx + 50), d))
    return t + n


def domino():
    """Tek sira yuruyus; bastaki durur, hepsi carpar, sonra sirayla devrilirler."""
    S = Grup({n: (-880 - 96 * i, 1) for i, n in enumerate(("I", "B", "S", "JK", "M", "KJ"))}, 14, 25, KUM)
    F = S.hep
    N = 20
    for i, f in enumerate(F):
        x0, x1 = f.v("x", 0), 230 - 96 * i
        for q in range(N):                                      # adim adim, ayni ritimde
            a, b = q * 5, q * 5 + 5
            xe = x0 + (x1 - x0) * (q + 1) / N
            ft, g = ("rf", 1) if q % 2 == 0 else ("lf", -1)
            f.k(a, **{n: f.vec(n, a) for n in ("rf", "lf")}), f.step(ft, a, b - .4, xe + 24, lift=16)
            f.k(a + 2.5, h=97), f.k(b, x=xe, h=92, rh=(-30 * g, -56, 0), lh=(30 * g, -56, 0), lean=0, neck=-4)
        kes(f, N * 5)
    T = N * 5
    i = F[0]
    # yerde bir sey gorur, zank diye durur; digerleri carpar
    rahat(i, T, 4), ust(S, T + 2, i, T_UNL, 14)
    for n, f in enumerate(F[1:], 1):
        t = T + 2 + n * 4
        kes(f, T), f.k(t, x=230 - 58 * n, lean=16, neck=20, h=92), ayak(f, T, t, 230 - 58 * n, 1, 16)
        f.k(t + 5, lean=-2, neck=0), S.dizi(t, [350], (258 - 58 * n, -160, 0), .3, BLACK, 3)
        carp(S, t + t % 2, (250 - 58 * n, -140), 30, 4, stop=0)
    t = T + 34
    don(i, t - 4, 1), i.k(t + 4, lean=30, chest=20, neck=14)
    S.efk.append(lambda dr, q, n: dr.pk(241, (306, -4, 0), .3, rot=90) if q < t + 16 else None)
    i.k(t + 12, lean=54, h=78, rh=(50, -56, 0))
    ust(S, t + 6, F[5], T_SORU, 14)
    # egilince arkasindakine poposu carpar: domino geriye dogru
    Z = t + 12
    for n, f in enumerate(F[1:], 1):
        sirt(S, f, Z + n * 4, -1, 9, 44)
        carp(S, (Z + n * 4 + 9) // 2 * 2, (f.v("x", Z) - 60, 0), 1, 5, stop=0)
    E = Z + 26
    S.efk.append(lambda dr, q, n: dr.pk(241, add(i.pose(q)["hr"], (4, -6, 0)), .3, rot=30) if t + 16 <= q < E + 22 else None)
    kes(i, E - 6), i.k(E + 2, lean=0, h=95, rh=(20, 14, 0), chest=2, neck=4), i.k(E + 12, rh=(14, 18, 0), neck=10)
    don(i, E + 18, -1), i.k(E + 20, rh=(6, -60, 0), neck=-4), ust(S, E + 22, i, T_SORU, 22), i.k(E + 30, neck=16)
    S.cek = [(0, dict(x=-60, s=.98)), (t - 6, dict(x=20, s=1.15))]
    return S.son(E + 50)


def duello():
    """MKR tirpan, I.G mizrak: gercek silahli dovus."""
    S = Grup({"M": (-300, 1), "I": (300, -1)}, 15, 28, GECE)
    m, i = S.hep
    for f, a in ((m, 70), (i, 110)):
        f.k(0, var=1, sa=a, sx=22, sy=-36, iki=1)
    S.yazi(3, "MKR", (-300, -330, 0), 44, 26, BEYAZ), S.yazi(3, "I.G", (300, -330, 0), 44, 26, BEYAZ)
    t1, t2 = kos(m, 22, -130), kos(i, 22, 130)
    t = max(t1, t2) + 8
    t += t % 2
    iz = lambda t, a, col, u0, u1: S.efk.append(lambda dr, q, n: dr.savur(a.pose(t)["chest"], 150, u0, u1, (q - t + 2) / 2, 22, col) if t - 2 <= q < t + 6 else None)
    KR, SR = (0xE0, 0x18, 0x18), (0xC8, 0xC8, 0x20)
    for u, v, n in (("ust", "ust", 0), ("alt", "yan", 15), ("yan", "ust", 13), ("ust", "alt", 12), ("yan", "yan", 11)):
        t += n + n % 2
        for f, x in ((m, -118), (i, 118)):
            kes(f, t - 8), f.k(t - 1, x=x)
        S.tokus(t, u, v, 7, 20)
        iz(t, m, KR, 130, 10), iz(t, i, SR, 50, 170)
        S.dizi(t, [248, 350, 349], (0, -158, 0), .6, (0xFF, 0xE0, 0x60), 2)
    # MKR'nin savurmasi: I.G ustunden atlar, arkasindan saplar
    t += 20
    kes(i, t - 10), zipla(i, t - 10, 20, -330, 260, 1)
    S.sav(m, i, t, "yan", 8, "yok", bos=1)
    iz(t, m, KR, 170, -10)
    kes(i, t + 12), don(i, t + 15, 1), don(m, t + 24, -1)
    i.k(t + 14, sa=60, sx=26, sy=-34)
    t = S.sav(i, m, t + 28, "yan", 9, it=60)
    iz(t, i, SR, 170, -10)
    t = S.sav(i, m, t + 16, "alt", 9, it=40)
    iz(t, i, SR, -120, 70)
    t = S.sav(m, i, t + 20, "ust", 9, (190, 150, 18), agir=1)
    iz(t, m, KR, 40, 200)
    S.bw[t] = 3
    i.k(t + 14, sa=170 if yon(i, t) < 0 else 10, sx=30, sy=-10)
    e = S.kalk(i, t + 28, "kip")
    kes(i, e), gard(i, e, 4), i.k(e + 4, rh=(40, 30, 0)), i.k(e + 9, rh=(40, 30, 0))
    S.geri['I'] = e + 10
    i.k(e + 9.5, 'l', var=0), i.k(e + 10, 'l', var=1)
    i.k(e + 10, sa=58 if yon(i, e) > 0 else 122, sx=26, sy=-34)
    # auralar: son carpisma
    S.aura(m, e, e + 66, .6, KR), S.aura(i, e, e + 66, .6, SR)
    for f in (m, i):
        kes(f, e + 8), f.k(e + 16, h=76, lean=20), ayak(f, e + 8, e + 14, f.v("x", e), yon(f, e), 44)
    Z = e + 46
    mx = (m.v("x", e) + i.v("x", e)) / 2
    for f in (m, i):
        kes(f, Z - 14)
        kos(f, Z - 14, mx - yon(f, Z - 14) * 130, 3, 70)
        kes(f, Z - 8)
    Z += Z % 2
    S.tokus(Z, "ust", "ust", 8, 160)
    S.hits[-1] = (Z, (mx, -158, 0), 120, 22, 1)
    S.bw[Z] = 6
    S.dizi(Z, [285, 285, 9], (mx, -150, 0), 2.2, BEYAZ, 2.4)
    S.dizi(Z + 2, FHS, (mx, 6, 0), .5, (0x80, 0x84, 0xA0), 2.2), S.dizi(Z + 2, FHS, (mx, 6, 0), .5, (0x80, 0x84, 0xA0), 2.2, ayna=1)
    # silahlar ellerinden ucar, yere saplanir; bir an sonra obur silahi kaparlar
    for f in (m, i):
        f.k(Z + 3, "l", var=1), f.k(Z + 4, "l", var=0), gard(f, Z + 12, 8)
    yer_ = lambda q, a: (mx + a * min(1, (q - Z - 4) / 20) * 70, -160 - 420 * math.sin(math.pi * min(1, (q - Z - 4) / 20)) * 1 + 100 * min(1, (q - Z - 4) / 20), 0)

    def ucan_(dr, q, n):
        if Z + 4 <= q < Z + 46:
            u = min(1, (q - Z - 4) / 20)
            for tur, a, g in (("t", 1, 1), ("g", -1, -1)):
                an = math.radians(-90 + g * 720 * (1 - u))
                dr.silah(tur, yer_(q, a), (math.cos(an), -math.sin(an), 0), 1)
    S.efk.append(ucan_)
    carp(S, Z + 24, (mx, 0), 1, 9, stop=0)
    a = Z + 34
    for f, x in ((m, mx - 70), (i, mx + 70)):
        kes(f, a), f.k(a + 8, x=x - yon(f, a) * 34, lean=16), ayak(f, a, a + 7, x - yon(f, a) * 34, yon(f, a)), f.k(a + 10, rh=(40, -20, 0))
    # silah degisimi
    b = Z + 46
    m.silah, i.silah = "t", "g"
    eski = {}
    S.efk.append(lambda dr, q, n: [dr.silah(tur, add(f.pose(q)["hr"], (0, 0, 0)), (math.cos(math.radians(v)), -math.sin(math.radians(v)), 0), 1) for tur, f, v in (("g", m, 62), ("t", i, 118))] if q >= b else None)
    ust(S, b + 10, m, T_SORU, 18), ust(S, b + 10, i, T_SORU, 18)
    for f in (m, i):
        kes(f, b + 2), f.k(b + 8, lean=0, h=94, rh=(34, -20, 0)), f.k(b + 14, neck=16), f.k(b + 26, neck=-4)
    S.cek = [(0, dict(max=1.25)), (t1 - 2, dict(max=1.4)), (t + 26, dict(max=1.2)), (Z - 14, dict(max=1.3)), (a, dict(max=1.6))]
    return S.son(b + 44)


def kjjk():
    """KJ vs JK: isinlanarak hizli dovus."""
    S = Grup({"KJ": (-260, 1), "JK": (260, -1)}, 16, 30)
    k, j = S.hep
    S.efk.append(lambda dr, t, n: (dr.pk(238, (-120, -330, 0), 3.2), dr.pk(247, (0, -330, 0), 2.6), dr.pk(272, (96, -330, 0), 3.2, MOR)) and None if t < 30 else None)
    t = 26
    # uc isinlanma carpismasi, her seferinde baska yerde
    for n, (x, h) in enumerate(((0, 91), (-250, 91), (240, 91))):
        for f, d, c in ((k, -1, KIRM), (j, 1, MOR)):
            S.isinlan(f, t - 8, x + d * 118, d=-d, c=c)
            kes(f, t - 5), f.k(t - 3, rh=(-24, -26, 0), lean=-4)
            f.k(t, "hit", rh=(77, 5, 0)), f.k(t, lean=15, neck=-8, x=x + d * 97)
        carp(S, t, (x, -158), 90, 12, stop=2, bw=n % 2 + 1)
        S.dizi(t + .1, [9, 9, 285], (x, -158, 0), 1.1, (KIRM, MOR)[n % 2], 2)
        S.dizi(t, [78, 78], (x, -120, 0), .6, BEYAZ, 2)
        for f, d in ((k, -1), (j, 1)):
            f.k(t + 6, x=x + d * 170, lean=-4), ayak(f, t + 1, t + 8, x + d * 170, -d), kes(f, t + 10), gard(f, t + 10, 4)
        t += 26
    t = S.seri(k, j, t - 8, [("tersel",), ("karin",), ("dirsek",), ("yuksek", "blok")], 12)
    t = S.seri(j, k, t, [("alcak",), ("kafa",), ("aparkat", "yok", dict(agir=1, w=7))], 12)
    # hava: KJ yukari, JK dash ile dort yandan
    kes(k, t)
    x0 = k.v("x", t)
    k.k(t + .5, air=1), k.k(t + 3, lean=-10, chest=-14, neck=-30, rh=(10, -70, 0), lh=(24, -64, 0), ra=(4, -96, 0), la=(16, -92, 0))
    yay(k, t, t + 14, x0 + 10, 470, 480)
    kes(j, t + 6)
    a = t + 16
    for n in range(5):
        d = (-1, 1)[n % 2]
        q = a + n * 9
        q += q % 2
        S.isinlan(j, q - 6, x0 + 10 + d * 116, 480, d=-d, c=MOR)
        j.k(q - 4, air=1, ra=(-20, -80, 0), la=(26, -60, 0), rh=(-20, -20, 0))
        j.k(q, "hit", **{("rh", "lh")[n % 2]: (76, -10, 0)}), j.k(q, lean=16)
        kes(k, q), k.k(q + 3, lean=-d * yon(k, q) * 24, neck=-d * 20, x=x0 + 10 - d * 14), k.k(q + 8, lean=0, neck=0, x=x0 + 10)
        k.k(q, h=k.v("h", q)), k.k(q + 8, h=470, pitch=0)
        carp(S, q, add(k.pose(q)["belly"], (d * 14, 0, 0)), 60, 7)
        S.dizi(q, [350, 349], add(k.pose(q)["belly"], (d * 14, 0, 0)), .45, MOR, 2)
    # KJ son yumrugu havada yakalar
    v = a + 50
    v += v % 2
    S.isinlan(j, v - 6, x0 + 10 + 116, 480, d=-1, c=MOR)
    don(k, v - 2, 1)
    j.k(v, "hit", rh=(72, 0, 0)), k.k(v, rh=(40, 4, 0), lean=0, neck=0)
    k.touch(v, v + 26, "rh", lambda q: j.pose(q)["hr"], 2)
    carp(S, v, add(j.pose(v)["hr"], (0, 0, 0)), 50, 4, stop=4)
    ust(S, v + 2, j, T_UNL, 16)
    S.aura(k, v + 2, v + 44, .5, KIRM)
    # asagi cakar: 高圧
    z = v + 26
    for f in (k, j):
        kes(f, z)
    k.k(z + 4, lh=(-20, 50, 0)), k.k(z + 8, "hit", lh=(66, -30, 0)), k.k(z + 8, lean=30)
    z += 8
    z += z % 2
    carp(S, z, add(j.pose(z)["head"], (0, 0, 0)), 110, 14, bw=3, stop=2)
    S.dizi(z, [285, 285, 9], j.pose(z)["head"], 1.4, KIRM, 2)
    L = z + 8
    kes(j, z), j.k(z, "l", h=480), j.k(L, "l", h=13), j.k(L, x=x0 + 190, pitch=-90, lean=0, chest=0), j.k(z + 3, neck=-30, rh=(20, 60, 0), lh=(30, 60, 0), ra=(10, -92, 0))
    S.yere(j, L, x0 + 190, 1, 30)
    carp(S, L + L % 2, (x0 + 190, 0), 120, 24, bw=2)
    S.patla(L, (x0 + 190, 0, 0), 1.1, BLACK)
    S.arka_.append(lambda dr, q, n: cracks(dr, x0 + 190, (q - L) / 2, 13, 230, 3, BLACK, 9) if q >= L else None)
    kes(k, z + 6), yay(k, z + 6, z + 24, x0 - 60, 70, 500), in_(k, z + 24, x0 - 60, 1)
    e = z + 40
    rahat(k, e, 8), k.k(e + 14, neck=6)
    # JK bas parmagini kaldirir
    j.k(e + 14, rh=(60, -20, 0)), j.k(e + 34, rh=(60, -20, 0))
    S.cek = [(0, dict(x=0, s=1.05)), (t - V_(t), dict(x=0, s=1.0)), (a - 6, dict(x=x0 + 10, y=-520, s=1.35)), (z + 2, dict(x=x0 + 60, s=1.0, zy=600))]
    return S.son(e + 44)


def V_(t):
    return 150


def ucuc():
    """3'e 3: siyah-beyaz-MKR takimi, I.G-KJ-JK takimina karsi; uc dovus ayni anda, esler degisir."""
    S = Grup({"S": (-130, 1), "I": (-30, -1), "B": (-420, 1), "KJ": (-300, -1), "M": (190, 1), "JK": (330, -1)}, 17, 29, YESIL)
    s, i, b, k, m, j = S.hep
    x0 = {f: f.v("x", 0) for f in S.hep}
    S.yazi(2, "3 V 3", (0, -400, 0), 70, 26)
    for f, x in ((b, -640), (k, 480), (s, -560), (i, 560), (m, -480), (j, 640)):
        koy(f, 0, x, 1 if x < 0 else -1)
    H = {m: 260, k: -270, s: -70, i: 60, b: -400, j: 400}
    for n, (f, x) in enumerate(H.items()):
        kos(f, 4 + n * 2, x, 4, 96)
    t = 38
    es = [(b, k), (s, i), (m, j)]
    T = {0: t, 1: t + 4, 2: t + 8}
    komb = [[("jab", 0), ("dirsek", 0), ("kros", 1), ("cekic", 1), ("karin", 0), ("kafa", 1)],
            [("tersel", 1), ("omuz", 1), ("kroki", 0), ("diz", 0), ("kros", 1), ("jab", 0)],
            [("tersel", 0), ("karin2", 1), ("jab", 1), ("cekic", 0), ("dirsek", 0), ("omuz", 1)]]
    for g, (a, d) in enumerate(es):
        q = T[g]
        for n, (tur, kim) in enumerate(komb[g]):
            x, y = (a, d) if kim == 0 else (d, a)
            q += (12, 14, 11, 13, 12, 14)[n]
            q += q % 2
            S.vur(x, y, q, tur, "blok" if n in (0, 3) else ("karin" if tur == "diz" else ""), w=6, it=8)
            S.stops[q] = 0
        T[g] = q
    t = max(T.values()) + 14
    # es degistirme: kamera ortasinda sirt sirta
    X2 = {s: -20, b: -120, m: 85, i: -330, k: 300, j: 400}
    for f, x in X2.items():
        kes(f, t)
        e = kos(f, t, x, 4, 80) if abs(f.v("x", t) - x) > 50 else t + 8
        kes(f, max(e, t + 10)), gard(f, max(e, t + 10), 5)
    don(b, t + 22, -1), don(s, t + 22, 1), don(m, t + 22, 1), don(i, t + 24, 1), don(k, t + 24, -1), don(j, t + 24, -1)
    for f in (i, k, j):
        S.aura(f, t + 22, t + 56, .32)
    q = t + 44
    q += q % 2
    kos(i, q - 14, -210, 4, 60), kos(k, q - 14, 150, 4, 60)
    S.vur(b, i, q, "itme", (240, 120, 18), w=7, agir=1)
    S.vur(s, k, q + 6, "aparkat", (150, 250, 24), w=7, agir=1)
    kes(j, q + 4), kos(j, q + 4, 250, 4, 60)
    S.vur(m, j, q + 20, "donen", (230, 170, 20), w=8, agir=1)
    S.bw[q + 20] = 3
    t = q + 44
    # kazananlar cak yapar... sonra birbirlerine bakarlar
    don(b, t, 1)
    for f, x in ((b, -110), (s, 0), (m, 110)):
        kes(f, t), rahat(f, t + 2, 7, x)
    don(m, t + 8, -1), don(s, t + 8, 1)
    s.k(t + 16, rh=(20, 72, 0)), m.k(t + 16, rh=(20, 72, 0)), b.k(t + 16, rh=(20, 72, 0))
    carp(S, t + 16 + t % 2, (40, -230), 40, 2)
    for f in (s, b, m):
        kes(f, t + 24), f.k(t + 30, rh=(-6, -70, 0), neck=0)
        S.efk.append(("ustunde", t + 38, f, T_UNL, 12))
    z = t + 54
    S.dizi(z, SKK[2:7] * 3, (0, 0, 0), 1.0, (0x9A, 0x9A, 0x9E), 3)
    for f in (s, b, m):
        S.gizli.append((f, z + 5, z + 60))
    S.efk.append(lambda dr, q, n: [dr.pk(random.Random(n * 7 + g).choice((248, 350, 74)), (random.Random(n * 3 + g).uniform(-190, 190), -random.Random(n * 5 + g).uniform(30, 270), 0), .5, (BEYAZ, KIRM, BLACK)[g], rot=n * 40) for g in range(3)] if z + 4 <= q < z + 44 else None)
    S.cek = [(0, dict(x=0, s=1.0)), (t - 2, dict(x=0, s=1.3))]
    return S.son(z + 46)


def ipatla():
    """KJ ve JK ipi cevirir; digerleri sirayla girer; hiz artar."""
    S = Grup({"KJ": (-330, 1), "JK": (330, -1), "S": (-520, 1), "B": (-590, 1), "I": (-660, 1), "M": (-730, 1)}, 18, 25, GOK)
    k, j, s, b, i, m = S.hep
    rahat(k, 0, 1), rahat(j, 0, 1)
    faz = lambda t: .30 * t + .0016 * t * t
    SON = 232
    el = lambda f: (lambda t: (f.v("x", 0) + bw.yon(f, 0) * 46, -110 - 26 * math.cos(faz(min(t, SON))), 0))
    k.touch(0, 999, "rh", el(k), 2), j.touch(0, 999, "rh", el(j), 2)

    def ip_(dr, t, n):
        a, c = el(k)(t), el(j)(t)
        y = math.cos(faz(min(t, SON)))
        P = []
        for q in range(15):
            u = q / 14
            P.append((a[0] + (c[0] - a[0]) * u, a[1] + (c[1] - a[1]) * u - (140 * y - 4) * math.sin(math.pi * u) ** .7, 0))
        col = BLACK if math.sin(faz(t)) > 0 else (0x70, 0x70, 0x78)
        for p, q in zip(P, P[1:]):
            dr.seg(p, q, 6, col)
    S.efk.append(lambda dr, t, n: ip_(dr, t, n) if t < SON else None)
    # ipin yerden gectigi anlar: faz = pi (2n+1)
    an = []
    q = 0
    while q < SON:
        if int((faz(q) - math.pi) // math.tau) != int((faz(q + 1) - math.pi) // math.tau) or (faz(q) < math.pi <= faz(q + 1)):
            an.append(q + 1)
        q += 1
    gir = {s: (18, -150), b: (56, 150), i: (92, -50), m: (128, 50)}
    for f, (t, x) in gir.items():
        e = kos(f, t, x, 4, 90)
        kes(f, e), rahat(f, e, 3)
        for n, a in enumerate(an):
            if a > e + 5:
                g = min(5, (an[n + 1] - a) / 2.6 if n + 1 < len(an) else 5)
                f.k(a - g, h=88), f.k(a - g + .6, air=0), f.k(a - g + 1.2, air=1, ra=(-14, -80, 0), la=(16, -78, 0))
                f.k(a, h=128), f.k(a + g - .6, h=92, air=1), f.k(a + g, air=0)
                f.k(a, rh=(-26, -40, 0), lh=(30, -36, 0)), f.k(a + g, rh=(-10, -66, 0), lh=(14, -66, 0))
    S.efk.append(lambda dr, t, n: text(dr, str(sum(1 for a in an if a <= t and a > 40)), W / 2 - 30, 120, 74, BLACK, w=16, slant=0) if t > 40 else None)
    # MKR takilir, ip hepsini sarar
    P = SON - SON % 2
    carp(S, P, (0, -40), 90, 14, bw=2)
    for f, x in ((s, -66), (b, 40), (i, -24), (m, 12)):
        kes(f, P), f.k(P + 1, air=0), f.k(P + 6, x=x, h=94, lean=6, rh=(6, -60, 0), lh=(10, -58, 0)), ayak(f, P, P + 5, x, yon(f, P), 12)

    def sar(dr, t, n):
        if t >= P:
            for y in (-150, -118, -86, -54):
                dr.seg((-84, y, 0), (64, y - 12, 0), 9, (0x7A, 0x4A, 0x2A))
    S.efk.append(sar)
    for f in (s, b, i, m):
        ust(S, P + 8, f, T_UNL, 12)
    k.pins = [(a, min(c, P), *z) for a, c, *z in k.pins]
    j.pins = [(a, min(c, P), *z) for a, c, *z in j.pins]
    gard(k, P, 6), gard(j, P, 6)
    S.isinlan(k, P + 20, -200, c=KIRM), S.isinlan(j, P + 20, 200, c=MOR)
    z = P + 34
    for f, x in ((k, -160), (j, 160)):
        kes(f, z - 8), f.k(z - 4, rh=(-24, -20, 0), lean=-6), f.k(z, "hit", rh=(76, 0, 0)), f.k(z, lean=18)
    carp(S, z, (0, -130), 120, 16, bw=3)
    S.efk[S.efk.index(sar)] = lambda dr, t, n: sar(dr, t, n) if t < z else None
    for n, f in enumerate((s, b, i, m)):
        S.firlat(f, z, (-1, 1)[n % 2], 60 + 40 * n, 380 + 60 * n, 30 + 2 * n, 10, 1)
    kes(k, z + 14), rahat(k, z + 14, 8), kes(j, z + 14), rahat(j, z + 14, 8)
    k.k(z + 30, neck=-30), j.k(z + 30, neck=-30)
    S.cek = [(0, dict(x=0, s=1.0))]
    return S.son(z + 60)


def sihirbaz():
    """Beyaz sihirbaz: siyahi kutuya koyar, MKR tirpanla ikiye boler; yarilar ayri ayri kacar."""
    S = Grup({"B": (-150, 1), "S": (-330, 1), "M": (420, -1)}, 19, 24, PEMBE)
    b, s, m = S.hep
    m.k(0, var=1, sa=120, sx=22, sy=-36)
    sap = lambda t: add(b.pose(t)["head"], (0, -18, 0))
    S.efk.append(lambda dr, t, n: (dr.seg(add(sap(t), (-28, 0, 0)), add(sap(t), (28, 0, 0)), 7, BLACK), dr.seg(add(sap(t), (0, -4, 0)), add(sap(t), (0, -36, 0)), 34, BLACK)) and None)
    # selam
    b.k(6, rh=(40, 40, 0), lh=(-40, 40, 0), lean=0), b.k(14, rh=(50, -20, 0), lean=30, chest=20), b.k(26, lean=0, chest=4, rh=(30, -30, 0), lh=(20, -50, 0))
    # kutu gokten iner
    KX = 90
    KUTU = lambda dr, x, w, y=0: (dr.seg((x - w / 2 + 6, -44 + y, 0), (x + w / 2 - 6, -44 + y, 0), 84, (0x9A, 0x1C, 0x28)), dr.seg((x - w / 2 + 14, -44 + y, 0), (x + w / 2 - 14, -44 + y, 0), 60, (0xC8, 0x30, 0x3C)))
    AYR = 176
    ay = lambda t: 80 * smooth(AYR, AYR + 12, t) + 150 * smooth(AYR + 34, AYR + 70, t)
    IN = 40

    def kutu(dr, t, n):
        if t < IN - 10:
            return
        y = -max(0, (IN - t)) * 60
        for g in (-1, 1):
            KUTU(dr, KX + g * (62 + ay(t)), 124, y)
        if t > 84:                                              # basi solda, ayaklari sagda
            r = 4 * math.sin(t * .5) if t > AYR + 30 else 0
            h = (KX - 150 - ay(t), -58 + r, 0)
            dr.top(h, 20, BLACK)
            for u in (-10, 12):
                w = 22 * math.sin(t * .9 + (u > 0) * 3.1) if AYR + 34 < t < AYR + 74 else 0
                dr.seg((KX + 122 + ay(t), -44 + u, 0), (KX + 160 + ay(t), -40 + u + w * .3, 0), 14, BLACK)
                if t > AYR + 34:
                    dr.seg((KX + (30 if u < 0 else 96) + ay(t), -6, 0), (KX + (30 if u < 0 else 96) + ay(t) + w, 4, 0), 13, BLACK), dr.seg((KX - (30 if u < 0 else 96) - ay(t), -6, 0), (KX - (30 if u < 0 else 96) - ay(t) - w, 4, 0), 13, BLACK)
    S.efk.append(kutu)
    carp(S, IN, (KX, 0), 1, 9), S.duman(IN, KX, .5)
    # siyah cekinerek gelir, kutuya girer
    ust(S, IN + 2, s, T_UNL, 12)
    b.k(IN + 8, rh=(60, -10, 0)), don(b, IN + 10, -1), b.k(IN + 16, lh=(56, 6, 0)), b.k(IN + 22, lh=(30, 20, 0)), b.k(IN + 28, lh=(56, 6, 0))
    e = yuru(s, IN + 10, -210, 6, 40)
    e = zipla(s, e, 18, KX, 260)
    S.gizli.append((s, 84, 999))
    don(b, 80, 1)
    b.k(90, rh=(40, 30, 0)), b.k(96, rh=(60, 0, 0))
    S.dizi(92, [45, 47, 49, 50], (KX, -120, 0), .5, BEYAZ, 3)
    # MKR gelir
    e = kos(m, 96, 250, 5, 60)
    kes(m, e), gard(m, e, 5), m.k(e + 6, sa=120, sx=22, sy=-30)
    ust(S, e + 2, b, T_SORU, 14)
    b.k(e + 14, lh=(-20, -30, 0), rh=(40, 0, 0)), b.k(e + 22, rh=(60, -10, 0))
    m.k(AYR - 14, sa=70, sx=6, sy=40, iki=1, lean=-12), m.k(AYR - 4, sa=60, sy=50, lean=-16)
    m.k(AYR, "hit", sa=196), m.k(AYR, sx=40, sy=-20, lean=26, h=82), m.k(AYR + 16, sa=196)
    ayak(m, AYR - 14, AYR - 6, 250, -1, 40)
    carp(S, AYR, (KX, -70), 100, 14, bw=2)
    S.efk.append(lambda dr, q, n: dr.savur(m.pose(AYR)["chest"], 150, 60, 196, (q - AYR) / 2, 26, (0xE0, 0x18, 0x18)) if AYR <= q < AYR + 7 else None)
    # yarilar uzaklasir; beyaz sapkaya bakar
    ust(S, AYR + 16, b, T_UNL, 16), ust(S, AYR + 20, m, T_SORU, 16)
    kes(m, AYR + 18), m.k(AYR + 26, x=330, lean=0, h=95, sa=110, sx=20, sy=-30), ayak(m, AYR + 18, AYR + 26, 330, -1)
    kes(b, AYR + 26)
    don(b, AYR + 34, -1), kos(b, AYR + 50, -480, 5, 70)
    # kafa yarisi kovalar
    S.yazi(AYR + 40, "TA-DA!", (KX, -330, 0), 60, 34)
    S.cek = [(0, dict(x=20, s=1.3)), (AYR + 32, dict(x=40, s=1.0))]
    return S.son(AYR + 86)


def bowling():
    """KJ bowling oynar, lobutlar canli."""
    S = Grup({"KJ": (-430, 1), "S": (250, -1), "B": (305, -1), "M": (360, -1), "I": (415, -1), "JK": (470, -1)}, 20, 26, KUM)
    k = S["KJ"]
    P = S.hep[1:]
    rahat(k, 0, 1)
    for n, f in enumerate(P):
        f.k(0, h=98, lean=0, chest=0, neck=0, rh=(3, -73, 0), lh=(5, -73, 0), rf=(f.v("x", 0) - 5, 0, 0), lf=(f.v("x", 0) + 5, 0, 0))
        f.k(14 + n * 3, neck=0), f.k(20 + n * 3, neck=(-14, 14)[n % 2]), f.k(30 + n * 3, neck=0)
    ust(S, 26, P[0], T_SORU, 16)

    def top__(dr, p, a):
        dr.top(p, 32, BLACK)
        for u in (0, .5, 1.0):
            dr.top(add(p, (18 * math.cos(a + u), 18 * math.sin(a + u), 0)), 4, BEYAZ)
    # ilk atis: top yana gider (ustlerinden), hepsi rahatlar
    def atis(t, yol, son):
        kes(k, t - 26)
        yuru(k, t - 26, k.v("x", t - 26) + 90, 6, 45, rh=(34, -44, 0)) if 0 else None
        k.k(t - 14, rh=(30, -20, 0), lean=4), k.k(t - 6, rh=(-60, -20, 0), lean=20, h=84), k.k(t, "hit", rh=(40, -60, 0)), k.k(t, lean=34, h=66), k.step("lf", t - 9, t - 1, k.v("x", t - 14) + 60)
        k.k(t + 8, rh=(50, 30, 0)), k.k(t + 20, h=92, lean=4, rh=(10, -60, 0)), k.step("lf", t + 9, t + 18, k.v("x", t - 14) + 24)
        S.efk.append(lambda dr, q, n: top__(dr, add(k.pose(q)["hr"], (0, 20, 0)) if q < t else yol(q), q * .5) if t - 30 <= q < son else None)
    x0 = -360
    atis(44, lambda q: (x0 + 30 * (q - 44), -30 - max(0, 260 * math.sin(math.pi * min(1, max(0, (q - 58) / 16)))), 0) if q < 74 else (x0 + 30 * (q - 44), -30, 0), 78)
    for n, f in enumerate(P):
        kes(f, 56), f.k(60, h=52, lean=10, neck=-20), f.k(72, h=52), f.k(80, h=98, lean=0, neck=0)
        f.k(90, rh=(20, 20, 0)), f.k(98, rh=(4, -72, 0))
    # KJ: aura, dev kaya
    T = 128
    S.aura(k, 92, T + 8, .6, KIRM)
    k.k(98, neck=-10, h=90)
    for n, f in enumerate(P):
        ust(S, 104 + n, f, T_UNL, 14)
    R_ = 150
    bz = lambda q: (x0 + 26 * (q - T), -R_ + 6, 0)

    def dev_(dr, q, n):
        if 100 <= q < T:
            r = R_ * smooth(100, 116, q)
            c = (k.v("x", q), -250 - r, 0)
        elif T <= q < T + 60:
            r, c = R_, bz(q)
        else:
            return
        dr.pk(144, (c[0] - 0, c[1] + r * .8, 0), r / 95, (0x4A, 0x46, 0x44), rot=0) if 0 else None
        dr.top(c, r, BLACK), dr.top(c, r - 7, (0x5C, 0x58, 0x5A))
        a = c[0] / R_ if q >= T else 0
        for u in (0, .6, 1.2):
            dr.top(add(c, (r * .55 * math.cos(a + u), r * .55 * math.sin(a + u), 0)), r * .12, BLACK)
    S.arka_.append(dev_)
    kes(k, 104), k.k(112, rh=(10, 76, 0), lh=(-10, 76, 0), lean=0, h=97), k.k(T - 5, lean=-20, h=80), k.k(T, "hit", rh=(66, -10, 0), lh=(66, 10, 0)), k.k(T, lean=30)
    # lobutlar kacmaya calisir ama ayaklari bitisik: sekerler
    for n, f in enumerate(P):
        x = f.v("x", T)
        for h in range(3):
            a = T + 2 + h * 6 + n
            f.k(a, air=0, h=90), f.k(a + 1, air=1, ra=(-3, -96, 0), la=(5, -96, 0)), f.k(a + 3, h=130, x=x + 14 * h + 8), f.k(a + 5.5, h=98, air=1)
    V = T + 24
    V += V % 2
    carp(S, V, (260, -150), 160, 24, bw=4)
    for n, f in enumerate(P):
        S.firlat(f, V + n * 2, 1, 420 + 60 * n, 260 + 110 * (n * 2 % 5), 26, 0, 2)
    S.dizi(V, [285, 9], (260, -150, 0), 1.6, BLACK, 2.4)
    S.yazi(V + 14, "STRIKE!", (60, -330, 0), 110, 56, KIRM)
    S.efk.append(lambda dr, q, n: [dr.pk(248, (-400 + 130 * g, -420 + 50 * math.sin(q * .3 + g), 0), .5 + .2 * math.sin(q * .5 + g), (KIRM, BEYAZ, MOR)[g % 3]) for g in range(7)] if V + 14 <= q < V + 70 else None)
    rahat(k, V + 20, 8), k.k(V + 36, rh=(6, 76, 0)), k.k(V + 56, rh=(6, 76, 0))
    S.cek = [(0, dict(x=20, s=1.0))]
    return S.son(V + 72)


def uyku():
    """Hepsi uyurken MKR horlar; susturma denemeleri; sonunda bomba saati calar."""
    S = Grup({"M": (300, -1), "I": (120, -1), "S": (-60, -1), "B": (-240, -1), "JK": (-420, -1)}, 21, 24, GECE)
    m, i, s, b, j = S.hep
    for f in S.hep:
        x = f.v("x", 0)
        f.k(0, h=10, pitch=-90, lean=2, chest=3, neck=4, rh=(20, -56, 0), lh=(24, -54, 0), ra=(4, -99, 0), la=(-2, -78, 0), air=1)
    # horlama: Z'ler ve sarsinti
    HOR = [q for q in range(8, 250, 26)]
    sus = [(86, 104), (150, 172)]
    ok = lambda q: not any(a <= q < c for a, c in sus)
    for q in HOR:
        if ok(q):
            m.k(q, chest=3, neck=4), m.k(q + 10, chest=16, neck=-12), m.k(q + 20, chest=3, neck=4)
            S.efk.append(lambda dr, t, n, q=q: [text(dr, "Z", *dr.cam.scr((m.pose(q)["head"][0] + 14 + 34 * g + 1.5 * (t - q), -60 - 50 * g - 2.4 * (t - q), 0)), 26 + 14 * g, BEYAZ, w=6 + g * 2, slant=0) for g in range(3) if t - q > g * 4] and None if q <= t < q + 24 else None)
            for f in (i, s, b, j):
                f.k(q + 10, h=10), f.k(q + 12, h=17), f.k(q + 15, h=10)
            carp(S, q + 12, (300, 0), 1, 4, stop=0)
    # I.G kalkip burnunu kapatir
    kes(i, 40), i.k(44, neck=30)
    e = S.kalk(i, 46, "otur")
    don(i, e - 2, 1)
    kes(i, e), i.k(e + 6, x=210, h=70, lean=40, rh=(50, -50, 0)), ayak(i, e, e + 5, 210, 1)
    sus[0] = (e + 4, e + 26)
    i.touch(e + 7, e + 24, "rh", lambda t: add(m.pose(t)["head"], (-12, -8, 0)), 3)
    ust(S, e + 12, i, T_UNL, 10)
    # MKR sisip patlar gibi horlar: I.G ucar
    v = e + 28
    v += v % 2
    m.k(v - 4, chest=20, neck=-14), m.k(v, "hit", chest=-6, neck=20)
    S.yazi(v, "ZZZZZ!", (300, -260, 0), 70, 20, BEYAZ)
    S.dizi(v, [303, 304, 305, 303], (240, -60, 0), .8, BEYAZ, 2.4)
    carp(S, v, (260, -60), 80, 12)
    S.firlat(i, v, -1, 330, 160, 18, 10)
    # siyah yastik (kaya) atar; MKR uykusunda tekmeyle geri yollar
    kes(s, 120), S.kalk(s, max(120, v + 20), "otur")
    t = max(120, v + 20) + 48
    don(s, t - 8, 1)
    kes(s, t - 6), s.k(t, rh=(-10, 70, 0), lh=(10, 70, 0), h=94), s.k(t + 10, rh=(-20, 66, 0), lean=-14), s.k(t + 14, "hit", rh=(66, 10, 0), lh=(66, 0, 0)), s.k(t + 14, lean=20)
    kes(m, t + 14), m.k(t + 20, ra=(50, -60, 0)), m.k(t + 24, "hit", ra=(96, -20, 0)), m.k(t + 34, ra=(4, -99, 0))
    w = t + 24
    w += w % 2
    hx = s.v("x", w)

    def kay(dr, q, n):
        if t - 4 <= q < t + 14:
            p = add(s.pose(q)["hr"], (4, -30, 0))
        elif t + 14 <= q < w:
            u = (q - t - 14) / (w - t - 14)
            p = (hx + 60 + (210 - hx) * u, -180 - 60 * math.sin(math.pi * u) + 90 * u, 0)
        elif w <= q < w + 8:
            u = (q - w) / 8
            p = (270 + (hx - 270) * u, -90 - 70 * u, 0)
        else:
            return
        dr.pk(147, add(p, (-34, 30, 0)), .36, (0x90, 0x94, 0xB0))
    S.efk.append(kay)
    carp(S, w, (250, -90), 60, 6), carp(S, w + 8, (hx, -160), 90, 14, bw=2)
    S.firlat(s, w + 8, -1, 70, 120, 16, 10)
    ust(S, w, s, T_UNL, 8)
    # sabah: kocaman saat calar, herkes ziplar; MKR mutlu gerinir
    Z = w + 46
    S.koyu = None
    S.yazi(Z, "RIIING!", (0, -380, 0), 110, 40, BEYAZ)
    S.efk.append(lambda dr, q, n: dr.flat((-40, H / 2), (W + 40, H / 2), H + 80, (0xFF, 0xF0, 0xB0)) if Z <= q < Z + 3 else None)
    for n, f in enumerate((i, s, b, j)):
        kes(f, Z), f.k(Z + 1, "l", pitch=0, h=70), f.k(Z + 1, air=1), f.k(Z + 6, h=190, rh=(-40, 60, 0), lh=(40, 60, 0), ra=(-40, -70, 0), la=(40, -70, 0)), f.k(Z + 14, "l", h=70)
        in_(f, Z + 14, f.v("x", Z), yon(f, Z)), kes(f, Z + 22), rahat(f, Z + 22, 8, h=88, lean=16, chest=16, neck=16)
        ust(S, Z + 2, f, T_UNL, 14)
    kes(m, Z), S.kalk(m, Z + 6, "otur")
    kes(m, Z + 50), m.k(Z + 58, rh=(-14, 76, 0), lh=(16, 76, 0), lean=-10, chest=-10, neck=-10, h=97), m.k(Z + 70, rh=(-10, -70, 0), lh=(10, -70, 0), lean=0, chest=4, neck=0)
    S.yazi(Z + 58, ":D" if 0 else "GOOD MORNING", lambda q: add(m.pose(q)["head"], (-60, -90, 0)), 34, 30, BEYAZ)
    for n, f in enumerate((i, s, b, j)):
        don(f, Z + 62, 1)
        S.aura(f, Z + 70, Z + 104, .34, (0xE0, 0x30, 0x30))
    don(m, Z + 80, 1), ust(S, Z + 82, m, T_UNL, 12)
    S.cek = [(0, dict(x=-40, s=1.08))]
    return S.son(Z + 100)


def hediye():
    """Yayli eldivenli hediye kutusu: tuzak kuran yer."""
    S = Grup({"JK": (-60, 1), "KJ": (440, -1), "B": (640, -1)}, 22, 25)
    j, k, b = S.hep
    KX = 60
    ACI = []                                                    # (t, yon, uzunluk)

    def kutu(dr, t, n):
        for T, d, L in ACI:
            if T <= t < T + 26:
                u = min(1, (t - T) / 2) if t < T + 14 else max(0, 1 - (t - T - 14) / 12)
                P0 = (KX, -70, 0)
                P1 = (KX + d * L * u, -70 - 84 * u, 0)
                m_ = 12
                for q in range(m_):                              # yay
                    a, c = lerp(P0, P1, q / m_), lerp(P0, P1, (q + 1) / m_)
                    o = 14 * (1 if q % 2 else -1)
                    dr.seg(add(a, (0, o, 0)), add(c, (0, -o, 0)), 5, GRI2)
                dr.top(P1, 34, (0xD0, 0x20, 0x20)), dr.seg(add(P1, (-d * 34, -14, 0)), add(P1, (-d * 34, 14, 0)), 18, BEYAZ), dr.top(add(P1, (-d * 4, 24, 0)), 13, (0xA0, 0x10, 0x10))
        acik_ = any(T <= t < T + 26 for T, d, L in ACI)
        dr.seg((KX - 34, -36, 0), (KX + 34, -36, 0), 72, (0x38, 0x9A, 0x58))
        dr.seg((KX, -4, 0), (KX, -70, 0), 14, (0xF0, 0xD0, 0x30))
        yk = -34 if acik_ else 0
        dr.seg((KX - 42, -76 + yk, 0), (KX + 42, -76 + yk, 0), 18, (0x2C, 0x80, 0x48))
        for g in (-1, 1):
            dr.seg((KX, -84 + yk, 0), (KX + g * 24, -104 + yk, 0), 10, (0xF0, 0xD0, 0x30))
    S.efk.append(kutu)
    # JK kurar, kikirdar, saklanir (kayanin arkasina)
    j.k(4, lean=30, chest=20, rh=(50, -40, 0), lh=(56, -30, 0), h=80), j.k(20, lean=0, h=94, rh=(16, 10, 0), lh=(20, 14, 0))
    for q in range(4):
        j.k(24 + q * 5, neck=-10, chest=-4), j.k(26 + q * 5, neck=6, chest=8)
    don(j, 44, -1), kos(j, 45, -350, 4, 66)
    S.efk.append(lambda dr, t, n: dr.pk(145, (-420, 4, 0), .55, (0x70, 0x70, 0x78)))
    don(j, 66, 1), otur_(j, 67, 6, -330, h=34, lean=30)
    # KJ gelir, bakar, dokunmaz, gecer gider
    e = yuru(k, 52, 170, 6, 45)
    k.k(e + 6, neck=16, lean=8), k.k(e + 18, neck=16), k.k(e + 24, neck=0, lean=2)
    ust(S, e + 4, k, T_SORU, 14)
    e2 = zipla(k, e + 26, 16, -120, 250)
    kes(k, e2), rahat(k, e2, 5)
    yuru(k, e2 + 4, -260, 6, 45)
    ust(S, e2 + 2, j, T_SORU, 14)
    # beyaz kosarak gelir, sevinir, acar: YUMRUK
    t = e2 + 10
    q = kos(b, t, 170, 4, 84)
    kes(b, q), b.k(q + 4, rh=(20, 70, 0), lh=(30, 70, 0), h=97, lean=0), b.k(q + 9, h=88), b.k(q + 13, h=97)
    b.k(q + 20, rh=(56, -40, 0), lh=(60, -34, 0), lean=26, h=84)
    v = q + 24
    v += v % 2
    ACI.append((v, 1, 120))
    S.tepki(b, v + 2, (520, 260, 26), 1, 0)
    carp(S, v + 2, (180, -150), 100, 16, bw=2)
    S.dizi(v + 2, [285, 9], (180, -150, 0), 1.0, KIRM, 2.4)
    # JK gulerek cikar, kutuya vurur; hicbir sey olmaz; egilir bakar...
    t = v + 22
    kes(j, t), rahat(j, t, 8)
    for n in range(5):
        j.k(t + 10 + n * 5, chest=-10, neck=-14), j.k(t + 12 + n * 5, chest=10, neck=6)
    don(k, t - 2, 1)
    q = kos(j, t + 36, KX - 92, 4, 70)
    kes(j, q), j.k(q + 6, lean=36, neck=10, h=84)
    ust(S, q + 6, j, T_SORU, 14)
    j.k(q + 16, rh=(40, -44, 0)), j.k(q + 18, rh=(50, -50, 0)), j.k(q + 21, rh=(40, -44, 0)), j.k(q + 23, rh=(50, -50, 0))
    w = q + 34
    w += w % 2
    ACI.append((w, -1, 130))
    kes(j, w + 2)
    S.firlat(j, w + 2, -1, 700, 330, 26, 0, 2)
    carp(S, w + 2, (KX - 120, -150), 110, 18, bw=3)
    S.dizi(w + 2, [285, 9], (KX - 120, -150, 0), 1.2, MOR, 2.4)
    kes(k, w - 6), k.k(w - 2, h=60, lean=20), k.k(w + 14, h=60), k.k(w + 24, h=97, lean=0)
    ust(S, w + 26, k, T_SORU, 1)
    k.k(w + 34, neck=-20)
    S.cek = [(0, dict(x=-20, s=1.05))]
    return S.son(w + 56)


def korku():
    """Karanlikta fener: arkalarinda dev kurukafa."""
    S = Grup({"I": (-120, 1), "B": (-190, 1), "JK": (-260, 1)}, 23, 24, S_)
    i, b, j = S.hep
    S.koyu = lambda t: None
    isik = []
    e = yuru(i, 4, 40, 10, 40, rh=(50, -20, 0), lean=10), yuru(b, 6, -30, 10, 40, lean=16, rh=(44, -20, 0)), yuru(j, 8, -100, 10, 40, lean=16, rh=(44, -20, 0))
    T = 60
    son = 176

    def fener(dr, t, n):
        if t >= son + 34:
            return
        p = i.pose(t)["hr"]
        s = bw.yon(i, t)
        y0 = -24 * math.sin(t * .1)
        # isik konisi: birlesik kalin cizgiler
        for q in range(9):
            u = q / 8 - .5
            dr.seg(p, add(p, (s * 520, u * 260 + y0, 0)), 10, (0xE8, 0xE0, 0xA8), wb=36, parts=5)
    S.arka_.append(fener)
    S.arka_.append(lambda dr, t, n: dr.seg((-2000, 14, 0), (2000, 14, 0), 20, (0x30, 0x30, 0x38)))
    S.efk.append(lambda dr, t, n: (dr.fgovde(b.pose(t), BEYAZ, 0), dr.seg(i.pose(t)["hr"], add(i.pose(t)["hr"], (bw.yon(i, t) * 26, 0, 0)), 14, (0x90, 0x90, 0x98))) and None)
    # sesler
    S.yazi(T, "CREAK...", (260, -330, 0), 44, 24, BEYAZ)
    for f in (i, b, j):
        kes(f, T), f.k(T + 4, h=86, neck=-10), ust(S, T + 4, f, T_UNL, 12)
    don(j, T + 20, -1), don(b, T + 26, -1), don(b, T + 40, 1), don(j, T + 38, 1)
    b.k(T + 48, x=-10), j.k(T + 52, x=-60)
    ayak(b, T + 42, T + 48, -10, 1), ayak(j, T + 46, T + 52, -60, 1)
    # gozler arkada belirir, buyur; JK'nin omzuna dokunan el
    G0 = T + 60
    KFX = -330
    bu = lambda t: smooth(G0, G0 + 46, t)

    def goz(dr, t, n):
        if G0 <= t < son:
            for g in (-1, 1):
                dr.top((KFX + g * 46, -330 + 20 * (1 - bu(t)), 0), 20 * bu(t) * (0 if 26 < (t - G0) < 30 else 1), (0xFF, 0x30, 0x20))
    S.arka_.append(goz)
    j.k(G0 + 30, neck=0), don(j, G0 + 40, -1), j.k(G0 + 44, neck=-24, lean=-6), kes(j, G0 + 46)
    for q in range(6):                                          # titrek dokunus: beyazi durter
        j.k(G0 + 48 + q * 3, rh=(-40 if q % 2 else -56, -20, 0))
    don(b, G0 + 52, -1), b.k(G0 + 54, neck=-24), don(i, G0 + 58, -1), i.k(G0 + 60, neck=-20)
    KF = son
    KF += KF % 2
    # kurukafa ani
    carp(S, KF, (KFX + 60, -300), 200, 24, bw=4)
    S.efk.append(lambda dr, t, n: dr.fig_(186, (W / 2 - 60 + 10 * math.sin(n * 2.1), H / 2 + 10 * math.cos(n * 1.7)), 2.0 + .25 * (t - KF) / 10, BEYAZ) if KF <= t < KF + 14 else None)
    for n, f in enumerate((j, b, i)):
        kes(f, KF), f.k(KF + 3, air=0), f.k(KF + 4, air=1), don(f, KF + 14, 1)
        f.k(KF + 4, h=200, rh=(-50, 60, 0), lh=(50, 60, 0), ra=(-50, -60, 0), la=(50, -60, 0)), f.k(KF + 13, "l", h=80), f.k(KF + 13, air=0)
        kos(f, KF + 16 + n, 760, 3, 84)
        S.iz_toz(KF + 17 + n, f.v("x", KF), 1, .2, (0x70, 0x70, 0x78))
    # isik acilir: kurukafanin arkasinda tabureye cikmis KJ (golge oyunu)
    L = KF + 46
    kj = Kisi(KIRM, None, x=KFX, yaw=0, h=97, lean=2, chest=4, neck=0, tw=0, pitch=0, air=0, rf=(KFX - 14, 0, 0), lf=(KFX + 14, 0, 0), rh=(20, 60, 0), lh=(-20, 60, 0), ra=(-20, -90, 0), la=(20, -90, 0), zem=52, var=0)
    kj.tip, kj.ad, kj.nv = 75, "KJ", 3
    S.ek.append(kj), S.hep.append(kj), S.gizli.append((kj, 0, L))
    S.koyu = lambda t: G_ if t >= L else None
    S.arka_.append(lambda dr, t, n: dr.pk(240, (KFX - 26, 8, 0), .22) if t >= L else None)
    S.efk.append(lambda dr, t, n: dr.pk(184, (kj.v("x", t) - 6, -250, 0) if t < L + 24 else (KFX + 90, max(-46, -250 + 0) + min(200, (t - L - 24) * 26), 0), .42, None) if t >= L else None)
    for q in range(4):
        kj.k(L + 30 + q * 6, chest=-10, neck=-14, rh=(6, -40, 0), lh=(10, -40, 0)), kj.k(L + 33 + q * 6, chest=8, neck=6)
    # son: kurukafa yerde goz kirpar
    S.efk.append(lambda dr, t, n: [dr.top((KFX + 70 + g * 22, -70, 0), 7, (0xFF, 0x30, 0x20)) for g in (0, 1)] and None if L + 62 <= t else None)
    ust(S, L + 66, kj, T_UNL, 16)
    kj.k(L + 64, neck=20)
    S.cek = [(0, dict(x=0, s=1.45)), (G0 - 2, dict(x=-120, s=1.3)), (KF + 14, dict(x=60, s=1.0)), (L, dict(x=-280, s=1.5))]
    return S.son(L + 86)


def kalp():
    """Siyah kalbini verir, beyaz kirar; HEART BREAKER; kalbin parcasi yumruk olur."""
    S = Grup({"S": (-260, 1), "B": (200, -1)}, 24, 24, PEMBE)
    s, b = S.hep
    rahat(b, 0, 1), rahat(s, 0, 1)
    b.k(10, neck=10)
    e = yuru(s, 6, -40, 8, 44, rh=(-24, -56, 0))
    kes(s, e), s.k(e + 6, h=52, lean=4, neck=-16)
    ayak(s, e, e + 5, -40, 1, 26)
    s.k(e + 14, rh=(54, -10, 0), lh=(56, -20, 0))
    V = e + 60
    el = lambda t: add(s.pose(t)["hr"], (14, -34, 0))
    S.efk.append(lambda dr, t, n: KALP(dr, el(t), 26 + 3 * math.sin(t * .5)) if e + 12 <= t < e + 34 else KALP(dr, add(b.pose(t)["hr"], (-6, -26, 0)), 26 + 3 * math.sin(t * .5)) if e + 34 <= t < V else None)
    S.dongu(e + 14, V, [45, 47], lambda t: add(el(t), (60 * math.sin(t * .4), -60 - 20 * math.cos(t * .3), 0)), .16, BEYAZ, 4, on=1)
    ust(S, e + 14, b, T_UNL, 14)
    kes(b, e + 18), b.k(e + 26, x=140, lean=14, rh=(50, -40, 0)), ayak(b, e + 18, e + 25, 140, -1), b.touch(e + 32, e + 34, "rh", lambda t: add(el(t), (6, 26, 0)), 2)
    b.k(e + 42, lean=0, rh=(30, 0, 0), neck=8), b.k(V - 8, rh=(30, 10, 0), neck=8)
    # elinden kayar, duser, kirilir
    b.k(V, rh=(34, -30, 0))
    YER = V + 12
    YER += YER % 2
    S.efk.append(lambda dr, t, n: KALP(dr, (104, -120 + (t - V) ** 2 * .75, 0), 26) if V <= t < YER else KALP(dr, (104, -20, 0), 26, 1) if YER <= t < YER + 90 else None)
    carp(S, YER, (104, -10), 50, 6, bw=2)
    S.efk.append(lambda dr, t, n: dr.fig_(141, (W / 2 - 270, 150), 3.4, (0xC8, 0x10, 0x20)) if YER + 6 <= t < YER + 50 else None)
    ust(S, YER + 4, b, T_UNL, 16), ust(S, YER + 6, s, T_UNL, 12)
    b.k(YER + 10, rh=(26, 14, 0), lh=(30, 10, 0), lean=-6, x=170), ayak(b, YER + 2, YER + 10, 170, -1)
    # siyah yavasca kalkar: aura kirmizi
    t = YER + 26
    kes(s, t), s.k(t + 10, h=90, lean=16, chest=16, neck=18, rh=(-8, -66, 0), lh=(10, -66, 0)), s.k(t + 26, h=94, lean=0, chest=-6, neck=-8, rh=(-30, -44, 0), lh=(30, -46, 0))
    S.aura(s, t + 12, t + 74, .62, (0xD0, 0x10, 0x20))
    S.dongu(t + 20, t + 70, ELEK, (-40, 0, 0), .6, (0xD0, 0x10, 0x20), 3)
    kes(b, t + 16), b.k(t + 30, x=260, h=84, lean=-10, rh=(40, 10, 0), lh=(44, 20, 0)), ayak(b, t + 16, t + 29, 260, -1)
    # beyaz bantla yapistirir: yarim kalp + bant uzatir
    b.k(t + 34, lean=30, h=70, rh=(50, -60, 0), lh=(54, -56, 0)), b.k(t + 48, lean=4, h=92, rh=(52, -10, 0), lh=(40, -40, 0))
    S.efk[-1:] = S.efk[-1:]
    S.efk.append(lambda dr, q, n: (KALP(dr, add(b.pose(q)["hr"], (-4, -28, 0)), 24, .15), dr.seg(add(b.pose(q)["hr"], (-26, -32, 0)), add(b.pose(q)["hr"], (20, -26, 0)), 11, (0xF0, 0xE0, 0xB0))) and None if t + 46 <= q < t + 96 else None)
    ust(S, t + 54, s, T_SORU, 16)
    kes(s, t + 58), rahat(s, t + 62, 8, neck=4)
    q = yuru(s, t + 72, 130, 6, 50)
    # sarilir... ve kafa atar
    kes(s, q), s.k(q + 6, rh=(50, 0, 0), lh=(56, 6, 0), x=168, lean=6), ayak(s, q, q + 5, 168, 1)
    b.k(q + 6, rh=(40, -10, 0), lh=(46, 0, 0), lean=4)
    z = q + 26
    z += z % 2
    S.dizi(q + 8, [45, 47, 49, 50], (214, -240, 0), .4, BEYAZ, 4)
    s.k(z - 6, lean=-14, chest=-14, neck=-20), s.k(z, "hit", neck=26), s.k(z, lean=20, chest=18)
    carp(S, z, (222, -165), 90, 14, bw=3)
    S.firlat(b, z, 1, 170, 120, 16, 30)
    s.k(z + 12, lean=0, chest=2, neck=0, rh=(30, -50, 0), lh=(34, -50, 0))
    S.cek = [(0, dict(x=0, s=1.45)), (t - 4, dict(x=60, s=1.3)), (q - 8, dict(x=170, s=1.6))]
    return S.son(z + 38)
