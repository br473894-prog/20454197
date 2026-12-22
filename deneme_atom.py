"""
MKR vs I.G – deneme, 6. bolum: ATOMIK KESIK (deneme.py bunu kilic bolumunun arkasina ekler).

0-12   beyaz, 2B: gerilme bir kademe daha coker, sonra firlar (squash -> stretch).
13-    siyah dunya, her sey beyaz. Ilk kesik okunur ve durur; sonraki gecisler gittikce kisalir;
       sonunda MKR gorunmez, yalniz kesikler cogalir. Kesikler incelip havada ip gibi asili kalir.
LAND   solda durur, sessizlik. IP: yalniz siyah-beyaz impact frame'ler. Son: tek yatay cizgi. (Sonucu bilerek gosterilmez.)
"""
import math
import random

import deneme as D
import deneme_kilic as L
import deneme_naoya as Y
import deneme_seri as Q
import deneme_son as Z
from pivot_format import Frame

G, sm, add = 265.0, Q.smooth, Q.add
BLACK, WHITE = (0, 0, 0), (255, 255, 255)
B, FLURRY, LAND, IP, END = 13, 53, 68, 91, 102
CX, CY, SC = -230.0, 142.0, 0.61                               # siyah dunyanin sabit kamerasi

DARK = {L.LINE, Y.LINE, Y.KIM_L, Y.HAIR_D, Y.HAK_D, BLACK}


class Mono(Q.Draw):
    """Iki renkli cizim: sekiller ink, icteki ayirici cizgiler ink'in tersi."""

    def __init__(self, cam, ink=WHITE):
        super().__init__(cam)
        self.ink, self.inv, self.raw = ink, BLACK if ink == WHITE else WHITE, False

    def flat(self, P, Q_, w, col, tr=0):
        if not self.raw:
            col, tr = (self.inv if tuple(col) in DARK else self.ink), 0
        super().flat(P, Q_, w, col, tr)


# ------------------------------------------------------------------ MKR
FIELDS = ("x", "y", "lean", "chest", "neck", "hx", "hy", "sw", "ax", "ay", "bx", "by")


def body(face, q, grip=1.0):
    """q: kalca x y; egimler; el (gogse gore, ileri +); kilic acisi (yuz uzayi: 0 ileri, -90 yukari, 180 geri);
    on ayak a, arka ayak b (kalcaya gore, ileri +, y dunya)."""
    F = face
    p, a, J = (q["x"], q["y"]), -90.0, [(q["x"], q["y"])]
    for n, l in (("lean", 32), ("chest", 32), ("neck", 23)):
        a += q[n]
        p = (p[0] + F * l * math.cos(math.radians(a)), p[1] + l * math.sin(math.radians(a)))
        J.append(p)
    z = lambda t: (t[0], t[1], 0.0)
    R = {"hip": z(J[0]), "belly": z(J[1]), "chest": z(J[2]), "head": z(J[3]), "fw": (F, 0, 0)}
    for n, k in (("1", "a"), ("2", "b")):
        R["s" + n], R["p" + n] = R["chest"], R["hip"]
        m, e = D.limb((q["x"] * F, q["y"]), (q["x"] * F + q[k + "x"], q[k + "y"]), 50, 50, -1)
        R["k" + n], R["f" + n] = (m[0] * F, m[1], 0.0), (e[0] * F, e[1], 0.0)
    s = math.radians(q["sw"])
    dv = (F * math.cos(s), math.sin(s), 0.0)
    h = add(R["chest"], (F * q["hx"], q["hy"], 0))
    R["e1"], R["h1"] = Q.ik3(R["s1"], h, 38, 40, (-F * .5, 1.0, 0.0))
    free = add(R["chest"], (-F * 34, 54, 0))
    h2 = Q.lerp(free, add(R["h1"], dv, -13), grip)
    R["e2"], R["h2"] = Q.ik3(R["s2"], h2, 38, 40, (-F * .7, 1.0, 0.0))
    return R, R["h1"], dv


def keyed(keys, t):
    return {n: D.curve([(k[0], float(k[1][n]), "m") for k in keys], t) for n in FIELDS}


