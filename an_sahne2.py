"""Anlar: sahneler (2. bolum)."""
from an_sahne import *  # noqa: F401,F403
from an_sahne import T_SORU, T_UNL


def sirayla():
    """KJ sakin durur; besi sirayla saldirir, her birine tek hareket. Sayac ilerler."""
    S = Grup({"KJ": (0, 1), "S": (560, -1), "B": (620, -1), "M": (680, -1), "I": (740, -1), "JK": (800, -1)}, 6, 28)
    k = S["KJ"]
    rahat(k, 0, 1)
    say = []
    t = 8
    L = [("S", "aparkat", (60, 420, 26), 1), ("B", "itme", (420, 110, 18), 1), ("M", "dirsek", (330, 180, 20), -1), ("I", "donen", (380, 150, 20), 1), ("JK", None, None, 1)]
    S.yazi(2, "1 V 5", (0, -400, 0), 64, 30)
    for n, (ad, tur, uc, d) in enumerate(L):
        f = S[ad]
        koy(f, 0, d * (620 + n), -d)
        if ad == "JK":
            break
        z = kos(f, t, d * 170, 4, 76)
        q = z + 8
        q += q % 2
        kes(f, z), f.k(z + 5, rh=(-26, -20, 0), lean=-4)
        kes(k, q - 8)
        don(k, q - 6, d)
        f.k(q, "hit", rh=(60, 6, 0)), f.k(q, x=d * 130, lean=18)
        S.vur(k, f, q, tur, uc, w=6, agir=1)
        S.bw[q] = 1 if n % 2 else 2
        say.append(q)
        rahat(k, q + 10, 6)
        t = q + 6 + (8 if n < 2 else 2)
    # JK gelir, bakisirlar; KJ sag yumrugunu kaldirir, JK vazgecip geri kosar
    j = S["JK"]
    t += 20
    don(k, t, 1)
    z = kos(j, t - 6, 190, 4, 76)
    kes(j, z), gard(j, z, 5)
    ust(S, z + 6, j, T_UNL, 16)
    kes(k, z + 6), k.k(z + 14, rh=(30, -10, 0), neck=6)
    k.k(z + 22, rh=(24, 20, 0))
    S.aura(k, z + 10, z + 60, .55, KIRM)
    don(j, z + 26, 1)
    kos(j, z + 27, 700, 4, 84)
    S.iz_toz(z + 28, 190, 1, .16)
    k.k(z + 48, rh=(24, 20, 0)), rahat(k, z + 50, 10)
    S.yazi(z + 44, "5", (0, -330, 0), 90, 30)

    def sayac(dr, q, n):
        c = sum(1 for a in say if q >= a)
        if c and q < z + 40:
            a = q - say[c - 1]
            text(dr, str(c), W / 2 - 30, 250 - (8 if a < 3 else 0), 90 if a > 3 else 120, KIRM if a > 3 else BLACK, w=20, slant=0)
    S.efk.append(sayac)
    S.cek = [(0, dict(x=0, s=1.2))]
    return S.son(z + 74)


