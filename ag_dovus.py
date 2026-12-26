"""AG vs MKR – dovus sahneleri (1): yumruklar, ofke, silahlar, kol, birakis, kirilma, teklif."""
from ag_motor import *  # noqa: F401,F403


def yumruk():
    """Ilk gercek yumruklasma. Ikisi de yer, ikisi de vurur; MKR agir basar."""
    S = Ag({"MKR": (-170, 1), "AG": (170, -1)}, 9, 22)
    m, a = S.hep
    S.kesik(0, 9999, a)
    dur_(m, 0, 1), a.k(0, **bw.GARD[1][0])
    S.soz(4, m, "So. She left something behind.", 58)
    p_(m, 44, 10, **bw.GARD[0][1])
    kos(m, 66, -60, 5, 60), kos(a, 66, 60, 5, 60)
    t = dovus(S, 74, [(a, m, "jab", "blok", 12), (a, m, "kros", "blok", 12), (m, a, "karin", "karin", 15), (m, a, "dirsek", "yuz", 13), (a, m, "yuksek", "egil", 17, dict(bos=1)),
                      (m, a, "alcak", "but", 16), (m, a, "kros", "yuz", 14, dict(it=60))])
    gard(a, t + 14, 7), dur_(m, t + 13, 8)
    # nefes: karsilikli iki adim
    B = t + 40
    kos(a, B - 6, m.v("x", B) + 150, 5, 60)
    t = dovus(S, B, [(a, m, "itme", "blok", 16), (a, m, "kros", "yuz", 14), (a, m, "karin", "karin", 13), (a, m, "aparkat", "yuz", 14, dict(it=26)), (m, a, "jab", "blok", 17),
                     (m, a, "diz", "karin", 14), (m, a, "tersel", "yuz", 14, dict(it=70, agir=1))])
    # A.G ucan tekme
    gard(a, t + 14, 7), gard(m, t + 12, 7)
    U = cift_(t + 50)
    ucan(S, a, m, U, (170, 120, 20), 1)
    e = U + 34
    gard(a, U + 24, 8)
    k = S.kalk(m, U + 40, "takla")
    dur_(m, k, 8)
    t = S.soz(k + 4, m, "Good. More.", 40)
    S.cek = [(0, dict(x=0, s=1.6)), (62, dict(max=1.75)), (B - 12, dict(max=1.75)), (U - 22, dict(max=1.45)), (k + 2, dict(max=1.7))]
    return S.son(t + 6)


