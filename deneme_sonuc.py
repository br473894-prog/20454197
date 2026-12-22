"""
MKR vs I.G – deneme, 7. bolum: SONUC (deneme.py bunu atomik kesigin arkasina ekler).

Yerel zaman c (1..END). Kesik cizgisi ayni yerde siyahtan beyaza gecer, sessizlik.
CRACK cam kesik izlerinden catlar, BREAK dagilir; I.G yarali duser.
CLOSE Naoya'ya yakin: dogrulur, "bana bir sey olmadi" der gibi gevser. SPLIT belinden ayrilir, WIDE genis plan, BOOM patlar.
"""
import math
import random

import deneme as D
import deneme_atom as A
import deneme_kilic as L
import deneme_naoya as Y
import deneme_seri as Q
import deneme_son as Z
from pivot_format import Frame

G, sm, lerp = 265.0, Q.smooth, Q.lerp
BLACK, WHITE = (0, 0, 0), (255, 255, 255)
BLOOD, BLOOD_D = (0xB4, 0x0C, 0x16), (0x7A, 0x06, 0x10)
CRACK, BREAK, CLOSE, SPLIT, WIDE, BOOM, END = 9, 20, 50, 82, 101, 120, 160
NX = -312.0


# ------------------------------------------------------------------ Naoya
def naoya_keys(N, e):
    """atom.setup cagirir; e: sonuc sahnesinin sifir ani."""
    k = lambda t, **ch: N.k(e + t, **ch)
    k(BREAK - 1, x=-307, y=206, lean=21, chest=14, neck=2)
    k(BREAK + 4, x=-309, y=209, lean=26, chest=17, neck=15)    # cam kirilinca yine siner
    k(CLOSE - 4, x=-309, y=206, lean=20, chest=13, neck=2, u1=-38, b1=112, u2=-50, b2=104)
    k(CLOSE + 11, x=NX, y=179, lean=1, chest=2, neck=0, u1=70, b1=38, u2=58, b2=46)       # dogrulur, ellerine bakar
    k(CLOSE + 13, neck=12)
    k(CLOSE + 19, x=NX, y=179, lean=1, chest=3, neck=14, u1=64, b1=44, u2=50, b2=52)
    k(CLOSE + 26, x=NX, y=178, lean=-5, chest=-3, neck=-5, u1=98, b1=14, u2=92, b2=16)    # oh, gevser
    k(SPLIT - 2, x=NX, y=178, lean=-4, chest=-2, neck=-3, u1=98, b1=14, u2=92, b2=16)
    k(SPLIT + 4, x=NX, y=178, lean=-1, chest=2, neck=16, u1=92, b1=20, u2=84, b2=24)      # beline bakar
    k(SPLIT + 11, neck=-8, u1=10, b1=30, u2=-14, b2=30)        # kollar havaya
    k(SPLIT + 20, x=NX, y=178, lean=0, chest=4, neck=6, u1=-76, b1=14, u2=-86, b2=8)
    k(END, x=NX, y=178, lean=0, chest=4, neck=6, u1=-76, b1=14, u2=-86, b2=8)


class Part:
    """Cizimi donusturen vekil: person() ayni kodla parcali cizilir."""

    def __init__(self, dr, T, k=1.0):
        self.dr, self.T, self.k = dr, T, k

    def seg(self, a, b, w, col, tr=0, wb=None, parts=1, lim=260, rim=0.0):
        self.dr.seg(self.T(a), self.T(b), w * self.k, col, tr, None if wb is None else wb * self.k, parts, lim, rim)

    def dot(self, p, d, col, tr=0, rim=0.0):
        self.dr.dot(self.T(p), d * self.k, col, tr, rim)


def rigid(piv, to, deg, k=1.0):
    c, q = math.cos(math.radians(deg)) * k, math.sin(math.radians(deg)) * k
    return lambda p: (to[0] + (p[0] - piv[0]) * c - (p[1] - piv[1]) * q, to[1] + (p[0] - piv[0]) * q + (p[1] - piv[1]) * c, 0.0)


