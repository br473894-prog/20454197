"""AG vs MKR – dovus sahneleri (3): yer bogusmasi, hata pencereleri, kosarken dovus, bulastirma, havada."""
from ag_motor import *  # noqa: F401,F403


def sil(f, t0, t1, *ad):
    """Verilen kanallarin t0..t1 arasindaki anahtarlarini kaldirir (uclarda deger korunur)."""
    for n in ad:
        for c in ([n + "_" + q for q in "xyz" if n + "_" + q in f.ch] or [c for c in f.ch if c.startswith(n + "_")] or [n]):
            a, b = f.v(c, t0), f.v(c, t1)
            f.ch[c] = sorted([q for q in f.ch[c] if q[0] < t0 or q[0] > t1] + [(t0, a, "m"), (t1, b, "m")])


def kapis():
    """A.G belinden dalar, ustune cikar, vurur. MKR ayagiyla ustunden atar."""
    S = Ag({"AG": (250, -1), "MKR": (-120, 1)}, 31, 22)
    a, m = S.hep
    a.k(0, **bw.GARD[1][2]), m.k(0, **bw.GARD[0][1])
    p_(m, 6, 9, lh=(46, -16, 0)), m.k(20, lh=(52, -30, 0)), m.k(26, lh=(40, -4, 0)), m.k(34, **bw.GARD[0][1])      # gel isareti
    e = kos(a, 24, 20, 4, 72)
    T = cift_(e + 8)
    S.vur(a, m, T, "omuz", "yok", w=8, it=0, agir=1)
    s = -1
    X = m.v("x", T) + s * 130
    L = S.firlat(m, T + .5, s, 130, 100, 13, 0)
    # ustune cikar
    kes(a, T + 2)
    a.k(T + 3, h=74, lean=44), a.k(T + 2.5, "l", air=0), a.k(T + 3.5, "l", air=1), a.k(T + 3.5, ra=(-46, -56, 0), la=(-20, -72, 0))
    a.k(T + 14, x=X + 6, h=52, lean=22, chest=10, neck=-4, ra=(-38, -36, 0), la=(-30, -40, 0), rh=(10, -30, 0), lh=(30, -20, 0)), a.k(T + 20, h=40)
    kes(m, T + 22)
    m.k(T + 26, rh=(-10, 40, 0), lh=(20, 36, 0), la=(30, -60, 0))
    t = T + 26
    kafa = lambda q: add(m.pose(q)["head"], (4, -12, 0))
    for n, el in enumerate(("rh", "lh", "rh")):
        t = cift_(t + 13)
        a.k(t - 11, **{el: (16, -18, 0)}), a.k(t - 5, **{el: (-26, 4, 0)}, lean=4, chest=2), a.k(t, "hit", **{el: (54, -52, 0)}), a.k(t, lean=34, chest=20)
        a.touch(t, t + 2, el, kafa, 3)
        a.k(t + 6, **{el: (16, -18, 0)}, lean=20)
        carp(S, t, kafa(t), 50, 7, 1, stop=1)
        m.k(t, neck=6), m.k(t + 2, neck=(28, -12, 30)[n]), m.k(t + 9, neck=8)
    # dorduncusu tutulur
    t = cift_(t + 14)
    a.k(t - 11, lh=(16, -18, 0)), a.k(t - 5, lh=(-26, 4, 0), lean=4), a.k(t, "hit", lh=(46, -34, 0)), a.k(t, lean=26, chest=14)
    P = add(m.pose(t)["head"], (24, -46, 0))
    a.touch(t, t + 22, "lh", lambda q: P, 3), m.touch(t, t + 22, "lh", lambda q: P, 4)
    carp(S, t, P, 26, 3, stop=1)
    S.soz(t + 3, m, "My turn.", 30)
    # ayagini karnina koyar, iter
    K = cift_(t + 26)
    m.k(K - 8, ra=(40, -30, 0), la=(46, -24, 0)), m.k(K, "hit", ra=(88, -30, 0), la=(90, -22, 0)), m.k(K + 10, ra=(30, -84, 0), la=(40, -70, 0))
    carp(S, K, add(a.pose(K)["belly"], (0, 6, 0)), 70, 10, s, stop=2)
    L = S.firlat(a, K + .5, s, 260, 200, 24, 30, 1)
    kes(m, K + 16)
    k = S.kalk(m, K + 18, "otur")
    k2 = S.kalk(a, L + 8, "takla")
    don(m, k + 2, s), gard(m, k + 2, 8)
    don(a, k2, -s), gard(a, k2, 7)
    # MKR hemen ustune yurur: kisa, sert dizi
    B = max(k + 8, k2 + 4)
    e = kos(m, B, a.v("x", B) + 140, 5, 60)
    t = dovus(S, e - 6, [(m, a, "kroki", "yuz", 14), (a, m, "karin", "blok", 14), (m, a, "karin2", "karin", 14), (m, a, "cekic", "tepe", 16, dict(agir=1))])
    kes(a, t + 6), diz_(a, t + 6, 9), dogrul(a, t + 30, 14, **bw.GARD[1][0])
    dur_(m, t + 13, 9)
    S.cek = [(0, dict(max=1.55)), (T - 6, dict(max=1.75)), (T + 20, dict(x=X - 30, s=2.0)), (K - 2, dict(max=1.35)), (B - 2, dict(max=1.6))]
    return S.son(t + 56)