def ofke():
    """Anidan sonra: A.G ofkeyle dalar; MKR bacagini yakalar, savurur; bogaz bogaza."""
    S = Ag({"AG": (190, -1), "MKR": (-120, 1)}, 10, 22)
    a, m = S.hep
    S.kesik(0, 9999, a)
    a.k(0, neck=22, lh=(14, -66, 0)), dur_(m, 0, 1)
    p_(a, 14, 10, rh=(-14, -54, 0), lh=(20, -50, 0)), a.k(30, neck=22)
    S.soz(10, a, "She trusted you.", 46)
    a.k(44, neck=-2)
    S.soz(56, m, "And you will too.", 42)
    kos(a, 92, -4, 4, 74)
    t = dovus(S, 100, [(a, m, "kros", "blok", 12, dict(it=40)), (a, m, "kroki", "blok", 12, dict(it=40)), (a, m, "diz", "karin", 13), (a, m, "dirsek", "yuz", 12), (a, m, "kros", "yuz", 13), (a, m, "itme", "karin", 15, dict(it=80, agir=1))])
    # yuksek tekme: MKR bacagi yakalar
    Y = cift_(t + 34)
    gard(m, t + 14, 7)
    S.vur(a, m, Y, "yuksek", "yok", w=12, it=0)
    P = a.pose(Y)["fr"]
    s = yon(a, Y)
    kes(m, Y - 4), m.k(Y, h=90, lean=2, neck=0)
    for h in ("rh", "lh"):
        m.touch(Y, Y + 20, h, lambda q, k=-6 if h == "rh" else 8: add(a.pose(q)["fr"], (s * k, 4, 0)), 3)
    kes(a, Y), a.touch(Y, Y + 20, "rf", lambda q: add(P, (s * 20 * smooth(Y + 6, Y + 18, q), 22 * smooth(Y + 6, Y + 18, q), 0)), 2)
    a.k(Y + 8, neck=4, rh=(-30, -30, 0), lh=(30, -30, 0)), a.k(Y + 18, lean=-24, x=a.v("x", Y) + s * 6)
    S.soz(Y + 3, m, "Angry.", 26)
    m.k(Y + 16, lean=-10, chest=-4), m.k(Y + 22, "hit", lean=30), m.k(Y + 22, h=80, rh=(60, 0, 0), lh=(62, 8, 0))
    L = S.firlat(a, Y + 22, -s, 250, 170, 24, 40, 1)
    carp(S, cift_(Y + 22), P, 40, 5, -s, stop=0)
    dur_(m, Y + 34, 9)
    k = S.kalk(a, L + 12, "otur")
    # MKR yurur, bogazindan tutar
    d = yon(m, k)
    X = a.v("x", k)
    e = yuru(m, L + 6, X - d * 84, 9, 66)
    e = max(e, k)
    gard(a, k - 2, 6)
    G = cift_(e + 8)
    boy = lambda q: add(a.pose(q)["chest"], (-d * 7, -12, 0))
    p_(m, G - 7, 7, rh=(70, 14, 0), lean=8, neck=-4)
    m.touch(G, G + 58, "rh", boy, 4)
    carp(S, G, boy(G), 30, 4, d, stop=1)
    kes(a, G), a.k(G + 4, neck=-18, lean=-4), a.k(G + 8, rh=(30, 0, 0), lh=(34, 6, 0))
    a.k(G + 10, "l", air=0), a.k(G + 11, "l", air=1, ra=(-8, -92, 0), la=(10, -92, 0)), a.k(G + 24, h=112, lean=-2, ra=(-10, -96, 0), la=(8, -97, 0)), m.k(G + 24, h=97, lean=-4, chest=-2)
    a.k(G + 52, h=112)
    S.soz(G + 14, m, "Do you know how she died?", 46)
    # A.G iki ayagiyla iter, ayrilir
    V = cift_(G + 62)
    a.k(V - 8, ra=(30, -44, 0), la=(36, -40, 0), lean=10), a.k(V, "hit", ra=(64, -50, 0), la=(66, -44, 0)), a.k(V, lean=-20)
    m.touch(V - 4, V - 3.9, "rh", boy, 3)
    carp(S, V, add(m.pose(V)["belly"], (d * 10, 0, 0)), 60, 9, -d, stop=2)
    S.tepki(m, V, "karin", -d, 80)
    x1 = a.v("x", V) + d * 90
    yay(a, V, V + 12, x1, 70, 120), in_(a, V + 12, x1, -d, 70)
    m.k(V + 26, h=80), dur_(m, V + 34, 10)
    S.cek = [(0, dict(x=30, s=1.75)), (88, dict(max=1.7)), (Y - 14, dict(max=1.55)), (L + 14, dict(max=1.45)), (G - 10, dict(max=2.0)), (V - 2, dict(max=1.6))]
    return S.son(V + 52)


