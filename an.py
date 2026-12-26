"""
ANLAR – alti karakterli komik anlar, kullanicinin VFX paketiyle (ders/vfx_pack.piv). 1080x720, 15 fps. Motor: bw.py

Karakterler: S siyah, B beyaz, M MKR (koyu kirmizi, kirmizi goz, tirpan), I I.G (zeytin, mizrak), KJ, JK (paketin kendi figurleri).
"""
import math
import os
import random

import bw
import kj_motor
from bw_sahne2 import *  # noqa: F401,F403
from bw_sahne2 import top_, curve_, koy as bw_koy, hop, carp, ust  # noqa: F401
from bw import BEYAZ, BLU, B_, G_, S_, GR, Kisi, Sahne  # noqa: F401
from pivot_format import Animation, Instance

ROOT = os.path.dirname(os.path.abspath(__file__))
PAKET = Animation.load_piv(os.path.join(ROOT, "ders", "vfx_pack.piv")).figures
kj_motor.EFFECT = 2                                            # paketin ilk figuru: Effect
bw.T_DASH, bw.T_HALKA, bw.T_GOZ = 7, 8, 111
GOK, KUM, GECE, PEMBE, YESIL = 4, 5, 6, 7, 8                   # ek zeminler
ZEMIN = [(0xC0, 0xC0, 0xC0), (0, 0, 0), (255, 255, 255), (0xA9, 0xC7, 0xDD), (0xDD, 0xCB, 0xA6), (0x2B, 0x2F, 0x4A), (0xE0, 0xB8, 0xC4), (0xB2, 0xCB, 0xAE)]
KIRM, MOR, ZEY, KOYU, TOZ = (203, 49, 25), (68, 0, 225), (0x64, 0x64, 0), (0x5A, 0, 0), (0x86, 0x86, 0x8A)
KIM = {"S": (BLACK, None, 1), "B": (BEYAZ, None, 1), "M": (KOYU, "t", 1), "I": (ZEY, "g", 1), "KJ": (KIRM, None, 75), "JK": (MOR, None, 260)}
AD = {"S": "BLACK", "B": "WHITE", "M": "MKR", "I": "I.G", "KJ": "KJ", "JK": "JK"}

# asama asama diziler (paketteki sira)
PATLA = [52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66]
SUI = [110, 112, 114, 116, 118, 120, 122, 124]
SKK = [80, 82, 84, 86, 88, 99, 95, 93, 91]
FHS = [185, 186, 188, 190, 191, 194, 196, 197, 199, 201]
ALEV = [209, 210, 211, 212, 213, 214, 215, 216]
AURA, AURAK = [169, 171, 173, 175], [168, 170, 172, 174]
ELEK = [203, 205, 206, 207, 208]
SARJ = [10, 11, 12, 13, 14, 16, 15, 17, 18, 19, 20, 21, 22, 34, 35, 33]
kj_motor.FONT.update({"6": ("41 30 10 01 05 16 36 45 44 33 03",), "7": ("00 40 16",), "8": ("10 01 02 13 33 44 45 36 16 05 04 13", "33 42 41 30 10"), "9": ("43 13 02 01 10 30 41 45 36 16 05",), "?": ("01 10 30 41 42 24 25", "26 26"), ":": ("22 22", "25 25"), ",": ("25 16",)})


