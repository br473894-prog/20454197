"""MKR'nin anlattigi ani: el, bulasma, yedek, egitim, veda (krem zemin)."""
from ag_motor import *  # noqa: F401,F403

YORGUN = dict(h=88, lean=20, chest=16, neck=6, rh=(-6, -66, 0), lh=(24, -62, 0))


def el():
    """I.G elini uzatir; MKR karelere ayrilir; bir kare avucta kalir ve koldan yukari cikar."""
    S = Ag({"IG": (-90, 1), "MKR": (110, -1)}, 4, 21, ESKI)
    i, m = S.hep
    for f in S.hep:
        f.k(0, **YORGUN)
    KA = [9999]
    S.soz(8, None, "BEFORE.", 40, x=70, y=120)
    # iki yorgun yumruk
    m.k(14, **YORGUN), p_(m, 16, 9, rh=(-34, -34, 0), lean=8, h=92), m.k(33, "hit", rh=(66, -8, 0)), m.k(33, lean=26, chest=20, h=86, x=78), ayak(m, 24, 33, 78, -1, 30)
    kes(i, 26), i.k(33, lean=-6, chest=4, neck=-4, x=-104, h=90), ayak(i, 26, 34, -104, 1)
    m.k(42, lean=36, rh=(40, -58, 0), h=80), diz_(m, 44, 12, 66, lean=20, neck=20)
    p_(i, 44, 10, h=95, lean=6, chest=6, neck=8, rh=(-16, -66, 0), lh=(14, -66, 0))
    # nefes alma yok: dururlar. I.G elini uzatir
    p_(i, 72, 14, lh=(66, -46, 0), lean=16, chest=8, h=92)
    t = S.soz(76, i, "Enough. JOIN ME.", 54)
    m.k(t - 30, neck=20), m.k(t - 18, neck=-22)
    S.soz(t + 2, m, "...", 26)
    # elini kaldirir, degmeden dagilir
    p_(m, t + 14, 18, rh=(44, 12, 0), lean=6)
    D = t + 38
    S.dagil(m, D, 62, yon_=(-.3, 1.3))
    i.k(D + 6, lh=(66, -46, 0)), i.k(D + 14, lh=(72, -34, 0), lean=20), i.k(D + 34, lh=(72, -34, 0), lean=20)
    i.k(D + 46, lh=(44, -10, 0), lean=2, chest=2, neck=12, h=96), i.k(D + 120, neck=16)
    # avuctaki kare
    G = D + 26
    yol = [("hl", 0), ("el", .3), ("chest", .66), ("head", 1)]

    def tek(dr, q, n):
        if G <= q < K_:
            R = i.pose(q)
            u = smooth(D + 72, D + 112, q)
            j = next(j for j in range(3) if u <= yol[j + 1][1])
            v = (u - yol[j][1]) / (yol[j + 1][1] - yol[j][1])
            p = lerp(R[yol[j][0]], R[yol[j + 1][0]], v)
            kare(dr, add(p, (0, -11 * (1 - smooth(0, .08, u)), 0)), 10)
    K_ = D + 116
    S.efk.append(tek)
    S.soz(D + 50, i, "...?", 22)
    # karanlik
    S.koyu = lambda t: S_ if t >= K_ else None
    S.gizli.append((i, K_, 9999))
    S.efk.append(lambda dr, q, n: kare(dr, (-104, -150, 0), 12, BEYAZ) if q >= K_ and int((q - K_) / 7) % 2 == 0 else None)
    S.soz(K_ + 22, None, "MKR:\nI'M IN.", 44, x=700, y=360)
    S.cek = [(0, dict(x=0, s=1.75)), (68, dict(x=0, s=2.0)), (D + 42, dict(x=-70, s=2.6, y=-128, zy=0, cizgisiz=1)), (K_, dict(x=-20, s=2.175))]
    return S.son(K_ + 70)


