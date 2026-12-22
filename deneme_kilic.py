"""
MKR vs I.G – deneme, 5. bolum: KILIC (deneme.py bunu Naoya bolumunun arkasina ekler).

Cekim 1 (sabit, yandan): MKR kafasini kasir; kasimanin ortasinda onune kilic saplanir, eli kafasinda donar,
  kilica bakar, yukari bakar, kilici ceker.
Ayni cekimde cama YURUR (kesmede yer degistirmez).
Cekim 2 (sabit, yandan, 2B): kilici camin YAN KENARINA vurur, seker, kenar boyunca asagi surter; kivilcim cikar.
Cekim 3 (3B, genis aci ~100 derece, onden capraz): iki elle omzunun ustune kaldirir, slash icin gerilir; arkada cam
  ve Naoya gorunur. (Vurus sonraki bolum.)
"""
import math
import random

import deneme as D
import deneme_naoya as Y
import deneme_seri as Q
import deneme_son as Z
from pivot_format import Frame

G, sm, lerp, add = 265.0, Q.smooth, Q.lerp, Q.add
BLACK, WHITE, LINE = (0, 0, 0), (255, 255, 255), (0x26, 0x2A, 0x30)
STEEL, STEEL_D, GRIP, GUARD = (0xDC, 0xE4, 0xEC), (0x9A, 0xA8, 0xB6), (0x8E, 0x12, 0x1E), (0xC8, 0xA0, 0x38)
BLADE = 98.0                                                   # elden kilic ucuna: 14 + BLADE

DROP, GRAB, CUT, TAP = 47, 106, 156, 170
RUB0, RUB1, COIL, END = 178, 220, 248, 286
LUNGE = END + 29                                               # atilma ayni 3B cekimde surer; kesikler siyah sahnede
HOME = -470.0                                                  # atilmanin bittigi yer: Naoya'nin da otesi
SX = 50.0                                                      # kilicin saplandigi yer
Z1 = -45.0                                                     # 3B cekimde MKR camin kamera tarafinda


class Spring(D.Fig):
    """Govde kanallari anahtarlari yayla izler: hedefi biraz gecer, geri gelir, oturur (overshoot + settle).
    Kalcadan basa dogru yay yumusar; hareket sirayla yayilir."""
    W = {"x": (1.0, .62), "y": (.85, .42), "lean": (.80, .42), "chest": (.68, .40), "neck": (.58, .38)}
    t0, sim, hard = 0.0, None, {}                              # hard: {kanal: an} o andan sonra yay yok (atilma)

    def build(self, t0, t1):
        self.t0, self.sim, H = t0, None, 8
        sim = {}
        for n, (w, z) in self.W.items():
            p, v, out = self.v(n, t0), 0.0, []
            for i in range(int((t1 - t0 + 2) * H)):
                out.append(p)
                v += (w * w * (self.v(n, t0 + i / H) - p) - 2 * z * w * v) / H
                p += v / H
                if t0 + i / H > self.hard.get(n, 1e9):
                    p, v = D.curve(self.ch[n], t0 + (i + 1) / H), 0.0
            sim[n] = out
        self.sim, self.H = sim, H

    def v(self, n, t):
        if self.sim and n in self.sim and t > self.t0:
            a, x = self.sim[n], (t - self.t0) * self.H
            i = min(int(x), len(a) - 2)
            return a[i] + (a[i + 1] - a[i]) * min(1.0, x - i)
        return D.curve(self.ch[n], t)


