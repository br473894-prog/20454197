"""
MKR vs I.G – deneme, 4. bolum: NAOYA (deneme.py bunu son darbenin arkasina ekler).

Naoya kare kare atlayarak gelir -> yerdeki I.G'yi tekmeyle havaya firlatir -> I.G yere dusmeden yanina
sicrayip avucuyla dokunur -> I.G cam kareye donusur (Projeksiyon Buyusu) -> cam dik iner, Naoya yaninda durur.
Zaman t: bu bolumun yerel karesi. Butun koordinatlar dunya koordinati.
"""
import math

import deneme as D
import deneme_seri as Q
import deneme_son as Z
from pivot_format import Frame

HAIR, TIP = (0xF4, 0xC8, 0x34), (0x26, 0x20, 0x1C)               # sari sac, koyu uclar
SKIN, TOP, PANTS, LINE = (0xEE, 0xC0, 0x96), (0xEC, 0xE6, 0xD6), (0x2C, 0x30, 0x4C), (0x30, 0x2C, 0x2C)
N_COL, GHOST = PANTS, (0x5E, 0x9C, 0xBE)
GLASS, GLASS_E, GLASS_D = (0xD6, 0xEF, 0xFA), (0x4A, 0xA6, 0xCC), (0x8C, 0xC8, 0xE2)
WHITE, BLACK = (255, 255, 255), (0, 0, 0)
G, sm, lerp = 265.0, Q.smooth, Q.lerp

