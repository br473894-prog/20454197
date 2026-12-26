"""AG vs MKR – motor. Kullanicinin AG_VS_MKR.piv dosyasinin olculeri: 854x480, 18 fps, beyaz zemin, yuzde beyaz isim etiketi,
Arial yazi figurleri, 'cubuh' cizgileriyle dash. Cizim 1281x720'de yapilir, kayitta 2/3'e iner (cekimde s=2.175 -> figur olcegi 1.45)."""
import os

os.environ["AG"] = "1"
import copy  # noqa: E402
import math  # noqa: E402
import random  # noqa: E402

import an  # noqa: E402
import bw  # noqa: E402
from an2 import *  # noqa: E402,F401,F403
from an2 import Grup2, SUI  # noqa: E402
from yazi_figur import olc, yazi_figur  # noqa: E402

KAYNAK = os.environ.get("AG_KAYNAK", "/root/.claude/uploads/6a7e1c5d-c56f-5c9d-8a83-ea1fb174886e/7632be6c-AG_VS_MKR.piv")
BORDO, KIR, SARI_ = (0x37, 0x16, 0x19), (0xC8, 0x14, 0x14), (0xB4, 0xB4, 0x10)
ESKI, MAVI, KOYU_ = 4, 5, 6                                    # zeminler: 2 siyah, 3 beyaz, 4 ani (krem), 5 mavi ekran, 6 kirmizi ekran
ZEMINLER = [((0xC0, 0xC0, 0xC0), "gri"), ((0, 0, 0), "siyah"), ((255, 255, 255), "beyaz"), ((0xF2, 0xEC, 0xDC), "ani"), ((0x00, 0x5A, 0xB4), "mavi"), ((0x96, 0x08, 0x0C), "kirmizi")]
KIM.update(MKR=(BLACK, "t", 1), AG=(BORDO, "g", 1), IG=(ZEY, "g", 1), TK=((0x80, 0x80, 0), None, 1))
KIM.update({f"MKR{q}": KIM["MKR"] for q in "234"})
ETIKET = dict(MKR="MKR", MKR2="MKR", MKR3="MKR", MKR4="MKR", AG="A.G", IG="I.G", TK="TK")
YKG = 23.0

# daha sakin gardlar: A.G duzgun gard, MKR rahat ve kendinden emin
bw.GARD[1][:] = [dict(h=92, lean=5, chest=8, neck=-4, rh=a, lh=b) for a, b in (((18, -22, 0), (44, -10, 0)), ((22, -16, 0), (48, -16, 0)), ((14, -26, 0), (42, -4, 0)))] * 3
bw.GARD[0][:] = [dict(h=94, lean=3, chest=6, neck=-3, rh=a, lh=b) for a, b in (((-4, -62, 0), (30, -46, 0)), ((6, -58, 0), (36, -36, 0)), ((-10, -66, 0), (24, -52, 0)))] * 3


class CzA(an.Cz2):
    def yaz(self, s, x, y, z, col=BLACK, tr=0, rot=0.0):
        """Yazi figuru; (x, y) sol ALT kose, ekran."""
        self.id += 1
        self.items.append(an.Instance(self.id, "T:" + s, [rot], x, y, z, bytes(col) + b"\xff", int(tr), obj_byte=0))


bw.Cz = CzA
an.Cz2 = CzA


def kare(dr, p, s, col=BLACK, tr=0):
    """Kucuk dolu kare (dunya noktasi, dunya boyu)."""
    k = dr.cam.f / 6000
    c, s = dr.cam.scr(p), s * k
    if s < 1.5:
        return
    if s < 5:
        dr.flat((c[0] - s * .2, c[1]), (c[0] + s * .2, c[1]), s, col, tr)
        return
    h, m = s * .24, s * .38
    dr.flat((c[0] - s * .1, c[1]), (c[0] + s * .1, c[1]), s * .78, col, tr)
    for a, b in (((-m, -m), (m, -m)), ((m, -m), (m, m)), ((m, m), (-m, m)), ((-m, m), (-m, -m))):
        dr.flat((c[0] + a[0], c[1] + a[1]), (c[0] + b[0], c[1] + b[1]), h, col, tr)


UZUV = [("er", "hr", 7, 0), ("chest", "er", 7, 4), ("kl", "fl", 7, 6), ("kr", "fr", 7, 8), ("hip", "kl", 7, 11), ("hip", "kr", 7, 12), ("el", "hl", 7, 12),
        ("chest", "el", 7, 15), ("hip", "belly", 7, 17), ("belly", "chest", 7, 20), ("chest", "head", 7, 23), ("head", "head", 20, 26)]


