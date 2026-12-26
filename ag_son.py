"""AG vs MKR – dovus sahneleri (2): ikinci duello, kopyalar, mavi ekran, ic, uyanis, final, karantina."""
from ag_motor import *  # noqa: F401,F403


def duello2():
    """Kilitlenme; donerek giden tirpan geri gelirken A.G'yi sirtindan keser."""
    S = Ag({"AG": (-210, 1), "MKR": (210, -1)}, 21, 22)
    a, m = S.hep
    S.kesik(0, 9999, m, (-2, -10), (8, 4), KIR, 2.6, "belly")
    silahli(a, 0), silahli(m, 0)
    kos(a, 8, -96, 5, 60), kos(m, 8, 96, 5, 60)
    t = siper(S, a, m, 30, "ust", 14)
    t = siper(S, m, a, t + 20, "alt", 14)
    t = siper(S, a, m, t + 20, "yan", 10)
    # kilit: iki sap ortada caprazlanir, itisirler
    K = t + 22
    xo = (a.v("x", K - 8) + m.v("x", K - 8)) / 2
    for f, s in ((a, 1), (m, -1)):
        kes(f, K - 8)
        f.k(K, x=xo - s * 62, h=80, lean=22, chest=10, neck=-10, sa=74 if s > 0 else 106, sx=40, sy=-4, iki=1), ayak(f, K - 8, K, xo - s * 62, s, 40)
    carp(S, cift_(K), (xo, -150), 50, 6)
    S.soz(K + 6, m, "She begged at the end.", 46)
    for n, d in enumerate((10, -14, 8)):                         # guc bir ona bir buna gecer; ayaklar yerinde
        for f, s in ((a, 1), (m, -1)):
            f.k(K + 14 + n * 14, x=xo - s * 62 + d, lean=22 + s * d * .5)
    S.soz(K + 50, a, "Liar.", 26)
    B = cift_(K + 66)
    a.k(B - 6, h=70, lean=30), a.k(B, h=92, lean=20, x=xo - 50)
    carp(S, B, (xo + 10, -150), 70, 9, 1, stop=2)
    kes(m, B), m.k(B + 8, x=xo + 170, lean=-10, h=86, sa=80, sx=20, sy=-20), ayak(m, B, B + 10, xo + 170, -1), silahli(m, B + 16, 8)
    silahli(a, B + 12, 8)
    # tirpani dondurup atar
    F = B + 44
    kes(m, F - 14), m.k(F - 5, sa=40, sx=-24, sy=16, lean=-14, h=86), m.k(F, "hit", sa=170), m.k(F, sx=52, sy=0, lean=18, iki=0)
    m.k(F + .1, "l", var=1), m.k(F + .2, "l", var=0), m.k(F + 10, lean=10, rh=(60, -10, 0))
    p0, xa = m.pose(F)["hr"], a.v("x", F)
    G, Y = F + 26, cift_(F + 44)
    DON = Y + 14

    def yer(q):
        if q < G:
            u = (q - F) / (G - F)
            return (p0[0] + (xa - 230 - p0[0]) * u, p0[1] - 20 * math.sin(math.pi * u), 0)
        h = m.pose(DON)["hr"]
        u = (q - G) / (DON - G)
        return (xa - 230 + (h[0] - xa + 230) * u ** 1.2, p0[1] + 34 * math.sin(math.pi * u) + (h[1] - p0[1]) * u, 0)

    def don_(dr, q, n):
        if F + .2 <= q < DON and not dr.mono:
            g = math.radians(52 * (q - F))
            c, d = yer(q), (math.cos(g), -math.sin(g), 0)
            dr.silah("t", add(c, d, -30), d, 1)
    S.efk.append(don_)
    kes(a, F + 2), a.k(F + 11, h=58, lean=38, chest=24, neck=-6, sa=20, sx=30, sy=-30), a.k(F + 18, h=58, lean=38), a.k(F + 27, h=92, lean=6, chest=8, neck=-4, sa=56, sx=26, sy=-34)
    carp(S, Y, add(a.pose(Y)["chest"], (-10, 10, 0)), 70, 10, 1, bw=1, stop=2)
    S.kesik(Y, 9999, a, (-6, 6), (-2, 24), KIR, 3, "chest")
    kes(a, Y), a.k(Y + 4, lean=36, chest=18, neck=-14, h=78, x=xa + 26), a.k(Y + 14, x=xa + 40, h=50, lean=30, chest=16, neck=12, sa=90, sx=30, sy=-10, iki=0)
    a.k(Y, rf=(xa - 30, 0, 0), lf=(xa + 30, 0, 0)), a.k(Y + 6, lf=(xa + 54, -8, 0)), a.k(Y + 11, lf=(xa + 72, 0, 0)), a.k(Y + 14, rf=(xa - 16, 0, 0))
    m.k(DON - .1, "l", var=0), m.k(DON, "l", var=1), m.k(DON, sa=150, rh=(60, -10, 0), sx=60, sy=-10), m.k(DON + 6, sx=20, sy=-20, sa=120, lean=-4), m.k(DON - 8, lean=8)
    S.soz(DON + 4, m, "She did not teach you enough.", 54)
    # yukaridan bitirmek ister; A.G dizinin ustunde mizragiyla tutar
    e = yuru(m, DON + 26, a.v("x", DON) + 176, 9, 60, sa=120)
    V = cift_(max(e, DON + 52) + 12)
    S.sav(m, a, V, "ust", 11, "yok"), S.hits.pop(), S.savur_iz(m, V, "ust")
    a.k(V - 8, sa=90, sx=30, sy=-10), a.k(V - 1, sa=8, sx=18, sy=44, iki=1, lean=6, chest=4, neck=-20, h=50), a.k(V + 5, h=44, sy=36), a.k(V + 34, h=46, sy=38)
    c = add(a.pose(V)["chest"], (30, -46, 0))
    S.hits.append((V, c, 80, 9, -1)), S.stops.__setitem__(V, 2)
    kes(m, V + 5), m.k(V + 12, lean=22, h=80, sx=40, sy=-8), m.k(V + 34, lean=24, h=78)
    S.soz(V + 10, a, "She taught me one thing.", 48)
    # iter ve kalkarken mizragin sapiyla cenesine
    Z = cift_(V + 62)
    a.k(V + 48, h=42, sy=30), a.k(V + 56, h=78, sy=60, lean=0), kes(m, V + 50), m.k(V + 58, lean=-12, h=92, sa=80, sx=6, sy=10)
    x = a.v("x", V + 56)
    a.k(V + 54, rf=(x - 56, 0, 0)), a.k(V + 60, rf=(x - 20, 0, 0)), a.k(V + 60, sa=-70, sx=6, sy=-30), a.k(Z, "hit", sa=52), a.k(Z, sx=46, sy=8, h=96, lean=8, chest=0, neck=-6)
    a.k(Z + 12, sa=56, sx=26, sy=-34, h=91)
    S.hits.append((Z, add(m.pose(Z)["head"], (-10, 18, 0)), 80, 12, 1)), S.stops.__setitem__(Z, 2)
    S.savur_iz(a, Z, "alt")
    S.tepki(m, Z, (190, 110, 20), 1, 60)
    k = S.kalk(m, Z + 40, "otur")
    silahli(m, k, 8), silahli(a, Z + 14, 8)
    S.cek = [(0, dict(x=0, s=1.45)), (K - 4, dict(x=xo, s=1.85)), (B - 2, dict(max=1.5)), (F - 16, dict(x=0, s=1.25)), (Y - 2, dict(max=1.5)), (V - 14, dict(max=1.7)), (Z - 6, dict(max=1.35))]
    m.geri = 0
    return S.son(k + 14)


