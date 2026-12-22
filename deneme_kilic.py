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

DROP, GRAB, CUT = 21, 45, 62
RUB0, RUB1, COIL, END = 65, 85, 96, 120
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
    k = M.k
    k(0, **st)
    k(7, x=119, y=176, lean=0, chest=3, neck=5)
    k(DROP, x=119, y=176, lean=1, chest=4, neck=8)
    k(DROP + 2, x=125, y=180, lean=-11, chest=-5, neck=-4)     # irkilir
    k(DROP + 6, x=122, y=177, lean=-4, chest=1, neck=14)       # kilica bakar
    k(DROP + 10, x=122, y=177, lean=-4, chest=1, neck=16)
    k(DROP + 14, x=122, y=177, lean=-8, chest=-5, neck=-22)    # nereden dustu?
    k(DROP + 17, x=122, y=177, lean=-8, chest=-5, neck=-22)
    k(GRAB, x=111, y=181, lean=13, chest=10, neck=2)
    k(GRAB + 3, x=110, y=184, lean=14, chest=10, neck=2)
    k(GRAB + 9, x=118, y=179, lean=-4, chest=0, neck=2)
    k(CUT - 1, x=117, y=179, lean=2, chest=4, neck=0, f1=(st["f1x"], G), f2=(st["f2x"], G))
    # ---- 3B cekim
    k(CUT, x=10, y=182, lean=15, chest=8, neck=-6, f1=(-32, G), f2=(58, G))
    k(RUB0, x=6, y=184, lean=17, chest=9, neck=-8)
    M.step("f1", RUB0 + 12, RUB0 + 17, 14, lift=6)
    M.step("f2", RUB0 + 8, RUB0 + 13, 86, lift=6)
    k(RUB0 + 10, x=22, y=183, lean=11, chest=7, neck=-4)
    k(RUB1, x=58, y=184, lean=2, chest=2, neck=2)
    M.step("f1", RUB1 + 3, COIL - 2, -10, lift=8)
    M.step("f2", COIL - 3, COIL + 1, 124, lift=5)
    k(COIL, x=58, y=196, lean=2, chest=2, neck=0)
    k(END, x=60, y=203, lean=-1, chest=2, neck=3)
    return M


def track(keys, u, R):
    """El yolu: [(zaman, nokta ureten islev, 'm' | 'in')]; 'in' hizlanarak varir."""
    if u <= keys[0][0]:
        return keys[0][1](R)
    for a, b in zip(keys, keys[1:]):
        if u <= b[0]:
            v = (u - a[0]) / (b[0] - a[0])
            v = v ** 1.9 if b[2] == "in" else v * v * (3 - 2 * v)
            return lerp(a[1](R), b[1](R), v)
    return keys[-1][1](R)


C = lambda x, y, z=0.0: lambda R: add(R["chest"], (x, y, z))
H = lambda x, y, z=0.0: lambda R: add(R["head"], (x, y, z))
W = lambda x, y, z=0.0: lambda R: (x, y, z)

RUB_A, RUB_B = (-80.0, 112.0, -27.0), (30.0, 146.0, -26.0)     # surtme boyunca kilic tutan el


def rub(u):
    return ((u - RUB0) / (RUB1 - RUB0)) ** 1.45


def hilt_y(u):
    """Dusen / saplanan kilicin kabza yuksekligi."""
    return 158.0 - 300.0 * max(0.0, (DROP - u) / 4.0)