class Cz2(bw.Cz):
    def fig_(self, tip, p, z=1.0, col=None, ekran=0, ekle=(0, 0), rot=0.0, ayna=0, tr=0):
        """Paketten figur. rot derece, ayna: saga-sola cevir."""
        self.id += 1
        f = PAKET[tip - 2]
        c = self.cam.scr(p) if len(p) == 3 else p
        A = [s.angle for s in f.segments]
        if ayna:
            A = [math.pi - a for a in A]
        if rot:
            A = [a + math.radians(rot) for a in A]
        kw = {}
        if ayna and f.extra_values:
            v = [0.0] * len(A)
            for j, b in f.extra_values:
                v[j] = -b
            kw = dict(values2=v, values2_tag=sum(1 for q in v if q))
        A = [math.remainder(a, math.tau) for a in A]
        self.items.append(Instance(self.id, tip, A, c[0] + ekle[0], c[1] + ekle[1], max(z, .004), (bytes(col) + b"\xff") if col else b"\0\0\0\0", int(tr), obj_byte=0 if (f.images or f.texts) else None, **kw))

    def pk(self, no, p, z=1.0, col=None, **kw):
        """Paket numarasiyla, dunya olceginde."""
        self.fig_(no + 2, p, z * self.cam.f / 6000, col, **kw)


bw.Cz = Cz2
bw.FIG.update({i + 2: [s.angle for s in f.segments] for i, f in enumerate(PAKET)})


