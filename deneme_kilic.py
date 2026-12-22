"""
MKR vs I.G – deneme, 5. bolum: KILIC (deneme.py bunu Naoya bolumunun arkasina ekler).

Cekim 1 (sabit, yandan): MKR kafasini kasir; kasimanin ortasinda onune kilic saplanir, eli kafasinda donar,
  kilica bakar, yukari bakar, kilici ceker.
Cekim 2 (sabit, yandan, 2B): kilici camin yuzune surter, kivilcim cikar.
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

DROP, GRAB, CUT = 47, 106, 146
RUB0, RUB1, COIL, END = 156, 198, 226, 262
SX = 50.0                                                      # kilicin saplandigi yer
Z0, Z1 = -30.0, -100.0                                         # MKR camin kamera tarafinda; 3B cekimde daha onde
DX = -92.0                                                     # 3B cekimde camin capraz onune alinir (kesme aninda)


# ------------------------------------------------------------------ govde
def scene(K):
    """MKR'nin govde ve ayak anahtarlari (dunya koordinati)."""
    t0, d = Q.T0 + Z.END + Y.END, Q.follow(110)
    st = {n: K.v(n, t0) for n in K.ch}
    for n in ("x", "f1x", "f2x"):
        st[n] += d
    M = D.Fig(-1)

    def k(t, **ch):                                            # hareket kalcadan baslar; gol, gogus, bas sirayla gecikir
        for n, v in ch.items():
            M.k(t + {"lean": 1, "chest": 2.2, "neck": 3.4}.get(n, 0), **{n: v})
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
    k(GRAB + 34, x=118, y=179, lean=0, chest=2, neck=1)
    M.k(CUT - 1, x=117.5, y=179, lean=1, chest=3, neck=1, f1=(st["f1x"], G), f2=(st["f2x"], G))
    # ---- kilic camda
    M.k(CUT, x=12, y=181, lean=13, chest=7, neck=-6, f1=(-32, G), f2=(58, G))
    k(RUB0, x=6, y=184, lean=17, chest=9, neck=-8)
    k(RUB0 + 9, x=9, y=185, lean=16, chest=9, neck=-7)
    M.step("f2", RUB0 + 15, RUB0 + 24, 84, lift=7)
    M.step("f1", RUB0 + 23, RUB0 + 32, 14, lift=7)
    k(RUB0 + 21, x=23, y=183, lean=11, chest=7, neck=-4)
    k(RUB1, x=58, y=184, lean=2, chest=2, neck=2)
    # ---- gerilme
    k(RUB1 + 8, x=60, y=187, lean=7, chest=6, neck=2)          # once asagi yuklenir
    M.step("f1", RUB1 + 7, RUB1 + 16, -4, lift=8)
    M.step("f2", RUB1 + 17, RUB1 + 25, 124, lift=6)
    k(RUB1 + 18, x=58, y=192, lean=2, chest=1, neck=0)
    k(COIL, x=62, y=197, lean=-4, chest=0, neck=1)
    k(COIL + 9, x=61, y=201.5, lean=-1, chest=2, neck=2)
    k(END, x=60, y=205, lean=1, chest=3, neck=3)
    return M


def track(keys, u, R):
    """El yolu: [(zaman, nokta ureten islev)]. Ara noktalarda durmaz, kavisle gecer."""
    pts = [(t, f(R)) for t, f in keys]
    return tuple(D.curve([(t, q[i], "m") for t, q in pts], u) for i in range(3))


ang_ = lambda keys, u: D.curve([(t, v, "m") for t, v in keys], u)
# kasima: uc kisa, duraklama, iki uzun; esit araliklarla degil
SCR = [(21, 0), (24, -8), (26.5, 1), (29.5, -9), (32, 0), (34.5, -7), (37, 1), (41, 0), (44.5, -10), (48, -3), (54, 0)]


C = lambda x, y, z=0.0: lambda R: add(R["chest"], (x, y, z))
H = lambda x, y, z=0.0: lambda R: add(R["head"], (x, y, z))
W = lambda x, y, z=0.0: lambda R: (x, y, z)

RUB_A, RUB_B = (-80.0, 112.0, -27.0), (30.0, 146.0, -26.0)     # surtme boyunca kilic tutan el


def rub(u):
    return ((u - RUB0) / (RUB1 - RUB0)) ** 1.5


def hilt_y(u):
    """Dusen / saplanan kilicin kabza yuksekligi."""
    return 158.0 - 300.0 * max(0.0, (DROP - u) / 5.0) ** .85