def silahci():
    """Beyaz dev topun basina gecer; siyah masayi kalkan yapip yaklasir."""
    S = Grup({"B": (330, -1), "S": (-430, 1)}, 7, 27, YESIL)
    b, s = S.hep
    TX_ = 215
    b.k(0, rh=(-66, -20, 0), lh=(-60, -30, 0)) if 0 else None
    poz(b, 1, 2, x=300, rh=(58, -10, 0), lh=(60, -20, 0), lean=12)
    at = [34, 50, 64, 78, 90, 100, 108, 116, 124]
    sars = lambda t: max((8 * (1 - (t - a) / 6) for a in at if a <= t < a + 6), default=0)
    S.arka_.append(lambda dr, t, n: dr.pk(141, (TX_ + sars(t), -30, 0), 1.0, ayna=1, rot=0) if t < 186 else None)
    N = lambda t: (TX_ - 205 + sars(t), -152, 0)
    # siyah egilir, masayi siper alir
    ust(S, 10, s, T_UNL, 16)
    kes(s, 20)
    s.k(28, x=-400, h=62, lean=30, chest=16, neck=-10, rh=(40, -10, 0), lh=(44, -24, 0))
    mx = lambda t: s.v("x", t) + 78
    for q, dx in ((44, 40), (58, 40), (72, 46), (86, 40), (98, 40), (112, 44)):
        x = s.v("x", q)
        ayak(s, q, q + 7, x + dx, 1, 30)
        s.k(q, x=x), s.k(q + 7, x=x + dx, h=62)
    KIR = 126

    def masa__(dr, t, n):
        if 26 <= t < KIR:
            k = max((1 - (t - a - 3) / 5 for a in at if a + 3 <= t < a + 8), default=0)
            dr.pk(239, (mx(t) - 4 - 8 * k, 4, 0), .3, rot=-90 - 6 * k)
        elif t < 26:
            dr.pk(239, (-360, 8, 0), .3)
    S.efk.append(masa__)
    for a in at:
        a += a % 2
        S.efk.append(lambda dr, t, n, a=a: dr.seg(N(a), (mx(a) + 10, -110, 0), 22 - 5 * (t - a), (0xFF, 0xD0, 0x30)) if a <= t < a + 3 else None)
        S.dizi(a, [248, 45], N(a), .6, (0xFF, 0xD0, 0x30), 2)
        S.dizi(a + 2, [350, 349, 349], lambda t, a=a: (mx(a) + 14, -110, 0), .4, BLACK, 2)
        carp(S, a, (mx(a), -110), 1, 4, stop=0)
    # son atista masa kirilir; siyah atlayip topu ters cevirir
    S.patla(KIR, (mx(KIR), 0, 0), .8, (0x6A, 0x3A, 0x10))
    carp(S, KIR, (mx(KIR), -80), 100, 16, bw=2)
    kes(s, KIR)
    zipla(s, KIR, 20, 150, 300, 1)
    ust(S, KIR + 12, b, T_UNL, 12)
    kes(s, KIR + 30)
    don(s, KIR + 30, 1)
    V = 160
    s.k(V - 4, x=120, h=92, rf=(170, -60, 0), lean=-10), s.k(V, "hit", rf=(205, -120, 0)), s.k(V, lean=-26)
    S.arka_[0] = lambda dr, t, n: dr.pk(141, (TX_ + (sars(t) if t < V else 0), -30, 0), 1.0, ayna=1 if t < V else 0) if t < 260 else None
    carp(S, V, (200, -140), 60, 8)
    kes(s, V + 6), gard(s, V + 6, 6, 118)
    kes(b, V)
    b.k(V + 4, x=360, lean=-10, h=90), ayak(b, V, V + 5, 350, -1)
    don(b, V + 14, -1)
    ust(S, V + 8, b, T_SORU, 14)
    s.k(V + 18, rh=(40, 20, 0)), s.k(V + 24, "hit", rh=(64, -20, 0)), s.k(V + 24, lean=16)
    Z = V + 26
    for q in range(5):
        a = Z + q * 5 + (Z + q * 5) % 2
        S.efk.append(lambda dr, t, n, a=a, q=q: dr.seg((TX_ + 205, -152, 0), (900, -152 - q * 12, 0), 26 - 6 * (t - a), (0xFF, 0xD0, 0x30)) if a <= t < a + 3 else None)
        S.dizi(a, [248], (TX_ + 205, -152, 0), .7, (0xFF, 0xD0, 0x30), 2)
    kes(b, Z - 4), don(b, Z - 3, 1)
    kos(b, Z - 2, 440, 3, 60)
    zipla(b, Z + 4, 20, 470, 330, 2)
    kes(b, Z + 27), S.firlat(b, Z + 27, 1, 260, 180, 18)
    S.cek = [(0, dict(x=-20, s=1.05))]
    return S.son(Z + 80)


def saitama():
    """WHAT IF SAITAMA WINS: besi birden saldirir, o tek yumruk."""
    S = Grup({"S": (-700, 1), "M": (-770, 1), "KJ": (-840, 1), "B": (700, -1), "I": (770, -1), "JK": (840, -1)}, 8, 27)
    P = 128
    x0 = 640
    sx = lambda t: 420 * (1 - smooth(8, 60, t))

    def sai(dr, t, n):
        b = 5 * abs(math.sin(t * .35)) if t < 60 else 0
        no = 218 if t < P - 4 or t > P + 60 else 219
        dr.pk(no, (sx(t), -97 - b, 0), 1.0, ayna=0 if t > 60 else 1)
        if P - 4 <= t < P + 40:
            dr.pk(126, (sx(t) + 20, -150, 0), .001)
    S.efk.append(sai)
    S.efk.append(lambda dr, t, n: dr.fig_(259, (W / 2 - 330, 150), 3.6, (0xC8, 0x10, 0x10)) if 4 <= t < 56 else None)
    X = [-150, -245, -340, 150, 245, 340]
    for f, x in zip(S.hep, X):
        z = kos(f, 66, x * 1.25, 4, 70)
        kes(f, z), gard(f, z, 5)
        S.aura(f, 92, P + 2, .42)
    kes(S["M"], 90), S["M"].k(90, var=1, sa=70)
    for f in S.hep:
        d = 1 if f.v("x", 116) < 0 else -1
        kes(f, 114)
        f.k(118, h=66, lean=20), f.k(119, air=0), f.k(121, air=1, ra=(20, -50, 0), la=(-10, -70, 0))
        yay(f, 119, P, f.v("x", 116) * .55, 150 + 20 * (abs(X[S.hep.index(f)]) > 200), 230)
        f.k(P, "hit", rh=(74, 6, 0)), f.k(P, lean=16)
    carp(S, P, (0, -150), 200, 26, bw=6, stop=2)
    S.dizi(P + .1, [285, 285, 9, 9], (0, -140, 0), 2.6, BLACK, 2.2)
    S.patla(P + 1, (0, 0, 0), 1.9, (0xC8, 0x40, 0x20))
    S.duman(P + 4, -260, 1.2), S.duman(P + 4, 260, 1.2)
    for n, f in enumerate(S.hep):
        d = 1 if f.v("x", P) > 0 else -1
        S.firlat(f, P + 1, d, 900, 420 + 90 * (n % 3), 30, 0, 2)
    # geriye bos sahne; esner; ayakkabi (?) duser
    S.efk.append(lambda dr, t, n: dr.pk(226, (30, -235, 0), 2.0, BLACK) if P + 66 <= t < P + 110 else None)
    S.arka_.append(lambda dr, t, n: cracks(dr, 0, (t - P) / 2, 15, 420, 5, BLACK, 9) if t >= P else None)
    # birer birer geri duserler
    for n, f in enumerate(S.hep[:4]):
        t = P + 60 + n * 9
        x = (-330, -200, 210, 330)[n]
        koy(f, t, x, None, h=900, pitch=-90, air=1)
        f.k(t + 12, "l", h=13), f.k(t + 1, "l", h=900)
        S.yere(f, t + 12, x, 1, 0)
    S.cek = [(0, dict(x=0, s=1.05, zy=640))]
    return S.son(P + 150)