P_ = lambda *v: dict(zip(FIELDS, v))
# baslangic pozu kilic bolumunun son karesiyle ayni (yuz -1: ileri = sola)
RUSH = [(0, P_(73, 206, 1, 3, 3, -22, -14, -135, 61, G, -57, G)),
        (8, P_(88, 213, 13, 8, -6, -33, -8, -158, 76, G, -42, G)),            # iyice coker, geri yuklenir
        (10, P_(70, 205, 30, 9, -14, -30, -12, -165, 62, 262, -60, G)),
        (12, P_(6, 192, 50, 8, -26, -26, -18, -160, 66, 236, -88, 250)),      # uzar
        (13, P_(-60, 188, 54, 6, -30, -8, -36, -120, 58, 240, -92, 236)),
        (15, P_(-196, 190, 50, 8, -28, 42, -22, -40, 50, 244, -94, 232)),     # kesik tam camin onunde
        (17, P_(-330, 200, 38, 10, -18, 50, 26, 24, 62, 262, -84, 246)),
        (19, P_(-380, 212, 22, 12, -8, 40, 42, 44, 64, G, -62, G)),
        (22, P_(-398, 215, 17, 10, -6, 40, 34, 38, 60, G, -66, G)),           # kayarak durur
        (27, P_(-400, 211, 13, 8, -3, 41, 31, 34, 60, G, -67, G))]
REST = [(LAND, P_(-330, 200, 34, 10, -18, 46, 6, -10, 62, 262, -84, 246)),
        (LAND + 2, P_(-376, 213, 23, 12, -9, 42, 38, 36, 64, G, -60, G)),
        (LAND + 5, P_(-398, 216, 17, 11, -6, 42, 36, 42, 60, G, -66, G)),
        (LAND + 10, P_(-400, 209, 10, 6, 0, 42, 32, 34, 59, G, -67, G)),
        (IP - 5, P_(-400, 206, 5, 4, 5, 43, 30, 31, 59, G, -67, G)),          # dogrulur, kilici indirir
        (IP, P_(-400, 206, 4, 4, 6, 43, 30, 30, 59, G, -67, G))]
# havadaki gecisler: (bas, sure, nereden, nereye, yuz)
PASS = [(29, 6, (-440, 214), (40, 40), 1), (37, 5, (55, 20), (-440, 205), -1), (43, 4, (-460, 70), (30, 214), 1),
        (48, 4, (30, 205), (-430, 20), -1)]


def flying(i, t):
    """Havada gecis: kilic geride baslar, onden savrulur; ortasi hizli, uclari yumusak."""
    t0, n, A, C, F = PASS[i]
    v = (t - t0) / n
    w = v * v * (3 - 2 * v)
    up = (C[1] - A[1]) / 200.0
    s = sm(.2, .85, v)
    y = A[1] + (C[1] - A[1]) * w - 26 * math.sin(math.pi * v)
    q = P_(A[0] + (C[0] - A[0]) * w, y, 40 + 16 * up, 10 - 14 * s, -22 + 6 * s, -28 + 78 * s, -24 + 10 * math.sin(math.pi * s) * -3 + 44 * s,
           -170 + 205 * s, 52 - 16 * s, y + 52 + 14 * s, -80, y + 44 - 24 * s)
    return body(F, q, 1 - .5 * s)


# ------------------------------------------------------------------ kesikler (ekran uzayi)
def needle(dr, p, q, w, col, n=9, tip=1.0):
    """Iki ucu sivri uzun cizgi."""
    for i in range(n):
        a, b = i / n, (i + 1) / n
        k = max(tip, w * math.sin(math.pi * (i + .5) / n) ** .8)
        dr.flat((p[0] + (q[0] - p[0]) * a, p[1] + (q[1] - p[1]) * a), (p[0] + (q[0] - p[0]) * b, p[1] + (q[1] - p[1]) * b), k, col)


def through(c, a, L0=330):
    return (c[0] - L0 * math.cos(a), c[1] - L0 * math.sin(a)), (c[0] + L0 * math.cos(a), c[1] + L0 * math.sin(a))


