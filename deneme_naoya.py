"""
MKR vs I.G – deneme, 4. bolum: NAOYA (deneme.py bunu son darbenin arkasina ekler).

Naoya kare kare atlayarak gelir -> yerdeki I.G'yi tekmeyle havaya firlatir -> sakin sakin yurur, dusen I.G'ye
eliyle dokunur -> I.G sapsal pozda cam olur, bir an havada asili kalir -> duser, sallanir.
Cam sahnesi bilerek sade ve komik: flas, isin, buyuk kamera hareketi yok (kullanici istegi).
Zaman t: bu bolumun yerel karesi. Butun koordinatlar dunya koordinati.
"""
import math
import random

import deneme as D
import deneme_seri as Q
import deneme_son as Z
from pivot_format import Frame

# renkler kullanicinin attigi resimden
HAIR, HAIR_D = (0xB6, 0xB2, 0x5C), (0x86, 0x82, 0x3C)
SKIN, KIM, KIM_L = (0xF3, 0xD3, 0xB8), (0x22, 0x30, 0x42), (0x46, 0x58, 0x6E)          # ten, lacivert kimono
SHIRT, HAK, HAK_D, LINE = (0xF2, 0xF2, 0xF4), (0xBE, 0xC0, 0xCC), (0x8C, 0x8F, 0xA2), (0x2A, 0x2A, 0x32)
N_COL = KIM
GLASS, GLASS_E, GLASS_D = (0xD6, 0xEF, 0xFA), (0x4A, 0xA6, 0xCC), (0x8C, 0xC8, 0xE2)
WHITE, BLACK = (255, 255, 255), (0, 0, 0)
G, sm, lerp = 265.0, Q.smooth, Q.lerp

IN, KICK, TOUCH, FALL, LAND, END = 7, 21, 44, 55, 58, 88
CUT1, CUT2 = TOUCH - 1, LAND + 15                         # sabit cekimler arasi kesmeler


def ig_end(O):
    t, d = Q.T0 + Z.END, Q.drift(110)
    st = {n: O.v(n, t) for n in O.ch}
    for n in ("x", "f1x", "f2x"):
        st[n] += d
    return st