def asansor():
    """Asansor: her katta biri biner, sikisirlar, biri dugmeye basamaz."""
    S = Grup({"KJ": (0, 1), "I": (560, -1), "B": (560, -1), "S": (560, -1), "M": (560, -1), "JK": (560, -1)}, 9, 25)
    k = S["KJ"]
    rahat(k, 0, 1)
    KAP = [(14, 40), (62, 86), (108, 130), (150, 170), (190, 212)]
    acik = lambda t: max([0] + [smooth(a, a + 6, t) * (1 - smooth(b - 6, b, t)) for a, b in KAP + [(268, 400)]])
    yer = {"KJ": 0}
    XS = [[0], [60, -60], [95, 0, -95], [115, 40, -40, -115], [128, 64, 0, -64, -128], [130, 78, 26, -26, -78, -130]]
    ic = [k]
    for n, ad in enumerate(("I", "B", "S", "M", "JK")):
        a, b = KAP[n]
        f = S[ad]
        S.gizli.append((f, 0, a + 3))
        yuru(f, a + 4, 190 - n * 8, 4, 95)
        ic.append(f)
        for g, x in zip(ic, reversed(XS[n + 1])):
            z = b - 8
            if g is not f:
                z = a + 10
            kes(g, z)
            g.k(z + 6, x=x, **[dict(lean=0, rh=(-6, -72, 0), lh=(8, -72, 0)), dict(lean=3 * (-1) ** n, rh=(12, -60, 0), lh=(16, -58, 0)), dict(lean=-3, rh=(20, 40, 0), lh=(26, 44, 0)), dict(lean=2, rh=(14, 66, 0), lh=(4, -70, 0))][min(3, max(0, n - 1 + ic.index(g) % 2))])
            ayak(g, z, z + 6, x, yon(g, z), 20 if n < 3 else 12)
    # sarkmalar: iniste sicrama
    kat = lambda t: 1 + sum(1 for a, _ in KAP if t >= a - 4)

    def oda(dr, t, n):
        x = 205
        dr.seg((-x - 6, 8, 0), (-x - 6, -330, 0), 20, KOYU2), dr.seg((-x, -330, 0), (x, -330, 0), 20, KOYU2), dr.seg((-x, 16, 0), (x, 16, 0), 18, KOYU2)
        a = acik(t)
        dr.seg((x + 6, -330, 0), (x + 6, -310 + 300 * (1 - a), 0), 20, (0x90, 0x90, 0x98) if a < .5 else KOYU2)
        y = -330 - 46
        dr.seg((-40, y, 0), (40, y, 0), 52, BLACK)
        c = dr.cam.scr((-20 if kat(t) < 10 else -30, y - 18, 0))
        text(dr, str(kat(t)) if t < 262 else "?", c[0], c[1], 34 * dr.cam.f / 6000, (0xFF, 0x30, 0x20), w=7, slant=0)
        if a < .1:                                              # hareket cizgileri
            r = random.Random(n)
            for g in (-1, 1):
                for q in range(3):
                    yy = -r.uniform(0, 330)
                    dr.seg((g * 270 + r.uniform(-20, 20), yy, 0), (g * 270, yy - 60, 0), 5, BLACK)
    KOYU2 = (0x50, 0x50, 0x58)
    S.arka_.append(oda)
    # sikisik halde biri kokutur: herkes tek tek KJ'ye doner
    t = 222
    S.dizi(t, SUI[:7], (0, -60, 0), .35, (0x70, 0x90, 0x30), 5)
    j = S["JK"]
    for n, g in enumerate(ic):
        kes(g, t + 8)
        g.k(t + 14 + n * 3, neck=20 if n % 2 else -14)
        ust(S, t + 14 + n * 2, g, T_SORU if n % 2 else T_UNL, 14)
    for n, g in enumerate(ic):                                  # titresen kavga: ici bulut
        S.gizli.append((g, 246, 268))
    S.dizi(244, SKK[2:7] * 2, (0, 0, 0), .8, (0x9A, 0x9A, 0x9E), 2.6)
    S.efk.append(lambda dr, q, n: [dr.pk(random.Random(n * 7 + g).choice((248, 350, 74)), (random.Random(n * 3 + g).uniform(-170, 170), -random.Random(n * 5 + g).uniform(30, 270), 0), .5, (BEYAZ, KIRM, MOR, BLACK)[g], rot=n * 40) for g in range(4)] if 246 <= q < 268 else None)
    P = 270
    carp(S, P, (200, -100), 90, 14)
    for n, g in enumerate(ic):
        koy(g, 266, 150)
        S.firlat(g, P + n * 3, 1, 120 + 42 * n if g is not k else 0, 150 + 20 * n, 16, 10, n % 2) if g is not k else None
    koy(k, 266, 0), rahat(k, 268, 4)
    k.k(P + 30, neck=10, rh=(30, 10, 0)), k.k(P + 40, rh=(-8, -70, 0), neck=0)
    S.cek = [(0, dict(x=60, s=1.35, zy=690)), (P - 2, dict(x=150, s=1.1, zy=690))]
    return S.son(P + 60)


