"""
BLACK VS WHITE 2 devami – motor. 1080x720, 11 fps (kullanicinin dosyasi); hikaye zamani 22/sn, iki birim = bir kare.

2B'de figurler Pivot'un YERLESIK cop adami (tek nesne, 12 parca): Pivot'ta elle duzenlenebilir. Zemin = ekranin alt kenari.
Hareketler s (bakis yonu) ile yazilir; her hareket, figurun o andaki halinden devam eder (kes).
"""
import math
import random

import kj_motor

W, H = 1080, 720
kj_motor.W, kj_motor.H = W, H
kj_motor.EFFECT = 16                                           # kullanicinin 14 figurunden sonra eklenen tek cizgi
import sai_motor  # noqa: E402
from ikili import *  # noqa: E402,F401,F403
from pivot_format import Frame, Instance  # noqa: E402

BLU, BEYAZ, GRI = (0, 0, 0xE6), (255, 255, 255), (0x70, 0x70, 0x74)
T_TOP, T_DASH, T_GOZ, T_SER, T_UNL, T_COM, T_HALKA, T_SORU, T_INF = 2, 6, 7, 8, 9, 15, 12, 13, 14
G_, S_, B_ = 1, 2, 3                                           # zeminler: gri, siyah, beyaz
FIG = {}                                                       # tip -> varsayilan acilar (derlemede dolar)
CH = ("x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf", "ra", "la", "pitch", "air")
W0 = 712                                                       # zeminin ekrandaki y'si


def yon(f, t):
    return 1 if math.cos(math.radians(f.v("yaw", t))) >= 0 else -1


def kes(f, t):
    """t'den sonrasini sil, o anki hali sabitle: her hareket buradan baslar."""
    for n in list(f.ch):
        v = f.v(n, t)
        f.ch[n] = [q for q in f.ch[n] if q[0] < t] + [(t, v, "m")]
    f.pins = [(a, min(b, t), *q) for a, b, *q in f.pins if a <= t]


def don(f, t, d):
    """Tek karede don; on/arka ayak yer degistirir (siluette gorunmez)."""
    if yon(f, t) != d:
        kes(f, t)
        y = 0 if d > 0 else 180
        r, l = f.vec("rf", t), f.vec("lf", t)
        f.k(t - .5, "l", yaw=180 - y)
        f.k(t, "l", yaw=y)
        f.k(t - .5, "l", rf=r, lf=l)
        f.k(t, "l", rf=l, lf=r)


def ayak(f, t0, t1, x, s, w=25):
    a, b = f.v("rf_x", t0), f.v("lf_x", t0)
    A, B = x - s * w, x + s * w
    ileri = (A + B - a - b) * s > 0
    m, n = (t1 - t0) * .62, (t1 - t0) * .38
    for ft, p, q, ilk in (("lf", b, B, ileri), ("rf", a, A, not ileri)):
        if abs(p - q) > 5 or f.v(ft + "_y", t0) < -2:
            u = (t0, t0 + m) if ilk else (t0 + n, t1)
            f.step(ft, u[0], u[1], q, lift=min(16, 4 + abs(p - q) * .1))


def gard(f, t, n=6, x=None, **kw):
    s = yon(f, t)
    kes(f, t)
    x = f.v("x", t) if x is None else x
    f.k(t + n, **dict(dict(x=x, h=91, lean=8, chest=9, neck=-3, pitch=0, rh=(27, -18, 0), lh=(42, -8, 0)), **kw))
    ayak(f, t, t + n, x, s)
    return t + n


def rahat(f, t, n=8, x=None, **kw):
    return gard(f, t, n, x, **dict(dict(h=97, lean=2, chest=4, neck=2, rh=(-10, -72, 0), lh=(12, -71, 0)), **kw))


def yuru(f, t, x1, adim=9, boy=46, **kw):
    """Yuruyus; bittigi zaman."""
    s = yon(f, t)
    kes(f, t)
    x0 = f.v("x", t)
    d = 1 if x1 > x0 else -1
    n = max(1, round(abs(x1 - x0) / boy))
    for q in range(n):
        a, b = t + q * adim, t + (q + 1) * adim
        xe = x0 + (x1 - x0) * (q + 1) / n
        ft = "rf" if q % 2 == 0 else "lf"
        g = 1 if ft == "rf" else -1
        f.hold(a, "rf", "lf")
        f.step(ft, a, b - .5, xe + d * boy * .45, lift=9)
        f.k((a + b) / 2, h=97)
        f.k(b, x=xe, h=93, **dict(dict(lean=4, chest=5, neck=1, rh=(3 - 19 * g * d * s, -69, 0), lh=(3 + 19 * g * d * s, -69, 0)), **kw))
    return t + n * adim


def kos(f, t, x1, adim=5, boy=62):
    s = yon(f, t)
    kes(f, t)
    n = max(1, round(abs(x1 - f.v("x", t)) / boy))
    run(f, t, t + n * adim, f.v("x", t), x1, s, adim)
    return t + n * adim


