"""KJ rework 11: UNLIMITED FLEX WORKS – golgede kalan yuz, kirmizi gozler, X isigi, "BECAUSE WITH THIS... IT'S OVER!";
kanat gibi alevler arasinda siluet; pembe sis icinde kosu; beyaz parlama; yildizli uzayda kosu; dev yumruk hazirligi
(beyaz halka, kirmizi iz, turkuaz simsek); ilk yumruk gercekligi catlatir, ikincisi parcalar; isim karti; KJ donup yurur gider.
Sira kullanicinin tarifinden; bacak cekimi, X, mor zemin, uzay fotografi ve turkuaz catlak eski dosyasindan."""
import math
import random

from kj_motor import *  # noqa: F401,F403
from kj_awaken import bars, wave
from kj_bomb import chunk
from kj_dropkick import runner
from kj_ruin import run, zap

LEGS, FACE, XF, OVER = 18, 44, 92, 101
WING, MIST, STAR, SPACE = 122, 154, 180, 187
PREP = SPACE + 32
SEE = PREP + 44
DASH = SEE + 11
P1 = DASH + 13
P2 = P1 + 31
CARD = P2 + 48
CALM = CARD + 32
TURN = CALM + 30
WALK = TURN + 10
END = WALK + 74
TURQ, DARK, SOIL = (0x35, 0xF0, 0xE6), (0x1C, 0x04, 0x06), (0x2C, 0x2C, 0x30)
BG_RED, BG_MIST, BG_SPACE = 14, 16, 17                         # hepsi kullanicinin kendi zeminleri
VX = 196
HITP = (72, -150, 0)                                           # ilk yumrugun "gerceklige" carptigi yer