def kopya():
    """Ultra virus: MKR cogalir."""
    S = Ag({"MKR": (150, -1), "AG": (-170, 1), "MKR2": (150, -1), "MKR3": (150, -1), "MKR4": (150, -1)}, 22, 22)
    m, a, b, c, d = S.hep
    L = (b, c, d)
    a.k(0, **bw.GARD[1][0])
    for f in S.hep:
        if f is not a:
            f.goz = lambda t: 1
            f.k(0, **DUR[1])
    S.aura(m, -20, 70, .36, KIR)
    S.soz(6, m, "I am not ONE virus.", 48, x=60, y=170, z=1.7)
    for f in L:
        S.gizli.append((f, 0, 30))
    b.k(30, x=150), c.k(30, x=150), d.k(30, x=150)
    yuru(b, 32, 60, 11, 56), yuru(c, 34, 250, 11, 56, lean=-3), yuru(d, 32, 340, 11, 60, lean=-3)
    # d kosar, arkaya dolanir
    a.k(54, lean=-2, neck=-4)
    # 1. kopya
    t = dovus(S, 60, [(b, a, "kros", "egil", 20, dict(bos=1)), (a, b, "karin", "karin", 14), (a, b, "aparkat", "yuz", 14, dict(it=30))])
    S.dagil(b, t + 5, 46, yon_=(.2, 1.8))
    for f in (c,):
        kos(f, t - 12, a.v("x", t) + 150, 5, 60)
    # 2. ve 3. ayni anda: biri onden, biri arkadan (dash ile)
    S.cubuk(d, t - 4, a.v("x", t) - 170, 12, 1)
    gard(a, t + 10, 6)
    t = cift_(t + 24)
    S.vur(c, a, t, "jab", "blok", w=9)
    t2 = t + 16
    kos(d, t - 2, a.v("x", t) - 118, 5, 60)
    s0 = yon(a, t2 - 2)
    S.vur(d, a, t2, "itme", "yok", w=9, it=0)
    S.tepki(a, t2, "karin", 1, 34)
    t = dovus(S, t2 + 6, [(a, c, "dirsek", "yuz", 14), (a, c, "yuksek", "yuz", 16, dict(it=40))])
    S.dagil(c, t + 5, 46, yon_=(.2, 1.8))
    V = cift_(t + 30)
    gard(d, t2 + 14, 8)
    S.vur(d, a, V, "kros", "egil", w=9, bos=1)
    t = dovus(S, V, [(a, d, "karin2", "karin", 14), (a, d, "cekic", "tepe", 15)])
    S.dagil(d, t + 5, 46, yon_=(-1.8, -.2))
    # nefes nefese degil: durur, etrafina bakar. Gercek olan arkasinda.
    kes(m, 70), dur_(m, 70, 6)
    gard(a, t + 12, 8), a.k(t + 34, neck=-8)
    Q = t + 44
    S.cubuk(m, t - 34, 900, 12), S.gizli.append((m, t - 34, Q))
    xa = a.v("x", Q)
    s = yon(a, Q)
    bw_koy = koy(m, Q - 1, xa - s * 128, s)
    S.soz(Q + 4, m, "Behind you.", 30)
    a.k(Q + 14, neck=-4), don(a, Q + 24, -s)
    t = dovus(S, Q + 20, [(m, a, "kros", "yuz", 14, dict(it=50)), (m, a, "karin", "karin", 13), (m, a, "tersel", "yuz", 14), (m, a, "itme", (250, 120, 22), 16, dict(agir=1, bw=2))])
    dur_(m, t + 14, 9)
    S.aura(m, t + 14, t + 200, .36, KIR)
    S.cek = [(0, dict(x=30, s=1.45)), (76, dict(kim=[a, b, c], max=1.4)), (t2 - 16, dict(kim=[a, c, d], max=1.5)), (Q, dict(kim=[a, m], max=1.7)), (t - 6, dict(kim=[a, m], max=1.35))]
    return S.son(t + 50)