def hucre(p, q, r, H=11.0):
    out = []
    for i in range(int((min(p[0], q[0]) - r) / H) - 1, int((max(p[0], q[0]) + r) / H) + 2):
        for j in range(int((min(p[1], q[1]) - r) / H) - 1, int((max(p[1], q[1]) + r) / H) + 2):
            x, y = i * H, j * H
            dx, dy = q[0] - p[0], q[1] - p[1]
            u = max(0, min(1, ((x - p[0]) * dx + (y - p[1]) * dy) / max(1e-6, dx * dx + dy * dy)))
            if math.hypot(x - p[0] - u * dx, y - p[1] - u * dy) < r:
                out.append((x, y))
    return out


def _cubuh():
    """Kullanicinin 23. karesindeki dash bulutu: (dx, dy, aci, boy, saydamlik) A.G/MKR kalcasina gore, 1 olcekli."""
    if not os.path.exists(KAYNAK):
        return [(random.Random(q).uniform(-80, 80), random.Random(q + 99).uniform(-150, 95), .03, 50, 200) for q in range(40)]
    F = an.Animation.load_piv(KAYNAK).frames[23]
    L = [o for o in F.instances if o.type_index == 6]
    cx = sum(o.x for o in L) / len(L)
    return [((o.x - cx) / 1.45, (o.y - 340) / 1.45, o.angles[0], (o.lengths or [50])[0] * o.scale / 1.45, o.transparency) for o in L]


CUB = _cubuh()