def pencereler():
    """MKR hata pencerelerini firlatir; A.G mizrakla keser, birini gogsune yer, aralarindan dalar."""
    S = Ag({"AG": (-300, 1), "MKR": (300, -1)}, 32, 22)
    a, m = S.hep
    silahli(a, 0), dur_(m, 0, 1)
    p_(m, 8, 14, rh=(20, 66, 0), lh=(40, 58, 0), lean=-6, chest=-4, neck=-4), m.k(60, rh=(20, 66, 0), lh=(40, 58, 0))
    S.soz(6, m, "You are in MY system.", 56, x=430, y=250)
    AD_ = ["ERROR", "WARNING", "ERROR", "VIRUS", "ERROR", "404"]
    W2, H2 = 62, 40                                             # yari boy

    def win(dr, c, s, g=0.0, y0=-1.0, y1=1.0, tr=0):
        """Dunya uzayinda pencere (ya da yatay yarisi)."""
        cg, sg = math.cos(g), math.sin(g)
        P = lambda u, v: (c[0] + (u * cg - v * sg), c[1] + (u * sg + v * cg), 0)
        m0 = len(dr.items)
        L = [((-W2, y0 * H2), (W2, y0 * H2)), ((W2, y0 * H2), (W2, y1 * H2)), ((W2, y1 * H2), (-W2, y1 * H2)), ((-W2, y1 * H2), (-W2, y0 * H2))]
        if y0 < -.9:
            L += [((-W2, -H2 + 17), (W2, -H2 + 17)), ((W2 - 13, -H2 + 5), (W2 - 6, -H2 + 12)), ((W2 - 6, -H2 + 5), (W2 - 13, -H2 + 12))]
        for p, q in L:
            dr.seg(P(*p), P(*q), 3.4, dr.mk)
        for o in dr.items[m0:]:
            o.transparency = int(tr)
        if s and y1 > .9:
            k = dr.cam.f / 6000
            z = .95 * k
            w = olc(s)[0] * z
            q = dr.cam.scr(P(0, 19))
            dr.yaz(s, q[0] - w / 2 * cg, q[1] - w / 2 * sg, z, dr.mk, tr, rot=g)

    def at(n, t0, hed, sure, son_, kes_=1):
        """t0'da belirir, bekler, sure icinde hed'e varir. son_: varis ani."""
        c0 = (330 - 74 * (n % 3), -300 - 30 * (n % 2), 0)
        b = son_ - sure

        def fn(dr, t, k):
            if dr.mono:
                return
            if t0 <= t < son_:
                u = max(0, (t - b) / sure)
                c = lerp(c0, hed, u ** 1.35)
                win(dr, c, AD_[n], -.14 * u, tr=min(254, 255 * (1 - smooth(t0, t0 + 6, t))))
            elif son_ <= t < son_ + 26 and kes_:
                u = t - son_
                tr = min(254, 255 * smooth(10, 26, u))
                win(dr, (hed[0] - 3 * u, min(-24, hed[1] - 24 - 3.4 * u + .42 * u * u), 0), "", -.14 - .035 * u, -1, 0, tr)
                win(dr, (hed[0] - 1.4 * u, min(0, hed[1] + 10 + .5 * u * u), 0), "", -.14 + .02 * u, 0, 1, tr)
        S.efk.append(fn)
        # elini indirerek yollar
        m.k(b - 5, lh=(30, 66, 0), lean=-8), m.k(b + 2, lh=(66, 10, 0), lean=8), m.k(b + 12, lh=(40, 50, 0), lean=-4)
    for n in range(6):
        pass
    xa = a.v("x", 60)

    def kesim(t, tur):
        """Mizragi olduğu yerde savurur."""
        kes(a, t - 11), ayak(a, t - 11, t - 1, a.v("x", t - 11), 1, 32)
        A0, A1, A2, p0, p1 = {"ust": (128, 10, -28, (4, 34), (46, 0)), "alt": (-120, 20, 74, (-20, -50), (46, -4)), "yan": (165, 8, -14, (-20, 6), (48, -2))}[tur]
        a.k(t - 5, sa=A0, sx=p0[0], sy=p0[1], lean=-6, chest=-4, neck=6, h=86), a.k(t, "hit", sa=A1), a.k(t, sx=p1[0], sy=p1[1], lean=16, chest=10, neck=-8, h=86)
        a.k(t + 4, sa=A2), a.k(t + 13, sa=56, sx=26, sy=-34, lean=6, chest=8, neck=-3, h=91)
        S.savur_iz(a, t, tur, r=170)
        carp(S, t, (xa + 150, -150), 50, 5, 1, stop=1)
    V1, V2, V3, V4 = 84, 116, 146, 180
    at(0, 20, (xa + 150, -150, 0), 17, V1), at(1, 30, (xa + 150, -130, 0), 17, V2)
    kesim(V1, "ust"), kesim(V2, "alt")
    # ucuncunun altindan egilir
    at(2, 40, (xa - 420, -190, 0), 26, V3 + 12, 0)
    kes(a, V3 - 9), a.k(V3 - 2, h=56, lean=40, chest=22, neck=-8, sa=24, sx=34, sy=-30), a.k(V3 + 6, h=56), a.k(V3 + 17, h=91, lean=6, chest=8, neck=-3, sa=56, sx=26, sy=-34)
    # dorduncu gogsune oturur
    at(3, 96, (xa + 54, -140, 0), 15, V4)
    carp(S, V4, (xa + 30, -140), 90, 12, -1, bw=1, stop=2)
    S.tepki(a, V4, "karin", -1, 90)
    a.k(V4 + 9, sa=80), silahli(a, V4 + 24, 8)
    S.soz(V4 + 14, m, "Every window is mine.", 48, x=430, y=250)
    # A.G kosar; son ikisini kosarken keser ve MKR'ye ulasir
    B = V4 + 60
    kos(a, B, -40, 5, 62)
    x1 = a.v("x", B + 26)
    Z1 = cift_(B + 34)
    xa = -40
    at(4, V4 + 20, (110, -150, 0), 14, Z1), kesim(Z1, "yan")
    Z2 = cift_(Z1 + 40)
    a.k(Z1 + 12, x=-40)
    keser(S, a, m, Z2, "ust", "yuz", w=14, it=60, agir=1)
    S.bw[Z2] = 2
    kes(m, Z2 + 12), m.k(Z2 + 18, h=84, lean=18, chest=14, neck=10), dur_(m, Z2 + 34, 10)
    silahli(a, Z2 + 14, 9)
    # tirpanini geri cagirir
    G = Z2 + 50
    p_(m, G - 6, 10, rh=(50, -10, 0))
    S.topla(G, 24, lambda v: add(m.pose(G + 6)["hr"], (0, 80 - 210 * v, 0)), BLACK, 60, 180, 5)
    m.k(G + 21, "l", var=0), m.k(G + 21.5, "l", var=1), m.k(G + 21, sa=90, sx=50, sy=-10), silahli(m, G + 27, 9)
    S.cek = [(0, dict(x=0, s=1.3)), (V4 - 8, dict(x=-60, s=1.3)), (Z1 - 12, dict(x=90, s=1.4)), (Z2 + 10, dict(max=1.5))]
    return S.son(G + 48)