def build(cam):
    """Butun kesikler: (dogum, buyume suresi, p, q, kalinlik) ve yaylar (dogum, merkez, r, a0, a1, w)."""
    r = random.Random(5)
    scr = lambda x, y: cam.proj(cam.view((x, y, 0)))
    cuts, arcs = [], []
    a, b = scr(60, 158), scr(-430, 150)
    cuts.append((14, 4, (a[0] + 90, a[1] - 3), (b[0] - 60, b[1] + 3), 9))
    for t0, n, A, C, F in PASS:
        a, b = scr(A[0], A[1] - 45), scr(C[0], C[1] - 45)
        d = math.atan2(b[1] - a[1], b[0] - a[0])
        k = 120
        cuts.append((t0 + 1, n - 1, (a[0] - k * math.cos(d), a[1] - k * math.sin(d)), (b[0] + k * math.cos(d), b[1] + k * math.sin(d)), 8))
    c0, ang = scr(-142, 176), 0.4
    for i, n in enumerate((1, 0, 1, 1, 1, 2, 1, 2, 2, 3, 3, 4, 4, 5)):
        for _ in range(n):
            ang += 2.39996 + r.uniform(-.25, .25)              # altin aci: yonler ust uste binmez
            c = (c0[0] + r.uniform(-95, 105), c0[1] + r.uniform(-75, 70))
            p, q = through(c, ang, r.uniform(250, 380))
            cuts.append((FLURRY + i, 1, p, q, r.uniform(4.5, 9)))
        if n and i % 2 == 0 or i > 9:
            s = r.uniform(0, math.tau)
            arcs.append((FLURRY + i, (c0[0] + r.uniform(-40, 40), c0[1] + r.uniform(-30, 30)), r.uniform(70, 150), s,
                         s + r.choice((-1, 1)) * r.uniform(1.7, 2.8), r.uniform(8, 14)))
    return cuts, arcs


def draw_cuts(dr, S, t, col=WHITE, thick=None):
    for t0, n, p, q, w in S[0]:
        a = t - t0
        if a < 0:
            continue
        if thick:
            needle(dr, p, q, w * thick, col)
        elif a < n:                                            # ucu ilerler
            k = (a + 1) / (n + (n == 1))
            needle(dr, p, Q.lerp(p, q, min(1.0, k)), w, col)
        else:
            k = w * (1.0, .8, .5, .28)[int(a - n)] if a - n < 4 else 0
            needle(dr, p, q, k, col, tip=1.1) if k > 1.6 else dr.flat(p, q, 1.1, col)
    if thick:
        return
    for t0, c, r, a0, a1, w in S[1]:                           # hilal: savrulma, dort karede kapanir
        a = t - t0
        if 0 <= a < 5:
            f0, f1 = (0, .55) if a < 1 else (0, 1) if a < 2 else ((a - 1) / 4, 1)
            n = 12
            pt = lambda f: (c[0] + r * math.cos(a0 + (a1 - a0) * f), c[1] + r * .72 * math.sin(a0 + (a1 - a0) * f))
            for i in range(n):
                g0, g1 = f0 + (f1 - f0) * i / n, f0 + (f1 - f0) * (i + 1) / n
                dr.flat(pt(g0), pt(g1), max(1, w * (1, 1, .7, .45, .2)[int(a)] * math.sin(math.pi * (i + .6) / (n + .4))), col)


# ------------------------------------------------------------------ sahne parcalari
def roll(t):
    w = lambda a, k: k * math.exp(-(t - a) / 6.0) * math.sin((t - a) * .7) if t > a else 0.0
    return L.tilt(L.END + t) + w(15, -2.6) + sum(w(p[0] + p[1] / 2, 1.5 * p[4]) for p in PASS)