def bulasma():
    """I.G'nin kolu artik onun degil."""
    S = Ag({"IG": (-250, 1), "MKR": (2000, -1)}, 5, 21, ESKI)
    i, m = S.hep
    S.virus(i, lambda t: .3 + .12 * smooth(150, 260, t))
    e = yuru(i, 0, -60, 11)
    i.k(e + 4, neck=14)
    S.pencere(e + 4, e + 128, 424, 26, 412, 146, "WARNING", [("GOOD JOB!", 16, 58), ("YOU GOT YOUR COMPUTER THE MKR VIRUS!", 16, 84, .82), ("TIME LEFT: 50 MINUTES", 16, 128)])
    dur_(i, e, 6), i.k(e + 14, neck=-6), i.k(e + 40, neck=-6)
    # kol kendi kendine kalkar, bogazina gider
    A = e + 56
    p_(i, A, 20, rh=(40, -36, 0)), i.k(A + 12, neck=14), i.k(A + 34, rh=(44, -20, 0), neck=16)
    S.soz(A + 16, None, "MKR:\nNice place you got here.", 60, x=70, y=170)
    b = A + 46
    i.k(b, rh=(44, -20, 0)), i.k(b + 5, "hit", rh=(8, 6, 0)), i.k(b + 5, neck=-22, lean=-8, h=94)
    i.k(b + 14, lh=(10, -4, 0), lean=-12, neck=-24), i.k(b + 26, lean=-4, h=84)
    S.soz(b + 34, i, "Get... out!", 34)
    # obur eliyle koparir
    i.k(b + 40, rh=(8, 6, 0), lh=(10, -4, 0), lean=-10, h=86), i.k(b + 48, rh=(34, -40, 0), lh=(36, -34, 0), lean=20, neck=10, h=80)
    diz_(i, b + 50, 12, lean=22, rh=(22, -66, 0), lh=(26, -58, 0), neck=18)
    t = S.soz(b + 58, None, "MKR:\nNever.", 38, x=70, y=170)
    t = S.soz(t + 4, i, "If I can't delete you...", 54)
    i.k(t - 40, neck=18), i.k(t - 22, neck=-16)
    t = S.soz(t, i, "I will leave someone who can.", 60)
    S.cek = [(0, dict(x=-20, s=1.6)), (A + 10, dict(x=-20, s=2.175)), (t - 118, dict(x=-20, s=2.175))]
    return S.son(t + 4)