class Grup(Sahne):
    def __init__(self, yer, seed=1, hiz=28, zemin=G_, dur=None):
        """yer: {ad: (x, yon)}. Ilk ikisi K ve W (kamera varsayilani onlar degil, hepsi)."""
        L = list(yer.items())
        super().__init__(0, 0, seed=seed)
        self.hiz, self.zem_ = hiz, zemin
        self.F = {}
        for i, (n, (x, s)) in enumerate(L):
            col, sil, tip = KIM[n]
            f = Kisi(col, sil, x=x, yaw=0 if s > 0 else 180, h=97, lean=2, chest=4, neck=2, tw=0, pitch=0, air=0, var=0,
                     rf=(x - s * 24, 0, 0), lf=(x + s * 24, 0, 0), rh=(-10, -72, 0), lh=(12, -71, 0), ra=(-20, -90, 0), la=(20, -90, 0))
            f.tip, f.ad, f.nv = tip, n, seed * 3 + i * 5
            self.F[n] = f
            if dur != "rahat":
                gard(f, 0, 1)
        fs = list(self.F.values())
        self.K = fs[0]
        self.W = fs[1] if len(fs) > 1 else fs[0]
        self.ek = fs[2:]
        self.hep = fs
        self.nfx = seed
        self.rapor, self.geri = [], {}

    def __getitem__(self, n):
        return self.F[n]

    def sira(self, t):
        return self.ek + ([self.W] if self.W is not self.K else []) + [self.K]

    def kamera(self, end):
        self.cek = [(t, {**({} if "kim" in o else {"kim": self.hep}), **o}) for t, o in (self.cek or [(0, {})])]
        return super().kamera(end)

    def son(self, end):
        fr = self.kareler(end, zemin=self.zem_)
        self.ustuste(0, end)
        C = {}
        idx = {}
        for tur, ad, t in self.rapor:                           # ardisik kareler tek olay
            L = C.setdefault((tur, ad), [])
            if L and t - L[-1][1] < 8:
                L[-1][1] = t
            else:
                L.append([t, t])
        return fr, {f"{a}:{b}": [f"{u:.0f}-{v:.0f}" if v - u > 1 else f"{u:.0f}" for u, v in L] for (a, b), L in C.items() if a != "uzuv"} | ({"uzak": self.hata} if self.hata else {}) | {"uzuv(duzeltildi)": sum(1 for q in self.rapor if q[0] == "uzuv")}

    SINIR = math.radians(70)                                    # bir karede uzuv en cok bu kadar doner

    def ciz(self, dr, f, t):
        for _ in range(4):                                     # donusun ortasi kareye denk gelmesin: donusun bitmis halini ciz
            if abs(math.cos(math.radians(f.v("yaw", t)))) > .995:
                break
            t += .25
        m = len(dr.items)
        super().ciz(dr, f, t)
        if not dr.mono and len(dr.items) > m and dr.items[m].type_index == f.tip:
            self.yumusat(f, t, dr.items[m], dr)
        if f.ad == "M" and not dr.mono and not any(g is f and a <= t < b for g, a, b in self.gizli):
            R = f.pose(t)
            s = bw.yon(f, t)
            dr.pk(260, add(R["head"], (8 * s, -2, 0)), .085 * f.v("olc", t), (0xFC, 0, 0))

    def yumusat(self, f, t, o, dr):
        """Kol/bacak acisi (govdeye gore) tek karede sicrarsa birkac kareye yayar; vurus ani, donus ve kesme haric. Hatalari yazar."""
        A, y = o.angles, bw.yon(f, t)
        p = f.v("x", t), -f.v("h", t) - f.v("zem", t)
        e = getattr(f, "_e", None)
        rel = [math.remainder(a - A[0], math.tau) for a in A]
        if abs(math.cos(math.radians(f.v("yaw", t)))) < .95:
            self.rapor.append(("cizgi", f.ad, t))              # donus ortasinda ince gorunur
        isin = any(g is f and a - 2 <= t <= b + 2 for g, a, b in self.gizli)
        if e and t - e[0] < 6 and e[1] == y and not isin:
            vur_ = any(abs(h[0] - t) < .6 for h in self.hits)
            for i in range(4, 12):
                d = math.remainder(rel[i] - e[2][i], math.tau)
                if abs(d) > self.SINIR and not (vur_ and i < 8 or vur_ and i in (8, 10)):
                    rel[i] = e[2][i] + math.copysign(self.SINIR, d)
                    A[i] = math.remainder(A[0] + rel[i], math.tau)
                    self.rapor.append(("uzuv", f.ad, t))
            dx, dy = p[0] - e[3][0], p[1] - e[3][1]
            if math.hypot(dx, dy) > 150 * max(1, (t - e[0]) / 2):
                self.rapor.append(("isinlanma", f.ad, t))
            F = f.vec("rf", t), f.vec("lf", t)
            if f.v("air", t) < .5 and f.v("air", e[0]) < .5 and f.v("zem", t) == 0:
                for a, b in zip(F, e[4]):
                    if a[1] > -.5 and b[1] > -.5 and 4 < abs(a[0] - b[0]) < 150:
                        if t - getattr(f, "_ky", -9) < 3:           # iki kare ust uste: gercek kayma (tek kare = hizli adim)
                            self.rapor.append(("kayan", f.ad, t))
                        f._ky = t
                        break
        else:
            F = f.vec("rf", t), f.vec("lf", t)
        if f.v("zem", t) == 0 and f.yer is None and f.v("olc", t) == 1:
            R = f.pose(t)
            d = max(R[k][1] for k in ("head", "hip", "chest", "hr", "hl", "fr", "fl", "kr", "kl")) - 0
            if max(d, R["head"][1] + 12) > 16:
                self.rapor.append(("gomulu", f.ad, t))
        f._e = (t, y, rel, p, F)

    def ustuste(self, t0, t1):
        """Iki ayakta karakterin kafalari uzun sure ayni yerde mi?"""
        for i, a in enumerate(self.hep):
            for b in self.hep[i + 1:]:
                n = 0
                for t in range(int(t0), int(t1), 3):
                    g = any(q in (a, b) and u <= t < v for q, u, v in self.gizli) or abs(a.v("x", t)) > 540
                    A, B = a.pose(t)["head"], b.pose(t)["head"]
                    n = n + 1 if not g and math.dist(A, B) < 30 else 0
                    if n == 5:
                        self.rapor.append(("ustuste", a.ad + "+" + b.ad, t))

    # ---- paket efektleri
    def dizi(self, t0, L, p, z=1.0, col=None, adim=2.6, on=1, **kw):
        """Flipbook: L asamalari sirayla. p nokta ya da fn(t)."""
        def fn(dr, t, n):
            i = int((t - t0) / adim)
            if t >= t0 and i < len(L):
                dr.pk(L[i], p(t) if callable(p) else p, z, col, **kw)
        (self.efk if on else self.arka_).append(fn)

    def dongu(self, t0, t1, L, p, z=1.0, col=None, adim=3, on=0, **kw):
        """Surekli donen asamalar (aura, alev). z sayi ya da fn(t)."""
        def fn(dr, t, n):
            if t0 <= t < t1:
                zz = z(t) if callable(z) else z
                if zz > .02:
                    dr.pk(L[int((t - t0) / adim) % len(L)], p(t) if callable(p) else p, zz, col, **kw)
        (self.efk if on else self.arka_).append(fn)

    def aura(self, f, t0, t1, z=.5, col=None, cift=1):
        col = col or f.col
        p = lambda t: (f.v("x", t), -f.v("zem", t) - f.v("h", t) + 40, 0)
        g = z if callable(z) else (lambda t: z * smooth(t0, t0 + 12, t) * (1 - smooth(t1 - 8, t1, t)))
        self.dongu(t0, t1, AURA, p, g, tuple(int(c * .55) for c in col) if sum(col) < 700 else (0xD8, 0xD8, 0xE4))
        if cift:
            self.dongu(t0, t1, AURAK, p, lambda t: g(t) * 1.12, col)

    def patla(self, t, p, z=1.0, col=None, adim=1.8):
        self.dizi(t, PATLA, p, z, col, adim)

    def duman(self, t, x, z=.5, col=TOZ, y=0):
        self.dizi(t, SUI, (x, 8 - y, 0), z, col, 2.2)

    def iz_toz(self, t, x, s, z=.2, col=TOZ):
        self.dizi(t, FHS, (x, 6, 0), z, col, 2.2, ayna=0 if s > 0 else 1)

    def yazi(self, t, s, p, boy=40, n=30, col=BLACK):
        """Dunya noktasina bagli firca yazi."""
        def fn(dr, q, k):
            if t <= q < t + n:
                c = dr.cam.scr(p(q) if callable(p) else p)
                w = text_w(s, boy)
                text(dr, s, max(16, min(W - 16 - w, c[0] - w / 2)), c[1], boy, col, w=boy * .2, slant=0)
        self.efk.append(fn)

    def isim(self, t, f, n=40):
        self.yazi(t, AD[f.ad], lambda q: add(f.pose(q)["head"], (0, -70, 0)), 26, n, BLACK if sum(ZEMIN[self.zem_ - 1]) > 300 else BEYAZ)

    def efekt(self, dr, e, t, n):
        if not callable(e) and e[0] == "ustunde":
            _, t0, f, tip, m = e
            if t0 <= t < t0 + m:
                k = dr.cam.f / 6000
                h = dr.cam.scr(add(f.pose(t)["head"], (0, -34, 0)))
                z = 40 * k * min(1, .5 + (t - t0) / 5)
                text(dr, "?" if tip == bw.T_SORU else "!", h[0] - z * .33, h[1] - z - 6 * k, z, dr.mk, w=z * .24, slant=0)
            return
        if not callable(e) and e[0] == "toz":
            _, t0, x, s = e
            i = int((t - t0) / 2.2)
            if t >= t0 and i < len(SUI):
                dr.pk(SUI[i], (x, 8, 0), .42, TOZ)
            return
        super().efekt(dr, e, t, n)

    def firlat(self, d, t, s, mes, tepe, n, kay=50, tak=0):
        """Silahli biri ucarken silahi elinden kayar, donerek yere duser."""
        silahli = d.silah and d.v("var", t) > .5
        L = super().firlat(d, t, s, mes, tepe, n, kay, tak)
        if silahli:
            d.k(t + 3, "l", var=1), d.k(t + 3.5, "l", var=0)
            p0 = d.pose(t + 3)["hr"]
            x1 = p0[0] + s * mes * .5

            def ucus(dr, q, k):
                G = self.geri.get(d.ad)
                if G and G - 7 <= q < G:
                    v, h = (q - G + 7) / 7, d.pose(q)["hr"]
                    a = math.radians(900 * v)
                    return dr.silah(d.silah, (x1 + (h[0] - x1) * v, -4 + (h[1] + 4) * v - 90 * math.sin(math.pi * v), 0), (math.cos(a), -math.sin(a), 0), 1 if s < 0 else -1)
                if q > t + 3.4 and q < (G - 7 if G else t + getattr(self, 'yat', 200)):
                    u = min(1, (q - t - 3.4) / n)
                    a = math.radians(540 * u * s if u < 1 else (0 if s < 0 else 180))
                    dr.silah(d.silah, (p0[0] + (x1 - p0[0]) * u, (p0[1]) * (1 - u) - 160 * math.sin(math.pi * u) - 4, 0), (math.cos(a), -math.sin(a), 0), 1 if s < 0 else -1)
            self.efk.append(ucus)
        return L

    def vur(self, a, d, t, tur, tepki="", w=6, it=None, agir=0, bos=0):
        m = len(self.hits)
        super().vur(a, d, t, tur, tepki, w, it, agir, bos)
        if not bos and len(self.hits) > m:
            p = self.hits[m][1]
            self.nfx += 1
            c = self.nfx % 3
            col = a.col if sum(a.col) < 700 else (0xFF, 0xFF, 0xFF)
            if agir:
                self.dizi(t + .1, [9, 9, 285], p, .9, col, 2.2)
                self.dizi(t + .1, [248, 248], p, 1.5, BEYAZ, 2.2)
            else:
                self.dizi(t + .1, ([248, 45], [74, 74], [349, 350])[c], p, (.45, .5, .28)[c], (BEYAZ, col, col)[c], 2, rot=(self.nfx * 47) % 360 if c else 0)
        return t