WAIST = (NX + 1, 165.0)


def swell(c):
    """Patlamadan once: once buzulur, sonra siser."""
    return D.curve([(BOOM - 8, 1.0, "m"), (BOOM - 5, .93, "m"), (BOOM, 1.22, "hit")], c)


def upper_T(c):
    s = c - SPLIT
    d = 13 * sm(1, 10, s) ** 1.5                               # once kesik boyunca agir agir kayar
    v = max(0.0, min(1.0, (s - 9) / 11.0))
    deg = 6 * sm(4, 10, s) + 80 * v ** 1.9
    if s > 20:
        b = s - 20
        deg -= 9 * abs(math.sin(b * .55)) * math.exp(-b / 3.5)
    to = (WAIST[0] + d + 36 * v, WAIST[1] + d * .22 + 84 * v ** 1.9)
    k = swell(c)
    return rigid(WAIST, to, deg, 1.0), to, deg, k


def lower_T(c):
    s = c - SPLIT
    v = max(0.0, min(1.0, (s - 15) / 13.0))
    deg = -2 * sm(2, 8, s) - 80 * v ** 1.9
    if s > 28:
        b = s - 28
        deg -= -7 * abs(math.sin(b * .6)) * math.exp(-b / 3)
    piv = (NX + 8, 262.0)
    return rigid(piv, piv, deg), deg, swell(c)


def around(T, piv, k):
    """T'den sonra piv cevresinde k kat buyut."""
    return lambda p: tuple(piv[i] + (T(p)[i] - piv[i]) * k for i in range(2)) + (0.0,)


def centers(c):
    U, to, deg, _ = upper_T(c)
    Lw, _, _ = lower_T(c)
    return U((WAIST[0], WAIST[1] - 38, 0)), Lw((NX, 222, 0))


def draw_naoya(dr, N, e, c):
    if c < SPLIT + 1:
        Y.person(dr, N, e + c, None, hair=True)
        if c >= SPLIT - 3:                                     # kesik once ince kirmizi cizgi olarak belirir
            u = sm(SPLIT - 4, SPLIT, c)
            a, b = (WAIST[0] - 14, WAIST[1] - 1), (WAIST[0] + 14, WAIST[1] + 4)
            dr.seg((*a, 0), (*lerp(a, b, u), 0), 2.6, BLOOD)
        return
    if c >= BOOM:
        return
    U, to, deg, k = upper_T(c)
    Lw, _, _ = lower_T(c)
    cu, cl = centers(c)
    TU, TL = around(U, cu, k), around(Lw, cl, k)
    Y.person(Part(dr, TL, k), N, e + c, None, hair=True, part="alt")
    w = lambda T, x, y: T((WAIST[0] + x, WAIST[1] + y, 0))
    dr.seg(w(TL, -9, 1), w(TL, 9, 4), 9 * k, BLOOD_D, rim=2)
    dr.seg(w(TL, -8, 0), w(TL, 8, 3), 5 * k, BLOOD)
    Y.person(Part(dr, TU, k), N, e + c, None, hair=True, part="ust")
    dr.seg(w(TU, -9, -1), w(TU, 9, 2), 8 * k, BLOOD_D, rim=2)
    dr.seg(w(TU, -8, 0), w(TU, 8, 3), 4.5 * k, BLOOD)


# ------------------------------------------------------------------ cam parcalari
def clip(poly, n, d):
    """Disbukey cokgenin n.p >= d tarafi."""
    out = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        fa, fb = n[0] * a[0] + n[1] * a[1] - d, n[0] * b[0] + n[1] * b[1] - d
        if fa >= 0:
            out.append(a)
        if fa * fb < 0:
            u = fa / (fa - fb)
            out.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
    return out