def zipla(f, t, n, x1, tepe, tur=0, h1=70):
    """Sicrama; tur: takla sayisi (+ one, - geri)."""
    s = yon(f, t)
    kes(f, t)
    f.k(t + 4, h=62, lean=24, chest=16, neck=-14, rh=(-30, -50, 0), lh=(-22, -56, 0))
    a, b = t + 4, t + 4 + n
    f.k(a, air=0)
    f.k(a + 1, air=1, ra=(-12, -92, 0), la=(4, -92, 0))
    yay(f, a, b, x1, h1, tepe)
    f.k(a, pitch=0)
    f.k(b, "l", pitch=360 * tur)
    if tur:
        f.k((a + b) / 2, h=f.v("h", (a + b) / 2), lean=30, chest=30, neck=20, rh=(34, -40, 0), lh=(40, -44, 0), ra=(26, -46, 0), la=(34, -42, 0))
    else:
        f.k((a + b) / 2, lean=10, chest=8, neck=0, rh=(20, 10, 0), lh=(40, 0, 0), ra=(-20, -66, 0), la=(26, -60, 0))
    f.k(b + .01, "l", pitch=0)
    return in_(f, b, x1, s, h1)


def in_(f, b, x1, s, h1=70):
    f.k(b, air=1, rf=(x1 - s * 25, 0, 0), lf=(x1 + s * 25, 0, 0), ra=(-25, -h1, 0), la=(25, -h1, 0), lean=20, chest=12, neck=-14, rh=(4, -60, 0), lh=(30, -44, 0))
    f.k(b + .01, air=0)
    f.k(b + 3, h=58, lean=30, chest=16, neck=-24)
    f.k(b + 9, h=91, lean=8, chest=9, neck=-3, rh=(27, -18, 0), lh=(42, -8, 0))
    return b + 9


#            mesafe, uzuv, hedef, itis
VUR = dict(kros=(138, "rh", "yuz"), jab=(138, "lh", "yuz"), kroki=(118, "rh", "yuz"), karin=(122, "lh", "karin"), karin2=(122, "rh", "karin"), aparkat=(82, "rh", "cene"),
           itme=(122, "rf", "karin"), yuksek=(128, "rf", "yuz"), donen=(128, "rf", "yuz"), diz=(74, "rk", "karin"), supur=(122, "rf", "ayak"), cekic=(112, "rh", "tepe"))
TEP = dict(kros=26, jab=16, kroki=30, karin=24, karin2=24, aparkat=10, itme=60, yuksek=34, donen=44, diz=16, supur=0, cekic=6)


