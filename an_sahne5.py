"""Anlar: sahneler (5. bolum)."""
from an_sahne4 import *  # noqa: F401,F403
from an_sahne4 import T_SORU, T_UNL, KALP, TUR, SARI, KAHVE

for q_ in range(2, 6):                                          # JK klonlari
    KIM[f"J{q_}"], AD[f"J{q_}"] = KIM["JK"], "JK"
AYGRI = (0x9A, 0x9A, 0xA2)


def asil(f, t0, t1, X, T=8, w=28, **kw):
    """Iple cekisme: govde X(t) ile kayarken ayaklar sirayla basar (yuz yonu degismez)."""
    kes(f, t0)
    s, t, n = yon(f, t0), t0, 0
    while t < t1 - 1:
        e = min(t1, t + T)
        ft = ("rf", "lf")[n % 2]
        f.hold(t, "rf", "lf"), f.step(ft, t, e - .5, X(e) + (-w if ft == "rf" else w) * s, lift=6)
        n, t = n + 1, e
    for q in range(int(t0), int(t1) + 1, 2):
        f.k(q, "l", x=X(q))
    for q in range(int(t0), int(t1), 7):
        f.k(q + 3, h=82, lean=-24, chest=-4, neck=8, **kw), f.k(q + 6, h=76, lean=-32, neck=14)


def uzay():
    """Ayda dovus: yerden kesilen yorungeye girer, arkadan geri gelir."""
    S = Grup({"B": (-240, 1), "JK": (10, -1), "KJ": (330, -1)}, 33, 22, S_)
    b, j, k = S.hep
    r = random.Random(4)
    YIL = [(r.uniform(-560, 560), -r.uniform(60, 620), r.uniform(1.5, 4)) for _ in range(46)]
    KR = [(-420, 60, 70), (-120, 90, 100), (210, 50, 60), (450, 86, 90)]
    PAT = [9999]

    def ay_(dr, t, n):
        for x, y, z in YIL:
            dr.top((x, y, 0), z, BEYAZ)
        dr.pk(253, (130, -540, 0), .24)
        if PAT[0] <= t < PAT[0] + 14:
            dr.pk(PATLA[int((t - PAT[0]) / 1.2) % 15], (315, -500, 0), .14, TUR), dr.pk(285, (315, -510, 0), .2 * (1 - (t - PAT[0]) / 14), BEYAZ)
        dr.seg((-700, 90, 0), (700, 90, 0), 180, AYGRI)
        for x, y, w in KR:
            dr.seg((x - w / 2, y, 0), (x + w / 2, y, 0), 16, (0x74, 0x74, 0x7C))
    S.arka_.append(ay_)
    otur_(k, 0, 1, 330, h=46)
    S.efk.append(lambda dr, t, n: dr.pk(147, (310, 6, 0), .42, (0x60, 0x60, 0x68)) if 0 else None)
    # beyaz ay ziplayisi
    e = zipla(b, 4, 30, -190, 420)
    S.iz_toz(6, -240, -1, .14, BEYAZ)
    kes(b, e), gard(b, e, 4), kes(j, e - 6), gard(j, e - 6, 5)

    def suzul(f, t, d, T2, x2, carpan=None):
        """Vurulan yavasca donerek d yonunde cikar, T2'de obur yandan hizla gelip x2'ye varir."""
        kes(f, t)
        x, s = f.v("x", t), yon(f, t)
        f.k(t + .5, air=1), f.k(t + 5, rh=(-40, 40, 0), lh=(44, 50, 0), ra=(-20, -80, 0), la=(40, -70, 0), lean=-10, neck=-16)
        C = t + 34
        f.k(t, "l", x=x, h=f.v("h", t), pitch=0), f.k(C, "l", x=d * 760, h=330, pitch=-300)
        f.k(C + .5, "l", x=-d * 1200, h=200, pitch=0)
        S.gizli.append((f, C, T2 - 16))
        f.k(T2 - 18, "l", x=-d * 900, h=150, pitch=80 * d * s), f.k(T2, "l", x=x2, h=110, pitch=80 * d * s)
        f.k(T2 - 14, rh=(6, 76, 0), lh=(-6, 76, 0), ra=(0, -97, 0), la=(-4, -96, 0), lean=0, neck=-20)
    V = e + 10
    V += V % 2
    S.vur(j, b, V, "aparkat", "yok", w=7)
    T2 = V + 74
    suzul(b, V, -1, T2, 96)
    rahat(j, V + 12, 8)
    don(j, V + 18, 1), j.k(V + 26, rh=(20, -20, 0), lh=(26, -20, 0)), don(j, V + 34, -1)
    ust(S, V + 44, k, T_SORU, 14), ust(S, T2 - 10, k, T_UNL, 10)
    # beyaz arkadan carpar
    T2 += T2 % 2
    carp(S, T2, (50, -130), 90, 10, -1, bw=2), S.dizi(T2, [9, 285], (50, -130, 0), .8, BEYAZ, 2.4)
    kes(b, T2), b.k(T2 + .5, "l", pitch=80 * -yon(b, T2) * 1.0), b.k(T2 + 10, "l", pitch=0), yay(b, T2, T2 + 18, 170, 70, 190), in_(b, T2 + 18, 170, yon(b, T2))
    T3 = T2 + 74
    don(j, T2, 1) if 0 else None
    suzul(j, T2, -1, T3, 498)
    don(b, T2 + 34, -1), rahat(b, T2 + 35, 6), ust(S, T2 + 40, b, T_SORU, 12)
    don(b, T2 + 54, 1), b.k(T2 + 56, neck=-10), ust(S, T2 + 57, b, T_UNL, 10)
    # beyaz egilir, KJ JK'yi havada yakalar
    kes(k, T3 - 22), rahat(k, T3 - 22, 8)
    don(k, T3 - 12, 1)
    kes(k, T3 - 6), k.k(T3 - 2, rh=(60, 0, 0)), k.k(T3, rh=(56, -6, 0))
    kes(j, T3 - 4)
    j.k(T3, "l", x=k.v("x", T3) + 168, h=140), j.k(T3 + 12, "l", x=k.v("x", T3) + 160)
    k.touch(T3, T3 + 30, "rh", lambda t: j.pose(t)["head"], 2)
    carp(S, T3 + T3 % 2, (400, -140), 60, 6)
    ust(S, T3 + 4, j, T_UNL, 12)
    # yukari, Dunya'ya firlatir
    A = T3 + 32
    j.k(T3 + 24, "l", x=k.v("x", T3) + 156, h=136)
    JX = k.v("x", T3) + 156
    k.pins = [(a, min(c, A), *z) for a, c, *z in k.pins]
    kes(k, A), k.k(A + 3, "hit", rh=(10, 77, 0)), k.k(A + 3, lean=-6, h=98)
    for q in range(0, 27):                                      # kuculerek uzaklasir
        u = q / 26
        j.k(A + q, "l", x=JX + (315 - JX) * u, h=136 + 40 * u, zem=(515 - 160) * (1 - (1 - u) ** 2), olc=max(.04, (1 - u) ** 1.6), pitch=80 * -1 * yon(j, A) + 700 * u)
    S.gizli.append((j, A + 26, 9999))
    PAT[0] = A + 27
    carp(S, A + 28 - A % 2, (260, -515), 1, 6, stop=0)
    rahat(k, A + 14, 8), k.k(A + 26, neck=-26), b.k(A + 6, neck=-26), b.k(A + 30, neck=-26)
    ust(S, A + 34, b, T_UNL, 14)
    don(k, A + 44, -1), k.k(A + 52, rh=(30, -20, 0), lh=(36, -20, 0)), k.k(A + 62, rh=(-8, -70, 0), lh=(10, -70, 0)), b.k(A + 50, neck=0)
    S.cek = [(0, dict(x=0, s=1.0, zy=640, cizgisiz=1))]
    return S.son(A + 74)