IN, KICK, JUMP, TOUCH, FALL, LAND, END = 7, 21, 34, 38, 50, 58, 78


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
    for j in range(1, 34):
        t = KICK + j * 0.5
        u = (t - KICK) / (TOUCH - KICK)
        x = x0 + 150 * (1 - (1 - u) ** 1.5)
        y = 14 + (y0 - 14) * ((t - ap) / (ap - KICK)) ** 2
        th = -90 + 142 * (1 - (1 - u) ** 1.7)                       # govde saat yonunde doner
        k = min(1.0, (t - KICK) / 3.0)
        I.k(t, x=x, y=y, lean=th, chest=16 * k, neck=14 - 30 * k)
        for f, lag, L, sp in (("f1", 34, 90, 4), ("f2", 8, 74, 20)):   # bacaklar donuste geride kalir
            a = math.radians(th - lag * k)
            I.k(t, **{f: (x - math.sin(a) * (94 - (94 - L) * k) + sp * k * math.cos(a),
                          y + math.cos(a) * (94 - (94 - L) * k) + sp * k * math.sin(a))})
        I.k(t, u1=th + 90 + 48 * k, b1=18 + 22 * k, u2=th + 90 - 62 * k, b2=14 + 30 * k)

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
    k(KICK + 9, x=-368, y=190, lean=12, chest=6, neck=-28, f1=(-338, G), u1=112, b1=50, u2=84, b2=60)
    k(JUMP - 1, x=-360, y=214, lean=34, chest=10, neck=-52, f1=(-338, G), f2=(-398, G), u1=160, b1=20, u2=150, b2=20)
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
        """merkez x, y, yatay daralma acisi (cam kendi ekseninde doner), yatiklik"""
        x, y = self.c
        gy = 269 - self.h / 2
        slow = 5 * sm(TOUCH, FALL, t)
        f = min(1.0, max(0.0, (t - FALL) / (LAND - FALL))) ** 2
        yy = y + slow + (gy - y - 5) * f
        b = t - LAND
        if 0 < b < 5:                                         # kucuk sekme
            yy -= 9 * math.sin(math.pi * b / 5)
        phi = 34 * sm(TOUCH + 3, FALL + 2, t) - 20 * sm(FALL + 2, LAND + 8, t)
        roll = 9 * sm(TOUCH + 2, FALL, t) - 9 * sm(FALL, LAND, t)
        if b > 0:
            roll += 3.0 * math.exp(-b / 4.0) * math.sin(b * 1.1)
        return x, yy, phi, roll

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
    """Sicrama, dokunma, inis: avuc camin sol kenarinda kalir."""
    k = N.k

    def by_pane(t, dx, y, lean, chest, neck, feet, **arm):
        e = P.at(t, (-P.w / 2, 0))
        k(t, x=e[0] - dx, y=y, lean=lean, chest=chest, neck=neck, **arm)
        k(t, f1=(e[0] - dx + feet[0], y + feet[1]), f2=(e[0] - dx + feet[2], y + feet[3]))

    def palm(t, frac):
        e = P.at(t, (-P.w / 2, P.h * frac))
        N.reach(t, "2", (e[0] - 6, e[1]))
    cy = P.c[1]
    k(JUMP + 1, x=-318, y=140, lean=26, chest=4, neck=-40, f1=(-350, 226), f2=(-318, 196), u1=170, b1=40, u2=-40, b2=60)
    by_pane(JUMP + 3, 128, cy + 78, 24, 6, -30, (-52, 62, -10, 78), u1=160, b1=45, u2=-30, b2=40)
    by_pane(TOUCH, 82, cy + 50, 16, 8, -14, (-62, 52, -4, 72), u1=150, b1=50)
    by_pane(TOUCH + 4, 80, cy + 52, 13, 7, -10, (-66, 50, -4, 74), u1=156, b1=48)
    by_pane(FALL, 78, cy + 56, 10, 6, -6, (-60, 58, 0, 78), u1=162, b1=46)
    for t in (TOUCH, TOUCH + 2, TOUCH + 4, TOUCH + 7, TOUCH + 10, FALL):
        palm(t, -0.12 - 0.02 * 0)
    def edge(y, t):
        """camin sol kenarinda y yuksekligindeki nokta (6 px disarisi)"""
        a, b = P.at(t, (-P.w / 2, -P.h / 2)), P.at(t, (-P.w / 2, P.h / 2))
        u = max(0.05, min(0.95, (y - a[1]) / (b[1] - a[1])))
        return a[0] + (b[0] - a[0]) * u - 6, a[1] + (b[1] - a[1]) * u
    # serbest dusus: once Naoya yere basar, coker, dogrulur
    e = P.at(END, (-P.w / 2, 0))[0]
    fx = e - 60
    k(LAND - 1, x=fx, y=184, lean=10, chest=6, neck=-2, f1=(fx - 26, G), f2=(fx + 24, G), u1=150, b1=50, u2=20, b2=70)
    k(LAND + 2, x=fx, y=208, lean=26, chest=10, neck=-8, u1=138, b1=60, u2=40, b2=80)
    k(LAND + 12, x=fx, y=171, lean=-3, chest=3, neck=2, u1=128, b1=86)
    k(END, x=fx, y=171, lean=-4, chest=3, neck=3, f1=(fx - 26, G), f2=(fx + 24, G), u1=128, b1=86)
    for t in (FALL + 3, FALL + 5, LAND - 1, LAND + 2, LAND + 4, LAND + 7, LAND + 9, LAND + 12, END):
        N.reach(t, "2", edge(N.spine(t)[2][1] + 6 * sm(LAND, LAND + 10, t) - 8 * (1 - sm(FALL, LAND, t)), t))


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
    mid = lambda a, b, u: z((J[a][0] + (J[b][0] - J[a][0]) * u, J[a][1] + (J[b][1] - J[a][1]) * u))

    def cloth(parts, c):                                      # ince koyu kenar, sonra kumas
        for rim, cc in ((2.6, LINE), (0, c)):
            for p, q, w, wb in parts:
                dr.seg(p, q, w, cc, wb=wb, parts=4 if wb != w else 1, rim=rim)

    def arm(e, k):                                            # genis kimono kolu, ucunda el
        dr.dot(z(J[k]), 12, LINE, rim=2.6)
        dr.seg(mid(e, k, .6), z(J[k]), 10, SKIN)
        dr.dot(z(J[k]), 12, SKIN)
        cloth([(z(J[2]), z(J[e]), 14, 15), (z(J[e]), mid(e, k, .66), 15, 20)], TOP)

    def leg(k, f):                                            # hakama: asagi dogru genisler
        dr.dot(z(J[f]), 12, SKIN)
        cloth([(z(J[0]), z(J[k]), 17, 19), (z(J[k]), mid(k, f, .86), 19, 25)], PANTS)
    arm(5, 7)
    leg(9, 11)
    dr.seg(z(J[2]), z(J[3]), 11, SKIN)
    leg(10, 12)
    cloth([(mid(0, 1, .25), z(J[1]), 16, 16), (z(J[1]), z(J[2]), 16, 17)], TOP)
    dr.seg(mid(0, 1, .12), mid(0, 1, .42), 17, PANTS)         # kusak
    ax = (J[4][0] - J[3][0], J[4][1] - J[3][1])
    L = math.hypot(*ax)
    up = (-ax[0] / L, -ax[1] / L)
    fw = (-up[1] * F.face, up[0] * F.face)
    q = lambda x, y: z((h[0] + fw[0] * x + up[0] * y, h[1] + fw[1] * x + up[1] * y))
    dr.seg(mid(1, 2, .35), z((J[2][0] + fw[0] * 5, J[2][1] + fw[1] * 5)), 2.4, LINE)     # yaka
    dr.dot(z(h), 40, LINE, rim=1.6)
    dr.dot(z(h), 39, SKIN)
    # sac: tepeden arkaya yatik tutamlar, uclari koyu
    locks = (((13, 9), (19, 15), (24, 10), 8), ((9, 13), (15, 22), (21, 23), 9), ((1, 15), (4, 26), (9, 31), 10),
             ((-7, 13), (-9, 24), (-8, 31), 10), ((-13, 8), (-20, 17), (-23, 23), 10), ((-16, 0), (-24, 5), (-30, 7), 10),
             ((-15, -8), (-22, -8), (-28, -10), 9))
    for a, b, c, w in locks:
        dr.seg(q(*b), q(*c), w * 1.05, TIP, wb=w * .35, parts=4)
    for a, b, c, w in locks:
        dr.seg(q(*a), q(*b), w * 1.5, HAIR, wb=w * 1.0, parts=4)
    for a, b, w in (((-9, 12), (9, 13), 12), ((-13, 3), (-10, 10), 12), ((-14, -7), (-13, 3), 9)):
        dr.seg(q(*a), q(*b), w, HAIR)
    dr.seg(q(10, 3), q(17, 1), 2.6, TIP)                      # kisik goz
    dr.seg(q(9, 7), q(17, 4), 2, TIP)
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
       "Y": [((0, 0), (.5, .5)), ((1, 0), (.5, .5)), ((.5, .5), (.5, 1))]}