def pose(M, u, start):
    """3B govde (Q.draw_body bicimi) + kilic (el noktasi, yon)."""
    J = M.joints(u)
    three = u >= CUT                                           # kilic cama uzaniyor / gerilme
    wd, z0 = (1.0, Z1) if u > RUB1 else (0.0, Z0) if three else (0.0, 0.0)
    tw = 0.0
    if three:
        tw = 34 - 24 * sm(RUB0, RUB1, u) + 38 * sm(RUB1 + 6, COIL + 5, u) + 8 * sm(COIL, END, u)
    c, q = math.cos(math.radians(tw)), math.sin(math.radians(tw))
    dx = DX if u > RUB1 else 0.0
    P = {j: (p[0] + dx, p[1], z0) for j, p in J.items()}
    R = {"hip": P[0], "belly": P[1], "chest": P[2], "head": lerp(P[3], P[4], 0.5), "fw": (-1.0, 0.0, 0.0)}
    for n, sg in (("1", 1), ("2", -1)):
        R["s" + n] = add(P[2], (-sg * 12 * q * wd, 0, sg * 12 * c * wd))
    for n, k, f, sg in (("1", 9, 11, 1), ("2", 10, 12, -1)):
        R["p" + n] = add(P[0], (0, 0, sg * 7 * wd))
        R["k" + n], R["f" + n] = add(P[k], (0, 0, sg * 13 * wd)), add(P[f], (0, 0, sg * 17 * wd))
    if u > RUB1:
        R["fw"] = Q.norm((-1.0, 0.0, -0.4))
    ang = None
    pole1, pole2 = (0.5, 1.0, 0.3), (0.5, 1.0, -0.3)
    if not three:
        h2 = track([(0, C(*start["h2"])), (6, C(4, 60)), (14, C(27, 14)), (21, H(19, -10)), (DROP + 38, H(19, -10)),
                    (DROP + 44, C(27, 22)), (DROP + 53, C(10, 70)), (GRAB + 7, C(12, 71)), (GRAB + 17, C(-2, 72)),
                    (GRAB + 27, C(10, 72)), (CUT, C(7, 73))], u, R)
        w = ang_(SCR, u)
        h2 = add(h2, (-.4 * w, w, 0))
        up = sm(5, 16, u) * (1 - sm(DROP + 38, DROP + 50, u))
        pole2 = lerp(pole2, (1.0, 0.7, -0.3), up)
        h1 = track([(0, C(*start["h1"])), (12, C(-6, 72)), (20, C(5, 73)), (DROP, C(3, 73)), (DROP + 5, C(-20, 68)),
                    (DROP + 14, C(8, 72)), (DROP + 24, C(3, 73)), (GRAB - 18, C(3, 73)), (GRAB - 8, C(-34, 58)),
                    (GRAB, W(SX, 158)), (GRAB + 8, W(SX, 159)), (GRAB + 18, W(SX + 7, 112)), (GRAB + 27, C(-45, 12)),
                    (GRAB + 35, C(-46, 20)), (CUT, C(-46, 21))], u, R)
        pole1 = (0.5, 1.0, 0.0)
        if u < GRAB:
            hand = (SX, hilt_y(u), 0.0)
            b = u - DROP
            ang = 90 + (8 * math.exp(-b / 6.0) * math.sin(b * 1.35) if b > 0 else 0)
            if b > 0:                                          # ucu sapli, kabza titrer
                L = 112
                hand = (SX + L * math.sin(math.radians(ang - 90)), 270 - L * math.cos(math.radians(ang - 90)), 0.0)
        else:
            hand = h1
            ang = ang_([(GRAB + 10, 90), (GRAB + 18, 104), (GRAB + 26, 205), (GRAB + 31, 242), (GRAB + 37, 235), (CUT, 234)], u)
        dv = (math.cos(math.radians(ang)), math.sin(math.radians(ang)), 0.0)
    else:
        if u <= RUB1:
            v = rub(max(u, RUB0))
            h1 = lerp(RUB_A, RUB_B, v)
            off = 26 * (1 - sm(CUT, RUB0, u))                  # yaklasir, cama deger
            tz = -4.0 - off
            dy = 6 + 14 * v - off * .8
            dx = -math.sqrt((14 + BLADE) ** 2 - dy * dy - (tz - h1[2]) ** 2)
            dv = Q.norm((dx, dy, tz - h1[2]))
            h2 = R["chest"][0] + 8, R["chest"][1] + 58, Z0 - 26
            h2 = lerp(h2, add(R["chest"], (22, 50, -30)), v)
        else:
            v = sm(RUB1, COIL, u)
            h1 = track([(RUB1, W(RUB_B[0] + DX, RUB_B[1], Z1 + 4)), (RUB1 + 9, C(-2, 47, -34)), (RUB1 + 18, C(14, 12, -33)),
                        (COIL, C(15, -13, -30)), (COIL + 8, C(19, -16, -30)), (END, C(22, -14, -30))], u, R)
            # bilek gecikir: kilic elden sonra doner, tepede fazla gider, sonra oturur
            a = math.radians(ang_([(RUB1, 170), (RUB1 + 5, 161), (RUB1 + 12, 112), (RUB1 + 20, 20), (COIL, -42), (COIL + 6, -62),
                                   (COIL + 15, -51), (END, -45)], u))
            z = 0.12 + 0.10 * v
            n = math.sqrt(1 - z * z)
            dv = (n * math.cos(a), n * math.sin(a), z)
            free = add(R["chest"], (22, 50, -30))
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
def contact(M, u, start):
    R, h, dv = pose(M, u, start)
    return add(h, dv, 14 + BLADE)