# ------------------------------------------------------------------ govde
def scene(K):
    """MKR'nin govde ve ayak anahtarlari (dunya koordinati)."""
    t0, d = Q.T0 + Z.END + Y.END, Q.follow(110)
    st = {n: K.v(n, t0) for n in K.ch}
    for n in ("x", "f1x", "f2x"):
        st[n] += d
    M = Spring(-1)
    k = M.k
    M.k(0, **st)
    k(5, x=st["x"] - 1, y=st["y"] + 1.5, lean=st["lean"] + 1)  # dogrulmadan once hafif coker
    k(18, x=120, y=177, lean=-1, chest=2, neck=4)
    k(25, x=119, y=176.5, lean=1, chest=3, neck=7)
    k(37, x=118, y=177, lean=2, chest=4, neck=11)              # kasirken basini ele yatirir
    k(DROP, x=119, y=176.5, lean=1, chest=4, neck=8)
    k(DROP + 4, x=126, y=181, lean=-10, chest=-5, neck=-5)     # irkilir
    k(DROP + 12, x=123, y=177.5, lean=-4, chest=1, neck=13)    # kilica bakar
    k(DROP + 21, x=122, y=177, lean=-3, chest=2, neck=17)
    k(DROP + 30, x=122.5, y=176.5, lean=-7, chest=-4, neck=-19)     # nereden dustu?
    k(DROP + 37, x=122, y=177, lean=-7, chest=-5, neck=-22)
    k(DROP + 47, x=119, y=177, lean=2, chest=5, neck=10)
    k(GRAB, x=111, y=182, lean=13, chest=10, neck=3)
    k(GRAB + 7, x=109, y=187, lean=16, chest=11, neck=3)       # agirligini verir
    k(GRAB + 17, x=115, y=181, lean=3, chest=3, neck=1)
    k(GRAB + 25, x=120, y=177.5, lean=-6, chest=-2, neck=0)
    k(GRAB + 32, x=117, y=183, lean=3, chest=3, neck=1)        # yurumeden once coker
    # ---- cama yurur: arka ayak one gecer, basinca yaylanir
    M.k(GRAB + 33, f1=(st["f1x"], G), f2=(st["f2x"], G))
    M.step("f1", GRAB + 33, GRAB + 47, 28, lift=17)
    k(GRAB + 40, x=95, y=175, lean=7, chest=3, neck=0)
    k(GRAB + 47, x=62, y=182, lean=5, chest=4, neck=0)
    M.step("f2", GRAB + 50, GRAB + 58, 106, lift=7)            # genis basar
    k(TAP - 8, x=74, y=180, lean=-7, chest=-4, neck=1)         # vurmadan once geri gerilir
    k(TAP, x=74, y=183, lean=8, chest=6, neck=-2)
    k(TAP + 4, x=76, y=181, lean=3, chest=2, neck=0)           # seker
    # ---- kenar boyunca asagi
    k(RUB0 + 5, x=75, y=183, lean=8, chest=6, neck=-3)
    k(RUB0 + 16, x=75, y=186, lean=12, chest=8, neck=-4)
    k(RUB0 + 20, x=74, y=187, lean=13, chest=9, neck=-4)       # takilir
    k(RUB0 + 27, x=74, y=193, lean=18, chest=10, neck=-6)
    k(RUB1, x=74, y=200, lean=23, chest=11, neck=-8)
    # ---- gerilme
    k(RUB1 + 8, x=75, y=203, lean=17, chest=8, neck=-2)
    M.step("f1", RUB1 + 7, RUB1 + 16, 12, lift=9)
    M.step("f2", RUB1 + 17, RUB1 + 25, 130, lift=7)
    k(RUB1 + 18, x=73, y=191, lean=3, chest=1, neck=0)
    k(COIL, x=75, y=197, lean=-5, chest=-1, neck=1)
    k(COIL + 9, x=74, y=202, lean=-1, chest=2, neck=2)
    k(END, x=73, y=206, lean=1, chest=3, neck=3)
    # ---- atilma (3B): agir agir sikisir, son anda bir kademe daha coker, donar, FIRLAR; cami ve Naoya'yi gecip durur
    e = END
    k(e + 10, x=84, y=210, lean=8, chest=6, neck=0)
    k(e + 13, x=94, y=219, lean=17, chest=11, neck=-6)
    k(e + 16, x=95, y=220, lean=18, chest=11, neck=-7)
    k(e + 17, y=206, lean=44, chest=8, neck=-20)
    k(e + 21, y=199, lean=50, chest=8, neck=-24)
    k(e + 24, y=207, lean=20, chest=10, neck=-9)               # iner inmez DONAR: buradan sonra hic oynamaz
    for t, x in ((17, 58), (18, -40), (19, -165), (20, -290), (21, -400), (22, -449), (23, -465), (24, HOME)):
        M.k(e + t, x=x)
    for t, x, y in ((16, 12, G), (17, -10, 246), (18, -108, 238), (20, -362, 240), (22, HOME - 46, G), (24, HOME - 60, G)):
        M.k(e + t, f1=(x, y))
    for t, x, y in ((17, 130, G), (18, 50, 250), (19, -72, 240), (21, -303, 244), (22, HOME + 72, G), (24, HOME + 60, G)):
        M.k(e + t, f2=(x, y))
    M.hard = {n: e + 16 for n in M.W}
    M.build(0, LUNGE + 1)
    return M