def mavi():
    """Mavi ekran: MKR'nin gercek gucu. Kirmizi ekran: son."""
    S = Ag({"MKR": (-260, 1), "AG": (90, -1)}, 23, 22, MAVI)
    m, a = S.hep
    KR = [9999]
    S.koyu = lambda t: KOYU_ if t >= KR[0] else MAVI
    m.goz = lambda t: 1
    a.k(0, **bw.GARD[1][2]), dur_(m, 0, 1)
    YUZ = lambda t: f"{min(100, int(100 * max(0, t - 20) / (KR[0] - 20)))}% complete"

    def ekran(dr, t, n):
        if t >= 6 and not dr.mono:
            tr = min(254, 255 * (1 - smooth(6, 14, t)))
            dr.yaz(":)" if t >= KR[0] else ":(", 70, 190, 7.2, BEYAZ, tr)
            dr.yaz("Your PC needs to suffer." if t >= KR[0] else "Your PC ran into a virus.", 74, 250, 1.8, BEYAZ, tr)
            dr.yaz(YUZ(t), 74, 300, 1.8, BEYAZ, tr)
    S.arka_.append(ekran)
    # yandan yana dash, her gecis bir vurus
    t = 30
    s = 1
    for tur, it in (("kros", 30), ("karin", 26), ("tersel", 30), ("diz", 20)):
        xa = a.v("x", t + 9)
        S.cubuk(m, t, xa - s * 110, 9, s)
        V = cift_(t + 15)
        S.vur(m, a, V, tur, "", w=5, it=it)
        t = V + 16
        s = -s
        # obur yana gec
        if tur != "diz":
            kes(m, V + 9)
    s = yon(m, t)
    V = cift_(t + 10)
    S.vur(m, a, V, "aparkat", "yok", w=9, agir=1)
    S.bw[V] = 2
    # A.G havada; MKR ustune sicrar, yere carpar
    kes(a, V)
    x = a.v("x", V)
    a.k(V + .5, "l", air=1), a.k(V + 3, ra=(10, -92, 0), la=(30, -84, 0), rh=(-20, 50, 0), lh=(10, 60, 0), lean=-10, chest=-10, neck=-20, pitch=-20)
    a.k(V + 16, h=300, x=x + s * 40, pitch=-70), a.k(V + 26, h=290, pitch=-84)
    Z = cift_(V + 28)
    kes(m, V + 10), m.k(V + 14, h=60, lean=20), m.k(V + 14, "l", air=0), m.k(V + 15, "l", air=1, ra=(-10, -90, 0), la=(16, -80, 0))
    m.k(V + 15, x=m.v("x", V)), m.k(V + 25, h=368, x=x + s * 20, lean=0, ra=(20, -50, 0), la=(30, -46, 0), rh=(-10, 70, 0), lh=(0, 74, 0)), m.k(Z, "hit", rh=(40, -58, 0), lh=(46, -56, 0)), m.k(Z, lean=40, chest=20, h=362)
    P = add(a.pose(Z)["chest"], (0, -14, 0))
    carp(S, Z, P, 110, 14, s, bw=2, stop=3)
    G = cift_(Z + 9)
    a.k(Z, h=290, pitch=-88, x=x + s * 42), a.k(G, "l", h=12, pitch=-90, x=x + s * 60), a.k(Z + 3, ra=(50, -70, 0), la=(60, -60, 0), rh=(40, 50, 0), lh=(50, 40, 0))
    carp(S, G, (x + s * 60, 0), 160, 20, s, bw=0, stop=3), S.duman(G, x + s * 60, .8, (0x30, 0x60, 0xA0))
    a.k(G + 5, h=26, pitch=-94), a.k(G + 10, h=9, pitch=-90, ra=(4, -99, 0), la=(20, -88, 0), rh=(6, 73, 0), lh=(-10, -72, 0))
    m.k(Z + 8, h=300, lean=10)
    x1 = x - s * 70
    m.k(Z + 20, h=70, x=x1, lean=16), in_(m, Z + 20, x1, s, 70)
    dur_(m, Z + 34, 9)
    # kirmizi
    KR[0] = Z + 48
    e = yuru(m, Z + 46, x + s * 12, 10, 60)
    m.k(e + 6, lf=(x + s * 30, -50, 0), lean=-4), m.k(e + 12, "hit", lf=(x + s * 46, -22, 0)), m.k(e + 12, lean=18, h=88, chest=10, neck=10)
    U = cift_(e + 12)
    carp(S, U, (x + s * 46, -20), 60, 9, 1, stop=2)
    a.k(U, neck=14), a.k(U + 3, neck=34, chest=12), a.k(U + 12, neck=6, chest=3)
    t = S.soz(U + 12, m, "YOU DESERVE THIS.", 56, x=790, y=330)
    m.k(t, lf=(x + s * 46, -22, 0), lean=18), m.k(t + 8, lf=(x + s * 40, -84, 0), lean=-6, h=95), m.k(t + 14, "hit", lf=(x + s * 46, -20, 0)), m.k(t + 14, lean=22, h=84)
    S.bw[cift_(t + 14)] = 1
    S.hits.append((cift_(t + 14), (x + s * 46, -20, 0), 120, 0, 1))
    S.cek = [(0, dict(x=-60, s=1.35)), (V - 10, dict(x=x, s=1.05)), (Z + 40, dict(x=x - s * 20, s=1.5))]
    return S.son(cift_(t + 14) + 1)


def ic():
    """Karanlik. I.G orada."""
    S = Ag({"AG": (90, -1), "IG": (-130, 1)}, 24, 21, S_)
    a, i = S.hep
    a.tint = lambda t: (0xE8, 0xD8, 0xDA)
    i.tint = lambda t: (0xC8, 0xC8, 0x3C)
    diz_(a, 0, 1, lean=26, chest=20, neck=26, rh=(20, -66, 0))
    S.gizli.append((i, 0, 60))
    t = S.soz(20, a, "I lost.", 38)
    S.topla(40, 24, lambda v: (lambda R: lerp(R["fr"], R["head"], v))(i.pose(50)), (0xC8, 0xC8, 0x3C), 60, 240)
    t = S.soz(66, i, "So did I. Once.", 46)
    a.k(68, neck=26), a.k(78, neck=-18)
    t = S.soz(t, a, "You said I was your bloodline.", 56)
    yuru(i, t - 2, -84, 13, 60)
    t = S.soz(t + 2, i, "I lied. You are my backup.", 56)
    t = S.soz(t, i, "You are me. Only stronger.", 58)
    a.k(t - 60, neck=-18), a.k(t - 48, neck=10), a.k(t - 22, neck=10), a.k(t - 8, neck=-20)
    t = S.soz(t + 8, i, "When he got in me...\nI got in him too.", 66)
    p_(i, t - 4, 14, lh=(62, -40, 0), lean=14, chest=6, h=93)
    q = S.soz(t, i, "One punch. I will hold him.", 58)
    G = t + 40
    e_ = lambda z: i.pose(z)["hl"]
    p_(a, G - 14, 14, rh=(46, 0, 0), lean=14), a.touch(G, G + 60, "rh", e_, 2)
    S.isik(cift_(G), e_(G), .5, (0xFF, 0xFF, 0xC0), 12)
    dogrul(a, G + 12, 18, rh=(50, -20, 0), lean=4), i.k(G + 12, lean=14), i.k(G + 30, lean=2, h=97, lh=(56, -18, 0)), a.k(G + 34, x=84)
    K = G + 44

    def beyaz(dr, z, n):                                        # avuclarindan isik acilir
        if z >= K:
            u = (z - K) / 14
            c = dr.cam.scr(e_(K))
            for j in range(9):
                r_ = 1500 * u ** 2 * (j + 1) / 9
                dr.flat(c, (c[0] + .5, c[1]), min(690, r_), BEYAZ)
            if u > .55:
                for j in range(12):
                    dr.flat((0, j * 66), (1281, j * 66), 90, BEYAZ)
    S.efk.append(beyaz)
    S.cek = [(0, dict(x=20, s=1.8)), (t - 68, dict(x=20, s=2.0)), (G - 16, dict(x=20, s=2.175))]
    return S.son(K + 14)


def uyan():
    """A.G kalkar."""
    S = Ag({"MKR": (-20, -1), "AG": (90, -1)}, 25, 22, KOYU_)
    m, a = S.hep
    AC = [9999]
    S.koyu = lambda t: B_ if t >= AC[0] else KOYU_
    m.goz = lambda t: 1
    a.gozr = (0xE0, 0xE0, 0x20)
    a.k(0, h=9, pitch=-90, air=1, lean=2, chest=3, neck=6, ra=(4, -99, 0), la=(20, -88, 0), rh=(6, 73, 0), lh=(-10, -72, 0))
    S.arka_.append(lambda dr, t, n: dr.yaz("A.G NOT FOUND", 74, 190, 3, BEYAZ) if t < AC[0] - 40 else dr.yaz(f"RESTORING... {int(100 * smooth(AC[0] - 40, AC[0] - 6, t))}%", 74, 190, 3, BEYAZ) if t < AC[0] else None)
    dur_(m, 0, 1)
    yuru(m, 6, -330, 12, 60)
    # el kapanir
    a.k(52, rh=(6, 73, 0)), a.k(62, rh=(20, 60, 0)), a.k(68, rh=(26, 40, 0))
    AC[0] = 100
    S.aura(a, 92, 330, .36, (0xC0, 0xC0, 0x18))
    a.goz = lambda t: smooth(118, 128, t)
    carp(S, 100, (60, -20), 1, 8, stop=0)
    don(m, 104, 1), dur_(m, 104, 9)
    k = S.kalk(a, 106, "otur")
    a.k(k, **DUR[0]), a.k(k, x=a.v("x", k))
    t = S.soz(k - 4, m, "I deleted you.", 46)
    p_(a, k + 20, 10, rh=(-16, -58, 0), lh=(22, -54, 0), neck=-3)
    t = S.soz(t + 4, a, "You deleted the old version.", 60, x=60, y=230)
    p_(m, t - 10, 9, **bw.GARD[0][1])
    p_(a, t + 2, 12, **bw.GARD[1][0]), ayak(a, t + 2, t + 14, a.v("x", t), -1, 32)
    S.cek = [(0, dict(x=-60, s=1.5)), (48, dict(x=60, s=2.175)), (84, dict(x=40, s=1.8)), (103, dict(x=-90, s=1.35)), (t - 62, dict(x=80, s=2.0)), (t - 2, dict(x=-90, s=1.35))]
    return S.son(t + 26)