class Ag(Grup2):
    SINIR = math.radians(50)

    def __init__(self, yer, seed=1, hiz=22, zemin=B_):
        super().__init__(yer, seed, hiz, zemin, "rahat")
        if zemin in (S_, MAVI, KOYU_):
            self.koyu = lambda t: zemin
        for f in self.hep:
            f.tint = f.goz = None
            f.kopya = None
            f.kolsuz = []
            f.etiket = 1
            f.k(0, var=0)
            f.k(0, **DUR[f.ad.startswith("MKR")])

    # ---- cizim
    def ciz(self, dr, f, t):
        m = len(dr.items)
        self.ozel_kol(dr, f, t) if any(a <= t < b for a, b, _ in f.kolsuz) else super().ciz(dr, f, t)
        if len(dr.items) == m:
            return
        o = dr.items[m]
        if dr.mono:
            return
        k = dr.cam.f / 6000
        R = f.pose(t)
        hd, ch = dr.cam.scr(R["head"]), dr.cam.scr(R["chest"])
        c = f.tint(t) if f.tint else None
        if f.kopya and t < f.kopya[4] and o.type_index == 1:
            A, x, y, a, b = f.kopya
            u = smooth(a, b, t)
            o.angles = [math.remainder(p + math.remainder(q - p, math.tau) * u, math.tau) for p, q in zip(A, o.angles)]
            o.x, o.y = x + (o.x - x) * u, y + (o.y - y) * u
            p = [o.x, o.y]
            for j, l in ((0, 32), (1, 32), (2, 23)):
                if j == 2:
                    ch = tuple(p)
                p = [p[0] + l * k * math.cos(o.angles[j]), p[1] + l * k * math.sin(o.angles[j])]
            hd = tuple(p)
        if c:
            for q in dr.items[m:]:
                q.x24 = bytes(c) + b"\xff"
        a = math.atan2(hd[1] - ch[1], hd[0] - ch[0]) + math.pi / 2        # basin egimi
        d = sum(yon(f, max(0, t - q)) for q in (0, 1, 2, 3)) / 4          # donerken etiket yuzde kayar
        s = ETIKET[f.ad]
        z = .5 * k * f.v("olc", t)
        w = olc(s)[0] * z
        r = 20 * k * f.v("olc", t) * .44 * d
        ca, sa = math.cos(a), math.sin(a)
        L = (r - w / 2, 11.5 * z + 1)
        if f.etiket(t) if callable(f.etiket) else f.etiket:
            dr.yaz(s, hd[0] + L[0] * ca - L[1] * sa, hd[1] + L[0] * sa + L[1] * ca, z, BLACK if c and sum(c) > 600 else BEYAZ, rot=a)
        if f.goz and f.goz(t) > 0:                                        # goz parlamasi: kirmizi, icte beyaz; etiketin ustunde
            g = f.goz(t)
            p = (hd[0] + 9 * k * d * ca + 11 * k * sa, hd[1] + 9 * k * d * sa - 11 * k * ca)
            dr.flat((p[0] - 3 * k * d, p[1]), (p[0] + 6 * k * d, p[1] - 1.5 * k), 6 * k * g, getattr(f, 'gozr', KIR))
            dr.flat((p[0], p[1]), (p[0] + 3 * k * d, p[1] - .8 * k), 2.4 * k * g, BEYAZ)

    def ozel_kol(self, dr, f, t):
        """Kopmus kolla: ayni govde, eksik parca cizilmez. kolsuz: (t0, t1, 'r'/'l')"""
        R, c = f.pose(t), f.col
        yok = {n for a, b, n in f.kolsuz if a <= t < b}
        for n in "lr":
            for a, b in ((R["hip"], R["k" + n]), (R["k" + n], R["f" + n])) + (() if n in yok else ((R["chest"], R["e" + n]), (R["e" + n], R["h" + n]))):
                dr.seg(a, b, 14, c)
            if n in yok:
                dr.seg(R["chest"], lerp(R["chest"], R["e" + n], .45), 14, c)
        for a, b in ((R["hip"], R["belly"]), (R["belly"], R["chest"]), (R["chest"], lerp(R["chest"], R["head"], .7))):
            dr.seg(a, b, 14, c)
        dr.seg(R["head"], add(R["head"], (.01, 0, 0)), 40, c)
        if "sil" in R and "r" not in yok:
            dr.silah(f.silah, *R["sil"])

    def kac(self, d, t, tur, s):
        """Kacis: yalniz gerektigi kadar egilir."""
        if tur != "egil":
            return super().kac(d, t, tur, s)
        n = 7
        kes(d, t - n)
        d.k(t - 1, h=66, lean=34, chest=22, neck=-14, rh=(14, -46, 0), lh=(28, -36, 0))
        d.k(t + 3, h=64, lean=36)
        d.k(t + 11, **GR(d))

    def tepki(self, d, t, tur, s, p):
        if tur == "yuz" and (self.ntep + 1) % 4 == 3:          # sirtini donen tepki kacar gibi gorunuyordu
            self.ntep += 1
        super().tepki(d, t, tur, s, p)

    def virus(self, f, sev, el="r", col=BLACK, N=70, seed=4):
        """Koldan govdeye yayilan kareler (kipirdamaz). sev(t): 0..1."""
        r = random.Random(seed)
        Q = sorted((r.random() ** .85, r.uniform(-6, 6), r.uniform(5, 11), r.random()) for _ in range(N))

        def fn(dr, t, n):
            v = sev(t)
            if v <= 0 or dr.mono or any(g is f and a <= t < b for g, a, b in self.gizli):
                return
            R = f.pose(t)
            Y = [R["h" + el], R["e" + el], R["chest"], R["belly"], R["hip"]]
            for u, o, b, c in Q:
                k = max(0, min(1, (v - u) / .05))
                if k <= 0:
                    continue
                if u > .62 and c > .45:                        # boyundan basa
                    p, q, w = R["chest"], add(R["head"], (0, 2, 0)), (u - .62) / .38
                    o *= 2
                else:
                    j = min(3.999, u * 4.3)
                    p, q, w = Y[int(j)], Y[int(j) + 1], j - int(j)
                L = math.dist(p, q) or 1
                m = lerp(p, q, w)
                kare(dr, (m[0] - (q[1] - p[1]) / L * o, m[1] + (q[0] - p[0]) / L * o, 0), b * k * f.v("olc", t), col)
        self.efk.append(fn)

    def saat(self, t0, t1, s):
        """Sol ustte kalan sure."""
        def fn(dr, t, n):
            if t0 <= t < t1:
                dr.yaz(s, 40, 74, 1.2 * 1.5, dr.mk, min(254, 255 * (1 - smooth(t0, t0 + 6, t))))
        self.efk.append(fn)

    def vur(self, a, d, t, tur, tepki="", w=9, it=None, agir=0, bos=0):
        return bw.Sahne.vur(self, a, d, t, tur, tepki, w, it, agir, bos)

    # ---- yazi
    def soz(self, t, f, s, n=None, z=1.44, x=None, y=None, col=None, ad=1, giris=7):
        """Konusma: 'MKR:' + satirlar, kullanicinin yazisi gibi. Asagidan hafifce kayarak belirir, saydamlasarak gider. Bittigi zaman."""
        T_ = (ETIKET[f.ad] + ":\n" if f is not None and ad else "") + s
        w, m = olc(T_)
        z = min(z, 800 / w)
        n = n or max(34, 16 + 1.25 * len(s))
        Z = z * 1.5

        def fn(dr, q, k):
            if not t <= q < t + n:
                return
            kk = dr.cam.f / 6000
            u, v = smooth(0, giris, q - t), smooth(n - 5, n, q - t)
            if f is not None:
                h = dr.cam.scr((f.v("x", t + n * .4), -f.v("h", t + n * .4) - f.v("zem", t) - 115, 0))
            X = x if x is not None else h[0] - w * Z / 2
            Y = y if y is not None else h[1] - 26 - (86 * kk if any(g.silah and g.v("var", t + n * .5) > .5 and abs(g.v("x", t + n * .5) - f.v("x", t + n * .5)) < 330 for g in self.hep) else 0)
            X = max(26, min(bw.W - 26 - w * Z, X))
            Y = max(m * YKG * Z + 6, min(700, Y))
            dr.yaz(T_, X, Y + 46 * (1 - u), Z, col or dr.mk, min(254, 255 * max(1 - u, v)))
        self.efk.append(fn)
        return t + n

    def pencere(self, t0, t1, x, y, w, h, baslik, L, z=1.1, col=None, bar=None):
        """Ince cizgili bilgisayar penceresi (ekran 854x480 olculeri). L: [(metin ya da fn(t), dx, dy)] sol alt koseler."""
        def fn(dr, t, n):
            if not t0 <= t < t1:
                return
            c = col or dr.mk
            u = smooth(t0, t0 + 5, t)
            v = smooth(t1 - 5, t1, t) if t1 < 9000 else 0
            tr = min(254, 255 * max(1 - u, v))
            q = lambda a, b: ((x + w / 2 + (a - w / 2) * (.9 + .1 * u)) * 1.5, (y + h / 2 + (b - h / 2) * (.9 + .1 * u)) * 1.5)
            for a, b, e in (((0, 0), (w, 0), 3), ((w, 0), (w, h), 3), ((w, h), (0, h), 3), ((0, h), (0, 0), 3), ((0, 26), (w, 26), 3), ((w - 19, 8), (w - 9, 18), 3), ((w - 9, 8), (w - 19, 18), 3)):
                dr.flat(q(*a), q(*b), e, c, tr)
            dr.yaz(baslik, *q(8, 24), .8 * 1.5, c, tr)
            for s, dx, dy, *zz in L:
                s = s(t) if callable(s) else s
                if s:
                    dr.yaz(s, *q(dx, dy), (zz[0] if zz else z) * 1.5, c, tr)
            if bar:                                            # (dx, dy, uzunluk, fn(t) -> 0..1)
                a, b, l, g = bar
                for p_, r_ in (((a, b), (a + l, b)), ((a + l, b), (a + l, b + 18)), ((a + l, b + 18), (a, b + 18)), ((a, b + 18), (a, b))):
                    dr.flat(q(*p_), q(*r_), 3, c, tr)
                for i in range(int(g(t) * 20 + .01)):
                    e = q(a + 5 + (l - 8) * (i + .4) / 20, b + 9)
                    dr.flat((e[0], e[1] - 7), (e[0], e[1] + 7), 7, c, tr)
        self.efk.append(fn)

    # ---- hareketler
    def cubuk(self, f, t, x1, n=9, d=None):
        """Kullanicinin dash'i: govde kaybolur, cizgi bulutu gecer, vardigi yerde belirir."""
        kes(f, t)
        x0 = f.v("x", t)
        self.gizli.append((f, t, t + n))
        for ft in ("rf", "lf"):
            p = f.vec(ft, t)
            f.k(t + 1, "l", **{ft: (p[0] + x1 - x0, p[1], 0)})
        f.k(t + 1, "l", x=x1)
        if d:
            don(f, t + 2, d)
        s = 1 if x1 > x0 else -1

        def fn(dr, q, k):
            u = (q - t) / n
            if 0 <= u < 1.35:
                a = min(1, u)
                x, kk = x0 + (x1 - x0) * (a * a * (3 - 2 * a)), dr.cam.f / 6000
                for i, (dx, dy, an_, L, tr) in enumerate(CUB):
                    p = dr.cam.scr((x + dx * (1 + 1.2 * (1 - abs(2 * a - 1))) - s * 30, -97 + dy, 0))
                    l = L * kk
                    dr.flat(p, (p[0] + l * math.cos(an_), p[1] + l * math.sin(an_)), 3.4 * kk, dr.mk, min(254, tr + (255 - tr) * max(0, (u - .8) / .55)))
        self.efk.append(fn)
        return t + n

    def tasin(self, f, t, t1, silah_=1):
        """Silah belirir/kaybolur."""
        f.k(t, "l", var=f.v("var", t)), f.k(t + .1, "l", var=silah_)

    def dagil(self, f, t, sure=70, col=None, yon_=(-.5, 1.1), son=9999, tut=0):
        """Govde karelere ayrilip dagilir (virus silinisi)."""
        r, L, dolu = random.Random(int(t) + 6), [], set()
        self.gizli.append((f, t, son))
        R = f.pose(t)
        c = col or f.col
        for a, b, w, d0 in UZUV:
            for x, y in hucre(R[a], R[b], w):
                if (x, y) not in dolu:
                    dolu.add((x, y))
                    L.append((x, y, t + d0, t + d0 + r.uniform(1, 11), r.uniform(*yon_), -r.uniform(.8, 2.2), r.uniform(sure * .55, sure)))

        def fn(dr, q, n):
            if not t <= q < t + 26 + sure + 12:
                return
            for a, b, w, d0 in UZUV:
                if q < t + d0:
                    dr.seg(R[a], add(R[b], (.01, 0, 0)), w * 2, c)
            for i, (x, y, tg, tk, vx, vy, om) in enumerate(L):
                a = max(0, q - tk)
                if q >= tg and a < om:
                    e = a * a / (a + 8)
                    kare(dr, (x + vx * e, y + vy * e, 0), 11 * (1 - .8 * (a / om) ** 1.6), c, min(254, 255 * smooth(.6, 1, a / om)))
        self.efk.insert(0, fn)
        return L

    def topla(self, t, n, hed, col, N=46, r0=260, seed=3):
        """Kareler dagildigi yerden gelip birlesir. hed(u) -> dunya noktasi (0..1)."""
        r = random.Random(seed)
        Q = [(r.random(), r.uniform(0, math.tau), r.uniform(.5, 1) * r0, r.uniform(0, .35)) for _ in range(N)]

        def fn(dr, q, k):
            if t <= q < t + n:
                for u, a, d, g in Q:
                    v = max(0, min(1, ((q - t) / n - g) / (1 - g)))
                    if v <= 0:
                        continue
                    e = (1 - v) ** 2
                    h = hed(u)
                    kare(dr, (h[0] + d * e * math.cos(a + e), h[1] + d * e * math.sin(a + e), 0), 5 + 5 * v, col, min(254, 230 * (1 - smooth(0, .5, v))))
        self.efk.append(fn)

    def kesik(self, t0, t1, f, a=(-13, -1), b=(-3, 9), col=KIR, w=2.6, yer="head"):
        """Yuzde/govdede ince kirmizi cizik."""
        def fn(dr, t, n):
            if t0 <= t < t1 and not dr.mono:
                p, d = f.pose(t)[yer], yon(f, t)
                dr.seg(add(p, (d * a[0], a[1], 0)), add(p, (d * b[0], b[1], 0)), w, col)
        self.efk.append(fn)

    def savur_iz(self, a, t, tur, col=None, r=165):
        """Silah savrulus yayi (sonra saydamlasir)."""
        s = yon(a, t)
        A0, A1 = {"ust": (120, 0), "yan": (20, -10), "alt": (-110, 30)}[tur]
        c = col or (BLACK if a.silah == "t" else (0x80, 0x80, 0))

        def fn(dr, q, n):
            u = (q - t) / 9
            if 0 <= u < 1:
                o = a.pose(t)["chest"]
                N = 16
                b0 = A0 + (A1 - A0) * .55 * u
                pt = lambda v: add(o, (s * r * math.cos(math.radians(b0 + (A1 - b0) * v)), -r * math.sin(math.radians(b0 + (A1 - b0) * v)), 0))
                for i in range(N):
                    dr.seg(pt(i / N), pt((i + 1) / N), max(.8, 15 * (1 - u * .6) * ((i + .5) / N) ** .9), c, )
                    dr.items[-1].transparency = int(min(254, 255 * smooth(.15, 1, u)))
        self.efk.append(fn)

    def son(self, end):
        fr, h = super().son(end)
        for f in fr:
            for o in f.instances:
                o.x, o.y, o.scale = o.x / 1.5, o.y / 1.5, o.scale / 1.5
        return fr, h