def track(keys, u, R):
    """El yolu: [(zaman, nokta ureten islev[, 'hit'])]. Ara noktalarda durmaz, kavisle gecer; 'hit' hizlanarak varir."""
    pts = [(e[0], e[1](R), e[2] if len(e) > 2 else "m") for e in keys]
    return tuple(D.curve([(t, q[i], m) for t, q, m in pts], u) for i in range(3))


ang_ = lambda keys, u: D.curve([(e[0], e[1], e[2] if len(e) > 2 else "m") for e in keys], u)
# kasima: uc kisa, duraklama, iki uzun; esit araliklarla degil
SCR = [(21, 0), (24, -8), (26.5, 1), (29.5, -9), (32, 0), (34.5, -7), (37, 1), (41, 0), (44.5, -10), (48, -3), (54, 0)]


C = lambda x, y, z=0.0: lambda R: add(R["chest"], (x, y, z))
H = lambda x, y, z=0.0: lambda R: add(R["head"], (x, y, z))
W = lambda x, y, z=0.0: lambda R: (x, y, z)



def rub(u):
    """Uc kenarda nerede (0 ust, 1 alt). Yavas baslar, bir an takilir, kurtulup hizlanir."""
    return ang_([(RUB0, 0), (RUB0 + 7, .07), (RUB0 + 16, .26), (RUB0 + 20, .29), (RUB0 + 28, .60), (RUB0 + 36, .88), (RUB1, 1)], u)


def heat(u):
    """Surtme hizi 0..1: kivilcim miktari bununla orantili."""
    return max(0.0, min(1.0, (rub(u + .5) - rub(u - .5)) / .042)) if RUB0 <= u <= RUB1 else 0.0


# ------------------------------------------------------------------ cam: darbede devrilir gibi olur, sallanip oturur
def tilt(u):
    w = lambda t, a, d, f: a * math.exp(-(u - t) / d) * math.sin((u - t) * f) if u > t else 0.0
    r = 12 * math.exp(-(30 + u) / 8.0) * math.sin((30 + u) * .72) + w(DROP, 1.0, 6, .9) + w(TAP, -3.2, 7, .62)
    r += -1.3 * sm(RUB0, RUB0 + 14, u) * (1 - sm(RUB1, RUB1 + 5, u)) + w(RUB0 + 20, .9, 5, .9) + w(RUB1 + 2, 2.6, 8, .6) + w(END + 19, -2.8, 7, .62)
    return r


def pane(P, u, r=None):
    """Camin o andaki durusu (alt kosesi ustunde devrilir)."""
    a = math.radians(tilt(u) if r is None else r)
    sg, W, H = 1 if a >= 0 else -1, P.w / 2 * math.cos(math.radians(13)), P.h / 2
    px = P.c[0] + sg * W
    X = (px - sg * W * math.cos(a) + H * math.sin(a), 268 - sg * W * math.sin(a) - H * math.cos(a), 13.0, math.degrees(a))
    P.pose = lambda t: X
    return P


