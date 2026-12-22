"""
MKR vs I.G – deneme, 4. bolum: NAOYA (deneme.py bunu son darbenin arkasina ekler).

Naoya kare kare atlayarak gelir -> yerdeki I.G'yi tekmeyle havaya firlatir -> sakin sakin yurur, dusen I.G'ye
parmagiyla 'pit' diye dokunur -> I.G sapsal pozda cam olur, bir an havada asili kalir -> 'tonk' diye duser, sallanir.
Cam sahnesi bilerek sade ve komik: flas, isin, buyuk kamera hareketi yok (kullanici istegi).
Zaman t: bu bolumun yerel karesi. Butun koordinatlar dunya koordinati.
"""
import math

import deneme as D
import deneme_seri as Q
import deneme_son as Z
from pivot_format import Frame

# renkler kullanicinin attigi resimden
HAIR, HAIR_D = (0xB6, 0xB2, 0x5C), (0x86, 0x82, 0x3C)
SKIN, KIM, KIM_L = (0xF3, 0xD3, 0xB8), (0x22, 0x30, 0x42), (0x46, 0x58, 0x6E)          # ten, lacivert kimono
SHIRT, HAK, HAK_D, LINE = (0xF2, 0xF2, 0xF4), (0xBE, 0xC0, 0xCC), (0x8C, 0x8F, 0xA2), (0x2A, 0x2A, 0x32)
N_COL, GHOST = KIM, (0x5E, 0x9C, 0xBE)
GLASS, GLASS_E, GLASS_D = (0xD6, 0xEF, 0xFA), (0x4A, 0xA6, 0xCC), (0x8C, 0xC8, 0xE2)
WHITE, BLACK = (255, 255, 255), (0, 0, 0)
G, sm, lerp = 265.0, Q.smooth, Q.lerp

IN, KICK, TOUCH, FALL, LAND, END = 7, 21, 44, 57, 62, 92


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
    K.k(T + IN + 1, x=153, y=181, lean=8, chest=6, neck=-3)
    K.k(T + IN + 8, x=160, y=177, lean=-3, chest=2, neck=4)
    K.step("f1", T + IN + 3, T + IN + 8, 200, lift=5)
    K.k(T + TOUCH, x=160, y=177, lean=-4, chest=1, neck=0)
    K.k(T + TOUCH + 8, x=164, y=178, lean=1, chest=4, neck=0)
    K.k(T + END, x=164, y=178, lean=3, chest=4, neck=0)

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
    k(KICK - 2, x=-412, y=183, lean=17, chest=7, neck=2, f1=(-486, 228), u1=40, b1=60, u2=140, b2=40)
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
        e = lambda x, y: T((self.head[0] + x, self.head[1] + y))      # sapsal yuz: saskin gozler, minik agiz
        for sg in (-1, 1):
            dr.dot(e(8 * sg, -3), 13, WHITE)
            dr.dot(e(5 * sg, -1), 4.5, BLACK)
        dr.dot(e(0, 10), 6, BLACK)
        if not inv:                                           # capraz parlama
            for x0, w, tr in ((-0.55, 15, 95), (-0.22, 6, 95), (0.62, 9, 120)):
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
    """Parmakla dokunma ve camin dususunu izleme (ayaklar yerde)."""
    k = N.k
    e = P.at(TOUCH, (-P.w / 2, 0))
    k(TOUCH - 5, x=-289, y=176, lean=1, chest=3, neck=-3, u1=128, b1=84)
    tip = (e[0] - 17, N.spine(TOUCH - 5)[2][1] + 4)
    k(TOUCH - 3, u2=70, b2=104)                               # parmak hazir
    k(TOUCH, x=-284, y=176, lean=5, chest=4, neck=-2, u1=128, b1=84)
    N.reach(TOUCH, "2", tip, "hit")                           # pit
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
def person(dr, F, t, col, tr=0, hair=False):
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
            parts.append((z(p), z((p[0], p[1] + 5 + 19 * u)), 9, 9))
        cloth(parts, KIM)
        dr.seg(mid(2, e, .55), z((J[e][0], J[e][1] + 7)), 1.6, KIM_L)

    def hakama():
        """iki bacagi saran, asagi genisleyen pileli etek; bacaklar acilinca ortasi kisalir"""
        legs = [(J[9], J[11]), (J[10], J[12])]
        gap = math.dist(J[11], J[12])
        hems = []
        for kn, ft in legs:
            hems.append((kn, mix(kn, ft, .93)))
        path = []
        for m in range(7):
            u = m / 6.0
            short = 1 - 0.55 * math.sin(math.pi * u) * max(0.0, min(1.0, (gap - 55) / 70))
            kn, hm = mix(hems[0][0], hems[1][0], u), mix(hems[0][1], hems[1][1], u)
            path.append((kn, mix(kn, hm, short) if short > .5 else mix(kn, hm, .5)))
        for _, ft in legs:                                    # beyaz corap ucu
            cloth([(z(ft), z((ft[0] + 5 * F.face, ft[1])), 9, 9)], SHIRT)
        cloth([w for kn, hm in path for w in ((z(J[0]), z(kn), 19, 20), (z(kn), z(hm), 20, 23))], HAK)
        for m in (0, 1, 3, 5, 6):                             # pileler
            kn, hm = path[m]
            o = (m - 3) * 1.6
            dr.seg(z((J[0][0] + o * .5, J[0][1] + 5)), z((kn[0] + o, kn[1])), 1.7, HAK_D)
            dr.seg(z((kn[0] + o, kn[1])), z((hm[0] + o, hm[1] + 5)), 1.7, HAK_D)
    arm(5, 7)
    hakama()
    cloth([(z(J[2]), z(J[3]), 13, 12)], SHIRT)                                        # dik yaka
    cloth([(mid(0, 1, .35), z(J[1]), 19, 20), (z(J[1]), z(J[2]), 20, 21)], KIM)
    dr.seg(front(mix(J[2], J[3], .15), 5), front(mix(J[1], J[2], .5), 7.5), 4.2, SHIRT, wb=1.5, parts=3)     # V yaka
    dr.seg(front(mix(J[1], J[2], .5), 7), front(mix(J[0], J[1], .55), 1), 1.6, KIM_L)
    a, b = mix(J[0], J[1], .28), mix(J[0], J[1], .48)                                    # bel kusagi ve fiyonk
    for r, c in ((2.4, LINE), (0, HAK)):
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
            dr.seg(q(*p), q(*k), w, c, wb=wb, parts=5, rim=r)
    for p, k in (((-2, 16), (9, 13)), ((-9, 12), (-14, 2)), ((-3, 11), (-5, 0)), ((6, 14), (11, 6))):
        dr.seg(q(*p), q(*k), 1.7, HAIR_D)
    dr.dot(q(-7, -5), 8, LINE)                                # kulak
    dr.dot(q(-7, -5), 6.4, SKIN)
    arm(6, 8)