def cek():
    """Silahlar ortaya cikar."""
    S = Ag({"AG": (-190, 1), "MKR": (190, -1)}, 11, 23)
    a, m = S.hep
    S.kesik(0, 9999, a)
    a.k(0, neck=16), dur_(m, 0, 1)
    t = S.soz(6, a, "She gave me her sister.", 52)
    H = 40
    p_(a, H, 12, rh=(58, 10, 0), neck=-4)
    a.k(H + 30, rh=(58, 10, 0))
    el = lambda q: a.pose(q)["hr"]
    S.topla(H + 10, 26, lambda v: add(el(H + 20), (0, 84 - 222 * v, 0)), (0x80, 0x80, 0), 70, 200)
    T = H + 34
    a.k(T, "l", var=0), a.k(T + .5, "l", var=1), a.k(T, sa=90, sx=58, sy=10), a.k(T + 8, sa=90, sx=58, sy=10)
    a.k(T + 14, sa=130, sx=30, sy=10), a.k(T + 22, "hit", sa=30, sx=44, sy=-16), a.k(T + 22, h=88, lean=12, neck=-6), a.k(T + 24, iki=1)
    silahli(a, T + 32, 8)
    S.savur_iz(a, T + 22, "ust"), carp(S, cift_(T + 22), (0, 0), 0, 4, stop=0)
    t = S.soz(T + 34, m, "The spear. I killed her too.", 60)
    p_(m, t - 24, 10, rh=(44, -30, 0)), m.k(t, rh=(44, -30, 0))
    Z = t + 2
    S.topla(Z - 12, 26, lambda v: add(m.pose(Z)["hr"], (0, 76 - 190 * v, 0)), BLACK, 70, 200, 7)
    m.k(Z + 12, "l", var=0), m.k(Z + 12.5, "l", var=1), m.k(Z + 12, sa=90, sx=44, sy=-30), m.k(Z + 24, sa=90, sx=44, sy=-30)
    m.k(Z + 30, sa=60, sx=20, sy=-10), m.k(Z + 40, sa=128, sx=26, sy=-40, lean=8, h=92)
    m.k(Z + 40, iki=1)
    S.soz(Z + 20, m, "Scythe of MidKnight.", 50)
    m.k(Z + 74, sa=128)
    S.cek = [(0, dict(x=-150, s=2.0)), (T + 32, dict(x=0, s=1.5)), (Z + 14, dict(x=140, s=1.9)), (Z + 62, dict(x=0, s=1.45))]
    return S.son(Z + 84)


def duello():
    """Tirpan - mizrak: birbirini tartma, siperler, ilk kan."""
    S = Ag({"AG": (-240, 1), "MKR": (240, -1)}, 12, 22)
    a, m = S.hep
    S.kesik(0, 9999, a)
    silahli(a, 0), silahli(m, 0, sa=128)
    yuru(a, 6, -116, 10, 62, sa=56), yuru(m, 6, 116, 10, 62, sa=124)
    silahli(a, 26, 6), silahli(m, 26, 6)
    t = 48
    S.tokus(t, "ust", "yan")
    t = siper(S, m, a, t + 28, "ust")
    t = siper(S, m, a, t + 24, "yan")
    t = siper(S, a, m, t + 24, "alt")
    # MKR supurur, A.G ustunden sicrar
    J = cift_(t + 28)
    s = yon(m, J)
    keser(S, m, a, J, "alt", "yok", bos=1)
    kes(a, J - 9)
    x = a.v("x", J)
    a.k(J - 6, h=66, lean=20), a.k(J - 5, "l", air=0), a.k(J - 4, "l", air=1, ra=(-14, -80, 0), la=(16, -78, 0)), a.k(J + 1, h=142, ra=(14, -46, 0), la=(24, -40, 0), lean=14), a.k(J + 1, sa=150 if s < 0 else 30, sx=10, sy=30)
    a.k(J - 4, x=x), a.k(J + 9, x=x - s * 30), in_(a, J + 9, x - s * 30, -s, 70)
    # inerken yukaridan indirir
    t = siper(S, a, m, J + 26, "ust", 34)
    t = siper(S, a, m, t + 20, "yan", 26)
    t = cift_(t + 24)
    keser(S, a, m, t, "alt", "karin", it=70)
    S.kesik(t, 9999, m, (-2, -10), (8, 4), KIR, 2.6, "belly")
    # ayrilirlar; MKR yarasina bakar
    silahli(m, t + 16, 9), m.k(t + 34, neck=22), m.k(t + 58, neck=22), m.k(t + 68, neck=-4)
    silahli(a, t + 14, 8)
    q = S.soz(t + 30, m, "You cut like her.", 46)
    # MKR tirpani cevirir: iki tam tur, sonra uc agir savurma
    A = q + 2
    sg = 1 if yon(m, A) > 0 else -1
    b = m.v("sa", A)
    kes(m, A), m.k(A + 6, sx=34, sy=-10, iki=0), m.k(A + 2, "l", sa=b), m.k(A + 28, "l", sa=b - sg * 720), m.k(A + 28.01, "l", sa=b), m.k(A + 34, iki=1, sx=26, sy=-34)
    e = kos(m, A + 30, a.v("x", A) + (240 if sg < 0 else -240), 5, 60)
    t = siper(S, m, a, cift_(max(e, A + 40) + 10), "ust", 40)
    t = siper(S, m, a, t + 24, "yan", 40)
    # tirpanin kancasi mizragi cekip acar, tekme
    K = cift_(t + 26)
    t = siper(S, m, a, K, "yan", 0)
    kes(a, K + 3), a.k(K + 9, lean=26, x=a.v("x", K) + yon(a, K) * 36, sa=20 if yon(a, K) > 0 else 160, sx=54, sy=-20)
    m.k(K + 9, lean=-10, sx=10, sy=-20)
    V = K + 18
    S.vur(m, a, V, "itme", "karin", w=8, it=110, agir=1)
    a.k(V + 16, h=74, lean=26, neck=10), silahli(a, V + 30, 10), silahli(m, V + 16, 8)
    S.cek = [(0, dict(x=0, s=1.4)), (40, dict(max=1.5)), (J - 14, dict(max=1.45)), (t - 140 if 0 else q - 22, dict(max=1.55)), (A + 30, dict(max=1.4)), (V + 14, dict(max=1.4))]
    return S.son(V + 54)