DUR = {0: dict(h=97, lean=1, chest=2, neck=1, rh=(-17, -66, 0), lh=(17, -68, 0)), 1: dict(h=97, lean=2, chest=1, neck=1, rh=(-12, -70, 0), lh=(18, -66, 0))}


def dur_(f, t, n=8, x=None, **kw):
    """Rahat ayakta durus."""
    return gard(f, t, n, x, **{**DUR[f.ad.startswith("MKR")], **kw})


def p_(f, t, n, **kw):
    """Poz: govde once, eller biraz sonra varir (ust uste binen hareket). kalan her sey yerinde durur."""
    kes(f, t)
    el = {k: v for k, v in kw.items() if k in ("rh", "lh", "sx", "sy", "sa")}
    gv = {k: v for k, v in kw.items() if k not in el}
    if gv:
        f.k(t + n * .82, **gv)
    if el:
        f.k(t + n * .12, **{k: (f.vec(k, t + .01) if k in ("rh", "lh") else f.v(k, t)) for k in el})
        f.k(t + n, **el)
    return t + n


def yuru(f, t, x1, adim=10, boy=62, son=1, **kw):
    """Yuruyus: basan ayak sabit, dizi duz; obur bacak bukulup one gecer; kollar bacaga ters sallanir. Durusta biter."""
    s = yon(f, t)
    kes(f, t)
    x0 = f.v("x", t)
    d = 1 if x1 > x0 else -1
    n = max(1, round(abs(x1 - x0) / boy))
    L = (x1 - x0) / n
    F = {"rf": f.v("rf_x", t), "lf": f.v("lf_x", t)}
    ft = min(F, key=lambda q: F[q] * d)
    for q in range(n):
        a, b = t + q * adim, t + (q + 1) * adim
        X = x0 + L * (q + 1)
        ob = "lf" if ft == "rf" else "rf"
        hed = X + d * (abs(L) * .5 if q < n - 1 or not son else 25)
        f.k(a, **{ft: (F[ft], 0, 0), ob: (F[ob], 0, 0)})
        f.k((a + b) / 2, **{ft: (X - L * .5 - d * 6, -15, 0)})
        f.k(a + (b - a) * .8, **{ft: (hed - d * 7, -6, 0)})
        F[ft] = hed
        f.k(b, x=X, h=95 if q < n - 1 else 97, **{ft: (hed, 0, 0), ob: (F[ob], 0, 0)})
        f.k((a + b) / 2, h=98.5)
        g = d * s * (1 if ft == "rf" else -1)                  # one gelen bacagin karsi kolu one
        k = 1 if q < n - 1 else .55
        f.k(b, **{**dict(lean=5, chest=3, neck=-1, rh=(2 - 26 * g * k, -69, 0), lh=(4 + 26 * g * k, -68, 0)), **kw})
        ft = ob
    return t + n * adim