class Sahne:
    def __init__(self, kx=-400, wx=400, ks=1, ws=-1, seed=1):
        mk = lambda c, x, s, sil: Er(c, sil, x=x, yaw=0 if s > 0 else 180, h=97, lean=2, chest=4, neck=2, tw=0, pitch=0, air=0, var=0,
                                     rf=(x - s * 24, 0, 0), lf=(x + s * 24, 0, 0), rh=(-10, -72, 0), lh=(12, -71, 0), ra=(-20, -90, 0), la=(20, -90, 0))
        self.K, self.W = mk(BLACK, kx, ks, "s"), mk(BEYAZ, wx, ws, "u")
        self.hits, self.stops, self.cek, self.efk, self.arka_, self.bw, self.r = [], {}, [], [], [], {}, random.Random(seed)
        self.hata, self.gizli, self.ek = [], [], []

    # ------------------------------------------------------------------ vurus + tepki
    def hedef(self, a, d, t, nere):
        s = yon(a, t)
        R = d.pose(t)
        if nere == "yuz":
            return add(R["head"], (-s * 24, 0, 0))
        if nere == "karin":
            return add(R["belly"], (-s * 12, 0, 0))
        if nere == "cene":
            return add(R["head"], (-s * 6, 25, 0))
        if nere == "tepe":
            return add(R["head"], (-s * 8, -24, 0))
        return (d.v("lf_x", t) - s * 6, -8, 0)

    def vur(self, a, d, t, tur, tepki="", w=6, it=None, agir=0, bos=0):
        """a, d'ye t aninda vurur. w: hazirlik. tepki: yuz/karin/blok/egil/geri/yok/ucus(...)"""
        dx, x0 = d.v("x", t), a.v("x", t - w)
        s = 1 if dx > x0 else -1
        don(a, t - w, s)
        kes(a, t - w)
        R, uz, nere = VUR[tur]
        x = dx - s * R
        if abs(x - x0) < 9:
            x = x0
        k = a.k
        b = t - max(2, w * .38)
        ge = x0 + (x - x0) * .45
        if uz in ("rh", "lh"):
            ob = "lh" if uz == "rh" else "rh"
            hz = {"kros": (-16, -32, 0), "jab": (14, -26, 0), "kroki": (-34, -14, 0), "karin": (-20, -50, 0), "karin2": (-20, -50, 0), "aparkat": (-14, -72, 0), "cekic": (-22, 34, 0)}[tur]
            alc = {"karin": 77, "karin2": 77, "aparkat": 80}.get(tur, 89)
            k(b, x=ge, h={"aparkat": 58, "karin": 80, "karin2": 80}.get(tur, 91), lean={"aparkat": 24, "cekic": -8}.get(tur, 0), chest={"aparkat": 12, "cekic": -8}.get(tur, 2), neck=2, **{uz: hz, ob: (30, -26, 0)})
            k(t, x=x, h=alc, lean={"karin": 21, "karin2": 21, "aparkat": 8, "cekic": 22}.get(tur, 14), chest={"aparkat": 3}.get(tur, 9), neck=-10, **{ob: (10, -42, 0)})
            k(t, "hit", **{uz: {"aparkat": (34, 10, 0), "karin": (68, -26, 0), "karin2": (68, -26, 0), "cekic": (64, 14, 0)}.get(tur, (77, 5, 0))})
            if tur == "aparkat":
                k(t + 3, h=97, lean=2, chest=-5, neck=-14, rh=(24, 72, 0), lh=(-12, -58, 0))
            else:
                k(t + 2, **{uz: {"kroki": (60, -26, 0), "cekic": (62, -48, 0)}.get(tur, (74, 2, 0))}, x=x + s * 2)
            ayak(a, t - w, t, x, s, 30)
        elif uz == "rf":
            P = {"itme": ((4, -40), (42, -78), (98, -110), -20, 95), "supur": ((-30, -8), (30, -14), (96, -8), -10, 50)}.get(tur, ((6, -42), (42, -92), (84, -148), -30, 98))
            ayak(a, t - w, t - 1, x, s, 25)
            a.ch["rf_x"] = [q for q in a.ch["rf_x"] if q[0] <= t - w]
            a.ch["rf_y"] = [q for q in a.ch["rf_y"] if q[0] <= t - w]
            k(t - w * .66, rf=(ge + s * P[0][0], P[0][1], 0))
            k(b, x=ge + (x - ge) * .5, h=min(P[4], 95), lean=-8, chest=-2, neck=10, rh=(20, -44, 0), lh=(24, -40, 0), rf=(x + s * P[1][0], P[1][1], 0))
            k(t, x=x, h=P[4], lean=P[3], chest=-6, neck=22, rh=(-24, -48, 0), lh=(34, -40, 0))
            k(t, "hit", rf=(x + s * P[2][0], P[2][1], 0))
            k(t + 2, rf=(x + s * (P[2][0] - 3), P[2][1], 0))
            if tur == "donen":
                m = t - max(3, int(w * .7))
                y = a.v("yaw", t)
                for q, v in ((m, y), (m + .4, 180 - y), (t - 2.4, 180 - y), (t - 2, y)):
                    k(q, "l", yaw=v)
            k(t + 6, x=x, h=94, lean=-4, chest=2, neck=6, rf=(x + s * 26, -40, 0), rh=(14, -46, 0), lh=(34, -30, 0))
            k(t + 11, rf=(x - s * 25, 0, 0), h=91, lean=8, chest=9, neck=-3, rh=(27, -18, 0), lh=(42, -8, 0))
        else:                                                  # diz
            ayak(a, t - w, t - 1, x, s, 22)
            a.ch["rf_x"] = [q for q in a.ch["rf_x"] if q[0] <= t - w]
            a.ch["rf_y"] = [q for q in a.ch["rf_y"] if q[0] <= t - w]
            k(b, x=ge, h=92, lean=6, chest=8, rh=(58, -10, 0), lh=(62, 0, 0))
            k(t, x=x, h=98, lean=-10, chest=6, neck=4, rh=(44, -34, 0), lh=(48, -30, 0), rf=(x + s * 22, -84, 0))
            k(t + 7, rf=(x - s * 25, 0, 0), h=91, lean=8, chest=9, neck=-3)
        if uz != "rf":
            k(t + 9, x=x, h=91, lean=8, chest=9, neck=-3, rh=(27, -18, 0), lh=(42, -8, 0))
        if bos:                                                # bosa giden vurus
            self.kac(d, t, tepki or "egil", s)
            return t
        if yon(d, t) == s:                                     # arkadan yiyince vurana doner
            don(d, t, -s)
        if uz != "rk":
            self.kes_temas(a, d, t, uz, nere, tepki, s)
        p = TEP[tur] * (1.7 if agir else 1) if it is None else it
        tepki = tepki or {"karin": "karin", "tepe": "tepe", "ayak": "dus"}.get(nere, "yuz")
        P = a.pose(t)[{"rh": "hr", "lh": "hl", "rf": "fr", "rk": "kr"}[uz]]
        self.hits.append((t, P, (70 if agir else 48) if tepki != "blok" else 34, 14 if agir else 5, s))
        self.stops[t] = 2 if agir else 1
        self.tepki(d, t, tepki, s, p)
        return t

    def kes_temas(self, a, d, t, uz, nere, tepki, s):
        kes(d, t)
        if tepki == "blok":
            R = d.pose(t)
            p = add(R["chest"], (-s * 30, -14 if nere != "karin" else 26, 0))
        else:
            p = self.hedef(a, d, t, nere)
        a.touch(t, t + 1, uz, lambda q, p=p: p)
        R = a.pose(t)
        e = math.dist(R[uz[1] + uz[0]], p)
        if e > 9:
            self.hata.append((t, uz, round(e)))

    def tepki(self, d, t, tur, s, p):
        """s: vurusun yonu. d, -s yonune bakar."""
        kes(d, t)
        k, x = d.k, d.v("x", t)
        if tur == "yuz":
            k(t + 2, x=x + s * p * .5, h=90, lean=-7, chest=-3, neck=-36, rh=(14, -44, 0), lh=(30, -34, 0))
            k(t + 7, x=x + s * p, lean=2, chest=5, neck=-9)
            k(t + 13, lean=8, chest=9, neck=-3, h=91, rh=(27, -18, 0), lh=(42, -8, 0))
            ayak(d, t + 1, t + 8, x + s * p, -s)
        elif tur == "karin":
            k(t + 2, x=x + s * p * .6, h=85, lean=30, chest=26, neck=20, rh=(26, -52, 0), lh=(32, -46, 0))
            k(t + 8, x=x + s * p, h=84, lean=24, chest=20, neck=12)
            k(t + 16, h=91, lean=8, chest=9, neck=-3, rh=(27, -18, 0), lh=(42, -8, 0))
            ayak(d, t + 1, t + 8, x + s * p, -s)
        elif tur == "tepe":
            k(t + 2, h=74, lean=34, chest=24, neck=30, rh=(12, -60, 0), lh=(24, -56, 0))
            k(t + 8, h=80, lean=26, chest=20, neck=16)
            k(t + 16, h=91, lean=8, chest=9, neck=-3, rh=(27, -18, 0), lh=(42, -8, 0))
        elif tur == "blok":
            k(t - 3, rh=(25, 6, 0), lh=(31, 0, 0), lean=6, chest=8)
            k(t + 2, x=x + s * p * .5, h=86, lean=-2, chest=6, neck=4, rh=(20, 4, 0), lh=(26, -2, 0))
            k(t + 8, x=x + s * p * .6, h=91, lean=8, chest=9, neck=-3, rh=(27, -18, 0), lh=(42, -8, 0))
            ayak(d, t + 1, t + 7, x + s * p * .6, -s)
        elif tur == "dus":
            self.firlat(d, t, s, 40, 96, 9)
        elif isinstance(tur, tuple):
            self.firlat(d, t, s, *tur)

    def kac(self, d, t, tur, s):
        n = 6
        kes(d, t - n)
        k, x = d.k, d.v("x", t - n)
        if tur == "egil":
            k(t - 1, h=50, lean=42, chest=28, neck=-4, rh=(18, -42, 0), lh=(30, -34, 0))
            k(t + 3, h=48, lean=44)
        elif tur == "geri":
            k(t - 1, x=x + s * 12, h=86, lean=-26, chest=-20, neck=0, rh=(4, -56, 0), lh=(20, -50, 0))
            k(t + 2, lean=-28)
            ayak(d, t - n, t - 1, x + s * 8, -s, 32)
        elif tur == "adim":
            k(t, x=x + s * 60, h=88, lean=0, chest=4, neck=2)
            ayak(d, t - n, t, x + s * 60, -s)
        k(t + 10, h=91, lean=8, chest=9, neck=-3, rh=(27, -18, 0), lh=(42, -8, 0))

    # ------------------------------------------------------------------ ucus, dusus, kalkis
    def firlat(self, d, t, s, mes, tepe, n, kay=50, tak=0):
        """Sirtustu ucar. tak: fazladan geri takla."""
        don(d, t, -s)
        kes(d, t)
        k, x, h = d.k, d.v("x", t), d.v("h", t)
        k(t + .5, air=1)
        k(t + 2, lean=20, chest=24, neck=26, pitch=-20, rh=(58, 10, 0), lh=(62, -4, 0), ra=(44, -74, 0), la=(56, -62, 0))
        L = t + n
        yay(d, t, L, x + s * mes, 13, max(tepe, h + 2))
        k(t + n * .6, pitch=-62 - 300 * tak * .6, lean=6, chest=4, neck=4, rh=(40, 50, 0), lh=(50, 30, 0), ra=(24, -84, 0), la=(40, -76, 0))
        self.yere(d, L, x + s * mes, s, kay, 360 * tak)
        return L

    def yere(self, d, L, x, s, kay=50, taban=0):
        k = d.k
        k(L, x=x, h=13, pitch=-86 - taban, lean=5, chest=6, neck=14, rh=(30, 50, 0), lh=(40, 36, 0), ra=(30, -84, 0), la=(46, -74, 0))
        k(L + 3, h=24, pitch=-93 - taban)
        k(L + 7, h=9, pitch=-90 - taban, lean=2, chest=3, neck=8, rh=(6, 73, 0), lh=(-10, -72, 0), ra=(4, -99, 0), la=(20, -90, 0))
        k(L + 12, x=x + s * kay)
        if taban:
            k(L + 12, pitch=-90 - taban)
            k(L + 12.01, "l", pitch=-90)
        self.efk.append(("toz", L, x, s))
        self.hits.append((L, (x, 0, 0), 0, 6, s))
        return L + 12

    def kalk(self, f, t, tur="otur"):
        """Sirtustu yatandan ayaga."""
        kes(f, t)
        s, k, x = yon(f, t), f.k, f.v("x", t)
        if tur == "otur":
            k(t + 5, neck=40, chest=16, rh=(-20, -40, 0), lh=(-6, -60, 0))
            k(t + 14, h=13, pitch=-22, lean=14, chest=18, neck=10, rh=(-24, -50, 0), lh=(30, -36, 0), ra=(58, -34, 0), la=(70, -22, 0))
            k(t + 14, air=1, rf=(x + s * 52, 0, 0), lf=(x + s * 66, 0, 0))
            k(t + 18, air=0)
            k(t + 20, pitch=-14, lean=22, chest=22, neck=0)
            k(t + 28, x=x + s * 34, h=40, pitch=0, lean=44, chest=24, neck=-20, rh=(10, -66, 0), lh=(30, -40, 0))
            f.step("rf", t + 20, t + 27, x + s * 8, lift=8)
            e = t + 42
            k(e, x=x + s * 36, h=91, lean=8, chest=9, neck=-3, rh=(27, -18, 0), lh=(42, -8, 0))
            f.above(t + 1, t + 28)
            return e
        if tur == "takla":
            k(t + 4, pitch=-150, h=30, lean=34, chest=34, neck=40, ra=(40, -34, 0), la=(46, -28, 0), rh=(30, -40, 0), lh=(34, -44, 0))
            k(t + 8, pitch=-262, h=40, x=x - s * 64)
            x1 = x - s * 104
            k(t + 12, "l", pitch=-360, x=x1)
            k(t + 12, h=52, air=1, lean=30, chest=16, neck=-20, ra=(-25, -52, 0), la=(28, -52, 0), rf=(x1 - s * 25, 0, 0), lf=(x1 + s * 28, 0, 0), rh=(10, -62, 0), lh=(30, -40, 0))
            f.above(t + 1, t + 11)
            k(t + 12.01, "l", pitch=0)
            k(t + 12.01, air=0)
            k(t + 20, x=x1 - s * 6, h=91, lean=8, chest=9, neck=-3, rh=(27, -18, 0), lh=(42, -8, 0))
            return t + 20
        # kip-up
        k(t + 5, pitch=-128, h=26, lean=20, chest=20, neck=30, ra=(60, -20, 0), la=(66, -10, 0), rh=(4, 40, 0), lh=(10, 46, 0))
        k(t + 9, pitch=-50, h=62, x=x + s * 26, ra=(10, -92, 0), la=(24, -88, 0), lean=-10, chest=-12, neck=0)
        x1 = x + s * 44
        k(t + 13, pitch=0, h=64, x=x1, lean=14, chest=10, neck=-8, air=1, ra=(-25, -64, 0), la=(26, -64, 0), rf=(x1 - s * 25, 0, 0), lf=(x1 + s * 26, 0, 0), rh=(20, -44, 0), lh=(36, -30, 0))
        f.above(t + 1, t + 8)
        k(t + 13.01, air=0)
        k(t + 19, h=91, lean=8, chest=9, neck=-3, rh=(27, -18, 0), lh=(42, -8, 0))
        return t + 19

    def isinlan(self, f, t, x1, h1=None, d=None, c=None):
        """Dash: beden bir kare yok, yerinde ve varista kullanicinin dash figuru."""
        kes(f, t)
        x, h = f.v("x", t), f.v("h", t)
        c = c or (BLU if f is self.W else BLACK)
        self.gizli.append((f, t, t + 2))
        dx, dh = x1 - x, (h1 or h) - h
        for ft in ("rf", "lf"):
            p = f.vec(ft, t)
            f.k(t + 1, "l", **{ft: (p[0] + dx, p[1], 0)})
        f.k(t + 1, "l", x=x1, h=h + dh)
        if d:
            don(f, t + 2, d)
        self.efk += [("dash", t, x + dx * .25, -h - dh * .25 - 30, c), ("dash", t + 1, x + dx * .75, -h - dh * .75 - 30, c)]
        return t + 2

    def sav(self, a, d, t, tur="ust", w=8, tepki="", it=30, agir=0, carp=0, bos=0):
        """Silahla vurus. ust/alt/yan. carp: iki silah carpisir (d ayri sav ile cagrilir, tepkisiz)."""
        s = 1 if d.v("x", t) > a.v("x", t - w) else -1
        don(a, t - w, s)
        kes(a, t - w)
        x = d.v("x", t) - s * (232 if carp else 168) if not carp else a.v("x", t - w)
        q = lambda v: v if s > 0 else 180 - v
        A0, A1, A2, p0, p1, p2 = {"ust": (128, 4, -28, (4, 34), (46, 0), (34, -40)), "alt": (-128, 14, 74, (-26, -52), (46, -12), (40, 36)),
                                  "yan": (168, 2, -14, (-22, 4), (48, -6), (30, -28))}[tur]
        k, b = a.k, t - max(2, w * .35)
        k(b, x=a.v("x", t - w) + (x - a.v("x", t - w)) * .4, lean=-6, chest=-6, neck=6, h=86, sa=q(A0), sx=p0[0], sy=p0[1], iki=1)
        k(t, x=x, lean=16, chest=12, neck=-10, h=86, sx=p1[0], sy=p1[1])
        k(t, "hit", sa=q(A1 + (22 if carp else 0)))
        if not carp:
            k(t + 4, sa=q(A2), sx=p2[0], sy=p2[1])
        ayak(a, t - w, t, x, s, 32)
        k(t + 12, sa=q(58), sx=26, sy=-34, lean=8, chest=9, neck=-3, h=91)
        if carp or bos:
            if bos:
                self.kac(d, t, tepki or "egil", s)
            return t
        self.hits.append((t, self.hedef(a, d, t, "karin" if tur == "alt" else "yuz"), 70 if agir else 54, 13 if agir else 7, s))
        self.stops[t] = 2 if agir else 1
        self.tepki(d, t, tepki or ("karin" if tur == "alt" else "yuz"), s, it)
        return t

    def tokus(self, t, tur="ust", tur2="yan", w=8, it=26):
        """Iki silah ortada carpisir; ikisi de geri seker."""
        for a, d, u in ((self.K, self.W, tur), (self.W, self.K, tur2)):
            self.sav(a, d, t, u, w, carp=1)
        for f in (self.K, self.W):
            s, x = yon(f, t), f.v("x", t)
            f.k(t + 5, x=x - s * it, lean=-4, chest=0)
            f.k(t + 5, sa=100 if s > 0 else 80, sx=18, sy=-8)
            ayak(f, t + 1, t + 9, x - s * it, s)
            f.k(t + 12, x=x - s * it)
        m = (self.K.v("x", t) + self.W.v("x", t)) / 2
        self.hits.append((t, (m, -158, 0), 60, 6, 1))
        self.stops[t] = 1
        return t

    def seri(self, a, d, t, L, ara=14):
        """L: (tur, tepki, ek sozluk). Ardarda vuruslar; son vurusun zamani."""
        for q in L:
            tur, tep, kw = (tuple(q) + ("", {}))[:3] if len(q) < 3 else q
            kw = dict(kw)
            t += kw.pop("ara", ara)
            t += t % 2
            self.vur(a, d, t, tur, tep, w=min(kw.pop("w", 8), 10), **kw)
        return t

    # ------------------------------------------------------------------ cizim
    def ciz(self, dr, f, t):
        if any(g is f and a <= t < b for g, a, b in self.gizli):
            return
        R = f.pose(t)
        if dr.mono:
            for e, c in ((11, dr.mono[1]), (0, dr.mono[0])):
                dr.fgovde(R, c, e)
            return
        adam(dr, R, f.col, 0 if f is self.K else 1)
        if "sil" in R:
            silah(dr, f.silah, *R["sil"][:2])
            c = f.col
            for n in "rl" if f.v("iki", t) > .5 else "r":
                dr.seg(R["s" + n], R["e" + n], 14, c)
                dr.seg(R["e" + n], R["h" + n], 14, c)

    def kamera(self, end):
        """cek: [(t, {max, min, x, s, y, pay, kay})]; her cekim araligini tamamen kadraja alan SABIT kamera."""
        L = sorted(self.cek or [(0, {})], key=lambda q: q[0])
        out = []
        for i, (a, o) in enumerate(L):
            b = L[i + 1][0] if i + 1 < len(L) else end + 1
            X, Y = [], []
            F = {"K": [self.K], "W": [self.W]}.get(o.get("kim"), [self.K, self.W])
            for t in range(int(a), int(b), 3):
                for f in F:
                    R = f.pose(t)
                    for j in ("head", "hr", "hl", "fr", "fl", "hip"):
                        X.append(R[j][0])
                        Y.append(R[j][1])
            p = o.get("pay", 70)
            x0, x1, y0 = min(X) - p, max(X) + p, min(Y) - p
            s = o.get("s") or max(o.get("min", .55), min(o.get("max", 1.7), W / (x1 - x0), (W0 - 10) / -y0))
            x = o.get("x", (x0 + x1) / 2)
            zy = o.get("zy", W0)
            out.append((a, b, x, -(zy - H / 2) / s if "y" not in o else o["y"], s, o))
        return out

    def kareler(self, end, bas=0, zemin=G_):
        C = self.kamera(end)
        out, self.idx = [], {}
        HT = {}
        i = 0
        T = []
        for t in range(bas, int(end), 2):
            T.append((t, 0))
            for q in range(self.stops.get(t, 0) + self.bw.get(t, 0)):
                T.append((t, q + 1))
        for n, (t, q) in enumerate(T):
            HT.setdefault(t, n)
        for n, (t, q) in enumerate(T):
            a, b, x, y, s, o = next(c for c in C if c[0] <= t < c[1])
            if "kare" in o:                                    # ozel cekim (3B)
                out.append(o["kare"](t, n))
                continue
            if "yol" in o:
                x, y, s = o["yol"](t)
            m = self.bw.get(t, 0)
            if m and q < m:                                    # siyah-beyaz darbe kareleri, kamera sabit
                ink, inv = ((BEYAZ, BLACK), (BLACK, BEYAZ))[q % 2]
                dr = Cz(Cam((x, y), s), (ink, inv))
                p = next(h_[1] for h_ in self.hits if h_[0] == t)
                dr.rays(dr.cam.scr(p), 130, 1300, 30, ink, 3 + q, 22)
                for f in self.sira(t):
                    self.ciz(dr, f, t)
                out.append(make(dr.items, S_ if inv == BLACK else B_))
                continue
            k = [0, 0]
            for t_, p, z, amp, sg in self.hits:
                if t_ in HT and t_ >= a:
                    e = shake(n - HT[t_] - 1 - self.bw.get(t_, 0), amp, 7)
                    k = [k[0] + e[0], k[1] + e[1]]
            dr = Cz(Cam((x, y), s, kick=(k[0], min(0, k[1]) if o.get("zy", W0) == W0 else k[1])))
            if o.get("zy", W0) != W0:
                dr.seg((-6000, 9, 0), (6000, 9, 0), 4, BLACK)
            z_ = zemin
            for fn in self.arka_:
                z_ = fn(dr, t, n) or z_
            for f in self.sira(t):
                self.ciz(dr, f, t)
            for t_, p, z, amp, sg in self.hits:
                if z and t_ in HT:
                    dr.vurus(p, n - HT[t_] - self.bw.get(t_, 0), z, int(t_) + 1)
                    if amp > 10 and 0 <= n - HT[t_] - self.bw.get(t_, 0) < 3:
                        dr.fig_(T_HALKA, p, (.3, .75, 1.1)[n - HT[t_] - self.bw.get(t_, 0)])
            for e in self.efk:
                self.efekt(dr, e, t, n)
            out.append(make(dr.items, z_))
        return out

    def sira(self, t):
        return self.ek + [self.W, self.K]

    def efekt(self, dr, e, t, n):
        if callable(e):
            return e(dr, t, n)
        tur, t0, *q = e
        a = t - t0
        if tur == "toz" and 0 <= a < 9:
            x, s = q
            for g in (1, -1):
                dr.scuff(x + g * 40, int(t0) + t, 5, g, size=1.7 * (1 - a / 11))
        elif tur == "dash" and 0 <= a < 6:                     # kullanicinin kendi dash figuru
            x, y, c = q
            dr.fig_(T_DASH, (x, y, 0), 1, c, ekle=(-120, 20))
        elif tur == "yazi" and 0 <= a < q[3]:
            tip, p, z, _ = q[0], q[1], q[2], q[3]
            p = p(t) if callable(p) else p
            dr.fig_(tip, p, z, ekran=1)
        elif tur == "goz" and 0 <= a < q[1] and not any(g is q[0] and u <= t < v for g, u, v in self.gizli):                   # kullanicinin goz figuru
            f, k = q[0], dr.cam.f / 6000
            R = f.pose(t)
            u, v = sub(R["head"], R["chest"]), yon(f, t)
            dr.fig_(T_GOZ, add(R["head"], (-2 + v * 2, -16, 0)), .08 * k)
        elif tur == "bas" and 0 <= a < q[3]:                   # basin ustunde kullanicinin yazisi
            f, tip, z = q[:3]
            k = dr.cam.f / 6000
            h = dr.cam.scr(add(f.pose(t)["head"], (0, -46, 0)))
            g = z * k * (137 if tip == T_SER else 142)
            dr.fig_(tip, (min(W - g - 16, max(16, h[0] - g / 2)), h[1]), z * k)
        elif tur == "satir" and 0 <= a < q[3]:
            s, p, z, _ = q
            p = p(t) if callable(p) else p
            p = dr.cam.scr(p)
            text(dr, s, min(W - 20 - text_w(s, z), max(20, p[0] - text_w(s, z) / 2)), p[1], z, BLACK, w=z * .2, slant=0)
        elif tur == "ustunde" and 0 <= a < q[2]:               # basin ustunde ? / !
            f, tip, _ = q
            h = f.pose(t)["head"]
            k = dr.cam.f / 6000
            z = 6 if tip == T_SORU else 9
            dr.fig_(tip, add(h, (-4.4 * z if tip == T_SORU else -1.6 * z, -52, 0)), z * k)