def pane(dr, P, t, mode):
    """mode: 'renk' | 'ters' (siyah zeminde beyaz cizgi) | 'dolu' (beyaz cam, siyah I.G)"""
    L.pane(P, L.END, roll(t))
    if mode == "renk":
        P.draw(dr, float(Y.END))
        L.gouge(dr, P, L.END)
        return
    old, dr.raw = dr.raw, True
    ink, inv = (dr.ink, dr.inv) if mode == "ters" else (dr.inv, dr.ink)
    W, H, c = P.w / 2, P.h / 2, P.c
    A = lambda x, y, z=0.0: P.at(0, (x, y), z)
    n = 22
    for i in range(n):
        x = -W + 4 + (2 * W - 8) * i / (n - 1)
        dr.seg(A(x, -H + 4), A(x, H - 4), 10, inv)
    T = lambda p: A(p[0] - c[0], p[1] - c[1])
    J = {k: T(p) for k, p in P.J.items()}
    for a, b in ((0, 1), (1, 2), (2, 5), (5, 7), (2, 6), (6, 8), (0, 9), (9, 11), (0, 10), (10, 12), (2, 3)):
        dr.seg(J[a], J[b], 14, ink)
    dr.dot(T(P.head), 40, ink)
    for k in (0, 11):
        F = [A(-W, -H, k), A(W, -H, k), A(W, H, k), A(-W, H, k)]
        for a, b in zip(F, F[1:] + F[:1]):
            dr.seg(a, b, 4 if k == 0 else 2, dr.ink)
    dr.raw = old


def mkr(dr, R, h, dv, col):
    if isinstance(dr, Mono):                                   # ayirici kontur: ayni renkte figurler karismasin
        old, dr.raw = dr.raw, True
        for a, b in (("hip", "belly"), ("belly", "chest"), ("chest", "head"), ("s1", "e1"), ("e1", "h1"), ("s2", "e2"), ("e2", "h2"),
                     ("p1", "k1"), ("k1", "f1"), ("p2", "k2"), ("k2", "f2")):
            dr.seg(R[a], R[b], 14, dr.inv, rim=5)
        dr.dot(R["head"], 40, dr.inv, rim=5)
        dr.raw, col = old, WHITE
    L.sword(dr, h, dv, (-dv[1], dv[0], 0.0) if dv[0] > 0 else (dv[1], -dv[0], 0.0))
    for _, fn in sorted(Q.draw_body(dr, R, col, 0), key=lambda q: -q[0]):
        fn()


def streaks(dr, R0, R1, col):
    """Uzama: onceki kareden bu kareye, vucudun kendi renginde incelerek biten dolu kuyruk."""
    for n, w, u in (("head", 24, .35), ("chest", 15, .15), ("belly", 14, .3), ("hip", 14, .1), ("k2", 11, .4), ("f2", 9, .2), ("h1", 9, .45)):
        dr.seg(Q.lerp(R0[n], R1[n], u), R1[n], 1.2, col, wb=w, parts=10)


def actor(t):
    """O karede gorunen MKR: (poz, onceki poz | None)"""
    f = None
    if t < 29:
        f = lambda x: body(-1, keyed(RUSH, x), 1 - .75 * sm(15, 19, x))
    elif t >= LAND:
        f = lambda x: body(-1, keyed(REST, x), .25 * (1 - sm(LAND, LAND + 6, x)))
    for i, p in enumerate(PASS):
        if p[0] <= t <= p[0] + p[1]:
            f = lambda x, i=i: flying(i, x)
    if not f:
        return None, None
    A = f(t)
    lo = LAND if t >= LAND else max([0] + [p[0] for p in PASS if p[0] <= t])
    prev = f(max(lo, t - 1.0))
    fast = math.dist(A[0]["hip"][:2], prev[0]["hip"][:2]) > 30
    return A, prev[0] if fast else None


def world(dr, S, P, t, mode, col, cuts=None, thick=None):
    """Sira: cam, kesikler, Naoya, MKR (kesikler figurlerin arkasinda kalir; kimin kesildigi belli edilmez)."""
    pane(dr, P, t, mode)
    if cuts:
        dr.raw = True
        draw_cuts(dr, cuts, t, col, thick)
        dr.raw = False
    Y.person(dr, S[3], Y.END + L.END + t, None, hair=True)
    A, prev = actor(t)
    if A:
        if prev:
            streaks(dr, prev, A[0], WHITE if isinstance(dr, Mono) else col)
        mkr(dr, *A, col)