def kol():
    """A.G tirpanli kolu keser. Kol yeniden buyur."""
    S = Ag({"AG": (-230, 1), "MKR": (230, -1)}, 13, 22)
    a, m = S.hep
    S.kesik(0, 9999, a), S.kesik(0, 9999, m, (-2, -10), (8, 4), KIR, 2.6, "belly")
    silahli(a, 0), silahli(m, 0)
    e = kos(m, 8, 10, 5, 60)
    kos(a, 14, -190, 5, 60)
    t = siper(S, m, a, cift_(e + 12), "ust", 22)
    t = siper(S, a, m, t + 24, "yan", 20)
    t = siper(S, a, m, t + 22, "ust", 20)
    # MKR genis savurur; A.G altindan kayar
    V = cift_(t + 34)
    keser(S, m, a, V, "yan", "yok", w=12, bos=1)
    xa, xm = a.v("x", V - 10), m.v("x", V)
    s = 1 if xm > xa else -1
    kes(a, V - 10), a.k(V - 6, h=70, lean=20), a.k(V - 1, h=44, lean=-34, chest=-6, neck=24, sa=170 if s > 0 else 10, sx=0, sy=-10)
    ayak(a, V - 9, V - 4, xa + s * 30, s, 34)
    x1 = xm + s * 110
    a.k(V - 5, "l", air=0), a.k(V - 4, "l", air=1, ra=(30, -30, 0), la=(78, -36, 0)), a.k(V - 4, "l", x=xa + s * 36), a.k(V + 8, "l", x=x1)
    a.k(V + 8, h=46), a.k(V + 9, h=50)
    S.iz_toz(V + 2, xa + s * 60, s, .2)
    # arkasinda donup keser
    C = cift_(V + 22)
    a.k(V + 9, "l", rf=(x1 - s * 30, 0, 0), lf=(x1 + s * 36, 0, 0)), a.k(V + 9.5, "l", air=0)
    don(a, V + 13, -s)
    qa = lambda v: v if s < 0 else 180 - v
    a.k(V + 15, h=78, sa=qa(150), sx=-20, sy=-20, lean=-4, chest=-4, neck=6), a.k(C, "hit", sa=qa(20)), a.k(C, sx=50, sy=4, lean=16, chest=10, h=88, x=x1 - s * 6), a.k(C + 5, sa=qa(-30), sx=36, sy=-30)
    S.savur_iz(a, C, "ust")
    kes(m, C)
    om = m.pose(C)["er"]
    carp(S, C, om, 90, 12, -s, bw=2, stop=3)
    m.kolsuz.append((C, C + 118, "r"))
    M = m.pose(C)
    m.k(C + .1, "l", var=1), m.k(C + .2, "l", var=0), m.k(C + .1, iki=0)

    def kopan(dr, t, n):
        """Kesilen kol tirpanla beraber duser, orada kalir."""
        if t >= C and not dr.mono and t < C + 420:
            u = min(1, (t - C) / 14)
            tr = min(254, 255 * smooth(C + 96, C + 116, t))
            if t > C + 116:
                return
            o = (om[0] - s * 60 * u, om[1] * (1 - u) - 120 * math.sin(math.pi * u) * .8 - 6 * u, 0)
            g = math.radians(180 * u)
            d = (math.cos(g) * -s, math.sin(g), 0)
            m0 = len(dr.items)
            dr.seg(add(o, d, -22), add(o, d, 22), 14, BLACK)
            dr.silah("t", add(o, d, 22), (d[0], d[1], 0), 1)
            for i in dr.items[m0:]:
                i.transparency = int(tr)
    S.efk.append(kopan)
    r = random.Random(4)
    DM = [(r.uniform(-1, 1) * 3 - s, r.uniform(3, 8), r.uniform(5, 9)) for _ in range(12)]
    S.efk.append(lambda dr, t, n: [kare(dr, (om[0] + vx * (t - C), min(-4, om[1] - vy * (t - C) + .55 * (t - C) ** 2), 0), b, BLACK, min(254, 255 * smooth(C + 24, C + 60, t))) for vx, vy, b in DM] and None if C <= t < C + 60 else None)
    m.k(C + 4, lean=22, chest=16, neck=14, h=84, lh=(10, -30, 0), x=xm + 0), m.k(C + 12, lh=(4, -14, 0), h=80), m.k(C + 40, lh=(4, -14, 0), h=80, lean=22)
    silahli(a, C + 12, 11, x=x1 + s * 96), ayak(a, C + 12, C + 24, x1 + s * 96, -s, 30)
    S.soz(C + 26, a, "She told me where to cut.", 54)
    # sessizlik; MKR doner, kol karelerden buyur
    don(m, C + 62, s), m.k(C + 72, h=96, lean=0, chest=0, neck=0, lh=(18, -66, 0)), ayak(m, C + 62, C + 72, xm, s)
    S.soz(C + 78, m, "Did she tell you it grows back?", 58)
    m.k(C + 70, "l", rh=(56, 6, 0)), m.k(C + 130, rh=(56, 6, 0)), m.k(C + 122, rh=(56, 6, 0))
    yol = lambda v: (lambda R: lerp(R["chest"], R["er"], v * 2) if v < .5 else lerp(R["er"], R["hr"], v * 2 - 1))(m.pose(C + 118))
    S.topla(C + 86, 36, yol, BLACK, 60, 150, 9)
    for q in range(3):                                          # parmaklarini acip kapar: yumruk
        pass
    m.k(C + 136, rh=(30, 0, 0)), m.k(C + 144, rh=(-12, -70, 0))
    S.cek = [(0, dict(max=1.5)), (V - 14, dict(max=1.5)), (C + 12, dict(max=1.7)), (C + 74, dict(kim=[m], max=2.2))]
    return S.son(C + 150)