def saklambac():
    """I.G sayar, digerleri saklanir."""
    S = Grup({"I": (-380, -1), "KJ": (150, -1), "S": (-60, 1), "B": (330, 1), "M": (240, 1), "JK": (-240, -1)}, 10, 26, YESIL)
    i, k, s, b, m, j = S.hep
    AGX = -440
    # agac + kayalar + kutu (patates bardagi) + masa
    kaya_ = [(-120, 1.0, 147), (330, .9, 145)]

    def dekor(dr, t, n):
        dr.seg((AGX, 0, 0), (AGX, -330, 0), 46, (0x5A, 0x3A, 0x1C))
        for a, y, w in ((-60, -400, 190), (50, -410, 200), (0, -470, 190)):
            dr.top((AGX + a, y, 0), w / 2, (0x2F, 0x6B, 0x35))
    S.arka_.append(dekor)
    i.k(0, x=AGX + 66, rh=(56, 14, 0), lh=(58, 6, 0), lean=20, neck=20)
    for q in range(5):
        S.yazi(6 + q * 12, str(q + 1), (AGX + 80, -290, 0), 60, 10)
    # kosup saklanirlar
    kos(k, 4, 60, 4, 60), kos(b, 6, 440, 4, 60), kos(j, 5, AGX - 70, 4, 70)
    BX = 430
    kes(j, 30), don(j, 30, 1), j.k(37, h=62, lean=30, chest=20, neck=0, rh=(24, -30, 0), lh=(34, -26, 0))      # agacin hemen arkasinda
    kes(b, 34), otur_(b, 34, 6, BX, h=30, lean=40, chest=30)
    # siyah: hic saklanmaz, elini yuzune kapatir
    kes(s, 10), poz(s, 20, 6, rh=(26, 14, 0), lh=(22, 20, 0), neck=10, lean=6)
    # MKR: kaya kiligi - uzerinde kaya, altinda ayaklar
    MX = 215
    kes(m, 24), m.k(30, x=MX, h=60, lean=30, chest=26, neck=10, rh=(10, -50, 0), lh=(20, -46, 0))
    ayak(m, 24, 30, MX, 1, 18)

    def onde(dr, t, n):
        dr.pk(145, (BX + 112, 4, 0), .62, (0x80, 0x80, 0x88))
        if 30 <= t < 224:
            dr.pk(144, (m.v("x", t) + 62, -m.v("h", t) + 40, 0), .75, (0x6A, 0x64, 0x5C))
    bb = PAKET_KUTU
    S.efk.append(onde)
    # KJ: sandalyede oturup bekler, saklanmaya tenezzul etmez
    sandalye(S, 60, -1)
    kes(k, 30), don(k, 30, -1), otur_(k, 31, 6, 60)
    # I.G doner
    t = 68
    kes(i, t), don(i, t + 2, 1), rahat(i, t + 2, 6, AGX + 80)
    S.yazi(t + 2, "GO!", (AGX + 90, -290, 0), 60, 16)
    # siyahin yanindan gecer, bakar, siyah hala eli yuzunde: gormez gibi yapar
    e = yuru(i, t + 12, -150, 5, 50)
    ust(S, e + 2, i, T_SORU, 14)
    i.k(e + 6, neck=14, lean=10)
    kes(i, e + 14), i.k(e + 18, lh=(66, 10, 0)), carp(S, e + 18 + e % 2, (-74, -150), 40, 4)
    kes(s, e + 18), ust(S, e + 20, s, T_UNL, 14)
    S.tepki(s, e + 18 + e % 2, "yuz", 1, 20)
    s.k(e + 36, rh=(-6, -70, 0), lh=(8, -70, 0), neck=16)
    # KJ'yi isaret eder; KJ kendini isaret edip omuz silker
    t = e + 36
    i.k(t, lh=(66, 30, 0)), k.k(t + 6, rh=(6, -20, 0), lh=(30, -20, 0)), k.k(t + 14, rh=(30, -30, 0), lh=(40, -26, 0), neck=8)
    i.k(t + 14, lh=(10, -70, 0))
    t += 22
    # JK kayanin arkasindan: ayagi gorunur; I.G kayaya vurur, kaya ucar
    e = yuru(i, t, -130, 5, 40)
    # MKR kaya kiliginda parmak ucunda kacar
    z = e + 4
    for q in range(5):
        a = z + q * 6
        x = m.v("x", a)
        ayak(m, a, a + 5, x + 14, 1, 14), m.k(a, x=x), m.k(a + 5, x=x + 14), m.k(a + 2, h=74), m.k(a + 5, h=60)
    ust(S, z + 12, i, T_SORU, 16)
    kos(i, z + 24, m.v("x", z + 30) - 120, 4, 90)
    # yakinda: kaya durur
    V = 224
    kes(i, V - 8)
    i.k(V - 3, rf=(i.v("x", V - 8) + 20, -50, 0), lean=-10), i.k(V, "hit", rf=(i.v("x", V - 8) + 96, -70, 0)), i.k(V, lean=-26)
    carp(S, V, (m.v("x", V) - 10, -70), 80, 12, bw=2)
    S.dizi(V, [147, 147, 145], (m.v("x", V) - 50, -40, 0), .001)
    r = random.Random(4)
    KP = [(r.choice((144, 145, 146, 151)), r.uniform(-5, 16), r.uniform(8, 26), r.uniform(.14, .3)) for _ in range(9)]
    S.efk.append(lambda dr, q, n: [dr.pk(a, (m.v("x", V) + 50 + vx * (q - V), min(0, -70 - vy * (q - V) + 1.1 * (q - V) ** 2), 0), z_, (0x6A, 0x64, 0x5C), rot=(q - V) * 20) for a, vx, vy, z_ in KP] if V <= q < V + 30 else None)
    kes(m, V), S.tepki(m, V, "yuz", 1, 60)
    ust(S, V + 4, m, T_UNL, 14)
    # hepsi kacar, I.G ortada kalir
    t = V + 22
    for n, (f, d) in enumerate(((s, 1), (b, 1), (j, -1), (m, 1))):
        kes(f, t + n * 3), don(f, t + n * 3, d), kos(f, t + n * 3 + 1, d * (700 + n * 30), 4, 84)
    kes(i, t), ust(S, t + 6, i, T_UNL, 14), rahat(i, t + 4, 6)
    don(i, t + 22, -1), i.k(t + 34, neck=12)
    k.k(t + 26, neck=-6), k.k(t + 34, rh=(40, 0, 0))
    S.yazi(t + 34, "YOU WIN?", (60, -270, 0), 44, 26)
    S.cek = [(0, dict(x=0, s=1.0)), (e - 30, dict(x=60, s=1.15)), (t, dict(x=0, s=1.0))]
    return S.son(t + 62)