def esit():
    """A.G artik ayni seviyede: MKR'nin yumrugunu tutar. Uzun, karsilikli dovus."""
    S = Ag({"AG": (170, -1), "MKR": (-190, 1)}, 26, 22.5)
    a, m = S.hep
    a.gozr = (0xE0, 0xE0, 0x20)
    a.goz = m.goz = lambda t: 1
    a.k(0, **bw.GARD[1][0]), m.k(0, **bw.GARD[0][1])
    S.aura(a, -20, 40, .36, (0xC0, 0xC0, 0x18)), S.aura(m, -20, 40, .36, KIR)
    S.cubuk(m, 24, 60, 9)
    V = 40
    S.vur(m, a, V, "kros", "yok", w=6, it=0)
    kes(a, V - 4), a.k(V, h=92, lean=4, neck=0), a.touch(V, V + 22, "lh", lambda q: m.pose(q)["hr"], 3)
    P = m.pose(V)["hr"]
    m.touch(V, V + 22, "rh", lambda q: P, 3)
    kes(m, V), m.k(V + 8, lean=16), m.k(V + 20, lean=10, neck=2)
    S.soz(V + 5, a, "Too slow.", 30)
    t = dovus(S, V + 20, [(a, m, "karin2", "karin", 14), (a, m, "dirsek", "yuz", 13), (a, m, "jab", "yuz", 12), (a, m, "kros", "yuz", 13, dict(it=70, agir=1))])
    gard(m, t + 13, 7), gard(a, t + 12, 7)
    B = t + 34
    kos(m, B, a.v("x", B) - 140, 5, 60)
    t = dovus(S, B + 4, [(m, a, "karin", "blok", 14), (a, m, "tersel", "egil", 15, dict(bos=1)), (m, a, "aparkat", "geri", 15, dict(bos=1)), (a, m, "alcak", "but", 14), (a, m, "kroki", "yuz", 14), (m, a, "kafa", "yuz", 15), (m, a, "diz", "karin", 13),
                         (a, m, "kafa", "yuz", 15), (a, m, "itme", (230, 110, 20), 16, dict(agir=1, bw=2))])
    # MKR yerden kalkar, A.G bekler
    k = S.kalk(m, t + 34, "takla")
    gard(a, t + 14, 8), gard(m, k, 6)
    S.soz(t + 26, a, "Get up.", 34)
    U = cift_(k + 34)
    ucan(S, m, a, U, None)
    kes(a, U - 6)                                              # A.G egilir, ustunden gecer; donup ceker
    S.hits.pop(), S.stops.pop(U, None)
    s = yon(m, U)
    a.k(U - 1, h=60, lean=34, chest=22, neck=-10, rh=(14, -46, 0), lh=(28, -36, 0)), a.k(U + 4, h=60)
    x1 = a.v("x", U) + s * 118
    kes(m, U), m.k(U + 9, "l", x=x1), m.k(U + 9, h=70), in_(m, U + 9, x1, s, 70)
    don(a, U + 12, s), a.k(U + 12, h=78)
    t = dovus(S, U + 14, [(a, m, "kros", "blok", 14), (a, m, "yuksek", "yuz", 17), (a, m, "karin", "karin", 14), (a, m, "aparkat", (110, 210, 26), 15, dict(agir=1, bw=2))])
    gard(a, t + 16, 8)
    S.cek = [(0, dict(x=0, s=1.45)), (30, dict(max=1.7)), (B - 6, dict(max=1.6)), (t - 100 if 0 else U - 30, dict(max=1.45)), (t - 10, dict(max=1.3))]
    return S.son(t + 56)