def pose(M, u, start):
    """3B govde (Q.draw_body bicimi) + kilic (el noktasi, yon)."""
    J = M.joints(u)
    three = u >= CUT                                           # kilic cama uzaniyor / gerilme
    wd, z0 = (1.0, Z1) if u > RUB1 else (0.0, Z0) if three else (0.0, 0.0)
    tw = 0.0
    if three:
        tw = 34 - 24 * sm(RUB0, RUB1, u) + 38 * sm(RUB1 + 2, COIL + 2, u) + 8 * sm(COIL, END, u)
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
        h2 = track([(0, C(*start["h2"]), "m"), (6, C(22, 0), "m"), (11, H(19, -10), "m"), (DROP + 16, H(19, -10), "m"),
                    (DROP + 20, C(26, 20), "m"), (GRAB, C(8, 72), "m")], u, R)
        if 11 <= u < DROP:                                      # kasima: kisa kisa, duzensiz
            w = min(1.0, u - 10)
            h2 = add(h2, (-3.5 * w * math.sin(u * 2.1), 8 * w * math.sin(u * 2.1) - 3, 0))
        up = sm(3, 8, u) * (1 - sm(DROP + 16, DROP + 21, u))
        pole2 = lerp(pole2, (1.0, 0.7, -0.3), up)
        h1 = track([(0, C(*start["h1"]), "m"), (GRAB - 7, C(4, 73), "m"), (GRAB, W(SX, 158), "m"), (GRAB + 3, W(SX, 159), "m"),
                    (GRAB + 7, W(SX + 6, 112), "m"), (CUT - 3, C(-46, 20), "m")], u, R)
        pole1 = (0.5, 1.0, 0.0)
        if u < GRAB:
            hand = (SX, hilt_y(u), 0.0)
            b = u - DROP
            ang = 90 + (9 * math.exp(-b / 4.5) * math.sin(b * 1.9) if b > 0 else 0)
            if b > 0:                                          # ucu sapli, kabza titrer
                L = 112
                hand = (SX + L * math.sin(math.radians(ang - 90)), 270 - L * math.cos(math.radians(ang - 90)), 0.0)
        else:
            hand = h1
            ang = 90 + 146 * sm(GRAB + 6, CUT - 3, u)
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
            c = sm(COIL, END, u)
            top = (15 + 7 * c, -13 - 2 * c, -30)                # sol omzunun yani: kameraya yakin, okunur
            low = add(R["chest"], (2, 44, -34))
            h1 = lerp(lerp((RUB_B[0] + DX, RUB_B[1], Z1 + 4), low, sm(RUB1, RUB1 + 5, u)), add(R["chest"], top), sm(RUB1 + 3, COIL, u))
            a = math.radians(170 - (170 + 54 - 9 * c) * v)      # uc asagidan arkaya, oradan yukari doner
            z = 0.12 + 0.10 * v
            n = math.sqrt(1 - z * z)
            dv = (n * math.cos(a), n * math.sin(a), z)
            free = add(R["chest"], (22, 50, -30))
            h2 = lerp(free, add(h1, dv, -13), sm(RUB1 + 3, COIL - 1, u))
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
            sp = 4 + 9 * rub(u)
            for _ in range(int(3 + 7 * rub(u))):
                a = r.gauss(-0.55, 0.55)
                v = sp * r.uniform(.6, 1.7)
                out.append((u, c, (v * math.cos(a), v * math.sin(a), -abs(r.gauss(0, .55)) * v), r.uniform(4, 10), r.uniform(1.6, 3.4)))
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


def flare(dr, p, r, seed, cols=((0xFF, 0x9A, 0x18), (0xFF, 0xF4, 0xB8))):
    """Temas noktasinda duzensiz yildiz."""
    rr = random.Random(seed)
    v = dr.cam.view(p)
    if v[2] < 20:
        return
    X = dr.cam.proj(v)
    a0 = rr.uniform(0, 1)
    for col, k in zip(cols, (1.0, .55)):
        for m in range(7):
            a = a0 + math.tau * m / 7
            L = r * k * (1.0 if m % 2 else .55) * (.8 + .4 * ((m * 37 + seed) % 10) / 10)
            for i in range(4):
                f0, f1 = i / 4, (i + 1) / 4
                dr.flat((X[0] + L * f0 * math.cos(a), X[1] + L * f0 * math.sin(a)), (X[0] + L * f1 * math.cos(a), X[1] + L * f1 * math.sin(a)),
                        max(1, r * .28 * k * (1 - f0)), col)