def halat():
    """Halat cekme: uce uc; KJ tek elle tutar."""
    S = Grup({"S": (-400, 1), "B": (-290, 1), "M": (-180, 1), "I": (180, -1), "JK": (290, -1), "KJ": (410, -1)}, 34, 26, KUM)
    s, b, m, i, j, k = S.hep
    x0 = {f: f.v("x", 0) for f in S.hep}
    YER = [(0, 0), (24, 0), (54, -46), (66, -40), (98, 52), (112, 44), (150, 30), (176, 30)]
    of = lambda t: curve_(YER, t)
    P = 190
    y = -112
    yaz = lambda t: 3 * math.sin(t * 1.1)
    for f in S.hep:
        rahat(f, 0, 1)
        d = yon(f, 0)
        kes(f, 8 if f is not k else 100)
        T0 = 10
        f.k(T0, h=84, lean=-8) if f is not k else None
        if f is not k:
            asil(f, T0, P, lambda t, f=f: x0[f] + of(t))
            f.touch(T0, P, "rh", lambda t, f=f, d=d: (f.v("x", t) + d * 52, y + yaz(t), 0), 4), f.touch(T0, P, "lh", lambda t, f=f, d=d: (f.v("x", t) + d * 30, y + yaz(t), 0), 4)
        else:                                                   # KJ yerinden oynamaz, bakmaz bile
            k.touch(T0, 98, "rh", lambda t: (k.v("x", t) - 44, y, 0), 4)
            k.k(40, neck=10), k.k(60, neck=-8), k.k(80, lh=(20, 20, 0)), k.k(98, lh=(20, 24, 0))
    # KJ'nin onundekiler kayarken ip kisalir/uzar: ip duz cizgi
    KOP = P + 8

    def ip_(dr, t, n):
        c = (0xA8, 0x80, 0x48)
        if t < KOP:
            L, R = s.pose(t)["hr"], k.pose(t)["hr"]
            for u in range(12):
                a, z = lerp((L[0] - 60, y, 0), (R[0] + 50, y, 0), u / 12), lerp((L[0] - 60, y, 0), (R[0] + 50, y, 0), (u + 1) / 12)
                dr.seg(add(a, (0, yaz(t + u), 0)), add(z, (0, yaz(t + u + 1), 0)), 8, c)
            o = of(t)
            dr.seg((o, y, 0), (o, y + 44, 0), 10, (0xD0, 0x20, 0x20))
        dr.seg((0, 4, 0), (0, -8, 0), 40, BEYAZ)
    S.efk.append(ip_)
    ust(S, 60, i, T_UNL, 12), ust(S, 92, m, T_UNL, 12)
    # sol takim gucunu acar
    for f, c in ((s, (0x20, 0x20, 0x20)), (b, BEYAZ), (m, (0xE0, 0x18, 0x18))):
        S.aura(f, 118, P, .42, c)
    for f in (i, j):
        ust(S, 122, f, T_UNL, 14)
    kes(k, 100), k.k(104, rh=k.vec("rh", 98)), k.touch(100, P - 6, "rh", lambda t: (k.v("x", t) - 44, y, 0), 2)
    k.k(140, neck=0), k.k(146, neck=12), k.k(160, neck=-4), ust(S, 142, k, T_SORU, 14)
    # KJ tek cekis
    kes(k, P - 6), k.k(P - 3, rh=(66, -14, 0), lean=10), k.k(P + 2, "hit", rh=(-40, 20, 0)), k.k(P + 2, lean=-14), k.k(P + 14, rh=(-8, -70, 0), lean=0, neck=0)
    Q = P + 2
    Q += Q % 2
    carp(S, Q, (0, y), 120, 18, bw=3)
    S.dizi(Q, [289, 291], (-100, y, 0), 1.6, BLACK, 2.4)
    for n, f in enumerate((m, b, s)):
        f.pins = [(a, min(c, P), *z) for a, c, *z in f.pins]
        S.firlat(f, Q, 1, (700, 830, 950)[n], 330 + 60 * n, 24 + 3 * n, 0, 1 + n % 2)
    for n, f in enumerate((i, j)):
        f.pins = [(a, min(c, P), *z) for a, c, *z in f.pins]
        kes(f, Q), f.k(Q + 4, h=50, lean=34, rh=(20, 44, 0), lh=(26, 44, 0)), f.k(Q + 26, h=50), f.k(Q + 36, h=96, lean=0, rh=(-8, -70, 0), lh=(10, -70, 0), neck=0, chest=4)
        don(f, Q + 40 + n * 3, 1)
    # iki yaninda sevinirler; KJ bakmadan gider
    for n, f in enumerate((i, j)):
        kes(f, Q + 46), don(f, Q + 46.5, -1), f.k(Q + 52, rh=(10, 76, 0), lh=(-8, 74, 0)), f.k(Q + 58, h=88), f.k(Q + 62, h=97), f.k(Q + 68, h=88), f.k(Q + 72, h=97)
    k.k(Q + 44, rh=(20, 14, 0), neck=12), k.k(Q + 60, rh=(-8, -70, 0), neck=0)
    S.cek = [(0, dict(x=0, s=1.0))]
    return S.son(Q + 104)


def takim():
    """Siyah + beyaz, KJ + JK'ye karsi."""
    S = Grup({"S": (-330, 1), "B": (-440, 1), "KJ": (330, -1), "JK": (440, -1)}, 35, 30)
    s, b, k, j = S.hep
    S.yazi(2, "2 V 2", (0, -380, 0), 70, 24)
    kos(s, 18, -120, 4, 72), kos(k, 18, 120, 4, 72), kos(b, 24, -330, 4, 60), kos(j, 24, 330, 4, 60)
    t = 34
    for tur, a, d, tp in (("kros", s, k, "blok"), ("dirsek", k, s, "blok"), ("alcak", s, k, ""), ("karin2", k, s, "karin"), ("tersel", s, k, "yuz")):
        t += 12
        t += t % 2
        S.vur(a, d, t, tur, tp, w=6, it=10)
    # KJ geri, JK girer: siyahi ucurur; beyaz ustunden atlayip JK'ye diz
    t += 10
    S.vur(k, s, t + t % 2, "itme", "karin", w=6, it=90)
    t += 14
    S.isinlan(j, t - 6, s.v("x", t) + 100, c=MOR)
    t += t % 2
    S.vur(j, s, t + 4, "yuksek", "blok", w=6, it=170)
    x = j.v("x", t + 4)
    e = zipla(b, t - 8, 14, x - 96, 330, 1)
    kes(b, e - 6)
    t = e + 2
    t += t % 2
    S.vur(b, j, t, "diz", "karin", w=6, it=20)
    S.vur(s, j, t + 12, "kroki", "yuz", w=7, it=90) if 0 else None
    S.vur(b, j, t + 12, "aparkat", (190, 260, 20), w=6, agir=1)
    S.bw[t + 12] = 2
    # KJ gelir: ikisini birden doverek karsilar (soldan sagdan)
    t += 24
    kos(k, t - 14, b.v("x", t) + 130, 4, 80)
    for tur, a, d, tp in (("jab", b, k, "blok"), ("kros", b, k, "blok"), ("kafa", k, b, "yuz")):
        t += 11
        t += t % 2
        S.vur(a, d, t, tur, tp, w=6, it=10)
    # siyah beyazin omzundan ziplar, KJ'ye tepeden iner
    kes(s, t - 6), gard(s, t - 6, 4)
    x = k.v("x", t + 6)
    e = zipla(s, t, 20, x + 120, 380, 1)
    don(k, e - 6, 1)
    don(s, e - 8, -1)
    t = e + 2
    t += t % 2
    S.vur(s, k, t, "cift", "karin", w=6, it=0)
    S.vur(b, k, t + 10, "yuksek", "yuz", w=7, it=0)
    # KJ ikisinin yumrugunu ayni anda tutar
    t += 24
    kes(k, t - 6), don(k, t - 5, 1), kes(s, t - 6), kes(b, t - 6)
    kx = k.v("x", t)
    for f, d in ((s, 1), (b, -1)):
        don(f, t - 5.5, -d), f.k(t - 3, rh=(-24, -20, 0)), f.k(t, "hit", rh=(74, -4, 0)), f.k(t, x=kx + d * 128, lean=16), ayak(f, t - 5, t - 1, kx + d * 128, -d)
    k.k(t, h=94, lean=0, chest=0), k.touch(t, t + 26, "rh", lambda q: s.pose(q)["hr"], 1.5), k.touch(t, t + 26, "lh", lambda q: b.pose(q)["hr"], 1.5)
    carp(S, t, (kx, -140), 90, 12)
    ust(S, t + 4, s, T_UNL, 12), ust(S, t + 4, b, T_UNL, 12)
    S.aura(k, t + 4, t + 40, .55, KIRM)
    U = t + 26
    U += U % 2
    k.pins = [(a, min(c, U), *z) for a, c, *z in k.pins]
    kes(k, U), k.k(U + 1, rh=(70, 20, 0), lh=(-70, 20, 0)), k.k(U + 1, h=98, lean=0), k.k(U + 12, rh=(70, 20, 0)), rahat(k, U + 16, 8)
    S.bw[U] = 4
    carp(S, U, (kx, -120), 160, 22, bw=4), S.dizi(U, [285, 285, 9], (kx, -120, 0), 1.6, KIRM, 2.4)
    S.firlat(s, U + 1, 1, 260, 260, 20, 60), S.firlat(b, U + 1, -1, 260, 260, 20, 60)
    # sessizce arkasindan: siyah ve beyaz yerde "yumruk tokusturur" -> KJ basini tutar, JK de kalkar
    e = S.kalk(j, U + 6, "kip")
    kos(j, e, kx + 90, 4, 70) if abs(j.v("x", e) - kx - 90) > 60 else None
    z = max(e + 14, U + 40)
    kes(j, z), don(j, z + 1, -1), don(k, z, 1), rahat(j, z + 1, 5)
    for f in (j, k):
        f.k(z + 12, rh=(40, 30, 0))
    m_ = (j.v("x", z + 12) + k.v("x", z + 12)) / 2
    k.touch(z + 13, z + 15, "rh", lambda q: (m_ - 4, -170, 0), 3), j.touch(z + 13, z + 15, "rh", lambda q: (m_ + 4, -170, 0), 3)
    carp(S, z + 14 - z % 2, (m_, -170), 40, 3)
    for f in (j, k):
        f.k(z + 26, rh=(-8, -70, 0))
    S.cek = [(0, dict(max=1.15)), (34, dict(kim=[s, b, k, j], max=1.3, min=.9)), (U - 28, dict(x=kx, s=1.1))]
    return S.son(z + 34)