def birak():
    """MKR tirpani birakir: artik ciddi. Ciplak elle A.G'yi ezer."""
    S = Ag({"MKR": (-190, 1), "AG": (180, -1)}, 14, 22.5)
    m, a = S.hep
    S.kesik(0, 9999, a)
    m.k(0, var=1, sa=70, sx=26, sy=-34), silahli(a, 0)
    S.soz(4, m, "Enough playing.", 42)
    S.sus(m, 30), S.hits.append((*S.hits.pop()[:3], 9, 1)), m.k(30.5, "l", iki=0)
    dur_(m, 36, 9), m.k(52, neck=1), m.k(58, neck=16), m.k(66, neck=-6)
    m.goz = lambda t: smooth(60, 68, t)
    # dash: kullanicinin cizgileri
    D = 78
    S.cubuk(m, D, 84, 8)
    kes(a, D + 4), a.k(D + 9, lean=-8, sa=100)
    t = dovus(S, D + 4, [(m, a, "karin2", "karin", 10, dict(w=5)), (m, a, "dirsek", "yuz", 13), (m, a, "kros", "yuz", 13), (m, a, "diz", "karin", 14), (m, a, "tersel", "yuz", 14, dict(it=70, agir=1, bw=1))])
    # A.G mizrakla karsilik verir: MKR sapindan ciplak elle tutar
    silahli(a, t + 14, 8)
    V = cift_(t + 46)
    dur_(m, t + 14, 8)
    kes(a, V - 14)
    s = yon(a, V)
    xm = m.v("x", V)
    a.k(V - 6, sa=0 if s > 0 else 180, sx=-20, sy=-14, lean=-10, h=84, iki=1), a.k(V, "hit", sx=52, sy=-4), a.k(V, x=xm - s * 200, lean=22, h=84), ayak(a, V - 13, V - 1, xm - s * 200, s, 36)
    uc_ = lambda q: a.uc(q, 92)
    m.touch(V, V + 40, "lh", uc_, 3)
    kes(m, V - 5), m.k(V - 1, lean=-4, h=94, x=xm), m.k(V + 38, lean=-4)
    carp(S, V, uc_(V), 40, 6, s, stop=2)
    a.k(V + 12, lean=28, h=80), a.k(V + 22, lean=24), a.k(V + 38, lean=28)
    S.soz(V + 8, m, "This is what killed her?", 44)
    # ceker, yumruklar; mizrak elinden cikar
    W_ = cift_(V + 54)
    a.k(V + 46, x=xm - s * 124, lean=16, h=90), ayak(a, V + 40, V + 47, xm - s * 124, s)
    m.k(V + 40, lh=(60, -10, 0)), m.k(V + 46, lh=(10, -20, 0))
    a.k(V + 45, "l", var=1)
    S.vur(m, a, W_, "kros", (230, 130, 22), w=9, agir=1)
    S.bw[W_] = 2
    dur_(m, W_ + 14, 9)
    L = W_ + 40
    k = S.kalk(a, L, "diz")
    gard(a, k, 7)
    # ikinci dalga: A.G yumrukla dener, hepsi bosa ya da karsiliga gider
    B = k + 14
    e = kos(a, B, m.v("x", B) - yon(m, B) * -128, 5, 60)
    t = dovus(S, e - 6, [(a, m, "kros", "egil", 14, dict(bos=1)), (m, a, "karin", "karin", 13), (a, m, "kroki", "blok", 15), (m, a, "kafa", "yuz", 14), (m, a, "alcak", "but", 13), (m, a, "aparkat", (120, 230, 26), 15, dict(agir=1, bw=2))])
    dur_(m, t + 20, 9)
    S.cek = [(0, dict(x=-20, s=1.6)), (D - 6, dict(max=1.6)), (V - 16, dict(max=1.7)), (W_ - 6, dict(max=1.35)), (B, dict(max=1.55)), (t - 4, dict(max=1.3))]
    return S.son(t + 62)


