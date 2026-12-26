"""Anlar: yalniz ikililer (6. bolum). KJ-JK, MKR-I.G, siyah-beyaz; ekranda baska kimse yok."""
from an_sahne5 import *  # noqa: F401,F403
from an_sahne5 import T_SORU, T_UNL, TUR, SARI, KAHVE

KR, SR = (0xE0, 0x18, 0x18), (0xC8, 0xC8, 0x20)


def cift_(t):
    return int(t) + int(t) % 2


def gul(f, t, n=4):
    """Kikirdar."""
    kes(f, t)
    for q in range(n):
        f.k(t + 2 + q * 5, chest=-9, neck=-13), f.k(t + 4 + q * 5, chest=11, neck=6)
    f.k(t + n * 5 + 4, chest=4, neck=0)
    return t + n * 5 + 4


def telefon_(S, f, t0, t1, el="hl"):
    S.efk.append(lambda dr, t, n: dr.pk(262, add(f.pose(t)[el], (4 * yon(f, t), -8, 0)), .42, rot=10) if t0 <= t < t1 else None)


# ---------------------------------------------------------------- KJ ve JK
def kj_sira():
    """Sirayla karin yumrugu: KJ yalnizca parmagiyla durter."""
    S = Grup({"JK": (-75, 1), "KJ": (75, -1)}, 50, 27)
    j, k = S.hep
    rahat(j, 0, 1), rahat(k, 0, 1)
    k.k(10, lh=(20, -30, 0)), k.k(16, lh=(10, -44, 0)), k.k(26, lh=(12, -71, 0))      # karnini gosterir
    t = 40
    kes(j, 26), j.k(36, x=-120, lean=-16, rh=(-50, -10, 0), h=84), ayak(j, 26, 34, -110, 1, 36)
    S.vur(j, k, t, "karin", "yok", w=5)
    ust(S, t + 8, k, T_SORU, 12), k.k(t + 10, neck=12), k.k(t + 20, neck=0)
    kes(j, t + 4), rahat(j, t + 6, 6, -110)
    for q in range(5):                                         # elini sallar
        j.k(t + 14 + q * 4, rh=((40, -40, 0), (50, -10, 0))[q % 2])
    S.dizi(t + 14, [248, 45, 248], lambda q: add(j.pose(q)["hr"], (8, -12, 0)), .26, KIRM, 3)
    # KJ'nin sirasi: omuz cevirir, gerilir; JK titrer
    t += 40
    kes(k, t), k.k(t + 6, rh=(40, 30, 0)), k.k(t + 12, rh=(-10, 70, 0)), k.k(t + 18, rh=(-60, 0, 0), lean=-10), k.k(t + 24, rh=(-50, -40, 0))
    S.aura(k, t + 8, t + 46, .5, KIRM)
    ust(S, t + 8, j, T_UNL, 14)
    for q in range(12):
        j.k(t + 12 + q * 3, h=(80, 85)[q % 2], lean=8, rh=(24, -30, 0), lh=(28, -36, 0), neck=(16, 10)[q % 2])
    # yavasca parmak
    k.k(t + 34, x=20, lean=4, rh=(30, -40, 0)), ayak(k, t + 26, t + 34, 20, -1)
    k.touch(t + 46, t + 56, "rh", lambda q: add(j.pose(q)["belly"], (14, 0, 0)), 5)
    carp(S, cift_(t + 48), (-90, -110), 18, 1)
    k.k(t + 64, rh=(-8, -70, 0), lh=(10, -70, 0), lean=0)
    t += 64
    kes(j, t - 4), rahat(j, t - 2, 6), ust(S, t, j, T_SORU, 12)
    e = gul(j, t + 14, 3)
    don(j, e, -1)
    yuru(j, e + 2, -230, 6, 40)
    don(k, e, 1), k.k(e + 8, lh=(30, 0, 0))
    B = cift_(e + 26)
    carp(S, B, (-210, -110), 140, 20, bw=3), S.dizi(B, [285, 9], add(j.pose(B)["belly"], (0, 0, 0)), 1.2, KIRM, 2.4)
    S.firlat(j, B, -1, 620, 300, 24, 0, 2)
    k.k(B + 10, lh=(24, 0, 0)), k.k(B + 24, lh=(12, -70, 0))
    S.cek = [(0, dict(x=-20, s=1.7)), (e, dict(x=-60, s=1.4))]
    return S.son(B + 44)


def kj_hiz():
    """JK isinlanir; KJ her seferinde orada bekliyordur."""
    S = Grup({"JK": (-60, 1), "KJ": (60, -1)}, 51, 28, KUM)
    j, k = S.hep
    rahat(k, 0, 1), rahat(j, 0, 1)
    ust(S, 6, j, T_UNL, 12)
    kes(j, 14), j.k(20, h=70, lean=26, rh=(-30, -40, 0), lh=(34, -30, 0))
    ISK = []
    t = 24
    for n, (x, d) in enumerate(((330, -1), (-330, 1), (270, -1), (-200, 1))):
        S.isinlan(j, t, x, d=1 if x > 0 else -1, c=MOR)
        gard(j, t + 3, 5)
        # KJ coktan orada
        kx = x + (95 if x > 0 else -95)
        S.gizli.append((k, t, t + 1)), koy(k, t, kx, -1 if x > 0 else 1)
        if n == 0:
            rahat(k, t + 1.5, 1), k.k(t + 14, rh=(30, 20, 0)), k.k(t + 20, rh=(20, 30, 0)), k.k(t + 26, rh=(30, 20, 0))    # el sallar
        elif n == 1:
            ISK.append((kx, 1, t, t + 34)), otur_(k, t + 1.5, .5, kx, rh=(26, -10, 0), lh=(30, -14, 0)), telefon_(S, k, t + 1, t + 34)
        elif n == 2:
            kes(k, t + 1.5), k.k(t + 2, h=11, pitch=-88, lean=3, chest=6, neck=16, rh=(14, 60, 0), lh=(4, 66, 0), ra=(4, -99, 0), la=(30, -70, 0), air=1)
            S.yazi(t + 6, "Z", lambda q, kx=kx: (kx + 60, -80 - q % 20, 0), 34, 22)
        else:
            kes(k, t + 1.5), k.k(t + 1.6, h=95, pitch=0, air=0, lean=0), rahat(k, t + 1.6, 1), k.k(t + 4, lean=0, h=97)
        ust(S, t + 10, j, T_UNL, 12)
        t += 34
    for x, s, a, b in ISK:
        sandalye(S, x, s, a, b)
    # JK aldatir: dash yapar gibi durur; KJ gider
    kes(j, t - 8), rahat(j, t - 8, 5), don(j, t - 2, 1)
    j.k(t + 6, h=70, lean=26, rh=(-30, -40, 0), lh=(34, -30, 0))
    S.isinlan(k, t + 8, 330, d=-1, c=KIRM)
    kes(k, t + 11), rahat(k, t + 11, 5)
    kes(j, t + 12), rahat(j, t + 12, 6)
    ust(S, t + 18, k, T_SORU, 14)
    don(j, t + 26, -1)
    e = gul(j, t + 28, 4)
    # arkasindan omzuna dokunur
    S.isinlan(k, t + 36, j.v("x", t + 36) + 96, d=-1, c=KIRM)
    kes(k, t + 39), rahat(k, t + 39, 5)
    k.touch(e + 2, e + 8, "rh", lambda q: add(j.pose(q)["chest"], (12, 0, 0)), 5)
    for q in (e + 3, e + 6):
        j.k(q, lean=0), j.k(q + 1.5, lean=6)
    ust(S, e + 8, j, T_UNL, 14)
    don(j, e + 18, 1), k.k(e + 18, rh=(30, 20, 0)), k.k(e + 24, rh=(20, 32, 0)), k.k(e + 30, rh=(30, 20, 0))
    kes(j, e + 24), sirt(S, j, e + 24, -1, 10, 60)
    S.cek = [(0, dict(x=0, s=1.05))]
    return S.son(e + 52)