def cizgiler():
    """Iki dash karsilasir; silahlar son kez; tirpan kirilir."""
    S = Ag({"AG": (260, -1), "MKR": (-260, 1)}, 27, 22)
    a, m = S.hep
    a.gozr = (0xE0, 0xE0, 0x20)
    a.goz = m.goz = lambda t: 1
    a.k(0, **bw.GARD[1][1]), m.k(0, **bw.GARD[0][0])
    p_(a, 8, 10, h=74, lean=26, neck=-12), p_(m, 8, 10, h=74, lean=26, neck=-12)
    t, s = 26, 1
    for n in range(3):                                           # capraz gecisler: ortada tek siyah kare
        S.cubuk(m, t, s * 250, 10, -s), S.cubuk(a, t, -s * 250, 10, s)
        c = cift_(t + 5)
        carp(S, c, (0, -120 - 20 * n), 110, 10, s, bw=1, stop=0)
        for f, d in ((m, -s), (a, s)):
            f.k(t + 10, h=62, lean=30, chest=12, neck=-14), f.k(t + 17, h=80 if n < 2 else 90)
        t += 26 if n < 2 else 20
        s = -s
    S.kesik(t - 20, 9999, m, (-2, -10), (8, 4), KIR, 2.6, "belly")
    # yumruk yumruga
    B = t + 4
    kos(a, B, 95 * (1 if a.v("x", B) > 0 else -1), 5, 62), kos(m, B, 95 * (1 if m.v("x", B) > 0 else -1), 5, 62)
    V = cift_(B + 26)
    S.vur(a, m, V, "kros", "yok", w=9, it=0), S.hits.pop()
    S.vur(m, a, V, "kros", "yok", w=9, it=0), S.hits.pop()
    X = (a.v("x", V) + m.v("x", V)) / 2
    for f in (a, m):
        d = yon(f, V)
        kes(f, V - 8)
        f.k(V - 4, lean=-4, h=84, rh=(-30, -20, 0)), f.k(V, "hit", rh=(77, 0, 0)), f.k(V, x=X - d * 100, lean=18, chest=8, h=86, neck=-8)
        ayak(f, V - 8, V - 1, X - d * 100, d, 32)
        f.touch(V, V + 12, "rh", lambda q, d=d: (X - d * 8, -152, 0), 3)
        f.k(V + 12, lean=22, h=84), f.k(V + 14, x=X - d * 100), f.k(V + 22, x=X - d * 190, lean=-6, h=88), ayak(f, V + 13, V + 23, X - d * 190, d), f.k(V + 30, **GR(f))
    carp(S, V, (X, -152), 150, 16, 1, bw=4, stop=4)
    S.duman(V + 14, X - 60, .35), S.duman(V + 14, X + 60, .35)
    # silahlar yeniden
    T = V + 44
    for f, c, g in ((a, (0x80, 0x80, 0), 1), (m, BLACK, -1)):
        d = yon(f, T)
        p_(f, T - 8, 9, rh=(50, -10, 0))
        S.topla(T - 4, 24, lambda v, f=f: add(f.pose(T + 2)["hr"], (0, 80 - 210 * v, 0)), c, 60, 180, 5 + g)
        f.k(T + 18, "l", var=0), f.k(T + 18.5, "l", var=1), f.k(T + 18, sa=90, sx=50, sy=-10), silahli(f, T + 24, 8)
    t = T + 40
    kos(a, t - 4, a.v("x", t) - (1 if a.v("x", t) > X else -1) * 60, 5, 60)
    t = siper(S, m, a, t + 14, "yan", 12)
    t = siper(S, a, m, t + 20, "ust", 12)
    t = siper(S, a, m, t + 20, "alt", 12)
    t = siper(S, m, a, t + 20, "ust", 8)
    # A.G tam gucle: tirpanin sapi kirilir
    A = t + 12
    S.aura(a, A, A + 60, .36, (0xC0, 0xC0, 0x18))
    K = cift_(t + 40)
    kes(m, K - 9)
    qm = lambda v: v if yon(m, K) > 0 else 180 - v
    m.k(K - 2, sa=qm(12), sx=20, sy=36, iki=1, h=80, lean=0, neck=-8)
    S.sav(a, m, K, "ust", 13, "yok", agir=1), S.savur_iz(a, K, "ust", None, 175)
    S.hits.pop()
    p = m.pose(K)["hr"]
    dd = -yon(m, K)
    S.hits.append((K, p, 130, 16, dd)), S.bw.__setitem__(K, 3), S.stops.__setitem__(K, 3)

    def parca(dr, q, n):
        if q >= K + .2 and not dr.mono:
            u = min(1, (q - K) / 16)
            tr = int(min(254, 255 * smooth(K + 40, K + 60, q)))
            if q > K + 60:
                return
            for g, x_, L in ((1, 150, 0), (-1, 60, 1)):
                c = (p[0] + dd * x_ * u * g, p[1] * (1 - u * u) - 60 * math.sin(math.pi * u) - 5, 0)
                w = math.radians(360 * u * g)
                d_ = (math.cos(w), math.sin(w), 0)
                m0 = len(dr.items)
                if L:
                    dr.seg(add(c, d_, -36), add(c, d_, 36), 6, BLACK)
                else:
                    dr.seg(add(c, d_, -50), add(c, d_, 30), 6, BLACK)
                    Q = lambda s_, o: add(add(c, d_, s_ - 86), (-d_[1], d_[0], 0), o)
                    dr.yol([Q(120, -16), Q(126, 8), Q(124, 36), Q(113, 63), Q(95, 87), Q(70, 106)], (16, 30, 29, 22, 13, 2), BLACK)
                for o in dr.items[m0:]:
                    o.transparency = tr
    S.efk.append(parca)
    S.tepki(m, K, "tepe", dd, 0)
    m.k(K + .1, "l", var=1), m.k(K + .2, "l", var=0), m.k(K + .2, iki=0)
    xm = m.v("x", K)
    m.k(K + 10, x=xm + dd * 90, h=78, lean=20), ayak(m, K + 2, K + 12, xm + dd * 90, -dd), gard(m, K + 30, 10)
    # mizragi yere birakir
    kes(a, K + 14), silahli(a, K + 14, 8)
    Y = K + 40
    a.k(Y - 4, sa=70 if yon(a, Y) > 0 else 110, iki=0), S.sus(a, Y), S.hits.append((*S.hits.pop()[:3], 9, 1)), gard(a, Y + 6, 9)
    S.soz(Y + 12, a, "No more tools.", 44)
    S.cek = [(0, dict(x=0, s=1.15)), (B - 2, dict(max=1.6)), (T - 12, dict(max=1.5)), (K - 16, dict(max=1.6)), (K + 24, dict(max=1.5))]
    return S.son(Y + 64)


def son_yumruk():
    """MKR butun gucunu toplar. Kolu durur. I.G iceride."""
    S = Ag({"MKR": (-170, 1), "AG": (170, -1)}, 28, 21)
    m, a = S.hep
    a.gozr = (0xE0, 0xE0, 0x20)
    a.goz = lambda t: 1
    m.goz = lambda t: 1
    m.k(0, **bw.GARD[0][0]), a.k(0, **bw.GARD[1][0])
    S.aura(m, 6, 118, .36, KIR)
    S.soz(8, m, "ENOUGH!", 40, z=2.2, x=560, y=170)
    e = kos(m, 48, 40, 5, 62)
    # son saldiri dizisi: A.G hepsini karsilar
    t = dovus(S, e - 8, [(m, a, "kros", "blok", 14), (m, a, "karin2", "blok", 13), (m, a, "tersel", "egil", 14, dict(bos=1)), (a, m, "karin", "karin", 13), (a, m, "itme", "karin", 15, dict(it=60))])
    gard(a, t + 14, 7)
    # MKR kolunu geri ceker: yumruk gelmez
    H = t + 28
    kes(m, H - 10)
    m.k(H, rh=(-64, -20, 0), lh=(40, -12, 0), lean=-10, chest=-6, h=84, neck=2), m.k(H + 200, rh=(-64, -20, 0))
    xm = m.v("x", H)
    ayak(m, H - 10, H - 2, xm, 1, 38)
    S.virus(m, lambda q: .46 * smooth(H + 4, H + 46, q), "r", (0xB4, 0xB4, 0x10), 60, 8)
    m.k(H + 8, lean=-2, chest=0), m.k(H + 14, lean=-8, chest=-4)            # vurmak ister, kol gelmez
    m.k(H + 22, neck=2), m.k(H + 32, neck=-28, lean=-8), m.k(H + 60, neck=-28)
    m.k(H + 78, neck=0, lean=-2)
    m.goz = lambda t: 1 - smooth(H + 24, H + 34, t)
    q = S.soz(H + 30, m, "...What?", 36)
    q = S.soz(q + 4, None, "I.G:\nI'M IN.", 58, x=640 - 240, y=180, z=1.9)
    # o yumruk
    a.k(q - 30, neck=-4)
    x0 = a.v("x", q)
    V = cift_(q + 34)
    kes(a, q - 4)
    a.k(q + 14, h=76, lean=-8, chest=-8, neck=10, rh=(-38, -16, 0), lh=(46, -6, 0)), a.k(q + 24, h=74, lean=-9)
    S.aura(a, q + 2, V + 10, .36, (0xC0, 0xC0, 0x18))
    ayak(a, q - 4, q + 8, x0, -1, 32)
    xv = xm + 104
    S.soz(q + 2, a, "Hips. Then arm." if 0 else "This one is hers.", 28, x=60, y=170)
    a.k(V, "hit", rh=(77, 5, 0)), a.k(V, lean=22, chest=10, neck=-10, h=86, x=xv), a.k(q + 25, x=x0)
    a.k(q + 26, lf=(x0 - 32, 0, 0), rf=(x0 + 32, 0, 0)), a.k(V - 4, lf=((x0 + xv) / 2 - 40, -12, 0)), a.k(V - 1, lf=(xv - 44, 0, 0)), a.k(V, rf=(x0 + 32, 0, 0) if x0 - xv < 60 else (xv + 60, 0, 0))
    P = add(m.pose(V)["head"], (22, 2, 0))
    a.touch(V, V + 6, "rh", lambda z: P, 3)
    carp(S, V, P, 220, 26, -1, bw=6, stop=5)
    a.k(V + 30, rh=(77, 5, 0), lean=22, h=86), gard(a, V + 34, 10, **DUR[0])
    kes(m, V), S.firlat(m, V + .5, -1, 620, 170, 30, 60, 1)
    r = random.Random(9)
    DK = [(r.uniform(-9, -1), r.uniform(-1, 7), r.uniform(6, 11), r.uniform(0, 16), r.random() < .3) for _ in range(46)]
    S.efk.append(lambda dr, z, n: [kare(dr, (P[0] + vx * (z - V - g), min(-5, P[1] - vy * (z - V - g) + .28 * (z - V - g) ** 2), 0), b, (0xB4, 0xB4, 0x10) if k else BLACK, min(254, 255 * smooth(V + 36, V + 66, z))) for vx, vy, b, g, k in DK if z >= V + g] and None if V <= z < V + 66 and not dr.mono else None)
    S.cek = [(0, dict(x=0, s=1.45)), (e - 10, dict(max=1.65)), (H - 6, dict(x=(xm + x0) / 2, s=1.65)), (H + 20, dict(x=xm + 20, s=2.175)), (q - 2, dict(x=(xm + x0) / 2, s=1.75)), (V - 8, dict(x=xm + 40, s=1.75)), (V + 1.5, dict(x=xm - 250, s=1.05))]
    return S.son(V + 74)