PAKET_KUTU = None


def elektrik():
    """I.G prize dokunur; kurtarmaya gelen de yapisir."""
    S = Grup({n: (x, 1) for n, x in zip(("I", "M", "KJ", "JK", "S", "B"), (150, -420, -480, -540, -600, -660))}, 11, 26, GOK)
    F = S.hep
    PX = 330
    carpan = []

    def priz(dr, t, n):
        dr.seg((PX + 40, 10, 0), (PX + 40, -900, 0), 60, (0x8A, 0xA4, 0xB4))
        dr.seg((PX, -120, 0), (PX, -160, 0), 40, BEYAZ)
        for y in (-150, -130):
            dr.seg((PX - 8, y, 0), (PX + 4, y, 0), 6, BLACK)
    S.arka_.append(priz)
    f = F[0]
    yuru(f, 4, PX - 104, 6, 44)
    kes(f, 20), f.k(24, neck=10, lean=8), ust(S, 22, f, T_SORU, 14)
    f.k(36, rh=(70, -6, 0), lean=16), f.touch(38, 9999, "rh", lambda t: (PX - 16, -140, 0), 2)
    bag = [(38, f)]
    t = 38
    x = PX - 104
    for n, g in enumerate(F[1:]):
        z = t + 12
        hx = x - 92
        e = kos(g, z, hx - 30, 4, 92)
        e = max(e, z + 8)
        kes(g, e), g.k(e + 4, x=hx, rh=(70, 0, 0), lean=14), ayak(g, e, e + 4, hx, 1, 26)
        o = bag[-1][1]
        ust(S, z, g, T_UNL, 10)
        T = e + 6
        g.touch(T, 9999, "rh", lambda q, o=o: add(o.pose(q)["belly"], (-12, 0, 0)), 2)
        bag.append((T, g))
        carp(S, T + T % 2, (hx + 80, -120), 60, 6, stop=0)
        t, x = T, hx
    SON = t + 34
    # titreme: cizimde kaydirma (poz bozulmaz)
    iskelet = lambda q: int(q / 2) % 3 == 0

    def carpil(dr, q, n):
        for T, g in bag:
            if T <= q < SON:
                R = g.pose(q)
                dr.pk(ELEK[(n + int(T)) % 5], (R["hip"][0], 0, 0), .62, (0xFF, 0xF0, 0x40) if n % 2 else (0x30, 0xE0, 0xFF))
                if n % 4 < 2:                                   # rontgen: ici beyaz kemik
                    for a, b in (("hip", "belly"), ("belly", "chest"), ("chest", "head"), ("chest", "er"), ("er", "hr"), ("chest", "el"), ("el", "hl"), ("hip", "kr"), ("kr", "fr"), ("hip", "kl"), ("kl", "fl")):
                        dr.seg(R[a], R[b], 5, BEYAZ if sum(g.col) < 700 else BLACK)
    S.efk.append(carpil)
    for T, g in bag:
        for q in range(int(T) + 1, SON, 2):
            g.k(q, h=g.v("h", T) + (4 if q % 4 < 2 else -3), lh=(-30 if q % 4 < 2 else 50, 50 if q % 4 < 2 else 20, 0), neck=-16 if q % 4 < 2 else 6)
    # patlama: hepsi simsiyah, saclari dik
    P = SON + SON % 2
    carp(S, P, (0, -130), 200, 22, bw=4)
    S.patla(P, (PX - 40, -20, 0), 1.2, BLACK)
    for g in F:
        g.pins = [(a, min(b, P), *q) for a, b, *q in g.pins]
        kes(g, P)
        gard(g, P + 1, 5, lean=0, neck=0, h=95, rh=(-30, -40, 0), lh=(36, -40, 0))
    renk = {g: g.col for g in F}

    def kul(dr, q, n):
        if q >= P:
            for g in F:
                R = g.pose(q)
                dr.fgovde(R, (0x1E, 0x1C, 0x1C), 1) if q < P + 200 else None
                h = R["head"]
                for a in range(-3, 4):
                    dr.seg(add(h, (a * 5, -12, 0)), add(h, (a * 9, -40 - 5 * (a % 2), 0)), 4, (0x1E, 0x1C, 0x1C))
                for a in (4, 12):
                    dr.top(add(h, (bw.yon(g, q) * a, -3, 0)), 4, BEYAZ)
                if (q - P) % 30 < 12:
                    dr.pk(SUI[int((q - P) % 30 / 3)], (h[0], h[1] - 30, 0), .1, (0x60, 0x60, 0x60))
    S.efk.append(kul)
    # sonra domino gibi devrilirler
    for n, g in enumerate(F):
        T = P + 34 + n * 5
        kes(g, T)
        xx = g.v("x", T)
        g.k(T + 1, air=0), g.k(T + 3, air=1, ra=(0, -96, 0), la=(6, -96, 0), rh=(4, -72, 0), lh=(9, -72, 0), lean=0)
        g.k(T, pitch=0), g.k(T + 5.5, h=74), g.k(T + 10, "l", pitch=-88, h=12, x=xx - 60)
        S.efk.append(("toz", T + 10, xx - 110, 1))
    S.cek = [(0, dict(x=-60, s=1.02))]
    return S.son(P + 86)