def dovus(S, t, L):
    """L: (vuran, yiyen, tur, tepki, ara, ek). Ardarda karsilikli vuruslar; son vurusun ani."""
    for q in L:
        a, d, tur, tep, ara = q[:5]
        kw = dict(q[5]) if len(q) > 5 else {}
        t = cift_(t + ara)
        bw_ = kw.pop("bw", 0)
        S.vur(a, d, t, tur, tep, w=min(kw.pop("w", 10), ara - 2), **kw)
        if bw_:
            S.bw[t] = bw_
    return t


def ucan(S, a, d, t, tepki=(240, 150, 22), bw_=0, tepe=128):
    """Ucan tekme: cokme, sicrama, tek bacak uzar; t'de vurur, yumusak iner."""
    s = 1 if d.v("x", t) > a.v("x", t - 17) else -1
    don(a, t - 17, s)
    kes(a, t - 17)
    x0, x1 = a.v("x", t - 17), d.v("x", t) - s * 88
    a.k(t - 12, h=66, lean=26, chest=14, neck=-16, rh=(-34, -46, 0), lh=(-28, -52, 0), x=x0 + s * 8)
    a.k(t - 12, air=0), a.k(t - 11, "l", air=1), a.k(t - 11, ra=(-16, -84, 0), la=(16, -84, 0))
    a.k(t - 11, "l", x=x0 + s * 12), a.k(t, "l", x=x1)
    a.k(t - 5, h=tepe + 6, lean=4, chest=4, neck=0, ra=(20, -44, 0), la=(-10, -62, 0), rh=(20, -30, 0), lh=(36, -30, 0))
    a.k(t, h=tepe - 12, lean=-20, chest=-4, neck=16, la=(-6, -58, 0), rh=(-30, -40, 0), lh=(30, -46, 0))
    a.k(t, "hit", ra=(92, 14, 0))
    a.k(t + 3, ra=(88, 6, 0), x=x1 + s * 6)
    in_(a, t + 10, x1 + s * 4, s, 72)
    S.hits.append((t, a.pose(t)["fr"], 70, 13, s)), S.stops.__setitem__(t, 2)
    if bw_:
        S.bw[t] = bw_
    if tepki:
        S.tepki(d, t, tepki, s, 60)
    return t