def tirpan():
    """MKR tirpanla dalga savurur; JK aralarindan gecer."""
    S = Grup({"M": (-400, 1), "JK": (400, -1)}, 36, 30, GECE)
    m, j = S.hep
    KR = (0xE0, 0x18, 0x18)
    m.k(0, var=1, sa=70, sx=20, sy=-36, iki=1)
    S.isim(3, m, 22), S.isim(3, j, 22)
    # uc dalga: atla, alttan kay, isinlan
    def dalga(t, y, r0, son):
        """Ay seklinde kizil dalga saga uzar."""
        def fn(dr, q, n):
            if t <= q < son:
                x = -300 + 46 * (q - t)
                c = (x, y, 0)
                P = [(x + 40 * math.cos(a) - 40, y + r0 * math.sin(a), 0) for a in [math.radians(g) for g in range(-70, 71, 14)]]
                for g, (p, u) in enumerate(zip(P, P[1:])):
                    w = 22 * math.sin(math.pi * (g + .8) / 10.6) + 3
                    dr.seg(p, u, w, KR)
                dr.seg(add(c, (-90, 0, 0)), add(c, (-30, 0, 0)), 5, BEYAZ)
        S.efk.append(fn)
    t = 26
    for n, (y, r0) in enumerate(((-60, 60), (-170, 80), (-110, 120))):
        kes(m, t - 9), m.k(t - 3, sa=(-120, 150, 176)[n], sx=(-20, -14, -24)[n], sy=(-40, 20, 0)[n], lean=-10, h=86)
        m.k(t, "hit", sa=(40, -20, -10)[n]), m.k(t, lean=18, sx=44, sy=-14), m.k(t + 8, sa=70, sx=20, sy=-36, lean=4, h=90)
        S.efk.append(lambda dr, q, k_, t=t, n=n: dr.savur(m.pose(t)["chest"], 150, (-110, 140, 170)[n], (40, -20, -10)[n], (q - t) / 2 + .5, 22, KR) if t <= q < t + 6 else None)
        carp(S, t + t % 2, (-280, y), 1, 5, stop=0)
        dalga(t + 1, y, r0, t + 40)
        c = t + 1 + (j.v("x", t) + 260) / 46
        if n == 0:
            zipla(j, int(c) - 12, 14, 300, 250, 1)
        elif n == 1:
            kes(j, int(c) - 6), j.k(int(c) - 1, h=44, lean=50, chest=26, rh=(24, -40, 0), lh=(30, -30, 0)), j.k(int(c) + 4, h=46), gard(j, int(c) + 5, 5)
        else:
            S.isinlan(j, int(c) - 4, -80, 260, c=MOR)
            j.k(int(c) - 1, air=1, ra=(-30, -70, 0), la=(30, -60, 0), rh=(-30, 30, 0)), kes(j, int(c))
            D = int(c) + 8
            D += D % 2
            yay(j, int(c), D, m.v("x", D) + 110, 92, 290), j.k(D, "hit", rh=(70, -20, 0)), j.k(D, lean=20, air=1), j.k(D + .1, air=0, rf=(m.v("x", D) + 138, 0, 0), lf=(m.v("x", D) + 82, 0, 0))
        t += 30
    kes(m, D - 4), m.k(D - 1, sa=100, sx=30, sy=10, lean=-6, h=84)
    S.tepki(m, D, "blok", -1, 40), carp(S, D, (m.v("x", D) + 40, -160), 80, 12, bw=1)
    m.k(D + 1, sa=100, sx=30, sy=6)
    gard(j, D + 6, 5)
    # yakin dovus
    t = D + 8
    t = S.vur(j, m, t + 10 + t % 2, "karin", "blok", w=7, it=14)
    t = S.sav(m, j, t + 16, "yan", 9, "egil", bos=1)
    t = S.vur(j, m, t + 14 + t % 2, "aparkat", "yuz", w=7, it=30)
    t = S.vur(j, m, t + 12, "donen", "yuz", w=7, it=40)
    t = S.sav(m, j, t + 24 + t % 2, "alt", 9, it=60)
    t = S.sav(m, j, t + 18, "ust", 9, "yok")
    # JK iki parmakla tutar
    S.hits.pop()
    sj = 1 if j.v('x', t) > m.v('x', t) else -1
    jx = m.v('x', t) + sj * 222
    kes(j, t - 6), j.k(t - 1, x=jx), ayak(j, t - 6, t - 1, jx, -sj), kes(j, t)
    S.stops[t] = 3
    ucu = lambda q: add(m.pose(q)["hr"], (yon(m, t) * 96, 0, 0))
    j.k(t + 1, h=92, lean=0, neck=-4)
    kes(m, t + 1), m.k(t + 1, sa=8), m.k(t + 34, sa=8)
    j.touch(t, t + 34, "rh", lambda q: (j.v("x", t) + yon(j, t) * 60, -150, 0), 1.5)
    carp(S, t, (j.v("x", t) + yon(j, t) * 60, -150), 60, 8, bw=1)
    ust(S, t + 8, m, T_UNL, 14)
    for q in range(4):
        m.k(t + 12 + q * 5, lean=(24, 12)[q % 2], h=(80, 88)[q % 2])
    S.aura(j, t + 8, t + 46, .5, MOR)
    # MKR birakir, kafa atar; ikisi de sersemler
    z = t + 34
    j.pins = [(a, min(c, z), *y_) for a, c, *y_ in j.pins]
    kes(m, z)
    S.vur(m, j, z + 8 + z % 2, "kafa", "yuz", w=7, it=0)
    Z = z + 8 + z % 2
    S.bw[Z] = 3
    S.tepki(m, Z + 1, "yuz", -yon(m, Z), 30)
    for f in (m, j):
        for q in range(3):
            f.k(Z + 18 + q * 8, lean=(8, -8)[q % 2], neck=(16, -16)[q % 2])
    S.efk.append(lambda dr, q, n: [dr.pk(248, add(f.pose(q)["head"], (30 * math.cos(q * .4 + g * 2.1), -34 + 9 * math.sin(q * .4 + g * 2.1), 0)), .22, SARI) for f in (m, j) for g in range(3)] if Z + 14 <= q < Z + 60 else None)
    m.k(Z + 14, "l", var=1)
    for n, f in enumerate((m, j)):
        sirt(S, f, Z + 42 + 2 * n, -yon(f, Z + 40), 10, 60)
    S.cek = [(0, dict(x=0, s=1.05)), (D - 2, dict(max=1.45)), (t - 10, dict(max=1.5))]
    return S.son(Z + 74)


def klon():
    """JK klonlari KJ'yi cevreler; asil JK arkada patates yiyordur."""
    S = Grup({"KJ": (0, 1), "J2": (-700, 1), "J3": (700, -1), "J4": (-800, 1), "J5": (800, -1), "JK": (420, -1)}, 37, 29, KUM)
    k, a, b, c, d, j = S.hep
    rahat(k, 0, 1)
    SON = 230

    def puf(f, t):
        S.gizli.append((f, t, 9999))
        f._ilk = getattr(f, "_ilk", t)
        S.dizi(t, SUI, lambda q, x=f.v("x", t): (x, 4, 0), .42, (0xB0, 0x98, 0xE8), 2.2), S.dizi(t, [248, 45], add(f.pose(t)["chest"], (0, 0, 0)), .5, BEYAZ, 2)
    # asil JK dash ile gelir, klonlar cikar, kendisi gorunmeden masaya
    S.gizli.append((j, 0, 6)), S.efk.append(("dash", 5, 380, -100, MOR))
    don(k, 10, 1), ust(S, 8, k, T_SORU, 10)
    j.k(14, rh=(20, 30, 0), lh=(26, 20, 0)), S.aura(j, 12, 34, .5, MOR)
    S.gizli.append((j, 34, SON - 6)), S.dizi(34, SUI, (420, 4, 0), .5, (0xB0, 0x98, 0xE8), 2.2)
    X = {a: -230, b: 230, c: -380, d: 380}
    for n, (f, x) in enumerate(X.items()):
        S.gizli.append((f, 0, 36 + 2 * n))
        koy(f, 0, x), S.dizi(35 + 2 * n, SUI, (x, 4, 0), .42, (0xB0, 0x98, 0xE8), 2.2), gard(f, 0, 1), gard(f, 48 + n * 3, 6)
    k.k(40, neck=-10), don(k, 46, -1), don(k, 56, 1), ust(S, 44, k, T_UNL, 12)
    # birer birer
    t = 70
    for f, tur, tur2 in ((b, "jab", "kroki"), (a, "yuksek", "aparkat"), (d, "karin", "kafa"), (c, "kros", "donen")):
        s = 1 if f.v("x", t) > 0 else -1
        e = kos(f, t - 8, k.v("x", t) + s * 140, 4, 80)
        t = max(t, e) + 8
        t += t % 2
        S.vur(f, k, t, tur, "blok", w=6, it=8)
        t += 12
        S.vur(k, f, t, tur2, "yok", w=6, agir=1)
        puf(f, t + 1)
        t += 6
    # ikinci dalga: dordu birden havadan
    q0 = t + 6
    for n, f in enumerate((a, b, c, d)):
        S.gizli[:] = [g for g in S.gizli if not (g[0] is f and g[2] == 9999)]
    V = q0 + 34
    V += V % 2
    kx = k.v("x", q0)
    kes(k, q0), rahat(k, q0, 6)
    # her klonun ilk yok olusu ile ikinci cikisi arasi gizli
    for n, (f, dx) in enumerate(((a, -330), (b, 330), (c, -470), (d, 470))):
        S.gizli.append((f, f._ilk, q0 + 4 + n * 2))
        S.dizi(q0 + 3 + n * 2, SUI, (kx + dx, 4, 0), .42, (0xB0, 0x98, 0xE8), 2.2)
        koy(f, q0 + 1, kx + dx, -1 if dx > 0 else 1)
        rahat(f, q0 + 2.5, 2), gard(f, q0 + 8, 5)
        sg = -1 if dx > 0 else 1
        kes(f, V - 18), f.k(V - 14, h=64, lean=24), f.k(V - 14, air=0), f.k(V - 13, air=1, ra=(-20, -80, 0), la=(30, -60, 0), rh=(-30, 30, 0))
        yay(f, V - 14, V, kx - sg * (112 if n < 2 else 170), (100, 100, 220, 220)[n], (190, 190, 330, 330)[n]), f.k(V, "hit", rh=(70, -20, 0)), f.k(V, lean=20)
        puf(f, V + 2)
    ust(S, V - 16, k, T_UNL, 10)
    kes(k, V - 10), k.k(V - 4, h=70, lean=16, rh=(-30, -30, 0), lh=(34, -30, 0)), k.k(V, "hit", rh=(74, 14, 0), lh=(-72, 14, 0)), k.k(V, h=98, lean=0, chest=0), k.k(V + 12, h=98)
    S.aura(k, V - 12, V + 14, .55, KIRM)
    carp(S, V, (kx, -130), 170, 22, bw=5), S.dizi(V, [285, 285, 9], (kx, -130, 0), 2.0, KIRM, 2.4)
    rahat(k, V + 16, 8)
    # duman dagilir: masa, patates, asil JK oturuyor
    SON = V + 26
    S.gizli = [(f, u, (SON - 2) if f is j and u == 34 else v) for f, u, v in S.gizli]
    MX = kx + 330
    koy(j, SON - 4, MX + 110, -1), otur_(j, SON - 2.4, 2, MX + 110)
    for x, s in ((MX + 110, -1), (MX - 110, 1)):
        sandalye(S, x, s, SON - 2)
    masa_(S, MX, SON - 2)
    yer_ = [SON + 14, SON + 40, SON + 62]

    def bardak(dr, q, n):
        if q < SON - 2:
            return
        for g in range(9 - sum(1 for u in yer_ if q >= u) * 2):
            dr.pk(241, (MX - 14 + g * 3.6, -104 - (g * 7 % 5) * 2, 0), .3, rot=(g - 4) * 5)
        dr.seg((MX, -78, 0), (MX, -98, 0), 30, (0xAC, 0x12, 0x12), wb=38, parts=4)
    S.efk.append(bardak)
    S.dizi(SON - 4, SUI, (MX, 4, 0), 1.0, (0xB0, 0x98, 0xE8), 2.2)
    for u in yer_:
        j.k(u, rh=(60, -20, 0), lean=16), j.k(u + 8, rh=(18, 14, 0), lean=4), j.k(u + 12, neck=8), j.k(u + 16, neck=-2, rh=(20, -40, 0))
    don(k, SON + 6, 1), ust(S, SON + 8, k, T_UNL, 14)
    e = yuru(k, SON + 22, MX - 110, 6, 60)
    otur_(k, e, 7), k.k(e + 14, lean=16, rh=(60, -20, 0)), k.k(e + 22, rh=(18, 14, 0), lean=4), k.k(e + 26, neck=8), k.k(e + 30, neck=-2)
    S.cek = [(0, dict(x=0, s=1.02)), (SON - 6, dict(x=(kx + MX) / 2, s=1.25))]
    return S.son(e + 44)