def koy(f, t, x, d=None, **kw):                                # noqa: F811
    """Yer degistirir; t=0 ise sahne dogrudan orada baslar (ilk karede sicrama olmaz)."""
    if t > 0:
        return bw_koy(f, t, x, d, **kw)
    if d and yon(f, 0) != d:
        f.k(0, yaw=0 if d > 0 else 180)
        r, l = f.vec("rf", 0), f.vec("lf", 0)
        f.k(0, rf=l, lf=r)
    dx = x - f.v("x", 0)
    P = {n: f.vec(n, 0) for n in ("rf", "lf")}
    for n, p in P.items():
        f.k(0, **{n: (p[0] + dx, p[1], 0)})
    f.k(0, x=x, **kw)
    return 0


def gez(f, t0, t1, yol, T=7, boy=1.5, gecis=14):
    """Herhangi bir x(t) yolunu ayaklari KAYDIRMADAN yurur: basan ayak sabit, obur ayak onune atilir."""
    kes(f, t0)
    x0 = f.v("x", t0)
    X = lambda t: x0 + (yol(t) - x0) * smooth(t0, t0 + gecis, t)
    ay = {"rf": f.v("rf_x", t0), "lf": f.v("lf_x", t0)}
    n = 0
    t = t0
    sy = yon(f, t0)
    while t < t1 - 1:
        e = min(t + T, t1)
        d = 1 if X(e) >= X(t) - .5 else -1
        if d != sy:
            f.k(t - .5, "l", yaw=0 if sy > 0 else 180), f.k(t, "l", yaw=0 if d > 0 else 180)
            sy = d
        ft = min(ay, key=lambda q: ay[q] * d)                    # geride kalan ayak atilir
        hed = X(min(t1, t + T * boy)) + d * 12
        f.k(t, rf=(ay["rf"], 0, 0), lf=(ay["lf"], 0, 0))
        f.k(t + (e - t) * .5, **{ft: ((ay[ft] + hed) / 2, -13, 0)})
        ay[ft] = hed
        f.k(e, rf=(ay["rf"], 0, 0), lf=(ay["lf"], 0, 0))
        g = 1 if n % 2 else -1
        f.k(e, h=93, rh=(-22 * g, -66, 0), lh=(22 * g, -66, 0), lean=4, neck=2, chest=5), f.k(t + (e - t) * .5, h=97)
        n += 1
        t = e
    for q in range(int(t0), int(t1) + 1):
        f.k(q, "l", x=X(q))