def kj_okur():
    """KJ telefona bakarken JK'nin butun vuruslarini tek elle savusturur."""
    S = Grup({"KJ": (0, -1), "JK": (420, -1)}, 52, 31)
    k, j = S.hep
    rahat(k, 0, 1), k.k(0, lh=(28, 4, 0), neck=10)
    telefon_(S, k, 0, 9999)
    e = kos(j, 4, 130, 4, 76)
    t = cift_(e + 8)
    L = ["jab", "kros", "karin", "yuksek", "tersel", "diz", "donen", "kroki", "cekic", "alcak", "dirsek", "omuz"]
    s = 1
    for n, tur in enumerate(L):
        if n in (3, 6, 8, 10):                                  # obur yandan
            s = -s
            S.isinlan(j, t - 7, s * 120, d=-s, c=MOR)
            t = cift_(t + 2)
        S.vur(j, k, t, tur, "yok", w=6, it=0)
        S.stops[t] = 0
        R = add(S.hits[-1][1], (0, 0, 0))
        kes(k, t - 5)
        if yon(k, t) != s:                                      # govdesi kipirdamaz, yalniz kolu
            don(k, t - 4, s)
        k.k(t - 4, lh=(28, 4, 0), neck=10, x=0, h=95, lean=0)
        k.touch(t - 2, t + 2, "rh", lambda q, R=R: R, 2)
        k.k(t + 5, rh=(20, -40, 0))
        t += (10, 9, 11)[n % 3]
        t += t % 2
    kes(j, t), j.k(t + 6, h=76, lean=34, chest=20, neck=16, rh=(10, -66, 0), lh=(20, -64, 0), x=s * 180), ayak(j, t, t + 6, s * 180, -s)
    for q in range(3):
        j.k(t + 10 + q * 8, chest=26, h=74), j.k(t + 14 + q * 8, chest=14, h=79)
    kes(k, t), k.k(t + 6, rh=(-6, -70, 0)), k.k(t + 14, neck=-6), ust(S, t + 14, k, T_SORU, 12)
    # telefonu JK'ye gosterir, JK bakar: fiske
    k.k(t + 24, lh=(66, 0, 0), x=s * 40, neck=4), ayak(k, t + 16, t + 23, s * 40, s)
    kes(j, t + 32), j.k(t + 38, h=92, lean=14, chest=10, neck=10, rh=(-6, -66, 0), lh=(10, -66, 0)), ust(S, t + 34, j, T_SORU, 12)
    F = cift_(t + 54)
    k.k(F - 8, rh=(30, 10, 0)), k.k(F, "hit", rh=(74, 14, 0))
    kes(j, F - 1), j.k(F, x=s * 158)
    carp(S, F, add(j.pose(F)["head"], (-s * 18, 0, 0)), 130, 18, s, bw=4), S.dizi(F, [285, 9], (s * 140, -190, 0), 1.1, KIRM, 2.4)
    S.firlat(j, F, s, 700, 240, 22, 0, 3)
    k.k(F + 12, rh=(-6, -70, 0), lh=(28, 4, 0), neck=10)
    S.cek = [(0, dict(x=40, s=1.35)), (t - 2, dict(x=s * 90, s=1.5))]
    return S.son(F + 40)


def kj_cak():
    """Cak bakalim: KJ hep son anda elini ceker."""
    S = Grup({"JK": (-420, 1), "KJ": (420, -1)}, 53, 27, GOK)
    j, k = S.hep
    e = max(yuru(j, 2, -62, 6, 60), yuru(k, 2, 62, 6, 60))
    rahat(j, e, 5), rahat(k, e, 5)
    t = e + 8
    for n in range(3):
        j.k(t, rh=(-10, 60, 0), lean=-4), k.k(t, rh=(24, 56, 0), lean=0)
        j.k(t + 6, "hit", rh=(70, 20, 0)), j.k(t + 6, lean=14)
        if n == 0:                                              # sacini duzeltir
            k.k(t + 4, rh=(24, 56, 0)), k.k(t + 7, rh=(4, 50, 0), neck=-8)
        elif n == 1:                                            # egilir, ayakkabi
            k.k(t + 4, rh=(24, 56, 0)), k.k(t + 7, h=62, lean=40, rh=(20, -66, 0))
        else:                                                   # arkasini doner
            don(k, t + 4, 1)
        j.k(t + 9, lean=26, x=-46), ayak(j, t + 5, t + 9, -46, 1, 34), j.k(t + 18, rh=(-8, -70, 0), lean=0, x=-62), ayak(j, t + 12, t + 18, -62, 1)
        ust(S, t + 12, j, T_SORU if n < 2 else T_UNL, 12)
        k.k(t + 22, h=96, lean=0, neck=0, rh=(-6, -70, 0))
        don(k, t + 24, -1) if n == 2 else None
        t += 30
    # JK kuser, gider; KJ omzundan cevirir, elini kaldirir: gercek cak, JK ucar
    kes(j, t), don(j, t, -1), j.k(t + 6, neck=20, lean=10)
    e = yuru(j, t + 6, -170, 7, 40)
    q = yuru(k, t + 6, -76, 7, 46)
    k.touch(q + 2, q + 8, "rh", lambda u: add(j.pose(u)["chest"], (10, 0, 0)), 4)
    ust(S, q + 6, j, T_SORU, 10), don(j, q + 14, 1), kes(j, q + 14.5), rahat(j, q + 15, 5)
    k.k(q + 18, rh=(10, 70, 0)), j.k(q + 26, rh=(0, 70, 0), neck=-4)
    for g in range(2):
        j.k(q + 28 + g * 6, h=88), j.k(q + 31 + g * 6, h=98)
    V = cift_(q + 48)
    kes(j, V - 6), kes(k, V - 6), j.k(V - 4, rh=(-20, 60, 0)), k.k(V - 4, rh=(-40, 50, 0), lean=-10)
    mx = (j.v("x", V) + k.v("x", V)) / 2
    j.touch(V, V + 1, "rh", lambda u: (mx - 2, -190, 0), 3), k.touch(V, V + 8, "rh", lambda u: (mx + 2, -190, 0), 3), k.k(V, lean=14)
    carp(S, V, (mx, -190), 170, 24, bw=5), S.dizi(V, [285, 285, 9], (mx, -190, 0), 1.7, KIRM, 2.4)
    S.firlat(j, V + 1, -1, 720, 260, 24, 0, 3)
    S.iz_toz(V + 2, mx - 40, -1, .4)
    rahat(k, V + 14, 8), k.k(V + 28, rh=(26, 0, 0), neck=14), k.k(V + 40, rh=(26, 0, 0)), ust(S, V + 30, k, T_SORU, 16)
    S.cek = [(0, dict(x=0, s=1.25))]
    return S.son(V + 52)


# ---------------------------------------------------------------- MKR ve I.G
def havaya(S, f, t0, t1, tepe, tur=2):
    """Silahini havaya atip doner halde yakalar."""
    f.k(t0, "l", var=1), f.k(t0 + .4, "l", var=0), f.k(t1 - .4, "l", var=0), f.k(t1, "l", var=1)
    a0 = f.v("sa", t0)

    def fn(dr, q, n):
        if t0 + .4 <= q < t1:
            u = (q - t0) / (t1 - t0)
            p = lerp(f.pose(t0)["hr"], f.pose(t1)["hr"], u)
            a = math.radians(a0 + (f.v("sa", t1) - a0) * u + 360 * tur * u * yon(f, t0))
            dr.silah(f.silah, (p[0], p[1] - tepe * 4 * u * (1 - u), 0), (math.cos(a), -math.sin(a), 0), 1 if yon(f, t0) > 0 else -1)
    S.efk.append(fn)