def siper(S, a, d, t, tur, geri=18, w=9):
    """a silahla vurur, d silahiyla karsilar: kivilcim, ikisi de seker."""
    kes(d, t - 7)
    s = -1 if a.v("x", t - w) < d.v("x", t - 7) else 1        # d'nin baktigi yon
    don(d, t - 7, s)
    q = lambda v: v if s > 0 else 180 - v
    P = {"ust": dict(sa=q(28), sx=16, sy=30, h=82, lean=2, chest=2, neck=-6), "yan": dict(sa=q(84), sx=42, sy=-6, h=88, lean=4), "alt": dict(sa=q(100), sx=40, sy=-44, h=80, lean=12)}[tur]
    d.k(t - 1, iki=1, **P)
    S.sav(a, d, t, tur, w, "yok")
    S.hits.pop()
    x = d.v("x", t)
    c = add(d.pose(t)["hr"], (s * 14, -12, 0))
    S.hits.append((t, c, 56, 6, -s)), S.stops.__setitem__(t, 1)
    S.savur_iz(a, t, tur)
    d.k(t + 4, x=x - s * geri, h=84, lean=-4), ayak(d, t + 1, t + 8, x - s * geri, s)
    d.k(t + 13, x=x - s * geri, h=91, lean=6, chest=8, neck=-3, sa=q(58), sx=26, sy=-34, iki=1)
    return t