def aurayarisi():
    """Guc gosterisi: sirayla daha buyuk aura; beyazinki kucucuk. Sonra fis cekilir."""
    S = Grup({"KJ": (-420, 1), "M": (-250, 1), "I": (-80, 1), "JK": (90, 1), "B": (260, 1), "S": (470, -1)}, 12, 26, GECE)
    k, m, i, j, b, s = S.hep
    rahat(b, 0, 1), rahat(s, 0, 1)
    t = 6
    SON = 250
    kablo = []
    for n, (f, z) in enumerate(((k, .38), (m, .52), (i, .68), (j, .9))):
        kes(f, t), f.k(t + 6, h=84, lean=10, neck=12, rh=(-10, -56, 0), lh=(16, -58, 0))
        f.k(t + 14, h=94, lean=-6, chest=-10, neck=-14, rh=(-34, -44, 0), lh=(36, -46, 0))
        S.aura(f, t + 12, SON, z, (0xE0, 0x18, 0x18) if f is m else (0xA8, 0xA8, 0x10) if f is i else f.col)
        S.dongu(t + 20, SON, ELEK, lambda q, f=f: (f.v("x", q), 0, 0), .3 + z * .5, f.col if f is not m else (0xE0, 0x18, 0x18), 3)
        carp(S, t + 14 - (t + 14) % 2, (f.v("x", t), -60), 1, 6 + 6 * n, stop=0)
        for g in S.hep[n + 1:]:
            pass
        t += 26
        ust(S, t - 6, (m, i, j, b)[n], T_UNL, 12)
    # taslar yukselir
    r = random.Random(6)
    TS = [(r.uniform(-520, 200), r.uniform(0, 400), r.uniform(1.4, 3.6), r.choice((144, 145, 146, 147, 150)), r.uniform(.1, .3)) for _ in range(18)]
    DUS = SON

    def tas(dr, q, n):
        if q > 60:
            for x, o, v, a, z in TS:
                y = (o + v * (min(q, DUS) - 60)) % 560
                y = y * smooth(60, 90, q) if q < 90 else y
                if q >= DUS:
                    y = max(0, y - 1.6 * (q - DUS) ** 2)
                dr.pk(a, (x, -y, 0), z, (0x5A, 0x5C, 0x78), rot=q * v)
    S.arka_.append(tas)
    # beyazin sirasi: ikinir, minik puf
    kes(b, t), b.k(t + 8, h=74, lean=22, chest=20, neck=20, rh=(8, -56, 0), lh=(18, -56, 0)), b.k(t + 26, h=68, neck=26)
    b.k(t + 32, h=95, lean=-8, chest=-10, neck=-20, rh=(-36, 30, 0), lh=(40, 30, 0))
    S.aura(b, t + 32, t + 62, .08, BEYAZ)
    S.dizi(t + 34, SUI[:6], (b.v("x", t), 8, 0), .14, BEYAZ, 3)
    for f in (k, m, i, j):
        f.k(t + 36, neck=-10), f.k(t + 44, neck=14)
    ust(S, t + 42, b, T_SORU, 16)
    # siyah: yerde uzayan kablo; ayagiyla fisi ceker
    yer_ = lambda q: 1
    S.arka_.append(lambda dr, q, n: (dr.seg((470, 2, 0), (90, 2, 0), 5, BLACK), dr.seg((90, 2, 0), (-430, 2, 0), 5, BLACK), dr.seg((516 + (70 if q >= SON else 0), -20, 0), (490 + (70 if q >= SON else 0), -20, 0), 12, BEYAZ), dr.seg((536, 0, 0), (536, -60, 0), 24, (0x80, 0x84, 0xA0))))
    kes(s, SON - 40), s.k(SON - 34, neck=16), don(s, SON - 28, 1), s.k(SON - 20, lean=30, chest=20, h=80, rh=(30, -60, 0))
    s.k(SON - 6, lean=34), s.k(SON, "hit", lean=-10), s.k(SON, rh=(20, -20, 0), h=95)
    # sessizlik: auralar soner, taslar duser
    S.koyu = None
    for n, f in enumerate((k, m, i, j)):
        kes(f, SON), rahat(f, SON + 6, 6), ust(S, SON + 12 + n * 2, f, T_SORU, 16)
        f.k(SON + 26, neck=16)
    carp(S, SON + 18, (-160, 0), 1, 12, stop=0)
    don(s, SON + 12, -1)
    for f in (k, m, i, j, b):
        don(f, SON + 34, 1)
        S.efk.append(("ustunde", SON + 36, f, T_UNL, 12))
    ust(S, SON + 38, s, T_UNL, 12)
    kes(s, SON + 44), don(s, SON + 45, 1), kos(s, SON + 46, 760, 4, 80)
    for n, f in enumerate((b, j, i, m, k)):
        kes(f, SON + 48 + n * 2), kos(f, SON + 49 + n * 2, 900, 4, 84)
    S.cek = [(0, dict(x=0, s=1.0)), (t + 2, dict(x=230, s=1.6)), (t + 40, dict(x=0, s=1.0))]
    return S.son(SON + 78)