def voleybol():
    """Uce uc voleybol; KJ smac vurunca top yere gomulur."""
    S = Grup({"S": (-140, 1), "B": (-290, 1), "M": (-440, 1), "KJ": (150, -1), "I": (300, -1), "JK": (440, -1)}, 38, 28, GOK)
    F = S.hep
    s, b, m, k, i, j = F
    for f in F:
        rahat(f, 0, 1)
    def ag(dr, t, n):
        dr.seg((0, 6, 0), (0, -270, 0), 12, BEYAZ)
        for y in range(-260, -130, 22):
            dr.seg((-7, y, 0), (7, y, 0), 5, (0x50, 0x60, 0x70))
        dr.seg((-560, 6, 0), (560, 6, 0), 6, (0xE8, 0xD8, 0xA8))
    S.arka_.append(ag)
    # (kim, yukseklik, tur)  manset, parmak, smac
    L = [(m, "servis"), (i, "manset"), (j, "pas"), (k, "smac"), (b, "manset"), (m, "pas"), (s, "smac"), (j, "manset"), (i, "pas"), (j, "smac"), (m, "manset"), (s, "pas"), (b, "smac"), (i, "manset"), (j, "pas"), (k, "smac2")]
    Y = {"servis": -230, "manset": -96, "pas": -232, "smac": -330, "smac2": -400}
    t = 16
    N = []
    for n, (f, tur) in enumerate(L):
        d = yon(f, 0)
        kes(f, t - 11)
        if tur == "servis":
            f.k(t - 6, rh=(-20, 50, 0), lh=(30, 20, 0), lean=-10), f.k(t, "hit", rh=(20, 74, 0)), f.k(t, lean=10)
            p = add(f.pose(t)["hr"], (0, -16, 0))
        elif tur == "manset":
            f.k(t - 3, h=66, lean=20, rh=(50, -44, 0), lh=(54, -40, 0)), f.k(t, "hit", rh=(66, -20, 0), lh=(68, -16, 0)), f.k(t, h=78)
            p = add(f.pose(t)["hr"], (0, -18, 0))
        elif tur == "pas":
            f.k(t - 3, h=78, rh=(16, 40, 0), lh=(24, 36, 0), neck=-24), f.k(t, "hit", rh=(20, 72, 0), lh=(28, 70, 0)), f.k(t, h=98, neck=-24)
            p = add(f.pose(t)["hr"], (0, -18, 0))
        else:
            up = 190 if tur == "smac" else 250
            f.k(t - 9, h=66, lean=20, rh=(-30, -40, 0), lh=(-20, -50, 0)), f.k(t - 9, air=0), f.k(t - 8, air=1, ra=(-30, -70, 0), la=(-10, -80, 0))
            f.k(t - 1, "m", h=up), f.k(t - 4, rh=(-40, 40, 0), lh=(40, 40, 0), lean=-16, chest=-10), f.k(t, "hit", rh=(50, 58, 0)), f.k(t, lean=16, chest=10, h=up)
            f.k(t + 9, h=70), in_(f, t + 9, f.v("x", t - 9), d)
            p = add(f.pose(t)["hr"], (d * 8, -10, 0))
        if "smac" not in tur:
            f.k(t + 8, h=95, lean=0, chest=4, neck=0, rh=(16, -40, 0), lh=(24, -40, 0))
        N.append((t, p))
        carp(S, t + t % 2 if "smac" not in tur else t, p, 34 if "smac" not in tur else 70, 1 if "smac" not in tur else 7, d, stop=0)
        nx = L[n + 1][1] if n + 1 < len(L) else ""
        t += {"smac": 10, "servis": 20}.get(tur, 24 if "smac" in nx else 18) - (n > 6) * 2
        t = int(t) + int(t) % 2
    V = N[-1][0]                                                # KJ smaci
    S.bw[V] = 4
    S.hits[-1] = (V, N[-1][1], 110, 16, -1)
    S.aura(k, V - 20, V + 6, .5, KIRM)
    T = V + 6
    YR = (-290, 0, 0)

    def topu(dr, q, n):
        if q >= T:
            if q < T + 60:
                dr.top((YR[0] + 10, 2, 0), 20, SARI)
            return
        for (a, p), (c, u) in zip(N, N[1:]):
            if a <= q < c:
                h = 0 if c - a <= 11 else max(60, 330 + min(p[1], u[1]) + 100) * (1 if c - a > 14 else .5)
                v = (q - a) / (c - a)
                P = add(lerp(p, u, v), (0, -h * 4 * v * (1 - v), 0))
                break
        else:
            if q < N[0][0]:
                P = add(m.pose(q)["hl"], (6, -18, 0)) if q < 10 else lerp(add(m.pose(10)["hl"], (6, -18, 0)), N[0][1], (q - 10) / max(1, N[0][0] - 10))
            else:
                P = lerp(N[-1][1], YR, (q - V) / (T - V))
                for g in range(4):
                    dr.pk(ALEV[(n + g) % 8], lerp(P, N[-1][1], .12 * g), .4 - .06 * g, (TUR, SARI)[g % 2], rot=30)
        dr.top(P, 20, BEYAZ), dr.seg(add(P, (-14, 0, 0)), add(P, (14, 0, 0)), 5, (0xE0, 0xA0, 0x20)), dr.seg(add(P, (0, -14, 0)), add(P, (0, 14, 0)), 5, (0x30, 0x60, 0xC0))
    S.efk.append(topu)
    T += T % 2
    S.patla(T, (YR[0], 0, 0), 1.6, BLACK), carp(S, T, (YR[0], -10), 160, 26, bw=2)
    S.arka_.append(lambda dr, q, n: cracks(dr, YR[0], (q - T) / 2, 14, 330, 6, BLACK, 9) if q >= T else None)
    for n, (f, d, u) in enumerate(((s, -1, 330), (b, -1, 420), (m, -1, 260))):
        S.firlat(f, T + 1 + n, d, (60, 100, 40)[n], u, 24 + 2 * n, 0, 1 + n % 2)
    S.yazi(T + 8, "16 - 0", (0, -430, 0), 70, 60)
    for n, f in enumerate((i, j)):
        kes(f, T + 6), ust(S, T + 8, f, T_UNL, 12), f.k(T + 26, rh=(10, 76, 0), lh=(-8, 74, 0), h=97, neck=0, lean=0), f.k(T + 32, h=88), f.k(T + 36, h=97), f.k(T + 42, h=88), f.k(T + 46, h=97)
    kes(k, V + 20), rahat(k, V + 20, 8), k.k(T + 40, rh=(20, 20, 0), neck=8)
    # beyaz bayrak
    S.efk.append(lambda dr, q, n: (dr.seg(b.pose(q)["hr"], add(b.pose(q)["hr"], (0, -90, 0)), 6, KAHVE), dr.seg(add(b.pose(q)["hr"], (4, -78, 0)), add(b.pose(q)["hr"], (50, -78 + 6 * math.sin(q * .5), 0)), 32, BEYAZ)) and None if q >= T + 52 else None)
    b.k(T + 48, rh=(10, 60, 0)), b.k(T + 54, rh=(24, 66, 0)), b.k(T + 60, rh=(-14, 68, 0)), b.k(T + 66, rh=(24, 66, 0)), b.k(T + 72, rh=(-14, 68, 0))
    S.cek = [(0, dict(x=0, s=.98))]
    return S.son(T + 78)