def edge(P, u, v, d=3.0):
    """Yan kenarda v (0 ust, 1 alt) noktasi; d: camdan disari."""
    q = (P if u is None else pane(P, u)).at(0, (P.w / 2, -P.h / 2 + 14 + (P.h - 44) * v))
    return (q[0] + d, q[1], 0.0)


def touch(P, u):
    """Kilicin ucu kenarda: el noktasi, yon."""
    v = rub(max(u, RUB0))
    b = u - TAP
    gap = 7 * math.sin(math.pi * b / 5) if 0 < b < 5 else 2.2 * math.sin(math.pi * (b - 5) / 3) if 5 <= b < 8 else 0.0
    e = edge(P, u, v, 3 + gap)
    y = 130 + 74 * v - gap * .6
    L = 14 + BLADE
    h = (e[0] + math.sqrt(L * L - (e[1] - y) ** 2), y, 0.0)
    return h, Q.norm((e[0] - h[0], e[1] - y, 0.0))


def hilt_y(u):
    """Dusen / saplanan kilicin kabza yuksekligi."""
    return 158.0 - 300.0 * max(0.0, (DROP - u) / 5.0) ** .85


def pose(M, u, start):
    """3B govde (Q.draw_body bicimi) + kilic (el noktasi, yon)."""
    J = M.joints(u)
    three = u > RUB1
    wd, z0 = (1.0, Z1 - 40 * sm(END + 15, END + 19, u)) if three else (0.0, 0.0)
    tw = 10 + 38 * sm(RUB1 + 6, COIL + 5, u) + 8 * sm(COIL, END, u) - 34 * sm(END + 17, END + 23, u) if three else 0.0
    c, q = math.cos(math.radians(tw)), math.sin(math.radians(tw))
    P = {j: (p[0], p[1], z0) for j, p in J.items()}
    R = {"hip": P[0], "belly": P[1], "chest": P[2], "head": lerp(P[3], P[4], 0.5), "fw": (-1.0, 0.0, 0.0)}
    for n, sg in (("1", 1), ("2", -1)):
        R["s" + n] = add(P[2], (-sg * 12 * q * wd, 0, sg * 12 * c * wd))
    for n, k, f, sg in (("1", 9, 11, 1), ("2", 10, 12, -1)):
        R["p" + n] = add(P[0], (0, 0, sg * 7 * wd))
        R["k" + n], R["f" + n] = add(P[k], (0, 0, sg * 13 * wd)), add(P[f], (0, 0, sg * 17 * wd))
    if three:
        R["fw"] = Q.norm((-1.0, 0.0, -0.4))
    ang = None
    pole1, pole2 = (0.5, 1.0, 0.3), (0.5, 1.0, -0.3)
    if not three:
        h2 = track([(0, C(*start["h2"])), (6, C(4, 60)), (14, C(27, 14)), (21, H(19, -10)), (DROP + 38, H(19, -10)),
                    (DROP + 44, C(27, 22)), (DROP + 53, C(10, 70)), (GRAB + 7, C(12, 71)), (GRAB + 17, C(-2, 72)),
                    (GRAB + 27, C(10, 72)), (GRAB + 38, C(-8, 71)), (GRAB + 48, C(17, 68)), (TAP - 6, C(6, 71)), (TAP + 1, C(24, 58)),
                    (RUB0 + 4, C(18, 62)), (RUB0 + 22, C(30, 48)), (RUB1, C(32, 40))], u, R)
        w = ang_(SCR, u)
        h2 = add(h2, (-.4 * w, w, 0))
        up = sm(5, 16, u) * (1 - sm(DROP + 38, DROP + 50, u))
        pole2 = lerp(pole2, (1.0, 0.7, -0.3), up)
        h1 = track([(0, C(*start["h1"])), (12, C(-6, 72)), (20, C(5, 73)), (DROP, C(3, 73)), (DROP + 5, C(-20, 68)),
                    (DROP + 14, C(8, 72)), (DROP + 24, C(3, 73)), (GRAB - 18, C(3, 73)), (GRAB - 8, C(-34, 58)),
                    (GRAB, W(SX, 158)), (GRAB + 8, W(SX, 159)), (GRAB + 18, W(SX + 7, 112)), (GRAB + 27, C(-45, 12)),
                    (GRAB + 35, C(-46, 21)), (GRAB + 41, C(-43, 16)), (GRAB + 49, C(-45, 26)), (TAP - 7, C(-28, 2)),
                    (TAP, W(*touch(M.P, TAP)[0]), "hit")], u, R)
        pole1 = (0.5, 1.0, 0.0)
        if u < GRAB:
            hand = (SX, hilt_y(u), 0.0)
            b = u - DROP
            ang = 90 + (8 * math.exp(-b / 6.0) * math.sin(b * 1.35) if b > 0 else 0)
            if b > 0:                                          # ucu sapli, kabza titrer
                L = 112
                hand = (SX + L * math.sin(math.radians(ang - 90)), 270 - L * math.cos(math.radians(ang - 90)), 0.0)
        elif u > TAP:
            h1, dv = touch(M.P, u)
        else:
            hand = h1
            d0 = touch(M.P, TAP)[1]
            A0 = 360 + math.degrees(math.atan2(d0[1], d0[0])) if d0[1] < 0 else math.degrees(math.atan2(d0[1], d0[0]))
            ang = ang_([(GRAB + 10, 90), (GRAB + 18, 104), (GRAB + 26, 205), (GRAB + 31, 242), (GRAB + 37, 233), (GRAB + 43, 239), (GRAB + 51, 228), (TAP - 6, 238),
                        (TAP, A0, "hit")], u)
        if u <= TAP:
            dv = (math.cos(math.radians(ang)), math.sin(math.radians(ang)), 0.0)
    else:
        h0, d0 = touch(M.P, RUB1)
        A0 = math.degrees(math.atan2(d0[1], d0[0]))
        v = sm(RUB1, COIL, u)
        h1 = track([(RUB1, W(h0[0], h0[1], Z1 + 4)), (RUB1 + 9, C(-2, 47, -34)), (RUB1 + 18, C(14, 12, -33)),
                    (COIL, C(15, -13, -30)), (COIL + 8, C(19, -16, -30)), (END, C(22, -14, -30)), (END + 10, C(28, -10, -30)),
                        (END + 13, C(35, -3, -30)), (END + 16, C(36, -2, -30)), (END + 18, C(14, -36, -30)), (END + 19, C(-20, -38, -30)),
                        (END + 20, C(-46, -4, -28)), (END + 23, C(-42, 26, -24))], u, R)
        # bilek gecikir: kilic elden sonra doner, tepede fazla gider, sonra oturur
        a = math.radians(ang_([(RUB1, A0), (RUB1 + 5, A0 - 7), (RUB1 + 12, 108), (RUB1 + 20, 20), (COIL, -42), (COIL + 6, -62),
                               (COIL + 15, -51), (END, -45), (END + 10, -41), (END + 13, -34), (END + 16, -32),
                                   (END + 18, -70), (END + 19, -130), (END + 20, -185), (END + 23, -222)], u))
        z = 0.12 + 0.10 * v
        n = math.sqrt(1 - z * z)
        dv = (n * math.cos(a), n * math.sin(a), z)
        free = add(R["chest"], (32, 44, -30))
        h2 = lerp(free, add(h1, dv, -13), sm(RUB1 + 9, COIL - 2, u))
        pole2 = lerp(pole2, (0.9, 0.5, -0.4), v)
        pole1 = lerp(pole1, (-0.8, 0.7, -0.1), v)
        hand = h1
    R["e1"], R["h1"] = Q.ik3(R["s1"], h1, 38, 40, pole1)
    R["e2"], R["h2"] = Q.ik3(R["s2"], h2, 38, 40, pole2)
    if u >= GRAB:
        hand = R["h1"]
    return R, hand, dv