def yedek():
    """I.G kendini kopyalar, ona tek yumrugu ogretir. Ona 'soyum' der."""
    S = Ag({"IG": (-215, 1), "AG": (120, -1)}, 6, 22, ESKI)
    i, a = S.hep
    a.k(0, olc=.88)
    S.virus(i, lambda t: .42 + .3 * smooth(0, 420, t))
    S.gizli.append((a, 0, 78))
    GIZ = dict(rh=(-22, -56, 0))                                # hasta kolunu arkasinda saklar
    i.k(0, rh=(-22, -60, 0), lh=(40, -20, 0), neck=6)
    BAR = lambda t: smooth(8, 78, t)
    S.pencere(2, 104, 296, 30, 262, 118, "BACKUP", [("COPYING: I.G", 16, 56), (lambda t: f"{int(BAR(t) * 100)}%", 204, 56)], bar=(16, 76, 228, BAR))
    i.k(60, lh=(40, -20, 0)), i.k(74, lh=(16, -66, 0))
    R = a.pose(0)
    r = random.Random(2)
    H = sorted({(x, y) for a_, b_, w, _ in UZUV for x, y in hucre(R[a_], R[b_], w * .8, 10)}, key=lambda p: -p[1] + r.uniform(0, 26))

    def kur(dr, t, n):
        if 8 <= t < 78:
            N = int(len(H) * min(1, (t - 8) / 66))
            for q, (x, y) in enumerate(H[:N]):
                kare(dr, (x, y, 0), 10.6 * min(1, .3 + (N - q) / 10), BORDO)
    S.efk.append(kur)
    a.k(78, neck=30, chest=6), a.k(92, neck=30), a.k(104, neck=-4, chest=2)
    t = S.soz(106, a, "Who are you?", 38)
    t = S.soz(t, i, "Family. You are my bloodline.", 60)
    a.k(t - 60, neck=-4), a.k(t - 48, neck=2)
    # tek ders: o yumruk
    D = t + 2
    S.saat(D, D + 400, "10 MINUTES LEFT")
    kes(i, D), kes(a, D)
    i.k(D - .1, "l", x=-215, rf=i.vec("rf", 1), lf=i.vec("lf", 1)), i.k(D, "l", x=-84, rf=(-109, 0, 0), lf=(-59, 0, 0), lh=(16, -66, 0), neck=2, lean=1, h=96, **GIZ)
    a.k(D - .1, "l", x=120, rf=a.vec("rf", 1), lf=a.vec("lf", 1)), a.k(D, "l", x=112, rf=(139, 0, 0), lf=(85, 0, 0), **bw.GARD[1][1])
    S.soz(D + 2, i, "Again.", 28)
    a.k(D + 24, h=78, lean=-6, chest=-6, neck=8, rh=(-36, -18, 0), lh=(46, -8, 0)), a.k(D + 32, h=76)
    P = D + 40
    a.k(P, "hit", rh=(77, 5, 0)), a.k(P, lean=20, chest=10, neck=-10, h=86, x=30), a.k(D + 28, lf=(85, 0, 0), rf=(139, 0, 0)), a.k(D + 34, lf=(40, -10, 0)), a.k(P - 1, lf=(-6, 0, 0)), a.k(P - 2, rf=(139, 0, 0)), a.k(P + 2, rf=(106, -8, 0)), a.k(P + 6, rf=(70, 0, 0))
    a.k(P + 44, rh=(77, 5, 0), lean=20, chest=10, h=86), a.k(P + 58, rh=(-14, -66, 0), lh=(18, -66, 0), lean=1, chest=2, neck=2, h=97)
    S.efk.append(lambda dr, q, n: [dr.needle(dr.cam.scr((-60, -160 + y, 0)), dr.cam.scr((-60 - L, -160 + y * 2.2, 0)), 5 * (1 - (q - P) / 5), BLACK, 5) for y, L in ((-26, 70), (0, 95), (26, 70))] and None if P <= q < P + 5 else None)
    i.k(P, neck=2, lean=1), i.k(P + 3, neck=-8, lean=-3), i.k(P + 14, neck=0, lean=0)
    t = S.soz(P + 12, i, "That one. Remember that one.", 60)
    t = S.soz(t + 2, a, "What's wrong with your arm?", 54)
    a.k(t - 48, neck=2), a.k(t - 40, neck=16), a.k(t - 10, neck=16), a.k(t, neck=0)
    don(i, t - 4, -1), dur_(i, t - 4, 9, **GIZ), i.k(t + 16, neck=20)
    t = S.soz(t + 4, i, "Nothing.", 38)
    S.cek = [(0, dict(x=-20, s=1.7)), (100, dict(x=-30, s=1.85)), (D, dict(x=0, s=2.0))]
    return S.son(t + 4)