def otur_(f, t, n=8, x=None, h=58, **kw):
    """Sandalyeye / tasa oturur."""
    s = yon(f, t)
    kes(f, t)
    x = f.v("x", t) if x is None else x
    if t == 0:                                                 # sahne oturarak baslar
        f.k(0, **{**dict(x=x, h=h, lean=4, chest=8, neck=2, rh=(20, -56, 0), lh=(26, -52, 0), pitch=0, rf=(x + s * 40, 0, 0), lf=(x + s * 52, 0, 0)), **kw})
        return n
    f.k(t + n, **{**dict(x=x, h=h, lean=4, chest=8, neck=2, rh=(20, -56, 0), lh=(26, -52, 0), pitch=0), **kw})
    f.step("rf", t, t + n * .6, x + s * 40, lift=5)
    f.step("lf", t + n * .3, t + n, x + s * 52, lift=5)
    return t + n


def sandalye(S, x, s, t0=0, t1=9999, z=.22):
    """s: oturanin baktigi yon."""
    S.arka_.append(lambda dr, t, n: dr.pk(240, (x - s * 26, 8, 0), z, ayna=0 if s > 0 else 1) if t0 <= t < t1 else None)


def masa_(S, x, t0=0, t1=9999, z=.25, on=0):
    (S.efk if on else S.arka_).append(lambda dr, t, n: dr.pk(239, (x - 57, 8, 0), z) if t0 <= t < t1 else None)