def kulekur():
    """Birbirinin omzuna cikip tepedeki kalbe uzanirlar."""
    S = Grup({"I": (0, 1), "KJ": (-260, 1), "JK": (260, -1), "M": (-360, 1), "S": (360, -1), "B": (460, -1)}, 13, 27, PEMBE)
    F = [S[n] for n in ("I", "KJ", "JK", "M", "S", "B")]
    BOY = 150
    HY = BOY * 5 + 270
    rahat(F[0], 0, 1)
    ust(S, 2, F[0], T_SORU, 14), F[0].k(8, neck=-30), F[0].k(30, neck=-10)
    kalp = lambda dr, t, n: KALP(dr, (0, -HY - 6 * math.sin(t * .2), 0), 46) if t < 9999 else None
    S.arka_.append(kalp)
    t = 14
    for n, f in enumerate(F[1:], 1):
        e = kos(f, t, 90 * (-1 if f.v("x", t) < 0 else 1), 4, 74)
        e = hop(f, e, 12 + 3 * n, 0, BOY * n, BOY * n + 190, 1 if n % 2 else 0)
        kes(f, e - 4), rahat(f, e - 4, 5, 0)
        f.k(e + 2, rf=(-10, 0, 0), lf=(12, 0, 0))
        for g in F[:n]:
            kes(g, e - 9), g.k(e - 6, h=82), g.k(e + 2, h=95 - (3 if g is F[0] else 0), rh=(-12, 66, 0), lh=(16, 66, 0), neck=-4, lean=0, chest=0)
        t = e - 6
    # sallanma: ustteki daha cok kayar
    T = t + 8
    for n, f in enumerate(F):
        kes(f, T)
    sal = lambda q: 26 * math.sin((q - T) * .16) * smooth(T, T + 40, q)
    KOP = T + 74
    for q in range(T, KOP + 1, 2):
        for n, f in enumerate(F):
            x = sal(q) * (n / 5) ** 1.6 * (1 + .3 * n / 5)
            f.k(q, "l", x=x, rf=(x - 10, 0, 0), lf=(x + 12, 0, 0), lean=sal(q) * .3 * (1 if bw.yon(f, q) > 0 else -1))
    b = F[5]
    b.k(T + 10, rh=(10, 76, 0), lh=(20, 60, 0), neck=-30)
    for q in range(4):
        b.k(T + 20 + q * 12, h=97, rh=(10, 77, 0)), b.k(T + 26 + q * 12, h=90, rh=(16, 66, 0))
    S.yazi(T + 20, "ALMOST...", (190, -HY + 60, 0), 40, 40)
    # kalbe dokunur: kalp kirilir
    b.touch(KOP - 4, KOP, "rh", lambda q: (0, -HY + 20, 0), 2)
    S.arka_[S.arka_.index(kalp)] = lambda dr, q, n: KALP(dr, (0, -HY - 6 * math.sin(q * .2), 0), 46) if q < KOP else KALP(dr, (0, -HY + max(0, q - KOP - 16) ** 2 * 1.2, 0), 46, min(1, (q - KOP) / 6)) if q < KOP + 50 else None
    ust(S, KOP + 6, b, T_UNL, 12)
    # yikilis: en alttaki hapsirir
    Y = KOP + 22
    i = F[0]
    kes(i, KOP + 6), i.k(KOP + 14, lean=-14, chest=-14, neck=-20), i.k(Y, "hit", neck=30), i.k(Y, lean=34, chest=24, h=76)
    S.dizi(Y, [303, 304, 305], (60, -120, 0), .5, BEYAZ, 2)
    for n, f in enumerate(F[1:], 1):
        d = 1 if n % 2 else -1
        kes(f, Y + 2)
        f.k(Y + 3, air=0), f.k(Y + 6, air=1, ra=(-20, -80, 0), la=(30, -70, 0), rh=(-40, 50, 0), lh=(50, 40, 0))
        N = 22 + 3 * n
        yay(f, Y + 3, Y + 3 + N, d * (70 + 56 * n), 13, 100 + 8 * n)
        f.k(Y + 3, "l", zem=BOY * n), f.k(Y + 3 + N, "l", zem=0)
        f.k(Y + 10, pitch=0), f.k(Y + 3 + N, pitch=-90)
        S.yere(f, Y + 3 + N, d * (70 + 56 * n), d, 10)
        carp(S, (Y + 3 + N) // 2 * 2, (d * 100, 0), 1, 10, stop=0)
    i.k(Y + 12, h=95, lean=0, chest=2, neck=0, rh=(-8, -72, 0), lh=(10, -72, 0)), i.k(Y + 30, neck=-30), ust(S, Y + 40, i, T_SORU, 24)
    zoom = lambda q: .62 + .0 * q
    S.cek = [(0, dict(x=0, s=1.1)), (44, dict(x=0, s=.66)), (T, dict(x=0, y=-HY + 60, s=1.2)), (Y - 4, dict(x=0, s=.66)), (Y + 34, dict(x=0, s=1.1))]
    return S.son(Y + 74)


def KALP(dr, p, r, kirik=0.0, col=(0xE0, 0x18, 0x2C)):
    """Kalin cizgilerden kalp; kirik 0..1 ikiye ayrilir."""
    for g in (-1, 1):
        dx, dy, a = g * 16 * kirik, 6 * kirik, g * .25 * kirik
        q = lambda x, y: (p[0] + dx + x * math.cos(a) - y * math.sin(a), p[1] + dy + x * math.sin(a) + y * math.cos(a), 0)
        dr.seg(q(g * r * .5, -r * .35), q(0, r * .55), r * 1.02, col, wb=r * .18, parts=6)
        dr.seg(q(g * r * .3, -r * .2), q(0, r * .45), r * .7, col, wb=r * .2, parts=4)