def area(p):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2


class Shard:
    def __init__(self, P, poly, r):
        W = [P.at(0, p) for p in poly]
        self.x, self.y = sum(p[0] for p in W) / len(W), sum(p[1] for p in W) / len(W)
        self.shape = [(p[0] - self.x, p[1] - self.y) for p in W]
        self.rad = max(math.hypot(*p) for p in self.shape)
        cx, cy = P.at(0, (0, 0))[:2]
        dx, dy = self.x - cx, self.y - cy
        self.vx, self.vy = dx * .065 - 1.6 + r.uniform(-1.6, 1.6), dy * .05 - 4.2 + r.uniform(-2.2, 1.2)
        self.a, self.w = 0.0, r.uniform(-.16, .16)
        self.f, self.wf, self.flat = r.uniform(0, 6.28) * 0, r.uniform(.12, .34) * r.choice((-1, 1)), 1.0
        self.path = [(self.x, self.y, 0.0, 1.0)]
        rest = 0
        for _ in range(END):
            for _ in range(4):
                self.vy += .85 / 4
                self.x += self.vx / 4
                self.y += self.vy / 4
                self.a += self.w / 4
                if self.y > 264 - self.rad * .12 and self.vy > 0:
                    self.y = 264 - self.rad * .12
                    self.vy *= -.36 if self.vy > 1.6 else 0
                    self.vx *= .55
                    self.w *= .5
                    rest = 1
            self.f += self.wf * (.25 if rest else 1)
            want = .16 if rest else max(.3, abs(math.cos(self.f)))
            self.flat += (want - self.flat) * (.5 if rest else .7)
            self.path.append((self.x, self.y, self.a, self.flat))

    def draw(self, dr, t):
        i = max(0, min(len(self.path) - 1, int(t)))
        x, y, a, f = self.path[i]
        c, q = math.cos(a), math.sin(a)
        W = [(x + p[0] * c - p[1] * q, y + (p[0] * q + p[1] * c) * f) for p in self.shape]
        fill(dr, W, Y.GLASS)
        for p, k in zip(W, W[1:] + W[:1]):
            dr.seg((*p, 0), (*k, 0), 1.8, Y.GLASS_E)


def fill(dr, W, col):
    """Disbukey cokgeni uzun ekseni boyunca seritlerle doldur (kenardan tasmaz)."""
    a, b = max(((p, k) for p in W for k in W), key=lambda s: math.dist(*s))
    L_ = math.dist(a, b) or 1
    d, n = ((b[0] - a[0]) / L_, (b[1] - a[1]) / L_), (-(b[1] - a[1]) / L_, (b[0] - a[0]) / L_)
    h = [n[0] * p[0] + n[1] * p[1] for p in W]
    lo, hi = min(h), max(h)
    m = max(1, int(math.ceil((hi - lo) / 9)))
    w = (hi - lo) / m
    for i in range(m):
        s = lo + w * (i + .5)
        X = []
        for p, k in zip(W, W[1:] + W[:1]):
            fa, fb = n[0] * p[0] + n[1] * p[1] - s, n[0] * k[0] + n[1] * k[1] - s
            if fa * fb < 0:
                u = fa / (fa - fb)
                X.append(d[0] * (p[0] + (k[0] - p[0]) * u) + d[1] * (p[1] + (k[1] - p[1]) * u))
        if len(X) > 1:
            e = min(w * .45, (max(X) - min(X)) * .4)
            pt = lambda u: (d[0] * u + n[0] * s, d[1] * u + n[1] * s, 0.0)
            dr.seg(pt(min(X) + e), pt(max(X) - e), w + 1.2, col)