def kirik():
    """A.G mizraga uzanir. MKR ondan once basar ve kirar."""
    S = Ag({"MKR": (-260, 1), "AG": (60, 1)}, 15, 23)
    m, a = S.hep
    S.kesik(0, 9999, a)
    m.goz = lambda t: 1
    dur_(m, 0, 1)
    MX = 230                                                    # yerdeki mizrak
    a.k(0, h=22, pitch=78, lean=0, chest=-10, neck=-26, air=1, rh=(54, 26, 0), lh=(30, -34, 0), ra=(-6, -96, 0), la=(16, -60, 0))
    KR = [9999]
    TUT = [9999]
    # surunur: iki cekis
    for q, x in ((10, 88), (34, 116)):
        a.k(q, rh=(30, 40, 0), lh=(44, 40, 0)), a.k(q + 8, rh=(66, 22, 0), la=(26, -46, 0)), a.k(q + 20, x=x, rh=(30, 30, 0), la=(6, -86, 0))
    yuru(m, 6, 142, 11, 66)
    a.k(66, x=116), a.k(74, rh=(72, 14, 0), neck=-34)
    # el mizraga degerken ayak basar
    P = cift_(100)
    e = 6 + 11 * 6
    kes(m, 78), dur_(m, 78, 5)
    m.k(88, rf=(176, -46, 0), lean=-6, h=95), m.k(P, "hit", rf=(214, -6, 0)), m.k(P, lean=16, h=88, x=170), m.k(P + 40, rf=(214, -6, 0), lean=16, h=88)
    carp(S, P, (222, -8), 80, 12, bw=2, stop=3)

    def miz(dr, t, n):
        if t < P:
            dr.silah("g", (MX - 10, -6, 0), (1, 0, 0), -1)
        else:
            u = min(1, (t - P) / 9)
            h = 60 * math.sin(math.pi * u)
            g = math.radians(150 * u)
            c = (0x80, 0x80, 0)
            A = (MX - 60 - 24 * u, -6 - h * .6, 0)
            dr.seg(add(A, (math.cos(g * .1), -math.sin(g * .1), 0), -34), add(A, (1, 0, 0), 30), 5.5, c)
            B_ = (MX + 60 + 50 * u, -6 - h, 0)
            d = (math.cos(g * 1.2 * (1 - u)), math.sin(g * 1.2 * (1 - u)), 0)
            dr.seg(add(B_, d, -44), add(B_, d, 24), 5.5, c)
            Q = lambda s_, o: add(add(B_, d, s_), (-d[1], d[0], 0), -o)
            dr.yol([Q(20, 2), Q(34, 5), Q(56, 6), Q(78, 4), Q(98, -3)], (8, 18, 19, 13, 2), c)
    S.arka_.append(miz)
    a.k(P, rh=(72, 14, 0)), a.k(P + 3, rh=(52, 24, 0), neck=-20)
    S.soz(P + 14, a, "NO!..", 30)
    t = S.soz(P + 46, m, "PATHETIC...", 40)
    # yakasindan kaldirip firlatir
    m.k(P + 58, rf=(150, 0, 0), h=96, lean=4), don(m, P + 60, -1)
    x0 = a.v("x", t)
    m.k(P + 74, h=60, lean=40, chest=14, x=190, rh=(40, -56, 0)), ayak(m, P + 64, P + 74, 190, -1)
    T = P + 76
    tut = lambda q: add(a.pose(q)["chest"], (6, 4, 0))
    m.touch(T, T + 34, "rh", tut, 4)
    kes(a, T), a.k(T + 6, "l", pitch=78), a.k(T + 22, pitch=6, h=104, lean=10, chest=8, neck=26, x=112, ra=(-10, -94, 0), la=(6, -96, 0), rh=(-6, -72, 0), lh=(6, -72, 0))
    m.k(T + 22, h=97, lean=-6, chest=0, neck=2)
    a.k(T + 32, h=104, pitch=0)
    V = cift_(T + 42)
    don(a, V - 9, 1)
    m.k(V - 6, lh=(-34, -20, 0), lean=-10), m.k(V, "hit", lh=(74, -20, 0)), m.k(V, lean=16)
    carp(S, V, add(a.pose(V)["belly"], (6, 0, 0)), 90, 14, -1, bw=2, stop=3)
    a.k(V, air=1), S.firlat(a, V + .5, -1, 330, 150, 26, 50, 0)
    m.k(V + 10, lh=(70, -24, 0)), dur_(m, V + 14, 10)
    S.cek = [(0, dict(x=20, s=1.6)), (70, dict(x=180, s=2.175)), (P + 44, dict(x=130, s=1.75)), (V - 3, dict(x=-90, s=1.4))]
    return S.son(V + 56)


