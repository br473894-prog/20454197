"""ANLAR 2: ciddi, arada komik; cogu yalniz ikili. Gucler ders/GUCLER.md. Efektler yer yer saydamlasarak soner.
python3 an2.py [cikti] [sahne ...]"""
import sys

import an
from an_sahne6 import *  # noqa: F401,F403
from an_sahne6 import T_SORU, T_UNL, TUR, SARI, KAHVE

KIM["TK"], AD["TK"] = ((0xBE, 0xBE, 0x3C), None, 1), "TK"               # dosyada 808000; I.G ile karismasin diye acildi
KJK, KJI = (0xD8, 0x24, 0x24), (0x86, 0x10, 0x14)               # KJ govde aurasi: yalniz kirmizi tonlari
KJM, KJY = (0xAC, 0x12, 0x34), (0xD0, 0x1C, 0x3C)               # yumrugunda: kirmizi, COK hafif mor
MK, IS = (0xE0, 0x18, 0x18), (0xD0, 0xD0, 0x28)
GRIT = (0x8C, 0x8C, 0x94)


bw.kj_motor.FONT["%"] = ("40 06", "00 10 11 01 00", "35 45 46 36 35")


class Grup2(Grup):
    """Farki: duman, aura, dash ve isik SAYDAMLASARAK kaybolur."""
    yat = 9999                                                  # dusen silah sahne sonuna kadar yerde

    def soner(self, t0, L, p, z=1.0, col=None, adim=2.4, bas=.35, on=1, **kw):
        """Dizi; suresinin bas orani gecince yumusakca saydamlasir."""
        N = len(L) * adim

        def fn(dr, t, n):
            u = (t - t0) / N
            if 0 <= u < 1:
                dr.pk(L[int(u * len(L))], p(t) if callable(p) else p, z, col, tr=min(254, 255 * smooth(bas, 1, u)), **kw)
        (self.efk if on else self.arka_).append(fn)

    def duman(self, t, x, z=.5, col=TOZ, y=0):
        self.soner(t, SUI, (x, 8 - y, 0), z, col, 3)

    def iz_toz(self, t, x, s, z=.2, col=TOZ):
        self.soner(t, FHS, (x, 6, 0), z, col, 2.6, ayna=0 if s > 0 else 1)

    def isik(self, t, p, z, col, n=10):
        """Vurus isigi: buyurken soner."""
        def fn(dr, q, k):
            u = (q - t) / n
            if 0 <= u < 1:
                dr.pk(285, p, z * (.7 + .6 * u), col, tr=min(254, 255 * u ** 1.4))
        self.efk.append(fn)

    def aura(self, f, t0, t1, z=.5, col=None, cift=1):
        """Hizla buyur, sonda kuculmez: saydamlasir."""
        ic, dis = (KJI, KJK) if f.ad == "KJ" else ((tuple(int(c * .5) for c in (col or f.col))), col or f.col)
        if sum(dis) > 700:
            ic = (0xD8, 0xD8, 0xE4)

        if f.ad == "KJ":
            self.yumruk(f, t0, t1)

        def fn(dr, t, n):
            if t0 <= t < t1:
                zz = z * (.25 + .75 * smooth(t0, t0 + 10, t)) * (1 + .15 * smooth(t1 - 14, t1, t))
                tr = 255 * (1 - smooth(t0, t0 + 5, t) * (1 - smooth(t1 - 14, t1, t)))
                p, i = (f.v("x", t), -f.v("zem", t) - f.v("h", t) + 40, 0), int((t - t0) / 3) % 4
                dr.pk(AURA[i], p, zz, ic, tr=min(254, 40 + tr * .85))
                dr.pk(AURAK[i], p, zz * 1.12, dis, tr=min(254, tr))
        self.arka_.append(fn)

    def yumruk(self, f, t0, t1, el=("hr", "hl"), z=.075):
        """KJ'nin yumruk aurasi: kucuk alev; acilir, sonda saydamlasir."""
        def fn(dr, t, n):
            if t0 <= t < t1 and not dr.mono and not any(g is f and a <= t < b for g, a, b in self.gizli):
                k = smooth(t0, t0 + 3, t) * (1 - smooth(t1 - 6, t1, t))
                R, i = f.pose(t), int(t / 2) % 4
                for h in el:
                    p = add(R[h], (0, 9, 0))
                    dr.pk(AURA[i], p, z * (.6 + .4 * k), KJM, tr=min(254, 255 - 175 * k))
                    dr.pk(AURAK[i], p, z * 1.1 * (.6 + .4 * k), KJY, tr=min(254, 255 - 235 * k))
        self.efk.append(fn)

    def vur(self, a, d, t, tur, tepki="", w=6, it=None, agir=0, bos=0):
        if a.ad == "KJ" and bw.VUR[tur][1] in ("rh", "lh"):
            self.yumruk(a, t - w, t + 9, ("hr",) if bw.VUR[tur][1] == "rh" else ("hl",))
        return super().vur(a, d, t, tur, tepki, w, it, agir, bos)

    def efekt(self, dr, e, t, n):
        if not callable(e) and e[0] == "dash":
            _, t0, x, y, c = e
            a = t - t0
            if 0 <= a < 9:
                dr.fig_(bw.T_DASH, (x, y, 0), 1, c, ekle=(-120, 20), tr=min(254, 255 * (a / 9) ** 1.3))
            return
        if not callable(e) and e[0] == "toz":
            _, t0, x, s = e
            u = (t - t0) / 24
            if 0 <= u < 1:
                dr.pk(SUI[int(u * 8)], (x, 8, 0), .42, TOZ, tr=min(254, 255 * smooth(.3, 1, u)))
            return
        super().efekt(dr, e, t, n)

    def sus(self, f, t, x=None):
        """Silahi birakir: agir duser, yerde kalir."""
        f.k(t, "l", var=1), f.k(t + .5, "l", var=0)
        p = f.pose(t)["hr"]
        a0 = f.v("sa", t)

        def fn(dr, q, n):
            if q >= t + .5:
                u = min(1, (q - t) / 7)
                a = math.radians(a0 + ((0 if a0 < 90 else 180) - a0) * u ** 2)
                dr.silah(f.silah, (p[0], p[1] * (1 - u * u) - 5, 0), (math.cos(a), -math.sin(a), 0), 1 if a0 < 90 else -1)
        self.efk.append(fn)
        carp(self, cift_(t + 7), (p[0] + 20, 0), 40, 14)
        self.duman(t + 7, p[0], .4)
        return fn


def flas_kos(S, f, t, x1, v=50, iz=1):
    """Isik hizinda kosu: ayak yere basmaz (kaymaz), bacaklar kare kare makas gibi acilir; arkasinda sonen iz."""
    kes(f, t)
    x0, s = f.v("x", t), yon(f, t)
    e = t + abs(x1 - x0) / v
    A, B = ((-52, -72, 0), (50, -66, 0)), ((44, -58, 0), (-46, -80, 0))
    f.k(t, "l", air=1, ra=A[0], la=A[1])
    q, n = t, 0
    while q < e:
        q, n = q + 2, n + 1
        r_, l_ = (A, B)[n % 2]
        g = 1 if n % 2 else -1
        f.k(q, "l", ra=r_, la=l_, rh=(-40 * g, -30, 0), lh=(40 * g, -30, 0), h=94 + 3 * g)
    f.k(t + 1.5, lean=30, chest=10, neck=-18)
    f.k(t, "l", x=x0), f.k(e, "l", x=x1)
    if iz:
        d = 1 if x1 > x0 else -1
        for u in range(int(t) + 3, int(e), 5):
            S.efk.insert(0, ("dash", u, f.v("x", u) - d * 170, -100, (0xF0, 0xF0, 0xFF)))
    return e


def telefon_kir():
    """JK yanlislikla KJ'nin telefonunu kirar."""
    S = Grup2({"KJ": (20, 1), "JK": (-620, 1)}, 70, 27, GOK)
    k, j = S.hep
    rahat(k, 0, 1), k.k(0, lh=(28, 4, 0), neck=10)
    V = 44
    telefon_(S, k, 0, V)
    S.yazi(4, "MOMENTS 2", (0, -420, 0), 76, 34)
    e = kos(j, 10, -120, 4, 76)
    kes(j, e), j.k(e + 4, rh=(10, 70, 0), lean=0), j.k(V - 4, rh=(-20, 50, 0), lean=-8), j.k(V, "hit", rh=(74, 14, 0)), j.k(V, lean=18, x=-84), ayak(j, V - 7, V - 1, -84, 1, 32)
    k.k(V, lh=(28, 4, 0), neck=10, lean=2, chest=4)
    carp(S, V, (4, -150), 50, 6), k.k(V + 2, lean=22, neck=20, chest=14), k.k(V + 10, lean=2, neck=8, chest=4), k.k(V + 2, lh=(60, 30, 0)), k.k(V + 12, lh=(40, -20, 0))
    T = V + 26
    T += T % 2
    fl = lambda t: (60 + 200 * (t - V) / (T - V), -170 - 330 * math.sin(math.pi * (t - V) / (T - V)) + 160 * (t - V) / (T - V), 0)
    r = random.Random(5)
    PR = [(r.uniform(-9, 9), r.uniform(5, 14), r.choice((262, 263)), r.uniform(.1, .2)) for _ in range(8)]
    S.efk.append(lambda dr, t, n: dr.pk(262, fl(t), .42, rot=n * 33) if V <= t < T else ([dr.pk(a, (260 + vx * (t - T), min(-2, -10 - vy * (t - T) + 1.1 * (t - T) ** 2), 0), z, rot=(t - T) * vx * 4 if vy * (t - T) > 1.1 * (t - T) ** 2 else vx * 30) for vx, vy, a, z in PR] and None if t >= T else None))
    for f in (j, k):
        f.k(V + 14, neck=-20 if f is k else f.v("neck", V + 12))
    carp(S, T, (260, -10), 70, 8, bw=2), S.yazi(T, "KRAK", (260, -110, 0), 44, 18)
    kes(j, V + 10), rahat(j, V + 12, 6), ust(S, T + 4, j, T_UNL, 14)
    # sessizlik; KJ yavasca doner
    kes(k, T), rahat(k, T + 2, 6, neck=16), k.k(T + 26, neck=20)
    don(k, T + 34, -1), k.k(T + 40, neck=-4, lean=-2, rh=(-24, -50, 0), lh=(26, -52, 0))
    A = T + 36
    S.aura(k, A, A + 58, .75), S.dongu(A + 10, A + 46, ELEK, lambda t: (20, 0, 0), .6, KJK, 3)
    carp(S, cift_(A + 6), (20, 0), 1, 9, stop=0)
    for q in range(6):
        j.k(A + 6 + q * 3, h=(84, 89)[q % 2], lean=-6, neck=(-10, -4)[q % 2], rh=(30, 0, 0), lh=(36, -6, 0))
    # JK isik hizinda gider, yeni telefonla doner
    S.isinlan(j, A + 28, -700, c=MOR), S.gizli.append((j, A + 28, A + 46))
    ust(S, A + 32, k, T_SORU, 10)
    B = A + 46
    kes(j, B - 1), S.isinlan(j, B - 2, -96, d=1, c=MOR)
    kes(j, B + 1), j.k(B + 1.5, h=54, lean=26, rh=(60, 6, 0), lh=(60, 0, 0), neck=20), ayak(j, B, B + 3, -96, 1, 34)
    telefon_(S, j, B, B + 22, "hr")
    k.k(B + 12, rh=(20, -30, 0)), k.k(B + 20, rh=(58, -44, 0), lean=12), k.k(B + 28, rh=(24, 10, 0), lean=2, neck=10)
    telefon_(S, k, B + 22, 9999, "hr")
    for q in range(3):
        j.k(B + 26 + q * 6, h=(56, 50)[q % 2])
    j.k(B + 40, h=95, lean=2, neck=2, rh=(-6, -70, 0), lh=(10, -70, 0))
    # telefon: %1 sarj
    Z = B + 50
    S.yazi(Z, "1%", lambda t: add(k.pose(t)["hr"], (10, -90, 0)), 40, 26, KIRM), ust(S, Z + 8, j, T_UNL, 14)
    k.k(Z + 6, neck=16), k.k(Z + 14, neck=-4)
    S.aura(k, Z + 12, Z + 70, .75)
    don(j, Z + 22, -1), S.isinlan(j, Z + 26, -760, c=MOR)
    S.cek = [(0, dict(x=20, s=1.12)), (T + 24, dict(x=-30, s=1.5))]
    return S.son(Z + 50)