class Cz(Cizim):
    def fgovde(self, R, col, e=0):
        for n in "lr":
            for a, b in ((R["hip"], R["k" + n]), (R["k" + n], R["f" + n]), (R["chest"], R["e" + n]), (R["e" + n], R["h" + n])):
                self.flat(self.cam.scr(a), self.cam.scr(b), 14 * self.cam.f / 6000 + e, col)
        for a, b in ((R["hip"], R["belly"]), (R["belly"], R["chest"]), (R["chest"], R["head"])):
            self.flat(self.cam.scr(a), self.cam.scr(b), 14 * self.cam.f / 6000 + e, col)
        p = self.cam.scr(R["head"])
        self.flat(p, (p[0] + .01, p[1]), 40 * self.cam.f / 6000 + e, col)

    def fig_(self, tip, p, z=1.0, col=None, ekran=0, ekle=(0, 0)):
        """Kullanicinin dosyasindaki figur."""
        self.id += 1
        c = self.cam.scr(p) if len(p) == 3 else p
        self.items.append(Instance(self.id, tip, list(FIG[tip]), c[0] + ekle[0], c[1] + ekle[1], z, (bytes(col) + b"\xff") if col else b"\0\0\0\0", 0, obj_byte=0 if tip in (T_SER, T_UNL, T_COM, T_SORU, T_INF, 11, 15) else None))

    def top(self, p, r, col=BLU):
        c = self.cam.scr(p)
        self.flat(c, (c[0] + .01, c[1]), 2 * r * self.cam.f / 6000, col)

    def fig3(self, R, col, rim=0.0, rc=BEYAZ):
        """Beyaz figurun uzak uzvu gride kaybolmasin."""
        import sade
        o = sade.shade
        sade.shade = (lambda c, k: tuple(int(q * (1 - .1 * k)) for q in c)) if sum(col) > 600 else o
        super().fig3(R, col, rim, rc)
        sade.shade = o


