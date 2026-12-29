"""
BLACK VS WHITE 2 devami – motor. 1080x720, 11 fps (kullanicinin dosyasi); hikaye zamani 22/sn, iki birim = bir kare.

2B'de figurler Pivot'un YERLESIK cop adami (tek nesne, 12 parca): Pivot'ta elle duzenlenebilir. Zemin = ekranin alt kenari.
Hareketler s (bakis yonu) ile yazilir; her hareket, figurun o andaki halinden devam eder (kes).
"""
import math
import random

import kj_motor

_AG = __import__("os").environ.get("AG")                       # AG vs MKR filmi: 854x480 (cizim 1.5 kat), 18 fps
W, H = (1281, 720) if _AG else (1080, 720)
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
W0 = 716 if _AG else 712                                                       # zeminin ekrandaki y'si


FPS_ = 18 if _AG else int(__import__("os").environ.get("FILM_FPS", 15))                                                      # hikaye zamani: Sahne.hiz birim/sn (dovus 28, sakin sahne 22)


class Kisi(Er):
    """olc: figur olcegi (dev sahnesi). zem: ayagini bastigi yerin yuksekligi (blok, duvar ustu)."""

    def __init__(self, col, silah=None, **st):
        super().__init__(col, silah, **dict(dict(olc=1, zem=0), **st))
        self.nv, self.yer = 0, None                            # yer(x, t): engebeli zeminin yuksekligi

    def vec(self, n, t):
        p = super().vec(n, t)
        if self.yer and n in ("rf", "lf"):
            return (p[0], p[1] - self.yer(p[0], t) + self.yer(self.v("x", t), t), p[2])
        return p

    def pose(self, t, w=.03):
        R = super().pose(t, w)
        k, z = self.v("olc", t), self.v("zem", t) + (self.yer(self.v("x", t), t) if self.yer else 0)
        if k != 1 or z:
            x = self.v("x", t)
            for n, p in R.items():
                if n not in "FUS" and n != "sil":
                    R[n] = (x + (p[0] - x) * k, p[1] * k - z, p[2] * k)
        return R

    def touch(self, t0, t1, limb, fn, ease=1.6):
        super().touch(t0, t1, limb, lambda q: add(fn(q), (0, self.v("zem", q) + (self.yer(self.v("x", q), q) if self.yer else 0), 0)), ease)


# gard cesitleri: siyah alcak ve ofkeli, beyaz dik ve sakin; her figur kendi listesinde ilerler
GARD = {0: [dict(h=88, lean=14, chest=12, neck=-10, rh=(20, -34, 0), lh=(42, -20, 0)),
            dict(h=91, lean=6, chest=14, neck=-6, rh=(24, -4, 0), lh=(35, 2, 0)),
            dict(h=80, lean=19, chest=8, neck=-13, rh=(-8, -50, 0), lh=(47, -28, 0)),
            dict(h=93, lean=2, chest=8, neck=-2, rh=(16, -48, 0), lh=(36, -44, 0)),
            dict(h=86, lean=10, chest=16, neck=-14, rh=(-20, -40, 0), lh=(26, -8, 0)),
            dict(h=84, lean=22, chest=4, neck=-16, rh=(30, -46, 0), lh=(20, -64, 0)),
            dict(h=92, lean=-4, chest=10, neck=2, rh=(10, -20, 0), lh=(54, -34, 0)),
            dict(h=78, lean=12, chest=18, neck=-20, rh=(-34, -30, 0), lh=(38, -2, 0)),
            dict(h=90, lean=16, chest=2, neck=-6, rh=(38, -26, 0), lh=(-12, -62, 0))],
        1: [dict(h=93, lean=3, chest=5, neck=0, rh=(16, -30, 0), lh=(56, -4, 0)),
            dict(h=90, lean=-2, chest=4, neck=2, rh=(-28, -34, 0), lh=(52, -18, 0)),
            dict(h=84, lean=-6, chest=0, neck=8, rh=(6, -34, 0), lh=(58, -14, 0)),
            dict(h=95, lean=1, chest=4, neck=0, rh=(-16, -56, 0), lh=(48, 8, 0)),
            dict(h=89, lean=9, chest=8, neck=-4, rh=(30, -10, 0), lh=(38, -26, 0)),
            dict(h=94, lean=-4, chest=-2, neck=6, rh=(24, -44, 0), lh=(40, -40, 0)),
            dict(h=81, lean=4, chest=10, neck=-4, rh=(-24, -46, 0), lh=(60, -10, 0)),
            dict(h=92, lean=6, chest=0, neck=-2, rh=(46, -18, 0), lh=(12, -58, 0)),
            dict(h=87, lean=-10, chest=6, neck=8, rh=(12, -8, 0), lh=(44, 14, 0))]}


