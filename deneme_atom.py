"""
MKR vs I.G – deneme, 6. bolum: ATOMIK KESIK (deneme.py bunu kilic bolumunun arkasina ekler).

3B cekim MKR firladigi AN kesilir; atilma burada, 2B siyah dunyada ayni hizla surer (ilk kesik pesinden cizilir). MKR indigi
yerde donar, hicbir yeri oynamaz; kesikler kendiliginden cikar. Ilk kesik okunur ve durur; sonra hizlanip cogalir, incelip havada ip gibi kalir.
IP: yalniz siyah-beyaz impact frame'ler. Son: tek yatay cizgi (Naoya'nin belinden gecen ilk kesik).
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
FLURRY, FIN, IP, END = 53, 68, 84, 90
CX, CY, SC = -348.0, 142.0, 0.70                               # sabit kamera (sonuc sahnesiyle ayni)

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


HOME = L.HOME                                                  # atilmanin indigi yer (Naoya'nin otesi); ayaklar SABIT


# ------------------------------------------------------------------ MKR
FIELDS = ("x", "y", "lean", "chest", "neck", "hx", "hy", "sw", "ax", "ay", "bx", "by")


def body(face, q, grip=1.0):
    """q: kalca x y; egimler; el (gogse gore, ileri +); kilic acisi (yuz uzayi: 0 ileri, -90 yukari, 180 geri);
    on ayak a, arka ayak b (HOME'a gore, ileri +, y dunya)."""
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
        m, e = D.limb((q["x"] * F, q["y"]), (HOME * F + q[k + "x"], q[k + "y"]), 50, 50, -1)
        R["k" + n], R["f" + n] = (m[0] * F, m[1], 0.0), (e[0] * F, e[1], 0.0)
    s = math.radians(q["sw"])
    dv = (F * math.cos(s), math.sin(s), 0.0)
    h = add(R["chest"], (F * q["hx"], q["hy"], 0))
    R["e1"], R["h1"] = Q.ik3(R["s1"], h, 38, 40, (-F * .5, 1.0, 0.0))
    free = add(R["chest"], (-F * 34, 54, 0))
    h2 = Q.lerp(free, add(R["h1"], dv, -13), grip)
    R["e2"], R["h2"] = Q.ik3(R["s2"], h2, 38, 40, (-F * .7, 1.0, 0.0))
    return R, R["h1"], dv


P_ = lambda *v: dict(zip(FIELDS, v))
FEET = (60, G, -60, G)
POSE = P_(HOME, 207, 20, 10, -9, 42, 26, 42, *FEET)            # atilmanin son karesiyle ayni; MKR bundan sonra HIC oynamaz
CUTS = (1, 17, 25, 32, 38, 43, 47, 50)                         # tek tek okunan kesiklerin anlari; sonra FLURRY
STILL = body(-1, POSE)
DASH = [(0, -14, -36, -110), (1, 54, -32, -38), (2, 56, 0, 5), (3, 45, 14, 28), (L.LAND - L.LUNGE, 42, 26, 42)]    # t, el, kilic acisi


def actor(M, t):
    """3B cekimdeki hareketin devami (M: kilic bolumunun MKR'si); inince STILL."""
    u = L.LUNGE + t
    if u >= L.LAND:
        return STILL
    v = lambda n: M.v(n, u)
    hx, hy, sw = (D.curve([(q[0], q[i], "m") for q in DASH], t) for i in (1, 2, 3))
    return body(-1, P_(v("x"), v("y"), v("lean"), v("chest"), v("neck"), hx, hy, sw,
                       HOME - v("f1x"), v("f1y"), HOME - v("f2x"), v("f2y")))


def rush(dr, M, t):
    """Atilirken govdenin arkasinda incelen dolu kuyruklar; inince ayak dibinde kisa fren cizgileri."""
    if t >= 8:
        return
    r, R1 = random.Random(int(t)), actor(M, t)[0]
    R0 = actor(M, t - 1.0)[0] if t >= 1 else R1
    for n, w, a in (("head", 24, .2), ("chest", 14, .1), ("hip", 14, 0), ("k2", 11, .3)):
        if math.dist(R0[n], R1[n]) > 14:
            dr.seg(Q.lerp(R0[n], R1[n], a - .5), R1[n], 1.2, WHITE, wb=w, parts=10)
    if t >= 4:
        for q in ("f1", "f2"):
            for _ in range(int(8 - t)):
                x, l = R1[q][0] + r.uniform(0, 34), r.uniform(8, 24)
                dr.seg((x, 264, 0), (x + l, 264 - r.uniform(2, 14), 0), 3, WHITE, wb=1, parts=3)


# ------------------------------------------------------------------ kesikler (ekran uzayi)
def needle(dr, p, q, w, col, n=9, tip=1.0):
    """Iki ucu sivri uzun cizgi."""
    for i in range(n):
        a, b = i / n, (i + 1) / n
        k = max(tip, w * math.sin(math.pi * (i + .5) / n) ** .8)
        dr.flat((p[0] + (q[0] - p[0]) * a, p[1] + (q[1] - p[1]) * a), (p[0] + (q[0] - p[0]) * b, p[1] + (q[1] - p[1]) * b), k, col)


def through(c, a, L0=330):
    return (c[0] - L0 * math.cos(a), c[1] - L0 * math.sin(a)), (c[0] + L0 * math.cos(a), c[1] + L0 * math.sin(a))


_scr = lambda x, y, c=Z.cam_at(CX, CY, SC): c.proj(c.view((x, y, 0)))
FINAL = (_scr(60, 165), _scr(-760, 182.8))                    # ilk kesigin ayni dogrusu


def build(cam, M):
    """Butun kesikler: (dogum, buyume suresi, p, q, kalinlik) ve yaylar (dogum, merkez, r, a0, a1, w)."""
    r = random.Random(5)
    scr = lambda x, y: cam.proj(cam.view((x, y, 0)))
    cuts, arcs = [], []
    a, b = scr(-10, 166.6), scr(-590, 179)                       # ilk kesik: camin ve Naoya'nin belinden gecer
    cuts.append((1, 4, a, b, 10))
    c0 = scr(-250, 168)
    for m, t0 in enumerate(CUTS[1:]):
        d = (.42, -.95, 2.3, .12, -.5, 1.25, -1.9)[m]
        p, q = through((c0[0] + (20, -35, 45, 0, -50, 60, 10)[m], c0[1] + (0, -20, 10, 45, 15, 0, -30)[m]), d, 340)
        cuts.append((t0, 2, p, q, 8))
    ang = 0.4
    for i, n in enumerate((1, 0, 1, 1, 1, 2, 1, 2, 2, 3, 3, 4, 4, 5)):
        for _ in range(n):
            ang += 2.39996 + r.uniform(-.25, .25)              # altin aci: yonler ust uste binmez
            c = (c0[0] + r.uniform(-105, 105), c0[1] + r.uniform(-75, 70))
            p, q = through(c, ang, r.uniform(250, 380))
            cuts.append((FLURRY + i, 1, p, q, r.uniform(4.5, 9)))
        if n and i % 2 == 0 or i > 9:
            s = r.uniform(0, math.tau)
            arcs.append((FLURRY + i, (c0[0] + r.uniform(-40, 40), c0[1] + r.uniform(-30, 30)), r.uniform(70, 150), s,
                         s + r.choice((-1, 1)) * r.uniform(1.7, 2.8), r.uniform(8, 14)))
    return cuts, arcs, M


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
    return L.tilt(L.LUNGE + t) + w(2, -1.2) + sum(w(a, -1.3) for a in CUTS[1:])


def pane(dr, P, t, mode):
    """mode: 'renk' | 'ters' (siyah zeminde beyaz cizgi) | 'dolu' (beyaz cam, siyah I.G)"""
    L.pane(P, L.LUNGE, roll(t))
    if mode == "renk":
        P.draw(dr, float(Y.END))
        L.gouge(dr, P, L.LUNGE)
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


def mkr(dr, R, h, dv, col, weapon=L.sword):
    if isinstance(dr, Mono):                                   # ayirici kontur: ayni renkte figurler karismasin
        old, dr.raw = dr.raw, True
        for a, b in (("hip", "belly"), ("belly", "chest"), ("chest", "head"), ("s1", "e1"), ("e1", "h1"), ("s2", "e2"), ("e2", "h2"),
                     ("p1", "k1"), ("k1", "f1"), ("p2", "k2"), ("k2", "f2")):
            dr.seg(R[a], R[b], 14, dr.inv, rim=5)
        dr.dot(R["head"], 40, dr.inv, rim=5)
        dr.raw, col = old, WHITE
    if weapon:
        weapon(dr, h, dv, (-dv[1], dv[0], 0.0) if dv[0] > 0 else (dv[1], -dv[0], 0.0))
    for _, fn in sorted(Q.draw_body(dr, R, col, 0), key=lambda q: -q[0]):
        fn()


def world(dr, S, P, t, mode, col, cuts=None, thick=None):
    """Sira: cam, kesikler, Naoya, MKR (kesikler figurlerin arkasinda kalir; kimin kesildigi belli edilmez)."""
    pane(dr, P, t, mode)
    if cuts:
        dr.raw = True
        draw_cuts(dr, cuts, t, col, thick)
        dr.raw = False
    Y.person(dr, S[3], Y.END + L.LUNGE + t, None, hair=True)
    if cuts:
        dr.raw = True
        rush(dr, cuts[2], t)
        dr.raw = False
    mkr(dr, *(actor(cuts[2], t) if cuts else STILL), col)


def frame(S, P, cuts, t):
    # Kamera bu sahnede de impact frame'lerde de HIC oynamaz. Sarsinti impact frame'lerden SONRA (sonuc sahnesinde).
    cam, j = Z.cam_at(CX, CY, SC), int(t - IP)
    if j < 0:
        dr = Mono(cam)
        world(dr, S, P, t, "ters", WHITE, cuts)
        return Frame(dr.items, tween=1, background=Z.BG_BLACK, camera=None)
    c0 = _scr(-250, 172)
    if j == 0:                                                 # birer karelik impact frame'ler: 1) ters donmus, butun kesikler acik
        dr = Mono(cam, BLACK)
        world(dr, S, P, IP, "ters", BLACK, cuts, .5)
        return Frame(dr.items, tween=1, background=0, camera=None)
    if j == 1:                                                 # 2) siyah zemin, cam bembeyaz, isinlar
        dr = Mono(cam)
        dr.raw = True
        Z.rays(dr, c0, 34, 165, 34, WHITE, 60)
        dr.raw = False
        world(dr, S, P, IP, "dolu", WHITE)
        return Frame(dr.items, tween=1, background=Z.BG_BLACK, camera=None)
    if j == 2:                                                 # 3) beyaz zemin, siluetler, kalin uc kesik
        dr = Mono(cam, BLACK)
        dr.raw = True
        Z.rays(dr, c0, 30, 175, 30, BLACK, 80)
        for a, w in ((-.62, 26), (.5, 20), (2.0, 15)):
            needle(dr, *through(c0, a, 420), w, BLACK, 20)
        dr.raw = False
        world(dr, S, P, IP, "ters", BLACK)
        return Frame(dr.items, tween=1, background=0, camera=None)
    dr = Mono(cam)                                             # 4) tek yatay kesik, incelerek kalir
    dr.raw = True
    needle(dr, *FINAL, (24, 12, 5, 2, 1.4)[min(4, j - 3)], WHITE, 24)
    return Frame(dr.items, tween=1, background=Z.BG_BLACK, camera=None)


def setup():
    S, P, M, start = L.setup()
    N, e = S[3], Y.END + L.LUNGE
    k = lambda t, **ch: N.k(e + t, **ch)
    k(30, x=-307, y=209, lean=27, chest=18, neck=17)
    k(FIN + 8, x=-307, y=209, lean=27, chest=18, neck=17)
    k(IP, x=-307, y=206, lean=22, chest=14, neck=4)            # ses kesilince basini azicik kaldirir
    after(N, e + END)
    N.sim = None
    N.build(Y.END, e + END + 175)
    return S, P, build(Z.cam_at(CX, CY, SC), M)


def after(N, e):
    """Sonuc sahnesi anahtarlari deneme_sonuc'ta doldurulur."""
    import deneme_sonuc
    deneme_sonuc.naoya_keys(N, e)


def frames_new():
    S, P, cuts = setup()
    return [frame(S, P, cuts, float(t)) for t in range(1, END + 1)]