def shatter(P):
    """Cami atomik kesiklerin yonleriyle parcalara bol."""
    r = random.Random(4)
    W, H = P.w / 2, P.h / 2
    polys = [[(-W, -H), (W, -H), (W, H), (-W, H)]]
    lines = [(.05, 6), (.5, -18), (-.95, 12), (2.35, -8), (1.35, 20), (-.45, 34), (1.75, -34), (.85, 46)]
    for a, d in lines:
        n = (-math.sin(a), math.cos(a))
        polys = [q for p in polys for q in (clip(p, n, d), clip(p, (-n[0], -n[1]), -d)) if len(q) > 2 and area(q) > 25]
    return polys, [Shard(P, p, r) for p in polys]


# ------------------------------------------------------------------ I.G
WOUNDS = [(1, 2, .55, 62, 24), (0, 1, .4, -50, 22), (0, 9, .55, 70, 20), (10, 12, .4, -65, 19), (2, 6, .5, 60, 18), (2, 5, .6, -70, 17)]


def ig(P, I):
    """Camdaki poz -> yere dusup dizleri ustune coker, bir eli yerde, biri karninda."""
    O, t0 = D.Fig(1), Y.TOUCH
    dy = P.at(0, (0, 0))[1] - P.c[1]
    st = {n: I.v(n, t0) for n in I.ch}
    for n in ("y", "f1y", "f2y"):
        st[n] += dy
    O.k(BREAK, **st)
    x = st["x"] - 9
    k = O.k
    near = lambda a, ref: a + 360 * round((ref - a) / 360)

    def hand(t, arm, p, kind="m"):
        """reach, ama aciyi onceki anahtara en yakin turda tut (kol ters donmesin)."""
        keys = {n: O.v(n + arm, t) for n in "ub"}
        O.reach(t, arm, p, kind)
        for n in "ub":
            q = [z for z in O.ch[n + arm] if z[0] == t][0]
            O.k(t, kind, **{n + arm: near(q[1], keys[n])})
    k(BREAK + 3, x=x - 1, y=st["y"] + 3, lean=st["lean"] + 4)
    k(BREAK + 8, x=x - 2, y=196, lean=10, chest=8, neck=8, f1=(x - 32, G), f2=(x + 20, G))        # ayak ustune iner
    k(BREAK + 12, x=x, y=214, lean=24, chest=12, neck=12, f1=(x - 38, G), f2=(x + 14, G))
    M = O.step
    M("f2", BREAK + 13, BREAK + 18, x - 36, lift=3)
    k(BREAK + 18, x=x + 8, y=217, lean=40, chest=16, neck=12)
    k(BREAK + 23, x=x + 10, y=214, lean=33, chest=13, neck=6)
    k(BREAK + 30, x=x + 9, y=215, lean=36, chest=15, neck=16)
    k(WIDE, x=x + 9, y=215, lean=36, chest=15, neck=14)
    k(BOOM, x=x + 9, y=215, lean=35, chest=14, neck=10)
    k(BOOM + 3, x=x + 13, y=217, lean=42, chest=18, neck=20)   # patlamada siner
    k(BOOM + 14, x=x + 9, y=215, lean=36, chest=15, neck=15)
    for t, p1, p2 in ((BREAK + 6, None, None), (BREAK + 18, (x + 70, 262), None), (BREAK + 24, (x + 72, 262), 1), (END, (x + 72, 262), 1)):
        if p1:
            hand(t, "2", p1, "hit" if t == BREAK + 18 else "m")
            b = O.spine(t)[1]
            hand(t, "1", (b[0] + 6, b[1] + 8))
        else:
            c = O.spine(t)[2]
            hand(t, "2", (c[0] + 46, c[1] - 26))
            hand(t, "1", (c[0] - 34, c[1] - 36))
    return O