def olta():
    """Beyaz balik tutar: telefon, siyah, sonra dev kurukafa."""
    S = Grup({"B": (-170, 1), "S": (60, -1), "KJ": (-760, 1)}, 39, 25, GOK)
    b, s, k = S.hep
    rahat(b, 0, 1)
    SUY = 26
    ip = [(0, (150, SUY, 0))]
    KF = [9999, 9999]
    LZ = lambda t: 4 * math.sin(t * .22)
    CEK = [(44, 58), (104, 118)]                                # cekis anlari

    def arka(dr, t, n):
        dr.seg((-120, 110, 0), (760, 110, 0), 170, (0x2E, 0x6E, 0xB0)) if 0 else None
    def su(dr, t, n):
        dr.flat(dr.cam.scr((-1200, 126, 0)), dr.cam.scr((900, 126, 0)), 200 * dr.cam.f / 6000, (0x34, 0x74, 0xB8))
        for g in range(8):
            x = -90 + g * 90 + 10 * math.sin(t * .1 + g)
            dr.seg((x, SUY + LZ(t + g * 9), 0), (x + 50, SUY + LZ(t + g * 9 + 4), 0), 6, (0xB8, 0xDC, 0xF4))
        for x in (-560, -380, -200, -110):
            dr.seg((x, 8, 0), (x, 200, 0), 22, (0x4A, 0x30, 0x18))
        dr.seg((-900, 14, 0), (-96, 14, 0), 22, KAHVE)
    S.efk.append(su)
    uc = lambda t: add(b.pose(t)["hr"], (120, -96 - 8 * math.sin(t * .1), 0))

    def rod(dr, t, n):
        if t >= KF[1]:
            return
        h = b.pose(t)["hr"]
        dr.seg(h, uc(t), 7, (0x50, 0x34, 0x1C))
        p = IP(t)
        dr.seg(uc(t), p, 3, BLACK), dr.top(add(p, (0, 0, 0)), 7, (0xE0, 0x30, 0x30))

    def IP(t):
        """Ipin ucu."""
        if A1 <= t < A1 + 14:
            u = (t - A1) / 14
            return (150 - 260 * u, SUY - 330 * math.sin(math.pi * u * .8) - 60 * u, 0)
        if A2 <= t < A2 + 16:
            return add(s.pose(t)["hr"], (0, 0, 0))
        if A3 <= t < A3 + 30:
            return (150 + 6 * math.sin(t * 3), SUY + 10, 0)
        return (150, SUY + LZ(t) + (12 if any(a - 10 <= t < a and int(t / 2) % 2 for a in (A1, A2, A3)) else 0), 0)
    A1, A2, A3 = 46, 128, 226
    for q in (10, 24):
        b.k(q, neck=8), b.k(q + 7, neck=-4)
    b.k(0, rh=(44, -20, 0)), b.k(A1 - 12, rh=(44, -20, 0)), b.k(A1 - 10, rh=(50, -26, 0))
    ust(S, A1 - 10, b, T_UNL, 9)

    def cek(t):
        kes(b, t), b.k(t + 3, rh=(54, -34, 0), lean=14, h=84), b.k(t + 8, rh=(10, 60, 0), lean=-16, h=93), b.k(t + 18, rh=(20, 40, 0), lean=0, h=95)
    cek(A1)
    # telefon
    def tel(dr, t, n):
        if A1 + 2 <= t < A1 + 14:
            dr.pk(262, add(IP(t), (0, 20, 0)), .5, rot=n * 30)
        elif A1 + 14 <= t < A1 + 38:
            dr.pk(262, add(b.pose(t)["hl"], (6, -6, 0)), .5, rot=-10)
        elif A1 + 38 <= t < A1 + 52:
            u = (t - A1 - 38) / 14
            dr.pk(262, (-150 + 380 * u, -150 - 160 * math.sin(math.pi * u) + 180 * u, 0), .5, rot=n * 40)
    S.efk.append(tel)
    b.k(A1 + 14, lh=(40, 0, 0)), b.k(A1 + 20, lh=(30, -4, 0), neck=16), ust(S, A1 + 20, b, T_SORU, 12), b.k(A1 + 34, lh=(-30, 0, 0)), b.k(A1 + 38, "hit", lh=(64, 10, 0)), b.k(A1 + 46, lh=(14, -66, 0), rh=(44, -20, 0), neck=0)
    sic = lambda t, x, z=1.0: S.dizi(t, FHS, (x, SUY, 0), .22 * z, (0xD8, 0xEC, 0xFA), 2.2)
    sic(A1, 150), sic(A1 + 52, 230, .8)
    # siyah cikar
    S.gizli.append((s, 0, A2))
    ust(S, A2 - 12, b, T_UNL, 9), cek(A2), b.k(A2 + 5, lean=22)
    koy(s, 0, 120)
    s.k(A2 - 2, "l", air=1, h=20, pitch=0, x=150, rh=(6, 76, 0), lh=(-30, 40, 0), ra=(-10, -90, 0), la=(16, -86, 0))
    s.k(A2, "l", h=20, x=150)
    yay(s, A2, A2 + 18, -330, 70, 360), s.k(A2 + 1, pitch=0), s.k(A2 + 17.9, "l", pitch=360), s.k(A2 + 18, "l", pitch=0), in_(s, A2 + 18, -330, -1)
    sic(A2, 150, 1.6), carp(S, A2 + A2 % 2, (150, 0), 70, 6)
    don(b, A2 + 22, -1), don(s, A2 + 28, 1), ust(S, A2 + 26, b, T_SORU, 14), rahat(s, A2 + 29, 6)
    S.efk.append(lambda dr, t, n: [dr.top(add(s.pose(t)["chest"], ((-1) ** g * 14 * g, 20 + (t * 9 + g * 31) % 90, 0)), 4, (0x40, 0x90, 0xE0)) for g in range(4)] if A2 + 18 <= t < A2 + 90 else None)
    s.k(A2 + 44, rh=(50, 20, 0), lean=10), s.k(A2 + 52, rh=(54, 30, 0)), s.k(A2 + 58, rh=(50, 14, 0)), s.k(A2 + 66, rh=(-8, -70, 0), lean=0)
    don(b, A2 + 62, 1), b.k(A2 + 68, rh=(44, -20, 0))
    # buyuk asilma
    ust(S, A3 - 12, b, T_UNL, 10)
    kes(b, A3), b.k(A3 + 4, h=78, lean=-26, rh=(56, -30, 0), lh=(50, -40, 0)), ayak(b, A3, A3 + 4, -170, 1, 36)
    for q in range(5):
        b.k(A3 + 8 + q * 5, h=(72, 80)[q % 2], lean=(-32, -22)[q % 2])
    KF[0] = A3 + 26
    kf = lambda t: (300 - 40, -190 * smooth(KF[0], KF[0] + 16, t) + 330 * (1 - smooth(KF[0], KF[0] + 16, t)), 0)
    PN = KF[0] + 62
    PN += PN % 2
    KF[1] = KF[0] + 6
    gzl = lambda dr, t, n: (dr.pk(184, add(kf(t), (6 * math.sin(t * 2) if t < KF[0] + 16 else 0, 0, 0)), 1.5, ayna=1) if KF[0] <= t < PN else dr.pk(184, (260 + 40 * (t - PN), -190 - 26 * (t - PN), 0), 1.5 / (1 + .06 * (t - PN)), ayna=1, rot=22 * (t - PN))) and None if KF[0] <= t < PN + 40 else None
    S.arka_.append(gzl)
    sic(KF[0] + 2, 150, 3), sic(KF[0] + 5, 330, 3), carp(S, KF[0] + 8 - KF[0] % 2, (200, 0), 1, 16, stop=0)
    kes(b, KF[0] + 4), b.k(KF[0] + 9, x=-230, h=80, lean=-20, rh=(30, 60, 0), lh=(40, 50, 0), neck=-20), ayak(b, KF[0] + 4, KF[0] + 9, -230, 1), ust(S, KF[0] + 10, b, T_UNL, 16), ust(S, KF[0] + 12, s, T_UNL, 16)
    for q in range(6):
        b.k(KF[0] + 16 + q * 4, h=(78, 84)[q % 2]), s.k(KF[0] + 16 + q * 4, h=(84, 90)[q % 2])
    # KJ gelir, bir yumruk
    e = kos(k, PN - 40, -420, 4, 84)
    e = zipla(k, e - 0, 14, 110, 470) if 0 else e
    kes(k, e), k.k(e + 3, h=62, lean=24), k.k(e + 3, air=0), k.k(e + 4, air=1, ra=(-30, -74, 0), la=(26, -56, 0), rh=(-34, 10, 0))
    yay(k, e + 3, PN, 110, 230, 420)
    k.k(PN, "hit", rh=(74, 10, 0)), k.k(PN, lean=20)
    carp(S, PN, (200, -300), 180, 24, bw=4), S.dizi(PN, [285, 285, 9], (200, -300, 0), 2.0, KIRM, 2.4)
    k.k(PN + 2, h=230), yay(k, PN + 2, PN + 22, -100 - 20, 70, 300)
    k.k(PN + 12, "l", yaw=0), in_(k, PN + 22, -120, 1), rahat(k, PN + 32, 8)
    don(k, PN + 44, -1), kes(b, PN + 6), rahat(b, PN + 6, 8), kes(s, PN + 6), rahat(s, PN + 6, 8)
    b.k(PN + 20, neck=-20), s.k(PN + 20, neck=-20), b.k(PN + 34, neck=0), s.k(PN + 34, neck=0)
    # KJ elini uzatir: minik balik
    k.k(PN + 52, rh=(50, -10, 0))
    S.efk.append(lambda dr, t, n: (dr.seg(add(k.pose(t)["hr"], (-8, -8, 0)), add(k.pose(t)["hr"], (12, -8, 0)), 14, (0xF0, 0x90, 0x30), wb=8), dr.seg(add(k.pose(t)["hr"], (14, -8, 0)), add(k.pose(t)["hr"], (22, -14 + 4 * (n % 2), 0)), 8, (0xF0, 0x90, 0x30)), dr.top(add(k.pose(t)["hr"], (-10, -10, 0)), 2.5, BLACK)) and None if t >= PN + 46 else None)
    ust(S, PN + 56, b, T_SORU, 18), ust(S, PN + 58, s, T_SORU, 18)
    S.efk.append(rod)
    S.cek = [(0, dict(x=-10, s=1.15, zy=600, cizgisiz=1)), (KF[0] - 2, dict(x=0, s=.95, zy=600, cizgisiz=1))]
    return S.son(PN + 78)