def rect(dr, x0, y0, x1, y1, w, col, tr=0):
    P = [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)]
    for a, b in zip(P, P[1:] + P[:1]):
        dr.seg(a, b, w, col, tr)


def snapshot(dr, N, t, tr):
    """Projeksiyon Buyusu izi: cerceve icinde donuk poz."""
    J = N.joints(t)
    h = N.head(t)
    xs, ys = [p[0] for p in J.values()] + [h[0]], [p[1] for p in J.values()] + [h[1]]
    person(dr, N, t, GHOST, tr)
    rect(dr, min(xs) - 24, min(ys) - 28, max(xs) + 24, max(ys) + 14, 3, GLASS_E, max(0, tr - 70))


LET = {"N": [((0, 1), (0, 0)), ((0, 0), (1, 1)), ((1, 1), (1, 0))], "A": [((0, 1), (.5, 0)), ((.5, 0), (1, 1)), ((.22, .62), (.78, .62))],
       "O": [((.3, 0), (.7, 0)), ((.7, 0), (1, .3)), ((1, .3), (1, .7)), ((1, .7), (.7, 1)), ((.7, 1), (.3, 1)), ((.3, 1), (0, .7)), ((0, .7), (0, .3)), ((0, .3), (.3, 0))],
       "p": [((0, .3), (0, 1.35)), ((0, .3), (.8, .3)), ((.8, .3), (.8, 1)), ((.8, 1), (0, 1))], "i": [((.4, .3), (.4, 1))],
       "t": [((.4, 0), (.4, 1)), ((.4, 1), (.8, 1)), ((0, .3), (.8, .3))], "o": [((0, .3), (.8, .3)), ((.8, .3), (.8, 1)), ((.8, 1), (0, 1)), ((0, 1), (0, .3))],
       "n": [((0, .3), (0, 1)), ((0, .3), (.8, .3)), ((.8, .3), (.8, 1))], "k": [((0, 0), (0, 1)), ((.8, .3), (0, .7)), ((.25, .6), (.8, 1))],
       "Y": [((0, 0), (.5, .5)), ((1, 0), (.5, .5)), ((.5, .5), (.5, 1))]}


def label(dr, h, tr=0):
    x = h[0] - 34
    for c in "NAOYA":
        for a, b in LET[c]:
            dr.seg((x + 10 * a[0], h[1] - 58 + 14 * a[1], 0), (x + 10 * b[0], h[1] - 58 + 14 * b[1], 0), 3, N_COL, tr)
        x += 14.5