def scene():
    # ---- 1) yumruk bolumu
    K = Fig(KJ_RED, x=-150, h=80, lean=-2, chest=-4, neck=8, rh=(-30, -20, 16), lh=(50, 4, -10), rf=(-192, 0, 10), lf=(-104, 0, -8))
    V = Fig(BLACK, x=VX, h=90, yaw=180, lean=9, chest=8, neck=2, rf=(VX + 26, 0, 0), lf=(VX - 24, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4))
    k, v = K.k, V.k
    K.hold(PREP, *K.ch)
    k(PREP + 9, h=72, lean=-9, chest=-11, neck=14, tw=-34, rh=(-60, 14, 30), lh=(64, 10, -12))
    k(PREP + 14, h=74, lean=-8, chest=-10, tw=-32, rh=(-58, 13, 29))
    k(SEE, h=72, lean=-10, chest=-12, tw=-36, rh=(-62, 15, 30))
    k(P1 - 5, x=-154, h=71, lean=-11, chest=-13, neck=15, tw=-38, rh=(-63, 16, 30), lh=(64, 10, -12))
    K.hold(P1 - 6, "lf", "rf")
    K.step("lf", P1 - 5, P1 - 1, 6, lift=9)
    k(P1 - 1, rf=(-124, -8, 0))
    k(P1, x=-40, h=80, lean=24, chest=12, neck=-20, tw=32, lh=(-24, -40, -14), rf=(-97, 0, 0))
    k(P1, "hit", rh=(78, 6, 0))
    K.touch(P1, P1 + 17, "rh", lambda t: HITP, 3)
    k(P1 + 3, x=-38, h=79, lean=26, chest=13, neck=-21)
    k(P1 + 17, x=-38, h=79, lean=26, chest=13, neck=-21, tw=32, lh=(-26, -38, -14), rh=(77, 6, 0))
    # ikinci yumruk: sol; kisa ve sert gerilme
    k(P2 - 6, x=-40, h=74, lean=6, chest=-2, neck=-2, tw=-34, lh=(-60, 4, -26), rh=(56, -6, 8))
    k(P2 - 4, x=-40, h=73, lean=5, chest=-3, neck=-1, tw=-36, lh=(-62, 6, -28))
    K.hold(P2 - 5, "rf", "lf")
    K.step("rf", P2 - 4, P2 - 1, 46, lift=9)
    K.step("lf", P2 - 3, P2, 132, lift=6)
    k(P2, x=86, h=80, lean=27, chest=13, neck=-22, tw=30, rh=(-24, -38, 14))
    k(P2, "hit", lh=(77, 6, 0))
    K.touch(P2, P2 + .8, "lh", lambda t: add(V.pose(t)["chest"], (-9, 6, 0)), 1.6)
    k(P2 + 4, x=92, h=79, lean=29, chest=14, neck=-23, lh=(77, 2, 0))
    k(P2 + 5, rf=(46, 0, 0))
    k(CARD, x=92, h=79, lean=28, chest=14, neck=-23, tw=30, lh=(77, 1, 0), rh=(-22, -40, 14))
    # ---- sonrasi: kol iner, dogrulur, doner ve yurur gider
    k(CALM + 8, x=92, h=79, lean=28, chest=14, neck=-23, tw=30, lh=(77, 1, 0), rh=(-22, -40, 14))
    K.hold(CALM + 12, "rf", "lf")
    K.step("rf", CALM + 13, CALM + 20, 78, lift=5)
    k(CALM + 23, x=102, h=97, lean=3, chest=7, neck=2, tw=0, lh=(3, -73, 0), rh=(10, -70, 0))
    k(TURN, x=102, h=97, neck=8, yaw=0, z=0, lean=3, chest=7)
    K.hold(TURN - 2, "rf", "lf")
    K.step("lf", TURN, TURN + 5, 98, lift=5, z=10)
    K.step("rf", TURN + 4, TURN + 9, 108, lift=5)
    k(TURN + 9, yaw=180, x=100)
    K.step("lf", TURN + 5, WALK - .5, 78, lift=5)
    n, d, st = 8, 66, 9
    foot = {"rf": 108, "lf": 78}
    for q in range(n):
        a = WALK + q * st
        ft = "rf" if q % 2 == 0 else "lf"
        foot[ft] = 100 - d * (q + 1) - 24
        K.hold(a, "rf", "lf")
        K.step(ft, a, a + st - .5, foot[ft], lift=8)
        s = 1 if q % 2 == 0 else -1
        k(a + st * .5, h=97)
        k(a + st, x=100 - d * (q + 1), h=93, rh=(4 - 15 * s, -71, 0), lh=(4 + 15 * s, -71, 0))
    # ---- rakip
    V.hold(SEE - 1, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    v(SEE + 8, h=84, lean=-2, chest=0, neck=-6, rh=(38, 18, 8), lh=(42, 6, -8))
    v(P1, h=84, lean=-1, chest=2, neck=-6)
    v(P1 + 5, x=VX + 6, h=78, lean=4, chest=12, neck=10, rh=(30, 34, 6), lh=(34, 26, -6))
    V.hold(P2 - 1, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    v(P2, air=0, ra=(20, -80, 0), la=(36, -70, 0))
    v(P2 + .5, air=1)
    v(P2 + 2, x=VX + 40, h=88, lean=26, chest=20, neck=18, rh=(66, -4, 0), lh=(64, -18, 0), ra=(48, -72, 0), la=(58, -58, 0))
    v(P2 + 9, "l", x=VX + 1300, h=130, pitch=-20)
    # ---- 2) giris
    A = Fig(KJ_RED, x=-150, h=97, lean=3, chest=8, neck=14, rh=(10, -70, 0))
    B = Fig(BLACK, x=VX, h=88, yaw=180, lean=13, chest=12, neck=4, rf=(VX + 26, 0, 0), lf=(VX - 24, 0, 0), rh=(28, -16, 4), lh=(38, -10, -4))
    A.hold(LEGS - 2, "x", "h", "rf", "lf")
    x = -150
    for q in range(3):
        a = LEGS + 1 + 9 * q
        ft = "rf" if q % 2 == 0 else "lf"
        A.hold(a, "rf", "lf")
        A.step(ft, a, a + 8.5, x + 60 * (q + 1) + 22, lift=9)
        A.k(a + 4.5, h=97)
        A.k(a + 9, x=x + 60 * (q + 1), h=93)
    return K, V, A, B


# ---------------------------------------------------------------- yuz ve X
def face(dr, a, push, talk):
    """Golgede yuz: yalniz sol kenarda ince kirmizi isik ve kisik, parlayan gozler."""
    z = 1 + .16 * push
    c = (W / 2, H / 2 - 34 * (1 - push))
    dr.flat((c[0] - 5, c[1] - 2), (c[0] - 4.9, c[1] - 2), 398 * z, (0x7A, 0x10, 0x14))
    dr.flat((c[0] + 4, c[1] + 2), (c[0] + 4.1, c[1] + 2), 396 * z, (0x12, 0x04, 0x06))
    g = smooth(4, 14, a)
    for s in (-1, 1):
        x, y = c[0] + s * 74 * z, c[1] + 6
        for w, L, col in ((34, 118, (0x6A, 0x06, 0x0A)), (21, 100, (0xFF, 0x1E, 0x1E)), (8, 72, (0xFF, 0xC4, 0xBC))):
            if g > 0:
                dr.needle((x - L / 2 * z, y - 5 * s), (x + L / 2 * z, y + 5 * s), w * z * g * (.55 + .45 * push), col, 12, 1, .5)
        dr.needle((x - 70 * z, y - 15 * z - 9 * s), (x + 70 * z, y - 15 * z + 9 * s), 14 * z, (0x02, 0, 0), 9, 2, .5)      # agir ust kapak


def x_flash(dr, a):
    """Iki capraz isik: 3 karede acilir, inceler. Kollari esit degil."""
    if not 0 <= a < 9:
        return
    k = (.55, 1, .9, .7, .52, .38, .26, .16, .08)[int(a)]
    c = (W / 2, H / 2)
    for (dx, dy, l0, l1) in ((1, .74, 560, 470), (-1, .80, 500, 610)):
        n = math.hypot(dx, dy)
        dx_, dy_ = dx / n, dy / n
        e = min(1, .4 + a * .35)
        P, Q = (c[0] - dx_ * l0 * e, c[1] - dy_ * l0 * e), (c[0] + dx_ * l1 * e, c[1] + dy_ * l1 * e)
        for w, col in ((74, (0xA0, 0x08, 0x10)), (44, (0xFF, 0x22, 0x22)), (15, WHITE)):
            dr.needle(P, Q, w * k, col, 16, 1, .5)


# ---------------------------------------------------------------- kanat
def wings(dr, R, f, u):
    """Sirttan iki yana acilan alev tuyleri (kamera karsidan; ekranda saga = +z)."""
    f2 = f // 2
    for layer, (col, kL, kw) in enumerate((((0x7E, 0x0C, 0x12), 1.12, 1.25), (KJ_RED, 1.0, 1.0), ((0xFF, 0x5A, 0x48), .62, .5))):
        for s in (-1, 1):
            for q in range(8):
                th = math.radians(84 - 118 * (q / 7) * u - 6 * layer)
                r = random.Random(q * 7 + layer)
                L = kL * (330 - 26 * abs(q - 2.2) ** 1.25) * (.35 + .65 * u) * r.uniform(.9, 1.1)
                w = kw * (44 - 2.6 * q) * (.5 + .5 * u)
                p0 = add(R["chest"], (-22, 16 + 5 * q, s * (10 + 2 * q)))
                P = []
                for j in range(8):
                    e = j / 7
                    bend = -.62 * e * e                        # uclar asagi kivrilir
                    wob = 11 * e * e * math.sin(f2 * .9 + q * 1.7 + 2 * layer + s)
                    P.append(add(p0, (0, -math.sin(th + bend) * L * e + wob, s * math.cos(th + bend) * L * e)))
                k = dr.cam.f / dr.cam.view(p0)[2]
                Q = [dr.cam.scr(p) for p in P]                 # dogrudan ekranda: cizgi sayisi az kalsin
                for j in range(14):
                    a, b = Q[j // 2], Q[j // 2 + 1]
                    h = (j % 2) / 2
                    m = lambda e: (a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e)
                    dr.flat(m(h), m(h + .5), max(1.0, k * w * math.sin(math.pi * min(1, .22 + .78 * (j + .5) / 14)) ** .8), col)


# ---------------------------------------------------------------- akan zemin parcalari
def stream(dr, f, n, seed, cols, wr, Lr, y0, y1, speed, fat=.4):
    """Surekli sola akan darbeler: her biri kendi hiziyla kayar, kadrajdan cikinca bastan girer."""
    r = random.Random(seed)
    for q in range(n):
        L, y, w, v = r.uniform(*Lr), r.uniform(y0, y1), r.uniform(*wr), speed * r.uniform(.75, 1.25)
        span = W + 2 * L
        x = W + L - (r.uniform(0, span) + v * f) % span
        dr.needle((x - L / 2, y), (x + L / 2, y + r.uniform(-6, 6)), w, cols[q % len(cols)], 8, 1, fat)


def side_run(K, f):
    return K.pose(2 + f, .03), K.v("x", 2 + f)


def trail(dr, R, f, col=KJ_RED):
    for lb, w in (("hr", 28), ("head", 32), ("chest", 20)):
        p = dr.cam.scr(R[lb])
        for m in range(3):
            y = p[1] + (m - 1) * w * .7
            dr.needle((p[0] - 440 - 70 * m, y + 7 * math.sin(f * .9 + m)), (p[0] + 4, y), w * (.95, .6, .4)[m], col, 8, 1, .85)


# ---------------------------------------------------------------- catlayan gerceklik
def web(seed=5, n=15, rings=(26, 74, 150, 262, 420, 640, 980)):
    r = random.Random(seed)
    A = [math.tau * (i + r.uniform(-.44, .44)) / n for i in range(n)]
    return [[(d * r.uniform(.84, 1.16) * math.cos(a + (b := r.uniform(-.13, .13))), d * r.uniform(.84, 1.16) * math.sin(a + b)) for d in rings] for a in A]


WEB = web()
REACH = [9, 4, 9, 5, 3, 9, 6, 4, 9, 3, 9, 5, 4, 9, 6]               # isinlar farkli yerde biter: ag degil kirik
FALL_ = [(2, 0), (9, 1), (5, 1), (12, 0), (0, 2), (7, 2), (13, 2), (3, 2)]   # sirayla dokulen gozler


def glass(dr, c, u, col=TURQ, core=WHITE, k=1.0):
    """Cam catlagi: isinlar u ile disa kosar, aralarini kisa kenarlar baglar."""
    m = len(WEB[0])
    lim = u * m
    for w0, cc in ((11, col), (4, core)):
        for i, ray in enumerate(WEB):
            q = (0.0, 0.0)
            for j, p in enumerate(ray):
                if j >= min(lim, REACH[i]):
                    break
                e = min(1, lim - j)
                b = (q[0] + (p[0] - q[0]) * e, q[1] + (p[1] - q[1]) * e)
                dr.flat((c[0] + q[0], c[1] + q[1]), (c[0] + b[0], c[1] + b[1]), max(1.2, k * w0 * (1 - j / (m + .6)) ** 1.2), cc)
                if e >= 1 and (i * 7 + j * 3) % 5 < 2 and j < min(REACH[i], REACH[(i + 1) % len(WEB)]):
                    o = WEB[(i + 1) % len(WEB)][j]
                    dr.flat((c[0] + p[0], c[1] + p[1]), (c[0] + o[0], c[1] + o[1]), max(1.2, k * w0 * .6 * (1 - j / (m + 2))), cc)
                q = p


def shards(dr, c, a):
    """Kirilan uzay parcalari: her goz ayri ucar, doner, duser."""
    pal = ((0x2B, 0x12, 0x40), (0x47, 0x1E, 0x5E), (0x18, 0x0C, 0x2C), (0x6A, 0x2C, 0x74), (0x1E, 0x24, 0x4A))
    for i in range(len(WEB)):
        for j in range(1, len(WEB[0]) - 1):
            A, B = WEB[i], WEB[(i + 1) % len(WEB)]
            P = [A[j], B[j], B[j + 1], A[j + 1]]
            m = (sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4)
            r = random.Random(i * 31 + j)
            d = math.hypot(*m)
            v = r.uniform(16, 44)
            x = c[0] + m[0] + (m[0] / d * v + 13) * a
            y = c[1] + m[1] + m[1] / d * v * .8 * a + .55 * a * a
            z = max(0, 1 - a / r.uniform(17, 30))
            if z <= .06 or not (-160 < x < W + 160 and -160 < y < H + 160):
                continue
            z *= .86
            t, sq = r.uniform(-.13, .13) * a, math.cos(r.uniform(.05, .2) * a)
            Q = []
            for p in P:
                px, py = (p[0] - m[0]) * z * sq, (p[1] - m[1]) * z
                Q.append((x + px * math.cos(t) - py * math.sin(t), y + px * math.sin(t) + py * math.cos(t)))
            fill(dr, Q, pal[(i * 3 + j) % 5])
            dr.flat(Q[0], Q[1], 3, TURQ)
            dr.flat(Q[1], Q[2], 2, WHITE)


def fill(dr, P, col, step=9):
    y0, y1 = min(p[1] for p in P), max(p[1] for p in P)
    n = max(1, min(16, int((y1 - y0) / step)))
    h = (y1 - y0) / n
    for q in range(n):
        y = y0 + h * (q + .5)
        X = [A[0] + (B[0] - A[0]) * (y - A[1]) / (B[1] - A[1]) for A, B in zip(P, P[1:] + P[:1]) if (A[1] - y) * (B[1] - y) < 0]
        if len(X) >= 2 and max(X) - min(X) > 2:
            w = min(h + 1.5, max(X) - min(X))
            dr.flat((min(X) + w / 2, y), (max(X) - w / 2, y), w, col)


# ---------------------------------------------------------------- yarilan yer
def trench(x, front):
    if x < 168 or x > front + 60:
        return 0.0
    if x > front:                                              # onunde kabaran toprak
        return -46 * math.sin(math.pi * (x - front) / 60)
    return 84 * min(1, (x - 168) / 90) ** .7 * (1 + .12 * math.sin(x * .031) + .07 * math.sin(x * .11))


def land(dr, front):
    r = random.Random(4)
    dr.seg((-900, 8.5, 0), (168, 8.5, 0), 3.4, (0xB4, 0xB4, 0xB8))
    X = [168 + 24 * q for q in range(50)]
    P = [(x, trench(x, front) + 8.5 + (r.uniform(-6, 6) if trench(x, front) else 0 * r.random()), 0) for x in X]
    for a, b in zip(P, P[1:]):
        fl = trench(a[0], front) == 0 and trench(b[0], front) == 0
        dr.seg(a, b, 3.4 if fl else 8, (0xB4, 0xB4, 0xB8) if fl else SOIL)
    for q in range(30):
        x = 190 + 36 * q + r.uniform(-9, 9)
        an, L, y = math.radians(90 - r.uniform(-28, 52)), r.uniform(26, 96), 0
        if x < front:
            p = (x, trench(x, front) + 12)
            for m in range(2):
                an += r.uniform(-.4, .4)
                e = (p[0] + L / 2 * math.cos(an), p[1] + L / 2 * math.sin(an))
                dr.seg((*p, 0), (*e, 0), 7 * (1 - m / 2), SOIL, wb=7 * (1 - (m + 1) / 2) + 1, parts=2)
                p = e


def rocks():
    r, out = random.Random(15), []
    for i in range(30):
        x = 215 + 27 * i + r.uniform(-14, 14)
        big = i % 3 == 0
        L = r.uniform(76, 136) if big else r.uniform(28, 62)
        out.append((x, (x - 190) / 62, r.uniform(8, 42), r.uniform(190, 420) if big else r.uniform(260, 640), r.uniform(38, 54), L, L * r.uniform(.5, .7), r.uniform(-1, 1), r.uniform(-.05, .05), i))
    return out


ROCKS = rocks()


def draw_rocks(dr, a, front):
    for x0, t0, dx, up, T, L, w, d0, dw, i in ROCKS:
        e = a - t0
        if e < 0:
            continue
        u = min(1, e / T)
        x = x0 + dx * u * 2.4
        y = -up * (1 - abs(1 - 2 * u) ** 2.3) + (trench(x, front) - w * .28) * u + trench(x0, front) * (1 - u)
        chunk(dr, x, y, L, w, d0 + dw * min(e, T), i)


def frames():
    K, V, A, B = scene()
    RN = runner()
    RM = Fig(KJ_RED, x=0, h=84)                                # siste: kollari sallanan duz kosu
    run(RM, 0, 40, 0, 560, 1, 5, None, (22, 10, -18))
    F = Fig(KJ_RED, x=0, h=96, lean=0, chest=2, neck=8, rh=(6, -66, 30), lh=(6, -66, -30), rf=(-6, 0, -12), lf=(6, 0, 14))
    tl = Timeline(END)
    tl.stop(P1, 5)
    tl.stop(P2, 7)
    T = tl.build()
    I = {e: tl.idx(e) for e in (LEGS, FACE, XF, OVER, WING, MIST, STAR, SPACE, PREP, SEE, DASH, P1, P2, CARD, CALM)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        b1, b2 = since(P1), since(P2)
        if t < LEGS:                                           # ---- karsi karsiya
            dr = Draw(Cam((22, -128), 1.06))
            ground(dr)
            dr.fig(B.pose(t), BLACK)
            dr.fig(A.pose(t), KJ_RED)
            out.append(make(dr.items))
            continue
        if t < FACE:                                           # ---- alcaktan bacaklar: agir adimlar
            x = A.v("x", t)
            dr = Draw(Cam((x + 22, -44, 0), 2.8, 38, -7, 420, -2))
            dr.fig(A.pose(t, 1), KJ_RED, 2.0)
            for q in range(3):
                e = t - (LEGS + 9.5 + 9 * q)
                if 0 <= e < 5:
                    p = A.vec("rf" if q % 2 == 0 else "lf", t)
                    for s in (-1, 1):
                        dr.scuff(p[0] + 6 * s, i // 2, 5 - int(e), s, z=-6 if q % 2 == 0 else 6, size=.8)
            out.append(make(dr.items))
            continue
        if t < WING:                                           # ---- golgede yuz, X, soz
            a = since(FACE)
            push = .45 * smooth(0, XF - FACE, a) + (.55 if t >= OVER else 0)
            dr = Draw(Cam((0, 0)))
            face(dr, a, push, t)
            x_flash(dr, since(XF))
            if a >= 16 and t < XF:
                s = "BECAUSE WITH THIS..."
                text(dr, s, W / 2 - text_w(s, 28) / 2, 424, 28, KJ_RED, w=6.6, reveal=min(1, (a - 15) / 18))
            if t >= OVER:
                s, z = "IT'S OVER!", 1 + .35 * (1 - min(1, since(OVER) / 3)) ** 2
                size = 82 * z
                text(dr, s, W / 2 - text_w(s, size) / 2 + 8, 372 - size / 2 + 34, size, KJ_RED, w=size * .19, shadow=((5, 5), (0x4A, 0x06, 0x0A)))
            out.append(make(dr.items, BG_BLACK))
            continue
        if t < MIST:                                           # ---- alev kanatlar arasinda siluet
            a = since(WING)
            e = min(1.0, a / 9)
            u = 1 + 2.3 * (e - 1) ** 3 + 1.3 * (e - 1) ** 2
            R = F.pose(0, 1)
            dr = Draw(Cam((0, -138 + 5 * smooth(0, 32, a), 0), 1.12 + .1 * smooth(0, 32, a), 90, -6, 640))
            stream_up(dr, a)
            wings(dr, R, a, max(0, u))
            dr.rimcol = (0xFF, 0x4A, 0x3C)
            dr.fig(R, BLACK, 3.0)
            p, k = dr.cam.scr(R["head"]), dr.cam.f / 640
            for s in (-1, 1):
                dr.needle((p[0] + s * 8.5 * k - 7 * k, p[1] + 1), (p[0] + s * 8.5 * k + 7 * k, p[1] + 1), 5.5 * k, (0xFF, 0x3A, 0x30), 5, 1)
            out.append(make(dr.items, BG_RED))
            continue
        if t < SPACE:                                          # ---- pembe siste kosu, beyaz parlama
            f = since(MIST)
            R = RM.pose(2 + f, .03)
            x = RM.v("x", 2 + f)
            dr = Draw(Cam((x + 6, -112), 1.36))
            stream(dr, f, 15, 3, ((0x6E, 0x1A, 0x6E), (0x9A, 0x26, 0x86), (0xC8, 0x3E, 0xA0)), (26, 84), (340, 760), 60, H, 26)
            stream(dr, f, 9, 8, ((0xFF, 0x9A, 0xD2), (0xE8, 0x5A, 0xB4)), (5, 16), (200, 480), 30, H, 44)
            trail(dr, R, f)
            dr.fig(R, KJ_RED, 3.0)
            stream(dr, f, 7, 12, ((0xE8, 0x5A, 0xB4), (0xC8, 0x3E, 0xA0), (0xFF, 0x9A, 0xD2)), (24, 60), (380, 700), 372, H + 20, 60)
            if t >= STAR:                                      # parlama: esit olmayan kollar, 4 karede kadraji yutar
                a = since(STAR)
                c = dr.cam.scr(R["hr"])
                r = random.Random(6)
                S_ = (110, 330, 760, 1500, 2400, 2400, 2400)[a]
                for q in range(11):
                    an = math.tau * (q + r.uniform(-.3, .3)) / 11
                    L = S_ * r.uniform(.45, 1.25)
                    dr.needle((c[0] - L * .2 * math.cos(an), c[1] - L * .2 * math.sin(an)), (c[0] + L * math.cos(an), c[1] + L * math.sin(an)), S_ * r.uniform(.12, .24), WHITE, 18, 1, .25)
                if a >= 3:
                    dr.flat((-40, H / 2), (W + 40, H / 2), 700, WHITE)
            out.append(make(dr.items, BG_MIST))
            continue
        if t < PREP:                                           # ---- yildizlar arasinda kosu
            f = since(SPACE)
            if f < 16:
                R = RN.pose(2 + f, .03)
                dr = Draw(Cam((RN.v("x", 2 + f) + 20, -108), 1.4))
                stream(dr, f, 16, 21, (WHITE, TURQ, (0xFF, 0x9A, 0xD2)), (2, 7), (220, 620), 0, H, 74, .65)
                trail(dr, R, f)
                dr.fig(R, KJ_RED, 3.0)
            else:
                g = f - 16
                R = RN.pose(2 + g, 1)
                dr = Draw(Cam((RN.v("x", 2 + g) + 22, -100, 0), 1.55 + .03 * g, 60, -12, 300, 7))
                c = (W / 2 - 6, H / 2)
                dr.rays(c, 280, 800, 26, WHITE, f, 9)
                dr.rays(c, 330, 800, 12, TURQ, f + 60, 10)
                dr.fig(R, KJ_RED, 3.0)
            if f < 3:                                          # beyazdan acilis
                dr.rays((W / 2, H / 2), 60 + 150 * f, 900, 40, WHITE, 3, 120 - 34 * f)
            out.append(make(dr.items, BG_SPACE))
            continue
        if t < SEE:                                            # ---- dev yumruk hazirligi
            a = since(PREP)
            R = K.pose(t, 1)
            dr = Draw(Cam((-168 + 6 * smooth(8, 44, a), -122, 0), 1.42 + .2 * smooth(8, 44, a), -34, 7, 420, -3))
            p = R["hr"]
            for m, d in enumerate((0, 3)):                     # yere basinca yayilan beyaz halka
                e = a - 6 - d
                if 0 <= e < 15:
                    for q in (0, 1):
                        dr.ring((-150, -4, 0), 50 + 620 * (1 - math.exp(-e / 5)), (38, 16)[m] * math.exp(-e / 6), WHITE, (1, 0, 0), (0, 0, 1), n=34, seed=m)
                        break
            g = smooth(9, 26, a)
            f2 = a // 2
            for m in range(4):                                 # yumrugun cevresinde donen kirmizi iz
                if g > .1:
                    a0 = f2 * 1.1 + m * 1.9
                    c = add(p, (-16 * m + 10, 0, 0))
                    dr.ring(c, (24 + 13 * m) * (.6 + .4 * g), (15 - 2 * m) * g, KJ_RED if m % 2 == 0 else (0xFF, 0x5A, 0x48), (.35, 1, 0), (0, 0, 1), a0, a0 + 3.6, n=15, seed=m)
            dr.fig(R, KJ_RED, 3.0)
            r = random.Random(f2 + 7)
            for m in range(int(2 + 9 * g)):                    # turkuaz simsek: iki karede bir yeni kol
                if a > 8:
                    an = r.uniform(.55 * math.pi, 1.72 * math.pi)       # basin oldugu yana gitmesin
                    q = add(p, (12 * math.cos(an), 12 * math.sin(an), r.uniform(-12, 12)))
                    L = r.uniform(50, 150) * (.5 + .5 * g)
                    st = r.getstate()
                    zap(dr, q, an, L, 8, TURQ, r)
                    r.setstate(st)
                    zap(dr, q, an, L, 3, WHITE, r)
            out.append(make(dr.items, BG_SPACE))
            continue
        if t < DASH:                                           # ---- rakip gorur
            a = since(SEE)
            R = V.pose(t, 1)
            dr = Draw(Cam((VX - 14, -142, 0), 1.75, -52, 4, 420, 4))
            r = random.Random(a // 2)
            for m in range(5):
                y = r.uniform(30, H - 30)
                q = (r.uniform(-20, 60), y)
                for s in range(5):
                    e = (q[0] + r.uniform(30, 70), q[1] + r.uniform(-34, 34))
                    dr.flat(q, e, 7 - s, TURQ)
                    dr.flat(q, e, 2.5, WHITE)
                    q = e
            dr.fig(R, BLACK, 3.0)
            out.append(make(dr.items, BG_SPACE))
            continue
        base = Cam((40, -142), 1.18)
        if t < P2 or b2 < 7:                                   # ---- iki yumruk
            q = shake(b1 - 4, 17, 14)
            cam = Cam((40, -142), 1.18, kick=q)
            RK, RV = K.pose(t), V.pose(t)
            c = base.scr(HITP)
            if b1 in (1, 2, 3) or 1 <= b2 <= 6:
                n = b2 if b2 >= 1 else b1
                ink, inv = ((WHITE, BLACK), (BLACK, WHITE), (WHITE, BLACK), (BLACK, WHITE), (WHITE, BLACK), (WHITE, BLACK))[n - 1]
                dr = Draw(base, (ink, inv))
                if b2 < 1:                                     # ilk: ekran catlar
                    glass(dr, c, (.35, .6, .8)[n - 1], ink, ink, 1.5)
                    if n == 1:
                        dr.rays(c, 150, 760, 30, ink, 2, 10)
                else:
                    p = base.scr(RK["hl"])
                    if n in (1, 3):
                        dr.rays(p, 80, 900, 58, ink, n, 24)
                    elif n == 2:
                        glass(dr, c, 1, ink, ink, 2.4)
                    else:
                        for m in range(19):                    # saga bosalan ekran
                            y = (m - 9) * 24
                            dr.needle((p[0] - 150 + 11 * abs(m - 9), p[1] + y * .4), (W + 320, p[1] + y * 1.9), (36, 10, 22, 7)[(m + n) % 4], ink, 12, 1, .5)
                        for m in range(3):
                            dr.ring(add(RK["hl"], (30 + 60 * m, 0, 0)), 100 + 62 * m + 26 * (n - 4), 24 - 5 * m, ink, (.25, 0, 0), (0, 1, 0), seed=m)
                dr.fig(RV, BLACK)
                dr.fig(RK, KJ_RED)
                out.append(make(dr.items, BG_BLACK if inv == BLACK else BG_WHITE))
                continue
            dr = Draw(cam)
            if t < P1:
                f = since(DASH)
                r = random.Random(f // 2)
                for m in range(8):
                    zap(dr, RK["hr"], r.uniform(0, math.tau), r.uniform(40, 120), 6, (TURQ, WHITE)[m % 2], r)
                if t > P1 - 5:
                    dr.tail([K.pose(t - q)["hr"] for q in (3.5, 2.6, 1.8, .9)] + [RK["hr"]], 34, KJ_RED, 4)
            if b1 >= 4:                                        # catlak figurlerin ARKASINDA; iki hamlede daha buyur, gozler dokulur
                c1 = cam.scr(HITP)
                n = 0 if b1 < 9 else 3 if b1 < 17 else 5 if b1 < 25 else 8
                for q, j in FALL_[:n]:
                    A_, B_ = WEB[q], WEB[(q + 1) % len(WEB)]
                    fill(dr, [(c1[0] + p[0], c1[1] + p[1]) for p in (A_[j], B_[j], B_[j + 1], A_[j + 1])], WHITE, 8)
                glass(dr, c1, .5 if b1 < 9 else .66 if b1 < 17 else .84 if b1 < 25 else 1, k=1 + .3 * smooth(P2 - 6, P2 - 1, t))
            dr.fig(RV, BLACK, 3.0)
            dr.fig(RK, KJ_RED, 3.0)
            if b1 >= 4:
                if b1 < 14:
                    r = random.Random(i // 2)
                    for m in range(7):
                        an = r.uniform(0, math.tau)
                        zap(dr, add(HITP, (30 * math.cos(an), 30 * math.sin(an), 0)), an, r.uniform(60, 160), 7, (TURQ, WHITE)[m % 2], r)
                if t > P2 - 4:
                    dr.tail([K.pose(t - q)["hl"] for q in (3, 2.2, 1.5, .8)] + [RK["hl"]], 34, KJ_RED, 4)
            if b1 == 0:
                dr.burst(HITP, 0, 190, 5, TURQ)
            out.append(make(dr.items, BG_SPACE))
            continue
        if CARD <= t < CALM:                                   # ---- isim karti
            a = since(CARD)
            z = 1 + .45 * (1 - min(1, a / 3)) ** 2
            dr = Draw(Cam((0, 0)))
            col = WHITE
            for m, (s, y, size) in enumerate((("UNLIMITED", 118, 84), ("FLEX WORKS", 262, 80))):
                sz = size * z
                x = W / 2 - text_w(s, sz) / 2 + 6
                if m == 0:
                    dr.needle((-60, 236), (W + 60, 216), 40, KJ_RED, 14, 2, .4)
                text(dr, s, x, y - (sz - size) / 2, sz, col, w=sz * .2, shadow=((6, 6), KJ_RED))
            out.append(make(dr.items, BG_SPACE))
            continue
        a = b2 - 7
        q = shake(b2 - 7, 30, 20)
        calm = t >= CALM
        cam = Cam((170, -136), .82) if calm else Cam((330, -226), .62, kick=q)
        front = 190 + 62 * a if not calm else 1500
        RK = K.pose(t)
        dr = Draw(cam)
        if not calm:                                           # sok dalgalari ufka kosar
            for m, (d, w, col, h) in enumerate(((0, 92, KJ_RED, 330), (2, 44, DARK, 290), (3.5, 54, TURQ, 250), (6, 34, KJ_RED, 210), (9, 18, DARK, 180), (12, 22, TURQ, 150))):
                e = a - d
                if 0 <= e < 24:
                    wave(dr, RK["hl"][0] + 30 + 62 * e, -190, h * (.5 + .5 * min(1, e / 5)) + 9 * e, w * math.exp(-e / 13), col, .32, m)
        land(dr, front)
        draw_rocks(dr, a, front)
        if not calm and b2 < 13:
            dr.fig(V.pose(t), BLACK)
        dr.fig(RK, KJ_RED)
        if not calm:
            for m in range(5):
                if a < 16:
                    dr.scuff(60 - 26 * m, i + m, 4, -1, size=2.6 * math.exp(-a / 7))
            shards(dr, cam.scr((150, -190, 0)), a * 1.0)
        out.append(make(dr.items))
    return out


def stream_up(dr, a):
    r = random.Random(14)
    for m in range(26):                                        # kor: yukari akan kisa darbeler
        x, off, sp = r.uniform(0, W), r.random(), r.uniform(.015, .04)
        y = H + 40 - ((a // 2 * 2 * sp + off) % 1) * (H + 120)
        dr.needle((x, y), (x + r.uniform(-8, 8), y - r.uniform(16, 60)), r.uniform(3, 9), (0xE8, 0x4A, 0x42), 5, .8)