def karantina():
    """Virus oldurulmez; kapatilir. I.G iceride kalir."""
    S = Ag({"MKR": (90, -1), "AG": (-330, 1), "IG": (3000, 1)}, 29, 21)
    m, a, i = S.hep
    S.hep = [m, a]
    diz_(m, 0, 1, lean=24, chest=18, neck=20, rh=(-4, -70, 0), lh=(24, -60, 0))
    S.virus(m, lambda t: .5, "r", (0xB4, 0xB4, 0x10), 60, 8)
    r = random.Random(3)
    SZ = [(r.uniform(-30, 40), r.uniform(-120, -20), r.uniform(5, 9), r.uniform(0, 260)) for _ in range(34)]
    S.efk.append(lambda dr, t, n: [kare(dr, (90 + x, y - 1.6 * (t - g), 0), b, BLACK, min(254, 255 * (t - g) / 46)) for x, y, b, g in SZ if g <= t < g + 46] and None)
    e = yuru(a, 4, -110, 12, 62)
    t = S.soz(20, m, "You can't kill a virus.", 56)
    m.k(24, neck=20), m.k(34, neck=-14)
    t = S.soz(max(t, e) + 4, a, "I know.", 40)
    # kutu: kenarlari tek tek cizilir
    Q = t + 2
    x0, x1, y1, y0 = 8, 172, 4, -214
    KEN = [((x0, y1), (x0, y0)), ((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1))]
    p_(a, Q - 6, 9, lh=(66, 6, 0), lean=5)
    KU, SO = [9999], [9999]
    olc_ = lambda t: 1 - .93 * smooth(KU[0], KU[0] + 34, t)
    mer = lambda t: (lambda u: (90 + (-46 - 90) * u, -105 - 40 * u, 0))(smooth(KU[0] + 10, KU[0] + 44, t))

    def kutu(dr, t, n):
        k, c = olc_(t), mer(t)
        for j, (p, q) in enumerate(KEN):
            u = max(0, min(1, (t - Q - j * 7) / 7))
            if u > 0:
                P, R = [(c[0] + (z[0] - 90) * k, c[1] + (z[1] + 105) * k, 0) for z in (p, q)]
                dr.seg(P, lerp(P, R, u), max(2.4, 6 * k ** .5), BLACK)
        if t >= KU[0] + 6:
            kare(dr, c, 9 + 40 * (1 - smooth(KU[0] + 6, KU[0] + 34, t)) if t > KU[0] + 14 else 0, BLACK), kare(dr, add(c, (0, 0, 0)), 4 if t > KU[0] + 34 else 0, (0xB4, 0xB4, 0x10))
    S.efk.append(kutu)
    S.pencere(Q + 26, Q + 150, 520, 26, 290, 92, "QUARANTINE", [("MKR.EXE", 16, 56), ("LOCKED", 190, 56)])
    # MKR kalkar, duvari yumruklar
    dogrul(m, Q + 14, 16, lean=6), m.k(Q + 34, neck=-6)
    W_ = Q + 42
    for n in range(2):
        b = cift_(W_ + n * 18)
        m.k(b - 8, lh=(-10, -20, 0), lean=-4), m.k(b, "hit", lh=(62, -4, 0)), m.k(b, lean=14, x=96)
        carp(S, b, (12, -150), 44, 5, -1, stop=1)
    S.soz(W_ + 4, m, "This box won't hold me!", 50)
    m.k(W_ + 30, lh=(56, -10, 0), lean=12)
    u = S.soz(W_ + 58, None, "I.G:\nI will.", 46, x=700, y=250)
    m.k(W_ + 60, lh=(18, -66, 0), lean=2), m.k(W_ + 70, neck=-20)
    p_(a, u - 40, 10, lh=(20, -64, 0), lean=1)
    u = S.soz(u, a, "I.G...", 34)
    u = S.soz(u, None, "I.G:\nGo home. You won.", 52, x=700, y=250)
    KU[0] = u + 2
    S.dagil(m, u, 30, yon_=(-.2, .2)), S.efk.pop(0)
    m0 = S.gizli
    g0 = m.pose(u)
    # govde kutuyla beraber kuculur
    def kuc(dr, t, n):
        if KU[0] - 2 <= t < KU[0] + 14:
            k, c = olc_(t), mer(t)
            f = lambda p: (c[0] + (p[0] - 90) * k, c[1] + (p[1] + 105) * k, 0)
            for A, B, w, _ in UZUV:
                dr.seg(f(g0[A]), add(f(g0[B]), (.01, 0, 0)), w * 2 * k, BLACK)
    S.efk.insert(0, kuc)
    p_(a, u + 20, 14, lh=(60, -28, 0), neck=8), a.k(u + 90, lh=(60, -28, 0), neck=8)
    E = KU[0] + 46
    a.k(E + 4, lh=(48, -22, 0), neck=16), a.k(E + 40, lh=(48, -22, 0), neck=16)
    el = lambda t: add(a.pose(t)["hl"], (2, -16, 0))
    eski = mer
    son_ = eski(9999)
    mer = lambda t: lerp(eski(t), el(t), smooth(E - 14, E, t))
    S.cek = [(0, dict(x=-90, s=1.5)), (Q + 20, dict(x=20, s=1.75)), (u + 14, dict(x=-20, s=1.75)), (E + 2, dict(x=-90, s=2.175))]
    return S.son(E + 48)