def kovala():
    """Kosarken dovus: kamera yanlarinda kosar."""
    S = Ag({"MKR": (-120, 1), "AG": (-330, 1)}, 33, 22)
    m, a = S.hep
    a.gozr = (0xE0, 0xE0, 0x20)
    a.goz = m.goz = lambda t: 1
    r = random.Random(12)
    YER = [(r.uniform(-700, 3600), r.choice((0, 0, 1)), r.uniform(8, 60), r.uniform(4, 13)) for _ in range(150)]

    def zemin(dr, t, n):
        """Kosunun hizi okunsun: yerde duran kisa cizgiler ve virus kareleri."""
        for x, k, L, b in YER:
            c = dr.cam.scr((x, 0, 0))
            if -80 < c[0] < bw.W + 80:
                if k:
                    kare(dr, (x, -b * .5 + 7, 0), b)
                else:
                    dr.seg((x, 8, 0), (x + L, 8, 0), 2.6, dr.mk)
    S.arka_.append(zemin)
    # MKR one gecer, A.G arkadan yetisir; ikisi de ayni tempoda kosar
    T1 = 230
    em = kos(m, 0, 2900, 5, 62)
    ea = kos(a, 4, 2690, 5, 62)
    X = lambda t: (m.v("x", t) + a.v("x", t)) / 2

    def yum(t, el="rh"):
        """A.G kosarken onundekine vurur."""
        sil(a, t - 9, t + 9, el), sil(a, t - 9, t + 9, "lean"), sil(a, t - 9, t + 9, "chest")
        a.k(t - 5, **{el: (-30, -18, 0)}, lean=14, chest=4), a.k(t, "hit", **{el: (77, 2, 0)}), a.k(t, lean=30, chest=14)
        g = a.v("x", t)
        dx = m.v("x", t) - g - 92
        return dx

    def hiz(f, t0, t1, d):
        """Kosu yolunu t0..t1 arasinda yumusakca d kadar kaydir (ayaklar da)."""
        for c in ("x", "rf_x", "lf_x"):
            f.ch[c] = [(q, v + d * smooth(t0, t1, q), k) for q, v, k in f.ch[c]]
    # A.G arayi kapatir
    hiz(a, 10, 50, 100)
    t = 60
    for n, (tt, el) in enumerate(((60, "rh"), (150, "lh"))):
        hiz(a, tt - 24, tt, m.v("x", tt) - 100 - a.v("x", tt))
        yum(tt, el)
        p = add(m.pose(tt)["head"], (-20, 0, 0))
        a.touch(tt, tt + 1, el, lambda q, p=p: p, 3)
        carp(S, tt, p, 60, 8, 1, stop=1)
        sil(m, tt - 1, tt + 14, "neck"), m.k(tt, neck=-10), m.k(tt + 3, neck=26), m.k(tt + 12, neck=-12)
        hiz(m, tt, tt + 12, 40)
        # MKR arkaya tersel savurur
        c = tt + 40
        hiz(a, tt + 16, c, m.v("x", c) - 96 - a.v("x", c))
        sil(m, c - 10, c + 10, "rh"), m.k(c - 5, rh=(40, -20, 0)), m.k(c, "hit", rh=(-76, 6, 0)), m.k(c + 3, rh=(-74, 0, 0))
        if n == 0:                                             # A.G altindan gecer
            sil(a, c - 9, c + 12, "h"), sil(a, c - 9, c + 12, "lean")
            a.k(c - 1, h=68, lean=48), a.k(c + 3, h=68, lean=48)
        else:                                                  # ikincisi oturur
            q = add(a.pose(c)["head"], (18, 0, 0))
            m.touch(c, c + 1, "rh", lambda z, q=q: q, 3)
            carp(S, c, q, 70, 10, -1, stop=1)
            sil(a, c - 1, c + 14, "neck"), a.k(c, neck=-14), a.k(c + 3, neck=-44), a.k(c + 14, neck=-14)
            hiz(a, c, c + 18, -70)
    # MKR aniden durur; A.G hizini alamaz: kolu gogsune yer
    D = 214
    kes(m, D)
    xm = m.v("x", D)
    don(m, D + 5, -1)
    m.k(D + 6, h=70, lean=6, chest=6, neck=-4, x=xm + 70), m.k(D + 2, rf=(xm + 40, -8, 0)), m.k(D + 6, rf=(xm + 120, 0, 0), lf=(xm + 40, 0, 0)), m.k(D + 6, rh=(-34, -14, 0))
    S.iz_toz(D + 5, xm + 90, 1, .2)
    C = cift_(D + 14)
    hiz(a, D - 6, C, xm + 70 - 78 - a.v("x", C))
    m.k(C - 1, h=86), m.k(C, "hit", rh=(76, 4, 0)), m.k(C, lean=14, chest=6), m.k(C + 12, rh=(70, -10, 0))
    p = add(a.pose(C)["chest"], (8, -8, 0))
    m.touch(C, C + 2, "rh", lambda z: p, 3)
    carp(S, C, p, 130, 16, -1, bw=2, stop=3)
    kes(a, C)
    a.k(C + .5, air=1), a.k(C + 3, "l", x=xm + 20), a.k(C + 3, h=104, pitch=-30, lean=10, chest=-10, neck=20, rh=(50, 20, 0), lh=(56, 10, 0), ra=(56, -60, 0), la=(66, -44, 0))
    a.k(C + 11, x=xm + 130, h=70, pitch=-84), S.yere(a, C + 19, xm + 196, 1, 50)
    don(m, C + 26, 1), gard(m, C + 26, 9)
    k = S.kalk(a, C + 40, "kip")
    don(a, k, -1), gard(a, k, 7)
    S.cek = [(0, dict(yol=lambda t: (X(t) + 20, -(bw.W0 - 360) / 1.45, 1.45))), (D - 4, dict(x=xm + 60, s=1.4))]
    return S.son(k + 22)


