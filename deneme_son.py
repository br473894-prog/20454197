"""
MKR vs I.G – deneme, 3. bolum: SON DARBE (deneme.py bunu seri yumrugun sonuna ekler).

Kurulma -> omuzdan duz dev yumruk -> impact dizisi (her kare farkli grafik) -> yandan RONTGEN
(I.G'nin kafatasi ve MKR'nin yumruk kemikleri, agir cekim) -> I.G yay cizerek ucar, sirtustu duser, kayar.
"""
import math
import random

import deneme as D
import deneme_seri as Q
from pivot_format import Frame, Instance

C = 117                    # temas ani (yerel s)
END = 150
WHITE, BLACK = (255, 255, 255), (0, 0, 0)
BG_WHITE, BG_BLACK, BG_RED = 0, 7, 16
sm, lerp, add = Q.smooth, Q.lerp, Q.add


# ------------------------------------------------------------------ hareket
def keys(O, K):
    T = Q.T0
    k, o = (lambda s, kind="m", **q: K.k(T + s, kind, **q)), (lambda s, **q: O.k(T + s, **q))
    # MKR: arka bacaktan iter, on ayak iceri basar, agirlik one gecer
    K.step("f2", T + 113.5, T + C - 0.6, 112, lift=7)
    k(115, x=169, y=192, lean=8, chest=2, neck=0)
    k(C, x=150, y=190, lean=27, chest=6, neck=-24)
    k(C + 2, x=148, y=193, lean=30, chest=7, neck=-26)
    k(C + 8, x=148, y=192, lean=29, chest=7, neck=-24)
    k(C + 12, x=147, y=191, lean=28, chest=8, neck=-20)
    k(C + 20, x=151, y=178, lean=6, chest=7, neck=4)          # dogrulur, omuzlari duser, yerdeki I.G'ye bakar
    k(END, x=153, y=177, lean=2, chest=6, neck=7)
    K.step("f1", T + C + 13, T + C + 19, 186, lift=6)
    # I.G: bastan savrulur, sirti yere paralel ucar, sirtustu duser, bir kez seker, kayarak durur
    o(C - 0.5, x=41, y=191, lean=6, chest=10, neck=14, u1=94, b1=16, u2=84, b2=22)
    o(C, x=40, y=190, lean=-6, chest=-4, neck=-16)
    for a, x, y, le, ch, ne in ((1, 24, 184, -22, -14, -24), (2, 7, 178, -34, -16, -22), (4, -27, 170, -52, -14, -14),
                                (6, -61, 172, -66, -10, -6), (8, -95, 190, -76, -6, 4), (10, -128, 224, -83, -3, 12),
                                (12, -159, 262, -88, 0, 18), (14, -184, 253, -86, -3, 14), (16, -205, 262, -89, 0, 16),
                                (20, -232, 263, -90, 0, 15), (27, -250, 263, -90, 0, 14), (33, -253, 263, -90, 0, 14)):
        o(C + a, x=x, y=y, lean=le, chest=ch, neck=ne)
    for a, u1, u2 in ((1, 60, 50), (3, 12, 0), (8, -4, -16), (12, -26, -40), (15, -8, -16), (19, 1, -3), (27, 1, 1)):
        o(C + a, u1=u1, b1=18, u2=u2, b2=14)
    fx = lambda a: O.v("x", T + C + a)
    for a, p1, p2 in ((1, (44, 259), (83, 262)), (2, (44, 252), (84, 254)), (4, (42, 236), (60, 226)),
                      (6, (24, 222), (32, 210)), (8, (-4, 224), (-2, 210)), (10, (-34, 238), (-36, 222))):
        o(C + a, f1=p1, f2=p2)
    for a, r1, y1, r2, y2 in ((12, 90, 250, 84, 222), (14, 92, 252, 88, 240), (16, 95, 264, 93, 254), (20, 95, 264, 88, 264),
                              (27, 95, 264, 86, 264), (33, 95, 264, 86, 264)):
        o(C + a, f1=(fx(a) + r1, y1), f2=(fx(a) + r2, y2))