def im_gosteri():
    """Silah gosterisi: sirayla daha havali; mizrak ayaga duser."""
    S = Grup({"M": (-170, 1), "I": (170, -1)}, 54, 27, GECE)
    m, i = S.hep
    rahat(m, 0, 1), rahat(i, 0, 1)
    m.k(0, var=1, sa=70, sx=22, sy=-38), i.k(0, var=1, sa=110, sx=22, sy=-38)
    don(m, 0, 1)
    # MKR: tek elde cevirir
    m.k(8, "l", sa=70), m.k(10, sx=44, sy=-4), m.k(30, "l", sa=70 - 1080), m.k(38, sx=22, sy=-38), m.k(30.01, "l", sa=70)
    S.dongu(12, 30, [300, 301, 302], lambda t: add(m.pose(t)["hr"], (0, 0, 0)), .001, KR)
    ust(S, 22, i, T_SORU, 10)
    # I.G: cevirir + havaya atar
    i.k(44, "l", sa=110), i.k(46, sx=44, sy=-4), i.k(60, "l", sa=110 + 720), i.k(60.01, "l", sa=110), i.k(64, sx=30, sy=30)
    i.k(76, neck=-26), i.k(84, neck=0), i.k(90, sx=22, sy=-38)
    havaya(S, i, 65, 84, 330, 3)
    ust(S, 72, m, T_UNL, 12)
    # MKR: yere vurup atlar, havada donerek
    t = 96
    kes(m, t), m.k(t + 5, h=62, lean=20), m.k(t + 5, air=0), m.k(t + 6, air=1, ra=(-20, -70, 0), la=(26, -60, 0)), yay(m, t + 5, t + 25, -170, 70, 330)
    m.k(t + 5, pitch=0), m.k(t + 24.9, "l", pitch=720), m.k(t + 25, "l", pitch=0), in_(m, t + 25, -170, 1)
    m.k(t + 25, sa=70), m.k(t + 27, "hit", sa=20), m.k(t + 40, sa=70, sx=22, sy=-38)
    S.efk.append(lambda dr, q, n, t=t: dr.savur(m.pose(q)["chest"], 160, -(q - t) * 40, -(q - t) * 40 + 200, 1, 20, KR) if t + 8 <= q < t + 24 else None)
    carp(S, cift_(t + 25), (-170, 0), 60, 9), S.duman(t + 25, -170, .5)
    # I.G hirslanir: cok yuksege atar, eli belinde bekler
    t += 50
    kes(i, t - 6), rahat(i, t - 6, 5), i.k(t, h=70, sy=-60), i.k(t + 3, h=98, sx=30, sy=50, sa=110)
    i.k(t + 3.5, "l", var=1), i.k(t + 4, "l", var=0)
    i.k(t + 10, rh=(16, -40, 0), lh=(-14, -40, 0), neck=-20), i.k(t + 22, neck=0), i.k(t + 28, neck=10)
    H0 = i.pose(t + 3)["hr"]
    D = cift_(t + 56)
    AX = 170 - 24

    def dus(dr, q, n):
        if t + 4 <= q < t + 16:
            dr.silah("g", (H0[0], H0[1] - 60 * (q - t - 3), 0), (0, -1, 0), 1)
        elif D - 8 <= q < D:
            dr.silah("g", (AX, -110 - 90 * (D - q), 0), (0, 1, 0), 1)
        elif q >= D:
            dr.silah("g", (AX + (2 * math.sin(q * 3) if q < D + 10 else 0), -92, 0), (0, 1, 0), 1)
    S.efk.append(dus)
    m.k(t + 6, neck=-26), m.k(t + 44, neck=-26), ust(S, t + 30, m, T_SORU, 12), i.k(t + 48, neck=-20), ust(S, D - 12, i, T_UNL, 10)
    carp(S, D, (AX, -10), 80, 10, bw=2)
    kes(i, D), i.k(D + 3, h=100, rh=(-20, 70, 0), lh=(30, 72, 0), neck=-30, lean=-10)
    S.yazi(D + 2, "OUCH!", (170, -290, 0), 60, 26, BEYAZ)
    for q in range(5):                                          # bir ayak uzerinde ziplar
        i.k(D + 10 + q * 6, h=92, lean=10, rh=(20, -60, 0), lh=(26, -58, 0), neck=(20, -6)[q % 2]), i.k(D + 13 + q * 6, h=99)
    i.step("rf", D + 8, D + 11, 186, lift=20)
    gul(m, D + 14, 5)
    S.cek = [(0, dict(x=0, s=1.3))]
    return S.son(D + 48)