def bitis():
    """A.G mizragi diker; TK insan halini alir. Sonra karanlikta iki kare."""
    S = Ag({"AG": (-60, 1), "TK": (90, -1)}, 30, 21)
    a, k = S.hep
    MX, KD = 34, 60
    S.gizli.append((k, 0, KD + 40))
    a.k(0, var=1, iki=0, sa=90, sx=44, sy=-34, neck=10)
    MX = a.pose(0)["hr"][0]
    a.k(14, sy=-34), a.k(24, sy=-20), a.k(30, "hit", sy=-56), a.k(30, lean=10, h=90)
    carp(S, 30, (MX, 0), 40, 5, stop=1)
    a.k(38, "l", var=1), a.k(38.5, "l", var=0)
    Y0 = a.pose(34)["hr"][1]
    S.arka_.append(lambda dr, t, n: dr.silah("g", (MX, Y0, 0), (0, -1, 0), 1) if 38.5 <= t < KD else None)
    p_(a, 40, 12, h=97, lean=1, rh=(-17, -66, 0), neck=6)
    # mizrak karelere ayrilir, kareler TK olur
    c = (0x80, 0x80, 0)
    R = k.pose(0)
    r = random.Random(8)
    HD = sorted({q for A, B, w, _ in UZUV for q in hucre(R[A], R[B], w * .85, 11)})
    r.shuffle(HD)
    KY = [((MX + r.uniform(-5, 5), Y0 + 84 - 222 * n / len(HD), 0), (*q, 0), r.uniform(0, 12)) for n, q in enumerate(HD)]
    S.efk.append(lambda dr, t, n: [kare(dr, (lambda u: add(lerp(p, q, u), (0, -40 * math.sin(math.pi * u), 0)))(smooth(KD + g, KD + g + 26, t)), 8 + 3 * smooth(KD, KD + 36, t), c) for p, q, g in KY] and None if KD <= t < KD + 40 else None)
    k.k(KD + 40, neck=14), k.k(KD + 54, neck=0)
    t = S.soz(KD + 58, k, "Where is she?", 42)
    a.k(t - 30, neck=6), a.k(t - 20, neck=1), a.k(t - 6, neck=18), a.k(t - 6, lh=(17, -68, 0))
    t = S.soz(t + 2, a, "She stayed. To hold the door.", 60)
    a.k(t - 10, neck=18), a.k(t + 10, neck=2)
    k.k(t - 24, neck=0), k.k(t - 10, neck=22), k.k(t + 16, neck=22), k.k(t + 28, neck=0)
    t = S.soz(t + 12, k, "Then we guard it.", 50)
    # yan yana donup yururler
    a.k(t, neck=2)
    don(a, t + 4, -1), dur_(a, t + 4, 8)
    yuru(a, t + 16, -520, 12, 62), yuru(k, t + 12, -400, 12, 62)
    K = t + 100
    S.gizli += [(a, K, 9999), (k, K, 9999)]
    S.koyu = lambda q: S_ if q >= K else None
    yan = lambda q, f: int((q - K) / f) % 2 == 0
    S.efk.append(lambda dr, q, n: (kare(dr, (-40, -140, 0), 13, BEYAZ if yan(q, 9) else (0x50, 0x50, 0x50)), kare(dr, (-16, -140, 0), 13, (0xB4, 0xB4, 0x10)) if q > K + 22 else None) and None if q >= K else None)
    S.soz(K + 34, None, "MKR:\nWell, well...", 64, x=700, y=400)
    S.cek = [(0, dict(x=10, s=1.9)), (t + 2, dict(x=-60, s=1.35)), (K, dict(x=0, s=2.0))]
    return S.son(K + 116)