# ------------------------------------------------------------------ kilic
def sword(dr, h, dv, side):
    """side: egrilik yonu. Celik govde, ince koyu kenar, ortada golge, bordo kabza, altin tsuba."""
    p = lambda r, c=0.0: add(add(h, dv, r), side, c)
    n = 7
    pts = [p(14 + BLADE * i / n, -5.5 * math.sin(math.pi * i / n * .9)) for i in range(n + 1)]
    wid = [7.5, 7.5, 7.3, 7.0, 6.6, 6.0, 4.8, 1.2]
    for rim, col in ((2.2, LINE), (0, STEEL)):
        for i in range(n):
            dr.seg(pts[i], pts[i + 1], wid[i], col, wb=wid[i + 1], parts=3, rim=rim)
    for i in range(n - 1):
        dr.seg(add(pts[i], side, 1.6), add(pts[i + 1], side, 1.4), 1.8, STEEL_D)
    for rim, col in ((2.0, LINE), (0, GRIP)):
        dr.seg(p(-15), p(11), 6.5, col, rim=rim)
    for r in (-10, -3, 4):
        dr.seg(p(r, -2.6), p(r + 4, 2.6), 1.6, GUARD)
    for rim, col in ((2.0, LINE), (0, GUARD)):
        dr.seg(p(13, -8), p(13, 8), 4.5, col, rim=rim)