def adam(dr, R, col, no):
    """Eklemlerden yerlesik cop adam."""
    P = {k: dr.cam.scr(R[k]) for k in ("hip", "belly", "chest", "head", "er", "hr", "el", "hl", "kr", "fr", "kl", "fl")}
    g = lambda a, b: math.atan2(P[b][1] - P[a][1], P[b][0] - P[a][0])
    n = g("chest", "head")
    A = [g("hip", "belly"), g("belly", "chest"), n, n + math.pi, g("chest", "er"), g("chest", "el"), g("er", "hr"), g("el", "hl"), g("hip", "kr"), g("hip", "kl"), g("kr", "fr"), g("kl", "fl")]
    dr.items.append(Instance(no, 1, A, *P["hip"], dr.cam.f / 6000, bytes(col) + b"\xff", 0))


def silah(dr, tur, p, d):
    """Kullanicinin yazi isaretleri silah: 'u' = ! (sopa), 's' = ? (kanca)."""
    P = lambda s, o=0: add(add(p, d, s), (-d[1], d[0], 0), o)
    if tur == "u":
        dr.seg(P(-28), P(-27.9), 19, BLACK)
        dr.seg(P(-6), P(110), 11, BLACK, wb=25, parts=6)
    else:
        dr.seg(P(-28), P(-27.9), 18, BLACK)
        N = [(-6, 0), (34, 0), (54, 10), (66, 26), (82, 32), (98, 24), (106, 6), (102, -14), (88, -26)]
        for a, b in zip(N, N[1:]):
            dr.seg(P(*a), P(*b), 15, BLACK)