def scene():
    O, K = Q.scene()
    T = Q.T0 + Z.END
    # ---- MKR: Naoya'yi gorunce dikilir, yarim adim geri cekilir
    K.k(T + IN + 1, x=153, y=178, lean=3, chest=5, neck=4)
    K.k(T + IN + 4, x=161, y=182, lean=-9, chest=-2, neck=-2)                # irkilir
    K.step("f1", T + IN + 1, T + IN + 5, 202, lift=6)
    K.k(T + IN + 9, x=161, y=176, lean=-3, chest=2, neck=3)
    K.k(T + KICK, x=161, y=176, lean=-2, chest=3, neck=5)
    K.k(T + KICK + 5, x=163, y=177, lean=-8, chest=-4, neck=-16)             # basiyla I.G'yi izler
    K.k(T + KICK + 13, x=163, y=177, lean=-9, chest=-5, neck=-20)
    K.k(T + TOUCH, x=162, y=176, lean=-3, chest=1, neck=-4)
    K.k(T + CUT2, x=162, y=176, lean=-3, chest=2, neck=2)
    K.k(T + CUT2 + 3, x=163, y=177, lean=-5, chest=1, neck=-2)
    K.k(T + CUT2 + 8, x=155, y=178, lean=11, chest=10, neck=4)               # one egilip cama bakar
    K.k(T + END, x=155, y=178, lean=12, chest=10, neck=5)

    # ---- I.G: sirtindan tekme, donerek yukselir
    I = D.Fig(1)
    st = ig_end(O)
    I.k(0, **st)
    I.k(KICK, **st)
    x0, y0 = st["x"], st["y"]
    ap = KICK + 13.0
    for j in range(1, 2 * (TOUCH - KICK) + 1):
        t = KICK + j * 0.5
        u = (t - KICK) / (TOUCH - KICK)
        x = x0 + 150 * (1 - (1 - u) ** 1.5)
        y = 14 + (y0 - 14) * ((t - ap) / (ap - KICK)) ** 2 * (1 if t < ap else 0.97)
        th = -90 + 98 * (1 - (1 - u) ** 1.7)                       # govde saat yonunde doner
        k = min(1.0, (t - KICK) / 3.0)
        I.k(t, x=x, y=y, lean=th, chest=16 * k, neck=14 - 30 * k)
        g = sm(TOUCH - 7, TOUCH, t)                                  # sapsal poz: kollar kaktus, bacaklar ayrik
        for f, lag, L, sp in (("f1", 34, 90, 4), ("f2", 8, 74, 20)):   # bacaklar donuste geride kalir
            a = math.radians(th - lag * k)
            p = (x - math.sin(a) * (94 - (94 - L) * k) + sp * k * math.cos(a),
                 y + math.cos(a) * (94 - (94 - L) * k) + sp * k * math.sin(a))
            I.k(t, **{f: lerp(p, (x + (-46 if f == "f1" else 50), y + (74 if f == "f1" else 62)), g)})
        w = 26 * math.sin((t - KICK) * 1.0) * sm(KICK + 6, KICK + 10, t) * (1 - g)      # havada kol cirpar
        mixv = lambda a, b: a + (b - a) * g
        I.k(t, u1=mixv(th + 90 + 48 * k + w, 196), b1=mixv(18 + 22 * k, -78),
            u2=mixv(th + 90 - 62 * k - w, -14), b2=mixv(14 + 30 * k, 80))

    # ---- NAOYA
    N = D.Fig(1)
    k = N.k
    # kare kare atlama pozlari (bu anlar arasi cizilmez)
    k(IN, x=-585, y=176, lean=36, chest=10, neck=-22, f1=(-638, 236), f2=(-538, 232), u1=30, b1=95, u2=150, b2=88)
    k(IN + 2, x=-502, y=178, lean=36, chest=10, neck=-22, f1=(-458, 236), f2=(-558, 238), u1=150, b1=88, u2=30, b2=95)
    # durur: yerdeki I.G'ye yukaridan bakar, bir eli belinde
    k(IN + 4, x=-424, y=182, lean=-7, chest=2, neck=8, f1=(-460, G), f2=(-398, G), u1=112, b1=70, u2=96, b2=26)
    k(IN + 7, x=-425, y=176, lean=0, chest=5, neck=14, u1=128, b1=84, u2=92, b2=14)
    k(IN + 9, x=-424, y=177, lean=2, chest=6, neck=16, f1=(-460, G), f2=(-398, G), u1=128, b1=84, u2=92, b2=14)
    # tekme: geriye acilir, alttan yukari savrulur
    k(KICK - 3, x=-414, y=183, lean=17, chest=7, neck=2, f1=(-486, 228), u1=40, b1=60, u2=140, b2=40)
    k(KICK, x=-396, y=181, lean=-3, chest=2, neck=8, u1=70, b1=60, u2=120, b2=40)
    k(KICK, "hit", f1=(-342, 262))
    k(KICK + 2, x=-392, y=178, lean=-17, chest=-4, neck=10, f1=(-308, 200), u1=140, b1=30, u2=60, b2=30)
    k(KICK + 4, x=-391, y=177, lean=-25, chest=-6, neck=8, f1=(-311, 128), f2=(-398, G), u1=158, b1=24, u2=38, b2=34)
    k(KICK + 6, x=-386, y=179, lean=-16, chest=-4, neck=-4, f1=(-304, 176), u1=140, b1=40, u2=56, b2=50)
    k(KICK + 9, x=-366, y=177, lean=0, chest=3, neck=-14, f1=(-338, G), f2=(-398, G), u1=128, b1=84, u2=96, b2=24)
    # bir eli belinde, yukari bakarak iki sakin adim
    N.step("f2", KICK + 9, KICK + 15, -272, lift=7)
    k(KICK + 13, x=-332, y=175, lean=3, chest=3, neck=-16, u1=128, b1=84, u2=104, b2=22)
    N.step("f1", KICK + 14, KICK + 20, -318, lift=7)
    k(KICK + 18, x=-298, y=175, lean=2, chest=3, neck=-10, u1=128, b1=84, u2=92, b2=30)
    return O, K, I, N