# ------------------------------------------------------------------ kareler
def camera(M, u):
    if u < CUT:
        k = 0.0
        if DROP <= u < DROP + 5:
            k = 4 * math.exp(-(u - DROP) / 1.3) * (-1) ** int(u)
        if u < 8 or u >= GRAB + 4:                             # genis
            return Z.cam_at(-95, 146, 0.72, 0, (k, 0)), 0.0
        return Z.cam_at(62, 146, 1.12, 0, (k, -abs(k) * .7)), 0.0      # kasima ve kilic: yakin
    if u <= RUB1:                                               # surtme: duz yandan, ince titresim
        r, a = random.Random(int(u) * 5), 0.0
        if u >= RUB0:
            a = .5 + 1.4 * rub(u)
        return Z.cam_at(-58, 152, 1.12, 0, (r.uniform(-a, a), r.uniform(-a, a))), 0.0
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
            dr.seg(p, q, 2.4, (0xFF, 0x8A, 0x1C) if hot < 3 else (0xFF, 0xC8, 0x80) if hot < 6 else WHITE)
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
        if DROP + 1 <= u <= DROP + 4:                          # irkilme cizgileri
            e = R["head"]
            Y.ticks(dr, e[0], e[1], u - DROP - 1, (-150, -178, -122), 30, 11)
        return Frame(dr.items, tween=1, background=0, camera=None)
    g = Q.draw_body(dr, R, BLACK, persp, eyes=persp)
    depth = lambda p: cam.view(p)[2]
    side = Q.norm(Q.cross(dv, Q.cross((0, 1, 0), dv) if abs(dv[1]) < .95 else (0, 0, 1)))
    g.append(((depth(h) + depth(add(h, dv, 60))) / 2 + 2, lambda: sword(dr, h, dv, side)))
    if RUB1 + 2 <= u <= COIL:                                   # kilicin savrulma izi: incelen firca yayi
        def arc():
            n = 9
            pr = [pose(M, max(RUB1 + .01, u - 1.7 * i / n), start) for i in range(n + 1)]
            tp = [add(a[1], a[2], 104) for a in pr]
            for i in range(n):
                dr.seg(tp[i], tp[i + 1], 9 * (1 - i / n) + 1, (0x50, 0x5A, 0x66), wb=9 * (1 - (i + 1) / n) + .6, parts=2)
        g.append((depth(add(h, dv, 104)) + 5, arc))
    for _, fn in sorted(g, key=lambda q: -q[0]):
        fn()
    draw_sparks(dr, sparks, u)
    if RUB0 <= u <= RUB1:
        c = contact(M, u, start)
        if c[0] <= P.c[0] + P.w / 2 + 2:
            flare(dr, c, 13 + 13 * rub(u) + 4 * (int(u) % 2), int(u))
    b = u - (END - 10)                                         # gerilme: kilicin ucundan parilti
    if 0 <= b < 5:
        flare(dr, add(h, dv, 92), (16, 30, 24, 14, 7)[int(b)], 3, ((0x9C, 0xC8, 0xE8), WHITE))
    return Frame(dr.items, tween=1, background=0, camera=None)


def setup():
    S, P = Y.setup()
    O, K, I, N = S
    M = scene(K)
    s = Z.END + Y.END
    R0 = Q.arms(O, K, Q.body(K, s, "K"), s)
    start = {n: tuple(a - b for a, b in zip(R0[n], R0["chest"])) for n in ("h1", "h2")}
    e = Y.END                                                  # Naoya da kilica irkilir, sonra kollarini indirir
    N.k(e + DROP, x=-288, lean=1, chest=3, neck=5)
    N.k(e + DROP + 3, x=-292, lean=-7, chest=0, neck=0)
    N.k(e + DROP + 9, x=-289, lean=-1, chest=3, neck=3)
    N.k(e + RUB1 - 1, x=-289, lean=0, chest=3, neck=4)         # kilic kalkinca geri cekilir
    N.k(e + COIL, x=-296, lean=-13, chest=-4, neck=4)
    N.k(e + END, x=-297, lean=-15, chest=-5, neck=5)
    return S, P, M, start


def frames_new():
    S, P, M, start = setup()
    sp = make_sparks(M, P, start)
    return [frame(S, P, M, sp, start, float(u)) for u in range(1, END + 1)]