def bulastir():
    """MKR ayni numarayi A.G'de dener. Bu sefer olmaz."""
    S = Ag({"AG": (130, -1), "MKR": (-150, 1)}, 34, 21.5)
    a, m = S.hep
    a.gozr = (0xE0, 0xE0, 0x20)
    KAR = [9999]
    a.goz = lambda t: 1 - smooth(70, 84, t) + smooth(KAR[0], KAR[0] + 6, t)
    m.goz = lambda t: 1
    a.k(0, **bw.GARD[1][0]), m.k(0, **bw.GARD[0][1])
    e = kos(a, 4, 0, 5, 62)
    V = cift_(e + 10)
    S.vur(a, m, V, "kros", "yok", w=9, it=0)
    # bilegi yakalar
    P = a.pose(V)["hr"]
    kes(m, V - 5), m.k(V, lean=-4, neck=0, h=94)
    m.touch(V, V + 46, "lh", lambda q: a.pose(q)["hr"], 4), a.touch(V, V + 46, "rh", lambda q: P, 3)
    kes(a, V), a.k(V + 8, lean=12), a.k(V + 20, lean=8, neck=4), a.k(V + 30, neck=14, h=86)
    S.stops[V] = 2
    sev = lambda t: .62 * smooth(V + 10, V + 86, t) * (1 - smooth(KAR[0], KAR[0] + 7, t))
    S.virus(a, sev, "r", BLACK, 80, 6)
    S.soz(V + 12, m, "I'M IN.", 40, z=1.9)
    # MKR birakir; kol artik onun
    m.k(V + 46, lean=-4), dur_(m, V + 50, 9, x=m.v("x", V) - 34)
    a.k(V + 48, rh=(40, -20, 0)), a.k(V + 58, rh=(44, -14, 0), neck=14)
    G = V + 68
    a.k(G, "hit", rh=(8, 6, 0)), a.k(G, neck=-20, lean=-8, h=92), a.k(G + 8, lh=(12, -2, 0), h=84, lean=-10, neck=-22), a.k(G + 22, lean=-2)
    d = diz_(a, G + 24, 12, rh=(8, 6, 0), lh=(12, -2, 0), lean=4, neck=-16)
    S.soz(G + 14, m, "Just like her.", 44)
    yuru(m, G + 24, m.v("x", G + 20) + 40, 11, 40)
    K = d + 34
    KAR[0] = K
    a.k(K - 14, rh=(8, 6, 0), lh=(12, -2, 0), neck=-16), a.k(K - 4, neck=16, lean=16, chest=16), a.k(K + 2, neck=-14, lean=0, chest=-4, rh=(-40, -40, 0), lh=(-34, -46, 0))
    S.soz(K - 16, a, "I'm NOT her.", 40, z=1.7, x=800, y=250)
    S.aura(a, K, K + 90, .36, (0xC0, 0xC0, 0x18))
    o = a.pose(K)["chest"]
    r = random.Random(5)
    KA = [(r.uniform(0, math.tau), r.uniform(5, 13), r.uniform(6, 12)) for _ in range(54)]
    S.efk.append(lambda dr, t, n: [kare(dr, (o[0] + v * u * math.cos(g), min(-4, o[1] + v * u * math.sin(g) + .1 * (t - K) ** 2), 0), b, BLACK, min(254, 255 * smooth(14, 34, t - K))) for u in ((t - K) / (1 + (t - K) / 26),) for g, v, b in KA] and None if K <= t < K + 34 and not dr.mono else None)
    carp(S, cift_(K), (o[0], o[1]), 1, 9, stop=1)
    kes(m, K), m.k(K + 5, lean=-14, neck=6, rh=(40, 10, 0), lh=(44, 0, 0), h=88), m.k(K + 10, x=m.v("x", K) - 40), ayak(m, K, K + 10, m.v("x", K) - 40, 1), gard(m, K + 22, 8)
    dogrul(a, K + 10, 16, **bw.GARD[1][0])
    # karsilik: bu sefer bilegi o tutar
    B = K + 42
    S.vur(m, a, cift_(B), "kros", "yok", w=10, it=0)
    V2 = cift_(B)
    P2 = m.pose(V2)["hr"]
    kes(a, V2 - 4), a.k(V2, h=93, lean=2, neck=0), a.touch(V2, V2 + 14, "lh", lambda q: m.pose(q)["hr"], 3), m.touch(V2, V2 + 14, "rh", lambda q: P2, 3)
    t = dovus(S, V2 + 6, [(a, m, "diz", "karin", 14), (a, m, "dirsek", "yuz", 14), (a, m, "karin2", "karin", 13), (a, m, "kroki", "yuz", 14), (a, m, "yuksek", (200, 90, 18), 17, dict(agir=1, bw=2))])
    gard(a, t + 14, 8)
    S.cek = [(0, dict(max=1.55)), (V - 4, dict(max=2.0)), (K - 20, dict(max=1.9)), (B - 6, dict(max=1.6)), (t - 4, dict(max=1.35))]
    return S.son(t + 50)