# ------------------------------------------------------------------ cam kare
class Pane:
    """I.G'nin dokunuldugu andaki pozu, duz bir camin icinde."""

    def __init__(self, I):
        self.J = I.joints(TOUCH)
        h = I.head(TOUCH)
        xs = [p[0] for p in self.J.values()] + [h[0] - 20, h[0] + 20]
        ys = [p[1] for p in self.J.values()] + [h[1] - 20, h[1] + 20]
        self.c = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
        self.w, self.h = max(xs) - min(xs) + 40, max(ys) - min(ys) + 40
        self.head = h

    def pose(self, t):
        """merkez x, y, yatay daralma acisi, yatiklik"""
        x, y = self.c
        phi = 13.0                                            # hafif yan: camin kalinligi gorunsun
        W, H = self.w / 2 * math.cos(math.radians(phi)), self.h / 2
        if t < LAND:
            f = min(1.0, max(0.0, (t - FALL) / (LAND - FALL))) ** 2
            return x, y + (268 - H - y) * f, phi, 0.0
        b = t - LAND                                          # alt kosesinin ustunde bir o yana bir bu yana sallanir
        roll = 12 * math.exp(-b / 8.0) * math.sin(b * 0.72)
        a = math.radians(roll)
        sg = 1 if roll >= 0 else -1
        px, py = x + sg * W, 268
        return px - sg * W * math.cos(a) + H * math.sin(a), py - sg * W * math.sin(a) - H * math.cos(a), phi, roll

    def at(self, t, p, z=0.0):
        x, y, phi, roll = self.pose(t)
        c, q = math.cos(math.radians(phi)), math.sin(math.radians(phi))
        a = math.radians(roll)
        u, v = p[0] * c + z * q, p[1]
        return (x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a), 0.0)

    def draw(self, dr, t, inv=False, grow=1.0):
        W, H = self.w / 2 * grow, self.h / 2 * grow
        A = lambda x, y, z=0.0: self.at(t, (x, y), z)
        fill, edge, col = (BLACK, WHITE, WHITE) if inv else (GLASS, GLASS_E, D.IG_COL)
        # kalinlik: arka yuz
        back = [A(-W, -H, 11), A(W, -H, 11), A(W, H, 11), A(-W, H, 11)]
        for a, b in zip(back, back[1:] + back[:1]):
            dr.seg(a, b, 4, edge if inv else GLASS_D)
        n = int(2 * W / 7) + 1
        for i in range(n):                                    # cam yuzeyi: ust uste binen dikey seritler
            x = -W + 4 + (2 * W - 8) * i / (n - 1)
            dr.seg(A(x, -H + 4), A(x, H - 4), 10, fill)
        T = lambda p: A(p[0] - self.c[0], p[1] - self.c[1])
        J = {k: T(p) for k, p in self.J.items()}
        for a, b in ((0, 1), (1, 2), (2, 5), (5, 7), (2, 6), (6, 8), (0, 9), (9, 11), (0, 10), (10, 12), (2, 3)):
            dr.seg(J[a], J[b], 14, col)
        dr.dot(T(self.head), 40, col)
        if not inv:                                           # capraz parlama
            for x0, w, tr in ((-0.5, 13, 110), (-0.2, 5, 110)):
                x1, x2 = x0 * W + 0.24 * H, x0 * W - 0.24 * H
                lim = W - 12
                dr.seg(A(max(-lim, min(lim, x1)), -H + 12), A(max(-lim, min(lim, x2)), H - 12), w, WHITE, tr)
        F = [A(-W, -H), A(W, -H), A(W, H), A(-W, H)]
        for a, b in zip(F, F[1:] + F[:1]):
            dr.seg(a, b, 6, edge)
        if not inv:
            for a, b in zip(F, F[1:] + F[:1]):
                dr.seg(a, b, 2, WHITE)