def derle(kaynak, sahneler, cikti, ilk=None):
    """Kullanicinin karelerini AYNEN tutar, sonuna sahneleri ekler."""
    import os
    from multiprocessing import Pool
    from pivot_format import Animation
    a = Animation.load_piv(kaynak)
    n0 = len(a.frames)
    if len(a.figures) == 14:
        e = Animation.load_piv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cikti", "Naoya_vs_MKR.piv")).figures[0]
        a.figures.append(e)
        a.backgrounds += [(b"\x02" + bytes((0, 0, 0, 255)), "siyah"), (b"\x02" + bytes((255, 255, 255, 255)), "beyaz")]
    assert a.figures[14].name == "Effect"
    for f in a.frames:
        for o in f.instances:
            if o.type_index > 1:
                FIG.setdefault(o.type_index, list(o.angles))
    with Pool() as p:
        L = p.map(_yap, [(m, FIG) for m in sahneler], chunksize=1)
    for m, (fr, h) in zip(sahneler, L):
        print(f"{m}: {len(a.frames) + 1}-{len(a.frames) + len(fr)} ({len(fr) / 11:.1f} sn)", "uzak temas:" if h else "", h)
        a.frames += fr
    a.save_piv(cikti)
    assert Animation.load_piv(cikti).to_bytes() == a.to_bytes()
    print(cikti, len(a.frames), "kare", f"yeni {(len(a.frames) - n0) / 11:.0f} sn")


def _yap(q):
    m, F = q
    FIG.update(F)
    import bw_sahne
    r = getattr(bw_sahne, m)()
    return r if isinstance(r, tuple) else (r, [])