def havada():
    """Aparkatla havaya; yukarida karsilikli vuruslar; A.G onu yere cakar."""
    S = Ag({"AG": (90, -1), "MKR": (-60, 1)}, 35, 21)
    a, m = S.hep
    a.gozr = (0xE0, 0xE0, 0x20)
    a.goz = m.goz = lambda t: 1
    a.k(0, **bw.GARD[1][0]), m.k(0, **bw.GARD[0][1])
    t = dovus(S, 4, [(m, a, "jab", "blok", 14), (m, a, "kros", "egil", 15, dict(bos=1)), (a, m, "karin", "karin", 14)])
    V = cift_(t + 16)
    S.vur(a, m, V, "aparkat", "yok", w=9, agir=1)
    S.bw[V] = 2
    x = m.v("x", V)
    HA = 470
    kes(m, V), m.k(V + .5, "l", air=1), m.k(V + 3, lean=-12, chest=-12, neck=-24, rh=(-30, 40, 0), lh=(30, 50, 0), ra=(-10, -92, 0), la=(24, -88, 0), pitch=-14)
    m.k(V + 24, h=HA, x=x - 20), m.k(V + 24, pitch=0, lean=6, chest=6, neck=-4, rh=(10, -30, 0), lh=(36, -20, 0), ra=(-20, -80, 0), la=(26, -66, 0))
    # A.G pesinden
    kes(a, V + 10), a.k(V + 15, h=56, lean=26, chest=14, rh=(-30, -40, 0), lh=(-24, -46, 0)), a.k(V + 15, "l", air=0), a.k(V + 16, "l", air=1), a.k(V + 16, ra=(-10, -92, 0), la=(10, -92, 0), lean=4, chest=0, rh=(10, 60, 0), lh=(20, 50, 0)), a.k(V + 16, x=a.v("x", V + 10))
    a.k(V + 32, h=HA, x=x + 96), a.k(V + 32, ra=(-20, -78, 0), la=(28, -64, 0), rh=(18, -22, 0), lh=(44, -10, 0), lean=5, chest=8, neck=-4)
    # yukarida asili gibi: yavas suzulurler
    U0 = V + 34
    SON = U0 + 86
    dal = lambda q: 14 * math.sin((q - U0) * .05)

    def hv(f, d, q, el, hed, it=12):
        """f, d'ye havada vurur."""
        o = "lh" if el == "rh" else "rh"
        s = 1 if d.v("x", q) > f.v("x", q) else -1
        f.k(q - 6, **{el: (-26, -18, 0), o: (34, -24, 0)}, lean=-4, chest=-4), f.k(q, "hit", **{el: (76, 2, 0)}), f.k(q, lean=16, chest=8, **{o: (6, -40, 0)}), f.k(q + 8, lean=5, chest=8, rh=(18, -22, 0), lh=(44, -10, 0))
        p = add(d.pose(q)["head" if hed == "yuz" else "belly"], (-s * 20, 0, 0))
        f.touch(q, q + 1, el, lambda z: p, 3)
        carp(S, q, p, 60, 7, s, stop=1)
        if hed == "yuz":
            d.k(q, neck=-4), d.k(q + 3, neck=-32, lean=-10), d.k(q + 12, neck=-4, lean=5)
        else:
            d.k(q, lean=5), d.k(q + 3, lean=30, chest=24, neck=16), d.k(q + 12, lean=5, chest=8, neck=-4)
    q = cift_(U0 + 8)
    for f, d, el, hed in ((a, m, "rh", "yuz"), (m, a, "lh", "karin"), (m, a, "rh", "yuz"), (a, m, "lh", "karin"), (a, m, "rh", "yuz")):
        hv(f, d, q, el, hed)
        q = cift_(q + 15)
    for n in range(6):                                          # birlikte hafif yukari-asagi suzulme
        z = U0 + n * 14
        for f in (a, m):
            f.k(z, h=HA + dal(z) * (1 if f is a else .7))
    # topuk: MKR asagi
    Z = cift_(q + 4)
    a.k(Z - 9, ra=(-20, -78, 0)), a.k(Z - 4, ra=(52, 66, 0), lean=-14, neck=8, h=HA + 26), a.k(Z, "hit", ra=(82, -30, 0)), a.k(Z, lean=20, chest=10, h=HA + 18), a.k(Z + 6, ra=(66, -60, 0))
    p = add(m.pose(Z)["head"], (4, -20, 0))
    a.touch(Z, Z + 1, "rf", lambda z: p, 3)
    carp(S, Z, p, 130, 14, -1, bw=3, stop=3)
    kes(m, Z)
    G = cift_(Z + 12)
    m.k(Z + 3, neck=30, lean=20, pitch=20), m.k(Z + 5, pitch=0, lean=0, neck=0), m.k(G, "l", h=13, x=x - 60, pitch=-86), m.k(Z + 6, ra=(40, -70, 0), la=(50, -60, 0), rh=(40, 50, 0), lh=(50, 40, 0))
    m.k(Z + 4, h=HA - 40)
    m.k(G + 4, h=26, pitch=-94), m.k(G + 9, h=9, pitch=-90, lean=2, chest=3, neck=8, ra=(4, -99, 0), la=(20, -88, 0), rh=(6, 73, 0), lh=(-10, -72, 0))
    carp(S, G, (x - 60, 0), 170, 20, -1, stop=3), S.duman(G, x - 60, .8), S.duman(G + 5, x - 150, .4), S.duman(G + 5, x + 30, .4)
    # A.G yumusak iner
    a.k(Z + 26, h=74, x=x + 130, lean=14, ra=(-25, -74, 0), la=(25, -74, 0)), in_(a, Z + 26, x + 130, -1, 74), gard(a, Z + 38, 9)
    k = S.kalk(m, G + 40, "diz")

    def ruzgar(dr, t, n):                                       # yukseklik okunsun: seyrek dikey cizgiler
        if V + 12 <= t < Z + 6 and not dr.mono:
            r = random.Random(3)
            for _ in range(9):
                X_, h, L = r.uniform(-420, 420), r.uniform(0, 900), r.uniform(40, 120)
                y = -((h - (t - V) * 9 * (1 if t < U0 else .25)) % 900) - 60
                dr.seg((x + X_, y, 0), (x + X_, y - L, 0), 2.2, (0xB8, 0xB8, 0xBC))
    S.arka_.append(ruzgar)
    S.cek = [(0, dict(max=1.6)), (V + 1.5, dict(x=x + 10, s=1.0)), (V + 25, dict(x=x + 36, s=1.75, y=-HA - 50, zy=0, cizgisiz=1)), (Z + 1.5, dict(x=x + 10, s=1.0)), (G + 26, dict(max=1.45))]
    return S.son(k + 26)