# ------------------------------------------------------------------ Naoya'nin havadaki ve son pozlari
def naoya_air(N, P):
    """Elle dokunma ve camin dususunu izleme (ayaklar yerde)."""
    k = N.k
    e = P.at(TOUCH, (-P.w / 2, 0))
    k(TOUCH - 5, x=-289, y=176, lean=1, chest=3, neck=-3, u1=128, b1=84)
    tip = (e[0] - 7, N.spine(TOUCH - 5)[2][1] + 4)
    k(TOUCH - 3, u2=70, b2=104)                               # el hazir
    k(TOUCH, x=-284, y=176, lean=5, chest=4, neck=-2, u1=128, b1=84)
    N.reach(TOUCH, "2", tip, "hit")
    k(TOUCH + 5, x=-284, y=176, lean=5, chest=4, neck=-2)
    N.reach(TOUCH + 5, "2", tip)
    k(FALL - 1, x=-287, y=176, lean=1, chest=3, neck=0, u2=60, b2=96)
    k(LAND + 1, x=-287, y=176, lean=1, chest=4, neck=6, u2=66, b2=96)
    k(LAND + 3, x=-290, y=179, lean=-5, chest=1, neck=10, u1=128, b1=84)         # tonk: hafif irkilir
    k(LAND + 11, x=-288, y=175, lean=1, chest=3, neck=6, u1=128, b1=84, u2=96, b2=22)
    k(END, x=-288, y=175, lean=1, chest=3, neck=5, u1=128, b1=84, u2=96, b2=20)


def fix_wrap(N):
    """Aci anahtarlari en yakin tura alinir (kol ters yonden donmesin)."""
    for n in ("u1", "u2"):
        L = sorted(N.ch[n])
        out = [L[0]]
        for t, v, kd in L[1:]:
            out.append((t, out[-1][1] + (v - out[-1][1] + 180) % 360 - 180, kd))
        N.ch[n] = out