def poz(f, t, n=6, **kw):
    kes(f, t)
    f.k(t + n, **kw)
    return t + n


DENET = os.environ.get("DENET")


def derle(sahneler, cikti, mod="an_sahne"):
    from multiprocessing import Pool
    with Pool() as p:
        L = p.map(_yap, [(m, mod) for m in sahneler], chunksize=1)
    renk = lambda c: b"\x02" + bytes((c[2], c[1], c[0], 255))
    a = Animation(1080, 720, list(PAKET), [], 15, [(renk(c), n) for c, n in zip(ZEMIN, ("gri", "siyah", "beyaz", "gok", "kum", "gece", "pembe", "yesil"))])
    for m, (fr, h) in zip(sahneler, L):
        if not fr:
            print("HATA", m, h)
            continue
        print(f"{m}: {len(a.frames) + 1}-{len(a.frames) + len(fr)} ({len(fr) / 15:.1f} sn)", *(["\n    %s %s" % q for q in h.items()] if DENET else []))
        a.frames += fr
    # kullanilmayan buyuk resimler dosyayi sisirmesin
    kul = {o.type_index for f in a.frames for o in f.instances}
    kal = [i for i, f in enumerate(a.figures) if i + 2 in kul or len(f.to_bytes()) < 60000]
    yeni = {i + 2: n + 2 for n, i in enumerate(kal)}
    for f in a.frames:
        for o in f.instances:
            if o.type_index > 1:
                o.type_index = yeni[o.type_index]
    a.figures = [a.figures[i] for i in kal]
    a.save_piv(cikti)
    assert Animation.load_piv(cikti).to_bytes() == a.to_bytes()
    print(cikti, len(a.frames), "kare", f"{len(a.frames) / 15:.0f} sn", len(kal), "figur")


def _yap(q):
    import importlib
    import traceback
    try:
        return getattr(importlib.import_module(q[1]), q[0])()
    except Exception:                                          # Pool'da SystemExit kilitler: hatayi geri tasi
        return [], traceback.format_exc()[-420:]