# ------------------------------------------------------------------ kivilcim
def make_sparks(M, P, start):
    """Her parcacik: dogum ani, yeri, hizi, omru. Temas boyunca, hizla orantili."""
    r, out = random.Random(11), []

    def emit(u, n, sp):
        c = edge(P, u, rub(max(u, RUB0)))
        for _ in range(n):
            a = r.gauss(0.75, 0.6)                             # ucun gidis yonune (asagi) ve camdan disari
            v = sp * r.uniform(.6, 1.7)
            life = r.uniform(5, 11) if r.random() < .75 else r.uniform(14, 24)
            out.append((u, c, (v * math.cos(a), v * math.sin(a), -abs(r.gauss(0, .3)) * v), life, r.uniform(1.6, 3.4)))
    emit(TAP + .1, 14, 7)                                      # ilk vurus
    u = RUB0 + .5
    while u <= RUB1:
        emit(u, int(1 + 8 * heat(u)), 3 + 7 * heat(u))
        u += 0.5
    return out


def draw_sparks(dr, S, u):
    for b, c, v, life, w in S:
        a = u - b
        if not 0 <= a <= life:
            continue

        def at(x):
            k = (1 - math.exp(-x * .16)) / .16
            y = c[1] + v[1] * k + .42 * x * x
            if y > 266:                                        # yerden seker, sonra sonecek kadar alcalir
                y = 266 - min((y - 266) * .45, 9) * abs(math.sin((y - 266) * .09))
            return (c[0] + v[0] * k, y, c[2] + v[2] * k)
        q = a / life
        col = (0xFF, 0xB0, 0x20) if q < .35 else (0xF6, 0x7A, 0x12) if q < .7 else (0xC8, 0x3A, 0x10)
        p0, p1 = at(max(0, a - .8)), at(a + .15)
        dr.seg(p0, p1, w * .4, col, wb=w * (1.15 - .6 * q), parts=2)
        if q < .3:
            dr.seg(lerp(p0, p1, .5), p1, w * .5, (0xFF, 0xF0, 0xA0))


def glow(dr, p, r, seed):
    """Temas noktasi: her karede baska uzunlukta uc dort kisa parlak cizgi (duzgun yildiz degil)."""
    rr = random.Random(seed)
    X = dr.cam.proj(dr.cam.view(p))
    for col, k in (((0xFF, 0x9A, 0x18), 1.0), ((0xFF, 0xF4, 0xB8), .55)):
        for _ in range(4):
            a, L = rr.gauss(-0.6, 1.1), r * k * rr.uniform(.8, 2.4)
            dr.flat(X, (X[0] + L * math.cos(a), X[1] + L * math.sin(a)), max(1.5, r * .55 * k), col)


