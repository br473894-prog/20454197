"""Saitama 6: SERIOUS MODE. Enerji topu ona bir sey yapmaz, ama elindeki poset yanar. Bu sefer is ciddi."""
import math

from kj_awaken import bars
from sai_motor import *  # noqa: F401,F403

THROW, EX, OPEN, FACE, EYES, POSE, CARD, END = 26, 33, 60, 88, 112, 150, 194, 224
KX, VX = -110, 200
PUR, PUR2, DK = (0x8A, 0x3C, 0xC8), (0xC9, 0x8C, 0xF2), (0x2A, 0x14, 0x38)


def scene():
    K = Fig(SUIT, x=KX, h=97, lean=2, chest=6, neck=3, rh=(2, -75, 0), rf=(KX - 14, 0, 0), lf=(KX + 14, 0, 0), tw=0)
    V = Fig(BLACK, x=VX, h=90, yaw=180, lean=6, chest=6, neck=2, rf=(VX + 28, 0, 0), lf=(VX - 26, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4))
    k, v = K.k, V.k
    V.hold(3, "h", "lean", "chest", "neck", "rh", "lh")
    v(12, h=84, lean=-4, chest=-8, neck=-8, rh=(-6, 74, 12), lh=(10, 74, -12))
    v(THROW - 3, h=80, lean=-8, chest=-12, neck=-6, rh=(-16, 72, 12), lh=(-2, 73, -12))
    v(THROW + 1, h=82, lean=20, chest=14, neck=-14, rh=(66, 18, 0), lh=(68, 10, 0))
    v(THROW + 8, rh=(56, -26, 0), lh=(58, -34, 0), lean=22)
    # ---- Saitama kipirdamaz; duman dagilinca eline bakar
    K.hold(OPEN + 6, "neck", "chest", "rh", "lean")
    k(OPEN + 15, neck=20, chest=9)
    k(OPEN + 18, rh=(22, -58, 0))
    # ---- ciddi durus (onden)
    K.hold(POSE - 6, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    k(POSE - 3, h=93, lean=2, chest=2, neck=4, rh=(6, -62, 36), lh=(6, -62, -36), rf=(KX - 6, 0, -26), lf=(KX + 8, 0, 26))
    k(POSE + 10, h=91, lean=4, chest=2, neck=8)
    k(POSE + 22, h=90, neck=-4, chest=0)
    return K, V


def top(dr, p, s, f):
    """Enerji topu: koyu cekirdek, mor kabuk, cevresinde kisa yaylar."""
    c = dr.cam.scr((*p, 0))
    k = dr.cam.f / 6000 * s
    r = random.Random(f // 2)
    for q in range(11):
        an, L = r.uniform(0, math.tau), r.uniform(.8, 1.25) * k
        dr.needle((c[0] + .5 * k * math.cos(an), c[1] + .5 * k * math.sin(an)), (c[0] + L * math.cos(an + .3), c[1] + L * math.sin(an + .3)), .13 * k, (PUR, DK, PUR2)[q % 3], 5, 1, .35)
    for w, col in ((1.28, DK), (1.12, PUR), (.74, PUR2), (.4, WHITE)):
        dr.flat(c, (c[0] + .1, c[1]), w * k, col)


def artik(dr, h, a):
    """Yanmis posetin sapi ve dokulen kuller."""
    for s in (-1, 1):
        dr.seg((h[0], h[1] + 4, 0), (h[0] + 8 * s, h[1] + 20, 0), 3, OUT)
    dr.seg((h[0] - 8, h[1] + 20, 0), (h[0] - 11, h[1] + 27, 0), 5, (0x3A, 0x34, 0x34), wb=1, parts=2)
    dr.seg((h[0] + 8, h[1] + 20, 0), (h[0] + 7, h[1] + 25, 0), 5, (0x3A, 0x34, 0x34), wb=1, parts=2)
    r = random.Random(5)
    for q in range(12):
        t0 = r.uniform(0, 26)
        y = h[1] + 24 + 2.6 * ((a - t0) % 34)
        if a > t0 and y < 4:
            x = h[0] + r.uniform(-12, 12) + 5 * math.sin(.2 * a + q)
            dr.seg((x, y, 0), (x + 3, y + 1, 0), r.uniform(2.5, 5), (0x4A, 0x44, 0x46))


def frames():
    K, V = scene()

    def wind(t):
        if EX <= t < EX + 16:
            return (-30 * math.exp(-(t - EX) / 6), -6, 0)
        if t >= POSE - 14:
            return (-7, -13 - 4 * math.sin(.42 * t), 19 + 4 * math.sin(.3 * t))
        return (0, 0, 0)
    C = Cape(K, END, wind)
    tl = Timeline(END)
    tl.stop(EX, 3)
    T = tl.build()
    I = {n: tl.idx(n) for n in (EX, OPEN, FACE, EYES, POSE, CARD)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        if t >= CARD:
            def back(dr):
                kayalar(dr, since(CARD), 12, 9, 3.0)
            out.append(kart([("SERIOUS", 118), ("MODE", 118)], since(CARD), RED, back=back))
            continue
        if t >= POSE:                                          # ---- alttan: pelerin yukari savrulur, taslar kalkar
            a = since(POSE)
            u = smooth(0, 44, a)
            dr = Draw(Cam((0, 0)))
            kayalar(dr, a, 9, 3, 4.0, .8, 60)
            r = random.Random(12)
            for q in range(30):                                # yukari akan basinc darbeleri
                x, off, sp, L = r.uniform(0, W), r.uniform(0, H + 300), r.uniform(20, 46), r.uniform(80, 260)
                y = H + 60 - (off + sp * a) % (H + 360)
                dr.needle((x, y), (x + (x - W / 2) * .05, y - L), r.uniform(3, 11), ((0x2A, 0x06, 0x08), GLOVE, (0x5E, 0x0A, 0x10))[q % 3], 6, 1, .4)
            d2 = Draw(Cam((KX, -112 - 8 * u, 0), 1.62 + .16 * u, 80 - 8 * u, -17, 330, -3 + 3 * u))
            d2.hero(K.pose(t, 1), C.at(t), 4.5)
            dr.items += d2.items
            d3 = Draw(Cam((0, 0)))
            kayalar(d3, a, 5, 31, 7.0, 1.7, 250)
            dr.items += d3.items
            out.append(make(dr.items, RED))
            continue
        if t >= EYES:                                          # ---- bakis degisir
            a = since(EYES)
            dr = Draw(Cam((0, 0)))
            serious(dr, smooth(0, 38, a), .75 * smooth(16, 24, a))
            if a < 3:
                dr.rays((W / 2, H / 2), 260 + 90 * a, 900, 40, OUT, a, 34)
            bars(dr, 1)
            out.append(make(dr.items))
            continue
        if t >= FACE:                                          # ---- bos yuz: once posete, sonra karsiya
            a = since(FACE)
            dr = Draw(Cam((0, 0)))
            u = smooth(11, 15, a)
            face(dr, (W / 2, H / 2 + 6), 1.0, (-9 + 9 * u, 15 - 15 * u))
            out.append(make(dr.items))
            continue
        x = since(EX)
        cam = Cam((40, -138), 1.22)
        if 0 <= x < 3:
            def draw(dr):
                dr.foe(V.pose(EX))
                dr.hero(K.pose(EX), C.at(EX))
            out.append(impact(cam, x, (KX + 30, -120, 0), draw, 3, 130))
            continue
        RK, RV = K.pose(t), V.pose(t)
        q = shake(x - 3, 22, 16)
        late = t >= OPEN
        dr = Draw(Cam((40, -138), 1.22, kick=q) if not late else Cam((KX + 40, -124), 1.75))
        city(dr)
        yer(dr)
        if not late:
            dr.foe(RV)
        dr.hero(RK, C.at(t))
        h = RK["hr"]
        if t < EX:
            bag(dr, (h[0], h[1] + 3))
        elif t >= EX + 1:
            artik(dr, h, x)
        if t < EX:
            g = smooth(6, THROW - 4, t)
            p = (VX - 6, -262 - 40 * g)
            if t > THROW - 1:
                u = (t - THROW + 1) / (EX - THROW + 1)
                p = (p[0] + (KX + 34 - p[0]) * u, p[1] + (-128 - p[1]) * u ** 1.4)
                for m in range(4):
                    dr.seg((p[0] + 26 + 30 * m, p[1] - 14 * m, 0), (p[0] + 60 + 40 * m, p[1] - 26 - 16 * m, 0), 26 - 6 * m, (PUR, DK, PUR2, PUR)[m], wb=2, parts=4)
            if g > .05:
                top(dr, p, 16 + 96 * g, i)
            if 4 < t < THROW:                                  # ellere akan enerji
                r = random.Random(4)
                for q_ in range(12):
                    an, off = r.uniform(0, math.tau), r.random()
                    e = 1 - (off + t * .07) % 1
                    R_ = 60 + 150 * e
                    P = dr.cam.scr((p[0] + R_ * math.cos(an), p[1] + R_ * math.sin(an), 0))
                    Q = dr.cam.scr((p[0] + (R_ + 30) * math.cos(an), p[1] + (R_ + 30) * math.sin(an), 0))
                    dr.needle(P, Q, 5, (PUR, DK)[q_ % 2], 5, 1)
        elif t < OPEN + 14:                                    # patlama dumani: once mor-siyah, sonra gri dagilir
            a = x - 3
            for q_, (dx, dy, s, d0, col) in enumerate(((0, -40, 150, 0, DK), (-70, -20, 120, 0, PUR), (70, -30, 130, 0, DK), (10, -110, 130, 1, PUR2), (-40, -90, 120, 2, DK),
                                                       (50, -100, 110, 2, PUR), (0, -20, 150, 4, (0x55, 0x4C, 0x5C)), (-30, -70, 140, 6, (0x7C, 0x76, 0x82)), (40, -60, 140, 8, (0xA4, 0xA0, 0xA8)), (0, -30, 130, 11, (0xC8, 0xC6, 0xCC)))):
                puff(dr, (KX + 20 + dx, dy), a - d0, s, 40 + q_, 6, 0, col, 17 + q_)
            if a < 5:
                for q_ in range(10):
                    an = -math.pi * q_ / 9
                    c = dr.cam.scr((KX + 20, -60, 0))
                    dr.needle((c[0] + (90 + 70 * a) * math.cos(an), c[1] + (90 + 70 * a) * math.sin(an)), (c[0] + (240 + 90 * a) * math.cos(an), c[1] + (240 + 90 * a) * math.sin(an)), 22 - 4 * a, (OUT, PUR)[q_ % 2], 7, 1, .3)
        out.append(make(dr.items))
    return out
