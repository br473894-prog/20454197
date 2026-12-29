"""FIRE MAN – kullanicinin 84 karesinin devami. 1080x720, 20 fps (kendi kareleri ikiser kez: sure ayni). Yazisiz, dovus.
python3 fire.py [cikti] [sahne ...]"""
import copy
import os
import sys

os.environ["AG"], os.environ["FILM_FPS"] = "", "20"
from ag_motor import *  # noqa: E402,F401,F403
from ag_motor import Ag  # noqa: E402

KAYNAK_F = os.environ.get("FIRE_KAYNAK", "/root/.claude/uploads/6a7e1c5d-c56f-5c9d-8a83-ea1fb174886e/681afc9d-Fire_man.piv")
KF = an.Animation.load_piv(KAYNAK_F)
KIM.update(F=(BLACK, None, 1), D=((1, 1, 1), None, 1), G=((2, 2, 2), None, 1))
ETIKET.update(F="F", D="D", G="G")
KIZ, SAR, MV, MA, MK_ = (0xFF, 0, 0), (0xFF, 0xFF, 0), (0x14, 0x46, 0xE6), (0x4C, 0xB4, 0xFF), (0xE0, 0xF6, 0xFF)
FA = {i: [s.angle for s in KF.figures[i - 2].segments] for i in (2, 3, 4, 5)}


def koyu_mu(c):
    return c == "mavi"


def ates(dr, tip, p, rot, z, c=None, tr=0):
    """Kullanicinin alev figuru. rot: 0 yukari, 90 saga (ekran). c 'mavi': uc kat duz renk."""
    k, q = dr.cam.f / 6000, dr.cam.scr(p)
    A = [a + math.radians(rot - (90 if tip == 3 else 0)) for a in FA[tip]]
    for w, col in ((1.0, MV), (.72, MA), (.42, MK_)) if c else ((1.0, None),):
        dr.id += 1
        g = (1 - w) * (22 if tip == 4 else 40) * z * k
        d = math.radians(rot - 90)
        dr.items.append(an.Instance(dr.id, f"U:{tip}", [math.remainder(a, math.tau) for a in A], q[0] + g * math.cos(d), q[1] + g * math.sin(d), z * k * w,
                                    bytes(col) + b"\xff" if col else b"\0\0\0\0", int(tr)))


def top__(dr, p, r, col, tr=0):
    """Kullanicinin 'isik' yuvarlagi."""
    k, q = dr.cam.f / 6000, dr.cam.scr(p)
    z = r * k / 68
    dr.id += 1
    dr.items.append(an.Instance(dr.id, "U:5", list(FA[5]), q[0], q[1] + 4 * z, z, bytes(col) + b"\xff", int(tr)))