def sakar():
    """White cok hizli ama hafif; Black yavas ama tek yumrugu yeter."""
    S = Grup2({"S": (0, 1), "B": (420, -1)}, 71, 30, KUM)
    s, b = S.hep
    gard(s, 0, 1), gard(b, 0, 1)
    ust(S, 6, s, T_SORU, 12)
    b.k(8, h=70, lean=24)
    t, d = 16, 1
    for n, tur in enumerate(("jab", "kros", "karin", "tersel", "jab", "kroki", "jab", "kros")):
        S.isinlan(b, t - 6, d * 116, d=-d, c=(0xE8, 0xE8, 0xF4))
        t = cift_(t + 1)
        S.vur(b, s, t, tur, "yok", w=4, it=0)
        S.stops[t] = 0
        kes(s, t), s.k(t + 1.5, neck=(-14, -8)[n % 2], lean=4 - 3 * (n % 2)), s.k(t + 5, neck=0, lean=4)
        d = -d if n not in (3, 5) else d
        t += 8
    # beyaz yorulmaz ama siyaha islemez: ikisi bakisir
    kes(s, t), rahat(s, t, 5), ust(S, t + 4, s, T_SORU, 12)
    kes(b, t), gard(b, t, 5), ust(S, t + 8, b, T_UNL, 10)
    dd = 1 if b.v("x", t) > 0 else -1
    don(s, t + 2, dd)
    # siyahin etrafinda tur: hiz izi; kendi ayagina takilir
    q = t + 18
    for n in range(4):
        dd = -dd
        S.isinlan(b, q, dd * 210, d=-dd, c=(0xE8, 0xE8, 0xF4))
        q += 6
    s.k(q - 20, neck=-10), s.k(q - 10, neck=12)
    x0 = b.v("x", q)
    kes(b, q), b.k(q + 3, rf=(x0 - dd * 10, -16, 0), lean=30, h=80), b.k(q + 5, air=0), b.k(q + 6, air=1, ra=(-40, -70, 0), la=(-10, -90, 0), rh=(50, 40, 0), lh=(56, 20, 0))
    don(s, q + 2, dd)
    yay(b, q + 5, q + 17, dd * 108, 60, 110), b.k(q + 5, pitch=0), b.k(q + 17, "l", pitch=62)
    S.yazi(q + 4, "TRIP", (dd * 190, -240, 0), 36, 12)
    # siyah: agir, tek yumruk
    V = cift_(q + 18)
    kes(s, V - 16), s.k(V - 8, rh=(-46, -10, 0), lean=-14, h=80), ayak(s, V - 16, V - 8, 0, dd, 38), s.k(V, "hit", rh=(74, -34, 0)), s.k(V, lean=22, h=84, neck=0)
    P = (dd * 90, -120, 0)
    carp(S, V, P, 160, 24, dd, bw=5, stop=3), S.isik(V, P, 1.6, (0x10, 0x10, 0x10), 12)
    kes(b, V), S.firlat(b, V + .5, dd, 900, 260, 26, 0, 3)
    S.iz_toz(V + 2, dd * 120, dd, .4), S.iz_toz(V + 8, dd * 300, dd, .3)
    s.k(V + 16, rh=(60, -30, 0)), rahat(s, V + 20, 8)
    # eline bakar, omuz silker
    s.k(V + 34, rh=(30, 6, 0), neck=14), s.k(V + 48, rh=(30, 6, 0)), s.k(V + 54, rh=(-6, -70, 0), neck=0)
    S.cek = [(0, dict(x=0, s=1.25)), (V + 26, dict(kim=[s], max=1.7))]
    return S.son(V + 60)


def ciddi():
    """MKR tirpanla eglenir; tirpani birakinca is ciddilesir."""
    S = Grup2({"M": (-300, 1), "I": (300, -1)}, 72, 30, GECE)
    m, i = S.hep
    rahat(m, 0, 1), gard(i, 0, 1)
    m.k(0, var=1, sa=70, sx=22, sy=-38), i.k(0, var=1, sa=120, sx=22, sy=-36, iki=1)
    kos(i, 4, 120, 4, 76), don(m, 4, 1)
    m.k(16, sa=430, sx=34, sy=-10), m.k(24, sx=22, sy=-38)       # umursamaz cevirme
    m.k(24.01, "l", sa=70)
    # uc savurma: MKR gevsekce kacar
    kos(m, 24, -110, 5, 60)
    t = cift_(44)
    for tur, kac in (("ust", "geri"), ("yan", "egil"), ("alt", "adim")):
        S.sav(i, m, t, tur, 8, kac, bos=1)
        S.efk.append(lambda dr, q, n, t=t, tur=tur: dr.savur(i.pose(t)["chest"], 150, {"ust": 130, "yan": 10, "alt": -120}[tur] if yon(i, t) > 0 else {"ust": 50, "yan": 170, "alt": -60}[tur], 0 if yon(i, t) > 0 else 180, (q - t) / 2 + .5, 20, IS) if t <= q < t + 7 else None)
        t += 22
    # sapla kafasina tik tik
    kes(m, t - 6), m.k(t, sa=20, sx=40, sy=20, lean=8)
    m.k(t + 4, sa=36), S.yazi(t + 5, "TOK", add(i.pose(t)["head"], (0, -60, 0)), 34, 10)
    m.k(t + 6, sa=20), i.k(t + 7, neck=14), i.k(t + 11, neck=-4), carp(S, cift_(t + 6), add(i.pose(t)["head"], (-10, -14, 0)), 24, 2)
    ust(S, t + 8, i, T_UNL, 12), m.k(t + 16, sa=70, sx=22, sy=-38, lean=0, h=96)
    gul(m, t + 14, 3)
    # I.G parlar, gercek bir vurus
    S.aura(i, t + 16, t + 48, .6, IS)
    V = cift_(t + 42)
    S.sav(i, m, V, "yan", 9, "yuz", it=120, agir=1)
    S.bw[V] = 3
    m.k(V + 14, h=80, lean=20, neck=30)
    # sessizlik: tirpan duser
    D = V + 34
    kes(m, D - 6), rahat(m, D - 6, 6, neck=24), m.k(D, sa=70, sx=40, sy=-20)
    m.k(D - 8, "l", var=1)
    y_ = S.sus(m, D)
    S.yazi(D + 8, "CLANG", (m.v("x", D) + 30, -90, 0), 40, 16, BEYAZ)
    kes(i, V + 14), gard(i, V + 14, 6), ust(S, D + 10, i, T_UNL, 14)
    m.k(D + 12, neck=24, rh=(-6, -70, 0)), m.k(D + 20, neck=-4), m.k(D + 24, rh=(30, -26, 0), lh=(36, -26, 0)), m.k(D + 29, rh=(36, -20, 0), lh=(28, -28, 0))
    S.aura(m, D + 16, D + 62, .7, MK)
    x = i.v("x", D + 20)
    i.k(D + 28, x=x - yon(i, D) * 30, lean=-8), ayak(i, D + 21, D + 28, x - yon(i, D) * 30, yon(i, D))
    # ciplak elle bir anda biter
    sg = 1 if i.v("x", D + 30) > m.v("x", D + 30) else -1
    S.isinlan(m, D + 34, i.v("x", D + 34) - sg * 112, d=sg, c=MK)
    t = S.seri(m, i, D + 34, [("karin",), ("dirsek",), ("jab",), ("kros",), ("diz",), ("tersel",), ("omuz", "", dict(it=40))], 9)
    t = S.vur(m, i, cift_(t + 12), "aparkat", (230, 340, 24), w=7, agir=1)
    S.bw[t] = 5
    S.isik(t, add(i.pose(t)["head"], (0, 0, 0)), 1.7, MK, 14)
    # mizrak elinden cikar (firlat yapar); MKR tirpani ayagiyla ele alir
    px = m.v("x", D) + 0
    kes(m, t + 14), rahat(m, t + 14, 6)
    dd = 1 if px > m.v("x", t + 20) else -1
    don(m, t + 22, dd)
    e = yuru(m, t + 23, px - dd * 50, 5, 56)
    m.k(e + 4, rf=(px - dd * 10, -20, 0)), m.k(e + 10, rf=(m.v("x", e) - dd * 25, 0, 0))
    eski = S.efk[S.efk.index(y_)]
    S.efk[S.efk.index(y_)] = lambda dr, q, n: eski(dr, q, n) if q < e + 4 else None
    p0 = add(m.pose(D)["hr"], (0, 0, 0))
    S.efk.append(lambda dr, q, n: (lambda u: dr.silah("t", (p0[0] + (m.pose(e + 14)["hr"][0] - p0[0]) * u, -5 + (m.pose(e + 14)["hr"][1] + 5) * u - 160 * math.sin(math.pi * u), 0), (math.cos(6.28 * 1.2 * u), -math.sin(6.28 * 1.2 * u), 0), 1))((q - e - 4) / 10) if e + 4 <= q < e + 14 else None)
    m.k(e + 13.5, "l", var=0), m.k(e + 14, "l", var=1), m.k(e + 14, sa=70 if dd > 0 else 110, sx=22, sy=-38)
    S.cek = [(0, dict(max=1.25)), (26, dict(max=1.45)), (D - 8, dict(max=1.4)), (D + 30, dict(max=1.4)), (t + 12, dict(max=1.2))]
    return S.son(e + 34)