def antrenman():
    """KJ antrenor: besi ayni anda yapar, beyaz hep bir vurus geride."""
    S = Grup({"KJ": (-500, 1), "S": (-260, -1), "M": (-70, -1), "B": (120, -1), "I": (310, -1), "JK": (500, -1)}, 40, 26, YESIL)
    k, s, m, b, i, j = S.hep
    for f in S.hep:
        rahat(f, 0, 1)
    OG = [s, m, b, i, j]
    S.yazi(4, "1! 2! 1! 2!", (-330, -300, 0), 40, 30)

    def acil(f, t, n=7):
        """Ziplayip kol bacak acma."""
        x = f.v("x", 0)
        f.k(t, h=86, rh=(-4, -72, 0), lh=(6, -72, 0)), f.k(t + n * .5, h=108, rh=(30, 40, 0), lh=(-30, 40, 0)), f.k(t + n, h=88, rh=(8, 76, 0), lh=(-8, 76, 0))
        f.k(t + n * 1.5, h=108, rh=(30, 40, 0), lh=(-30, 40, 0)), f.k(t + n * 2, h=88, rh=(-4, -72, 0), lh=(6, -72, 0))
        for a, w in ((t, 46), (t + n, 20)):
            f.k(a + .5, rf=(x - w / 2 if a > t else x - 10, 0, 0))
            f.step("rf", a + 1, a + n - .5, x - (46 if a == t else 14), lift=12), f.step("lf", a + 1, a + n - .5, x + (46 if a == t else 14), lift=12)

    def comel(f, t, n=8):
        f.k(t, h=95), f.k(t + n * .5, h=50, lean=30, chest=10, rh=(60, 0, 0), lh=(62, 4, 0)), f.k(t + n, h=96, lean=0, chest=2, rh=(-4, -72, 0), lh=(6, -72, 0))
    for f in S.hep:
        g = 7 if f is b else 0
        kes(f, 10 + g)
        for q in range(4):
            acil(f, 12 + g + q * 14)
        if f is not b:
            for q in range(4):
                comel(f, 74 + q * 9)
        else:
            for q in range(3):
                comel(f, 80 + q * 9)
    ust(S, 86, k, T_SORU, 12)
    # beyaz komsusuna carpar, KJ'ye bakis
    t = 112
    don(b, t, 1), don(b, t + 8, -1), ust(S, t + 2, b, T_UNL, 12)
    e = yuru(k, t, -290, 5, 60) if 0 else t
    k.k(t + 8, rh=(60, 0, 0)), k.k(t + 14, rh=(50, -40, 0)), k.k(t + 20, rh=(50, -40, 0)), k.k(t + 26, rh=(-6, -70, 0))
    S.yazi(t + 6, "DOWN!", (-400, -290, 0), 46, 20)
    # sinav: hepsi yuzustu
    P = t + 16
    say0 = P + 12
    for n, f in enumerate(OG):
        kes(f, P)
        x = f.v("x", P)
        d = yon(f, P)
        f.k(P + 1, air=0), f.k(P + 6, h=50, lean=40, rh=(50, -56, 0), lh=(54, -56, 0)), f.k(P + 7, air=1, ra=(-20, -46, 0), la=(-10, -48, 0))
        f.k(P + 6, pitch=0), f.k(P + 12, pitch=72, h=36, lean=0, chest=0, neck=-20, ra=(-2, -98, 0), la=(-8, -97, 0), rh=(66, 6, 0), lh=(68, 2, 0))
    TEM = 9
    SON = say0 + 11 * TEM
    for n, f in enumerate(OG):
        g = 4 if f is b else 0
        dayan = 11 if f is j else 9 if f is m else 8 if f is i else 7 if f is s else 5
        for q in range(dayan):
            a = say0 + g + q * TEM
            f.k(a + TEM * .5, pitch=82, h=20, rh=(26, 4, 0), lh=(28, 0, 0)), f.k(a + TEM, pitch=72, h=36, rh=(66, 6, 0), lh=(68, 2, 0))
        z = say0 + g + dayan * TEM
        f.k(z + 4, pitch=90, h=13, rh=(8, 75, 0), lh=(-4, 72, 0), neck=6)     # yere yigilir
        S.efk.append(("toz", z + 4, f.v("x", P) - 60, 1)), ust(S, z - 6, f, T_UNL, 8)
        carp(S, (int(z) + 4) // 2 * 2, (f.v("x", P), 0), 1, 5, stop=0)
    S.efk.append(lambda dr, q, n: text(dr, str(int(min(99, 88 + (q - say0) / TEM))), 80, 170, 80, BLACK, w=17, slant=0) if say0 <= q < SON + 60 else None)
    # KJ basinda: tek elle amuda kalkip sinav ceker
    kes(k, SON + 6), don(k, SON + 6.5, 1)
    A = SON + 10
    x = -430
    k.k(A, h=60, lean=60, rh=(40, -66, 0), lh=(46, -62, 0)), k.k(A, air=0), k.k(A + 1, air=1, ra=(-20, -56, 0), la=(-10, -60, 0)), k.k(A, pitch=0)
    k.k(A + 12, "l", pitch=180), k.k(A + 12, h=168, lean=0, chest=0, neck=0, x=x + 60, ra=(0, -98, 0), la=(4, -97, 0), rh=(4, 76, 0), lh=(-20, -40, 0))
    k.k(A + 6, h=120)
    for q in range(4):
        k.k(A + 18 + q * 10, h=130, rh=(24, 40, 0)), k.k(A + 23 + q * 10, h=168, rh=(4, 76, 0))
    j.k(A + 24, neck=-30), ust(S, A + 24, j, T_UNL, 14), j.k(A + 44, neck=6)
    S.yazi(A + 44, "100", (-370, -330, 0), 70, 30, KIRM)
    S.cek = [(0, dict(x=-10, s=.86))]
    return S.son(A + 66)


def yumruk():
    """Gokten dev yumruk iner; altisi birden durdurur."""
    X = {"M": -375, "S": -225, "KJ": -75, "JK": 75, "B": 225, "I": 375}
    S = Grup({n: (x, 1 if x < 0 else -1) for n, x in X.items()}, 41, 27)
    F = S.hep
    for f in F:
        rahat(f, 0, 1)
    DUR, IT, KIR = 74, 150, 232
    # yumrugun alt yuzu (y): gokten hizla, sonra ellerin ustunde durur
    alt = lambda t: -900 + 694 * smooth(30, DUR, t) if t < DUR else -206 + 28 * smooth(DUR + 8, IT, t) - 36 * smooth(IT, KIR - 12, t) + 1.6 * math.sin(t * 2.2) - (66 * math.sin(math.pi * (t - KIR + 12) / 12) if t > KIR - 12 else 0)
    TEN, TEN2 = (0xE8, 0x88, 0x78), (0xC8, 0x60, 0x54)

    def dev(dr, t, n):
        if 6 <= t < KIR:                                        # golge buyur
            g = 440 * smooth(6, DUR, t)
            dr.seg((-g, 3, 0), (g, 3, 0), 12, (0x86, 0x86, 0x8A))
        if 28 <= t < KIR:
            y = alt(t)
            dr.seg((0, y - 330, 0), (0, y - 1300, 0), 420, (0xD0, 0x20, 0x20)), dr.seg((-230, y - 340, 0), (230, y - 340, 0), 90, (0xA0, 0x10, 0x10))
            dr.seg((-320, y - 60, 0), (320, y - 60, 0), 104, TEN2)
            for g in range(4):                                  # dort parmak
                x = -280 + g * 186
                dr.seg((x, y - 100, 0), (x, y - 240, 0), 184, TEN2), dr.seg((x, y - 98, 0), (x, y - 236, 0), 166, TEN)
            dr.seg((-330, y - 280, 0), (330, y - 280, 0), 80, TEN)
            if t < DUR:
                for g in range(8):
                    a = -400 + g * 115
                    dr.seg((a, y - 10 - 40 * (g % 3), 0), (a, y - 330, 0), 5, BLACK) if g in (0, 7) else None
    S.arka_.append(dev)
    for n, f in enumerate(F):
        f.k(8 + n, neck=0), f.k(18 + n * 2, neck=-34), ust(S, 26 + n * 2, f, T_UNL, 18)
        kes(f, 56), f.k(62, h=78, lean=0, rh=(14, 60, 0), lh=(-8, 58, 0), neck=-24)
        ayak(f, 56, 61, f.v("x", 56), yon(f, 56), 34)
        f.touch(DUR, KIR - 12, "rh", lambda t, f=f: (f.v("x", t) + 16, alt(t) + 4, 0), 3), f.touch(DUR, KIR - 12, "lh", lambda t, f=f: (f.v("x", t) - 16, alt(t) + 4, 0), 3)
        f.k(DUR, h=92), f.k(DUR + 8, h=76)
        for q in range(DUR + 14, IT, 6):
            f.k(q, h=(72, 64)[(q // 6 + n) % 2] - 8 * smooth(DUR, IT, q), neck=-20)
        f.k(IT + 10, h=80, neck=-30), f.k(KIR - 14, h=99)
    carp(S, DUR, (0, -240), 170, 22, bw=4)
    S.arka_.append(lambda dr, q, n: cracks(dr, 0, (q - DUR) / 6, 15, 500, 8, BLACK, 9) if q >= DUR else None)
    S.duman(DUR + 1, -420, .8), S.duman(DUR + 1, 420, .8)
    renk = {"M": (0xE0, 0x18, 0x18), "S": (0x18, 0x18, 0x18), "B": BEYAZ, "I": (0xC8, 0xC8, 0x20)}
    for n, f in enumerate(F):                                   # sirayla auralar
        S.aura(f, 98 + n * 7, KIR, .42, renk.get(f.ad, f.col))
        carp(S, (98 + n * 7) // 2 * 2, (f.v("x", 0), 0), 1, 5, stop=0)
    r = random.Random(3)
    T_ = [(r.uniform(-540, 540), r.uniform(0, 300), r.uniform(2, 5), r.choice((144, 145, 146, 147)), r.uniform(.08, .22)) for _ in range(16)]
    S.arka_.append(lambda dr, q, n: [dr.pk(a, (x, -((o + v * (q - 110)) % 520), 0), z, (0x50, 0x50, 0x54), rot=q * v * 2) for x, o, v, a, z in T_] and None if 120 <= q < KIR else None)
    # hep birden geri cekilip vururlar
    for f in F:
        kes(f, KIR - 11), f.k(KIR - 5, h=62, rh=(-14, -30, 0), lh=(20, 30, 0), lean=0, neck=-24), f.k(KIR, "hit", rh=(8, 76, 0)), f.k(KIR, h=99)
        f.k(KIR + 14, rh=(8, 76, 0))
    carp(S, KIR, (0, -230), 260, 30, bw=6, stop=3)
    S.dizi(KIR, [285, 285, 285, 9], (0, -260, 0), 3.4, BEYAZ, 2.4)
    PR = [(r.uniform(-360, 360), -r.uniform(250, 900), r.uniform(-20, 20), r.uniform(10, 34), r.uniform(20, 70), r.choice((TEN, TEN2, (0xD0, 0x20, 0x20)))) for _ in range(34)]
    S.efk.append(lambda dr, q, n: [dr.top((x + vx * (q - KIR), y - vy * (q - KIR) + .9 * (q - KIR) ** 2, 0), z * (1 - (q - KIR) / 60), c) for x, y, vx, vy, z, c in PR if y - vy * (q - KIR) + .9 * (q - KIR) ** 2 < 10] and None if KIR <= q < KIR + 50 else None)
    # nefes, sonra bes parmak
    for n, f in enumerate(F):
        kes(f, KIR + 20), f.k(KIR + 28, h=84, lean=8 if n in (2, 3) else 22, chest=12, neck=14, rh=(16, -60, 0), lh=(24, -58, 0)), f.k(KIR + 40, h=88, chest=10), f.k(KIR + 50, h=84, chest=20)
        don(f, KIR + 58, (1, -1)[n % 2]), kes(f, KIR + 59), f.k(KIR + 66, h=96, lean=0, chest=4, neck=0, rh=(24, 60, 0), lh=(10, -70, 0)), f.k(KIR + 84, rh=(24, 60, 0))
    for a, c in ((0, 1), (2, 3), (4, 5)):
        mx = (F[a].v("x", KIR + 60) + F[c].v("x", KIR + 60)) / 2
        for f in (F[a], F[c]):
            kes(f, KIR + 66), f.touch(KIR + 71, KIR + 76, "rh", lambda t, mx=mx: (mx, -218, 0), 4), f.k(KIR + 84, rh=(-8, -70, 0))
        carp(S, (KIR + 72) // 2 * 2, (mx, -218), 46, 4)
    S.cek = [(0, dict(x=0, s=1.0)), (KIR + 16, dict(x=0, s=1.15))]
    return S.son(KIR + 96)


def foto():
    """Toplu foto: herkes one gecmek ister; son kare ve son."""
    AL = ("S", "B", "M", "I", "KJ", "JK")
    X = (-120, 20, 140, 240, 340, 440)
    S = Grup({n: (x, 1 if x < 160 else -1) for n, x in zip(AL, X)}, 42, 26, GOK)
    s, b, m, i, k, j = S.hep
    for f in S.hep:
        rahat(f, 0, 1)
    MX = -400
    mak = lambda dr, t, n: ([dr.seg((MX, -120, 0), (MX + g * 34, 6, 0), 7, BLACK) for g in (-1, 0, 1)], dr.seg((MX - 22, -140, 0), (MX + 16, -140, 0), 40, (0x30, 0x30, 0x34)), dr.top((MX + 34, -140, 0), 14, (0x60, 0x70, 0x90)), dr.top((MX - 10, -166, 0), 5, (0xFF, 0x30, 0x20) if int(t / 6) % 2 else (0x60, 0x20, 0x20))) and None
    S.arka_.append(mak)
    # siyah ayarlar, kosar
    don(s, 2, -1)
    e = kos(s, 4, MX + 84, 4, 76)
    kes(s, e), s.k(e + 5, rh=(56, 0, 0), lean=14), s.k(e + 9, rh=(50, 8, 0)), s.k(e + 12, rh=(56, -2, 0)), carp(S, e + 12 + e % 2, (MX + 30, -150), 26, 2)
    don(s, e + 16, 1), kos(s, e + 17, -120, 4, 76)
    flas = []

    def geri_say(t):
        for q in range(3):
            S.yazi(t + q * 13, str(3 - q), (MX, -230, 0), 70, 11)
        flas.append(t + 42)
        return t + 42
    # 1. deneme: itisme
    A = geri_say(e + 26)
    don(i, A - 40, -1), don(k, A - 40, -1), don(j, A - 40, -1), don(b, A - 38, -1), don(m, A - 38, -1), don(s, A - 10, -1)
    zipla(j, A - 32, 14, -20, 300)
    ust(S, A - 16, b, T_UNL, 8)
    S.vur(b, j, A - 8 + A % 2, "itme", (300, 160, 16), w=6)
    kes(m, A - 14), m.k(A - 14, "l", var=0), m.k(A - 13, "l", var=1), m.k(A - 8, sa=30, sx=30, sy=30, iki=1)
    ust(S, A - 6, i, T_UNL, 8)
    FL = lambda a: S.efk.append(lambda dr, q, n: dr.flat((-40, H / 2), (W + 40, H / 2), H + 80, BEYAZ) if a <= q < a + 3 else None)
    FL(A)
    # KJ duzeltir: tek tek yerlerine
    e2 = S.kalk(j, A + 10, "kip")
    t = max(A + 34, e2 + 2)
    S.aura(k, A + 12, t + 8, .5, KIRM)
    for f in (s, b, m, i, j):
        ust(S, A + 16, f, T_UNL, 14)
    m.k(A + 24, "l", var=1), m.k(A + 26, sa=70, sx=20, sy=-40)
    Y = {s: -230, b: -120, m: 10, i: 130, k: 250, j: 370}
    son = t
    for f, x in Y.items():
        kes(f, t), don(f, t + 1, 1 if x > f.v("x", t) else -1)
        z = kos(f, t + 2, x, 4, 76) if abs(x - f.v("x", t)) > 50 else t + 6
        if abs(x - f.v("x", t)) <= 50:
            f.k(t + 6, x=x), ayak(f, t + 1, t + 6, x, yon(f, t + 1))
        kes(f, z), don(f, z + .5, -1), rahat(f, z + 1, 6)
        son = max(son, z + 8)
    # 2. deneme: poz
    B = geri_say(son + 2)
    P = B - 14
    kes(s, P), s.k(P + 6, rh=(40, 40, 0), lh=(-6, -40, 0), lean=-8)
    kes(b, P), b.k(P + 6, rh=(12, 76, 0), lh=(-10, 74, 0))
    kes(m, P), m.k(P + 6, sa=60, sx=26, sy=30, lean=-6)
    kes(i, P), i.k(P + 6, h=66, lean=10, rh=(30, 40, 0), lh=(36, -20, 0))
    kes(k, P), k.k(P + 6, rh=(24, -14, 0), lh=(30, -14, 0), lean=-4)
    kes(j, P), j.k(P + 6, rh=(-40, 50, 0), lh=(50, 20, 0), lean=-10)
    S.aura(k, P, B + 150, .34, KIRM), S.aura(j, P, B + 150, .34, MOR)
    for f in S.hep:
        f.k(B + 150, h=f.v("h", P + 6))
    # arkadan kurukafa yukselir
    S.arka_.insert(0, lambda dr, q, n: dr.pk(184, (90, 150 - 420 * smooth(P - 4, P + 8, q), 0), 1.15, ayna=1) if q >= P - 4 else None)
    FL(B)

    def cerceve(dr, q, n):
        if q >= B + 3:
            for a, c in (((0, 30), (W, 30)), ((0, H - 40), (W, H - 40)), ((26, 0), (26, H)), ((W - 26, 0), (W - 26, H))):
                dr.flat(a, c, 90, BEYAZ)
            text(dr, "THE END?", W / 2 - 150, H - 74, 50, BLACK, w=10, slant=0)
    S.efk.append(cerceve)
    S.efk[:] = S.efk
    S.cek = [(0, dict(x=-10, s=1.0)), (B, dict(x=70, y=-250, s=1.18))]
    return S.son(B + 136)


def kosubandi():
    """Kosu bandi: beyaz dugmeyi cevirdikce hizlanir; siyah firlar, KJ yurur."""
    S = Grup({"S": (0, 1), "B": (250, -1), "KJ": (-700, 1), "JK": (430, -1)}, 43, 27, YESIL)
    s, b, k, j = S.hep
    rahat(b, 0, 1), rahat(j, 0, 1)
    BY = 34
    hz = [(0, 0), (10, 1), (56, 1), (62, 2), (92, 2), (98, 4), (120, 4), (150, 6), (330, 6)]
    vit = [1]
    hiz = lambda t: curve_(hz, t)
    faz = [0.0]
    for q in range(420):
        faz.append(faz[-1] + .5 * hiz(q))
    fz = lambda t: faz[min(419, int(t))] + (t - int(t)) * .5 * hiz(t)
    BOZ = [9999]

    def bant(dr, t, n):
        dr.seg((-130, -12, 0), (130, -12, 0), 44, (0x50, 0x50, 0x58)), dr.seg((-128, -12, 0), (128, -12, 0), 30, (0x28, 0x28, 0x2E))
        for g in range(7):
            x = 126 - (g * 38 + fz(min(t, BOZ[0])) * 26) % 252
            dr.seg((x, -30, 0), (x - 8, -30, 0), 5, BEYAZ)
        dr.seg((128, -20, 0), (150, -150, 0), 14, (0x50, 0x50, 0x58)), dr.seg((132, -152, 0), (160, -152, 0), 34, (0x30, 0x30, 0x36))
        v = int(round(hiz(min(t, BOZ[0])) * 5)) if t < 170 else 99
        c = dr.cam.scr((132, -160, 0))
        text(dr, str(v) if t < BOZ[0] else "!", c[0], c[1], 20 * dr.cam.f / 6000, (0x40, 0xFF, 0x60), w=4, slant=0)
    S.arka_.append(bant)

    def kos_yer(f, t0, t1, x, adimlar, yuruyus=0):
        """Bant ustunde yerinde kosu: ayaklar bantla geriye akar, one atilir."""
        kes(f, t0)
        f.k(t0, zem=BY), f.k(t0, x=x)
        t, n = t0, 0
        while t < t1:
            T = adimlar(t)
            a, c = ("rf", "lf") if n % 2 == 0 else ("lf", "rf")
            g = 1 if n % 2 == 0 else -1
            w = 30 if yuruyus else 44
            f.k(t, "l", **{c: (x + w, 0, 0)}), f.k(t + T, "l", **{c: (x - w, 0, 0)})
            f.k(t, **{a: (x - w, 0, 0)}) if n == 0 else None
            f.k(t + T * .5, **{a: (x + 4, -12 if yuruyus else -34, 0)}), f.k(t + T, "l", **{a: (x + w, 0, 0)})
            if yuruyus:
                f.k(t + T, h=93), f.k(t + T * .5, h=97)
            else:
                f.k(t + T, h=88, lean=16, chest=8, neck=-8, rh=(-34 * g + 8, -34, 0), lh=(34 * g + 8, -34, 0)), f.k(t + T * .5, h=96)
            t, n = t + T, n + 1
        return t
    s.k(0, zem=BY)
    P = 118
    e = kos_yer(s, 4, P - 4, 10, lambda t: max(2.6, 9 / (hiz(t) + .4) + 1.4))
    # beyaz kumandayi cevirir
    for t in (56, 92):
        b.k(t - 8, rh=(-8, -70, 0), lean=2), b.k(t - 2, rh=(62, 6, 0), lean=14, x=235), b.k(t + 3, rh=(66, -6, 0)), b.k(t + 10, rh=(-8, -70, 0), lean=2, x=250)
        carp(S, t, (160, -150), 24, 1, stop=0)
        ust(S, t + 4, s, T_UNL, 10)
    for q in range(3):
        j.k(70 + q * 6, chest=-8, neck=-12), j.k(73 + q * 6, chest=10, neck=6)
    # siyah tokezler, geri firlar
    P = int(e) + int(e) % 2
    kes(s, P), s.k(P + .5, zem=BY)
    S.firlat(s, P, -1, 700, 150, 18, 0, 2), s.k(P, "l", zem=BY), s.k(P + 14, "l", zem=0)
    carp(S, P, (0, -60), 70, 9), S.iz_toz(P, -130, -1, .24)
    ust(S, P + 6, b, T_UNL, 12), ust(S, P + 8, j, T_SORU, 12)
    # KJ gelir (siyahin ustunden atlar), 99'da elleri cebinde yurur
    q = kos(k, P + 12, -300, 4, 84)
    q = hop(k, q, 14, 0, BY, 190)
    kes(k, q - 5), k.k(q, rh=(-6, -60, 0), lh=(8, -60, 0), lean=0, chest=2, neck=0)
    ust(S, q - 2, b, T_SORU, 12), ust(S, q + 2, j, T_UNL, 14)
    Z = kos_yer(k, q + 1, q + 60, 0, lambda t: 3, 1)
    b.k(q + 18, rh=(62, 6, 0), lean=14, x=235)
    for g in range(5):
        b.k(q + 21 + g * 4, rh=(66, (10, -14)[g % 2], 0))
    b.k(q + 46, rh=(-8, -70, 0), lean=0, x=250)
    S.dizi(q + 34, SUI[:6] * 2, (120, -20, 0), .3, TOZ, 3), S.dizi(q + 20, ELEK * 3, (0, -10, 0), .3, SARI, 2)
    k.k(q + 40, neck=0), k.k(q + 44, neck=12), k.k(q + 56, neck=0)
    B = int(Z) + int(Z) % 2
    BOZ[0] = B
    S.patla(B, (0, -20, 0), 1.0, BLACK), carp(S, B, (0, -30), 120, 18, bw=3)
    kes(k, B), k.k(B, zem=BY, rf=(-24, 0, 0), lf=(24, 0, 0)), k.k(B + 6, h=95), rahat(k, B + 6, 6, 0)
    for f, d in ((b, 1), (j, 1)):
        S.firlat(f, B + 2, d, (180, 230)[f is j], 160, 18, 0)
    k.k(B + 26, neck=-10), k.k(B + 34, neck=10), ust(S, B + 26, k, T_SORU, 18)
    S.cek = [(0, dict(x=30, s=1.25)), (P + 8, dict(x=0, s=1.0))]
    return S.son(B + 56)


def bilek():
    """Bilek guresi: masa altindan tekme; KJ'ye karsi uc kisi."""
    S = Grup({"S": (-98, 1), "B": (98, -1), "KJ": (700, -1), "M": (-400, 1), "I": (-490, 1)}, 44, 26, GOK)
    s, b, k, m, i = S.hep
    for f in (m, i):
        rahat(f, 0, 1)
    otur_(s, 0, 1), otur_(b, 0, 1)
    KIR = [9999]
    MX = [0]
    sandalye(S, -98, 1), sandalye(S, 98, -1)
    S.arka_.append(lambda dr, t, n: dr.pk(239, (-57, 8, 0), .25) if t < KIR[0] else [dr.seg((x + g * 24, 2, 0), (x + g * 24 + 40, -g * 20 - 18, 0), 10, (0x6A, 0x3A, 0x10)) for g, x in ((-1, -40), (1, 30))] and None)
    A = [(0, 0), (16, 0), (30, -14), (42, 12), (54, -20), (66, 24), (76, 30), (84, 4), (88, -84), (104, -84)]
    A2 = [(150, 0), (164, 0), (200, 2), (250, 0), (262, 0)]
    ac = [A]
    el = lambda t: (50 * math.sin(math.radians(curve_(A if t < 120 else A2, t))) + .8 * math.sin(t * 2.3), -82 - 44 * math.cos(math.radians(curve_(A if t < 120 else A2, t))), 0)
    for f in (s, b):
        f.k(0, lean=14, h=58, chest=8, lh=(30, -40, 0))
        f.touch(0, 100, "rh", lambda t: el(t), 1)
        for q in range(14):
            f.k(8 + q * 6, neck=(-6, 6)[q % 2], chest=(4, 12)[q % 2])
    S.efk.append(lambda dr, t, n: [dr.top((g * 90, -190 - (t * 6 + g * 13) % 44, 0), 5, (0x50, 0xA0, 0xF0)) for g in (-1, 1)] if 34 <= t < 80 else None)
    # masa altindan tekme
    s.k(72, la=s.vec("la", 72)), s.step("lf", 74, 79, 62, lift=16)
    carp(S, 80, (66, -30), 50, 4), ust(S, 80, b, T_UNL, 10)
    b.k(80, neck=0), b.k(82, neck=-26)
    s.step("lf", 90, 96, -46, lift=8)
    carp(S, 88, (-52, -78), 80, 10)
    S.yazi(90, "WIN", (-98, -240, 0), 44, 24)
    kes(s, 102), s.k(108, rh=(10, 74, 0), lh=(-8, 72, 0), lean=0), s.k(124, rh=(10, 74, 0)), s.k(134, rh=(30, -36, 0), lh=(30, -40, 0))
    # beyaz gider, KJ oturur
    kes(b, 102), b.k(108, lean=26, chest=20, neck=20, rh=(20, -50, 0)), gard(b, 114, 6, 140), don(b, 120, 1), kos(b, 121, 330, 4, 70), don(b, 134, -1), rahat(b, 135, 5)
    e = kos(k, 112, 190, 4, 84)
    e = yuru(k, e, 98, 5, 46)
    otur_(k, e, 6)
    T = max(150, e + 8)
    son = T + 118
    A2[:] = [(120, 0), (T + 20, 0), (T + 60, 3), (T + 100, 0), (son, 0), (son + 3, -70)]
    kes(s, T - 6), s.k(T, lean=14, neck=-6, lh=(30, -40, 0)), kes(k, T - 6) if e + 6 < T - 6 else None
    k.k(T, lean=14, lh=(30, -30, 0)), s.touch(T - 2, son, "rh", lambda t: el(t), 4), k.touch(T - 2, son + 3, "rh", lambda t: el(t), 4)
    for q in range(6):
        s.k(T + 8 + q * 6, neck=(-10, 8)[q % 2], chest=(2, 14)[q % 2], lean=(8, 18)[q % 2])
    # KJ telefonuna bakar
    k.k(T + 18, lh=(26, 4, 0), neck=8)
    S.efk.append(lambda dr, t, n: dr.pk(262, add(k.pose(t)["hl"], (0, -8, 0)), .42, rot=10) if T + 14 <= t < son + 60 else None)
    S.aura(s, T + 26, son, .4, (0x18, 0x18, 0x18))
    ust(S, T + 34, s, T_UNL, 12)
    # MKR siyahi belinden, I.G MKR'yi belinden ceker
    e1 = kos(m, T + 40, -186, 4, 70)
    kes(m, e1), m.k(e1 + 4, rh=(60, -34, 0), lh=(56, -44, 0), lean=10)
    m.touch(e1 + 5, son, "rh", lambda t: add(s.pose(t)["belly"], (-10, 0, 0)), 3), m.touch(e1 + 5, son, "lh", lambda t: add(s.pose(t)["belly"], (-12, 10, 0)), 3)
    e3 = kos(i, T + 48, -276, 4, 70)
    kes(i, e3), i.k(e3 + 4, rh=(60, -34, 0), lh=(56, -44, 0), lean=10)
    i.touch(e3 + 5, son, "rh", lambda t: add(m.pose(t)["belly"], (-10, 0, 0)), 3), i.touch(e3 + 5, son, "lh", lambda t: add(m.pose(t)["belly"], (-12, 10, 0)), 3)
    for q in range(int(e3) + 8, int(son) - 4, 7):
        m.k(q, lean=(-6, -16)[(q // 7) % 2], h=(84, 76)[(q // 7) % 2]), i.k(q, lean=(-16, -6)[(q // 7) % 2], h=(76, 84)[(q // 7) % 2])
    ust(S, son - 26, k, T_SORU, 12)
    # KJ bilegini cevirir: hepsi masanin ustunden ucar
    Q = son + 3
    Q += Q % 2
    carp(S, Q, (-40, -80), 140, 20, 1, bw=4), S.patla(Q, (0, 0, 0), .9, (0x6A, 0x3A, 0x10))
    KIR[0] = Q
    for n, f in enumerate((s, m, i)):
        f.pins = [(a, min(c, son), *z) for a, c, *z in f.pins]
        kes(f, Q), f.k(Q + 1, zem=0)
        S.firlat(f, Q, -1, (230, 230, 220)[n], (300, 240, 180)[n], 20 + 2 * n, 10, (1, 1, 0)[n])
    k.pins = [(a, min(c, Q + 2), *z) for a, c, *z in k.pins]
    kes(k, Q + 3), k.k(Q + 12, rh=(26, -36, 0), lean=4), k.k(Q + 30, neck=12), k.k(Q + 34, rh=(34, -6, 0)), k.k(Q + 38, rh=(30, -2, 0)), k.k(Q + 42, rh=(34, -6, 0))
    ust(S, Q + 8, b, T_UNL, 14), don(b, Q + 24, 1), kos(b, Q + 25, 720, 4, 80)
    S.cek = [(0, dict(x=0, s=1.6)), (100, dict(x=-20, s=1.15)), (Q - 1, dict(x=-60, s=1.0))]
    return S.son(Q + 52)