def big_arm(O, R, s):
    """Arka kol. Kurulma: dirsek yandan acilip geriye gider, yumruk kulagin arkasinda durur (L seklinde).
    Vurus: yumruk ayni yukseklikten hedefe DUZ gider; dirsek arkasindan iter."""
    c, fw, g = R["s1"], R["fw"], R["h1"]
    side = add(add(c, fw, 2), (0, -22, 26))
    cock = add(add(c, fw, -33 - 3 * sm(107, 113, s)), (0, -31, 6))
    u = sm(97.5, 106.5, s)
    p = lerp(lerp(g, side, u), lerp(side, cock, u), u)
    pole = lerp((-fw[0] * 0.45, 1.0, 0.35), (-fw[0], 0.45, 0.35), sm(98, 105, s))
    if s > 113.4:
        H = Q.body(O, min(s, C), "O")["head"]
        v = min(1.0, (s - 113.4) / (C - 113.4)) ** 1.9
        p = lerp(p, add(H, (17, 2, 0)), v)
        pole = lerp(pole, (-fw[0] * 0.2, 1.0, 0.3), v)
        rho = sm(C + 15, C + 25, s)                         # kollar yana iner (gardda heykel gibi durmaz)
        r = sm(C + 10, C + 18, s)                            # yumruk havada kalir, sonra garda doner
        p = lerp(add(c, fw, 77) if s > C + 0.5 else p, add(add(c, fw, 26), (0, 6, 4)), r)
        if s > C + 0.5:
            p = lerp(p, add(p, (0, 3, 0)), 1 - r)
        p = lerp(p, add(c, (fw[0] * 5, 73, 0)), rho)
        pole = lerp(pole, (-fw[0], 0.35, 0.1), rho)
        # on kol: vurusla birlikte cene yanina cekilir
        q = lerp(add(add(R["s2"], fw, 3), (0, 30, -8)), add(add(R["s2"], fw, 27), (0, -7, 5)), sm(C + 10, C + 18, s))
        q = lerp(q, add(R["s2"], (fw[0] * 13, 71, 0)), rho)
        a = sm(113.4, C, s)
        R["e2"], R["h2"] = Q.ik3(R["s2"], lerp(R["h2"], q, a), 38, 40,
                                   lerp((-fw[0] * 0.45, 1.0, -0.35), (-fw[0], 0.35, -0.1), rho))
    R["e1"], R["h1"] = Q.ik3(c, p, 38, 40, pole)


def cam_at(x, y, scale, roll=0.0, kick=(0, 0)):
    return Q.Cam((x, y, 0), 0, 0, 1600, scale, roll, kick)


def follow_cam(s):
    d = Q.drift(110)
    u = sm(C - 1, C + 12, s)
    a = 9 * math.exp(-(s - C) / 1.6) if s >= C else 0
    kick = (a * (-1) ** int(s), -0.6 * a)
    return cam_at(120 + d - 193 * u, 150 - 8 * u, 1 - 0.32 * u, 0, kick)


# ------------------------------------------------------------------ grafik parcalari
def wedge(dr, P, a, r0, r1, w, col, tr=0):
    """Uca dogru incelen isin (disi kalin)."""
    c, q = math.cos(a), math.sin(a)
    n = 16
    for i in range(n):                                          # ic ice cizgiler: kenarda boncuk olusmaz
        x0 = r0 + (r1 - r0) * i / n
        dr.flat((P[0] + x0 * c, P[1] + x0 * q), (P[0] + r1 * c, P[1] + r1 * q), max(1.0, w * (i + .6) / n), col, tr)


def rays(dr, P, n, r0, w, col, seed, r1=520):
    r = random.Random(seed)
    for m in range(n):
        a = math.tau * (m + r.uniform(-.35, .35)) / n
        wedge(dr, P, a, r0 * r.uniform(.8, 1.5), r1, w * r.uniform(.4, 1.5), col)


def ring(dr, P, rad, w, col, tr=0, n=40):
    pts = [(P[0] + rad * math.cos(math.tau * i / n), P[1] + rad * math.sin(math.tau * i / n)) for i in range(n + 1)]
    for a, b in zip(pts, pts[1:]):
        dr.flat(a, b, w, col, tr)


def disc(dr, P, d, col, tr=0):
    dr.flat(P, (P[0] + .5, P[1]), d, col, tr)


def poly(dr, pts, w, col, tr=0):
    for a, b in zip(pts, pts[1:]):
        dr.flat(a, b, w, col, tr)


# ------------------------------------------------------------------ rontgen
FLESH, FLESH_E = (0x0C, 0x26, 0x3C), (0x2C, 0x62, 0x88)
RIM, FILL, SHADE = (0xF2, 0xFB, 0xFF), (0x9C, 0xCB, 0xE6), (0x1C, 0x46, 0x66)
HOT = (0xFF, 0x30, 0x20)