def isiksiz():
    """MKR isigi kapatir: karanlikta yalniz ismi gorunur."""
    S = Ag({"AG": (40, -1), "MKR": (-230, 1)}, 36, 22)
    a, m = S.hep
    K, AC = 66, [9999]
    KOR = lambda t: K <= t < AC[0]
    S.koyu = lambda t: S_ if KOR(t) else None
    a.tint = lambda t: (0xF0, 0xF0, 0xF0) if KOR(t) else None
    GOZ = []                                                    # gozlerin acik oldugu araliklar
    m.goz = lambda t: 1 if not KOR(t) else 1.8 * max([smooth(p, p + 3, t) * (1 - smooth(q - 2, q, t)) for p, q in GOZ] or [0])
    m.etiket = lambda t: m.goz(t) > .4                          # karanlikta yalniz isim yazisi gorunur (goz cizgisi yok: kullanici istemedi)
    a.k(0, **bw.GARD[1][0]), dur_(m, 0, 1)
    S.soz(4, m, "Can you fight what you can't see?", 58)
    p_(m, 48, 8, rh=(20, 70, 0)), m.k(60, rh=(20, 70, 0)), m.k(K, "hit", rh=(40, 30, 0)), dur_(m, K + 2, 6)
    GOZ.append((K - 4, K + 34))
    # gozler soner; arkadan vurur
    a.k(K + 14, lean=2, neck=-4), a.k(K + 40, neck=8)
    T1 = cift_(K + 66)
    koy(m, K + 40, 40 + 150, -1)
    GOZ.append((T1 - 12, T1 + 14))
    S.vur(m, a, T1, "kros", "yok", w=9, it=0)
    S.hits[-1] = (T1, add(a.pose(T1)["head"], (22, 0, 0)), 60, 8, -1)
    S.tepki(a, T1, "tepe", -1, 0)
    xa = a.v("x", T1)
    a.k(T1 + 8, x=xa - 50), ayak(a, T1 + 1, T1 + 9, xa - 50, -1), a.k(T1 + 14, **GR(a)), don(a, T1 + 18, 1)
    # tam donerken obur yandan karnina
    koy(m, T1 + 22, xa - 50 - 150, 1)
    T2 = cift_(T1 + 46)
    GOZ.append((T2 - 9, T2 + 12))
    don(a, T2 - 4, -1)
    S.vur(m, a, T2, "karin", "karin", w=8, it=40)
    S.soz(T2 + 12, None, "MKR:\nShe was blind too.", 48, x=720, y=200)
    # A.G durur, ellerini indirir, dinler
    L_ = T2 + 26
    dur_(a, L_, 12), a.k(L_ + 24, neck=18), a.k(L_ + 60, neck=18)
    xb = a.v("x", L_)
    s = yon(a, L_)
    koy(m, L_ + 4, xb - s * 260, s)
    GOZ.append((L_ + 40, L_ + 90))
    yuru(m, L_ + 40, xb - s * 142, 11, 60)
    V = cift_(L_ + 82)
    a.k(L_ + 66, neck=6)
    S.vur(m, a, V, "kroki", "yok", w=9, it=0), S.hits.pop(), S.stops.pop(V, None)
    kes(a, V - 7), a.k(V - 1, h=64, lean=30, chest=20, neck=-6, rh=(8, -44, 0), lh=(20, -36, 0)), a.k(V + 3, h=64)
    don(a, V + 4, -s)
    AC[0] = cift_(V + 14)
    t = dovus(S, V + 1, [(a, m, "karin2", "karin", 13, dict(bw=2, agir=1, it=20))])
    AC[0] = t
    GOZ.append((0, 0))
    t = dovus(S, t, [(a, m, "dirsek", "yuz", 14), (a, m, "aparkat", (150, 170, 24), 15, dict(agir=1, bw=1))])
    gard(a, t + 14, 8)
    S.soz(t + 18, a, "I saw enough.", 42)
    k = S.kalk(m, t + 38, "otur")
    dur_(m, k, 8)
    S.cek = [(0, dict(x=-80, s=1.55)), (K, dict(x=-10, s=1.6)), (AC[0] - 1, dict(max=1.6)), (t - 4, dict(max=1.4))]
    return S.son(k + 14)