def make_sparks(M, P, start):
    """Her parcacik: dogum ani, yeri, hizi, omru. Temas boyunca, hizla orantili."""
    r, out = random.Random(11), []
    edge = P.c[0] + P.w / 2
    u = RUB0 + .5
    while u <= RUB1:
        c = contact(M, u, start)
        if c[0] <= edge + 3:
            sp = 3 + 7.5 * rub(u)
            for _ in range(int(3 + 7 * rub(u))):
                a = r.gauss(-0.55, 0.55)
                v = sp * r.uniform(.6, 1.7)
                out.append((u, c, (v * math.cos(a), v * math.sin(a), -abs(r.gauss(0, .55)) * v), r.uniform(5, 11) if r.random() < .85 else r.uniform(13, 20), r.uniform(1.6, 3.4)))
        u += 0.5
    return out


def draw_sparks(dr, S, u):
    for b, c, v, life, w in S:
        a = u - b
        if not 0 <= a <= life:
            continue

        def at(x):
            k = (1 - math.exp(-x * .16)) / .16
            return (c[0] + v[0] * k, min(c[1] + v[1] * k + .42 * x * x, 266), c[2] + v[2] * k)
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
        return Z.cam_at(-58, 152, 1.12), 0.0
    c = Q.Cam((0, 0, 0), 0, 0, 1, 1)                            # gerilme: genis aci, cok yavas yaklasir
    v = (u - RUB1) / (END - RUB1)
    c.C = (CAM[0] + 8 * v, CAM[1], CAM[2] + 10 * v)
    c.set(add(c.C, CAM_N), CAM_F, -3, (0, 0))
    return c, 1.0


CAM, CAM_N, CAM_F = (-124.0, 180.0, -236.0), (0.06, -0.185, 1.0), 157.0


def frame(S, P, M, sparks, start, u):
    cam, persp = camera(M, u)
    dr = Q.Draw(cam)
    N = S[3]
    R, h, dv = pose(M, u, start)
    P.draw(dr, float(Y.END))
    Y.person(dr, N, Y.END + u, None, hair=True)
    if u >= RUB0:                                              # camdaki cizik; uc tarafi hala sicak
        edge = P.c[0] + P.w / 2
        pts, x = [], float(RUB0)
        while x <= min(u, RUB1):
            c = contact(M, x, start)
            if c[0] <= edge:
                pts.append((x, c))
            x += 1.0
        for (a, p), (_, q) in zip(pts, pts[1:]):
            dr.seg(p, q, 4.6, (0x5A, 0x8E, 0xA8))
        for (a, p), (_, q) in zip(pts, pts[1:]):
            hot = u - a
            dr.seg(p, q, 2.4, (0xFF, 0x8A, 0x1C) if hot < 5 else (0xFF, 0xC8, 0x80) if hot < 11 else WHITE)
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
    depth = lambda p: cam.view(p)[2]
    side = Q.norm(Q.cross(dv, Q.cross((0, 1, 0), dv) if abs(dv[1]) < .95 else (0, 0, 1)))
    g.append(((depth(h) + depth(add(h, dv, 60))) / 2 + 2, lambda: sword(dr, h, dv, side)))
    for _, fn in sorted(g, key=lambda q: -q[0]):
        fn()
    draw_sparks(dr, sparks, u)
    if RUB0 <= u <= RUB1:
        c = contact(M, u, start)
        if c[0] <= P.c[0] + P.w / 2 + 2:
            glow(dr, c, 5 + 4 * rub(u), int(u))
    return Frame(dr.items, tween=1, background=0, camera=None)


def setup():
    S, P = Y.setup()
    O, K, I, N = S
    M = scene(K)
    s = Z.END + Y.END
    R0 = Q.arms(O, K, Q.body(K, s, "K"), s)
    start = {n: tuple(a - b for a, b in zip(R0[n], R0["chest"])) for n in ("h1", "h2")}
    e = Y.END                                                  # Naoya da kilica irkilir, sonra kollarini indirir
    def nk(t, **ch):
        for n, v in ch.items():
            N.k(e + t + {"lean": 1, "chest": 2.2, "neck": 3.4}.get(n, 0), **{n: v})
    nk(DROP, x=-288, lean=1, chest=3, neck=5)
    nk(DROP + 6, x=-292, lean=-7, chest=0, neck=0)
    nk(DROP + 18, x=-289, lean=-1, chest=3, neck=3)
    nk(GRAB + 14, x=-289, lean=0, chest=3, neck=5)
    nk(GRAB + 28, x=-291, lean=-4, chest=1, neck=1)            # kilic kalkinca irkilir
    nk(RUB1, x=-290, lean=-2, chest=2, neck=3)
    nk(COIL + 2, x=-296, lean=-12, chest=-4, neck=3)           # geri cekilir
    nk(END, x=-297, lean=-15, chest=-5, neck=5)
    return S, P, M, start


def frames_new():
    S, P, M, start = setup()
    sp = make_sparks(M, P, start)
    return [frame(S, P, M, sp, start, float(u)) for u in range(1, END + 1)]