def keser(S, a, d, t, tur, tepki="", w=9, **kw):
    S.sav(a, d, t, tur, w, tepki, **kw)
    S.savur_iz(a, t, tur)
    return t


def silahli(f, t, n=8, **kw):
    """Silahli bekleme gardi."""
    s = yon(f, t)
    q = lambda v: v if s > 0 else 180 - v
    if t == 0:
        x = f.v("x", 0)
        f.k(0, **{**dict(var=1, iki=1, sa=q(56), sx=26, sy=-34, h=91, lean=6, chest=8, neck=-3, rf=(x - s * 30, 0, 0), lf=(x + s * 30, 0, 0)), **kw})
        return 0
    kes(f, t)
    f.k(t + n, **{**dict(iki=1, sa=q(56), sx=26, sy=-34, h=91, lean=6, chest=8, neck=-3), **kw})
    ayak(f, t, t + n, f.v("x", t), s, 30)
    return t + n


def diz_(f, t, n=12, x=None, **kw):
    """Tek diz ustune coker."""
    s = yon(f, t)
    kes(f, t)
    x = f.v("x", t) if x is None else x
    if t == 0:
        f.k(0, **{**dict(x=x, h=50, lean=12, chest=14, neck=10, rh=(-2, -72, 0), lh=(26, -58, 0), rf=(x - s * 56, 0, 0), lf=(x + s * 32, 0, 0)), **kw})
        return 0
    f.k(t + n, **{**dict(x=x, h=50, lean=12, chest=14, neck=10, rh=(-2, -72, 0), lh=(26, -58, 0)), **kw})
    f.step("lf", t, t + n * .6, x + s * 32, lift=6), f.step("rf", t + n * .3, t + n, x - s * 56, lift=5)
    return t + n


def dogrul(f, t, n=16, **kw):
    """Diz cokmus halden ayaga: once one egilir, sonra bacak iter."""
    s = yon(f, t)
    kes(f, t)
    x = f.v("x", t)
    f.k(t + n * .4, h=60, lean=30, chest=14, neck=-14, lh=(30, -66, 0))
    f.k(t + n, **{**DUR[f.ad.startswith("MKR")], **kw, "x": x + s * 6})
    f.step("rf", t + n * .45, t + n * .95, x - s * 20, lift=8)
    f.step("lf", t + n * .9, t + n * 1.3, x + s * 30, lift=5)
    return t + n


def kos(f, t, x1, adim=5, boy=62):
    """Kosu: basan ayak dunyada sabit; kalkan ayak topuktan kalcaya cekilir, diz one, sonra basar. Kollar dirsekten bukulu, ters sallanir."""
    s = yon(f, t)
    kes(f, t)
    x0 = f.v("x", t)
    if abs(x1 - x0) < 8:
        return t
    d, hiz_ = (1 if x1 > x0 else -1), boy / adim
    n = max(1, round(abs(x1 - x0) / min(104, hiz_ * 7)))
    T = max(6.0, min(8.0, abs(x1 - x0) / hiz_ / n)) if n > 1 else 7.0
    W_ = [.62] + [1.0] * (n - 1) if n > 1 else [1.0]
    X = [x0]
    for w in W_:
        X.append(X[-1] + (x1 - x0) * w / sum(W_))
    for q, x in enumerate(X):
        f.k(t + q * T, x=x)
    F = {"rf": f.v("rf_x", t), "lf": f.v("lf_x", t)}
    ft = min(F, key=lambda q: F[q] * d)                        # once arkadaki ayak kalkar
    ob = "lf" if ft == "rf" else "rf"
    f.k(t, rf=(F["rf"], 0, 0), lf=(F["lf"], 0, 0))
    e = t + n * T
    vx = lambda q: f.v("x", q)
    bas = {ft: t + T, ob: t + 2 * T}                           # her ayagin siradaki basisi
    kalk = {ft: t + .5, ob: t + T * .8}
    for q in range(n + 1):
        g = ft if q % 2 == 0 else ob
        b, k = bas[g], kalk[g]
        if k >= e - .5:
            break
        if b > e:                                              # son adim: durusa basar
            f.k(k, **{g: (F[g], 0, 0)}), f.k((k + e + 2) / 2, **{g: ((F[g] + x1 - d * 26) / 2, -12, 0)}), f.k(e + 2, **{g: (x1 - d * 26, 0, 0)})
            break
        hed = vx(b) + d * (28 if b < e else 26)
        f.k(k, **{g: (F[g], 0, 0)})
        m = k + (b - k) * .45
        f.k(m, **{g: (vx(m) - d * 16, -44 if n > 1 else -16, 0)})
        f.k(k + (b - k) * .78, **{g: (vx(k + (b - k) * .78) + d * 30, -24 if n > 1 else -9, 0)})
        f.k(b, **{g: (hed, 0, 0)})
        F[g], kalk[g], bas[g] = hed, b + T * .72, b + 2 * T
    f.k(t + 3, lean=20, chest=9, neck=-14)
    f.k(e, lean=14, chest=9, neck=-10)
    for q in range(1, n + 1):
        g = d * s * (1 if (ft if q % 2 else ob) == "rf" else -1)  # onde basan bacagin karsi kolu one
        o, a_ = (34, -16, 0), (-30, -36, 0)
        f.k(t + q * T, rh=a_ if g > 0 else o, lh=o if g > 0 else a_, h=90)
        f.k(t + (q - .5) * T, h=96 if q > 1 else 88)
    return e