def GR(f, ilerle=1):
    n = getattr(f, "nv", 0)
    f.nv = n + ilerle
    return dict(GARD[0 if f.col == BLACK else 1][(n // 2) % 9])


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
    if t == 0 and n == 1:                                      # sahne dogrudan bu durusla baslar
        x = f.v("x", 0) if x is None else x
        f.k(0, **{**GR(f, 2), "x": x, "rf": (x - s * 27, 0, 0), "lf": (x + s * 27, 0, 0), **kw})
        return 1
    kes(f, t)
    x = f.v("x", t) if x is None else x
    f.k(t + n, **{**GR(f), "x": x, "pitch": 0, **kw})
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
    f.nr = getattr(f, "nr", 0) + 1                             # her kosu baska govde durusuyla
    run(f, t, t + n * adim, f.v("x", t), x1, s, adim, lean=((20, 10, -16), (30, 4, -22), (12, 18, -8), (24, 14, -26))[(f.nr + f.nv) % 4])
    if (f.nr + f.nv) % 3 == 1:
        for i in range(n):
            f.k(t + (i + 1) * adim, rh=(-46 if i % 2 == 0 else 50, -20 if i % 2 == 0 else -14, 0), lh=(50 if i % 2 == 0 else -46, -14 if i % 2 == 0 else -20, 0))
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
    f.k(b + 9, **GR(f))
    return b + 9


#            mesafe, uzuv, hedef, itis
VUR = dict(kros=(138, "rh", "yuz"), jab=(138, "lh", "yuz"), kroki=(118, "rh", "yuz"), karin=(122, "lh", "karin"), karin2=(122, "rh", "karin"), aparkat=(82, "rh", "cene"),
           itme=(122, "rf", "karin"), yuksek=(128, "rf", "yuz"), donen=(128, "rf", "yuz"), diz=(74, "rk", "karin"), supur=(122, "rf", "ayak"), cekic=(112, "rh", "tepe"))
VUR.update(dirsek=(0, "re", "yuz"), kafa=(0, "bas", "yuz"), tersel=(0, "rh", "yuz"), cift=(0, "cift", "karin"), balta=(0, "rf", "tepe"), alcak=(0, "rf", "but"), omuz=(0, "omuz", "karin"))
# hedef noktasi ile vuranin kalcasi arasi
UZAK = dict(kros=94, jab=94, kroki=76, karin=104, karin2=104, aparkat=56, itme=104, yuksek=84, donen=84, diz=54, supur=90, cekic=84, dirsek=58, kafa=50, tersel=88, cift=96, balta=78, alcak=88, omuz=44)
TEP = dict(dirsek=30, kafa=26, tersel=34, cift=70, balta=0, alcak=8, omuz=60, kros=26, jab=16, kroki=30, karin=24, karin2=24, aparkat=10, itme=60, yuksek=34, donen=44, diz=16, supur=0, cekic=6)


class Sahne:
    def __init__(self, kx=-400, wx=400, ks=1, ws=-1, seed=1):
        mk = lambda c, x, s, sil: Kisi(c, sil, x=x, yaw=0 if s > 0 else 180, h=97, lean=2, chest=4, neck=2, tw=0, pitch=0, air=0, var=0,
                                     rf=(x - s * 24, 0, 0), lf=(x + s * 24, 0, 0), rh=(-10, -72, 0), lh=(12, -71, 0), ra=(-20, -90, 0), la=(20, -90, 0))
        self.sd, self.hiz = seed, 28
        self.K, self.W = mk(BLACK, kx, ks, "s"), mk(BEYAZ, wx, ws, "u")
        self.hits, self.stops, self.cek, self.efk, self.arka_, self.bw, self.r = [], {}, [], [], [], {}, random.Random(seed)
        self.hata, self.gizli, self.ek = [], [], []
        self.K.nv, self.W.nv = seed * 4, seed * 6 + 2
        self.nvur, self.ntep, self.nuc, self.nk, self.koyu = seed, seed, seed, seed, None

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
        if nere == "but":
            return add(R["kl"], (-s * 6, 0, 0))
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
        don(d, t, -s) if not bos and yon(d, t) == s else 0     # arkadan yiyince vurana doner
        x = self.hedef(a, d, t, nere)[0] - s * UZAK[tur]
        if abs(x - x0) < 9:
            x = x0
        k = a.k
        b = t - max(2, w * .38)
        ge = x0 + (x - x0) * .45
        uz0 = uz
        if uz in ("re", "bas", "cift", "omuz"):
            uz = "rh"
        self.nvur += 1
        if uz in ("rh", "lh"):
            ob = "lh" if uz == "rh" else "rh"
            hz = {"kros": (-16, -32, 0), "jab": (14, -26, 0), "kroki": (-34, -14, 0), "karin": (-20, -50, 0), "karin2": (-20, -50, 0), "aparkat": (-14, -72, 0), "cekic": (-22, 34, 0), "dirsek": (-24, -20, 0), "kafa": (30, -30, 0), "tersel": (14, -30, 0), "cift": (-14, -34, 0), "omuz": (4, -44, 0)}[tur]
            hz = (hz, (hz[0] - 12, hz[1] + 12, 0), (hz[0] + 6, hz[1] - 14, 0))[self.nvur % 3]
            alc = {"karin": 77, "karin2": 77, "aparkat": 80}.get(tur, 89)
            k(b, x=ge, h={"aparkat": 58, "karin": 80, "karin2": 80}.get(tur, 91), lean={"aparkat": 24, "cekic": -8}.get(tur, 0), chest={"aparkat": 12, "cekic": -8}.get(tur, 2), neck=2, **{uz: hz, ob: (30, -26, 0)})
            k(t, x=x, h=alc, lean={"karin": 21, "karin2": 21, "aparkat": 8, "cekic": 22}.get(tur, 14), chest={"aparkat": 3}.get(tur, 9), neck=-10, **{ob: (10, -42, 0)})
            k(t, "hit", **{uz: {"aparkat": (34, 10, 0), "karin": (68, -26, 0), "karin2": (68, -26, 0), "cekic": (64, 14, 0)}.get(tur, (77, 5, 0))})
            if tur == "dirsek":
                k(t, "hit", rh=(30, 4, 0))
                k(t, lean=20, chest=14, neck=-14, lh=(-10, -50, 0))
            elif tur == "kafa":
                k(b, lean=-14, chest=-14, neck=-16, rh=(44, -20, 0), lh=(48, -12, 0))
                k(t, "hit", neck=24)
                k(t, lean=24, chest=22, rh=(34, -30, 0), lh=(38, -24, 0))
            elif tur == "omuz":
                k(b, lean=26, chest=10, h=80)
                k(t, lean=40, chest=14, neck=-26, h=82, rh=(10, -44, 0), lh=(18, -40, 0))
            elif tur == "cift":
                k(b, lh=(-6, -28, 0), h=78, lean=6)
                k(t, "hit", lh=(75, -4, 0), rh=(74, -18, 0))
                k(t, h=80, lean=20)
            elif tur == "tersel":
                y = a.v("yaw", t)
                m = t - max(3, int(w * .6))
                for q, v in ((m, y), (m + .4, 180 - y), (t - 1.8, 180 - y), (t - 1.4, y)):
                    k(q, "l", yaw=v)
            if tur == "aparkat":
                k(t + 3, h=97, lean=2, chest=-5, neck=-14, rh=(24, 72, 0), lh=(-12, -58, 0))
            else:
                k(t + 2, **{uz: {"kroki": (60, -26, 0), "cekic": (62, -48, 0)}.get(tur, (74, 2, 0))}, x=x + s * 2)
            ayak(a, t - w, t, x, s, 30)
        elif uz == "rf":
            P = {"balta": ((0, -70), (36, -186), (80, -152), -16, 98), "alcak": ((-26, -26), (10, -44), (92, -44), -10, 88), "itme": ((4, -40), (42, -78), (98, -110), -20, 95), "supur": ((-30, -8), (30, -14), (96, -8), -10, 50)}.get(tur, ((6, -42), (42, -92), (84, -148), -30, 98))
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
            k(t + 11, rf=(x - s * 25, 0, 0), **GR(a))
        else:                                                  # diz
            ayak(a, t - w, t - 1, x, s, 22)
            a.ch["rf_x"] = [q for q in a.ch["rf_x"] if q[0] <= t - w]
            a.ch["rf_y"] = [q for q in a.ch["rf_y"] if q[0] <= t - w]
            k(b, x=ge, h=92, lean=6, chest=8, rh=(58, -10, 0), lh=(62, 0, 0))
            k(t, x=x, h=98, lean=-10, chest=6, neck=4, rh=(44, -34, 0), lh=(48, -30, 0), rf=(x + s * 22, -84, 0))
            k(t + 7, rf=(x - s * 25, 0, 0), h=91, lean=8, chest=9, neck=-3)
        if uz != "rf":
            k(t + 9, x=x, **GR(a))
        if bos:                                                # bosa giden vurus
            self.kac(d, t, tepki or "egil", s)
            return t
        uz = uz0
        if uz in ("rh", "lh", "rf", "cift"):
            self.kes_temas(a, d, t, "rh" if uz == "cift" else uz, nere, tepki, s)
        p = TEP[tur] * (1.7 if agir else 1) if it is None else it
        tepki = tepki or {"karin": "karin", "tepe": "tepe", "ayak": "dus", "but": "but"}.get(nere, "yuz")
        P = a.pose(t)[{"rh": "hr", "lh": "hl", "rf": "fr", "rk": "kr", "re": "er", "bas": "head", "cift": "hr", "omuz": "sr"}[uz]]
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
        self.ntep += 1
        g = GR(d)
        if tur == "yuz":
            c = self.ntep % 4
            if c == 0:                                         # bas geri savrulur
                k(t + 2, x=x + s * p * .5, h=90, lean=-7, chest=-3, neck=-36, rh=(14, -44, 0), lh=(30, -34, 0))
                k(t + 7, x=x + s * p, lean=2, chest=5, neck=-9)
            elif c == 1:                                       # govde yay gibi, kollar acilir
                k(t + 2, x=x + s * p * .5, h=86, lean=-20, chest=-16, neck=-20, rh=(-44, -20, 0), lh=(34, 24, 0))
                k(t + 8, x=x + s * p, h=84, lean=6, chest=12, neck=10, rh=(-20, -50, 0), lh=(30, -30, 0))
            elif c == 2:                                       # one kapanir, eli yuzunde
                k(t + 2, x=x + s * p * .4, h=88, lean=-4, chest=2, neck=-30, rh=(30, -20, 0), lh=(12, -60, 0))
                k(t + 7, x=x + s * p, h=80, lean=26, chest=20, neck=14, rh=(26, 6, 0), lh=(8, -66, 0))
                k(t + 11, h=82, rh=(26, 4, 0))
            else:                                              # vurusla doner, sirtini gosterip geri gelir
                k(t + 2, x=x + s * p * .5, h=87, lean=-12, chest=-8, neck=-26, rh=(40, 0, 0), lh=(-30, -40, 0))
                y = d.v("yaw", t)
                for q, v in ((t + 3, y), (t + 3.4, 180 - y), (t + 7.6, 180 - y), (t + 8, y)):
                    k(q, "l", yaw=v)
                k(t + 6, x=x + s * p, h=82, lean=14, chest=12, neck=4, rh=(46, -10, 0), lh=(-40, -30, 0))
            k(t + 14, **g)
            ayak(d, t + 1, t + 8, x + s * p, -s)
        elif tur == "karin":
            c = self.ntep % 3
            if c == 0:
                k(t + 2, x=x + s * p * .6, h=85, lean=30, chest=26, neck=20, rh=(26, -52, 0), lh=(32, -46, 0))
                k(t + 8, x=x + s * p, h=84, lean=24, chest=20, neck=12)
            elif c == 1:                                       # ayaklari kesilir, karnini tutar
                k(t + 2, x=x + s * p * .7, h=74, lean=44, chest=32, neck=26, rh=(16, -60, 0), lh=(20, -56, 0))
                k(t + 9, x=x + s * p, h=66, lean=38, chest=30, neck=24, rh=(12, -58, 0), lh=(16, -54, 0))
            else:                                              # geri kayar, kollari onde kalir
                k(t + 2, x=x + s * p * .7, h=90, lean=36, chest=18, neck=30, rh=(66, -26, 0), lh=(70, -36, 0))
                k(t + 8, x=x + s * p, h=80, lean=20, chest=24, neck=-10, rh=(-10, -60, 0), lh=(30, -52, 0))
            k(t + 16, **g)
            ayak(d, t + 1, t + 8, x + s * p, -s)
        elif tur == "but":
            k(t + 2, h=70, lean=20, chest=14, neck=6, rh=(-14, -56, 0), lh=(44, -30, 0), x=x + s * p)
            k(t + 8, h=74, lean=24, chest=10, neck=-16)
            k(t + 16, **g)
        elif tur == "tepe":
            k(t + 2, h=74, lean=34, chest=24, neck=30, rh=(12, -60, 0), lh=(24, -56, 0))
            k(t + 8, h=80, lean=26, chest=20, neck=16)
            k(t + 16, **g)
        elif tur == "blok":
            c = self.ntep % 3
            k(t - 3, **[dict(rh=(25, 6, 0), lh=(31, 0, 0), lean=6, chest=8), dict(rh=(34, -10, 0), lh=(24, 22, 0), lean=12, chest=14, neck=-16), dict(rh=(16, -30, 0), lh=(36, 14, 0), lean=-4, chest=2, neck=6)][c])
            k(t + 2, x=x + s * p * .5, **[dict(h=86, lean=-2, chest=6, neck=4, rh=(20, 4, 0), lh=(26, -2, 0)), dict(h=80, lean=10, chest=18, neck=-8, rh=(26, -12, 0), lh=(16, 18, 0)), dict(h=88, lean=-14, chest=-2, neck=12, rh=(10, -34, 0), lh=(28, 10, 0))][c])
            k(t + 8, x=x + s * p * .6, **g)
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
        k(t + 10, **GR(d))

    # ------------------------------------------------------------------ ucus, dusus, kalkis
    def firlat(self, d, t, s, mes, tepe, n, kay=50, tak=0):
        """Sirtustu ucar. tak: fazladan geri takla."""
        don(d, t, -s)
        kes(d, t)
        k, x, h = d.k, d.v("x", t), d.v("h", t)
        k(t + .5, air=1)
        self.nuc += 1
        c = self.nuc % 4
        k(t + 2, **[dict(lean=20, chest=24, neck=26, pitch=-20, rh=(58, 10, 0), lh=(62, -4, 0), ra=(44, -74, 0), la=(56, -62, 0)),
                    dict(lean=-14, chest=-18, neck=-28, pitch=-14, rh=(-40, 40, 0), lh=(30, 60, 0), ra=(-10, -94, 0), la=(30, -88, 0)),
                    dict(lean=26, chest=30, neck=30, pitch=-24, rh=(40, -30, 0), lh=(46, -34, 0), ra=(40, -40, 0), la=(48, -36, 0)),
                    dict(lean=0, chest=-8, neck=-14, pitch=-18, rh=(-50, 6, 0), lh=(66, 20, 0), ra=(-40, -80, 0), la=(60, -64, 0))][c])
        L = t + n
        yay(d, t, L, x + s * mes, 13, max(tepe, h + 2))
        k(t + n * .6, pitch=-62 - 300 * tak * .6, **[dict(lean=6, chest=4, neck=4, rh=(40, 50, 0), lh=(50, 30, 0), ra=(24, -84, 0), la=(40, -76, 0)),
                    dict(lean=-6, chest=-10, neck=-10, rh=(-30, 60, 0), lh=(24, 70, 0), ra=(4, -96, 0), la=(26, -90, 0)),
                    dict(lean=24, chest=26, neck=20, rh=(38, -20, 0), lh=(44, -16, 0), ra=(46, -50, 0), la=(54, -44, 0)),
                    dict(lean=4, chest=0, neck=0, rh=(-20, 66, 0), lh=(70, 10, 0), ra=(0, -96, 0), la=(66, -58, 0))][c])
        self.yere(d, L, x + s * mes, s, kay, 360 * tak)
        return L

    def yere(self, d, L, x, s, kay=50, taban=0):
        k = d.k
        k(L, x=x, h=13, pitch=-86 - taban, **[dict(lean=5, chest=6, neck=14, rh=(30, 50, 0), lh=(40, 36, 0), ra=(30, -84, 0), la=(46, -74, 0)),
                    dict(lean=-4, chest=-4, neck=2, rh=(-20, 66, 0), lh=(16, 74, 0), ra=(10, -96, 0), la=(34, -86, 0)),
                    dict(lean=16, chest=18, neck=20, rh=(44, -10, 0), lh=(48, -20, 0), ra=(48, -56, 0), la=(56, -48, 0)),
                    dict(lean=2, chest=0, neck=8, rh=(-10, 70, 0), lh=(66, 0, 0), ra=(16, -94, 0), la=(60, -60, 0))][self.nuc % 4])
        k(L + 3, h=24, pitch=-93 - taban)
        k(L + 7, h=9, pitch=-90 - taban, **[dict(lean=2, chest=3, neck=8, rh=(6, 73, 0), lh=(-10, -72, 0), ra=(4, -99, 0), la=(20, -90, 0)),
                    dict(lean=1, chest=2, neck=4, rh=(-6, 76, 0), lh=(4, 74, 0), ra=(2, -99, 0), la=(-2, -76, 0)),
                    dict(lean=3, chest=4, neck=10, rh=(24, -58, 0), lh=(-6, -74, 0), ra=(-2, -66, 0), la=(4, -98, 0)),
                    dict(lean=2, chest=2, neck=6, rh=(-8, 60, 0), lh=(30, -52, 0), ra=(0, -99, 0), la=(4, -98, 0))][self.nuc % 4])
        k(L + 12, x=x + s * kay)
        if taban:
            k(L + 12, pitch=-90 - taban)
            k(L + 12.01, "l", pitch=-90)
        self.efk.append(("toz", L, x, s))
        self.hits.append((L, (x, 0, 0), 0, 6, s))
        return L + 12

    def kalk(self, f, t, tur=None):
        """Sirtustu yatandan ayaga."""
        kes(f, t)
        s, k, x = yon(f, t), f.k, f.v("x", t)
        if tur is None:
            self.nk += 1
            tur = ("otur", "yan", "diz", "takla", "kip")[self.nk % 5]
        if tur in ("yan", "diz"):                               # yuvarlanip yuzustu doner, sinav / diz ustunden kalkar
            k(t + 4, lean=14, chest=10, neck=20, rh=(24, -40, 0), lh=(30, -44, 0), ra=(24, -80, 0), la=(30, -74, 0), h=13)
            y = f.v("yaw", t)
            k(t + 6.5, "l", yaw=y, pitch=-90)
            k(t + 7, "l", yaw=180 - y, pitch=90)
            s = -s
            k(t + 7, h=12, lean=0, chest=-4, neck=-20, rh=(50, 10, 0), lh=(54, 2, 0), ra=(0, -98, 0), la=(-6, -96, 0))
            k(t + 14, h=30, pitch=70, chest=-8, neck=-24, rh=(66, -8, 0), lh=(68, -2, 0), ra=(4, -96, 0), la=(-4, -96, 0))
            f.above(t + 1, t + 14)
            x1 = x
            k(t + 20, air=1, rf=(x1 - s * 30, 0, 0), lf=(x1 + s * 30, 0, 0))
            k(t + 22, pitch=24 if tur == "yan" else 0, h=44 if tur == "yan" else 52, lean=20 if tur == "yan" else 6, chest=14, neck=-14, ra=(-34, -40, 0), la=(20, -42, 0), rh=(34, -62, 0) if tur == "yan" else (12, -66, 0), lh=(20, -66, 0) if tur == "yan" else (34, -44, 0))
            k(t + 24, air=0)
            if tur == "diz":
                k(t + 32, h=52, neck=14, lean=10)
                k(t + 36, neck=-10)
            e = t + (32 if tur == "yan" else 44)
            don(f, e - 4, -s)
            k(e, pitch=0, x=x1, **GR(f))
            return e
        if tur == "otur":
            k(t + 5, neck=40, chest=16, rh=(-20, -40, 0), lh=(-6, -60, 0))
            k(t + 14, h=13, pitch=-22, lean=14, chest=18, neck=10, rh=(-24, -50, 0), lh=(30, -36, 0), ra=(58, -34, 0), la=(70, -22, 0))
            k(t + 14, air=1, rf=(x + s * 52, 0, 0), lf=(x + s * 66, 0, 0))
            k(t + 18, air=0)
            k(t + 20, pitch=-14, lean=22, chest=22, neck=0)
            k(t + 28, x=x + s * 34, h=40, pitch=0, lean=44, chest=24, neck=-20, rh=(10, -66, 0), lh=(30, -40, 0))
            f.step("rf", t + 20, t + 27, x + s * 8, lift=8)
            e = t + 42
            k(e, x=x + s * 36, **GR(f))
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
            k(t + 20, x=x1 - s * 6, **GR(f))
            return t + 20
        # kip-up
        k(t + 5, pitch=-128, h=26, lean=20, chest=20, neck=30, ra=(60, -20, 0), la=(66, -10, 0), rh=(4, 40, 0), lh=(10, 46, 0))
        k(t + 9, pitch=-50, h=62, x=x + s * 26, ra=(10, -92, 0), la=(24, -88, 0), lean=-10, chest=-12, neck=0)
        x1 = x + s * 44
        k(t + 13, pitch=0, h=64, x=x1, lean=14, chest=10, neck=-8, air=1, ra=(-25, -64, 0), la=(26, -64, 0), rf=(x1 - s * 25, 0, 0), lf=(x1 + s * 26, 0, 0), rh=(20, -44, 0), lh=(36, -30, 0))
        f.above(t + 1, t + 8)
        k(t + 13.01, air=0)
        k(t + 19, **GR(f))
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
            t += max(9, round(kw.pop("ara", ara) * .8))
            t += t % 2
            self.vur(a, d, t, tur, tep, w=min(kw.pop("w", 8), 8 if ara < 20 else 12), **kw)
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
        adam(dr, R, f.col, 0 if f is self.K else 1 if f is self.W else 10 + self.ek.index(f) if f in self.ek else 9, f.v("olc", t), getattr(f, "tip", 1))
        if "sil" in R:
            silah(dr, f.silah, *R["sil"][:2]) if f.silah in ("u", "s") else dr.silah(f.silah, *R["sil"])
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
            F = o["kim"] if isinstance(o.get("kim"), list) else {"K": [self.K], "W": [self.W]}.get(o.get("kim"), [self.K, self.W])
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
        key = sorted({bas, int(end)} | {q for q in [*self.stops, *self.bw, *(h_[0] for h_ in self.hits)] if bas < q < end})
        for a, b in zip(key, key[1:]):                         # vurus anlari tam ornege dussun
            m = max(1, round((b - a) * FPS_ / self.hiz))
            for i in range(m):
                t = a + (b - a) * i / m if i else a
                T.append((t, 0))
                if not i:
                    for q in range(self.stops.get(t, 0) + self.bw.get(t, 0)):
                        T.append((t, q + 1))
        for n, (t, q) in enumerate(T):
            HT.setdefault(t, n)
        for n, (t, q) in enumerate(T):
            a, b, x, y, s, o = next(c for c in C if c[0] <= t < c[1])
            rl = ()
            if "kare" in o:                                    # ozel cekim (3B)
                out.append(o["kare"](t, n))
                continue
            if "yol" in o:
                x, y, s, *rl = o["yol"](t)
            m = self.bw.get(t, 0)
            if m and q < m:                                    # siyah-beyaz darbe kareleri, kamera sabit
                ink, inv = ((BEYAZ, BLACK), (BLACK, BEYAZ))[q % 2]
                dr = Cz(Cam((x, y), s, roll=rl[0] if rl else 0), (ink, inv))
                p = next(h_[1] for h_ in self.hits if h_[0] == t)
                self.darbe(dr, dr.cam.scr(p), ink, q, t)
                for f in self.sira(t):
                    self.ciz(dr, f, t)
                out.append(make(dr.items, S_ if inv == BLACK else B_))
                continue
            k = [0, 0]
            for t_, p, z, amp, sg in self.hits:
                if t_ in HT and t_ >= a:
                    e = shake(n - HT[t_] - 1 - self.bw.get(t_, 0), amp, 7)
                    k = [k[0] + e[0], k[1] + e[1]]
            dr = Cz(Cam((x, y), s, roll=rl[0] if rl else 0, kick=(k[0], min(0, k[1]) if o.get("zy", W0) == W0 else k[1])))
            zk = self.koyu(t) if self.koyu else None
            if zk:
                zemin_, dr.mk = zk, BEYAZ if zk == S_ or _AG and zk > 4 else BLACK
            else:
                zemin_ = zemin
            if o.get("zy", W0) != W0 and not o.get("cizgisiz"):
                dr.seg((-6000, 9, 0), (6000, 9, 0), 4, dr.mk)
            z_ = zemin_
            for fn in self.arka_:
                q_ = fn(dr, t, n)
                z_ = q_ if isinstance(q_, int) and q_ else z_
            for f in self.sira(t):
                self.ciz(dr, f, t)
            for t_, p, z, amp, sg in self.hits:
                if z and t_ in HT:
                    dr.vurus(p, n - HT[t_] - self.bw.get(t_, 0), z, int(t_) + 1)
                    a_ = n - HT[t_] - self.bw.get(t_, 0)
                    if amp > 10 and 0 <= a_ < 3:
                        c_ = int(t_ / 2 + self.sd) % 3
                        if c_ == 0:
                            dr.fig_(T_HALKA, p, (.3, .75, 1.1)[a_], dr.mk if dr.mk != BLACK else None)
                        elif c_ == 1:                          # vurus yonunde uzun capraz cizgiler
                            v = dr.cam.scr(p)
                            for j in (-2, -1, 0, 1, 2):
                                L_ = (150, 260, 330)[a_] * (1 - .12 * abs(j))
                                dr.needle((v[0] + sg * L_ * .3, v[1] + j * 26), (v[0] + sg * (L_ + 120), v[1] + j * 62), (18, 12, 6)[a_], dr.mk, 7, 1.5, .35)
                        else:                                  # iki kalin capraz
                            v, L_ = dr.cam.scr(p), (150, 230, 270)[a_]
                            for g_ in (1, -1):
                                dr.needle((v[0] - L_, v[1] - g_ * L_ * .7), (v[0] + L_, v[1] + g_ * L_ * .7), (26, 16, 7)[a_], dr.mk, 9, 1.5, .5)
            for e in self.efk:
                self.efekt(dr, e, t, n)
            out.append(make(dr.items, z_))
        return out

    def darbe(self, dr, c, ink, q, t):
        tur = (int(t / 2) + self.sd) % 4
        r = random.Random(q + int(t))
        if tur == 0:
            dr.rays(c, 130, 1300, 30, ink, 3 + q, 22)
        elif tur == 1:                                         # yatay hiz seritleri
            for _ in range(26):
                y, x = r.uniform(0, H), r.uniform(-300, W)
                dr.needle((x, y), (x + r.uniform(300, 900), y), r.uniform(4, 26), ink, 6, 1, .5)
        elif tur == 2:                                         # tek yandan yelpaze
            for i in range(22):
                a = math.radians(-70 + 140 * i / 21 + r.uniform(-3, 3)) + (math.pi if q % 4 > 1 else 0)
                dr.needle((c[0] + 110 * math.cos(a), c[1] + 110 * math.sin(a)), (c[0] + 1300 * math.cos(a), c[1] + 1300 * math.sin(a)), r.uniform(14, 44), ink, 8, 1, .75)
        else:                                                  # kirik cizgiler
            for i in range(9):
                a, p = math.tau * i / 9 + r.uniform(-.2, .2), c
                for j in range(6):
                    L = 60 + 45 * j
                    e = (p[0] + L * math.cos(a), p[1] + L * math.sin(a))
                    dr.flat(p, e, 16 - 2 * j, ink)
                    p, a = e, a + r.uniform(-.6, .6)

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
            dr.fig_(tip, add(h, (-4.4 * z if tip == T_SORU else -1.6 * z, -52, 0)), z * k, dr.mk if dr.mk != BLACK else None)


class Cz(Cizim):
    mk = BLACK

    def vurus(self, p, age, size, seed, d=None):
        if not 0 <= age < 3:
            return
        r, c, s, age = random.Random(seed), self.cam.scr(p), size * self.cam.f / 6000, int(age)
        for i in range(7):
            a = math.tau * (i + r.uniform(-.35, .35)) / 7
            f0, f1 = ((.35, 1.0), (.8, 1.35), (1.25, 1.5))[age]
            L = s * r.uniform(.7, 1.3)
            self.needle((c[0] + L * f0 * math.cos(a), c[1] + L * f0 * math.sin(a)), (c[0] + L * f1 * math.cos(a), c[1] + L * f1 * math.sin(a)), (5.5, 4.5, 3)[age], self.mk, 5, 1.2, .4)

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


def adam(dr, R, col, no, olc=1.0, tip=1):
    """Eklemlerden yerlesik cop adam."""
    P = {k: dr.cam.scr(R[k]) for k in ("hip", "belly", "chest", "head", "er", "hr", "el", "hl", "kr", "fr", "kl", "fl")}
    g = lambda a, b: math.atan2(P[b][1] - P[a][1], P[b][0] - P[a][0])
    n = g("chest", "head")
    A = [g("hip", "belly"), g("belly", "chest"), n, n + math.pi, g("chest", "er"), g("chest", "el"), g("er", "hr"), g("el", "hl"), g("hip", "kr"), g("hip", "kl"), g("kr", "fr"), g("kl", "fl")]
    if tip > 1:                                                # KJ / JK: kullanicinin kendi figuru (ilk 12 parca ayni, + beyaz yuz)
        A += [n, n]
    dr.items.append(Instance(no, tip, A, *P["hip"], dr.cam.f / 6000 * olc, bytes(col) + b"\xff" if tip == 1 else b"\0\0\0\0", 0))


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
    a.frames, a.fps = onbes(a.frames, a.fps), FPS_
    print("kullanicinin bolumu:", n0, "->", len(a.frames), "kare")
    with Pool() as p:
        L = p.map(_yap, [(m, FIG) for m in sahneler], chunksize=1)
    for m, (fr, h) in zip(sahneler, L):
        print(f"{m}: {len(a.frames) + 1}-{len(a.frames) + len(fr)} ({len(fr) / FPS_:.1f} sn)", "uzak temas:" if h else "", h or "")
        a.frames += fr
    a.save_piv(cikti)
    assert Animation.load_piv(cikti).to_bytes() == a.to_bytes()
    print(cikti, len(a.frames), "kare", f"{len(a.frames) / FPS_:.0f} sn")


def onbes(F, fps):
    """Kullanicinin karelerinin cizimi degismez; sure ayni kalsin diye durgun kareler uzatilir (yoksa film 1.36 kat hizlanir)."""
    ek = round(len(F) * FPS_ / fps) - len(F)
    dur = [i for i in range(len(F) - 1) if F[i].to_bytes() == F[i + 1].to_bytes()]
    say = {}
    for q in range(ek):
        i = dur[int(q * len(dur) / ek)]
        say[i] = say.get(i, 0) + 1
    return [f for i, f in enumerate(F) for _ in range(1 + say.get(i, 0))]


def _yap(q):
    m, F = q
    FIG.update(F)
    import bw_sahne
    import bw_sahne2
    r = getattr(bw_sahne2, m, None) or getattr(bw_sahne, m)
    r = r()
    return r if isinstance(r, tuple) else (r, [])