# ------------------------------------------------------------------ cizim
def person(dr, F, t, col, tr=0, hair=False, part=None):
    """part: None butun, 'alt' yalniz bacaklar ve kusak, 'ust' belden yukarisi."""
    J = F.joints(t)
    h = F.head(t)
    z = lambda p, d=0.0: (p[0], p[1], d)
    if tr:
        for a, b in ((0, 1), (1, 2), (2, 5), (5, 7), (2, 6), (6, 8), (0, 9), (9, 11), (0, 10), (10, 12)):
            dr.seg(z(J[a]), z(J[b]), 14, col, tr)
        dr.dot(z(h), 40, col, tr)
        return
    if not hair:
        for a, b in ((2, 5), (5, 7), (0, 9), (9, 11), (0, 1), (1, 2), (0, 10), (10, 12), (2, 3), (2, 6), (6, 8)):
            dr.seg(z(J[a]), z(J[b]), 14, col)
        dr.dot(z(h), 40, col)
        return
    mix = lambda a, b, u: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
    mid = lambda a, b, u: z(mix(J[a], J[b], u))
    ax = (J[4][0] - J[3][0], J[4][1] - J[3][1])
    L = math.hypot(*ax)
    up = (-ax[0] / L, -ax[1] / L)
    fw = (-up[1] * F.face, up[0] * F.face)
    q = lambda x, y: z((h[0] + fw[0] * x + up[0] * y, h[1] + fw[1] * x + up[1] * y))
    tx, ty = J[2][0] - J[0][0], J[2][1] - J[0][1]             # govde ekseni ve on yonu
    tl = math.hypot(tx, ty)
    tf = (-ty / tl * F.face, tx / tl * F.face)
    pv = F.spine(t - 1.4)
    clip = lambda v, m: max(-m, min(m, v))
    dragx, dragy = clip((pv[0][0] - J[0][0]) * .55, 13), clip((pv[0][1] - J[0][1]) * .45, 9)       # etek gecikmesi
    ph = F.head(t - 1.4)
    hdx, hdy = clip((ph[0] - h[0]) * .4, 7), clip((ph[1] - h[1]) * .4, 7)                          # sac gecikmesi
    JP = F.joints(t - 1.2)
    front = lambda p, d: z((p[0] + tf[0] * d, p[1] + tf[1] * d))

    def cloth(parts, c, rim=2.4):                             # ince koyu kenar, sonra kumas
        for r, cc in ((rim, LINE), (0, c)):
            for p, k, w, wb in parts:
                dr.seg(p, k, w, cc, wb=wb, parts=4 if wb != w else 1, rim=r)

    def arm(e, k):
        """beyaz manset + el, ustunde asagi sarkan genis kimono kolu"""
        cloth([(mid(e, k, .5), mid(e, k, .84), 12, 12)], SHIRT)
        dr.dot(z(J[k]), 12, LINE, rim=2.4)
        dr.dot(z(J[k]), 12, SKIN)
        parts = [(z(J[2]), z(J[e]), 16, 17), (z(J[e]), mid(e, k, .5), 17, 17)]
        for m in range(7):                                    # kolun sarkan kumasi
            u = m / 6.0
            p = mix(J[2], J[e], .45 + .55 * u * 2) if u <= .5 else mix(J[e], J[k], .56 * (u - .5) * 2)
            sx, sy = clip((JP[k][0] - J[k][0]) * .45 * u, 12), clip((JP[k][1] - J[k][1]) * .35 * u, 9)
            parts.append((z(p), z((p[0] + sx, p[1] + 5 + 19 * u + sy)), 9, 9))
        cloth(parts, KIM)
        dr.seg(mid(2, e, .55), z((J[e][0], J[e][1] + 7)), 1.6, KIM_L)

    def hakama():
        """iki bacagi saran, asagi genisleyen pileli etek; bacaklar acilinca ortasi kisalir"""
        legs = [(J[9], J[11]), (J[10], J[12])]
        gap = math.dist(J[11], J[12])
        hems = []
        for kn, ft in legs:
            hems.append((kn, mix(kn, ft, .76)))
        path = []
        for m in range(7):
            u = m / 6.0
            short = 1 - 0.55 * math.sin(math.pi * u) * max(0.0, min(1.0, (gap - 55) / 70))
            kn, hm = mix(hems[0][0], hems[1][0], u), mix(hems[0][1], hems[1][1], u)
            e = mix(kn, hm, max(short, .5))
            path.append((kn, (e[0] + dragx, min(e[1] + dragy * .6, 255))))
        for kn, ft in legs:                                   # etegin altindan az gorunen beyaz corap ve sandalet
            n = math.dist(kn, ft) or 1
            d = ((ft[0] - kn[0]) / n, (ft[1] - kn[1]) / n)
            toe = (F.face, 0.0) if ft[1] > 262 else (d[1] * F.face, -d[0] * F.face)
            tip = (ft[0] + 11 * toe[0], ft[1] + 11 * toe[1])
            sole = (-toe[1] * F.face, toe[0] * F.face)
            dr.seg(z((ft[0] - 4 * toe[0] + 5 * sole[0], ft[1] - 4 * toe[1] + 5 * sole[1])), z((tip[0] + 5 * sole[0], tip[1] + 5 * sole[1])), 4, LINE)
            cloth([(z(mix(kn, ft, .8)), z(ft), 9, 9), (z(ft), z(tip), 9, 8)], SHIRT, 2.0)
        cloth([w for kn, hm in path for w in ((z(J[0]), z(kn), 19, 20), (z(kn), z(hm), 20, 23))], HAK)
        for m in (0, 1, 3, 5, 6):                             # pileler
            kn, hm = path[m]
            o = (m - 3) * 1.6
            dr.seg(z((J[0][0] + o * .5, J[0][1] + 5)), z((kn[0] + o, kn[1])), 1.7, HAK_D)
            dr.seg(z((kn[0] + o, kn[1])), z((hm[0] + o, hm[1] + 5)), 1.7, HAK_D)
    if part != "alt":
        arm(5, 7)
    if part != "ust":
        hakama()
    if part == "alt":
        a = mix(J[0], J[1], .28)
        for r, c in ((2.4, LINE), (0, HAK)):
            dr.seg(front(a, -6), front(a, 6), 11, c, rim=r)
        return
    cloth([(z(J[2]), z(J[3]), 13, 12)], SHIRT)                                        # dik yaka
    cloth([(mid(0, 1, .35), z(J[1]), 19, 20), (z(J[1]), z(J[2]), 20, 21)], KIM)
    dr.seg(front(mix(J[2], J[3], .15), 5), front(mix(J[1], J[2], .5), 7.5), 4.2, SHIRT, wb=1.5, parts=3)     # V yaka
    dr.seg(front(mix(J[1], J[2], .5), 7), front(mix(J[0], J[1], .55), 1), 1.6, KIM_L)
    a, b = mix(J[0], J[1], .28), mix(J[0], J[1], .48)                                    # bel kusagi ve fiyonk
    for r, c in ((2.4, LINE), (0, HAK)) if part is None else ():
        dr.seg(front(a, -6), front(a, 6), 11, c, rim=r)
    dr.seg(front(b, -9), front(b, 9), 1.6, HAK_D)
    for d in (-5, 5):
        dr.seg(front(a, 6), z((a[0] + tf[0] * 7 + d, a[1] + 17)), 3.4, LINE)
        dr.seg(front(a, 6), z((a[0] + tf[0] * 7 + d, a[1] + 17)), 2, SHIRT)
    dr.dot(front(a, 6), 7, LINE)
    dr.dot(front(a, 6), 5, SHIRT)
    # kafa: yuzsuz
    dr.dot(z(h), 38, LINE, rim=2.2)
    dr.dot(z(h), 38, SKIN)
    hair_parts = [((-11, -5), (-9, 9), 17, 18), ((-9, 9), (6, 13), 18, 15), ((-13, -4), (-13, -14), 11, 5),
                  ((5, 15), (16, 10), 11, 8), ((16, 10), (20, 1), 8, 2.5), ((8, 13), (12, 3), 9, 2.5), ((1, 11), (4, 0), 10, 2.5),
                  ((-4, 8), (-4, -8), 9, 3), ((0, 17), (8, 23), 9, 2.5), ((-7, 16), (-3, 24), 9, 2.5), ((-13, 9), (-21, 15), 9, 2.5),
                  ((-16, 0), (-23, 1), 9, 2.5)]
    for r, c in ((2.0, LINE), (0, HAIR)):
        for p, k, w, wb in hair_parts:
            e = q(*k)
            m = 1.0 if wb < 6 else 0.0                        # yalniz tutam uclari savrulur
            dr.seg(q(*p), (e[0] + hdx * m, e[1] + hdy * m, 0), w, c, wb=wb, parts=5, rim=r)
    for p, k in (((-2, 16), (9, 13)), ((-9, 12), (-14, 2)), ((-3, 11), (-5, 0)), ((6, 14), (11, 6))):
        dr.seg(q(*p), q(*k), 1.7, HAIR_D)
    dr.dot(q(-7, -5), 8, LINE)                                # kulak
    dr.dot(q(-7, -5), 6.4, SKIN)
    arm(6, 8)