def jest(f, t, tur, n=7, tut=16):
    """Konusurken el hareketi: acilir, durur, iner."""
    G = {"goster": dict(lh=(76, 6, 0), lean=6), "avuc": dict(lh=(52, -26, 0), chest=2), "omuz": dict(rh=(-34, -42, 0), lh=(44, -40, 0), neck=6), "gogus": dict(lh=(16, -14, 0)),
         "cene": dict(lh=(18, 14, 0), neck=4), "yumruk": dict(lh=(38, -8, 0), neck=-4), "geri": dict(lh=(-30, -56, 0), rh=(-34, -52, 0), chest=-4), "yukari": dict(lh=(38, 52, 0), chest=-4)}[tur]
    b = {k: (f.vec(k, t) if k in ("rh", "lh") else f.v(k, t)) for k in G}
    p_(f, t, n, **G)
    f.k(t + n + tut, **G)
    f.k(t + 2 * n + tut + 2, **b)
    return t + 2 * n + tut + 2


def cizik(dr, A, B, u, w, c):
    dr.seg(A, lerp(A, B, max(0, min(1, u))), w, c) if u > 0 else None


def derle(sahneler, cikti, mod="ag", kaynak=not os.environ.get("KAYNAKSIZ")):
    from multiprocessing import Pool
    with Pool() as p:
        L = p.map(an._yap, [(m, mod) for m in sahneler], chunksize=1)
    renk = lambda c: b"\x02" + bytes((c[2], c[1], c[0], 255))
    a = an.Animation(854, 480, list(an.PAKET), [], 18, [(renk(c), n) for c, n in ZEMINLER])
    if kaynak:                                                 # kullanicinin 29 karesi aynen
        K = an.Animation.load_piv(KAYNAK)
        n0 = len(a.figures)
        a.figures += K.figures
        for f in K.frames:
            for o in f.instances:
                if o.type_index > 1:
                    o.type_index += n0
            f.background = {0: 0, 1: 2}[f.background]
            f.background2 = {0: 0, 1: 2}.get(f.background2, f.background2)
            a.frames.append(f)
        a.frames[-1].tween = 1
    T, im = {}, 87 if kaynak else 0
    top0 = im
    for m, (fr, h) in zip(sahneler, L):
        if not fr:
            print("HATA", m, h)
            continue
        print(f"{m}: goruntu {im + 1}-{im + len(fr)} ({im / 18 // 60:.0f}:{im / 18 % 60:04.1f}, {len(fr) / 18:.1f} sn)", *(["\n    %s %s" % q for q in h.items()] if an.DENET else []))
        im += len(fr)
        for f in fr:
            for o in f.instances:
                if isinstance(o.type_index, str):
                    s = o.type_index[2:]
                    if s not in T:
                        T[s] = len(a.figures) + 2
                        a.figures.append(yazi_figur(s))
                    o.type_index = T[s]
        a.frames += fr
    kul = {o.type_index for f in a.frames for o in f.instances}
    kal = [i for i, f in enumerate(a.figures) if i + 2 in kul]
    yeni = {i + 2: n + 2 for n, i in enumerate(kal)}
    for f in a.frames:
        for o in f.instances:
            if o.type_index > 1:
                o.type_index = yeni[o.type_index]
    a.figures = [a.figures[i] for i in kal]
    a.save_piv(cikti)
    assert an.Animation.load_piv(cikti).to_bytes() == a.to_bytes()
    print(cikti, len(a.frames), "kare", im, "goruntu", f"{im / 18 // 60:.0f}:{im / 18 % 60:04.1f}", len(kal), "figur")
