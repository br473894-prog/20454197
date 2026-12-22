"""
MKR vs I.G – deneme, 2. bolum: SERI YUMRUK, cok acili 3B kamera (deneme.py bunu sona ekler).

Iskelet gercekten 3 boyutlu: Fig'in yandan pozu derinlige tasinir (omuz ve kalca genisligi, govde
burulmasi, yana savrulma). Perspektif kamera her uzvu izdusurur; uzuvlar kullanicinin "çıbuk"
figuruyle, kameraya yaklastikca kalinlasan parcalar halinde ve derinlik sirasiyla cizilir.
Yumruklar 3B'de omuz/cene onunden hedefe DUZ CIZGIDE gider.

Cekimler (yerel zaman s, 18 fps):
  A   0- 17  yandan baslar (onceki karenin aynisi), kamera MKR'nin arkasina doner; MKR iceri dalar
  B  18- 35  MKR'nin omzunun ustunden: bir, iki, bir, iki, bir (sayilabilir)
  C  36- 53  I.G'nin gozunden: yumruklar kameraya gelir, hizlanir
  D  54- 75  alcak acidan I.G'nin arkasindan dolanan kamera: kollar yelpaze
  E  76- 87  tepeden, donerek
  F  88-109  yandan: son yumruk, I.G sersem; MKR son darbe icin kolunu geri ceker
"""
import math
import random

import deneme as D
from pivot_format import Frame

T0 = D.T_END
N = 114
CUTS = (0, 18, 36, 54, 76, 88)
HITS = [20, 24, 28, 31, 34, 37, 40, 42, 44, 46, 48] + list(range(49, 93)) + [95]
RED = (0xE0, 0x00, 0x00)
WHITE = (255, 255, 255)
RIM = 2.0          # dis cizgi: ekranda her yanda 1 px, kamera yaklassa da kalinlasmaz


def add(a, b, k=1.0):
    return (a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k)


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def norm(a):
    d = math.sqrt(dot(a, a)) or 1e-9
    return (a[0] / d, a[1] / d, a[2] / d)