def rejen():
    """I.G mizragi MKR'nin gogsunden gecirir; MKR cikarip geri verir."""
    S = Grup2({"I": (-330, 1), "M": (240, -1)}, 73, 27, YESIL)
    i, m = S.hep
    rahat(m, 0, 1), gard(i, 0, 1), i.k(0, var=1, sa=60, sx=20, sy=-36)
    m.k(10, rh=(20, 20, 0)), m.k(18, rh=(20, 26, 0), neck=-8)     # esner
    V = 40
    S.aura(i, 14, V + 6, .55, IS)
    i.k(V - 12, sx=-44, sy=26, sa=6, lean=-18, h=80), ayak(i, V - 18, V - 11, -330, 1, 42), i.k(V, "hit", sx=64, sy=10), i.k(V, lean=28, h=84), i.k(V + .3, "l", var=1), i.k(V + .6, "l", var=0)
    p0 = i.pose(V)["hr"]
    H_ = cift_(V + 7)
    gog = lambda t: add(m.pose(t)["chest"], (0, 22, 0))
    CIK, VER = H_ + 66, H_ + 104

    def miz(dr, t, n):
        if V + .6 <= t < H_:
            dr.silah("g", lerp(p0, gog(H_), (t - V) / (H_ - V)), (1, 0, 0), 1)
        elif H_ <= t < CIK - 10:
            dr.silah("g", add(gog(t), (4, 0, 0)), (1, .06, 0), 1)
        elif CIK - 10 <= t < CIK:
            dr.silah("g", add(gog(t), (4 - 92 * (t - CIK + 10) / 10, 0, 0)), (1, .06, 0), 1)
        elif CIK <= t < VER:
            a = math.radians(6 + 84 * smooth(CIK, CIK + 12, t))
            dr.silah("g", m.pose(t)["hr"], (math.cos(a), -math.sin(a), 0), 1)
    S.efk.insert(0, miz)
    carp(S, H_, gog(H_), 120, 18, 1, bw=4, stop=2), S.isik(H_, gog(H_), 1.1, MK, 10)
    x = 240
    kes(m, H_), m.k(H_ + 3, x=x + 40, lean=-14, neck=-20, h=88), ayak(m, H_, H_ + 6, x + 40, -1), m.k(H_ + 10, lean=0, neck=0, h=95)
    i.k(H_ + 12, h=95, lean=0, rh=(10, 74, 0), lh=(-8, 72, 0))
    # asagi bakar... kasinir... ceker
    m.k(H_ + 26, neck=26), ust(S, H_ + 28, m, T_SORU, 14), m.k(H_ + 42, neck=20)
    kes(i, H_ + 34), rahat(i, H_ + 34, 6), ust(S, H_ + 50, i, T_UNL, 14)
    g0 = gog(CIK - 15)
    m.touch(CIK - 14, CIK, "rh", lambda t: add(g0, (-34 - 60 * max(0, (t - CIK + 10) / 10), 2, 0)), 4)
    kes(m, CIK), m.k(CIK + 12, rh=(26, -20, 0), neck=16)
    S.yazi(CIK - 4, "POP", (200, -260, 0), 36, 12)

    def delik(dr, t, n):
        """Delik; virus kareleriyle kapanir, son kareler saydamlasir."""
        if CIK <= t < CIK + 50:
            g = gog(t)
            r = 13 * (1 - smooth(CIK + 10, CIK + 34, t))
            if r > .8:
                dr.top(g, r, ZEMIN[YESIL - 1])
            rr = random.Random(n // 2)
            if t > CIK + 8:
                for _ in range(9):
                    y, x_, w = rr.uniform(-26, 26), rr.uniform(-26, 26), rr.uniform(5, 13)
                    c = dr.cam.scr(add(g, (x_, y, 0)))
                    dr.flat(c, (c[0] + .5, c[1]), w, (MK, (0x20, 0, 0), (0xFF, 0x70, 0x70))[_ % 3], tr=min(254, 255 * smooth(CIK + 26, CIK + 50, t)))
    S.efk.append(delik)
    ust(S, CIK + 24, i, T_UNL, 12)
    for q in range(6):
        i.k(CIK + 24 + q * 3, h=(86, 90)[q % 2], neck=(-10, -4)[q % 2])
    # kibarca geri verir
    e = yuru(m, CIK + 40 if False else VER - 46 + 8, -200, 4, 88) if False else None
    kes(m, VER - 26)
    e = yuru(m, VER - 26, -190, 4, 86, rh=(30, -14, 0))
    VER = e + 14
    kes(m, e), m.k(e + 8, rh=(62, -20, 0), lean=8)
    kes(i, e), i.k(e + 12, rh=(50, -16, 0)), i.k(VER - .1, "l", var=0), i.k(VER, "l", var=1), i.k(VER, sa=90, sx=34, sy=-14)
    m.k(VER + 8, rh=(-6, -70, 0), lean=0)
    m.k(VER + 14, rh=(56, 34, 0)), m.k(VER + 18, rh=(54, 22, 0)), m.k(VER + 22, rh=(56, 34, 0))      # kafasini oksar
    m.k(VER + 30, rh=(-6, -70, 0))
    don(m, VER + 32, 1), yuru(m, VER + 33, 200, 5, 60)
    kes(i, VER + 30), i.k(VER + 30, "l", var=1), i.k(VER + 32, sa=90)
    sirt(S, i, VER + 46, -1, 11, 50)
    S.cek = [(0, dict(x=-20, s=1.15)), (H_ + 20, dict(x=-30, s=1.22)), (VER - 30, dict(x=-60, s=1.3))]
    return S.son(VER + 72)


def cekic():
    """Guc olcer: Black zili caldirir; KJ parmagiyla dokunur."""
    S = Grup2({"S": (0, 1), "KJ": (-640, 1)}, 74, 27, PEMBE)
    s, k = S.hep
    KX, TX, UST = 150, 235, 560
    rahat(s, 0, 1), s.k(0, sa=60)
    V1, KOP = 40, [9999]
    pk = []                                                     # (t, tepe) puck

    def makine(dr, t, n):
        dr.seg((TX, 6, 0), (TX, -UST - 20, 0), 34, (0xB0, 0x38, 0x30))
        for q in range(9):
            dr.seg((TX - 8, -60 - q * 56, 0), (TX + 8, -60 - q * 56, 0), 5, BEYAZ)
        dr.seg((KX - 40, -8, 0), (TX, -8, 0), 16, GRI2), dr.seg((KX - 34, -24 if not any(a <= t < a + 4 for a, _ in pk) else -18, 0), (KX + 34, -24 if not any(a <= t < a + 4 for a, _ in pk) else -18, 0), 14, (0xE8, 0xC0, 0x40))
        y = 40
        for a, h in pk:
            if t >= a and h < 9000:
                u = (t - a) / 9
                y = 40 + max(0, h * (1 - (1 - u) ** 2)) if u < 2 else 40
            elif t >= a:
                y = 40 + 140 * (t - a)
        if y < 1500:
            dr.seg((TX - 15, -y, 0), (TX + 15, -y, 0), 16, BLACK)
        if t < KOP[0]:
            sl = 5 * math.sin(t * 2.5) if any(a + 8 <= t < a + 26 for a, h in pk if h > 480) else 0
            dr.top((TX + sl, -UST - 40, 0), 32, (0xF0, 0xC8, 0x30)), dr.seg((TX - 38 + sl, -UST - 20, 0), (TX + 38 + sl, -UST - 20, 0), 12, (0xC8, 0x98, 0x20))
    S.arka_.append(makine)

    def tokmak(dr, t, n):
        if t < BIR:
            R = s.pose(t)
            a = math.radians(s.v("sa", t))
            d = (math.cos(a), -math.sin(a), 0)
            h = R["hr"]
            dr.seg(add(h, d, -30), add(h, d, 100), 9, KAHVE)
            c = add(h, d, 100)
            nn = (-d[1], d[0], 0)
            dr.seg(add(c, nn, -26), add(c, nn, 26), 34, (0x70, 0x72, 0x7A))
    BIR = 9999
    S.efk.append(tokmak)

    def vurus(t, sert=0):
        kes(s, t - 16), s.k(t - 6, rh=(-10, 66, 0), lh=(-16, 60, 0), sa=140, lean=-16, h=92), s.k(t, "hit", rh=(58, -36, 0), lh=(48, -44, 0), sa=-32), s.k(t, lean=30, h=74), s.k(t + 10, sa=-32), s.k(t + 20, rh=(30, -40, 0), lh=(24, -44, 0), sa=60, lean=2, h=95)
        ayak(s, t - 15, t - 6, 0, 1, 34)
        carp(S, t, (KX, -26), 70 + 40 * sert, 9 + 8 * sert, bw=2 * sert)
    vurus(V1), pk.append((V1, 500))
    S.yazi(V1 + 9, "DING!", (TX - 120, -UST - 40, 0), 56, 18), S.isik(V1 + 8, (TX, -UST - 40, 0), .9, (0xFF, 0xF0, 0xA0), 14)
    s.k(V1 + 30, lh=(10, 70, 0)), s.k(V1 + 34, lh=(4, 50, 0)), s.k(V1 + 38, lh=(10, 70, 0)), s.k(V1 + 50, lh=(24, -44, 0))
    # KJ gelir, telefondan basini kaldirmaz
    k.k(0, lh=(28, 4, 0), neck=10), telefon_(S, k, 0, 9999)
    e = yuru(k, V1 + 14, -180, 4, 80, lh=(28, 4, 0))
    kes(s, e), don(s, e, -1), ust(S, e + 2, s, T_SORU, 12)
    s.k(e + 14, x=-60, rh=(20, -50, 0)), ayak(s, e + 6, e + 14, -60, -1) if 0 else s.k(e + 14, x=0)
    q = zipla(k, e + 4, 14, 330, 330)
    k.k(q, lh=(28, 4, 0)), don(k, q, -1), don(s, q - 6, 1)
    kes(k, q + 2), rahat(k, q + 2, 5, lh=(28, 4, 0), neck=10)
    P = cift_(q + 22)
    kes(k, P - 10), k.k(P - 2, h=62, lean=34, rh=(50, -56, 0), x=262), ayak(k, P - 10, P - 3, 262, -1, 32)
    k.touch(P, P + 4, "rh", lambda t: (KX + 30, -30, 0), 3)
    pk.append((P, 9999))
    KOP[0] = P + 4
    S.yazi(P, "TIK", (KX, -110, 0), 30, 10)
    carp(S, P + 4, (TX, -UST - 30), 160, 22, bw=4), S.isik(P + 4, (TX, -UST - 40, 0), 1.6, KJK, 14)
    S.efk.append(lambda dr, t, n: dr.pk(248, (TX + 30, -640, 0), .8, BEYAZ, tr=min(254, 255 * (t - P - 14) / 12)) if P + 14 <= t < P + 26 else None)
    k.k(P + 12, h=95, lean=2, rh=(-6, -70, 0), lh=(28, 4, 0))
    s.k(P + 8, neck=-34), ust(S, P + 10, s, T_UNL, 14), s.k(P + 30, neck=0)
    don(k, P + 24, 1), yuru(k, P + 25, 760, 5, 74, lh=(28, 4, 0))
    # siyah sinirlenir: daha sert; makine yere gomulur... zil geri duser
    A = P + 40
    S.aura(s, A - 6, A + 30, .7, (0x20, 0x20, 0x20))
    for q in range(4):
        s.k(A - 4 + q * 3, h=(84, 88)[q % 2], neck=10)
    V2 = cift_(A + 24)
    vurus(V2, 1), pk.append((V2, 420)), S.patla(V2, (KX, 0, 0), .8, GRI2)
    S.arka_.append(lambda dr, t, n: cracks(dr, KX, (t - V2) / 2, 12, 260, 4, BLACK, 9) if t >= V2 else None)
    G = V2 + 40
    G += G % 2
    s.k(V2 + 26, neck=0), s.k(G - 8, neck=-30)
    S.efk.append(lambda dr, t, n: (lambda p, a: (dr.top(p, 32, (0xF0, 0xC8, 0x30)), dr.seg(add(p, (-38, 20, 0)), add(p, (38, 20, 0)), 12, (0xC8, 0x98, 0x20))))(add(s.pose(t)["head"], (0, -52 - (max(0, G - t) * 90), 0)) if t < G + 1 else add(s.pose(t)["head"], (0, -14, 0)), 0) and None if t >= G - 8 else None)
    carp(S, G, (0, -200), 90, 12, bw=2), S.yazi(G, "DONG", (-140, -300, 0), 56, 22)
    BIR = 9999
    s.k(G + 3, h=74, neck=16, lean=16), s.k(G + 12, h=90, neck=0, lean=4)
    sirt(S, s, G + 26, -1, 10, 60)
    S.cek = [(0, dict(x=60, s=1.02))]
    return S.son(G + 50)


def tk():
    """I.G mizragini atar; mizrak aslinda ablasi TK'dir."""
    S = Grup2({"I": (-240, 1), "TK": (200, -1)}, 75, 27, KUM)
    i, t_ = S.hep
    gard(i, 0, 1), i.k(0, var=1, sa=60, sx=20, sy=-36)
    r_ = 30
    S.arka_.append(lambda dr, t, n: ([dr.seg((330, -130, 0), (330.1, -130, 0), w, c) for w, c in ((150, (0xD0, 0x30, 0x30)), (108, BEYAZ), (66, (0xD0, 0x30, 0x30)), (24, BEYAZ))], dr.seg((330, -56, 0), (330, 6, 0), 12, KAHVE)) and None)
    rahat(t_, 0, 1)
    V = 28
    i.k(V - 9, sx=-44, sy=26, sa=6, lean=-16, h=82), i.k(V, "hit", sx=64, sy=12), i.k(V, lean=24), i.k(V + .3, "l", var=1), i.k(V + .6, "l", var=0), i.k(V + 12, lean=0, h=95, rh=(10, 74, 0), lh=(-8, 72, 0))
    p0, H_ = i.pose(V)["hr"], cift_(V + 8)
    D = H_ + 30
    S.gizli.append((t_, 0, D + 4))
    S.efk.append(lambda dr, t, n: dr.silah("g", lerp(p0, (238, -130, 0), min(1, (t - V) / (H_ - V))), (math.cos(.05 * math.sin(t * 3) * (H_ + 10 > t)), math.sin(.05 * math.sin(t * 3) * (H_ + 10 > t)), 0), 1) if V + .6 <= t < D + 4 else None)
    carp(S, H_, (330, -130), 70, 8)
    kes(i, H_ + 14), rahat(i, H_ + 14, 6)
    # mizrak titrer, isik, insan
    for q in range(3):
        S.dizi(H_ + 14 + q * 5, [350], (230, -130, 0), .3, BEYAZ, 3)
    ust(S, H_ + 20, i, T_SORU, 12)
    carp(S, cift_(D), (238, -120), 1, 6, stop=0), S.isik(D, (238, -120, 0), 1.6, IS, 20), S.isik(D + 2, (238, -120, 0), 1.0, BEYAZ, 16)
    t_.k(D + 4, x=200), t_.k(D + 5, h=95), S.isim(D + 10, t_, 34)
    t_.k(D + 12, rh=(16, -44, 0), lh=(-16, -44, 0)), t_.k(D + 20, neck=-6)
    ust(S, D + 10, i, T_UNL, 14)
    # basini ovusturur, I.G'ye yurur
    t_.k(D + 26, rh=(10, 40, 0), neck=14), t_.k(D + 30, rh=(16, 34, 0)), t_.k(D + 34, rh=(8, 42, 0)), t_.k(D + 42, rh=(16, -44, 0), neck=-6)
    e = yuru(t_, D + 44, -140, 4, 78)
    for q in range(5):
        i.k(D + 48 + q * 4, h=(86, 90)[q % 2], lean=-6, rh=(26, -10, 0), lh=(32, -16, 0))
    # tokat, kulagindan ceker
    W_ = cift_(e + 8)
    S.vur(t_, i, W_, "kroki", "yuz", w=7, it=0)
    S.yazi(W_, "SLAP", add(i.pose(W_)["head"], (-10, -70, 0)), 44, 14)
    q = W_ + 22
    kes(t_, q - 6), kes(i, q - 6), i.k(q, lean=20, neck=20, h=84)
    t_.touch(q, q + 60, "rh", lambda t: add(i.pose(t)["head"], (12, 0, 0)), 4)
    don(i, q + 2, 1)
    x0, x1 = i.v("x", q), i.v("x", q)
    asil(i, q + 6, q + 54, lambda t: x0 + 330 * smooth(q + 6, q + 54, t), 6, 20)
    kes(t_, q + 4), don(t_, q + 4, 1)
    t_.touch(q + 5, q + 54, "lh", lambda t: add(i.pose(t)["head"], (12, 0, 0)), 3)
    xt = t_.v("x", q + 6)
    asil(t_, q + 6, q + 54, lambda t: xt + 330 * smooth(q + 6, q + 54, t), 6, 22)
    for f, le in ((i, 26), (t_, 4)):
        for u in range(int(q) + 6, int(q) + 54, 7):
            f.k(u + 3, lean=le, h=88, neck=10 if f is i else 0), f.k(u + 6, lean=le, h=92, neck=10 if f is i else 0)
    # hedefin onune diker: simdi atilan I.G
    Z = q + 58
    kes(t_, Z), kes(i, Z)
    don(t_, Z, -1) if 0 else None
    S.cek = [(0, dict(x=20, s=1.15))]
    S.yazi(Z - 40, "SORRY!", lambda t: add(i.pose(t)["head"], (0, -60, 0)), 36, 30)
    rahat(i, Z, 6), t_.k(Z + 8, lh=(16, -44, 0), rh=(-16, -44, 0), h=95, lean=0)
    return S.son(Z + 16)


def ikiye1():
    """I.G ve TK, MKR'ye karsi: TK bir insan, bir mizrak."""
    S = Grup2({"M": (260, -1), "I": (-300, 1), "TK": (-410, 1)}, 76, 31, GECE)
    m, i, t_ = S.hep
    for f in S.hep:
        gard(f, 0, 1)
    donus = []

    def mizrak(t, ele):
        """TK mizrak olup I.G'nin eline ucar / geri insan olur."""
        p, q = t_.pose(t)["belly"], i.pose(t + 7)["hr"]
        S.isik(t, p, .8, IS, 10), S.gizli.append((t_, t, 9999)), donus.append(len(S.gizli) - 1)
        S.efk.append(lambda dr, u, n: dr.silah("g", lerp(p, q, (u - t) / 7), (math.cos((u - t) * .9), math.sin((u - t) * .9), 0), 1) if t <= u < t + 7 else None)
        i.k(t + 6.5, "l", var=0), i.k(t + 7, "l", var=1), i.k(t + 7, sa=60 if yon(i, t + 7) > 0 else 120, sx=24, sy=-34, iki=1)

    def insan(t, x, h, d):
        a = donus[-1]
        S.gizli[a] = (t_, S.gizli[a][1], t)
        koy(t_, t - 1, x, d, h=h, zem=0), S.isik(t - 1, (x, -h - 40, 0), .8, IS, 10)
        i.k(t - .5, "l", var=1), i.k(t, "l", var=0)
    S.isim(3, m, 26), S.isim(3, i, 26), S.isim(3, t_, 26)
    kos(i, 6, 20, 4, 80), kos(m, 8, 150, 4, 70), kos(t_, 6, -110, 4, 80)
    t = S.seri(i, m, 24, [("kros", "blok"), ("jab", "yuz", dict(it=6)), ("karin",)], 11)
    mizrak(t + 5, 1)
    t = S.sav(i, m, cift_(t + 20), "yan", 8, it=40)
    t = S.sav(i, m, cift_(t + 16), "ust", 8, it=30)
    # MKR sopayi tutar... mizrak insan olur, arkadan tekme
    kes(m, t + 12), gard(m, t + 12, 4)
    t = S.sav(i, m, cift_(t + 22), "yan", 8, "egil", bos=1)
    x = m.v("x", t)
    insan(t + 6, x + 130, 97, -1), kes(t_, t + 6), gard(t_, t + 6.5, 4)
    ust(S, t + 8, m, T_UNL, 9)
    S.vur(t_, m, cift_(t + 16), "tersel", "yuz", w=6, it=20)
    t = cift_(t + 16)
    S.vur(i, m, t + 10, "diz", "karin", w=6, it=0)
    S.vur(t_, m, t + 20, "yuksek", "yuz", w=6, it=20)
    # ikisi birden: MKR iki yumrugu yakalar, itiverir
    t += 38
    kes(m, t - 6), don(m, t - 5, 1), kes(i, t - 6), kes(t_, t - 6)
    kx = m.v("x", t)
    for f, d in ((i, -1), (t_, 1)):
        don(f, t - 5.5, -d), f.k(t - 3, rh=(-24, -20, 0)), f.k(t, "hit", rh=(74, -4, 0)), f.k(t, x=kx + d * 126, lean=16), ayak(f, t - 5, t - 1, kx + d * 126, -d)
    m.k(t, h=92, lean=0, chest=0), m.touch(t, t + 22, "rh", lambda q: t_.pose(q)["hr"], 1.5), m.touch(t, t + 22, "lh", lambda q: i.pose(q)["hr"], 1.5)
    carp(S, t, (kx, -140), 80, 10), S.aura(m, t + 2, t + 40, .7, MK)
    U = t + 22
    kes(m, U), m.k(U + 1, rh=(70, 14, 0), lh=(-70, 14, 0)), m.k(U + 1, h=98), rahat(m, U + 14, 8)
    carp(S, U, (kx, -120), 140, 18, bw=4), S.isik(U, (kx, -120, 0), 1.7, MK, 14)
    S.firlat(i, U + 1, -1, 180, 150, 14, 30), S.firlat(t_, U + 1, 1, 110, 110, 12, 10)
    # abla-kardes birlesir: sari buyuk mizrak
    e = max(S.kalk(i, U + 18, "kip"), S.kalk(t_, U + 18, "kip"))
    kes(i, e), don(i, e, 1), gard(i, e, 5)
    S.gizli.append((t_, e + 6, 9999)), donus.append(len(S.gizli) - 1)
    p = t_.pose(e + 6)["belly"]
    S.isik(e + 6, p, 1.0, IS, 12)
    q_ = i.pose(e + 18)["hr"]
    S.efk.append(lambda dr, u, n, e=e: dr.silah("g", (p[0] + (q_[0] - p[0]) * (u - e - 6) / 12, p[1] + (q_[1] - p[1]) * (u - e - 6) / 12 - 260 * math.sin(math.pi * (u - e - 6) / 12), 0), (math.cos((u - e) * .8), math.sin((u - e) * .8), 0), 1) if e + 6 <= u < e + 18 else None)
    i.k(e + 17.5, "l", var=0), i.k(e + 18, "l", var=1), i.k(e + 18, sa=60, sx=24, sy=-30, iki=1)
    S.aura(i, e + 14, e + 64, .95, IS), S.dongu(e + 18, e + 50, ELEK, lambda q: (i.v("x", q), 0, 0), .7, IS, 3)
    ust(S, e + 22, m, T_UNL, 12)
    kes(m, e + 24), don(m, e + 24, -1), gard(m, e + 24, 6)
    V = cift_(e + 50)
    S.sav(i, m, V, "yan", 10, (420, 200, 22), agir=1)
    S.efk.append(lambda dr, u, n: dr.savur(i.pose(V)["chest"], 190, 170, -30, (u - V) / 2 + .2, 34, IS) if V <= u < V + 7 else None)
    S.bw[V] = 6
    S.isik(V, add(m.pose(V)["chest"], (0, 0, 0)), 2.0, IS, 16)
    # TK insan olur, cak yaparlar; arkada MKR yarasiz kalkar
    z = V + 34
    x = i.v("x", z)
    insan(z, x - 110, 95, 1), kes(t_, z), rahat(t_, z + .5, 1), kes(i, z), don(i, z + 2, -1), rahat(i, z + 2, 6)
    for f in (i, t_):
        f.k(z + 14, rh=(30, 60, 0))
    mx = x - 55
    i.touch(z + 17, z + 20, "rh", lambda q: (mx + 3, -215, 0), 3), t_.touch(z + 17, z + 20, "rh", lambda q: (mx - 3, -215, 0), 3)
    carp(S, cift_(z + 17), (mx, -215), 50, 5)
    for f in (i, t_):
        f.k(z + 28, rh=(-8, -70, 0))
    e = S.kalk(m, z + 10, "otur")
    kes(m, e), rahat(m, e, 6), m.k(e + 10, rh=(30, -20, 0)), m.k(e + 14, rh=(38, -24, 0)), m.k(e + 18, rh=(30, -20, 0)), m.k(e + 26, rh=(-6, -70, 0), neck=0)
    for f, u in ((i, e + 6), (t_, e + 10)):
        don(f, u, 1), ust(S, u, f, T_UNL, 14)
    S.cek = [(0, dict(max=1.2)), (22, dict(max=1.35)), (U - 24, dict(max=1.35)), (U + 14, dict(max=1.15)), (V - 12, dict(max=1.05)), (V + 26, dict(max=1.1))]
    return S.son(e + 36)


def yaris():
    """White tur atar, JK ayakkabisini baglar; sonra JK bir parmak siklatir."""
    S = Grup2({"JK": (-250, 1), "B": (-360, 1)}, 77, 29, GOK)
    j, b = S.hep
    rahat(j, 0, 1), rahat(b, 0, 1)
    FX = 330
    S.arka_.append(lambda dr, t, n: (dr.seg((FX, 6, 0), (FX, -330, 0), 14, GRI2), [dr.seg((FX - 0 + 18 + 24 * a, -316 + 24 * c, 0), (FX + 18.1 + 24 * a, -316 + 24 * c, 0), 24, BLACK if (a + c) % 2 else BEYAZ) for a in range(5) for c in range(3)]) and None)
    for q in range(3):
        S.yazi(4 + q * 9, str(3 - q), (0, -380, 0), 80, 8)
    G = 31
    S.yazi(G, "GO!", (0, -380, 0), 90, 14)
    b.k(G - 12, h=62, lean=34, rh=(-30, -40, 0), lh=(40, -50, 0)), ayak(b, G - 14, G - 6, -360, 1, 42)
    TB, TJ = [], []
    t = G
    kes(j, G), j.k(G + 8, h=56, lean=44, rh=(40, -60, 0), lh=(46, -60, 0))
    for q in range(12):
        j.k(G + 12 + q * 6, rh=((40, -60, 0), (46, -52, 0))[q % 2])
    ust(S, G + 14, j, T_SORU, 10) if 0 else None
    for n in range(4):                                           # hizli turlar
        kes(b, t)
        e = flas_kos(S, b, t, 640)
        S.iz_toz(t, b.v("x", t) + 20, 1, .22)
        TB.append(t + (FX - b.v("x", t)) / (640 - b.v("x", t)) * (e - t))
        t = e + 2
        koy(b, t - 1.5, -640, 1)
    # JK kalkar, parmak siklatir, 10 tur
    k_ = t - 4
    kes(j, k_), rahat(j, k_, 5), j.k(k_ + 10, rh=(30, 10, 0)), j.k(k_ + 14, "hit", rh=(34, 4, 0))
    S.aura(j, k_ + 2, k_ + 30, .5, MOR)
    Z = k_ + 16
    S.gizli.append((j, Z, Z + 26))
    for q in range(9):
        TJ.append(Z + 2 + q * 2.4)
        S.efk += [("dash", Z + q * 2.4, (-330, 0, 330)[q % 3], -100 - 10 * (q % 2), MOR)]
        S.dizi(Z + q * 2.4, [ELEK[q % 5]], ((-330, 0, 330)[q % 3], 0, 0), .5, MOR, 2)
    carp(S, cift_(Z + 24), (400, -100), 1, 8, stop=0)
    koy(j, Z + 4, 400, -1), kes(j, Z + 5), rahat(j, Z + 5.5, 3), j.k(Z + 40, rh=(20, 20, 0), neck=8), j.k(Z + 50, rh=(20, 26, 0))
    TJ.append(Z + 26)
    # beyaz son tura girer, JK'yi gorur, takilir
    kes(b, t), b.k(t, "l", x=-640)
    e = flas_kos(S, b, Z + 18, 60, 42)
    ust(S, e - 8, b, T_UNL, 10)
    kes(b, e), b.k(e + 1, air=0), b.k(e + 2, air=1, ra=(-40, -70, 0), la=(-10, -90, 0), rh=(50, 40, 0), lh=(56, 20, 0)), b.k(e, pitch=0)
    H_ = cift_(e + 12)
    yay(b, e + 1, H_, FX - 92, 34, 110), b.k(H_, "l", pitch=84)
    carp(S, H_, (FX - 8, -40), 110, 14, bw=3), S.yazi(H_, "BONK", (FX - 120, -160, 0), 44, 16)
    kes(b, H_), b.k(H_ + 6, x=FX - 130, h=14, pitch=90, lean=0, chest=0, neck=0, rh=(8, 74, 0), lh=(-6, 72, 0), ra=(4, -97, 0), la=(-6, -96, 0)), S.duman(H_, FX - 100, .4)
    # bayrak direkten kayar? sayac
    say = lambda L, t: sum(1 for a in L if a <= t)
    S.efk.append(lambda dr, t, n: (text(dr, f"WHITE {say(TB, t)}", 40, 70, 34, BEYAZ, w=8, slant=0), text(dr, f"JK {say(TJ, t)}", 40, 124, 34, MOR, w=8, slant=0)) and None if t > G else None)
    e = yuru(j, H_ + 20, 330, 5, 40) if 0 else H_ + 24
    j.k(e, lean=16, neck=16), j.k(e + 14, lean=2, neck=0, rh=(30, -10, 0), lh=(34, -10, 0)), j.k(e + 22, rh=(-6, -70, 0), lh=(10, -70, 0))
    S.cek = [(0, dict(x=0, s=1.02))]
    return S.son(e + 32)


def seri20():
    """KJ ve JK ayni kayaya calisir: 20 ve 21."""
    S = Grup2({"KJ": (-420, 1), "JK": (420, -1)}, 78, 31, G_)
    k, j = S.hep
    gard(k, 0, 1), gard(j, 0, 1)
    S.arka_.append(lambda dr, t, n: tas(dr, t))
    SON = [9999]
    TK_, TJ = [], []
    ha = random.Random(3)

    def tas(dr, t):
        if t < SON[0]:
            v = [a for a in TK_ + TJ if a <= t < a + 5]
            sx = (6 if any(a in TK_ for a in v) else 0) - (6 if any(a in TJ for a in v) else 0)
            dr.pk(144, (93 + sx, 8, 0), 1.45, (0x7C, 0x78, 0x76))
            n = sum(1 for a in TK_ + TJ if a <= t)
            rr = random.Random(9)
            for q in range(min(16, n // 2)):
                a, L = rr.uniform(0, 6.28), rr.uniform(40, 90)
                c = (rr.uniform(-40, 40), -110 + rr.uniform(-50, 50), 0)
                dr.seg(c, add(c, (L * math.cos(a), L * .8 * math.sin(a), 0)), 5, BLACK, wb=1)
        elif t < SON[0] + 60:
            u = t - SON[0]
            rr = random.Random(4)
            for q in range(16):
                vx, vy, z = rr.uniform(-22, 22), rr.uniform(6, 30), rr.uniform(.18, .5)
                y = -100 - vy * u + 1.2 * u * u
                if y < 20:
                    dr.pk(rr.choice((144, 145, 146, 151)), (vx * u, y, 0), z, (0x7C, 0x78, 0x76), rot=u * vx, tr=min(254, 255 * smooth(24, 50, u)))
        return None
    kos(k, 4, -190, 4, 80), kos(j, 4, 190, 4, 80)
    t = 22
    poz_ = [("rh", (72, 4, 0), 16), ("lh", (72, -14, 0), 10), ("rh", (70, -40, 0), 24), ("lh", (70, 16, 0), 4)]
    n = 0
    ara = 7.0
    while n < 41:
        f, L, s = (k, TK_, 1) if n % 2 == 1 else (j, TJ, -1)
        a = round(t)
        m_ = len(L)
        if m_ % 5 == 4:                                          # tekme
            f.k(a - 3, rf=(f.v("x", a) - s * 10, -60, 0), lean=-6), f.k(a, "hit", rf=(-s * 104, -120 - 10 * (m_ % 3), 0)), f.k(a, lean=-18), f.k(a + 4, rf=(-s * 190 - s * 30, 0, 0))
            p = (-s * 104, -120, 0)
        else:
            u, h, le = poz_[m_ % 4]
            f.k(a - 3, **{u: (-20, -24, 0)}, lean=-2), f.k(a, "hit", **{u: h}), f.k(a, lean=le, h=(88, 80, 84)[m_ % 3]), f.k(a + 3, **{u: (20, -20, 0)})
            p = (-s * 100, -150 + h[1] * -.5, 0)
        L.append(a)
        S.dizi(a, [[350, 349], [248, 45], [74]][n % 3], p, .4, (KJK, MOR)[n % 2 == 0], 2)
        carp(S, a, p, 1, 2 + n * .12, stop=0)
        t += ara
        ara = max(2.0, ara * .93)
        n += 1
    S.aura(k, t - 60, t + 40, .6), S.aura(j, t - 60, t + 40, .6, MOR)
    say = lambda L, q: sum(1 for a in L if a <= q)
    S.efk.append(lambda dr, q, n: (text(dr, str(say(TK_, q)), 150, 150, 84, KJK, w=18, slant=0), text(dr, str(say(TJ, q)), 850, 150, 84, MOR, w=18, slant=0)) and None if 20 <= q < SON[0] + 30 else None)
    # 20 - 21: durup bakarlar
    e = round(t) + 4
    for f in (k, j):
        kes(f, e), gard(f, e, 5)
    ust(S, e + 6, k, T_SORU, 12), k.k(e + 8, neck=-10), k.k(e + 18, neck=6)
    gul(j, e + 10, 2)
    # KJ ayagiyla bir tane daha; JK de; ayni anda
    V = cift_(e + 48)
    for f, s in ((k, 1), (j, -1)):
        kes(f, V - 16), f.k(V - 6, rh=(-46, -10, 0), lean=-14, h=78), f.k(V - 6, x=-s * 180), ayak(f, V - 15, V - 7, -s * 180, s, 40), f.k(V, "hit", rh=(76, 0, 0)), f.k(V, lean=24, h=84)
    S.yumruk(k, V - 18, V + 14, ("hr",), .12)
    TK_.append(V), TJ.append(V)
    SON[0] = V
    carp(S, V, (0, -130), 230, 28, bw=6, stop=3)
    S.isik(V, (0, -130, 0), 2.6, KJK, 16), S.isik(V + 2, (0, -130, 0), 1.7, MOR, 16), S.duman(V + 2, -130, 1.2), S.duman(V + 2, 130, 1.2)
    # kucuk bir tas ayakta: JK ufler
    S.arka_.append(lambda dr, q, n: dr.pk(151, (24 + (q - Z_ if q > Z_ else 0) * 5, 4, 0), .85, (0x7C, 0x78, 0x76), rot=(q - Z_) * 12 if q > Z_ else 0, tr=min(254, 255 * smooth(Z_ + 16, Z_ + 34, q))) if V + 4 <= q < Z_ + 34 else None)
    for f in (k, j):
        kes(f, V + 18), rahat(f, V + 18, 8), f.k(V + 34, neck=22), ust(S, V + 34, f, T_SORU, 14)
    Z_ = V + 62
    don(k, V + 50, 1), kes(k, Z_ - 10), k.k(Z_ - 4, h=70, lean=34, chest=20, neck=10), k.k(Z_, chest=4), k.k(Z_ + 14, h=95, lean=2, neck=0, chest=4)
    # yumruk tokusturma
    y = Z_ + 20
    a = max(kos(k, y, -58, 4, 60), kos(j, y, 58, 4, 60))
    for f in (k, j):
        kes(f, a), rahat(f, a, 4)
        f.touch(a + 9, a + 16, "rh", lambda q, f=f: ((-3, 3)[f is j], -150, 0), 4)
    carp(S, cift_(a + 9), (0, -150), 50, 5), S.isik(a + 9, (0, -150, 0), .5, MOR, 10)
    S.cek = [(0, dict(x=0, s=1.12))]
    return S.son(a + 34)


def duvar_():
    """White dalga gecer, Black sinirlendikce sertlesir; hep iskalar, duvari dover."""
    S = Grup2({"B": (60, -1), "S": (-120, 1)}, 79, 29, KUM)
    b, s = S.hep
    gard(s, 0, 1), rahat(b, 0, 1)
    WX = 190
    DEV = [9999]
    TUG, TUG2 = (0xB0, 0x5A, 0x40), (0x90, 0x44, 0x30)
    YAR = []

    def duv(dr, t, n):
        u = max(0, t - DEV[0])
        a = -math.radians(min(86, u * u * .55))
        R = lambda x, y: (WX + (x - WX) * math.cos(a) - y * math.sin(a), (x - WX) * math.sin(a) + y * math.cos(a), 0)
        sx = max([5 * math.sin(t * 3) for q in YAR if q <= t < q + 6] + [0])
        dr.seg(R(WX + 40 + sx, 10), R(WX + 40 + sx, -330), 90, TUG, wb=90)
        dr.seg(R(WX - 2 + sx, -4), R(WX + 82 + sx, -4), 20, TUG2), dr.seg(R(WX + sx, -368), R(WX + 80 + sx, -368), 20, TUG2)
        for r_ in range(9):
            y = -30 - r_ * 40
            dr.seg(R(WX + 2 + sx, y), R(WX + 78 + sx, y), 4, TUG2), dr.seg(R(WX + (26 if r_ % 2 else 54) + sx, y), R(WX + (26 if r_ % 2 else 54) + sx, y - 38), 4, TUG2)
        for q, y, L in [(a_, b_, c_) for a_, b_, c_ in CAT if t >= a_]:
            rr = random.Random(int(q))
            for g in range(6):
                an_ = rr.uniform(-1.3, 1.3)
                dr.seg(R(WX - 2, y), R(WX + min(80, L * math.cos(an_)), y + L * math.sin(an_)), 5, BLACK, wb=1)
    CAT = []
    S.arka_.append(lambda dr, t, n: duv(dr, t, n) if t < DEV[0] + 10 else None)
    S.efk.append(lambda dr, t, n: duv(dr, t, n) if t >= DEV[0] + 10 else None)
    # dil cikarir gibi el kol
    b.k(6, rh=(10, 60, 0), lh=(16, 60, 0), lean=10), b.k(10, neck=-10), b.k(14, neck=10), b.k(18, neck=-10), b.k(24, neck=0, rh=(-6, -70, 0), lh=(10, -70, 0), lean=0)
    ust(S, 14, s, T_UNL, 12)
    t = 40
    H3 = (0xE8, 0xE8, 0xF4)
    for n, (y, L) in enumerate(((-150, 40), (-120, 70), (-160, 100), (-140, 130))):
        sert = n / 3
        kes(s, t - 14)
        s.k(t - 5, x=WX - 190, rh=(-40 - 10 * n, -10, 0), lean=-8 - 4 * n, h=88 - 4 * n), ayak(s, t - 14, t - 6, WX - 180, 1, 30 + 3 * n)
        # beyaz tam duvarin onunde durur, son anda yok olur
        S.isinlan(b, t - 4, WX - 330 - 20 * n, d=1, c=H3)
        s.k(t, x=WX - 122, lean=16 + 3 * n, h=86), s.touch(t, t + 3, "rh", lambda q, y=y: (WX - 6, y, 0), 2.5), ayak(s, t - 5, t - 1, WX - 130, 1, 34)
        carp(S, t, (WX - 4, y), 60 + 34 * n, 6 + 5 * n, bw=(0, 0, 2, 4)[n], stop=1 + n // 2)
        S.isik(t, (WX - 4, y, 0), .4 + .3 * n, (0x18, 0x18, 0x18), 10)
        CAT.append((t, y, L)), YAR.append(t)
        S.aura(s, t + 4, t + 34, .3 + .16 * n, (0x20, 0x20, 0x20)) if n < 3 else None
        ust(S, t + 8, s, T_UNL if n else T_SORU, 10)
        gul(b, t + 8, 2) if n < 3 else None
        if n < 3:
            don(s, t + 9, -1), kes(s, t + 9.5), gard(s, t + 9.5, 5)
            S.isinlan(b, t + 24, WX - 60, d=-1, c=H3), kes(b, t + 27), rahat(b, t + 27, 4)
            don(s, t + 28, 1)
        t = cift_(t + 46)
    # hepsi iskaladi: siyah pes eder, oturur; beyaz duvara yaslanip esner
    t -= 46
    don(s, t + 14, -1), kes(s, t + 14.5), rahat(s, t + 15, 6, neck=20)
    e = yuru(s, t + 24, WX - 470, 6, 56)
    S.isinlan(b, t + 22, WX - 52, d=-1, c=H3), kes(b, t + 25), rahat(b, t + 25, 5)
    b.k(t + 40, lean=-10, x=WX - 34, rh=(10, 40, 0), lh=(16, 36, 0)), b.k(t + 52, neck=-14)
    gul(b, t + 54, 2)
    S.yazi(t + 60, "CREAK...", (WX - 20, -430, 0), 34, 22)
    DEV[0] = t + 74
    ust(S, t + 76, b, T_UNL, 8)
    # duvar SOLA, beyazin ustune yikilir
    G = cift_(t + 74 + 13)
    kes(b, G - 1), b.k(G - .5, air=1), b.k(G + 1, x=WX - 70), b.k(G + 1, "l", h=13, pitch=-88 * yon(b, G) * -1), b.k(G + 1, ra=(4, -97, 0), la=(-4, -98, 0), rh=(8, 74, 0), lh=(-6, 72, 0), lean=0, neck=0)
    carp(S, G, (WX - 180, -20), 170, 26, bw=5), S.duman(G, WX - 320, 1.3), S.duman(G + 2, WX - 60, 1.3)
    don(s, G + 6, 1), kes(s, G + 6.5), rahat(s, G + 7, 5), ust(S, G + 8, s, T_SORU, 14)
    s.k(G + 26, rh=(30, 6, 0), neck=14), s.k(G + 38, rh=(10, 76, 0), neck=-4), s.k(G + 44, h=88), s.k(G + 48, h=97)
    S.cek = [(0, dict(x=0, s=1.15))]
    return S.son(G + 60)


def virus():
    """I.G el sikarken ihanet eder; ultra virus modu acilir."""
    S = Grup2({"M": (-420, 1), "I": (420, -1)}, 80, 27, G_)
    m, i = S.hep
    rahat(m, 0, 1), rahat(i, 0, 1)
    e = max(yuru(m, 2, -60, 5, 60), yuru(i, 2, 60, 5, 60))
    H_ = lambda t: (0, -118 + 5 * math.sin(t * .9) * (t < e + 30), 0)
    for f in (m, i):
        rahat(f, e, 4), f.touch(e + 8, e + 40, "rh", H_, 4)
    carp(S, cift_(e + 8), (0, -118), 24, 2)
    # bicak: I.G'nin obur elinde mizrak belirir
    i.k(e + 24, lh=(-40, -30, 0))
    V = cift_(e + 40)
    P0 = lambda t: add(i.pose(t)["hl"], (0, 0, 0))
    S.efk.append(lambda dr, t, n: dr.silah("g", P0(t), (-1, .05, 0), -1) if e + 26 <= t < V + 26 else (dr.silah("g", (30, -5, 0), (-1, 0, 0), -1) if t >= V + 26 else None))
    S.isik(e + 26, add(i.pose(e + 26)["hl"], (0, 0, 0)), .5, IS, 8)
    ust(S, e + 28, m, T_SORU, 10)
    i.k(V - 5, lh=(-46, -20, 0), lean=-8), i.k(V, "hit", lh=(10, -44, 0)), i.k(V, lean=18, x=54)
    carp(S, V, (-50, -120), 110, 16, -1, bw=4), S.isik(V, (-50, -120, 0), 1.0, MK, 12)
    kes(m, V), m.k(V + 3, lean=26, neck=24, h=82), m.k(V + 18, neck=30)
    kes(i, V + 8), i.k(V + 26, lh=(16, -40, 0)), rahat(i, V + 28, 6, 130), ust(S, V + 40, i, T_SORU, 12)
    # hata ekranlari
    U = V + 44
    kar = lambda t: U <= t < U + 96 and (int(t / 3) % 5 == 0 or t > U + 26)
    S.koyu = lambda t: S_ if U + 26 <= t < U + 110 or (U <= t < U + 26 and int((t - U) / 3) % 3 == 0) else None
    for q, (x, y) in enumerate(((-330, -430), (250, -480), (-120, -350), (330, -300), (-400, -240))):
        def pencere(dr, t, n, x=x, y=y, a=U + 2 + q * 5):
            if a <= t < U + 104:
                tr = min(254, 255 * smooth(U + 88, U + 104, t))
                c = dr.cam.scr((x, y, 0))
                dr.flat((c[0] - 70, c[1]), (c[0] + 70, c[1]), 84, (0x30, 0x30, 0x34), tr), dr.flat((c[0] - 70, c[1]), (c[0] + 70, c[1]), 74, (0xD8, 0xD8, 0xDC), tr), dr.flat((c[0] - 74, c[1] - 26), (c[0] + 74, c[1] - 26), 20, MK, tr)
                if tr < 90:
                    text(dr, "ERROR", c[0] - 52, c[1] - 4, 24, BLACK, w=5, slant=0)
        S.arka_.append(pencere)
    for f in (i,):
        ust(S, U + 6, f, T_UNL, 14)
    S.aura(m, U + 18, U + 106, 1.25, MK), S.aura(m, U + 24, U + 104, .8, (0xFF, 0x50, 0x50))
    m.k(U + 10, neck=24), m.k(U + 26, neck=-14, lean=-6, chest=-10, h=98, rh=(-36, -36, 0), lh=(38, -38, 0))
    carp(S, cift_(U + 26), (-60, -100), 150, 22, bw=5), S.isik(U + 26, (-60, -110, 0), 2.4, MK, 18)
    S.arka_.append(lambda dr, t, n: cracks(dr, m.v("x", U + 26), (t - U - 26) / 2, 14, 380, 6, MK if U + 26 <= t < U + 110 else BLACK, 9) if t >= U + 26 else None)

    def bozuk(dr, t, n):
        """Kopuk piksel seritleri."""
        if U <= t < U + 100:
            r = random.Random(n)
            for _ in range(10):
                x, y = r.uniform(0, W), r.uniform(0, H)
                dr.flat((x, y), (x + r.uniform(30, 190), y), r.uniform(4, 16), r.choice((MK, (0x60, 0, 0), BEYAZ)), min(254, 60 + 195 * smooth(U + 80, U + 100, t)))
    S.efk.append(bozuk)
    for q in range(12):
        i.k(U + 26 + q * 4, h=(82, 86)[q % 2], lean=-10, rh=(24, 0, 0), lh=(30, -6, 0), neck=-8)
    # yavas uc adim: her adimda sarsinti
    x = m.v("x", U + 40)
    kes(m, U + 40)
    e = yuru(m, U + 40, 20, 9, 30, rh=(-30, -44, 0), lh=(30, -46, 0), neck=-10)
    for q in range(int((e - U - 40) / 9)):
        carp(S, cift_(U + 49 + q * 9), (m.v("x", U + 49 + q * 9), 0), 1, 9, stop=0)
    F = cift_(e + 16)
    kes(m, e), m.k(e + 8, rh=(30, 16, 0)), m.k(F - 1, rh=(40, 14, 0))
    kes(i, F - 2), i.k(F, x=130, h=88, lean=0, neck=0)
    m.touch(F, F + 1, "rh", lambda t: add(i.pose(F)["head"], (-22, 0, 0)), 2)
    carp(S, F, add(i.pose(F)["head"], (-20, 0, 0)), 240, 30, bw=8, stop=3), S.isik(F, add(i.pose(F)["head"], (-20, 0, 0)), 3.0, MK, 18)
    S.firlat(i, F, 1, 900, 300, 16, 0, 3), S.iz_toz(F + 2, 180, 1, .6), S.iz_toz(F + 6, 330, 1, .5)
    S.koyu = lambda t: S_ if U + 26 <= t < F + 14 or (U <= t < U + 26 and int((t - U) / 3) % 3 == 0) else None
    # normale doner; ellerini cirpar
    m.k(F + 14, rh=(60, 10, 0)), rahat(m, F + 22, 8)
    for q in range(3):
        m.k(F + 36 + q * 6, rh=(30, -20, 0), lh=(40, -24, 0)), m.k(F + 39 + q * 6, rh=(38, -26, 0), lh=(32, -18, 0))
    m.k(F + 58, rh=(-6, -70, 0), lh=(10, -70, 0))
    S.cek = [(0, dict(x=0, s=1.3)), (U + 24, dict(x=0, s=1.08))]
    return S.son(F + 66)


def mkrkj():
    """MKR - KJ: berabere."""
    S = Grup2({"M": (-360, 1), "KJ": (360, -1)}, 81, 32, GECE)
    m, k = S.hep
    rahat(m, 0, 1), rahat(k, 0, 1)
    m.k(0, var=1, sa=70, sx=22, sy=-38)
    S.isim(4, m, 34), S.isim(4, k, 34)
    m.k(20, neck=8), k.k(24, neck=6)
    # MKR eglenerek baslar
    kos(m, 38, -90, 3, 92), kos(k, 40, 90, 3, 92)
    t = cift_(58)
    t = S.sav(m, k, t, "yan", 7, "egil", bos=1)
    t = S.vur(k, m, cift_(t + 11), "karin", "karin", w=6, it=20)
    t = S.sav(m, k, cift_(t + 18), "ust", 8, "adim", bos=1)
    t = S.vur(k, m, cift_(t + 13), "kroki", "yuz", w=6, it=16)
    t = S.vur(k, m, t + 16, "donen", (170, 130, 14), w=8, agir=1)
    k.k(t, x=k.v("x", t) + 18 * yon(k, t)), k.k(t + 2, x=k.v("x", t))      # ayak yuze tam deger
    S.hata = [q for q in S.hata if q[0] != t]
    f_, p_ = k.pose(t)["fr"], next(h[1] for h in S.hits if h[0] == t)
    if math.dist(f_, S.hedef(k, m, t, "yuz")) > 9:
        S.hata.append((t, "rf", round(math.dist(f_, S.hedef(k, m, t, "yuz")))))
    S.bw[t] = 2
    # tirpani birakir
    e = S.kalk(m, t + 26, "kip")
    kes(k, t + 14), rahat(k, t + 16, 6)
    sg = 1 if k.v("x", e) > m.v("x", e) else -1
    don(m, e, sg), don(k, e, -sg)
    kes(m, e), rahat(m, e, 5), m.k(e + 6, rh=(30, -20, 0)), m.k(e + 10, rh=(38, -24, 0)), m.k(e + 14, rh=(30, -20, 0)), m.k(e + 20, rh=(-6, -70, 0))
    S.yazi(e + 4, "OK.", lambda q: add(m.pose(q)["head"], (0, -80, 0)), 40, 22, BEYAZ)
    S.aura(m, e + 16, e + 60, .7, MK), S.aura(k, e + 22, e + 60, .7)
    ust(S, e + 18, k, T_UNL, 10)
    # esit hiz: karsilikli
    t = e + 44
    kx = k.v("x", t)
    S.isinlan(m, t - 5, kx - sg * 112, d=sg, c=MK)
    L = [(m, k, "kros", "blok"), (k, m, "jab", "blok"), (m, k, "karin", "karin"), (k, m, "dirsek", "yuz"), (m, k, "tersel", "yuz"), (k, m, "alcak", ""), (m, k, "kafa", "yuz"), (k, m, "karin2", "karin"), (m, k, "kroki", "yuz"), (k, m, "cekic", "blok")]
    for a, d, tur, tp in L:
        t = cift_(t + 9)
        S.vur(a, d, t, tur, tp, w=5, it=14)
        S.stops[t] = 0
    # yumruk yumruga: uc kez, her seferinde baska yerde
    c = (m.v("x", t) + k.v("x", t)) / 2
    c = max(-120, min(120, c))
    t += 18
    for n, (x, h) in enumerate(((c, 91), (c - 230, 240), (c + 230, 91), (c, 300))):
        t = cift_(t)
        for f, d, col in ((m, -1, MK), (k, 1, KJK)):
            S.isinlan(f, t - 7, x + d * 118, h, d=-d, c=col)
            kes(f, t - 4)
            f.k(t - 3.5, air=1 if h > 100 else 0, ra=(-24, -80, 0), la=(26, -60, 0))
            f.k(t - 2, rh=(-24, -26, 0), lean=-4), f.k(t, "hit", rh=(77, 5, 0)), f.k(t, lean=15, neck=-8, x=x + d * 97)
        S.yumruk(k, t - 4, t + 8, ("hr",), .11)
        carp(S, t, (x, -h - 66), 110 + 20 * n, 12 + 3 * n, stop=2, bw=(1, 0, 2, 5)[n])
        S.isik(t, (x, -h - 66, 0), 1.1 + .3 * n, KJK if n % 2 else MK, 12), S.isik(t + 1, (x, -h - 66, 0), .7 + .2 * n, KJM, 12)
        t += 17
    # iner, 20 Series vs virus: son yumruklar yanaga
    for f, d in ((m, -1), (k, 1)):
        kes(f, t - 12), yay(f, t - 12, t, c + d * 260, 70, 330), in_(f, t, c + d * 260, -d)
    S.aura(m, t + 4, t + 44, 1.0, MK), S.aura(k, t + 4, t + 44, 1.0)
    S.arka_.append(lambda dr, q, n, t=t: cracks(dr, c, (q - t - 34) / 2, 15, 430, 7, BLACK, 9) if q >= t + 34 else None)
    for f, d in ((m, -1), (k, 1)):
        kes(f, t + 8), f.k(t + 20, h=70, lean=26, rh=(-50, -10, 0), lh=(40, -30, 0)), ayak(f, t + 8, t + 16, c + d * 260, -d, 44)
    V = cift_(t + 34)
    for f, d in ((m, -1), (k, 1)):
        S.isinlan(f, V - 6, c + d * 80, d=-d, c=MK if f is m else KJK)
        kes(f, V - 3), f.k(V - 2, rh=(-20, -20, 0)), f.k(V, h=89, lean=14, neck=-6, x=c + d * 52, lh=(-10, -50, 0)), ayak(f, V - 3, V - .5, c + d * 66, -d, 38)
    hk, hm = add(k.pose(V)["head"], (-18, 2, 0)), add(m.pose(V)["head"], (18, 2, 0))
    m.touch(V, V + 30, "rh", lambda q: hk, 2), k.touch(V, V + 30, "rh", lambda q: hm, 2)
    carp(S, V, (c, -180), 260, 30, bw=8, stop=4), S.isik(V, (c, -180, 0), 2.8, KJK, 18), S.isik(V + 1, (c, -180, 0), 1.8, KJM, 18)
    S.duman(V + 2, c - 300, 1.2), S.duman(V + 2, c + 300, 1.2)
    S.yumruk(k, V - 8, V + 34, ("hr",), .12)
    m.k(V + 4, neck=-26), k.k(V + 4, neck=-26), m.k(V + 28, neck=-26), k.k(V + 28, neck=-26)
    # kipirdamazlar... telefon calar
    Z = V + 32
    S.yazi(Z, "RING RING", (c + 90, -330, 0), 36, 22, BEYAZ)
    for f, d in ((m, -1), (k, 1)):
        kes(f, Z + 6), rahat(f, Z + 8, 8, c + d * 110)
    don(k, Z + 20, 1), k.k(Z + 28, rh=(12, 34, 0), neck=6)
    telefon_(S, k, Z + 26, 9999, "hr")
    k.k(Z + 29, rh=(16, 12, 0))
    ust(S, Z + 24, m, T_SORU, 14), m.k(Z + 44, rh=(16, -44, 0), lh=(-14, -44, 0))
    k.k(Z + 40, lh=(30, 0, 0)), k.k(Z + 46, lh=(24, 10, 0)), k.k(Z + 52, lh=(30, 0, 0))
    yuru(k, Z + 56, 640, 5, 74, rh=(16, 12, 0))
    S.yazi(Z + 62, "DRAW", (c - 110, -330, 0), 44, 40, BEYAZ)
    sirt(S, m, Z + 92, -1, 10, 50) if 0 else None
    m.k(Z + 84, neck=0)
    S.cek = [(0, dict(x=0, s=1.1)), (54, dict(max=1.4)), (e - 4, dict(max=1.5)), (t - 90, dict(x=c, s=1.0)), (V - 1, dict(x=c, s=1.25)), (Z + 4, dict(x=c + 40, s=1.2))]
    return S.son(Z + 104)


def mezar():
    """MKR gercekten olmez."""
    S = Grup2({"I": (-420, 1), "M": (150, -1)}, 82, 25, GECE)
    i, m = S.hep
    X = 150
    r = random.Random(2)
    S.arka_.append(lambda dr, t, n: (dr.seg((X + 60, -10, 0), (X + 60, -110, 0), 96, (0x7A, 0x7C, 0x88)), text(dr, "MKR", *dr.cam.scr((X + 24, -122, 0)), 26 * dr.cam.f / 6000, BLACK, w=6, slant=0), text(dr, "404", *dr.cam.scr((X + 32, -76, 0)), 18 * dr.cam.f / 6000, BLACK, w=4, slant=0)) and None)
    top_y = lambda t: 26 + 16 * smooth(A - 10, A, t) if 0 else 26
    S.efk.append(lambda dr, t, n: (dr.seg((X - 100, 4, 0), (X, 4, 0), 34 + 3 * math.sin(t * 3) * (kip(t)), (0x4E, 0x3A, 0x28)), dr.seg((X - 80, -8, 0), (X - 22, -8, 0), 26, (0x5C, 0x46, 0x30))) and None)
    kip = lambda t: any(a - 8 <= t < a + 4 for a in (A, B, C))
    CIC = lambda dr, p: (dr.seg(p, add(p, (0, 34, 0)), 4, (0x3A, 0x90, 0x48)), [dr.top(add(p, (9 * math.cos(q * 1.26), 9 * math.sin(q * 1.26), 0)), 7, (0xF0, 0x60, 0x90)) for q in range(5)], dr.top(p, 6, SARI))
    i.k(0, neck=16)
    e = yuru(i, 2, -40, 7, 46, rh=(30, -20, 0), neck=16)
    KO = e + 18
    kes(i, e), i.k(e + 10, neck=26, lean=8), i.k(KO, h=60, lean=36, rh=(54, -50, 0), chest=16), i.k(KO + 10, h=60), i.k(KO + 22, h=95, lean=6, rh=(-6, -70, 0), lh=(10, -70, 0), neck=24, chest=4)
    yer = (X - 60, -44, 0)
    A = KO + 56
    B, C = A + 48, A + 104
    el = {}
    S.efk.insert(0, lambda dr, t, n: CIC(dr, add(i.pose(t)["hr"], (2, -24, 0)) if t < KO else yer if t < B + 6 else add(EL(t), (0, -22, 0)) if t < C else add(m.pose(t)["hr"], (0, -20, 0))) and None)

    def EL(t):
        """Topraktan cikan elin ucu."""
        y = 0
        for a, b in ((A, A + 24), (B, C)):
            if a <= t < b + 6:
                y = 74 * smooth(a, a + 5, t) * (1 - smooth(b, b + 5, t))
        return (X - 38 + (0 if t < B else -14 * smooth(B + 3, B + 7, t)), 6 - y, 0)

    def kol(dr, t, n):
        p = EL(t)
        if p[1] < -4:
            dr.seg((X - 38, 10, 0), p, 14, KOYU)
            if A + 6 <= t < A + 24:                              # basparmak
                dr.seg(p, add(p, (0, -14, 0)), 8, KOYU)
    S.efk.insert(0, kol)
    S.gizli.append((m, 0, C))
    # I.G doner gider; el cikar; donunce saklanir
    don(i, KO + 30, -1)
    e2 = yuru(i, KO + 32, -190, 7, 46, neck=16)
    carp(S, cift_(A), (X - 40, 0), 40, 5), S.duman(A, X - 40, .3)
    don(i, A + 18, 1), kes(i, A + 18.5), rahat(i, A + 19, 5), ust(S, A + 22, i, T_SORU, 14)
    don(i, A + 42, -1)
    carp(S, cift_(B), (X - 40, 0), 1, 3, stop=0)
    # bu kez MKR komple cikar, cicegi koklar
    carp(S, cift_(C), (X - 40, -20), 110, 14, bw=3), S.duman(C, X - 40, .9), S.isik(C, (X - 40, -60, 0), 1.0, MK, 14)
    koy(m, C - 1, X - 40, -1), kes(m, C), rahat(m, C + .5, 1), m.k(C + 1, h=100, rh=(20, 20, 0), neck=8), m.k(C + 10, h=95, rh=(18, 26, 0)), m.k(C + 20, chest=-8, neck=14), m.k(C + 28, chest=6)
    don(i, C + 10, 1), kes(i, C + 10.5), rahat(i, C + 11, 4), ust(S, C + 13, i, T_UNL, 16)
    m.k(C + 34, lh=(40, 30, 0)), m.k(C + 39, lh=(30, 42, 0)), m.k(C + 44, lh=(40, 30, 0))
    sirt(S, i, C + 36, -1, 11, 50)
    F = C + 62
    S.yazi(F - 4, "THE END?", (0, -400, 0), 84, 60, BEYAZ)
    # perde: yumusak kararma
    S.efk.append(lambda dr, t, n: dr.flat((-40, H / 2), (W + 40, H / 2), H + 80, BLACK, min(254, 255 * (1 - smooth(F + 24, F + 46, t)))) if t >= F + 24 else None)
    S.cek = [(0, dict(x=-60, s=1.3))]
    return S.son(F + 50)


def sinek():
    """KJ sinegi yumrukla kovalar, etraf yikilir; JK yumusakca yakalar."""
    S = Grup2({"KJ": (-90, 1), "JK": (110, -1)}, 83, 28, YESIL)
    k, j = S.hep
    otur_(k, 0, 1, -90), otur_(j, 0, 1, 110)
    sandalye(S, -90, 1), sandalye(S, 110, -1)
    masa_(S, 10)
    k.k(0, lh=(28, 0, 0), neck=8), telefon_(S, k, 0, 9999)
    # sinegin yolu
    N = [(0, -420, -300), (14, -200, -260), (26, -70, -205), (40, -60, -200), (46, 20, -290), (58, 90, -230), (66, 40, -180), (78, -10, -260), (90, -160, -280), (104, -60, -236), (118, 60, -250), (140, 96, -196), (200, 96, -196)]
    fx, fy = [(a, b) for a, b, _ in N], [(a, c) for a, _, c in N]
    YAK, BIR = 146, 176
    sn = lambda t: (curve_(fx, t) + 9 * math.sin(t * 1.7), curve_(fy, t) + 7 * math.sin(t * 2.3), 0) if t < YAK else add(j.pose(t)["hr"], (0, -8, 0)) if t < BIR else (add(j.pose(BIR)["hr"], (0, -8, 0))[0] + 6 * (t - BIR) + 9 * math.sin(t * 1.7), -170 - 7 * (t - BIR) + 7 * math.sin(t * 2.3), 0)

    def sinek_(dr, t, n):
        p = sn(t)
        dr.top(p, 5, BLACK)
        for g in (-1, 1):
            dr.top(add(p, (g * 5, -5 - 2 * (n % 2), 0)), 4, BEYAZ)
        if n % 3 == 0 and not YAK <= t < BIR:
            pass
    S.efk.append(sinek_)
    S.yazi(10, "ZZZ", lambda t: add(sn(t), (0, -34, 0)), 20, 26)
    k.k(30, neck=-8), k.k(38, neck=8)
    # agac, kaya, direk: iskalayan yumruklarin ruzgari yikar
    HD = [(48, 330, 1), (72, -400, -1), (100, 440, 1)]

    def esya(dr, t, n):
        for (a, x, d), tur in zip(HD, "akd"):
            u = max(0, t - a - 4)
            an_ = math.radians(d * min(88, .9 * u * u))
            R = lambda px, py: (x + px * math.cos(an_) - py * math.sin(an_), px * math.sin(an_) + py * math.cos(an_), 0)
            if tur == "a":
                dr.seg(R(0, 8), R(0, -230), 30, KAHVE), [dr.top(R(*q), 62, (0x2F, 0x6B, 0x35)) for q in ((-34, -250), (34, -250), (0, -300))]
            elif tur == "k":
                dr.seg(R(0, 8), R(0, -190), 12, GRI2), dr.seg(R(-50, -200), R(50, -200), 60, (0xC8, 0x30, 0x30)), dr.seg(R(-40, -200), R(40, -200), 34, BEYAZ)
            else:
                dr.seg(R(0, 8), R(0, -330), 14, GRI2), dr.top(R(0, -340), 22, SARI)
    S.arka_.append(esya)
    for n, (a, x, d) in enumerate(HD):
        a = cift_(a)
        k.k(a - 5, rh=(-34, -10, 0), lean=-6), k.k(a, "hit", rh=(66, 46, 0) if d > 0 else (-60, 50, 0)), k.k(a, lean=14 * d), k.k(a + 9, rh=(20, -50, 0), lean=4)
        p = add(k.pose(a)["hr"], (0, 0, 0))
        S.yumruk(k, a - 6, a + 10, ("hr",), .1)
        carp(S, a, p, 50 + 20 * n, 8 + 4 * n, d, bw=(0, 2, 3)[n])
        S.soner(a, [291, 289, 291, 289], (p[0] + d * 260, p[1], 0), 1.5 + .4 * n, KJK, 3, 0), S.isik(a, p, .6 + .3 * n, KJM, 10)
        carp(S, cift_(a + 14), (x + d * 120, 0), 1, 12, stop=0), S.duman(a + 14, x + d * 120, .8)
        j.k(a, neck=-10), j.k(a + 8, neck=4), ust(S, a + 6, j, T_UNL, 10) if n else None
    S.aura(k, 84, 136, .5)
    # JK iki parmakla yakalar
    j.k(YAK - 8, rh=(16, 10, 0)), j.k(YAK, rh=(30, 24, 0), lean=0), j.k(YAK + 12, rh=(44, 6, 0), lean=8)
    carp(S, YAK, sn(YAK), 24, 1), S.isik(YAK, sn(YAK), .3, MOR, 10)
    ust(S, YAK + 6, k, T_SORU, 12), k.k(YAK + 4, neck=-4)
    j.k(BIR - 4, rh=(50, 20, 0)), j.k(BIR + 14, rh=(20, -56, 0), lean=4)
    k.k(BIR + 4, neck=-20), k.k(BIR + 18, neck=8)
    # ikinci sinek telefona konar
    Q = BIR + 26
    S.efk.append(lambda dr, t, n: (lambda p: (dr.top(p, 5, BLACK), [dr.top(add(p, (g * 5, -5 - 2 * (n % 2), 0)), 4, BEYAZ) for g in (-1, 1)]))(lerp((-460, -330, 0), add(k.pose(Q + 18)["hl"], (6, -26, 0)), min(1, (t - Q) / 18))) and None if t >= Q else None)
    ust(S, Q + 22, j, T_UNL, 14), k.k(Q + 26, neck=16), j.k(Q + 34, lean=-10, rh=(40, 30, 0), lh=(44, 26, 0))
    S.aura(k, Q + 26, Q + 80, .7)
    S.cek = [(0, dict(x=0, s=1.02)), (YAK - 14, dict(x=10, s=1.5))]
    return S.son(Q + 52)


def igjk():
    """JK isik hizinda I.G'nin mizragini kapar; mizrak TK cikar."""
    S = Grup2({"I": (-260, 1), "JK": (260, -1), "TK": (0, 1)}, 84, 30, KUM)
    i, j, t_ = S.hep
    gard(i, 0, 1), gard(j, 0, 1)
    i.k(0, var=1, sa=60, sx=22, sy=-36, iki=1)
    kos(i, 6, -60, 4, 80)
    t = cift_(28)
    # iki savurma, JK her seferinde arkada
    for n in range(3):
        d = 1 if n % 2 == 0 else -1
        kes(j, t - 9), S.isinlan(j, t - 9, i.v("x", t - 9) + d * 150, d=-d, c=MOR) if n else kos(j, t - 20, i.v("x", t) + 150, 4, 70)
        S.sav(i, j, t, ("yan", "ust", "alt")[n], 7, "yok", bos=1)
        kes(j, t - 1), S.isinlan(j, t - 1, i.v("x", t) - d * 130, d=d, c=MOR), kes(j, t + 2), rahat(j, t + 2, 4)
        S.yazi(t + 6, "HEY", lambda q: add(j.pose(q)["head"], (0, -54, 0)), 24, 9) if n == 1 else None
        don(i, t + 10, -d)
        t += 24
    # sirtina tik, mizragi kapar
    d = -1 if j.v("x", t) < i.v("x", t) else 1
    K_ = t - 4
    kes(i, K_), gard(i, K_, 4)
    S.isinlan(j, K_ + 6, i.v("x", K_) + d * 260, d=-d, c=MOR)
    i.k(K_ + 6, "l", var=1), i.k(K_ + 6.5, "l", var=0)
    kes(j, K_ + 9), rahat(j, K_ + 9, 5), j.k(K_ + 14, rh=(30, -20, 0))
    P = K_ + 62
    S.efk.append(lambda dr, q, n: dr.silah("g", j.pose(q)["hr"], (math.cos(1.57 + (max(0, q - K_ - 18) * .6 if q < K_ + 39 else 0)), -math.sin(1.57 + (max(0, q - K_ - 18) * .6 if q < K_ + 39 else 0)), 0), 1) if K_ + 8 <= q < P else None)
    don(i, K_ + 12, d), i.k(K_ + 16, rh=(20, -30, 0), lh=(26, -30, 0), neck=18), ust(S, K_ + 16, i, T_SORU, 12), i.k(K_ + 26, neck=0)
    j.k(K_ + 20, rh=(44, 10, 0)), j.k(K_ + 38, rh=(40, 6, 0)), j.k(K_ + 44, rh=(26, -10, 0))
    # I.G eliyle "sakin yapma"
    for q in range(4):
        i.k(K_ + 34 + q * 5, rh=((40, 40, 0), (50, 20, 0))[q % 2], lh=((44, 20, 0), (36, 40, 0))[q % 2])
    ust(S, K_ + 46, j, T_SORU, 12)
    hx = j.v("x", P)
    S.gizli.append((t_, 0, P + 2))
    S.isik(P, j.pose(P)["hr"], 1.3, IS, 16), carp(S, cift_(P), j.pose(P)["hr"], 1, 6, stop=0)
    koy(t_, P - 1, hx - d * 96, d), kes(t_, P + 2), rahat(t_, P + 2, 1, rh=(16, -44, 0), lh=(-16, -44, 0))
    ust(S, P + 4, j, T_UNL, 14)
    # JK kacmaya kalkar: ensesinden tutar
    V = cift_(P + 26)
    S.vur(t_, j, V, "tersel", "yuz", w=7, it=10), S.yazi(V, "SLAP", add(j.pose(V)["head"], (0, -60, 0)), 40, 14)
    S.vur(t_, j, V + 14, "itme", (150, 120, 14), w=7, agir=1), S.bw.update({V + 14: 3})
    # JK hala en hizli: yerde yok olur, TK'nin arkasinda selam verip gider
    W_ = V + 44
    S.isinlan(j, W_, t_.v("x", W_) - d * 100, 97, d=d, c=MOR), j.k(W_ + 1, "l", pitch=0, h=97), kes(j, W_ + 2), j.k(W_ + 2, air=0, rf=(j.v("x", W_ + 2) - d * 24, 0, 0), lf=(j.v("x", W_ + 2) + d * 24, 0, 0)), rahat(j, W_ + 2.5, 3)
    ust(S, W_ + 6, t_, T_UNL, 12), don(t_, W_ + 10, -d)
    j.touch(W_ + 7, W_ + 10, "rh", lambda q: add(t_.pose(W_)["head"], (-d * 20, 0, 0)), 3), S.yazi(W_ + 7, "TIK", add(t_.pose(W_)["head"], (0, -60, 0)), 28, 9)
    S.isinlan(j, W_ + 18, -d * 760, c=MOR)
    don(i, W_ + 26, 1 if t_.v("x", W_ + 26) > i.v("x", W_ + 26) else -1)
    don(t_, W_ + 30, 1 if i.v("x", W_ + 30) > t_.v("x", W_ + 30) else -1), ust(S, W_ + 32, i, T_UNL, 14)
    S.cek = [(0, dict(kim=[i, j], max=1.15)), (K_ + 5, dict(kim=[i, j], max=1.3)), (V + 10, dict(kim=[i, t_], x=0, s=1.1))]
    return S.son(W_ + 50)


def flas():
    """White sinirlenir, flash modu; Black de sinirlenir."""
    S = Grup2({"S": (90, -1), "B": (-90, 1)}, 85, 31, GOK)
    s, b = S.hep
    rahat(s, 0, 1), rahat(b, 0, 1)
    H3 = (0xF0, 0xF0, 0xFF)
    # dondurma: siyah bir fiske ile dusurur
    b.k(0, rh=(28, -4, 0))
    D = 26
    dn = lambda dr, t, n: (lambda p, r_: (dr.seg(add(p, (0, 16, 0)), add(p, (0, -6, 0)), 3, (0xD8, 0xA0, 0x50), wb=18, parts=4), dr.top(add(p, (0, -16, 0)), 12, (0xF0, 0x90, 0xB0))))(add(b.pose(t)["hr"], (4, -12, 0)) if t < D else (-50 + 3 * min(12, t - D), min(-14, -150 - 6 * (t - D) + 1.3 * (t - D) ** 2), 0), 0) and None if t < D + 200 else None
    S.efk.append(dn)
    b.k(10, rh=(18, 22, 0), neck=8), b.k(16, rh=(28, 0, 0), neck=0)
    s.k(D - 5, rh=(30, 0, 0)), s.k(D, "hit", rh=(74, -4, 0)), s.k(D, lean=10), s.k(D + 8, rh=(-6, -70, 0), lean=0)
    carp(S, D, (-40, -150), 30, 2)
    gul(s, D + 18, 3), b.k(D + 14, neck=24), ust(S, D + 16, b, T_UNL, 10)
    A = D + 36
    # flash modu
    S.aura(b, A, A + 92, .7, (0xFF, 0xFF, 0xFF)), S.dongu(A + 6, A + 28, ELEK, lambda t: (b.v("x", t), 0, 0), .7, BEYAZ, 2)
    b.k(A + 6, neck=-6, rh=(-30, -40, 0), lh=(30, -40, 0), lean=-4), ust(S, A + 6, s, T_UNL, 12)
    kes(s, A + 10), gard(s, A + 10, 5)
    t = A + 30
    L = [(1, 0), (-1, 0), (1, 1), (-1, 1), (1, 0), (-1, 0), (1, 1), (-1, 0), (1, 0), (-1, 1), (1, 0), (-1, 0)]
    TUR_ = ("jab", "kroki", "cekic", "karin", "tersel", "diz", "kros", "karin2")
    for n, (d, h) in enumerate(L):
        S.isinlan(b, t - 4, s.v("x", t) + d * 110, d=-d, c=H3)
        t = cift_(t)
        S.vur(b, s, t, TUR_[n % 8], "yok", w=3, it=0)
        S.stops[t] = 0
        S.isik(t, S.hits[-1][1], .4, BEYAZ, 7)
        kes(s, t), s.k(t + 1, neck=-16 * (1 if n % 2 else -.4), lean=(-8, 14)[n % 2], x=s.v("x", t) - d * 8), s.k(t + 3, lean=4, neck=0)
        t += 6
    # siyah diz coker... sonra o da sinirlenir
    kes(s, t), s.k(t + 6, h=60, lean=30, neck=20, rh=(16, -60, 0), lh=(24, -58, 0))
    d = 1 if b.v("x", t) > s.v("x", t) else -1
    kes(b, t), S.isinlan(b, t + 2, s.v("x", t) + d * 240, d=-d, c=H3), kes(b, t + 5), rahat(b, t + 5, 5)
    for q in range(3):
        b.k(t + 12 + q * 6, chest=(14, 4)[q % 2], h=(90, 96)[q % 2])
    B = t + 22
    S.aura(s, B, B + 46, .95, (0x18, 0x18, 0x18)), carp(S, cift_(B + 4), (s.v("x", t), 0), 1, 10, stop=0)
    don(s, B, d), s.k(B + 8, h=92, lean=-4, neck=-10, rh=(-34, -44, 0), lh=(36, -46, 0)), ust(S, B + 8, b, T_UNL, 12)
    # beyaz son hiz: siyah basparmagiyla... kafa atar
    V = cift_(B + 34)
    sx = s.v("x", V)
    kes(b, V - 14), b.k(V - 9, h=66, lean=26)
    S.isinlan(b, V - 4, sx + d * 92, d=-d, c=H3), kes(b, V - 1)
    kes(s, V - 8), s.k(V - 3, lean=-20, chest=-16, neck=-24), s.k(V, "hit", neck=26), s.k(V, lean=26, chest=20, h=88)
    P = add(s.pose(V)["head"], (d * 20, 0, 0))
    carp(S, V, P, 220, 28, d, bw=7, stop=3), S.isik(V, P, 2.2, (0x10, 0x10, 0x10), 16)
    S.firlat(b, V + .5, d, 700, 300, 26, 0, 3), S.iz_toz(V + 2, sx + d * 120, d, .45)
    rahat(s, V + 18, 8)
    # dondurmayi yerden alir, yalar
    x = -20
    don(s, V + 30, 1 if x > s.v("x", V + 30) else -1)
    e = yuru(s, V + 31, x + (40 if s.v("x", V + 30) > x else -40), 5, 50)
    kes(s, e), s.k(e + 6, h=62, lean=44, rh=(46, -62, 0)), s.k(e + 16, h=95, lean=2, rh=(18, 22, 0)), s.k(e + 22, neck=10), s.k(e + 28, neck=-4)
    y0 = dn
    S.efk[S.efk.index(dn)] = lambda dr, q, n: y0(dr, q, n) if q < e + 7 else (lambda p: (dr.seg(add(p, (0, 16, 0)), add(p, (0, -6, 0)), 3, (0xD8, 0xA0, 0x50), wb=18, parts=4), dr.top(add(p, (0, -16, 0)), 12, (0xF0, 0x90, 0xB0))))(add(s.pose(q)["hr"], (4, -12, 0))) and None
    ust(S, e + 30, s, T_UNL, 12), s.k(e + 34, neck=-20, lean=-8)
    S.cek = [(0, dict(x=0, s=1.5)), (A - 2, dict(x=30, s=1.2)), (V + 24, dict(kim=[s], max=1.5, x=0))]
    return S.son(e + 44)


def mkrjk():
    """JK MKR'nin cevresinde isik hizinda; MKR yalnizca kolunu uzatir."""
    S = Grup2({"M": (0, 1), "JK": (420, -1)}, 86, 31, GECE)
    m, j = S.hep
    rahat(m, 0, 1), gard(j, 0, 1)
    S.isim(3, m, 22), S.isim(3, j, 22)
    m.k(8, rh=(30, -20, 0)), m.k(12, rh=(44, 0, 0)), m.k(15, rh=(34, 10, 0)), m.k(18, rh=(44, 0, 0)), m.k(24, rh=(-6, -70, 0))
    S.aura(j, 14, 44, .6, MOR)
    t = 34
    P_ = [(1, 97), (-1, 97), (1, 230), (-1, 97), (1, 97), (-1, 230), (1, 97), (-1, 97), (1, 97)]
    for n, (d, h) in enumerate(P_):
        S.isinlan(j, t - 4, d * 112, h, d=-d, c=MOR)
        t = cift_(t)
        kes(j, t - 1)
        if h > 100:
            j.k(t - 1, air=1, ra=(-20, -70, 0), la=(20, -50, 0)), j.k(t, "hit", rh=(70, -56, 0)), j.k(t, lean=24)
            p = add(m.pose(t)["head"], (d * 16, -10, 0))
        else:
            j.k(t - .9, h=88, air=0, rf=(d * 112 + d * 26, 0, 0), lf=(d * 112 - d * 26, 0, 0)), j.k(t, "hit", **{("rh", "lh")[n % 2]: (76, (4, -30)[n % 3 == 1], 0)}), j.k(t, lean=16)
            p = (d * 22, (-170, -130)[n % 3 == 1], 0)
        carp(S, t, p, 40, 4, -d, stop=0), S.dizi(t, [350, 349], p, .4, MOR, 2)
        kes(m, t), m.k(t + 1.5, lean=-d * 9 * yon(m, t), neck=-d * 14 * yon(m, t)), m.k(t + 5, lean=0, neck=0)
        t += 8 if n < 5 else 6
    # duman icinde: yaralar piksel piksel kapanir
    S.isinlan(j, t, 330, 97, d=-1, c=MOR), kes(j, t + 3), j.k(t + 3, air=0, h=95, rf=(354, 0, 0), lf=(306, 0, 0)), rahat(j, t + 3.5, 5)
    kes(m, t + 4), rahat(m, t + 4, 6, neck=26)
    R_ = t + 8

    def yara(dr, q, n):
        if R_ <= q < R_ + 36:
            r = random.Random(n // 2)
            R = m.pose(q)
            for _ in range(16):
                a = r.choice(("head", "chest", "belly", "el", "er", "kl", "kr"))
                c = dr.cam.scr(add(R[a], (r.uniform(-18, 18), r.uniform(-18, 18), 0)))
                dr.flat(c, (c[0] + .5, c[1]), r.uniform(5, 13), (MK, (0x30, 0, 0), (0xFF, 0x70, 0x70))[_ % 3], tr=min(254, 255 * smooth(R_ + 12, R_ + 36, q)))
    S.efk.append(yara)
    ust(S, R_ + 18, j, T_UNL, 12), m.k(R_ + 24, neck=26), m.k(R_ + 32, neck=-6)
    S.aura(m, R_ + 24, R_ + 66, .6, MK)
    # JK cevresinde halka gibi; MKR gozlerini kapatmis bekler; tek kol
    q = R_ + 40
    for n in range(8):
        d = 1 if n % 2 else -1
        S.isinlan(j, q, d * (300 - 14 * n), d=-d, c=MOR)
        q += 5 if n < 5 else 4
    V = cift_(q + 2)
    kes(j, V - 3)
    d = 1 if j.v("x", V - 3) > 0 else -1
    kes(m, V - 12), don(m, V - 11, d), m.k(V - 1.5, rh=(20, -30, 0)), m.k(V, "hit", rh=(77, 6, 0)), m.k(V, lean=4, h=92)
    j.k(V - 1, "l", x=d * 200), j.k(V, "l", x=d * 98), j.k(V, h=95)
    Pp = add(m.pose(V)["hr"], (0, 0, 0))
    j.k(V, neck=-20)
    carp(S, V, Pp, 220, 28, bw=7, stop=4), S.isik(V, Pp, 2.2, MK, 16), S.isik(V + 1, Pp, 1.3, MOR, 16)
    # boynundan asilir gibi doner, yere yapisir
    kes(j, V), j.k(V + .5, air=1), j.k(V + 3, ra=(60, -40, 0), la=(66, -30, 0), rh=(30, 40, 0), lh=(40, 30, 0), neck=20)
    yay(j, V, V + 14, d * 150, 13, 240), j.k(V, pitch=0), j.k(V + 14, "l", pitch=-450)
    j.k(V + 14.01, "l", pitch=-90), S.yere(j, V + 14.02, d * 150, d, 20)
    carp(S, cift_(V + 14), (d * 150, 0), 120, 18, bw=2), S.duman(V + 14, d * 150, 1.0)
    S.arka_.append(lambda dr, u, n: cracks(dr, d * 150, (u - V - 14) / 2, 12, 240, 4, BLACK, 9) if u >= V + 14 else None)
    m.k(V + 14, rh=(77, 6, 0)), rahat(m, V + 24, 8)
    # telefon gibi saatine bakar, elini uzatir
    m.k(V + 44, rh=(20, 4, 0), neck=14), m.k(V + 54, rh=(20, 4, 0), neck=14), m.k(V + 62, rh=(50, -44, 0), neck=6, lean=10), j.k(V + 66, rh=(30, 40, 0))
    S.cek = [(0, dict(x=0, s=1.12)), (R_ - 2, dict(x=100, s=1.3)), (R_ + 38, dict(x=0, s=1.12))]
    return S.son(V + 76)


HEPSI = """telefon_kir sakar ciddi cekic sinek tk rejen yaris duvar_ igjk seri20 flas ikiye1 mkrjk virus mkrkj mezar""".split()
if __name__ == "__main__":
    an.derle(sys.argv[2:] or HEPSI, sys.argv[1] if len(sys.argv) > 1 else "cikti/Anlar_2.piv", "an2")