def label(dr, h, tr=0):
    x = h[0] - 34
    for c in "NAOYA":
        for a, b in LET[c]:
            dr.seg((x + 10 * a[0], h[1] - 58 + 14 * a[1], 0), (x + 10 * b[0], h[1] - 58 + 14 * b[1], 0), 3, N_COL, tr)
        x += 14.5


def camera(P, t):
    d = Q.drift(110)
    keys = [(0, 120 + d - 193, 142, 0.68), (IN, -185, 142, 0.54), (KICK - 1, -180, 144, 0.55), (KICK + 5, -180, 128, 0.55),
            (JUMP, -182, 120, 0.57), (TOUCH, P.c[0] - 45, P.c[1] + 12, 1.02), (FALL, P.c[0] - 38, P.c[1] + 18, 1.10),
            (LAND + 4, -80, 142, 0.68), (END, -80, 142, 0.70)]
    v = [D.curve([(k[0], k[i], "m") for k in keys], t) for i in (1, 2, 3)]
    a = 0.0
    for t0, A in ((KICK, 8.0), (TOUCH, 6.0), (LAND, 5.0)):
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
    if JUMP <= t < TOUCH:
        tN = JUMP + 1 + 2 * ((t - JUMP) // 2)
    # izler
    for t0, a, life in ((IN, IN + 2, 9), (IN + 2, IN + 4, 9), (JUMP - 1, JUMP, 9), (JUMP + 1, JUMP + 2, 9), (JUMP + 3, TOUCH, 8)):
        if a <= t < a + life and not inv:
            snapshot(dr, N, t0, int(120 + 125 * (t - a) / life))
    RK = Q.arms(O, K, Q.body(K, s, "K"), s)
    for _, fn in sorted(Q.draw_body(dr, RK, ck, 0), key=lambda q: -q[0]):
        fn()
    if inv:                                                   # darbe isinlari
        c = (-318, 255, 0) if t < JUMP else P.at(t, (-P.w / 2, 0))
        Z.rays(dr, cam.proj(cam.view(c)), 22, 80, 22, (0x60, 0x60, 0x60), int(t))
    front = t >= TOUCH
    if t >= IN and not front:
        person(dr, N, tN, cn, hair=not inv)
    if front:
        P.draw(dr, t, inv)
        person(dr, N, t, cn, hair=not inv)
    else:
        person(dr, I, t, ci)
    if IN + 4 <= t < KICK + 1 and not inv:
        label(dr, N.head(t))
    if t >= LAND + 6:
        label(dr, N.head(t), int(255 * (1 - sm(LAND + 5, LAND + 11, t))))
    # tekme yayi ve toz
    if KICK <= t <= KICK + 4 and not inv:
        for m in range(6):
            a, b = t - 0.22 * (m + 1), t - 0.22 * m
            if a >= KICK - 1:
                p, q = N.joints(a)[11], N.joints(b)[11]
                dr.seg((p[0], p[1], 0), (q[0], q[1], 0), 13 - m, N_COL, 90 + 24 * m)
    if KICK + 1 <= t <= KICK + 9:
        for m in range(4):
            J = I.joints(t)[(0, 2, 11, 12)[m]]
            L = 60 * math.exp(-(t - KICK) / 5)
            dr.seg((J[0] - 6 + 4 * m, J[1] + 22, 0), (J[0] - 14 + 4 * m, J[1] + 22 + L, 0), 2.6, (0x66, 0x66, 0x66), int(40 + 20 * (t - KICK)))
    for t0, x, n in ((IN + 4, -400, 6), (KICK, -345, 8), (JUMP, -365, 8), (LAND, P.c[0], 12)):
        b = t - t0
        if 0 <= b < 9 and not inv:
            import random
            r = random.Random(t0)
            e = 1 - math.exp(-(b + .5) / 3)
            for m in range(n):
                p = (x + (1 if m % 2 else -1) * r.uniform(20, 85) * e, 268 - r.uniform(4, 26) * e, 0)
                dr.dot(p, r.uniform(7, 15) * (.5 + .6 * e), (0xB0, 0xB0, 0xB0), int(100 + 17 * b))
    # dokunma: ic ice kareler disa acilir
    b = t - TOUCH
    if 0 < b <= 6 and not inv:
        for m in range(3):
            g = 1 + 0.13 * (m + 1) * b
            rect(dr, P.c[0] - P.w / 2 * g, P.c[1] - P.h / 2 * g, P.c[0] + P.w / 2 * g, P.c[1] + P.h / 2 * g, 3, GLASS_E, int(min(250, 60 + 45 * m + 26 * b)))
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
        if t in (KICK, TOUCH):
            out.append(frame(S, P, float(t), inv=True))
        out.append(frame(S, P, float(t)))
        if t in (KICK, TOUCH):
            out += [frame(S, P, t + 0.1), frame(S, P, t + 0.25)]
    return out