def xray(j, n):
    """Yandan rontgen. I.G saga bakar, yumruk sagdan gelir. j: 0..n-1; temas j=2'de."""
    dr = Q.Draw(cam_at(0, 0, 1))
    t = j - 2
    hit = t >= 0
    g = 0.0 if t < 0 else 1 - math.exp(-(t + 0.6) / 2.6)          # hasar 0..1
    zoom = 1.0 + 0.03 * j
    r = random.Random(40 + j)
    sh = (0, 0) if not hit else (r.uniform(-1, 1) * 9 * math.exp(-t / 1.8), r.uniform(-1, 1) * 7 * math.exp(-t / 1.8))
    base = (168 - 46 * g, 128 - 4 * g)
    ang = math.radians(-17 * g)                                    # kafa geriye doner

    def W(p):
        return (200 + (p[0] - 200) * zoom + sh[0], 150 + (p[1] - 150) * zoom + sh[1])

    def S(p, a=ang, piv=(-8, 58)):
        """kafa uzayi -> ekran (boyun ustunden doner)"""
        x, y = p[0] - piv[0], p[1] - piv[1]
        c, q = math.cos(a), math.sin(a)
        return W((base[0] + piv[0] + c * x - q * y, base[1] + piv[1] + q * x + c * y))

    def jaw(p):
        """cene ekleminden ayrica acilir ve geri kayar"""
        a, h = math.radians(15 * g), (2, 28)
        x, y = p[0] - h[0], p[1] - h[1]
        return S((h[0] - 9 * g + math.cos(a) * x - math.sin(a) * y, h[1] + 5 * g + math.sin(a) * x + math.cos(a) * y))

    def bones(parts):
        for grow, col in ((0, RIM), (-6, FILL)):
            for a, b, w in parts:
                dr.flat(a, b, max(1.0, (w + grow) * zoom), col)

    fx = {0: 128, 1: 62}.get(j, 0.0) if t < 0 else -20 - 62 * g    # yumruk: hizla girer, icine oturur
    F = lambda x, y: W((238 + fx + x, 140 + y))
    # --- et golgesi
    neck = [S((-14, 60)), W((base[0] - 22 + 14 * g, 330))]
    for e, col in ((7, FLESH_E), (0, FLESH)):
        dr.flat(neck[0], neck[1], (70 + e) * zoom, col)
        disc(dr, S((2, 4)), (206 + e) * zoom, col)
        dr.flat(F(34, 0), F(330, 26), (74 + e) * zoom, col)
        disc(dr, F(34, 0), (96 + e) * zoom, col)
    # --- boyun omurlari
    v0, v1 = (-20, 78), (base[0] - 22 + 14 * g, 330)
    top = S(v0)
    bot = W(v1)
    for m in range(6):
        u = m / 5.0
        bx = top[0] + (bot[0] - top[0]) * u - 12 * g * math.sin(math.pi * u)
        by = top[1] + (bot[1] - top[1]) * u
        bones([((bx - 11, by), (bx + 11, by + 2), 17), ((bx - 14, by + 4), (bx - 30, by + 11), 8)])
    # --- alt cene (ayri kemik)
    bones([(jaw((2, 26)), jaw((8, 62)), 22), (jaw((8, 62)), jaw((54, 78)), 21), (jaw((54, 78)), jaw((62, 68)), 20)])
    # --- kafatasi
    bones([(S((-22, -20)), S((-21, -20)), 138), (S((8, -28)), S((9, -28)), 122), (S((-46, 2)), S((-45, 2)), 82),
           (S((38, -14)), S((44, 4)), 40), (S((34, 14)), S((54, 38)), 36), (S((4, 20)), S((40, 26)), 24)])
    # goz cukuru, burun boslugu, kulak, sakak, dikis
    disc(dr, S((42, 0)), 33 * zoom, SHADE)
    disc(dr, S((43, 1)), 24 * zoom, (0x06, 0x14, 0x20))
    poly(dr, [S((68, 14)), S((60, 30))], 9 * zoom, SHADE)
    disc(dr, S((-4, 26)), 9 * zoom, SHADE)
    poly(dr, [S((8, 20)), S((26, 18)), S((44, 24))], 2.4 * zoom, SHADE)
    poly(dr, [S((-2, -92)), S((-8, -70)), S((-2, -52)), S((-10, -30)), S((-4, -10))], 2 * zoom, SHADE)
    # disler: ust sira kafada, alt sira cenede; ondekiler kirilir
    for m in range(7):
        x = 30 + 6.2 * m
        broken = hit and m >= 4
        if not broken:
            dr.flat(S((x, 51 + .5 * m)), S((x, 57 + .3 * m)), 5 * zoom, RIM)
        if not (hit and m >= 5):
            dr.flat(jaw((x - 2, 61 + .6 * m)), jaw((x - 2, 65 + .6 * m)), 4.6 * zoom, RIM)
    # --- MKR'nin onkol ve yumruk kemikleri
    push = 5 * g
    bones([(F(96, -10), F(330, 8), 19), (F(94, 14), F(330, 40), 15), (F(92, -8), F(97, -8), 25), (F(90, 14), F(96, 15), 21)])
    bones([(F(80, y0), F(80.5, y0), 17) for y0 in (-18, -4, 10, 22)])
    for m in range(4):
        y0, y1 = -20 + 13 * m, -27 + 17 * m
        bones([(F(72, y0), F(27 + push, y1), 12)])                                         # tarak
        bones([(F(20 + push, y1), F(6 + push, y1 + 4), 13), (F(8 + push, y1 + 9), F(26 + push, y1 + 11), 9)])   # parmak
    # --- catlaklar: darbe noktasindan dallanir
    if hit:
        P0 = (62, 22)
        rr = random.Random(77)
        for m, (deg, L) in enumerate(((188, 128), (212, 150), (238, 112), (165, 82), (262, 74), (140, 54))):
            p, a, pts = P0, math.radians(deg), [P0]
            for i in range(8):
                a2 = a + rr.uniform(-.65, .65)
                p = (p[0] + L / 8 * math.cos(a2), p[1] + L / 8 * math.sin(a2))
                pts.append(p)
            cut = 1 + int(round(7 * min(1.0, (t + 1) / 4.0)))
            for i in range(cut):
                w = (6.0 - 0.55 * i) * (0.6 + 0.5 * g)
                dr.flat(S(pts[i]), S(pts[i + 1]), max(1.4, w * zoom), (0x04, 0x0C, 0x14))
                if i in (2, 4) and t >= 1:
                    b = a + (0.9 if (i + m) % 2 else -0.9)
                    e = (pts[i][0] + 20 * math.cos(b), pts[i][1] + 20 * math.sin(b))
                    dr.flat(S(pts[i]), S(e), 2.2 * zoom, (0x04, 0x0C, 0x14))
        # darbe noktasi kizarir
        q = S((66, 24))
        for d, tr in ((76, 205), (50, 180), (28, 140)):
            disc(dr, q, d * zoom * (1.15 - .25 * min(1, t / 5)), HOT, min(250, tr + 6 * t))
        # kirik dis ve kemik parcalari disari sacilir (agir cekim)
        for m in range(12):
            a = math.radians(rr.uniform(-105, 100))
            v = rr.uniform(9, 20)
            R = v * 5.2 * (1 - math.exp(-(t + .4) / 4.5))
            c = (q[0] + 10 + R * math.cos(a), q[1] + 12 + R * math.sin(a) + 0.25 * t * t)
            b = rr.uniform(0, 6) + 0.22 * t * rr.choice((-1, 1))
            l = rr.uniform(3, 7)
            dr.flat((c[0] - l * math.cos(b), c[1] - l * math.sin(b)), (c[0] + l * math.cos(b), c[1] + l * math.sin(b)),
                    rr.uniform(4, 7), RIM)
        if t < 3:
            ring(dr, q, 46 + 62 * t, 7 - 2 * t, RIM, 40 + 60 * t)
    return Frame(dr.items, tween=1, background=BG_BLACK, camera=None)