def im_tas():
    """Tirpan tasa saplanir: cekerler, cekerler... tasla birlikte cikar."""
    S = Grup({"M": (-260, 1), "I": (-470, 1)}, 55, 27, KUM)
    m, i = S.hep
    rahat(i, 0, 1)
    m.k(0, var=1, sa=80, sx=20, sy=-36, iki=1)
    TX, V = 70, 26
    CIK = [9999]
    ac = math.radians(-62)
    tirp = lambda dr, p, a: dr.silah("t", p, (math.cos(a), -math.sin(a), 0), 1)
    sar = lambda t: 3 * math.sin(t * 2.6) if 60 <= t < CIK[0] else 0
    P0 = (TX - 62, -150, 0)

    def tas(dr, t, n):
        if V <= t < CIK[0]:
            tirp(dr, add(P0, (sar(t), 0, 0)), ac)
        if t < CIK[0]:                                          # agiz kayanin icinde kalir
            dr.pk(144, (TX + 50 + sar(t) * .4, 6, 0), 1.0, (0x7C, 0x76, 0x70))
    S.efk.append(tas)
    e = kos(m, 4, -110, 4, 70)
    m.k(V - 5, sa=130, sx=-10, sy=30, lean=-14), m.k(V, "hit", sa=-40), m.k(V, lean=26, sx=40, sy=0, h=80)
    m.k(V + .5, "l", var=1), m.k(V + 1, "l", var=0)
    carp(S, V, (TX - 20, -70), 90, 12, bw=2), S.dizi(V, [350, 349], (TX - 10, -80, 0), .8, BLACK, 2.4)
    kes(m, V + 2), rahat(m, V + 8, 6), ust(S, V + 12, m, T_SORU, 12)
    # tutar, ceker
    mx = TX - 62 - 92
    sap = lambda d: (lambda t: add(P0, (-34 * math.cos(ac) + sar(t) + d, 34 * math.sin(ac) - d * .3, 0)))
    T = 54
    m.k(T, x=mx, h=88), ayak(m, V + 16, T, mx, 1, 32)
    C1 = 190
    m.touch(T, C1, "rh", sap(0), 4), m.touch(T, C1, "lh", sap(-12), 4)
    for q in range(T + 6, C1, 6):
        g = (q // 6) % 2
        m.k(q, lean=(-16, -30)[g], h=(84, 74)[g], neck=(4, 20)[g])
    S.efk.append(lambda dr, t, n: [dr.top(add(m.pose(t)["head"], (g * 16, -30 - (t * 6 + g * 13) % 40, 0)), 4, (0x50, 0xA0, 0xF0)) for g in (-1, 1)] if T + 14 <= t < C1 else None)
    # I.G guler, sonra belinden tutup ceker
    gul(i, 72, 4), ust(S, 100, m, T_UNL, 12)
    e = kos(i, 104, mx - 92, 4, 70)
    kes(i, e), i.k(e + 5, rh=(60, -34, 0), lh=(56, -44, 0), lean=8)
    i.touch(e + 6, C1, "rh", lambda t: add(m.pose(t)["belly"], (-8, 0, 0)), 3), i.touch(e + 6, C1, "lh", lambda t: add(m.pose(t)["belly"], (-10, 10, 0)), 3)
    for q in range(int(e) + 12, C1, 6):
        g = (q // 6) % 2
        i.k(q, lean=(-14, -28)[g], h=(86, 76)[g], neck=(4, 18)[g])
    S.aura(m, 146, C1, .5, KR), S.aura(i, 152, C1, .5, SR)
    CIK[0] = C1
    carp(S, C1, (TX - 20, -90), 110, 14, bw=3)
    for f in (m, i):
        f.pins = [(a, min(c, C1), *z) for a, c, *z in f.pins]
    S.firlat(m, C1, -1, 190, 60, 10, 20), S.firlat(i, C1, -1, 170, 40, 9, 20)
    # tirpan + ucundaki kaya havada; golge; ustlerine
    D = cift_(C1 + 46)
    dx = mx - 210

    def ucan(dr, t, n):
        if C1 <= t < C1 + 18:
            u = (t - C1) / 18
            p = (TX - 62 + (dx - TX + 62) * u * .6, -150 - 760 * u, 0)
            a = ac + 7 * u
        elif D - 8 <= t < D:
            p, a = (dx, -210 - 90 * (D - t), 0), math.radians(-90)
        elif t >= D:
            p, a = (dx, -196, 0), math.radians(-90)
        else:
            return dr.seg((dx - 3 * (t - C1 - 18), 3, 0), (dx + 3 * (t - C1 - 18), 3, 0), 9, (0x9A, 0x8C, 0x70)) if t < D else None
        tirp(dr, p, a)
        dr.pk(144, (p[0] + 90 * math.cos(a) + 50, p[1] - 90 * math.sin(a) + 76, 0), 1.0, (0x7C, 0x76, 0x70))
    S.efk.append(ucan)
    for f in (m, i):
        ust(S, D - 16, f, T_UNL, 12)
    carp(S, D, (dx, -30), 160, 24, bw=4), S.duman(D, dx - 70, 1.0), S.duman(D + 2, dx + 100, 1.0)
    S.cek = [(0, dict(x=-150, s=1.25)), (C1 - 4, dict(x=-190, s=1.1))]
    return S.son(D + 40)


def im_elma():
    """Kafada elma: I.G mizrak atar; sonra MKR'nin tirpani bumerang gibi doner."""
    S = Grup({"I": (-380, 1), "M": (330, -1)}, 56, 28, YESIL)
    i, m = S.hep
    rahat(m, 0, 1), rahat(i, 0, 1)
    i.k(0, var=1, sa=70, sx=20, sy=-36)
    KE = [9999, 9999]
    elma = lambda dr, p, r=13: (dr.top(p, r, (0xD0, 0x28, 0x28)), dr.seg(add(p, (0, -r, 0)), add(p, (4, -r - 9, 0)), 4, KAHVE)) and None
    S.arka_.append(lambda dr, t, n: (dr.seg((430, 6, 0), (430, -280, 0), 60, KAHVE), dr.seg((-480, 6, 0), (-480, -280, 0), 60, KAHVE)) and None)

    def at_(f, tur, t, hedef, ang=0):
        """Duz atis; saplanir."""
        d = yon(f, t)
        f.k(t - 9, sx=-40, sy=26, sa=8 if d > 0 else 172, lean=-14, h=86), f.k(t, "hit", sx=62, sy=14), f.k(t, lean=22), f.k(t + .3, "l", var=1), f.k(t + .6, "l", var=0)
        p0 = f.pose(t)["hr"]
        n_ = 6

        def fn(dr, q, k_):
            if t + .5 <= q:
                u = min(1, (q - t) / n_)
                a = math.radians(ang + (3 * math.sin(q * 3) if t + n_ <= q < t + n_ + 8 else 0))
                dr.silah(tur, lerp(p0, hedef, u), (d * math.cos(a), -math.sin(a), 0), 1)
        S.efk.append(fn)
        return t + n_

    def yeni(f, t):
        """Arkasindan yeni mizrak alir."""
        f.k(t, rh=(-40, -20, 0)), f.k(t + 5, "l", var=0), f.k(t + 5.5, "l", var=1), f.k(t + 5.5, sa=70, sx=-20, sy=-30), f.k(t + 11, sx=20, sy=-36, lean=2, h=95)
    don(m, 0, -1)
    K1 = lambda t: add(m.pose(t)["head"], (0, -32, 0))
    # 1: bacak arasi  2: burnunun ucu  3: elma
    T = 24
    a = at_(i, "g", T, (300, -60, 0), -8)
    ust(S, a, m, T_UNL, 10), carp(S, cift_(a), (400, -60), 40, 4)
    m.k(a, h=97), m.k(a + 3, h=99, rf=(352, 0, 0), lf=(296, 0, 0)), m.k(a + 10, h=94)
    yeni(i, a + 10)
    a = at_(i, "g", a + 36, (300, -246, 0), 0)
    carp(S, cift_(a), (400, -246), 40, 4)
    m.k(a - 2, h=94), m.k(a, h=74, neck=-6), m.k(a + 14, h=94, neck=0), ust(S, a, m, T_UNL, 10)
    KE[0] = a
    # elma havada kalir, tekrar kafasina duser
    yeni(i, a + 10)
    b = a
    c = at_(i, "g", a + 38, (298, -238, 0), 0)
    KE[1] = c
    carp(S, cift_(c), (330, -238), 80, 10, bw=2)
    S.efk.append(lambda dr, q, n: elma(dr, K1(q) if q < b - 1 or q > b + 9 else (330, -218 - 26 * math.sin(math.pi * (q - b + 1) / 10), 0)) if q < c else [dr.top((330 + g * 7 * (q - c), -236 - 8 * (q - c) + .9 * (q - c) ** 2 + 6 * g, 0), 6, (0xD0, 0x28, 0x28)) for g in (-2, -1, 1, 2)] and None if q < c + 20 else None)
    i.k(c + 6, rh=(10, 74, 0), lh=(-8, 72, 0), lean=0, h=97), i.k(c + 24, rh=(-6, -70, 0), lh=(10, -70, 0))
    # simdi I.G'nin kafasinda elma: MKR tirpan atar; iskalar, tirpan arkadan doner
    t = c + 30
    i.k(t + 6, neck=0), m.k(t, "l", var=0), m.k(t + 1, "l", var=1), m.k(t + 1, sa=110, sx=20, sy=-36)
    S.dizi(t, [45, 47, 49], lambda q: add(m.pose(q)["hr"], (0, -20, 0)), .4, BEYAZ, 2)
    K2 = lambda q: add(i.pose(q)["head"], (0, -32, 0))
    A = t + 22
    kes(m, t + 6), m.k(A - 8, sx=-40, sy=20, sa=172, lean=-16, h=84), m.k(A, "hit", sx=60, sy=20), m.k(A, lean=24), m.k(A + .3, "l", var=1), m.k(A + .6, "l", var=0), m.k(A + 14, lean=0, h=95, rh=(-6, -70, 0))
    p0 = m.pose(A)["hr"]
    G = cift_(A + 44)

    def bum(dr, q, n):
        if A + .5 <= q < G:
            if q < A + 14:
                u = (q - A) / 14
                p = lerp(p0, (-800, -330, 0), u)
            elif q > G - 12:
                p = lerp((-800, -150, 0), (-420, -150, 0), (q - G + 12) / 12)
            else:
                return
            a = q * 1.1
            dr.silah("t", p, (math.cos(a), -math.sin(a), 0), 1)
        elif q >= G:
            u = min(1, (q - G) / 12)
            a = q * 1.1 if u < 1 else 0
            dr.silah("t", (-420 + 120 * u, -150 * (1 - u) - 120 * math.sin(math.pi * u) - 4, 0), (math.cos(a), -math.sin(a), 0), 1)
    S.efk.append(bum)
    S.efk.append(lambda dr, q, n: elma(dr, K2(q) if q < G else (-200 + 22 * (q - G), min(-13, -230 - 10 * (q - G) + 1.4 * (q - G) ** 2), 0)) if t + 2 <= q < G + 18 else None)
    i.k(A + 4, h=97), i.k(A + 6, h=88), i.k(A + 16, h=95), gul(i, A + 18, 3) if 0 else None
    m.k(A + 22, neck=10), ust(S, A + 20, m, T_SORU, 14)
    i.k(A + 22, rh=(30, -10, 0), lh=(36, -10, 0)), i.k(A + 30, rh=(-6, -70, 0), lh=(10, -70, 0))
    ust(S, G - 9, i, T_SORU, 8)
    carp(S, G, (-400, -160), 110, 16, 1, bw=3)
    don(i, G - 1, 1)
    kes(i, G), i.k(G + 1, air=0), i.k(G + 2.5, air=1, ra=(0, -96, 0), la=(6, -96, 0), rh=(4, 75, 0), lh=(-4, 74, 0)), i.k(G + 5, h=74), i.k(G + 11, "l", pitch=88, h=12, x=-250), i.k(G, pitch=0)
    S.efk.append(("toz", G + 11, -170, 1))
    # MKR elmayi yakalar, isirir
    m.k(G + 14, rh=(40, -30, 0), lean=8), m.k(G + 24, rh=(18, 30, 0), neck=8, lean=0), m.k(G + 30, neck=-4), m.k(G + 36, neck=8)
    S.efk.append(lambda dr, q, n: elma(dr, add(m.pose(q)["hr"], (-6, -8, 0))) if q >= G + 18 else None)
    S.cek = [(0, dict(x=-20, s=1.05))]
    return S.son(G + 48)


def im_yumruk():
    """Silahsiz hizli dovus; el sikisma tuzagi."""
    S = Grup({"M": (-300, 1), "I": (300, -1)}, 57, 31)
    m, i = S.hep
    m.k(0, var=1, sa=80, sx=20, sy=-36), i.k(0, var=1, sa=100, sx=20, sy=-36)
    # silahlarini atarlar
    for f, d in ((m, -1), (i, 1)):
        f.k(6, sx=40, sy=10), f.k(8, "l", var=1), f.k(8.5, "l", var=0), f.k(16, rh=(20, -30, 0))
        p0 = f.pose(8)["hr"]
        S.efk.append(lambda dr, q, n, f=f, d=d, p0=p0: dr.silah(f.silah, (p0[0] + d * min(1, (q - 8) / 12) * 200, p0[1] - 140 * math.sin(math.pi * min(1, (q - 8) / 12)) + (-6 - p0[1]) * min(1, (q - 8) / 12), 0), (math.cos((q - 8) * .5 if q < 20 else 0), math.sin((q - 8) * .5 if q < 20 else 0), 0), 1) if q >= 8.5 else None)
    kos(m, 18, -66, 4, 78), kos(i, 18, 66, 4, 78)
    t = 30
    t = S.seri(m, i, t, [("jab", "blok"), ("kros", "blok"), ("karin",)], 11)
    t = S.seri(i, m, t, [("dirsek",), ("kroki", "blok"), ("diz",), ("aparkat",)], 11)
    t = S.seri(m, i, t, [("supur", "yok"), ], 14)
    kes(i, t - 6), zipla(i, t - 8, 14, m.v("x", t) - 110, 260, 1)
    don(m, t + 10, -1)
    t = S.seri(i, m, t + 10, [("tersel",), ("yuksek", "blok"), ("itme", "", dict(it=70))], 12)
    kos(m, t + 10, i.v("x", t + 10) + 120, 4, 80)
    t = S.seri(m, i, t + 16, [("omuz",), ("kafa",), ("cekic", "blok"), ("donen", (150, 180, 18), dict(agir=1, w=7))], 12)
    S.bw[t] = 3
    # MKR elini uzatir; I.G tutar, ceker: omuzdan atar
    s = yon(m, t)
    ix = i.v("x", t + 32)
    e = yuru(m, t + 14, ix - s * 150, 5, 50) if abs(m.v("x", t + 14) - ix + s * 150) > 30 else t + 18
    e2 = S.kalk(i, max(e, t + 34), "otur")
    z = max(e, e2) + 2
    x = i.v("x", z)
    don(i, z, -s), rahat(i, z + 1, 5)
    kes(m, z), m.k(z + 8, x=x - s * 118, rh=(60, -20, 0), lean=8), ayak(m, z, z + 7, x - s * 118, s)
    ust(S, z + 10, i, T_SORU, 12)
    H_ = lambda q: (x - s * 58, -124, 0)
    m.touch(z + 10, z + 34, "rh", H_, 4), i.touch(z + 26, z + 34, "rh", H_, 5)
    for q in (z + 28, z + 31):
        carp(S, cift_(q), (x - s * 58, -124), 14, 1, stop=0)
    V = cift_(z + 36)
    kes(i, V), i.k(V + 3, lean=40, h=70, rh=(20, 60, 0), lh=(30, 50, 0)), ayak(i, V, V + 4, x, -s, 40)
    kes(m, V), m.k(V + .5, air=1), m.k(V + 3, ra=(-10, -90, 0), la=(16, -86, 0), rh=(30, 60, 0), lh=(40, 50, 0)), yay(m, V, V + 14, x + s * 190, 13, 290), m.k(V, pitch=0), m.k(V + 14, "l", pitch=270)
    L = V + 14
    m.k(L, "l", pitch=270), m.k(L + .01, "l", pitch=-90), m.k(L + 4, h=22), m.k(L + 8, h=10, rh=(30, 50, 0), lh=(10, 70, 0))
    S.efk.append(("toz", L, x + s * 190, s)), carp(S, cift_(L), (x + s * 190, 0), 120, 20, bw=3)
    rahat(i, L + 6, 8), don(i, L + 16, s), gul(i, L + 18, 3)
    S.cek = [(0, dict(max=1.2)), (30, dict(max=1.5, min=.8)), (t + 12, dict(max=1.5))]
    return S.son(L + 46)


# ---------------------------------------------------------------- siyah ve beyaz
def sb_mim():
    """Gorunmez duvar: beyaz pandomim yapar, siyah gercekten carpar."""
    S = Grup({"B": (90, -1), "S": (-520, 1)}, 58, 27, PEMBE)
    b, s = S.hep
    rahat(b, 0, 1)
    WX = 20
    # beyaz avuclariyla duvari yoklar
    for q in range(7):
        y = (-196, -150, -110)[q % 3]
        a = 6 + q * 9
        b.touch(a + 3, a + 7, "rh" if q % 2 else "lh", lambda t, y=y: (WX + 8, y, 0), 3)
        S.dizi(a + 4, [45], (WX, y, 0), .22, BEYAZ, 3)
    e = yuru(s, 6, -110, 6, 52)
    kes(s, e), rahat(s, e, 5), ust(S, e + 4, s, T_SORU, 14)
    gul(s, e + 16, 2)
    t = e + 32
    # siyah yumruk atar: TOK
    V = cift_(t + 6)
    kes(s, t - 2), s.k(V - 4, rh=(-30, -20, 0), lean=-8, x=-96), s.k(V, lean=14), s.touch(V, V + 3, "rh", lambda q: (WX - 8, -150, 0), 3), ayak(s, t - 2, V - 1, -92, 1), s.k(V, x=-70)
    carp(S, V, (WX, -150), 60, 6), S.yazi(V, "TOK", (WX, -270, 0), 40, 12)
    for q in range(5):
        s.k(V + 8 + q * 4, rh=((30, -50, 0), (40, -20, 0))[q % 2], lean=-6, neck=-10)
    b.k(V + 6, rh=(-6, -70, 0), lh=(10, -70, 0)), b.k(V + 14, neck=10)
    ust(S, V + 8, s, T_UNL, 12)
    # geriler, tam hiz dalar: cama yapisir, kayar
    don(s, V + 30, -1)
    e = kos(s, V + 31, -470, 4, 88)
    don(s, e, 1), kes(s, e + 1), s.k(e + 8, h=68, lean=24, rh=(-30, -40, 0), lh=(34, -30, 0)), ayak(s, e + 1, e + 7, -470, 1, 40)
    C = cift_(kos(s, e + 12, WX - 34, 4, 92))
    carp(S, C, (WX, -140), 130, 18, bw=3)
    kes(s, C), s.k(C + .5, air=0), s.k(C + 1.5, air=1, lean=0, chest=0, neck=-10, h=100, x=WX - 20, rh=(20, 70, 0), lh=(10, 74, 0), ra=(16, -80, 0), la=(6, -94, 0))
    s.k(C + 14, h=100), s.k(C + 34, h=40, ra=(20, -36, 0), la=(26, -30, 0)), s.k(C + 40, h=16, lean=-10, ra=(60, -10, 0), la=(66, -6, 0))
    S.efk.append(lambda dr, q, n: [dr.seg((WX - 2, -160 + 30 * g, 0), (WX + 4 * (g % 2) - 2, -130 + 30 * g, 0), 4, BEYAZ) for g in range(4)] and None if C <= q < C + 40 else None)
    ust(S, C + 8, b, T_UNL, 14)
    # beyaz omuz silker, "duvarin" icinden yuruyup gecer
    b.k(C + 26, rh=(30, -10, 0), lh=(36, -10, 0)), b.k(C + 34, rh=(-6, -70, 0), lh=(10, -70, 0))
    e = yuru(b, C + 44, -330, 6, 54)
    ust(S, C + 60, s, T_SORU, 14), s.k(C + 60, neck=-20)
    don(s, C + 62, -1) if 0 else None
    # siyah kalkar, elini uzatir: yine TOK
    q = C + 74
    s.k(q, h=50, lean=30, ra=(-20, -46, 0), la=(26, -46, 0), rh=(10, -50, 0)), s.k(q + 1, air=1, rf=(WX - 110, 0, 0), lf=(WX - 60, 0, 0), x=WX - 84), s.k(q + 1.1, air=0), s.k(q + 9, h=95, lean=0, neck=0, rh=(-6, -70, 0), lh=(10, -70, 0))
    s.touch(q + 16, q + 19, "rh", lambda u: (WX - 8, -150, 0), 3), carp(S, cift_(q + 16), (WX, -150), 34, 3), S.yazi(q + 16, "TOK", (WX, -270, 0), 40, 12)
    s.k(q + 26, rh=(-6, -70, 0)), ust(S, q + 24, s, T_SORU, 18)
    S.cek = [(0, dict(x=-60, s=1.2))]
    return S.son(q + 46)


def sb_semsiye():
    """Yagmur, tek semsiye: kapisirlar; simsek semsiyeyi tutana duser."""
    S = Grup({"B": (90, -1), "S": (-440, 1)}, 59, 27, GECE)
    b, s = S.hep
    rahat(b, 0, 1), b.k(0, rh=(20, 6, 0))
    SAH = [(0, b)]                                              # (t, tutan)
    kim = lambda t: [f for a, f in SAH if a <= t][-1]
    SON = [9999]

    def sems(dr, t, n):
        f = kim(t)
        h = f.pose(t)["hr"]
        for a, g in SAH[1:]:                                    # elden ele gecis
            if a <= t < a + 4:
                eski = [q for u, q in SAH if u < a][-1]
                h = lerp(eski.pose(t)["hr"], g.pose(t)["hr"], (t - a) / 4)
        c = (0xD0, 0x30, 0x40) if t < SON[0] else (0x20, 0x20, 0x24)
        dr.seg(add(h, (0, 24, 0)), add(h, (0, -110, 0)), 6, (0x9A, 0x9A, 0xA4))
        if t < SON[0]:
            for g in range(-3, 4):
                dr.seg(add(h, (g * 24, -96 - 18 * math.cos(g * .42), 0)), add(h, (g * 12, -128, 0)), 30, c)
            dr.seg(add(h, (0, -130, 0)), add(h, (0, -156, 0)), 6, (0x9A, 0x9A, 0xA4))
        else:                                                   # yalniz teller
            for g in range(-3, 4):
                dr.seg(add(h, (g * 26, -70, 0)), add(h, (0, -112, 0)), 3, (0x9A, 0x9A, 0xA4))

    def yagmur(dr, t, n):
        r = random.Random(n * 13)
        k_ = kim(t).pose(t)["hr"]
        for _ in range(46):
            x, y = r.uniform(-560, 560), -r.uniform(0, 640)
            if t < SON[0] and abs(x - k_[0]) < 90 and y > k_[1] - 130:
                continue
            dr.seg((x, y, 0), (x - 8, y + 34, 0), 3, (0x8C, 0xB4, 0xE0))
    S.arka_.append(yagmur)
    S.efk.append(sems)
    e = kos(s, 6, -60, 4, 70)                                   # siyah islanarak gelir, altina girer
    kes(s, e), rahat(s, e, 5), s.k(e + 8, x=10), ayak(s, e + 5, e + 11, 10, 1), don(s, e + 2, 1)
    b.k(e + 10, neck=-6), ust(S, e + 12, b, T_SORU, 12)
    # beyaz kalcayla iter
    t = cift_(e + 32)
    b.k(t - 4, lean=-10), b.k(t, lean=18, x=70), carp(S, t, (40, -100), 40, 4)
    S.tepki(s, t, "yuz", -1, 110), b.k(t + 8, lean=0, x=90)
    ust(S, t + 6, s, T_UNL, 12)
    # siyah semsiyeyi kapar
    t2 = t + 24
    q = kos(s, t2, 0, 4, 60)
    kes(s, q), s.k(q + 4, rh=(66, 20, 0), lean=14), s.k(q + 12, rh=(18, 10, 0), lean=0, x=-60), ayak(s, q + 4, q + 12, -60, 1)
    SAH.append((q + 4, s))
    b.k(q + 5, rh=(60, 0, 0), lean=10), b.k(q + 14, rh=(-6, -70, 0), lean=0), ust(S, q + 8, b, T_UNL, 12)
    gul(s, q + 14, 2), s.k(q + 26, rh=(18, 10, 0))
    # cekisme: ikisi de tutar
    c = q + 30
    e = kos(b, c, 40, 4, 60) if b.v("x", c) > 100 else c + 4
    kes(b, e), b.k(e + 4, x=30, rh=(50, 0, 0)), ayak(b, e, e + 4, 30, -1, 34)
    W0_ = lambda u: add(s.pose(u)["hr"], (8, 14, 0))
    b.touch(e + 5, e + 30, "rh", W0_, 2)
    for g in range(5):
        s.k(e + 7 + g * 5, lean=(-16, 12)[g % 2], x=-60 + (-14, 10)[g % 2]), b.k(e + 7 + g * 5, lean=(12, -16)[g % 2])
    # beyaz birden birakir, geri cekilir, bekler
    z = e + 32
    kes(b, z), b.k(z + 6, x=190, lean=0, rh=(-6, -70, 0), h=95), ayak(b, z, z + 7, 190, -1), b.k(z + 14, neck=-26)
    kes(s, z), s.k(z + 4, lean=0, rh=(10, 50, 0), h=97, x=-60), gul(s, z + 8, 2), s.k(z + 12, rh=(10, 50, 0)), s.k(z + 30, rh=(10, 50, 0))
    F = cift_(z + 34)
    SON[0] = F
    r = random.Random(8)
    ZZ = [(s.pose(F)["hr"][0] + (0 if g == 0 else r.uniform(-60, 60)), s.pose(F)["hr"][1] - 150 - 90 * g, 0) for g in range(7)]
    S.efk.append(lambda dr, q, n: [dr.seg(a, d_, 22 if n % 2 else 12, SARI if n % 2 else BEYAZ) for a, d_ in zip(ZZ, ZZ[1:])] and None if F <= q < F + 7 else None)
    carp(S, F, (-50, -200), 170, 24, bw=5), S.dizi(F, ELEK * 2, (-60, 0, 0), .8, SARI, 2)

    def kul(dr, q, n):
        if q >= F:
            R = s.pose(q)
            for g in range(-3, 4):
                dr.seg(add(R["head"], (g * 5, -12, 0)), add(R["head"], (g * 9, -40 - 5 * (g % 2), 0)), 4, BLACK)
            for g in (4, 12):
                dr.top(add(R["head"], (yon(s, q) * g, -3, 0)), 4, BEYAZ)
            if (q - F) % 26 < 16:
                dr.pk(SUI[int((q - F) % 26 / 3)], add(R["head"], (0, -34, 0)), .12, (0x90, 0x90, 0x98))
    S.efk.append(kul)
    kes(s, F), s.k(F + 3, h=99, lh=(60, 20, 0), rh=(10, 60, 0)), s.k(F + 14, h=94, lh=(12, -70, 0), rh=(14, 40, 0), neck=0)
    kes(b, F), b.k(F + 4, neck=0, lean=-10), rahat(b, F + 14, 6)
    # beyaz arkasindan yeni semsiye cikarir
    b.k(F + 28, rh=(-30, -50, 0)), b.k(F + 36, rh=(18, 10, 0))
    S.efk.append(lambda dr, q, n: [dr.seg(add(b.pose(q)["hr"], (0, 24, 0)), add(b.pose(q)["hr"], (0, -110, 0)), 6, (0x9A, 0x9A, 0xA4))] + [dr.seg(add(b.pose(q)["hr"], (g * 24, -96 - 18 * math.cos(g * .42), 0)), add(b.pose(q)["hr"], (g * 12, -128, 0)), 30, (0x30, 0x80, 0xD0)) for g in range(-3, 4)] and None if q >= F + 31 else None)
    ust(S, F + 40, s, T_UNL, 14)
    don(b, F + 48, 1), yuru(b, F + 49, 420, 6, 56, rh=(18, 10, 0))
    S.cek = [(0, dict(x=10, s=1.25))]
    return S.son(F + 74)


def sb_balon():
    """Balon: siyah ucar, beyaz bacagina asilir; sonra balon patlar."""
    S = Grup({"B": (150, -1), "S": (-60, 1)}, 60, 26, GOK)
    b, s = S.hep
    rahat(b, 0, 1), rahat(s, 0, 1)
    KAL, POP = 74, 196
    s.k(0, rh=(30, 0, 0))
    yari = lambda t: 8 + 14 * sum(smooth(a, a + 8, t) for a in (10, 24, 38, 52))
    # sisirir
    for a in (10, 24, 38, 52):
        s.k(a - 4, chest=-14, neck=-20, rh=(24, 34, 0)), s.k(a + 6, chest=16, neck=6, rh=(28, 36, 0))
    ust(S, 30, b, T_SORU, 12), ust(S, 56, b, T_UNL, 12)
    s.k(64, chest=0, neck=0, rh=(8, 74, 0))
    # bulutlar asagi akar: yukselme hissi
    Z = lambda t: 1500 * smooth(KAL, POP, t) ** 1.0 if t < POP else max(0, 1500 - 5.2 * (t - POP) ** 2)

    def gok(dr, t, n):
        for x, y, w in ((-420, 500, 60), (330, 760, 80), (-300, 1050, 70), (400, 1300, 64), (-120, 1650, 80), (260, 1900, 70)):
            for g in (-1, 0, 1):
                dr.top((x + g * w * .9, -y - (0 if g else w * .4), 0), w, BEYAZ)
    S.arka_.append(gok)

    def balon(dr, t, n):
        if t >= POP:
            return
        r = yari(t)
        h = s.pose(t)["hr"]
        c = add(h, (4 if t > 62 else 10, -r - (4 if t < 62 else 60), 0))
        if t >= 62:
            dr.seg(h, add(c, (0, r, 0)), 3, BLACK)
        dr.top(c, r, (0xE0, 0x30, 0x40)), dr.top(add(c, (-r * .35, -r * .35, 0)), r * .18, BEYAZ)
    S.efk.append(balon)
    # yukselir: zem kanaliyla butun govde
    s.k(KAL - 2, air=0), s.k(KAL, air=1, ra=(-6, -96, 0), la=(6, -95, 0)), s.k(KAL, zem=0)
    b_t = 100                                                   # beyaz ziplayip bacagina asilir
    for q in range(KAL, POP + 1, 3):
        s.k(q, "l", zem=Z(q))
    for q in range(KAL, POP, 14):
        s.k(q, ra=(-16, -90, 0), la=(16, -88, 0), lh=(30, 30, 0)), s.k(q + 7, ra=(10, -92, 0), la=(-10, -94, 0), lh=(-20, 40, 0))
    kes(s, POP), ust(S, KAL + 6, s, T_UNL, 12)
    tj = KAL + 14
    kos(b, KAL + 2, 10, 4, 70)
    b.k(tj, h=66), b.k(tj, air=0), b.k(tj + 1, air=1, ra=(-10, -90, 0), la=(12, -86, 0))
    G = tj + 8
    b.k(G, x=-58, rh=(6, 76, 0), lh=(-2, 74, 0), lean=0, chest=0, neck=-14)
    altz = lambda q: Z(q) - 178 + 6 * math.sin(q * .3)
    b.k(tj, zem=0)
    for q in range(int(G), POP + 1, 3):
        b.k(q, "l", zem=max(0, altz(q)))
    b.k(G, h=97)
    for q in range(int(G) + 6, POP, 14):
        b.k(q, ra=(-24, -86, 0), la=(20, -88, 0)), b.k(q + 7, ra=(16, -90, 0), la=(-18, -88, 0))
    # siyah bacagini sallar, beyazi atmaya calisir; sonra tirnagiyla (toplu igne) beyaz balonu isaret eder
    ust(S, 128, s, T_UNL, 12), ust(S, 150, b, T_UNL, 12)
    s.k(170, neck=20), s.k(178, neck=-20), s.k(188, neck=-24)
    # kus: igne gagali
    S.efk.append(lambda dr, q, n: (lambda p: (dr.seg(p, add(p, (34, 0, 0)), 20, (0x30, 0x30, 0x36), wb=12), dr.top(add(p, (-4, -8, 0)), 12, (0x30, 0x30, 0x36)), dr.seg(add(p, (-14, -8, 0)), add(p, (-34, -4, 0)), 6, SARI, wb=2), dr.seg(add(p, (16, -4, 0)), add(p, (22, -34 if n % 4 < 2 else 20, 0)), 10, (0x50, 0x50, 0x58))))((-40 + 700 * (POP - q) / 26, -Z(POP) - 330, 0)) and None if POP - 26 <= q < POP + 1 else None)
    carp(S, POP, (-50, -Z(POP) - 330), 130, 12, bw=3), S.yazi(POP, "POP!", (60, -Z(POP) - 420, 0), 70, 14, KIRM)
    # duserler
    Y = POP + 18
    s.k(POP + 6, rh=(-40, 60, 0), lh=(46, 56, 0), ra=(-30, -80, 0), la=(36, -76, 0))
    kes(b, POP), b.k(POP + 6, rh=(-40, 60, 0), lh=(46, 56, 0), ra=(-30, -80, 0), la=(36, -76, 0))
    s.k(POP + 12, zem=Z(POP) - 160), s.k(Y, "l", zem=Z(POP) - 1100), b.k(POP + 12, zem=altz(POP) - 160), b.k(Y, "l", zem=altz(POP) - 1100)
    # yerde kesme: beyaz once duser, siyah ustune
    K_ = Y + 1
    for f, t, x in ((b, K_ + 12, 60), (s, K_ + 30, -90)):
        koy(f, K_ - .5, x, zem=0, h=1000, pitch=-90, air=1)
        f.k(t - 9, "l", h=1000), f.k(t, "l", h=13)
        S.yere(f, t, x, 1, 0)
        carp(S, cift_(t), (x, 0), 100, 16, bw=1), S.duman(t, x, .8)
    S.arka_.append(lambda dr, q, n: cracks(dr, -10, (q - K_ - 12) / 2, 13, 260, 4, BLACK, 9) if q >= K_ + 12 else None)
    # kucuk balon parcasi suzulur
    S.efk.append(lambda dr, q, n: dr.pk(147, (-20 + 40 * math.sin(q * .16), min(4, -560 + 9 * (q - K_ - 20)), 0), .12, (0xE0, 0x30, 0x40), rot=30 * math.sin(q * .16)) if q >= K_ + 20 else None)
    b.k(K_ + 50, rh=(40, 40, 0)), b.k(K_ + 58, rh=(60, 20, 0))
    S.cek = [(0, dict(x=20, s=1.15)), (KAL + 10, dict(kim=[s], yol=lambda t: (-10, -max(Z(t), 0) - 150 if t < POP else -Z(POP) - 150 + 0, .95))), (K_, dict(x=0, s=1.1))]
    return S.son(K_ + 74)


def sb_dovus():
    """Hizli siyah-beyaz dovusu; kazanan arkasini doner."""
    S = Grup({"S": (-330, 1), "B": (330, -1)}, 61, 32)
    s, b = S.hep
    kos(s, 3, -70, 4, 78), kos(b, 3, 70, 4, 78)
    t = 14
    t = S.seri(s, b, t, [("kros", "blok"), ("jab",), ("alcak",)], 11)
    t = S.seri(b, s, t, [("karin",), ("kroki",), ("yuksek", "blok")], 11)
    # siyah egilip altindan gecer
    q = cift_(t + 14)
    S.vur(b, s, q, "donen", "egil", w=7, bos=1)
    t = S.seri(s, b, q + 2, [("diz",), ("dirsek",), ("cift", "", dict(it=110))], 11)
    # beyaz geri kayar, ilerleyip ucan tekme; siyah yakalar, savurur
    kes(b, t + 12)
    d = yon(b, t + 12)
    V = cift_(t + 34)
    b.k(t + 16, h=62, lean=24), b.k(t + 16, air=0), b.k(t + 17, air=1, ra=(20, -50, 0), la=(-10, -70, 0))
    yay(b, t + 16, V, s.v("x", V) - d * 118, 120, 230), b.k(V, "hit", ra=(94, -20, 0)), b.k(V, lean=-30, rh=(-30, -40, 0), lh=(20, -50, 0))
    kes(s, V - 8), don(s, V - 7, -d), s.k(V, rh=(50, -20, 0), lh=(52, -10, 0), lean=-4, h=86)
    s.touch(V, V + 5, "rh", lambda u: add(b.pose(u)["fr"], (0, 0, 0)), 1.5)
    carp(S, V, add(s.pose(V)["hr"], (0, 0, 0)), 60, 7)
    ust(S, V + 1, b, T_UNL, 8)
    kes(s, V + 5), s.k(V + 8, rh=(-50, 30, 0), lh=(-44, 40, 0), lean=-20), s.k(V + 12, "hit", rh=(66, 20, 0), lh=(66, 10, 0)), s.k(V + 12, lean=26)
    S.firlat(b, V + 6, d, 260, 300, 18, 20, 1)
    t = V + 24
    # siyah atlar, beyaz yuvarlanip kalkar
    e = S.kalk(b, t + 8, "kip")
    don(b, e, 1 if s.v("x", e) > b.v("x", e) else -1)
    kos(s, t + 6, b.v("x", e) + (130 if s.v("x", e) > b.v("x", e) else -130), 4, 84)
    t = S.seri(b, s, max(e, t + 20), [("kafa",), ("omuz", "", dict(it=40)), ("aparkat", (110, 330, 22), dict(agir=1, w=8))], 12)
    S.bw[t] = 4
    # beyaz havada kovalar, asagi cakar... ama siyah yerde yok: arkada
    z = t + 40
    rahat(b, t + 14, 6)
    don(b, t + 24, -yon(b, t + 14)), b.k(t + 32, rh=(10, 76, 0), lh=(-8, 74, 0), h=97, lean=0)
    e = S.kalk(s, t + 38, "otur")
    dd = 1 if b.v("x", e) > s.v("x", e) else -1
    don(s, e, dd)
    # siyah parmak ucunda yaklasir, bir parmakla iter
    bx = b.v("x", e)
    e2 = alcal(s, e + 2, bx - dd * 84, 5, 74, 34, lean=16, rh=(20, 0, 0), lh=(26, -4, 0))
    b.k(e2, rh=(10, 76, 0)), b.k(e2 + 4, rh=(-6, -70, 0), lh=(10, -70, 0))
    s.touch(e2 + 8, e2 + 11, "rh", lambda u: add(b.pose(e2)["chest"], (-dd * 10, 0, 0)), 4)
    P = cift_(e2 + 9)
    carp(S, P, add(b.pose(e2)["chest"], (-dd * 10, 0, 0)), 20, 1), S.yazi(P, "TIK", add(b.pose(e2)["head"], (0, -60, 0)), 34, 10)
    for g in range(3):
        b.k(P + 3 + g * 4, lean=(12, -10)[g % 2], rh=((-40, 40, 0), (50, 20, 0))[g % 2], lh=((50, 30, 0), (-40, 40, 0))[g % 2])
    ust(S, P + 2, b, T_UNL, 10)
    sirt(S, b, P + 16, dd, 9, 60)
    s.k(P + 10, rh=(-6, -70, 0), lh=(10, -70, 0), h=95, lean=0), s.k(P + 34, rh=(30, -20, 0), lh=(30, -30, 0)), s.k(P + 38, rh=(38, -20, 0), lh=(22, -30, 0)), s.k(P + 42, rh=(30, -20, 0), lh=(30, -30, 0))
    S.cek = [(0, dict(max=1.4, min=.9)), (V - 20, dict(max=1.4)), (t - 14, dict(max=1.3)), (e - 4, dict(max=1.5))]
    return S.son(P + 52)