def smear(dr, N, t0, t1, seed):
    """Atlamanin izi: onceki yerden simdikine, kendi renklerinde incelen firca cizgileri."""
    r = random.Random(seed)
    A, B = N.joints(t0), N.joints(t1)
    ha, hb = N.head(t0), N.head(t1)
    for a, b, c, w in ((ha, hb, HAIR, 13), (A[2], B[2], KIM, 17), (A[1], B[1], KIM, 14), (A[0], B[0], HAK, 17),
                       (A[9], B[9], HAK, 15), (A[11], B[11], HAK, 10)):
        u = r.uniform(.1, .45)
        dy = r.uniform(-4, 4)
        p = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + dy, 0)
        dr.seg(p, (b[0] - 6, b[1], 0), 1.5, c, wb=w, parts=9)


def puff(dr, x, b, seed, n=3, size=1.0):
    """Yerde iki yana kacan kisa kalem cizgileri (toz yerine)."""
    if not 0 <= b < 5:
        return
    r = random.Random(seed)
    for m in range(2 * n):
        sg = 1 if m % 2 else -1
        d = (18 + 13 * (m // 2) + r.uniform(-3, 3)) * size * (1 + .28 * b)
        L, up = r.uniform(9, 17) * size * (1 - .17 * b), r.uniform(.15, .9)
        dr.seg((x + sg * d, 267 - 3 * (m // 2) - 2 * b, 0), (x + sg * (d + L), 267 - 3 * (m // 2) - 2 * b - L * up, 0), 2.6, (0x30, 0x30, 0x30), wb=1.2, parts=3)


def ticks(dr, x, y, b, degs, r0, L):
    """Temas noktasinda kisa vurgu cizgileri."""
    if not 0 <= b < 4:
        return
    for m, a in enumerate(degs):
        c, q = math.cos(math.radians(a)), math.sin(math.radians(a))
        k = r0 + 3.5 * b
        l = L * (1.0, .8, 1.15, .7)[m % 4] * (1 - .2 * b)
        dr.seg((x + k * c, y + k * q, 0), (x + (k + l) * c, y + (k + l) * q, 0), 3, BLACK, wb=1.6, parts=3)


def camera(P, t):
    """Uc sabit cekim: genis, yakin, genis. Kamera suzulmez, kesme yapar."""
    d = Q.drift(110)
    if t < CUT1:
        u = sm(0, 5, t)
        v = lerp((120 + d - 193, 142, 0.68), (-182, 130, 0.55), u)
    elif t < CUT2:
        v = (P.c[0] - 52, 160, 0.86)
    else:
        v = (-95, 146, 0.72)
    a = 0.0
    for t0, A in ((KICK, 8.0), (LAND, 3.0)):
        if t0 <= t < t0 + 5:
            a += A * math.exp(-(t - t0) / 1.3)
    return Z.cam_at(v[0], v[1], v[2], 0, (a * (-1) ** int(t), -0.6 * a))


def frame(S, P, t, inv=False):
    O, K, I, N = S
    cam = camera(P, t)
    dr = Q.Draw(cam)
    s = Z.END + t
    cn, ci, ck = (WHITE,) * 3 if inv else (N_COL, D.IG_COL, BLACK)
    tN = t
    if t < IN + 4:                                            # iki karede bir atlar
        tN = IN + 2 * ((t - IN) // 2)
    for a, t0, t1 in ((IN, IN - 1.6, IN), (IN + 2, IN, IN + 2), (IN + 4, IN + 2, IN + 4)):
        if t == a and not inv:
            if t0 < IN:
                continue
            smear(dr, N, t0, t1, a)
    RK = Q.arms(O, K, Q.body(K, s, "K"), s)
    for _, fn in sorted(Q.draw_body(dr, RK, ck, 0), key=lambda q: -q[0]):
        fn()
    front = t >= TOUCH
    if t >= IN and not front:
        person(dr, N, tN, cn, hair=not inv)
    if front:
        P.draw(dr, t, inv, {0: 1.10, 1: 0.96, 2: 1.03}.get(t - TOUCH, 1.0))      # kucuk 'pop'
        person(dr, N, t, cn, hair=not inv)
    else:
        person(dr, I, t, ci)
    # tekme yayi ve toz
    if KICK <= t <= KICK + 4 and not inv:
        for m in range(6):
            a, b = t - 0.22 * (m + 1), t - 0.22 * m
            if a >= KICK - 1:
                p, q = N.joints(a)[11], N.joints(b)[11]
                dr.seg((p[0], p[1], 0), (q[0], q[1], 0), 13 - m, HAK_D, 90 + 24 * m)
    if KICK + 1 <= t <= KICK + 9:
        for m in range(4):
            J = I.joints(t)[(0, 2, 11, 12)[m]]
            L = 60 * math.exp(-(t - KICK) / 5)
            if t < KICK + 6:
                dr.seg((J[0] - 6 + 4 * m, J[1] + 22, 0), (J[0] - 14 + 4 * m, J[1] + 22 + L, 0), 3, (0x30, 0x30, 0x30), wb=1.2, parts=3)
    if not inv:
        puff(dr, -400, t - IN - 4, 3)
        puff(dr, -345, t - KICK - 1, 5)
        puff(dr, P.c[0], t - LAND, 8, 4, 1.3)
    ticks(dr, P.c[0] + P.w / 2, 262, t - LAND, (-62, -32, -6), 17, 18)
    ticks(dr, P.c[0] - P.w / 2, 262, t - LAND, (-118, -148, -174), 17, 18)
    return Frame(dr.items, tween=1, background=Z.BG_BLACK if inv else 0, camera=None)


def setup():
    O, K, I, N = scene()
    P = Pane(I)
    naoya_air(N, P)
    fix_wrap(N)
    return (O, K, I, N), P


def frames_new():
    S, P = setup()
    out = []
    for t in range(1, END + 1):
        if t == KICK:
            out.append(frame(S, P, float(t), inv=True))
        out.append(frame(S, P, float(t)))
        if t == KICK:
            out += [frame(S, P, t + 0.1), frame(S, P, t + 0.25)]
    return out