# ------------------------------------------------------------------ impact dizisi
def impacts(anim, O, K):
    import mkr_devam as M
    fig = lambda n: M.find_fig(anim, n)
    d = Q.drift(110)
    H = Q.body(O, C, "O")["head"]
    P3 = add(H, (18, 2, 0))                                    # temas noktasi
    ids = [97000]

    def asset(name, x, y, sc, col=None, tr=0, rot=0.0, src=None):
        ti, f = fig(name)
        ids[0] += 1
        return Instance(ids[0], ti, [q.angle + rot for q in f.segments], x, y, sc,
                        M.colb(col) if col else bytes(4), tr)

    def still(scale, bg, ck, co, before=None, after=None, roll=0.0, off=(0, 0), s=C):
        cam = cam_at(P3[0] + off[0], P3[1] + off[1], scale, roll)
        hit = cam.proj(cam.view(P3))

        def extra(dr, RO, RK, phase):
            fn = after if phase else before
            if fn:
                fn(dr, hit)
        return Q.frame(O, K, float(s), cam=cam, cols=(ck, co), bg=bg, extra=extra)
    wide = (P3[0] and 40, 25)
    out = []
    # 1 temas: siyah zemin, beyaz siluetler, dev isinlar
    out.append(still(1.35, BG_BLACK, WHITE, WHITE, lambda dr, p: rays(dr, p, 26, 60, 34, (0x70, 0x70, 0x70), 1),
                     lambda dr, p: (disc(dr, p, 58, WHITE), rays(dr, p, 9, 26, 7, WHITE, 2, 150)), off=wide))
    # 2 beyaz zemin, siyah siluet, siyah dikenler
    out.append(still(1.75, BG_WHITE, BLACK, BLACK, lambda dr, p: rays(dr, p, 20, 95, 62, BLACK, 3),
                     lambda dr, p: (disc(dr, p, 64, BLACK), disc(dr, p, 50, WHITE)), roll=-7, off=(25, 15)))
    # 3 kirmizi zemin, siyah siluet, beyaz halka
    out.append(still(1.75, BG_RED, BLACK, BLACK, lambda dr, p: (disc(dr, p, 250, (0xF0, 0x20, 0x18)), disc(dr, p, 160, WHITE)),
                     lambda dr, p: ring(dr, p, 104, 9, WHITE), roll=-7, off=(25, 15)))
    # 4-13 RONTGEN (agir cekim)
    n = 12
    out += [xray(j, n) for j in range(n)]
    # 14 siyah zemin: kullanicinin kendi impact halkasi + yalniz yumruk ve kafa
    f = still(1.5, BG_BLACK, WHITE, WHITE, lambda dr, p: (rays(dr, p, 14, 150, 40, (0xB0, 0x10, 0x10), 6), ring(dr, p, 92, 16, WHITE), ring(dr, p, 132, 6, WHITE)),
              None, roll=6, off=(30, 18), s=C + .4)
    out.append(f)
    # 15 kullanicinin impact1 patlamasi, siyah siluet
    sc = 2.7
    f = still(1.5, BG_WHITE, BLACK, BLACK, None, None, roll=6, off=(30, 18), s=C + .7)
    ti, _ = fig("impact1")
    ids[0] += 1
    f.instances.insert(0, Instance(ids[0], ti, [0.0], 245 - 0.8 * 300 * sc, 140, sc, M.colb(WHITE), 0, obj_byte=0))
    out.append(f)
    # 16 beyaz flas: siluetler soluk
    out.append(still(1.2, BG_WHITE, (0xB8, 0xB8, 0xB8), (0xDC, 0xDC, 0xB8), None, None, off=(40, 25), s=C + 1))
    return out