class Fire(Ag):
    def __init__(self, yer, seed=1, hiz=22):
        super().__init__(yer, seed, hiz)
        for f in self.hep:
            f.etiket, f.gor = 0, (lambda t: "ates") if f.ad == "F" else (lambda t: "mavi")

    def ciz(self, dr, f, t):
        m = len(dr.items)
        super().ciz(dr, f, t)
        g = f.gor(t)
        if dr.mono or len(dr.items) == m or not g or dr.items[m].type_index != 1:
            return
        o = dr.items[m]                                        # yerlesik adam -> kullanicinin 10 parcali Fire man figuru
        A = o.angles
        x, y = math.cos(A[0]) + math.cos(A[1]), math.sin(A[0]) + math.sin(A[1])
        o.angles = [math.atan2(y, x), A[4], A[6], A[5], A[7], A[8], A[10], A[9], A[11], A[2]]
        o.type_index, o.x24 = "U:2" if g == "ates" else "U:6", b"\0\0\0\0"

    def ayak_ates(self, f, t0, t1, z=.4):
        def fn(dr, t, n):
            if t0 <= t < t1 and not dr.mono:
                R, u = f.pose(t), smooth(t0, t0 + 6, t) * (1 - smooth(t1 - 6, t1, t))
                if u > .05:
                    for i, e in enumerate(("r", "l")):
                        d = math.degrees(math.atan2(R["f" + e][1] - R["k" + e][1], R["f" + e][0] - R["k" + e][0])) + 90
                        ates(dr, 4, R["f" + e], d + (5 if (n // 2 + i) % 2 else -5), z * u * (1.0, 1.12, .94)[(n // 2 + i) % 3], f.renk)
        self.efk.append(fn)

    def el_ates(self, f, t0, t1, el=("hr", "hl"), z=.2):
        def fn(dr, t, n):
            if t0 <= t < t1 and not dr.mono:
                u = smooth(t0, t0 + 5, t) * (1 - smooth(t1 - 5, t1, t))
                if u > .05:
                    for i, e in enumerate(el):
                        ates(dr, 4, add(f.pose(t)[e], (0, 8, 0)), (6, -6, 0)[(n // 2 + i) % 3], z * u * (1, 1.15)[(n // 2 + i) % 2], f.renk)
        self.efk.append(fn)

    def jet(self, f, t0, t1, uc, on=1):
        """Iki elinden uc(t) noktasina uzanan alev (kullanicinin fuego + bola dizilisi)."""
        def fn(dr, t, n):
            if t0 <= t < t1 and not dr.mono:
                R, b = f.pose(t), uc(t)
                a = lerp(R["hr"], R["hl"], .5)
                L = math.hypot(b[0] - a[0], b[1] - a[1])
                d = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) + 90
                u = smooth(t0, t0 + 6, t)
                z = max(.12, L * u / 320)
                h = min(1.25, z) * (1, 1.05)[n // 2 % 2]
                tr = min(254, 255 * smooth(t1 - 6, t1, t))
                v = (math.cos(math.radians(d - 90)), math.sin(math.radians(d - 90)), 0)
                ates(dr, 3, add(a, v, L * u - 229 * z), d, z, f.renk, tr), ates(dr, 4, a, d + (3 if n // 2 % 2 else -3), h, f.renk, tr)
        (self.efk if on else self.arka_).append(fn)

    def sarj(self, f, t0, t1, r, col=None):
        """Ellerin onunde buyuyen yuvarlak."""
        col = col or (KIZ if not f.renk else MV)
        def fn(dr, t, n):
            if t0 <= t < t1 and not dr.mono:
                u = (t - t0) / (t1 - t0)
                p = add(lerp(f.pose(t)["hr"], f.pose(t)["hl"], .5), (14 * yon(f, t), 0, 0))
                top__(dr, p, 8 + (r - 8) * u ** 1.3, col), top__(dr, p, (8 + (r - 8) * u ** 1.3) * .55, SAR if not f.renk else MK_)
        self.efk.append(fn)

    def parla(self, t, p, r=900, col=SAR, n=9):
        """Patlama: yuvarlak ekrani kaplar, sonra saydamlasir."""
        def fn(dr, q, k):
            u = (q - t) / n
            if 0 <= u < 1.9 and not dr.mono:
                top__(dr, p, r * min(1, .25 + u) ** 1.5, col, min(254, 255 * smooth(1, 1.9, u)))
        self.efk.append(fn)

    def topu(self, f, t0, t1, hed, r=20, kalk=None):
        """Atilan ates topu: arkasinda alev kuyrugu."""
        a = f.pose(t0)["hr"]
        d = math.degrees(math.atan2(hed[1] - a[1], hed[0] - a[0])) - 90
        def fn(dr, t, n):
            if t0 <= t < t1 and not dr.mono:
                p = lerp(a, hed, (t - t0) / (t1 - t0))
                ates(dr, 4, p, d + (4 if n // 2 % 2 else -4), r / 38, f.renk), top__(dr, p, r * .62, SAR if not f.renk else MK_)
        self.efk.append(fn)


def ata(f, t, n=8, y=4, **kw):
    """Iki elini one uzatir."""
    return p_(f, t, n, **{**dict(rh=(70, y - 8, 0), lh=(72, y + 6, 0), lean=8, chest=6, neck=-8), **kw})


def uc_(f, t, n, x, h, **kw):
    """Ayak alevleriyle havada x, h noktasina suzulur."""
    kes(f, t)
    if f.v("air", t) < .5:
        f.k(t, "l", air=0), f.k(t + 6, h=76, lean=14, rh=(-30, -56, 0), lh=(-24, -60, 0))
        f.k(t + 6.5, "l", air=0), f.k(t + 7, "l", air=1), f.k(t + 7, ra=(-24, -74, 0), la=(24, -74, 0), x=f.v("x", t))
    f.k(t + n, **{**dict(x=x, h=h, lean=6, chest=4, neck=-4, pitch=0, ra=(-26, -92, 0), la=(20, -94, 0), rh=(-26, -58, 0), lh=(30, -52, 0)), **kw})
    return t + n


def kur(yf, yd, seed):
    S = Fire({"F": yf, "D": yd}, seed)
    f, d = S.hep
    f.renk, d.renk = None, "mavi"
    return S, f, d


def kalkis():
    """Kullanicinin son karesinden: Fire man arkasini doner. Yanan adamin elleri mavi yanar."""
    S, f, d = kur((-237, 1), (390, -1), 1)
    f.k(0, h=94, lean=0, chest=2, neck=0, rh=(-41, -68, 0), lh=(36, -70, 0), rf=(-274, 0, 0), lf=(-198, 0, 0))
    d.k(0, air=1, h=4, pitch=-90, lean=-2, chest=2, neck=26, ra=(6, -99, 0), la=(-4, -99, 0), rh=(4, -76, 0), lh=(-8, -74, 0))
    UY = 96
    d.gor = lambda t: "mavi" if t >= UY else None
    p_(f, 12, 8, rh=(18, -34, 0), lh=(30, -34, 0), neck=8)
    for q in (22, 32):                                         # ellerini silkeler
        f.k(q, rh=(30, -28, 0), lh=(18, -38, 0)), f.k(q + 5, rh=(18, -38, 0), lh=(30, -28, 0))
    dur_(f, 42, 8)
    don(f, 54, -1), yuru(f, 56, -400, 12, 60)
    for q in (4, 20, 38):
        S.duman(q, 400, .22)
    # el kipirdar, mavi alev alir
    d.k(60, rh=(4, -76, 0)), d.k(66, rh=(18, -70, 0)), d.k(72, rh=(8, -76, 0))
    S.el_ates(d, 78, 190, z=.22)
    S.isik(cift_(UY), (330, -14, 0), .7, MA, 12)
    k = S.kalk(d, 104, "otur")
    dur_(d, k, 8, neck=14), d.k(k + 22, neck=14, rh=(20, -20, 0), lh=(34, -14, 0)), d.k(k + 44, neck=-4, rh=(-22, -52, 0), lh=(30, -46, 0))
    don(f, k + 26, 1), dur_(f, k + 26, 8, lean=-3)
    f.k(k + 50, lean=-3), gard(f, k + 50, 9), gard(d, k + 54, 9)
    S.cek = [(0, dict(x=0, s=1)), (58, dict(x=350, s=1.7)), (k + 24, dict(x=0, s=1))]
    return S.son(k + 76)


def carpisma():
    """Iki alev ortada carpisir; patlama ikisini de geri atar."""
    S, f, d = kur((-400, 1), (390, -1), 2)
    gard(f, 0, 1), gard(d, 0, 1)
    ata(f, 8, 10), ata(d, 10, 10)
    S.sarj(f, 16, 32, 42), S.sarj(d, 18, 34, 42)
    M = lambda t: 0 if t < 44 else 90 * math.sin((t - 44) * .055) * smooth(44, 70, t) - 70 * smooth(110, 134, t)
    B = 142
    uc = lambda t: (M(t), -152, 0)
    S.jet(f, 32, B, uc), S.jet(d, 34, B, uc)
    S.efk.append(lambda dr, t, n: (top__(dr, uc(t), 34 + 8 * smooth(44, B, t) * (n // 2 % 2) + 30 * smooth(100, B, t), SAR), top__(dr, uc(t), 18 + 18 * smooth(100, B, t), BEYAZ)) and None if 40 <= t < B and not dr.mono else None)
    for g, s in ((f, 1), (d, -1)):                             # itise direnirler: ayak yerinde, govde yuklenir
        x = g.v("x", 40)
        ayak(g, 34, 42, x, s, 40)
        g.k(60, lean=20, h=84), g.k(88, lean=12, h=88), g.k(116, lean=24, h=80), g.k(B - 1, lean=24, h=80)
    S.hits.append((B, uc(B), 90, 18, 1)), S.stops.__setitem__(B, 2), S.bw.__setitem__(B, 2)
    S.parla(B + 1, uc(B))
    S.firlat(f, B + 1, -1, 70, 120, 20, 30), S.firlat(d, B + 1, 1, 70, 120, 20, 30)
    a, b = S.kalk(f, B + 40, "otur"), S.kalk(d, B + 46, "takla")
    gard(f, a, 6), gard(d, b, 6)
    S.cek = [(0, dict(x=0, s=1)), (B + 34, dict(max=1.15))]
    return S.son(max(a, b) + 14)


def yakin():
    """Alevli yumruklar."""
    S, f, d = kur((-330, 1), (330, -1), 3)
    gard(f, 0, 1), gard(d, 0, 1)
    S.el_ates(f, 4, 330), S.el_ates(d, 8, 330)
    kos(f, 14, -66, 5, 62), kos(d, 14, 66, 5, 62)
    t = dovus(S, 28, [(f, d, "kros", "blok", 14), (d, f, "jab", "egil", 15, dict(bos=1)), (f, d, "karin", "karin", 14), (f, d, "dirsek", "yuz", 14), (d, f, "itme", "karin", 18), (d, f, "kros", "yuz", 15, dict(it=60))])
    gard(f, t + 14, 7), gard(d, t + 13, 7)
    # ates topu: mavi atar, Fire man altindan kayip yaklasir
    A = t + 30
    p_(d, A, 8, rh=(-34, -14, 0), lean=-6), d.k(A + 13, "hit", rh=(74, -4, 0)), d.k(A + 13, lean=14)
    x = f.v("x", A)
    s = 1 if x > d.v("x", A) else -1
    S.topu(d, A + 13, A + 34, (x + s * 420, -150, 0))
    f.k(A + 16, h=91), f.k(A + 22, h=60, lean=38, chest=22, neck=-10), f.k(A + 30, h=60)
    gard(f, A + 34, 7), gard(d, A + 26, 8)
    e = kos(f, A + 42, d.v("x", A + 40) + s * 130, 5, 62)
    t = dovus(S, e - 4, [(f, d, "kroki", "yuz", 14), (d, f, "diz", "karin", 15), (d, f, "tersel", "egil", 15, dict(bos=1)), (f, d, "karin2", "karin", 13), (f, d, "yuksek", "yuz", 17), (f, d, "aparkat", (170, 220, 26), 16, dict(agir=1, bw=2))])
    S.isik(t, add(d.pose(t)["head"], (0, 0, 0)), .9, (0xFF, 0x90, 0x10), 12)
    gard(f, t + 16, 8)
    S.cek = [(0, dict(max=1.35)), (24, dict(max=1.5)), (A - 4, dict(max=1.25)), (e - 8, dict(max=1.5)), (t - 3, dict(max=1.15))]
    return S.son(t + 54)


def gokte():
    """Mavi adam ayaklarindan alevle yukselir; dovus havada surer. Fire man yere cakilir."""
    S, f, d = kur((-240, 1), (240, -1), 4)
    d.k(0, h=48, rf=(300, 0, 0), lf=(208, 0, 0), lean=20, chest=14, neck=14, rh=(-4, -70, 0), lh=(26, -58, 0)), gard(f, 0, 1)
    dogrul(d, 8, 16), d.k(34, neck=-20)
    S.ayak_ates(d, 34, 400), S.ayak_ates(f, 60, 256)
    uc_(d, 32, 40, 220, 330), f.k(44, neck=-14), uc_(f, 58, 38, -220, 330)
    don(f, 58, 1)
    f.k(104, h=322), d.k(104, h=338)
    # birbirine ates topu: ikisi de yana suzulur
    p_(f, 100, 7, rh=(-34, -14, 0)), f.k(112, "hit", rh=(74, -4, 0)), S.topu(f, 112, 130, (560, -390, 0)), f.k(122, rh=(20, -20, 0), lh=(44, -10, 0))
    d.k(112, x=220), d.k(126, x=200, h=232, lean=18), d.k(140, x=170, h=250, lean=6)
    p_(d, 130, 7, rh=(-34, -14, 0)), d.k(142, "hit", rh=(74, 10, 0)), S.topu(d, 142, 160, (-560, -470, 0)), d.k(152, rh=(18, -22, 0), lh=(44, -10, 0))
    f.k(142, x=-220, h=322), f.k(156, x=-190, h=232, lean=18), f.k(168, x=-160, h=262, lean=6)
    # ortada bulusurlar
    f.k(170, rh=(20, -20, 0)), d.k(170, x=160, h=270), f.k(184, x=-52, h=280, lean=14), d.k(184, x=52, h=280, lean=14)

    def hv(a, b, t, el, hed):
        o, s = "lh" if el == "rh" else "rh", 1 if b.v("x", t) > a.v("x", t) else -1
        a.k(t - 6, **{el: (-28, -18, 0), o: (34, -24, 0)}, lean=-2), a.k(t, "hit", **{el: (76, 2, 0)}), a.k(t, lean=18, **{o: (6, -40, 0)}), a.k(t + 9, lean=6, rh=(18, -22, 0), lh=(44, -10, 0))
        p = add(b.pose(t)["head" if hed == "yuz" else "belly"], (-s * 20, 0, 0))
        a.touch(t, t + 1, el, lambda z: p, 3), carp(S, t, p, 64, 7, s, stop=1)
        if hed == "yuz":
            b.k(t, neck=-4), b.k(t + 3, neck=-34, lean=-10), b.k(t + 12, neck=-4, lean=6)
        else:
            b.k(t, lean=6, chest=4), b.k(t + 3, lean=30, chest=24, neck=16), b.k(t + 12, lean=6, chest=4, neck=-4)
    S.el_ates(f, 176, 262), S.el_ates(d, 176, 280)
    q = 192
    for a, b, el, h_ in ((f, d, "rh", "yuz"), (d, f, "rh", "karin"), (f, d, "lh", "karin"), (d, f, "lh", "yuz")):
        hv(a, b, q, el, h_)
        q += 16
    # topuk: Fire man duser
    Z = cift_(q + 4)
    d.k(Z - 9, ra=(-26, -92, 0)), d.k(Z - 4, ra=(50, 66, 0), lean=-14, h=304), d.k(Z, "hit", ra=(82, -20, 0)), d.k(Z, lean=20, h=296), d.k(Z + 8, ra=(-20, -92, 0), lean=6)
    p = add(f.pose(Z)["head"], (4, -20, 0))
    d.touch(Z, Z + 1, "rf", lambda t: p, 3), carp(S, Z, p, 120, 14, -1, bw=2, stop=3)
    kes(f, Z)
    G = cift_(Z + 12)
    f.k(Z + 4, h=250, neck=24, ra=(40, -70, 0), la=(50, -60, 0), rh=(40, 50, 0), lh=(50, 40, 0)), f.k(G, "l", h=13, pitch=-86, x=-90, lean=2)
    f.k(G + 4, h=26, pitch=-94), f.k(G + 9, h=9, pitch=-90, chest=3, neck=8, ra=(4, -99, 0), la=(20, -88, 0), rh=(6, 73, 0), lh=(-10, -72, 0))
    carp(S, G, (-90, 0), 170, 20, -1, stop=3), S.duman(G, -90, .8), S.duman(G + 5, -190, .4), S.duman(G + 5, 10, .4)
    d.k(G + 40, x=200, h=330, neck=16, rh=(-22, -56, 0), lh=(28, -52, 0))
    S.cek = [(0, dict(x=0, s=1)), (180, dict(x=0, s=1.5, y=-330, zy=0, cizgisiz=1)), (Z + 1.5, dict(x=0, s=1))]
    return S.son(G + 48)


def son_ates():
    """Mavi dev top; Fire man yerden kalkar, alevi yarar ve son yumruk."""
    S, f, d = kur((-90, 1), (200, -1), 5)
    f.k(0, air=1, h=9, pitch=-90, lean=2, chest=3, neck=8, ra=(4, -99, 0), la=(20, -88, 0), rh=(6, 73, 0), lh=(-10, -72, 0))
    d.k(0, air=1, h=330, ra=(-26, -92, 0), la=(20, -94, 0), rh=(-22, -56, 0), lh=(28, -52, 0), neck=16)
    S.ayak_ates(d, -10, 262)
    # d ellerini kaldirir: buyuk top
    p_(d, 10, 14, rh=(6, 76, 0), lh=(18, 74, 0), neck=-10)
    T = lambda t: add(lerp(d.pose(t)["hr"], d.pose(t)["hl"], .5), (0, -20 - 78 * smooth(22, 96, t), 0))
    AT = 112

    def dev(dr, t, n):
        if 22 <= t < AT and not dr.mono:
            r = 12 + 80 * smooth(22, 96, t)
            for c, w in ((MV, 1), (MA, .74), (MK_, .42)):
                top__(dr, T(t), r * w * (1.03 if n // 2 % 2 else 1), c)
    S.efk.append(dev)
    # Fire man dizinin ustunde kalkar, elleri yanar
    kes(f, 24)
    k = S.kalk(f, 26, "otur")
    f.k(k, neck=-22), f.k(k + 1, **DUR[0])
    S.el_ates(f, k - 6, 250, z=.26)
    f.k(k + 14, neck=-22, rh=(-24, -50, 0), lh=(28, -48, 0), lean=-4)
    p_(f, k + 18, 12, rh=(40, 50, 0), lh=(48, 46, 0), lean=-6, neck=-20), ayak(f, k + 18, k + 28, f.v("x", k), 1, 40)
    S.sarj(f, k + 28, AT + 2, 40)
    # d topu indirir: dev isin; Fire man karsilar
    d.k(AT - 8, rh=(-10, 74, 0), lh=(2, 76, 0), lean=-8), d.k(AT, "hit", rh=(62, -44, 0), lh=(68, -36, 0)), d.k(AT, lean=18)
    B = 196
    r0 = lambda t: lerp(f.pose(t)["hr"], f.pose(t)["hl"], .5)
    or_ = lambda t: lerp(r0(t), lerp(d.pose(t)["hr"], d.pose(t)["hl"], .5), .5 - .3 * smooth(AT + 8, AT + 44, t) + .55 * smooth(AT + 50, B - 4, t))
    S.jet(d, AT, B, or_), S.jet(f, AT + 2, B, or_)
    S.efk.append(lambda dr, t, n: (top__(dr, or_(t), 38 + 6 * (n // 2 % 2), SAR), top__(dr, or_(t), 21, BEYAZ)) and None if AT + 6 <= t < B and not dr.mono else None)
    f.k(AT + 6, h=92), f.k(AT + 40, h=70, lean=6, neck=-10), f.k(AT + 52, h=70, lean=6), f.k(B - 10, h=94, lean=-4)
    # patlama; dumandan firlar
    S.hits.append((B, or_(B), 90, 16, 1)), S.stops.__setitem__(B, 2), S.bw.__setitem__(B, 2), S.parla(B + 1, or_(B))
    kes(d, B), d.k(B + 6, x=240, h=410, lean=-16, neck=-10, rh=(30, 20, 0), lh=(40, 14, 0)), d.k(B + 24, h=400, lean=0, neck=4)
    S.ayak_ates(f, B + 6, 262, .46)
    V = cift_(B + 34)
    kes(f, B), f.k(B + 8, h=62, lean=26, rh=(-30, -50, 0), lh=(-24, -54, 0)), f.k(B + 8.5, "l", air=0), f.k(B + 9, "l", air=1), f.k(B + 9, ra=(-24, -62, 0), la=(24, -62, 0), x=f.v("x", B))
    f.k(B + 22, rh=(-36, -16, 0), lh=(40, -20, 0), lean=24, ra=(-40, -86, 0), la=(-10, -96, 0))
    f.k(V, "hit", x=d.v("x", V) - 104, h=392, rh=(77, 8, 0)), f.k(V, lean=22, chest=8, neck=-12)
    p = add(d.pose(V)["head"], (-20, 4, 0))
    f.touch(V, V + 5, "rh", lambda t: p, 3)
    carp(S, V, p, 200, 24, 1, bw=5, stop=4), S.isik(V, p, 1.5, (0xFF, 0x80, 0x10), 14)
    kes(d, V)
    G = cift_(V + 22)
    d.k(V + 5, pitch=-40, neck=-20, lean=-10, rh=(50, 40, 0), lh=(56, 30, 0), ra=(44, -74, 0), la=(56, -62, 0)), d.k(V + 5, h=404, x=250), d.k(G, "l", h=13, x=390, pitch=-88)
    d.k(G + 4, h=24), d.k(G + 9, h=5, pitch=-90, lean=-2, chest=2, neck=20, ra=(6, -99, 0), la=(-4, -99, 0), rh=(4, -76, 0), lh=(-8, -74, 0))
    d.gor = lambda t: "mavi" if t < G + 24 else None
    carp(S, G, (390, 0), 170, 18, 1, stop=3), S.duman(G, 390, .8), S.duman(G + 6, 470, .4)
    S.ayak_ates(f, 262, G + 66, .4)
    f.k(V + 16, rh=(60, -20, 0), lean=8), f.k(V + 30, rh=(-20, -60, 0), lh=(24, -60, 0), lean=2, chest=2, neck=14, ra=(-26, -92, 0), la=(20, -94, 0), x=140, h=390)
    f.k(G + 60, h=97, x=130), in_(f, G + 60, 130, 1, 92), dur_(f, G + 68, 8, neck=8)
    S.cek = [(0, dict(x=0, s=1)), (V - 10, dict(x=170, s=1.4, y=-440, zy=0, cizgisiz=1)), (V + 3, dict(x=140, s=1))]
    return S.son(G + 90)


def el_():
    """Fire man elini uzatir. Ikisi yan yana durur."""
    S = Fire({"F": (130, 1), "D": (390, -1), "G": (640, -1)}, 6)
    f, d, g_ = S.hep
    f.renk, d.renk, g_.renk = None, "mavi", None
    dur_(f, 0, 1), f.k(0, neck=8)
    d.k(0, air=1, h=5, pitch=-90, lean=-2, chest=2, neck=20, ra=(6, -99, 0), la=(-4, -99, 0), rh=(4, -76, 0), lh=(-8, -74, 0))
    MAV = [9999]
    d.gor = lambda t: "mavi" if t >= MAV[0] else None
    yuru(f, 8, 208, 12, 60)
    d.k(26, neck=20), kes(d, 28)
    d.k(40, pitch=-24, h=16, lean=14, chest=16, neck=10, rh=(-34, -44, 0), lh=(24, -40, 0), ra=(60, -20, 0), la=(66, -10, 0)), d.k(28, ra=(6, -99, 0))
    p_(f, 44, 14, lh=(66, -44, 0), lean=16, h=92)
    d.k(66, neck=-14), d.k(82, neck=-14)
    p_(d, 80, 12, rh=(60, 10, 0))
    G = 94
    e = lambda t: f.pose(t)["hl"]
    d.touch(G, G + 40, "rh", e, 4)
    S.isik(G, e(G), .4, SAR, 12)
    x = d.v("x", G)
    d.k(G + 6, "l", air=1), d.k(G + 7, "l", air=0), d.k(G, rf=(x - 34, 0, 0), lf=(x - 58, 0, 0))
    d.k(G + 8, h=18, pitch=-20), d.k(G + 18, h=54, pitch=0, lean=34, chest=16), d.k(G + 32, h=97, lean=2, chest=1, neck=1, x=x - 30), d.step("rf", G + 24, G + 34, x - 6, lift=8)
    f.k(G + 8, lean=18, lh=(66, -44, 0)), f.k(G + 32, lean=0, h=97, lh=(58, -18, 0)), f.k(G + 40, lh=(58, -18, 0)), f.k(G + 50, lh=(17, -68, 0))
    d.k(G + 50, rh=(-12, -70, 0), lh=(18, -66, 0))
    MAV[0] = G + 60
    S.el_ates(d, G + 58, 9999), S.el_ates(f, G + 66, 9999)
    d.k(G + 58, rh=(-12, -70, 0), lh=(18, -66, 0), neck=1), d.k(G + 72, rh=(16, -20, 0), lh=(36, -16, 0), neck=14), d.k(G + 96, neck=14), d.k(G + 106, neck=-4)
    # ikisi de ayni yone doner: yukaridan yeni golgeler (acik uc)
    N = G + 116
    S.gizli.append((g_, 0, N + 14))
    g_.gor = lambda t: None
    g_.k(N + 14, "l", air=1, h=800), g_.k(N + 14, ra=(-37, -90, 0), la=(37, -90, 0), rh=(-70, 26, 0), lh=(70, 26, 0), lean=0, chest=0, neck=0)
    g_.k(N + 48, "l", h=92), in_(g_, N + 48, 640, -1, 92), dur_(g_, N + 60, 10)
    carp(S, N + 48, (640, 0), 60, 9, stop=0), S.duman(N + 48, 640, .5), g_.k(N + 42, rh=(-70, 26, 0), lh=(70, 26, 0), ra=(-37, -90, 0), la=(37, -90, 0), lean=0, chest=0, neck=0)
    for g in (f, d):
        kes(g, N)
    don(d, N + 4, 1), dur_(d, N + 4, 8), d.k(N + 24, neck=-18), f.k(N + 10, neck=0), f.k(N + 24, neck=-18)
    gard(f, N + 44, 9), gard(d, N + 46, 9), f.k(N + 62, neck=-4), d.k(N + 64, neck=-4)
    S.cek = [(0, dict(x=250, s=1.5)), (N - 4, dict(x=200, s=1))]
    return S.son(N + 104)


TUM = ["kalkis", "carpisma", "yakin", "gokte", "son_ates", "el_"]


def derle_f(sahneler, cikti, kaynak=1):
    from multiprocessing import Pool
    with Pool() as p:
        L = p.map(an._yap, [(m, "fire") for m in sahneler], chunksize=1)
    a = an.Animation(1080, 720, copy.deepcopy(KF.figures), [], 20, [(b"\x02\0\0\0\xff", "siyah")])
    mv = copy.deepcopy(KF.figures[0])
    mv.name = "mavi adam"
    for s in mv.segments:
        if s.x24 and s.x24 != b"\0\0\0\0":
            s.x24 = bytes(MA) + s.x24[3:]
    a.figures.append(mv)                                       # tip 6
    n0 = len(a.figures)
    a.figures += list(an.PAKET)
    if kaynak:
        a.frames = [copy.deepcopy(f) for f in KF.frames for _ in (0, 1)]
    for m, (fr, h) in zip(sahneler, L):
        if not fr:
            print("HATA", m, h)
            continue
        print(f"{m}: {len(a.frames) + 1}-{len(a.frames) + len(fr)} ({len(a.frames) / 20:.1f}. sn, {len(fr) / 20:.1f} sn)", h if an.DENET else "")
        for f in fr:
            f.background = {2: 1, 3: 0}[f.background]
            for o in f.instances:
                if isinstance(o.type_index, str):
                    o.type_index = int(o.type_index[2:])
                elif o.type_index > 1:
                    o.type_index += n0
        a.frames += fr
    kul = {o.type_index for f in a.frames for o in f.instances}
    kal = [i for i in range(len(a.figures)) if i + 2 in kul]
    yeni = {i + 2: n + 2 for n, i in enumerate(kal)}
    for f in a.frames:
        for o in f.instances:
            if o.type_index > 1:
                o.type_index = yeni[o.type_index]
    a.figures = [a.figures[i] for i in kal]
    a.save_piv(cikti)
    assert an.Animation.load_piv(cikti).to_bytes() == a.to_bytes()
    print(cikti, len(a.frames), "kare", len(a.frames) / 20, "sn", len(kal), "figur")


if __name__ == "__main__":
    derle_f(sys.argv[2:] or TUM, sys.argv[1] if len(sys.argv) > 1 else "cikti/Fire_man.piv", not os.environ.get("KAYNAKSIZ"))