def takas():
    """Ikisi de tukendi. Sirayla, yerinden kipirdamadan vururlar; alin alina kalirlar."""
    S = Ag({"MKR": (-75, 1), "AG": (75, -1)}, 37, 20)
    m, a = S.hep
    a.gozr = (0xE0, 0xE0, 0x20)
    a.goz = m.goz = lambda t: .7
    Y = dict(h=88, lean=16, chest=14, neck=2, rh=(-4, -62, 0), lh=(26, -54, 0))
    a.k(0, **Y), m.k(0, **Y)
    r = random.Random(3)

    def agir_vur(f, d, t, el="rh", hed="yuz", sert=1.0):
        """Agir, omuzdan gelen yumruk; yiyen sendeler ama dusmez."""
        s = yon(f, t)
        kes(f, t - 14)
        f.k(t - 5, lean=2, chest=-4, neck=4, h=88, **{el: (-36, -22, 0)}), f.k(t - 3, **{el: (-34, -18, 0)})
        f.k(t, "hit", **{el: (76, 0, 0)}), f.k(t, lean=24, chest=16, neck=-8, h=84)
        p = add(d.pose(t)["head" if hed == "yuz" else "belly"], (-s * 20, 0, 0))
        f.touch(t, t + 2, el, lambda z: p, 4)
        f.k(t + 5, **{el: (62, -26, 0)}, lean=26), f.k(t + 16, **Y)
        carp(S, t, p, 64 * sert, 9 * sert, s, stop=2)
        kes(d, t)
        x = d.v("x", t)
        if hed == "yuz":
            d.k(t + 3, neck=-34, lean=-8, chest=-4, h=86, x=x + s * 10), d.k(t + 12, neck=-20, lean=2), d.k(t + 24, x=x, **Y)
        else:
            d.k(t + 3, lean=36, chest=26, neck=18, h=78, x=x + s * 8), d.k(t + 14, lean=30, h=78), d.k(t + 26, x=x, **Y)
        # sendelerken arka ayak bir adim geri, sonra yerine
        ft = "rf"
        q = d.v(ft + "_x", t)
        d.k(t, **{ft: (q, 0, 0)}), d.k(t + 4, **{ft: (q + s * 12, -7, 0)}), d.k(t + 8, **{ft: (q + s * 22, 0, 0)})
        d.k(t + 18, **{ft: (q + s * 22, 0, 0)}), d.k(t + 21, **{ft: (q + s * 10, -6, 0)}), d.k(t + 25, **{ft: (q, 0, 0)})
        # kopan kareler
        L = [(r.uniform(1, 5) * s, r.uniform(1, 5), r.uniform(5, 9)) for _ in range(7)]
        c = BLACK if d is m else BORDO
        S.efk.append(lambda dr, z, n: [kare(dr, (p[0] + vx * (z - t), min(-4, p[1] - vy * (z - t) + .3 * (z - t) ** 2), 0), b, c, min(254, 255 * smooth(14, 40, z - t))) for vx, vy, b in L] and None if t <= z < t + 40 else None)
    t = 26
    for f, d, el, hed, ara in ((m, a, "rh", "yuz", 34), (a, m, "rh", "yuz", 34), (m, a, "lh", "karin", 34), (a, m, "lh", "karin", 36), (m, a, "rh", "yuz", 40)):
        agir_vur(f, d, cift_(t), el, hed)
        t += ara
    S.soz(t - 14, m, "Why won't you FALL?!", 46)
    agir_vur(a, m, cift_(t + 34), "rh", "yuz", 1.4)
    S.bw[cift_(t + 34)] = 2
    t += 72
    # ikisinin yumrugu da bos: one yigilir, alin alina dayanirlar
    for f, s in ((m, 1), (a, -1)):
        x = f.v("x", t)
        kes(f, t)
        f.k(t + 12, x=x + s * 1, lean=28, chest=16, neck=2, h=84, rh=(6, -70, 0), lh=(20, -66, 0))
        ayak(f, t, t + 12, x - s * 4, s, 34)
    carp(S, cift_(t + 12), (0, -164), 26, 3, stop=0)
    u = S.soz(t + 20, m, "She fell. So will you.", 50)
    a.k(u - 6, neck=2), a.k(u + 6, neck=-8, lean=24)
    u = S.soz(u + 2, a, "She fell so I could stand.", 58)
    # iterek ayrilirlar
    P = cift_(u + 6)
    for f, s in ((m, 1), (a, -1)):
        x = f.v("x", P)
        kes(f, P - 8)
        f.k(P - 1, lean=30, h=80, rh=(24, -20, 0), lh=(30, -14, 0)), f.k(P + 9, x=x - s * 92, lean=-6, h=88, rh=(40, -10, 0), lh=(50, -2, 0)), ayak(f, P, P + 10, x - s * 92, s), f.k(P + 20, **GR(f))
    carp(S, P, (0, -120), 60, 7, stop=1)
    S.cek = [(0, dict(x=0, s=2.0)), (t - 6, dict(x=0, s=2.175)), (P - 4, dict(x=0, s=1.6))]
    return S.son(P + 34)