# ------------------------------------------------------------------ kareler
def smear_arm(O, K, s, span=0.9):
    def extra(dr, RO, RK, phase):
        if phase:
            return
        for m in range(5):
            R = Q.arms(O, K, Q.body(K, s - span * (5 - m) / 5, "K"), s - span * (5 - m) / 5)
            Q.limb(dr, (R["s1"], R["e1"], R["h1"]), (0x18, 0x18, 0x18), 0, tr=215 - 30 * m)
    return extra


def trail(O, K, s):
    """I.G ucarken arkasinda (saginda) hiz cizgileri; yere degince toz."""
    def extra(dr, RO, RK, phase):
        a = s - C
        if phase == 0 and 1 <= a <= 9:
            r = random.Random(int(s) * 7)
            for m in range(7):
                J = RO[("head", "chest", "belly", "hip", "k1", "k2", "chest")[m]]
                p = add(J, (r.uniform(14, 26), r.uniform(-9, 9), 0))
                dr.seg(p, add(p, (r.uniform(35, 75), -4 if a < 5 else -16, 0)), 2.6, (0x55, 0x55, 0x55), int(40 + 18 * a))
        if phase:
            import deneme_naoya as Y
            for t0, n in ((12, 4), (16, 2)):
                Y.puff(dr, O.v("x", Q.T0 + C + t0) + Q.drift(110) - 20, a - t0, t0, n, 1.5)
        if phase and 17 <= a <= 27:                                # kayma cizgileri
            x = RO["hip"][0]
            for m in range(3):
                dr.seg((x + 100 + 9 * m, 262 + 3 * m, 0), (x + 100 + 9 * m + (28 - a) * 4, 262 + 3 * m, 0), 2.2,
                       (0x88, 0x88, 0x88), int(60 + 17 * (a - 17)))
    return extra


def frames_new(anim):
    O, K = Q.scene()
    out = []
    for s in range(114, C):
        ex = smear_arm(O, K, s) if s >= 115 else None
        out.append(Q.frame(O, K, float(s), cam=follow_cam(s), extra=ex))
    out.append(Q.frame(O, K, float(C), cam=follow_cam(C), extra=smear_arm(O, K, C)))
    out += impacts(anim, O, K)
    for s in range(C + 1, END + 1):
        out.append(Q.frame(O, K, float(s), cam=follow_cam(s), extra=trail(O, K, s)))
    return out