def veda():
    """I.G virusle beraber kendini siler."""
    S = Ag({"IG": (120, -1), "AG": (-420, 1), "MKR": (3000, -1)}, 8, 22, ESKI)
    i, a, m = S.F["IG"], S.F["AG"], S.F["MKR"]
    S.hep = [i, a]
    a.k(0, olc=.95)
    S.virus(i, lambda t: .7 + .28 * smooth(60, 330, t), N=100)
    S.saat(0, 9999, "1 MINUTE LEFT")
    diz_(i, 0, 1, lean=20, chest=18, neck=20)
    e = kos(a, 10, -96, 5, 62)
    S.soz(14, a, "I.G!", 26)
    p_(i, e - 12, 7, lh=(66, 4, 0), neck=-16, lean=6)
    kes(a, e), a.k(e + 6, lean=-10, h=88, neck=4, rh=(26, -30, 0), lh=(44, -20, 0)), gard(a, e + 8, 8, **DUR[0])
    t = S.soz(e - 6, i, "Stay there!", 34)
    # hasta kol A.G'ye uzanir
    i.k(t, lh=(66, 4, 0)), p_(i, t + 4, 16, rh=(74, 0, 0), lean=20), i.k(t + 24, lh=(40, -20, 0))
    a.k(t + 12, lean=-6), a.k(t + 22, x=-122, lean=-10), ayak(a, t + 12, t + 22, -122, 1)
    S.soz(t + 8, None, "MKR:\nGive me the girl.", 48, x=780, y=200)
    # obur eliyle indirir
    q = t + 40
    i.k(q, rh=(74, 0, 0), lh=(40, -20, 0)), i.k(q + 14, rh=(30, -64, 0), lh=(28, -58, 0), lean=22, neck=6)
    u = S.soz(q + 14, i, "He needs a computer to live.", 60)
    u = S.soz(u, i, "No computer... no virus.", 56)
    # mizragi verir
    G = u + 4
    dogrul(i, G - 40, 18, lean=6, rh=(-16, -60, 0)), i.k(G, neck=-2)
    i.k(G + 5.9, "l", var=0), i.k(G + 6, "l", var=1), i.k(G + 6, sa=90, sx=24, sy=-50), i.k(G + 18, sa=90, sx=62, sy=-30, lean=10)
    S.topla(G - 8, 16, lambda v: (i.pose(G + 6)["hr"][0], -20 - 200 * v, 0), (0x80, 0x80, 0), 40, 130)
    e = yuru(a, G + 4, -46, 10, 62)
    T = max(e, G + 20) + 6
    a.k(T - 7, rh=(-14, -66, 0)), a.k(T, rh=(48, -24, 0), lean=8)
    a.k(T + 1.9, "l", var=0), a.k(T + 2, "l", var=1), i.k(T + 1.9, "l", var=1), i.k(T + 2, "l", var=0)
    a.k(T + 2, sa=90, sx=50, sy=-26), a.k(T + 14, sa=90, sx=26, sy=-46, lean=1), i.k(T + 12, rh=(-16, -62, 0), lean=2)
    u = S.soz(T + 4, i, "Take care of my sister.", 54)
    a.k(u - 10, neck=0), a.k(u, neck=-8)
    u = S.soz(u, a, "Come with me!", 40)
    # pencere: sil
    W_ = u + 2
    S.pencere(W_, W_ + 96, 520, 16, 300, 112, "DELETE", [("DELETE I.G.EXE ?", 16, 58), ("[ YES ]        [ NO ]", 16, 98)])
    don(i, W_ + 4, 1), dur_(i, W_ + 4, 9, rh=(-20, -60, 0))
    p_(i, W_ + 26, 12, neck=-8)
    don(i, W_ + 44, -1), i.k(W_ + 60, neck=0)                    # son bir bakis
    u = S.soz(W_ + 46, i, "Finish it.", 44, x=560, y=250)
    don(i, u + 2, 1)
    Y = u + 14
    p_(i, u + 3, 9, lh=(28, 20, 0), lean=-4), i.k(Y, "hit", lh=(64, 38, 0)), i.k(Y, lean=8)
    # sessizlik; 404
    S.gizli += [(i, Y + 14, 9999)]
    S.gizli.pop()
    S.dagil(i, Y + 12, 80, yon_=(-.7, .7))
    S.soz(Y + 26, None, "404", 60, z=4.5, x=880, y=330)
    p_(a, Y + 16, 8, lean=12, neck=4), kes(a, Y + 26)
    d = diz_(a, Y + 60, 14, lean=14, neck=24, lh=(18, -60, 0))
    a.k(Y + 60, sa=90, sx=26, sy=-46), a.k(d, sa=90, sx=30, sy=-10)
    S.soz(d + 8, a, "I.G!..", 40)
    # bir siyah kare yerden kacar
    K0 = d + 26

    def kacan(dr, t, n):
        if Y + 40 <= t:
            x = 128 + 420 * smooth(K0, K0 + 50, t) if t > K0 else 128
            kare(dr, (x, -6 - (14 * abs(math.sin((t - K0) * .3)) if t > K0 else 0) - 70 * (1 - smooth(Y + 40, Y + 52, t)), 0), 12)
    S.efk.append(kacan)
    S.cek = [(0, dict(x=-30, s=1.6)), (G - 44, dict(x=40, s=1.75)), (K0 - 4, dict(x=60, s=1.75))]
    return S.son(K0 + 58)