def teklif():
    """MKR elini uzatir. A.G tutar... ve birakmaz."""
    S = Ag({"AG": (-70, 1), "MKR": (260, -1)}, 16, 22)
    a, m = S.hep
    S.kesik(0, 9999, a)
    m.goz = lambda t: 1 - smooth(20, 40, t) + (smooth(FG, FG + 12, t))
    diz_(a, 0, 1, lean=26, chest=20, neck=22, rh=(20, -66, 0))
    e = yuru(m, 4, 92, 12, 62)
    t = S.soz(e - 26, m, "You punch like her. You lose like her.", 72)
    t = S.soz(t, m, "This is your last chance, A.G.\nJoin me.", 74)
    p_(m, t - 48, 12, lh=(62, -46, 0), lean=14, chest=6), m.k(t + 70, lh=(62, -46, 0), lean=14)
    u = S.soz(t, m, "Together... We can be powerful.", 62)
    # A.G basini kaldirir, ele bakar, tutar
    a.k(t - 30, neck=22), a.k(t - 14, neck=-20)
    G = u + 14
    el_ = lambda q: m.pose(q)["hl"]
    p_(a, u - 4, 16, rh=(50, 0, 0), lean=14)
    a.touch(G, G + 96, "rh", el_, 3)
    carp(S, cift_(G), el_(G), 22, 0, stop=0)
    m.k(G + 6, neck=8, lh=(62, -46, 0))
    q = S.soz(G + 8, m, "You made the right decision.", 58)
    # kaldirir... A.G birakmaz
    dogrul(a, q - 26, 18, rh=(50, -20, 0), lean=4), a.k(q + 2, x=-40), a.k(q - 4, neck=-2)
    m.k(q - 26, lean=14), m.k(q - 6, lean=2, chest=2, h=97, lh=(58, -20, 0)), m.k(q + 36, lh=(58, -20, 0))
    q = S.soz(q + 4, a, "She told me about the hand.", 52)
    m.k(q - 18, neck=0), m.k(q - 8, neck=-10, lean=-6), m.k(q - 2, neck=-10, lean=-6)
    # cekip kafa atar
    V = cift_(q + 8)
    xm = m.v("x", V - 8)
    kes(a, V - 9), a.k(V - 4, lean=-16, chest=-12, neck=-14), a.k(V, "hit", neck=24), a.k(V, lean=24, chest=20, x=xm - 64), ayak(a, V - 8, V - 1, xm - 64, 1, 30)
    m.k(V - 1, lean=10, x=xm - 6)
    a.pins = [(A, min(B, V + 2), *z) for A, B, *z in a.pins]
    carp(S, V, lerp(a.pose(V)["head"], m.pose(V)["head"], .5), 90, 13, 1, bw=3, stop=3)
    S.tepki(m, V, "yuz", 1, 100)
    x2 = m.v("x", V + 9)
    kes(m, V + 10), m.k(V + 18, h=84, lean=20, chest=16, neck=20, lh=(20, 6, 0), rh=(-14, -64, 0), x=x2)
    ayak(m, V + 2, V + 12, x2, -1)
    gard(a, V + 12, 9)
    # yuzunden elini indirir; gozu yanar
    FG = V + 48
    m.k(V + 44, h=84, lean=20, chest=16, neck=20, lh=(20, 6, 0)), m.k(V + 62, lh=(18, -66, 0), neck=6), m.k(V + 76, h=96, lean=6, chest=8, neck=-10, rh=(-26, -54, 0), lh=(32, -52, 0))
    S.aura(m, V + 62, V + 170, .36, KIR)
    S.soz(V + 76, m, "HOW DARE YOU!", 56, z=2.2, x=60, y=170)
    a.k(V + 74, lean=-2), a.k(V + 84, x=a.v("x", V + 60) - 26, lean=-4), ayak(a, V + 72, V + 84, a.v("x", V + 60) - 26, 1)
    S.cek = [(0, dict(x=90, s=1.6)), (t - 60, dict(x=0, s=1.9)), (G - 6, dict(x=-4, s=2.175)), (V - 12, dict(max=1.9)), (V + 40, dict(kim=[m], max=2.2)), (V + 72, dict(max=1.7))]
    return S.son(V + 142)