def draw_ig(dr, O, c):
    J, h = O.joints(c), O.head(c)
    z = lambda p: (p[0], p[1], 0.0)
    for a, b in ((2, 5), (5, 7), (0, 9), (9, 11), (0, 1), (1, 2), (2, 3), (0, 10), (10, 12)):
        dr.seg(z(J[a]), z(J[b]), 14, D.IG_COL)
    dr.dot(z(h), 40, D.IG_COL)
    for a, b in ((2, 6), (6, 8)):
        dr.seg(z(J[a]), z(J[b]), 14, D.IG_COL)
    for i, (a, b, u, deg, L_) in enumerate(WOUNDS):            # kemige bagli kesikler
        p, d = lerp(J[a], J[b], u), math.atan2(J[b][1] - J[a][1], J[b][0] - J[a][0]) + math.radians(deg)
        g = sm(BREAK + 1 + i, BREAK + 4 + i, c) * L_ / 2
        if g > 1:
            v = (math.cos(d) * g, math.sin(d) * g)
            for f0, f1, w in ((-1, 0, 1.6), (0, 1, 4)):
                dr.seg((p[0] + v[0] * f0, p[1] + v[1] * f0, 0), (p[0] + v[0] * f1, p[1] + v[1] * f1, 0), w, BLOOD, wb=5.6 - w)
    d = math.radians(35)                                       # kafasinda bir cizik
    if c > BREAK + 3:
        dr.seg((h[0] + 2, h[1] - 14, 0), (h[0] + 14, h[1] + 1, 0), 3.4, BLOOD)