# ------------------------------------------------------------------ kareler
def camera(M, u):
    if u < CUT:
        k = 0.0
        if DROP <= u < DROP + 5:
            k = 2.5 * math.exp(-(u - DROP) / 1.3) * (-1) ** int(u)
        if u < 13 or u >= GRAB + 11:                             # genis
            return Z.cam_at(-95, 146, 0.72, 0, (k, 0)), 0.0
        return Z.cam_at(62, 146, 1.12, 0, (k, -abs(k) * .7)), 0.0      # kasima ve kilic: yakin
    if u <= RUB1:                                               # surtme: duz yandan, sabit
        return Z.cam_at(-28, 151, 1.12), 0.0
    c = Q.Cam((0, 0, 0), 0, 0, 1, 1)                            # gerilme: genis aci, cok yavas yaklasir
    v = min(1.0, (u - RUB1) / (END - RUB1))
    c.C = (CAM[0], CAM[1], CAM[2] + 7 * v)
    if u > END:                                                # sikisirken MKR'ye sokulur, firlayinca pesinden savrulur
        a, b = sm(END, END + 16, u) * (1 - sm(END + 17, END + 20, u)), sm(END + 17, END + 24, u)
        c.C = add(lerp(c.C, (-304.0, 182.0, -306.0), b), (8 * a, 0, 24 * a))
        c.set(add(c.C, lerp(CAM_N, (-0.10, -0.15, 1.0), b)), CAM_F + 14 * b, -3 - 2 * a, (0, 0))
        return c, 1.0
    c.set(add(c.C, CAM_N), CAM_F, -3, (0, 0))
    return c, 1.0


CAM, CAM_N, CAM_F = (-74.0, 182.0, -218.0), (0.035, -0.17, 1.0), 144.0


def gouge(dr, P, u):
    """Kenardaki centik (cam o an nasil duruyorsa)."""
    n = max(1, int((min(u, RUB1) - RUB0)))
    pts = [(RUB0 + i, edge(P, None, rub(RUB0 + i), 1.2 - 2.2 * ((i * 7) % 3 == 0))) for i in range(n + 1)]
    for (a, p), (_, q) in zip(pts, pts[1:]):
        dr.seg(p, q, 4.4, (0x2E, 0x70, 0x92))
    for (a, p), (_, q) in zip(pts, pts[1:]):
        if u - a < 12:
            dr.seg(p, q, 2.6, (0xFF, 0x8A, 0x1C) if u - a < 6 else (0xFF, 0xC8, 0x80))