def lerp(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def smooth(a, b, t):
    u = max(0.0, min(1.0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def ik3(root, end, L1, L2, pole):
    v = sub(end, root)
    d = min(max(math.sqrt(dot(v, v)), 1e-6), L1 + L2 - 0.01)
    n = norm(v)
    a = (L1 * L1 + d * d - L2 * L2) / (2 * d)
    h = math.sqrt(max(L1 * L1 - a * a, 0.0))
    p = norm(sub(pole, tuple(c * dot(pole, n) for c in n)))
    return add(add(root, n, a), p, h), add(root, n, d)


# ------------------------------------------------------------------ hareket
def before(s):
    return [(j, h) for j, h in enumerate(HITS) if h <= s]


def drift(s):
    """I.G her darbede biraz geri kayar."""
    return -sum(0.7 * min(1.0, (s - h) / 1.5 + 0.4) for _, h in before(s))


def follow(s):
    """MKR ona cekim degisimlerinde yetisir (basan ayagi kaymaz)."""
    c = max(c for c in CUTS if c <= s)
    return drift(c)


def scene():
    O, K = D.scene()
    k, o = (lambda s, **q: K.k(T0 + s, **q)), (lambda s, **q: O.k(T0 + s, **q))
    # MKR iceri dalar: iki hizli adim, ayaklar genis basar, alcalir
    k(2, x=251, y=187, lean=8, chest=7, neck=0)
    K.step("f2", T0 + 2, T0 + 7, 176, lift=10)
    K.step("f1", T0 + 5, T0 + 11, 206, lift=12)
    K.step("f2", T0 + 9, T0 + 14, 119, lift=9)
    k(8, x=200, y=182, lean=22, chest=9, neck=-14)
    k(14, x=158, y=191, lean=10, chest=8, neck=-8)
    k(17, x=160, y=194, lean=7, chest=7, neck=-6)
    k(20, x=155, y=192, lean=13, chest=8, neck=-10)
    k(36, x=151, y=192, lean=14, chest=9, neck=-12)
    k(48, x=142, y=191, lean=20, chest=11, neck=-18)
    k(93, x=141, y=191, lean=21, chest=11, neck=-18)
    # son yumruk ve geri cekilis
    k(95, x=139, y=192, lean=21, chest=11, neck=-17)
    k(97, x=140, y=192, lean=20, chest=10, neck=-15)
    k(103, x=171, y=186, lean=-9, chest=-9, neck=9)
    k(106, x=180, y=188, lean=-15, chest=-13, neck=19)
    k(113, x=183, y=189, lean=-18, chest=-14, neck=22)
    # I.G gardini tutmaya calisir, ilk yumruklarda kollari duser
    o(5, x=50, y=183, lean=8, chest=7, neck=-6, **D.GUARD)
    o(14, x=48, y=183, lean=7, chest=6, neck=-5, u1=88, b1=104, u2=66, b2=96)
    o(20, x=47, y=182, lean=4, chest=4, neck=-2, u1=102, b1=66, u2=80, b2=72)
    o(27, x=47, y=182, lean=3, chest=3, neck=-2, u1=112, b1=34, u2=90, b2=46)
    o(60, x=46, y=184, lean=-5, chest=-3, neck=-4, u1=116, b1=30, u2=94, b2=40)
    o(93, x=46, y=186, lean=-5, chest=-3, neck=-4, u1=112, b1=26, u2=96, b2=34)
    o(95, x=45, y=185, lean=-6, chest=-4, neck=-5)
    o(97, x=41, y=184, lean=-17, chest=-9, neck=-12)
    o(103, x=40, y=188, lean=-4, chest=4, neck=10, u1=100, b1=20, u2=88, b2=26)
    o(113, x=41, y=191, lean=6, chest=10, neck=16, u1=94, b1=16, u2=84, b2=22)
    return O, K


def shake(s):
    """Darbe tepkisi: (bas yana, bas geri, burulma); yon yumrugun tarafina gore degisir, soner."""
    side = back = tw = 0.0
    for j, h in before(s):
        a = s - h
        w = 1.0 if h < 49 else 0.62
        if h == 95:
            w = 1.5
        sg = 1 if j % 2 else -1
        side += sg * 13 * w * math.exp(-a / 1.6)
        tw += sg * 24 * w * math.exp(-a / 2.0)
        back += 9 * w * math.exp(-a / 1.8) * (0.45 if a < 0.5 else 1.0)
    return side, min(back, 16), tw


def body(F, s, who):
    """Yandan pozu 3B'ye tasir. Donen: eklem adi -> nokta."""
    t = T0 + s
    J2 = F.joints(t)
    dx = drift(s) if who == "O" else follow(s)
    fw = (F.face, 0.0, 0.0)
    P = {j: (p[0] + dx, p[1], 0.0) for j, p in J2.items()}
    side, back, tw = shake(s) if who == "O" else (0.0, 0.0, twist(s))
    if who == "O":
        for j, w in ((1, 0.15), (2, 0.45), (3, 1.0), (4, 0.75), (5, 0.45), (6, 0.45), (7, 0.2), (8, 0.2)):
            P[j] = (P[j][0] - F.face * back * w, P[j][1] + 0.12 * abs(side) * w, side * w)
    c, q = math.cos(math.radians(tw)), math.sin(math.radians(tw))
    R = {"hip": P[0], "belly": P[1], "chest": P[2], "head": lerp(P[3], P[4], 0.5)}
    for n, e, h, sg in (("1", 5, 7, 1), ("2", 6, 8, -1)):
        off = (sg * 12 * q * F.face, 0.0, sg * 12 * c)
        R["s" + n] = add(P[2], off)
        R["e" + n], R["h" + n] = add(P[e], off), add(P[h], off)
    for n, k, f, sg in (("1", 9, 11, 1), ("2", 10, 12, -1)):
        R["p" + n] = add(P[0], (0, 0, sg * 7))
        R["k" + n], R["f" + n] = add(P[k], (0, 0, sg * 10)), add(P[f], (0, 0, sg * 13))
    R["fw"] = fw
    return R


def ext(hand, s):
    """Yumrugun uzanmasi 0..1 ve hedef sirasi. Cikis hizlanir, donus yumusak."""
    best, idx = 0.0, None
    for j, h in enumerate(HITS):
        if (j % 2 == 0) != (hand == "2"):
            continue
        gap = 4 if h < 37 else 3 if h < 44 else 2 if h < 49 else 1
        if h == 95:
            gap = 4
        a = s - h
        out, hold, ret = {4: (2, .6, 3.2), 3: (1.6, .3, 2.6), 2: (1.3, .1, 1.9), 1: (1, 0, 1)}[gap]
        if -out < a <= 0:
            v = ((a + out) / out) ** 1.8
        elif 0 < a <= hold:
            v = 1.0
        elif hold < a < hold + ret:
            u = (a - hold) / ret
            v = 1 - u * u * (3 - 2 * u)
        else:
            continue
        if v > best:
            best, idx = v, j
    return best, idx


def twist(s):
    """Omuzlar yumrugu surer: +1 taraf (kol 1) one gelince pozitif."""
    v = 26 * (ext("1", s)[0] - ext("2", s)[0])
    return v * (1 - smooth(97, 100, s)) - 48 * smooth(98, 106, s)


def target(O, j, s):
    """Yumruk hedefi: cogunlukla yuz, arada gogus ve karin."""
    R = body(O, s, "O")
    r = random.Random(j * 13 + 5)
    part = "head" if j < 9 or j == len(HITS) - 1 else r.choice(("head", "head", "chest", "belly"))
    sg = 1 if j % 2 else -1
    return add(R[part], (15 if part == "head" else 9, r.uniform(-3, 5), sg * 3))


def arms(O, K, R, s):
    """MKR'nin kollari: gard noktasindan hedefe duz cizgi, 3B IK (dirsek asagi-geri)."""
    F2 = {"1": R["h1"], "2": R["h2"]}
    w = smooth(7, 14, s)
    for n, sg in (("1", 1), ("2", -1)):
        c = R["s" + n]
        fw = R["fw"]
        g = add(add(c, fw, 27 if n == "2" else 21), (0, -7, -sg * 5))
        p = lerp(F2[n], g, w)
        v, j = ext(n, s)
        if j is not None:
            p = lerp(p, target(O, j, s), v)
        if n == "2":                                          # gerilme: on kol rakibi nisan alir
            p = lerp(p, add(add(c, fw, 71), (0, 4, 0)), smooth(98, 106, s))
        R["e" + n], R["h" + n] = ik3(c, p, 38, 40, (-fw[0] * 0.45, 1.0, sg * 0.35))
    if s > 97:
        # gerilme: arka kol omuzdan geriye acilir, neredeyse duz; aciyla doner (dirsek savrulmaz)
        f, c, e, h = R["fw"][0], R["s1"], R["e1"], R["h1"]
        u0 = math.degrees(math.atan2(e[1] - c[1], (e[0] - c[0]) * f)) % 360
        w0 = math.degrees(math.atan2(h[1] - e[1], (h[0] - e[0]) * f))
        k = smooth(97, 106, s)
        u = u0 + (184 + 4 * smooth(106, 113, s) - u0) * k
        b = (u0 - w0) % 360 * (1 - k) + 26 * k
        z = (1 - k)
        R["e1"] = add(c, (38 * f * math.cos(math.radians(u)), 38 * math.sin(math.radians(u)), (e[2] - c[2]) * z))
        R["h1"] = add(R["e1"], (40 * f * math.cos(math.radians(u - b)), 40 * math.sin(math.radians(u - b)),
                                (h[2] - e[2]) * z))
    return R


def ghosts(O, R, s):
    """Hizli bolumde her omuzdan cikan yari saydam kol kopyalari (ora ora yelpazesi)."""
    if not 49 <= s <= 92:
        return []
    r = random.Random(int(s) * 31)
    T = body(O, s, "O")
    out = []
    for m in range(6):
        n, sg = ("1", 1) if m % 2 else ("2", -1)
        c = R["s" + n]
        a = (m // 2) - 1
        p = add(lerp(T["head"], T["belly"], (a + 1) / 2.0 * 0.9 + r.uniform(-.1, .1)),
                (12, 0, sg * (6 + 11 * abs(a)) + r.uniform(-5, 5)))
        p = lerp(c, p, r.uniform(0.72, 1.0))
        e, h = ik3(c, p, 38, 40, (0.4, 1.0, sg * (0.5 + 0.3 * a)))
        out.append((c, e, h, 120 + 22 * (m // 2)))
    return out


# ------------------------------------------------------------------ kamera
class Cam:
    """az: 0 yandan, +90 MKR'nin arkasi, -90 I.G'nin arkasi; el > 0 yukaridan."""

    def __init__(self, T, az, el, dist, scale, roll=0.0, shift=(0, 0)):
        a, e = math.radians(az), math.radians(el)
        self.C = add(T, (math.sin(a) * math.cos(e), -math.sin(e), -math.cos(a) * math.cos(e)), dist)
        self.set(T, dist * scale, roll, shift)

    def set(self, T, f, roll, shift):
        self.f, self.roll, self.shift = f, math.radians(roll), shift
        self.n = norm(sub(T, self.C))
        self.r = norm(cross((0, 1, 0), self.n))
        self.d = cross(self.n, self.r)

    def view(self, p):
        v = sub(p, self.C)
        return (dot(v, self.r), dot(v, self.d), dot(v, self.n))

    def proj(self, v):
        x, y = self.f * v[0] / v[2], self.f * v[1] / v[2]
        c, q = math.cos(self.roll), math.sin(self.roll)
        return (200 + self.shift[0] + c * x - q * y, 150 + self.shift[1] + q * x + c * y)


def camera(O, s):
    """Cekime gore kamera. Donen: (Cam, cekim adi, 3B gucu 0..1)."""
    j = [h for _, h in before(s)]
    kick = (0, 0)
    if j and s - j[-1] < 2:
        a = (4.5 if j[-1] < 49 else 2.2) * math.exp(-(s - j[-1]) / 0.9) * (1 if len(j) % 2 else -1)
        kick = (a, -0.5 * abs(a))
    mid = (100 + drift(s), 150.0, 0.0)
    if s < 18:
        u = smooth(1, 17.5, s)
        T = lerp((200, 150, 0), (88 + drift(s), 122, 0), u)
        return Cam(T, 52 * u, 24 * u, 1600 * (1 - u) ** 2 + 250 * (1 - (1 - u) ** 2), 1 + 0.2 * u), "A", u
    if s < 36:
        u = (s - 18) / 18
        return Cam((88 + drift(s), 122, 0), 52 - 14 * u, 24 - 5 * u, 235 - 25 * u, 1.2 + .12 * u, 0, kick), "B", 1
    if s < 54:
        u = (s - 36) / 18
        H = add(body(O, 35, "O")["head"], (-22 + drift(s) - drift(35), 0, 0))
        c = Cam((0, 0, 0), 0, 0, 1, 1)
        side = shake(s)[0]
        c.C = add(H, (0, 2, side * 0.35))
        c.set(add(H, (100, 30, side * 0.2)), 250 + 50 * u, side * 0.7, kick)
        return c, "C", 1
    if s < 76:
        u = (s - 54) / 22
        return Cam(add(mid, (0, -8, 0)), -150 + 134 * u, -8 + 16 * u + 44 * math.sin(math.pi * u) ** 1.5, 300, 1.12 + 0.14 * math.sin(math.pi * u),
                   -5 + 8 * u, kick), "D", 1
    if s < 88:
        u = (s - 76) / 12
        return Cam((92 + drift(s), 120, 0), -12, 78, 300, 1.35 + .15 * u, -24 + 48 * u, kick), "E", 1
    u = smooth(88, 108, s)
    T = lerp((92 + drift(s), 128, 0), (120 + drift(s), 150, 0), u)
    return Cam(T, -34 * (1 - u), 8 * (1 - u), 280 + 1320 * u ** 2, 1.3 - 0.3 * u, 0, kick), "F", 1 - u


# ------------------------------------------------------------------ cizim
class Draw:
    NEAR = 14.0

    def __init__(self, cam):
        self.cam, self.items, self.id = cam, [], 93000

    def seg(self, a, b, w, col, tr=0, wb=None, parts=1, lim=260, rim=0.0):
        """3B parca -> perspektif kalinlikli çıbuklar."""
        A, B = self.cam.view(a), self.cam.view(b)
        if A[2] < self.NEAR and B[2] < self.NEAR:
            return
        if A[2] < self.NEAR:
            A = lerp(B, A, (B[2] - self.NEAR) / (B[2] - A[2]))
        if B[2] < self.NEAR:
            B = lerp(A, B, (A[2] - self.NEAR) / (A[2] - B[2]))
        wb = w if wb is None else wb
        # kalinlik az degisiyorsa tek parca (kenar dalgalanmasin), cok degisiyorsa ince parcalar
        ra, rb = w / A[2], wb / B[2]
        px = abs(ra - rb) * self.cam.f
        parts = 1 if parts == 1 else max(1, min(14, int(math.ceil(px / 1.6))))
        for i in range(parts):
            p, q = lerp(A, B, i / parts), lerp(A, B, (i + 1) / parts)
            z = (p[2] + q[2]) / 2
            ww = w + (wb - w) * (i + .5) / parts
            P, Q = self.cam.proj(p), self.cam.proj(q)
            if max(P[0], Q[0]) < -200 or min(P[0], Q[0]) > 600 or max(P[1], Q[1]) < -200 or min(P[1], Q[1]) > 500:
                continue
            self.flat(P, Q, min(ww * self.cam.f / z, lim) + rim, col, tr)

    def flat(self, P, Q, w, col, tr=0):
        self.id += 1
        self.items.append(D.line(self.id, P, Q, w, col, tr))

    def dot(self, p, d, col, tr=0, rim=0.0):
        self.seg(p, add(p, (0.01, 0, 0)), d, col, tr, rim=rim)


def limb(dr, pts, col, edge, fist=0.0, tr=0, w=14.0):
    """Bir uzuv: once ince beyaz kenar (ust uste binince ayrilsin), sonra dolgu."""
    a, b, c = pts
    if edge > 0.05 and not tr:
        r = RIM * min(1.0, edge * 2)
        dr.seg(lerp(a, b, 0.45), b, w, WHITE, parts=2, rim=r)
        dr.seg(b, c, w, WHITE, parts=3, rim=r)
        if fist:
            dr.dot(c, w + fist, WHITE, rim=r)
    n = 1 if tr else 4
    dr.seg(a, b, w, col, tr, parts=n)
    dr.seg(b, c, w, col, tr, parts=n)
    if fist and not tr:
        dr.dot(c, w + fist, col)


def draw_body(dr, R, col, persp, arms_first=(), eyes=0.0):
    """Gruplar kameraya uzakliga gore siralanir."""
    z = lambda *p: sum(dr.cam.view(q)[2] for q in p) / len(p)
    fist = 5.0 * persp
    g = []

    def torso():
        dr.seg(R["hip"], R["belly"], 14, col, parts=2)
        dr.seg(R["belly"], R["chest"], 14, col, parts=2)
        dr.seg(R["s1"], R["s2"], 14, col, parts=2)
        dr.seg(R["p1"], R["p2"], 14, col, parts=1)
        dr.seg(R["chest"], R["head"], 14, col, parts=2)

    def head():
        if persp > 0.05:
            dr.dot(R["head"], 40, WHITE, rim=RIM * min(1.0, persp * 2))
        dr.seg(R["chest"], lerp(R["chest"], R["head"], 0.75), 13, col)
        dr.dot(R["head"], 40, col)
        to = norm(sub(dr.cam.C, R["head"]))
        if eyes > 0 and dot(to, R["fw"]) > 0.35:
            for sg in (-1, 1):
                p = add(add(R["head"], R["fw"], 17), (0, -2, sg * 7))
                dr.seg(add(p, (0, -3, sg * 4)), add(p, (0, 1.5, -sg * 2)), 4.2, RED, int(255 * (1 - eyes)))
    g.append((z(R["hip"], R["chest"]), torso))
    g.append((z(R["head"]) - 0.5, head))
    for n in ("1", "2"):
        A = (R["s" + n], R["e" + n], R["h" + n])
        L = (R["p" + n], R["k" + n], R["f" + n])
        g.append((z(*A), lambda A=A: limb(dr, A, col, persp, fist)))
        g.append((z(*L), lambda L=L: limb(dr, L, col, persp)))
    return g


def star(dr, p, size, seed, tr=0):
    v = dr.cam.view(p)
    if v[2] < 40:
        return
    P, r = dr.cam.proj(v), random.Random(seed)
    for m in range(6):
        a = math.tau * m / 6 + r.uniform(-.3, .3)
        c, q, r1 = math.cos(a), math.sin(a), size * r.uniform(0.85, 1.3)
        dr.flat((P[0] + .6 * size * c, P[1] + .6 * size * q), (P[0] + r1 * c, P[1] + r1 * q), 3.2, (0, 0, 0), tr)


def speed(dr, seed, tr):
    """Bakis acisinda kenarlardan merkeze hiz cizgileri."""
    r = random.Random(seed)
    for _ in range(14):
        a = r.uniform(0, math.tau)
        c, q = math.cos(a), math.sin(a)
        r0 = r.uniform(165, 205)
        dr.flat((200 + r0 * c, 150 + r0 * q), (200 + 290 * c, 150 + 290 * q), r.uniform(2, 5), (0x60, 0x60, 0x60), tr)


def frame(O, K, s):
    cam, shot, persp = camera(O, s)
    dr = Draw(cam)
    RO = body(O, s, "O")
    RK = arms(O, K, body(K, s, "K"), s)
    if shot == "C" and s in HITS:
        speed(dr, s, 90)
    g = draw_body(dr, RK, D.BLACK, persp, eyes=persp if s >= 14 else 0)
    if shot != "C":
        g += draw_body(dr, RO, D.IG_COL, persp)
    for (a, e, h, tr) in ghosts(O, RK, s):
        zz = sum(cam.view(q)[2] for q in (a, e, h)) / 3
        g.append((zz + 3, lambda A=(a, e, h), tr=tr: limb(dr, A, (0x18, 0x18, 0x18), 0, tr=tr)))
    for _, fn in sorted(g, key=lambda q: -q[0]):
        fn()
    if s in HITS and shot != "C":
        j = HITS.index(s)
        if s < 49 or s % 2 == 0 or s == 95:
            star(dr, RK["h2" if j % 2 == 0 else "h1"], 30 if s == 95 else 22 if s < 49 else 16, s)
    return Frame(dr.items, tween=1, background=0, camera=None)


def frames_new():
    O, K = scene()
    out = []
    for s in range(1, N):
        out.append(frame(O, K, float(s)))
        if s == 95:                                           # son yumrukta kisa, yavas akan durus
            out += [frame(O, K, 95.0), frame(O, K, 95.1)]
    return out