def kacis():
    """MKR karantinadan kacar. Son kare acik uc: A.G mizrakla ayakta, sag taraf bos."""
    S = Ag({"AG": (-70, 1), "TK": (150, -1), "MKR": (330, -1)}, 38, 21)
    a, k, m = S.hep
    BX, YES, TKC = 20, (0xB4, 0xB4, 0x10), (0x80, 0x80, 0)
    # A.G kutuyu yere birakip kalkar
    diz_(a, 0, 1, x=-40, lean=20, chest=16, neck=16, lh=(52, -58, 0), rh=(-2, -70, 0)), a.k(12, lh=(52, -58, 0)), a.k(20, lh=(28, -58, 0))
    dogrul(a, 22, 18)
    t = S.soz(28, a, "It's over.", 42)
    t = S.soz(t, k, "Is it?", 34)
    k.k(t - 30, neck=1), k.k(t - 18, neck=18)
    V1 = cift_(t + 2)                                           # kutu iki kez icten vurulur
    V2, AC = V1 + 26, V1 + 52
    a.k(t - 12, neck=1), a.k(V1 + 5, neck=18)
    zip_ = lambda q, v, h: h * math.sin(math.pi * (q - v) / 8) if v <= q < v + 8 else 0
    W2, H2 = 24, 46

    def kutu(dr, t, n):
        y = -zip_(t, V1, 9) - zip_(t, V2, 18)
        g = math.radians(-9 * math.sin(math.pi * min(1, max(0, (t - V2) / 8))))
        P = lambda u, v: (BX + u * math.cos(g) - v * math.sin(g), 4 + y + u * math.sin(g) + v * math.cos(g), 0)
        for p, q in (((-W2, 0), (-W2, -H2)), ((-W2, -H2), (W2, -H2)), ((-W2, 0), (W2, 0))):
            dr.seg(P(*p), P(*q), 4.5, BLACK)
        u = smooth(AC, AC + 7, t)                               # sag kenar kapak gibi disari duser
        w = math.radians(90 * u ** 1.5)
        dr.seg(P(W2, 0), P(W2 + H2 * math.sin(w), -H2 * math.cos(w)), 4.5, BLACK)
        if t < AC + 6:
            kare(dr, P(-6, -15), 19, BLACK)
        if t < AL:
            kare(dr, P(-12, -36), 9, YES)
    AL = 9999
    S.arka_.append(kutu)
    carp(S, V1, (BX, -30), 40, 4, stop=0), carp(S, V2, (BX, -30), 60, 7, stop=0), carp(S, AC + 6, (BX + 60, 0), 40, 5, stop=0)
    S.pencere(V2 + 4, AC + 90, 540, 24, 290, 92, "QUARANTINE", [("MKR.EXE", 16, 56), (lambda q: "LOCKED" if q < AC + 4 else "EMPTY", 200, 56)])
    # ikisi geri cekilir
    for f, s in ((a, 1), (k, -1)):
        x = f.v("x", V2)
        kes(f, V2 + 2), f.k(V2 + 12, x=x - s * 44, lean=-4, neck=12, rh=(-10, -56, 0), lh=(34, -40, 0)), ayak(f, V2 + 2, V2 + 13, x - s * 44, s)
    # kareler yerden kayip ileride MKR olur
    MX = 400
    koy(m, 1, MX, -1)
    dur_(m, 2, 1)
    R = m.pose(AC)
    r = random.Random(4)
    H = sorted({q for A, B, w, _ in UZUV for q in hucre(R[A], R[B], w * .85, 11)}, key=lambda p: -p[1] + r.uniform(0, 40))
    N = len(H)
    KY = [(AC + 5 + 34 * i / N, p) for i, p in enumerate(H)]
    M0 = AC + 5 + 34 + 34

    def ak(dr, t, n):
        if AC + 5 <= t < M0:
            for q0, p in KY:
                u = (t - q0) / 34
                if u <= 0:
                    continue
                if u < .62:                                     # yerden seke seke
                    v = u / .62
                    x = BX + 30 + (p[0] - BX - 30) * v
                    y = -7 - 26 * abs(math.sin(math.pi * v * 2.5)) * (1 - v)
                else:                                           # ayaktan basa dogru yukselir
                    v = smooth(.62, 1, u)
                    x, y = p[0], -7 + (p[1] + 7) * v
                kare(dr, (x, y, 0), 10.5, BLACK)
    S.efk.append(ak)
    S.gizli.append((m, 0, M0 - 1))
    # TK kenara cekilir, A.G one gecer
    kes(k, AC + 10), k.k(AC + 20, neck=2), don(k, AC + 24, 1), gard(k, AC + 24, 9)
    a.k(AC + 12, neck=0)
    t = S.soz(M0 + 2, m, "Every box has a bug.", 52)
    # once TK dalar; MKR karsilar
    VT = cift_(M0 + 30)
    kos(k, VT - 18, MX - 150, 5, 62)
    S.vur(k, m, VT, "kros", "egil", w=9, bos=1)
    L = dovus(S, VT + 1, [(m, k, "aparkat", (-100, 120, 20), 16, dict(agir=1, bw=1))])
    kes(k, L), S.firlat(k, L + .5, -1, 130, 120, 20, 0)
    dur_(m, L + 14, 8)
    e = kos(a, L + 14, MX - 128, 5, 62)
    V = cift_(e + 4)
    S.vur(a, m, V, "kros", "geri", w=9, bos=1)
    t = dovus(S, V + 2, [(a, m, "yuksek", "egil", 19, dict(bos=1)), (m, a, "itme", "karin", 18, dict(it=60, agir=1))])
    kes(a, t + 14), diz_(a, t + 14, 10, lean=16), dur_(m, t + 13, 9)
    u = S.soz(t + 18, m, "Next time, I won't come alone.", 62)
    dogrul(a, u - 26, 16, **bw.GARD[1][0])
    # kacar
    don(m, u - 4, 1), p_(m, u - 2, 8, h=78, lean=24, neck=-10)
    D = u + 10
    S.cubuk(m, D, 1500, 14), S.gizli.append((m, D, 9999))
    kos(a, D + 4, a.v("x", D) + 190, 5, 62)
    z = D + 4 + 24
    S.kalk(k, D + 12, "otur")
    dur_(a, z, 9, lean=6, rh=(-6, -60, 0), lh=(34, -48, 0))
    S.soz(z + 2, a, "MKR!..", 34)
    # kutuda kalan kare: I.G
    G = z + 44
    don(a, G - 4, -1), dur_(a, G - 4, 8)
    KS = G + 4                                                  # yakin cekim
    xk = BX + 78
    kes(a, KS), a.k(KS - .1, "l", x=a.v("x", KS)), koy(a, KS, xk, -1), diz_(a, KS + 1, 10, lean=22, chest=18, neck=18, lh=(38, -62, 0))
    AL = KS + 34
    el = lambda q: add(a.pose(q)["hl"], (-2, -15, 0))
    S.efk.append(lambda dr, q, n: kare(dr, (lambda v: add(lerp((BX - 12, -32, 0), el(q), v), (0, -34 * math.sin(math.pi * v), 0)))(smooth(AL, AL + 12, q)), 10, YES) if AL <= q < SN else None)
    SN = AL + 72
    a.k(AL + 12, lh=(38, -62, 0)), a.k(AL + 24, lh=(44, -24, 0), neck=8, lean=10), a.k(SN - 6, lh=(44, -24, 0)), a.k(SN, lh=(38, -20, 0))
    S.soz(AL + 14, None, "I.G:\nCatch him.", 48, x=250, y=250)
    # TK mizraga doner
    T = SN + 4
    kes(k, KS), koy(k, KS, 400, -1), k.k(KS, "l", air=0, pitch=0), dur_(k, KS + .1, 1, x=400)
    a.k(T - .1, "l", x=a.v("x", T - 1)), dogrul(a, T, 16), don(a, T + 18, 1)
    xa = a.v("x", T + 20)
    yuru(k, T - 2, xa + 150, 11, 62)
    e = max(T + 24, T - 2 + 11 * round((400 - xa - 150) / 62))
    t = S.soz(e - 14, k, "Then take me.", 44)
    p_(a, t - 16, 10, rh=(46, -34, 0))
    Q = t - 2
    P = k.pose(Q)
    HD = sorted({q for A, B, w, _ in UZUV for q in hucre(P[A], P[B], w * .85, 11)}, key=lambda p: p[1])
    S.gizli.append((k, Q, 9999))
    ho = a.pose(Q + 30)["hr"]
    YL = [((*q, 0), (ho[0] + r.uniform(-5, 5), ho[1] - 138 + 222 * i / len(HD), 0), r.uniform(0, 10)) for i, q in enumerate(HD)]
    S.efk.append(lambda dr, q, n: [kare(dr, (lambda v: add(lerp(p, g, v), (0, -30 * math.sin(math.pi * v), 0)))(smooth(Q + d, Q + d + 22, q)), 11 - 3 * smooth(Q, Q + 32, q), TKC) for p, g, d in YL] and None if Q <= q < Q + 33 else None)
    a.k(Q + 32.9, "l", var=0), a.k(Q + 33, "l", var=1), a.k(Q + 33, sa=90, sx=46, sy=-34, iki=0), a.k(Q + 40, sa=90, sx=46, sy=-34)
    a.k(Q + 50, sa=118, sx=16, sy=-10, lean=-4), silahli(a, Q + 52, 10)
    S.soz(Q + 56, a, "Run, MKR.", 44)
    F = Q + 108
    S.cek = [(0, dict(x=30, s=1.9)), (V2 - 4, dict(x=60, s=1.75)), (AC + 14, dict(x=190, s=1.4)), (D - 14, dict(x=330, s=1.3)), (KS, dict(x=xk - 30, s=2.175)), (T, dict(x=xa + 90, s=1.7)), (Q + 34, dict(x=xa + 150, s=1.6))]
    return S.son(F)