def frame(S, P, M, sparks, start, u):
    cam, persp = camera(M, u)
    dr = Q.Draw(cam)
    N = S[3]
    R, h, dv = pose(M, u, start)
    pane(P, u).draw(dr, float(Y.END))
    Y.person(dr, N, Y.END + u, None, hair=True)
    if u >= RUB0:                                              # kenarda centik; uc tarafi hala sicak
        gouge(dr, P, u)
    if u < CUT:
        if u > DROP - 4:
            sword(dr, h, dv, (-dv[1], dv[0], 0.0))
            if u < DROP:                                       # dusus izi
                for x, L in ((-9, 70), (6, 95), (13, 55)):
                    dr.seg((SX + x, h[1] - 25, 0), (SX + x, h[1] - 25 - L, 0), 3, LINE, wb=1, parts=3)
        for _, fn in sorted(Q.draw_body(dr, R, BLACK, 0), key=lambda q: -q[0]):
            fn()
        b = u - DROP
        Y.puff(dr, SX, b, 21, 3, .9)
        return Frame(dr.items, tween=1, background=0, camera=None)
    g = Q.draw_body(dr, R, BLACK, persp, eyes=persp)
    if END + 8 < u < END + 25:                                 # yerden kopan kisa kalem cizgileri: once ayak dibinde, sonra frende
        rr, brake = random.Random(int(u)), u > END + 21
        for q in ("f1", "f2") if brake or u < END + 18 else ():
            for _ in range(4 if u > END + 12 else 2):
                x, L_ = R[q][0] + rr.uniform(-6, 30), rr.uniform(8, 20)
                dr.seg((x, 264, R[q][2]), (x + L_, 264 - rr.uniform(2, 13), R[q][2]), 2.6, LINE, wb=.8, parts=3)
    if u > END + 16:                                           # firlayis: govdenin arkasinda incelen dolu kuyruklar
        R0 = pose(M, u - 1.0, start)[0]
        for n, w, a in (("head", 22, .4), ("chest", 14, .2), ("hip", 14, .1), ("k2", 11, .4)):
            if math.dist(R0[n], R[n]) > 9:
                dr.seg(lerp(R0[n], R[n], a - .6), R[n], 1.2, BLACK, wb=w, parts=10)
    depth = lambda p: cam.view(p)[2]
    side = Q.norm(Q.cross(dv, Q.cross((0, 1, 0), dv) if abs(dv[1]) < .95 else (0, 0, 1)))
    g.append(((depth(h) + depth(add(h, dv, 60))) / 2 + 2, lambda: sword(dr, h, dv, side)))
    for _, fn in sorted(g, key=lambda q: -q[0]):
        fn()
    draw_sparks(dr, sparks, u)
    if TAP <= u < TAP + 2 or RUB0 <= u <= RUB1:
        glow(dr, edge(P, u, rub(max(u, RUB0))), 7.0 if u < RUB0 else 3 + 6 * heat(u), int(u))
    return Frame(dr.items, tween=1, background=0, camera=None)


def setup():
    S, P = Y.setup()
    O, K, I, N = S
    M = scene(K)
    M.P = P
    s = Z.END + Y.END
    R0 = Q.arms(O, K, Q.body(K, s, "K"), s)
    start = {n: tuple(a - b for a, b in zip(R0[n], R0["chest"])) for n in ("h1", "h2")}
    e = Y.END                                                  # Naoya da kilica irkilir, sonra kollarini indirir
    N.__class__ = Spring
    nk = lambda t, **ch: N.k(e + t, **ch)
    nk(DROP, x=-288, lean=1, chest=3, neck=5)
    nk(DROP + 6, x=-292, lean=-7, chest=0, neck=0)
    nk(DROP + 18, x=-289, lean=-1, chest=3, neck=3)
    nk(GRAB + 14, x=-289, lean=0, chest=3, neck=5)
    nk(GRAB + 28, x=-291, lean=-4, chest=1, neck=1)            # kilic kalkinca irkilir
    nk(TAP - 2, x=-289, lean=0, chest=3, neck=4)
    nk(TAP + 4, x=-293, lean=-8, chest=-1, neck=0)             # vurusta irkilir
    nk(RUB1, x=-290, lean=-2, chest=2, neck=3)
    nk(COIL + 2, x=-296, lean=-12, chest=-4, neck=3)           # geri cekilir
    nk(END, x=-297, lean=-15, chest=-5, neck=5)
    nk(END + 13, x=-300, lean=-19, chest=-6, neck=2)
    nk(END + 16, y=N.v("y", e + END))
    nk(END + 24, x=-306, y=207, lean=24, chest=16, neck=16)   # comelip basini korur
    for n, v in (("u1", -38), ("b1", 112), ("u2", -50), ("b2", 104)):
        nk(END + 11, **{n: N.v(n, e + END)})
        nk(END + 22, **{n: v})
    N.build(e, e + LUNGE + 2)
    return S, P, M, start


def frames_new():
    S, P, M, start = setup()
    sp = make_sparks(M, P, start)
    return [frame(S, P, M, sp, start, float(u)) for u in range(1, LUNGE + 1)]