def word(dr, txt, x, y, size, tilt, tr=0):
    c, q = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    for m, ch in enumerate(txt):
        for a, b in LET[ch]:
            A = [((m * .95 + p[0] * .8) * size, p[1] * size * 1.15) for p in (a, b)]
            dr.seg(*[(x + u * c - v * q, y + u * q + v * c, 0) for u, v in A], size * .2, BLACK, tr)


def camera(P, t):
    d = Q.drift(110)
    keys = [(0, 120 + d - 193, 142, 0.68), (IN, -185, 142, 0.54), (KICK - 1, -180, 144, 0.55), (KICK + 5, -180, 128, 0.55),
            (TOUCH - 8, -185, 132, 0.60), (TOUCH + 3, P.c[0] - 60, 158, 0.80), (FALL, P.c[0] - 60, 160, 0.82),
            (LAND + 10, P.c[0] - 50, 165, 0.80), (LAND + 22, -95, 145, 0.70), (END, -95, 145, 0.70)]
    v = [D.curve([(k[0], k[i], "m") for k in keys], t) for i in (1, 2, 3)]
    a = 0.0
    for t0, A in ((KICK, 8.0), (LAND, 1.5)):
        if t >= t0:
            a += A * math.exp(-(t - t0) / 1.5)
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
    # izler
    for t0, a, life in ((IN, IN + 2, 9), (IN + 2, IN + 4, 9)):
        if a <= t < a + life and not inv:
            snapshot(dr, N, t0, int(120 + 125 * (t - a) / life))
    RK = Q.arms(O, K, Q.body(K, s, "K"), s)
    for _, fn in sorted(Q.draw_body(dr, RK, ck, 0), key=lambda q: -q[0]):
        fn()
    if inv:                                                   # darbe isinlari
        c = (-318, 255, 0)
        Z.rays(dr, cam.proj(cam.view(c)), 22, 80, 22, (0x60, 0x60, 0x60), int(t))
    front = t >= TOUCH
    if t >= IN and not front:
        person(dr, N, tN, cn, hair=not inv)
    if front:
        P.draw(dr, t, inv, {0: 1.10, 1: 0.96, 2: 1.03}.get(t - TOUCH, 1.0))      # kucuk 'pop'
        person(dr, N, t, cn, hair=not inv)
    else:
        person(dr, I, t, ci)
    if IN + 4 <= t < KICK + 1 and not inv:
        label(dr, N.head(t))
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
            dr.seg((J[0] - 6 + 4 * m, J[1] + 22, 0), (J[0] - 14 + 4 * m, J[1] + 22 + L, 0), 2.6, (0x66, 0x66, 0x66), int(40 + 20 * (t - KICK)))
    for t0, x, n in ((IN + 4, -400, 6), (KICK, -345, 8), (LAND, P.c[0], 6)):
        b = t - t0
        if 0 <= b < 9 and not inv:
            import random
            r = random.Random(t0)
            e = 1 - math.exp(-(b + .5) / 3)
            for m in range(n):
                p = (x + (1 if m % 2 else -1) * r.uniform(20, 85) * e, 268 - r.uniform(4, 26) * e, 0)
                dr.dot(p, r.uniform(7, 15) * (.5 + .6 * e), (0xB0, 0xB0, 0xB0), int(100 + 17 * b))
    if TOUCH - 4 <= t <= FALL - 2 and not inv:                # uzanan isaret parmagi
        J = N.joints(t)
        d = math.dist(J[6], J[8])
        f = ((J[8][0] - J[6][0]) / d, (J[8][1] - J[6][1]) / d)
        g = 11 * sm(TOUCH - 4, TOUCH - 2, t) * (1 - sm(FALL - 5, FALL - 2, t))
        for w, c in ((7.4, LINE), (5, SKIN)):
            dr.seg((J[8][0] + 4 * f[0], J[8][1] + 4 * f[1], 0), (J[8][0] + (4 + g) * f[0], J[8][1] + (4 + g) * f[1], 0), w, c)
    b = t - TOUCH
    if 0 <= b <= 9:
        e = P.at(t, (-P.w / 2, 0))
        word(dr, "pit", e[0] - 52, N.joints(TOUCH)[8][1] - 82 - b * .8, 17, -10, int(255 * sm(5, 10, b)))
    b = t - LAND
    if 0 <= b <= 13:
        word(dr, "tonk", P.c[0] + P.w / 2 + 14, 205 - b, 24 * (1.15 if b < 1 else 1), 7, int(255 * sm(8, 14, b)))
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