def frame(S, P, cuts, t):
    if t < B:
        dr = Q.Draw(Z.cam_at(-84, 146, .66))
        world(dr, S, P, t, "renk", BLACK)
        Y.puff(dr, 128, t - 10, 31, 4, 1.2)
        return Frame(dr.items, tween=1, background=0, camera=None)
    if t < IP:
        k = sum(3 * math.exp(-(t - a) / 1.4) * (-1) ** int(t) for a in (15, 32, 40, 45, 50) if 0 <= t - a < 5)
        dr = Mono(Z.cam_at(CX, CY, SC, 0, (k, -.4 * k)))
        world(dr, S, P, t, "ters", WHITE, cuts)
        return Frame(dr.items, tween=1, background=Z.BG_BLACK, camera=None)
    # ---- impact frame'ler: yalniz siyah ve beyaz
    j = t - IP
    if j < 2:                                                  # ters donmus genis: butun kesikler ayni anda acilir
        dr = Mono(Z.cam_at(CX, CY, SC * (1 + .03 * j)), BLACK)
        world(dr, S, P, IP, "ters", BLACK, cuts, .5)
        return Frame(dr.items, tween=1, background=0, camera=None)
    if j < 4:                                                  # cama yakin: beyaz cam, siyah I.G, kesikler camda siyah
        dr = Mono(Z.cam_at(-142, 176, 1.38 + .07 * (j - 2), -4))
        dr.raw = True
        Z.rays(dr, (200, 150), 30, 135, 34, WHITE, 60 + int(j))
        pane(dr, P, IP, "dolu")
        r = random.Random(9)
        for i in range(9):
            p, q = through((200 + r.uniform(-60, 60), 150 + r.uniform(-90, 90)), i * 2.39996 + .5, 300)
            needle(dr, p, q, r.uniform(4, 9), BLACK)
        return Frame(dr.items, tween=1, background=Z.BG_BLACK, camera=None)
    if j < 6:                                                  # MKR'ye yakin: beyaz zeminde siluet, isinlar arkadan
        dr = Mono(Z.cam_at(-440, 158, 1.22 + .07 * (j - 4), 5), BLACK)
        dr.raw = True
        Z.rays(dr, (215, 120), 28, 150, 28, BLACK, 80 + int(j))
        dr.raw = False
        A, _ = actor(IP)
        mkr(dr, *A, BLACK)
        return Frame(dr.items, tween=1, background=0, camera=None)
    dr = Mono(Z.cam_at(CX, CY, SC))                            # tek yatay kesik, incelerek kalir
    dr.raw = True
    w = (24, 15, 8, 4, 2, 1.4)[min(5, int(j - 6))]
    needle(dr, (-160, 161), (560, 143), w, WHITE, 24)
    return Frame(dr.items, tween=1, background=Z.BG_BLACK, camera=None)


def setup():
    S, P, M, start = L.setup()
    N, e = S[3], Y.END + L.END
    k = lambda t, **ch: N.k(e + t, **ch)
    k(2, **{n: N.v(n, e) for n in ("x", "y", "lean", "chest", "neck", "u1", "b1", "u2", "b2")})
    k(9, x=-299, lean=-19, chest=-6, neck=2)
    k(B + 3, x=-300, y=207, lean=24, chest=16, neck=16, u1=-38, b1=112, u2=-50, b2=104)    # comelip basini korur
    k(B + 30, x=-300, y=209, lean=27, chest=18, neck=17)
    k(LAND + 8, x=-300, y=209, lean=27, chest=18, neck=17)
    k(IP, x=-300, y=206, lean=22, chest=14, neck=2)            # ses kesilince basini azicik kaldirir
    N.sim = None
    N.build(Y.END, e + END + 2)
    return S, P, build(Z.cam_at(CX, CY, SC))


def frames_new():
    S, P, cuts = setup()
    return [frame(S, P, cuts, float(t)) for t in range(1, END + 1)]