# ------------------------------------------------------------------ kan
def make_blood(O):
    """[(dogum, x, y, vx, vy, w, renk)] ; yere degince leke olur."""
    r, out = random.Random(21), []

    def emit(t, p, n, deg, spread, v0, v1, w0=2, w1=5):
        for _ in range(n):
            a, v = math.radians(r.gauss(deg, spread)), r.uniform(v0, v1)
            out.append((t + r.random() * .9, p[0] + r.uniform(-4, 4), p[1] + r.uniform(-3, 3), v * math.cos(a), v * math.sin(a),
                        r.uniform(w0, w1), BLOOD if r.random() < .75 else BLOOD_D))
    for i, (a, b, u, _, _) in enumerate(WOUNDS):               # cam kirilirken yaralardan
        J = O.joints(BREAK + 1 + i)
        emit(BREAK + 1 + i, lerp(J[a], J[b], u), 6, r.choice((-150, -30, -70, -110)), 28, 3, 9)
    for t in list(range(BREAK + 26, WIDE, 7)) + list(range(WIDE, END, 9)):                       # damlalar
        J = O.joints(t)
        a, b, u, _, _ = WOUNDS[(t * 5) % 4]
        emit(t, lerp(J[a], J[b], u), 1, 90, 4, .2, .8, 3, 4)
    for t in range(SPLIT + 1, SPLIT + 30):                     # bacaklarin kesiginden fiskirma (nabiz gibi azalir)
        s = t - SPLIT
        n = int((2 + 7 * math.exp(-s / 9.0)) * (1.25 if s % 5 < 2 else .55))
        Lw, deg, _ = lower_T(t)
        k = 1 - .55 * s / 30
        emit(t, Lw((WAIST[0], WAIST[1], 0)), n, -90 + deg, 17, 5 * k, 15 * k, 2.5, 6)
        U, to, dg, _ = upper_T(t)
        emit(t, U((WAIST[0], WAIST[1], 0)), n // 2, 90 + dg, 24, 1, 5, 2, 5)
    cu, cl = centers(BOOM)
    for p, n in ((cu, 62), (cl, 48)):
        emit(BOOM, p, n, -90, 58, 5, 23, 3.5, 9.5)
        emit(BOOM + 1, p, n // 3, -90, 80, 2, 9, 4, 9)
    return out


def draw_blood(dr, S, c):
    g = 1.0
    for m, (t0, x, y, vx, vy, w, col) in enumerate(S):
        a = c - t0
        if a < 0:
            continue
        fy = lambda t: y + vy * t + g * t * t / 2
        tl = (-vy + math.sqrt(max(0, vy * vy + 2 * g * (265 - y)))) / g                         # yere varis ani
        if a < tl:
            b = max(0.0, a - 1.1)
            dr.seg((x + vx * b, fy(b), 0), (x + vx * a, fy(a), 0), w * .35, col, wb=w, parts=1 if w < 3 else 2)
        else:
            X = x + vx * tl
            e = min(1.0, (a - tl + .5) / 2.5) * (3 + w * 1.5)
            yy = 263 + (m * 37 % 11)                           # yerin derinligi: lekeler tek cizgide birikmesin
            dr.seg((X - e, yy, 0), (X + e, yy, 0), 3.2, col)


def pool(dr, x, w, c, t0, t1):
    u = sm(t0, t1, c) * w
    if u > 2:
        for y, a, b, w in ((264, .62, .5, 5), (267.5, 1, .86, 5.5), (271, .8, 1, 5), (274, .4, .55, 3.5)):
            dr.seg((x - u * a, y, 0), (x + u * b, y, 0), w * min(1, u / 14), BLOOD_D if y > 270 else BLOOD)


def scraps():
    """Patlamada ucusan kumas parcalari."""
    r, out = random.Random(8), []
    cu, cl = centers(BOOM)
    for i in range(20):
        p = cu if i % 2 else cl
        a, v = math.radians(r.gauss(-90, 58)), r.uniform(8, 21)
        out.append((p[0], p[1], v * math.cos(a), v * math.sin(a), r.uniform(6, 14), r.uniform(0, 3), r.uniform(-.5, .5),
                    (Y.KIM, Y.HAK, Y.KIM, Y.HAIR, Y.HAK)[i % 5] if i % 2 == 0 or i % 5 == 3 else Y.KIM))
    return out


def draw_scraps(dr, X, c):
    a = c - BOOM
    for x, y, vx, vy, L_, r0, w, col in X:
        k = (1 - math.exp(-a * .07)) / .07                     # kumas havada yavaslar, suzulur
        px, py = x + vx * k, y + vy * k + .3 * a * a
        d = r0 + w * a
        if py > 264:
            py, d = 264, 0
        v = (math.cos(d) * L_ / 2, math.sin(d) * L_ / 2)
        for rim, cc in ((2.2, Y.LINE), (0, col)):
            dr.seg((px - v[0], py - v[1], 0), (px + v[0], py + v[1], 0), 7, cc, wb=5, rim=rim)


def burst(dr, c):
    """Patlamanin ilk kareleri: uzunlugu duzensiz, uca dogru incelen kirmizi firca darbeleri."""
    a = c - BOOM
    if not 0 <= a < 6:
        return
    r = random.Random(17)
    for p, n, R in zip(centers(BOOM), (26, 22), (185, 160)):
        for i in range(n):
            d = math.tau * (i + r.uniform(-.4, .4)) / n
            L_ = R * r.uniform(.45, 1.25)
            f1 = L_ * (.55, .9, 1.05, 1.12, 1.17, 1.2)[int(a)]
            f0 = L_ * (0, .1, .38, .68, .92, 1.1)[int(a)]
            w = r.uniform(16, 34) * (1, 1, .75, .5, .28, .14)[int(a)]
            q = lambda f: (p[0] + f * math.cos(d), min(p[1] + f * math.sin(d) * .95, 268), 0)
            dr.seg(q(f0), q(f1), w, BLOOD if i % 4 else BLOOD_D, wb=1.2, parts=7)


# ------------------------------------------------------------------ MKR
STAND = [(0, dict(A.KEYS[-1][1])), (CRACK, dict(A.KEYS[-1][1])),
         (BREAK + 14, A.P_(15, 193, 2, 3, 6, -18, 50, 128, *A.FEET)), (WIDE, A.P_(15, 193, 2, 3, 6, -18, 50, 126, *A.FEET)),
         (BOOM, A.P_(15, 193, 2, 3, 5, -18, 50, 126, *A.FEET)), (BOOM + 4, A.P_(19, 195, -6, -2, 2, -20, 48, 122, *A.FEET)),
         (BOOM + 16, A.P_(15, 193, 1, 3, 6, -18, 51, 127, *A.FEET)), (END, A.P_(15, 193, 2, 3, 7, -18, 52, 128, *A.FEET))]


# ------------------------------------------------------------------ kare
def frame(E, c):
    N, e, P, O, polys, shards, blood, X = E
    kick = (0, 0)
    for t, a in ((BREAK, 4), (BOOM, 6)):
        if 0 <= c - t < 7:
            k = a * math.exp(-(c - t) / 1.7) * (-1) ** int(c)
            kick = (k, -.5 * k)
    close = CLOSE <= c < WIDE
    cam = Z.cam_at(-282, 172, 1.22, 0, kick) if close else Z.cam_at(-150 if c >= WIDE else A.CX, A.CY, A.SC, 0, kick)
    if BOOM <= c < BOOM + 2:                                   # tek vurus: siyah zeminde beyaz, renk yok
        dr = A.Mono(cam)
        burst(dr, c + 1)
        draw_ig(dr, O, c)
        A.mkr(dr, *A.body(-1, A.keyed(STAND, c), 0), WHITE)
        return Frame(dr.items, tween=1, background=Z.BG_BLACK, camera=None)
    dr = Q.Draw(cam)
    pool(dr, O.v("x", END) + 26, 34, c, BREAK + 24, END)
    pool(dr, NX - 12, 46, c, SPLIT + 8, BOOM)
    pool(dr, NX + 70, 40, c, SPLIT + 22, BOOM)
    if c < BREAK:
        L.pane(P, L.LUNGE, A.roll(A.END + c) + (.5 * math.sin(c * 2.4) * sm(CRACK, BREAK, c)))
        P.draw(dr, float(Y.END))
        L.gouge(dr, P, L.LUNGE)
        if c >= CRACK:                                         # catlaklar uc hamlede yayilir
            m = len(polys) * (.3 if c < CRACK + 3 else .65 if c < CRACK + 6 else 1.0)
            for i, p in enumerate(polys):
                if (i * 7) % len(polys) < m:
                    for a, b in zip(p, p[1:] + p[:1]):
                        for w, cc in ((3.4, Y.GLASS_E), (1.6, WHITE)):
                            dr.seg(P.at(0, a), P.at(0, b), w, cc)
    else:
        for i, s in enumerate(shards):                         # yarisi I.G'nin arkasinda: govdesi hep gorunsun
            if i % 2 or c > BREAK + 26:
                s.draw(dr, c - BREAK)
        draw_ig(dr, O, c)
        if c <= BREAK + 26:
            for s in shards[::2]:
                s.draw(dr, c - BREAK)
    draw_naoya(dr, N, e, c)
    if not close:
        A.mkr(dr, *A.body(-1, A.keyed(STAND, c), 0), BLACK)
    burst(dr, c)
    if c >= BOOM:
        draw_scraps(dr, X, c)
    draw_blood(dr, blood, c)
    if c < 5:                                                  # son kesigin izi ayni yerde, ortasina dogru kapanir
        a, b = A.FINAL
        u = .5 * (c / 5) ** 2
        dr.flat(lerp(a, b, u), lerp(b, a, u), 1.4, BLACK)
    return Frame(dr.items, tween=1, background=0, camera=None)


def setup():
    S, P, _ = A.setup()
    L.pane(P, L.LUNGE, 0.0)
    polys, shards = shatter(P)
    O = ig(P, S[2])
    return S[3], Y.END + L.LUNGE + A.END, P, O, polys, shards, make_blood(O), scraps()


def frames_new():
    E = setup()
    return [frame(E, float(c)) for c in range(1, END + 1)]
