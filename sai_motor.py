"""
Saitama moveset – motor: kj_motor'un iskelet/kamera/efektleri + Saitama'nin cizimi ve pelerin fizigi.

hero(): sari kostum, kirmizi eldiven/bot, ten rengi kel kafa, beyaz pelerin; hepsi ince koyu konturlu.
Cape  : iki zincirli kumas (ic + dis kenar), yercekimi + hava direnci + ruzgar; govdeye ve yere carpar. Sahne icin bir kez hesaplanir.
"""
import math
import random
import struct

from kj_motor import *  # noqa: F401,F403
from kj_motor import Draw as _Draw, add, dot, lerp, norm, smooth, sub

SUIT, GLOVE, SKIN, CLOTH = (0xF6, 0xC3, 0x1C), (0xD6, 0x1E, 0x22), (0xFA, 0xD2, 0xA4), (0xFB, 0xFB, 0xFD)
OUT, FOLD, GREY = (0x20, 0x1A, 0x1C), (0xBC, 0xC2, 0xCE), (0x70, 0x70, 0x74)
FAR = (0xE6, 0xE8, 0xEC)                                       # uzaktaki sehir


# ------------------------------------------------------------------ zeminler
def grad(top, bot, y0=0.0, y1=1.0):
    c = lambda q: bytes((q[2], q[1], q[0], 255))
    return b"\x03" + c(top) + c(bot) + struct.pack("<4f", .5, y0, .5, y1)


BACKS = [(b"\x02" + bytes((0, 0, 0, 255)), "siyah"),
         (grad((0x7F, 0xC4, 0xF2), (0xFF, 0xFF, 0xFF), 0, .95), "gok"),
         (grad((0x10, 0x08, 0x0A), (0x9A, 0x0C, 0x12), .1, 1), "ciddi"),
         (grad((0x0A, 0x0C, 0x20), (0x2E, 0x3E, 0x86), .1, 1), "gece"),
         (grad((0xFF, 0xD9, 0x4A), (0xFF, 0xF6, 0xD8), 0, 1), "sari"),
         (grad((0x3A, 0x12, 0x4A), (0xF0, 0x7A, 0x3C), 0, 1), "aksam")]
W_, K_, SKY, RED, NIGHT, YEL, DUSK = range(7)


def mix(a, b, k):
    return tuple(int(x + (y - x) * k) for x, y in zip(a, b))


# ------------------------------------------------------------------ pelerin
class Cape:
    N, L = 9, 12.5

    def __init__(self, K, end, wind=None, sub_=4, dirt=0.0):
        """wind(t) -> (x, y, z) piksel/kare. end: hikaye zamani."""
        self.K, self.wind = K, wind or (lambda t: (0, 0, 0))
        N, L = self.N, self.L
        self.d = [3 + 2.7 * i for i in range(N)]
        A0, B0, S = self._anchor(0)
        F = K.pose(0)["F"]
        back = tuple(-c for c in F)
        X = [[add(add(p, (0, 1, 0), L * i), back, (2 + (self.d[i] if c else 0))) for i in range(N)] for c, p in enumerate((A0, B0))]
        V = [[(0.0, 0.0, 0.0)] * N for _ in (0, 1)]
        SS = [S] * N
        self.t0, self.S = 0, {}
        h = 1.0 / sub_
        for q in range(-30 * sub_, int(end * sub_) + 1):
            t = max(0.0, q * h)
            self._step(X, V, t, h, q * h)
            S = K.pose(t)["S"]
            SS = [norm(add(tuple(c * (1 - k) for c in SS[i]), S, k)) if abs(dot(SS[i], S)) > .05 or 1 else S for i, k in ((i, max(.05, .5 - .05 * i)) for i in range(N))]
            if q >= 0 and q % 2 == 0:
                self.S[round(q * h * 2)] = (tuple(X[0]), tuple(X[1]), tuple(SS))

    def _anchor(self, t):
        R = self.K.pose(t)
        u = norm(sub(R["head"], R["chest"]))
        F = R["F"]
        f = norm(add(F, u, -dot(F, u)))
        return add(add(R["chest"], u, 9), f, -5), add(add(R["chest"], u, 11), f, -10), R["S"]

    def _step(self, X, V, t, h, tt):
        N, L = self.N, self.L
        R = self.K.pose(t)
        u = norm(sub(R["head"], R["chest"]))
        F = R["F"]
        f = norm(add(F, u, -dot(F, u)))
        P0 = (add(add(R["chest"], u, 9), f, -5), add(add(R["chest"], u, 11), f, -10))
        w = self.wind(t)
        old = [list(X[0]), list(X[1])]
        for c in (0, 1):
            dr = (.12, .17)[c]
            for i in range(1, N):
                rel = sub(w, V[c][i])
                sp = math.sqrt(dot(rel, rel))
                a = add((0, 1.9, 0), rel, dr)
                if sp > 3:                                     # bayrak dalgasi
                    n = (-rel[1] / sp, rel[0] / sp, 0)
                    a = add(a, n, min(5, .16 * sp) * math.sin(1.25 * tt - .85 * i + .5 * c) * i / N)
                X[c][i] = add(add(X[c][i], V[c][i], h), a, h * h)
            X[c][0] = P0[c]
        ax = norm(sub(R["hip"], R["chest"]))
        bk = norm(sub(tuple(c * dot(F, ax) for c in ax), F))
        TL = 64.0
        for _ in range(9):
            for c in (0, 1):
                C = X[c]
                C[0] = P0[c]
                for i in range(1, N):
                    self._link(C, i - 1, C, i, L * (1.06 if c else 1), i > 1)
                for i in range(2, N):                          # kendi ustune katlanmasin
                    e = sub(C[i], C[i - 2])
                    q = math.sqrt(dot(e, e)) or 1e-6
                    if q < 1.45 * L:
                        C[i] = add(C[i], e, (1.45 * L - q) / q * .5)
            for i in range(1, N):
                self._link(X[0], i, X[1], i, self.d[i], True)
            for c in (0, 1):
                for i in range(1, N):
                    p = X[c][i]
                    e = sub(p, R["chest"])
                    s = dot(e, ax)
                    gap = 8 + (4 if c else 0)
                    if -6 < s < TL + 8:
                        q = dot(e, bk)
                        if q < gap and q > -26:
                            p = add(p, bk, gap - q)
                    elif s >= TL + 8 and s < TL + 60:          # bacaklarin arkasi
                        g = sub(p, R["hip"])
                        q = -dot(g, F)
                        m = max(-dot(sub(R[k], R["hip"]), F) for k in ("kr", "kl")) * .6
                        if q < max(2, m) and q > -30 and abs(ax[1]) > .6:
                            p = add(p, F, -(max(2, m) - q) * .6)
                    if p[1] > 1:
                        p = (p[0], 1.0, p[2])
                    X[c][i] = p
        for c in (0, 1):
            for i in range(N):
                v = tuple(q / h for q in sub(X[c][i], old[c][i]))
                sp = math.sqrt(dot(v, v))
                V[c][i] = v if sp < 60 else tuple(q * 60 / sp for q in v)

    @staticmethod
    def _link(A, i, B, j, L, both):
        e = sub(B[j], A[i])
        q = math.sqrt(dot(e, e)) or 1e-6
        k = (q - L) / q
        if both:
            A[i], B[j] = add(A[i], e, .5 * k), add(B[j], e, -.5 * k)
        else:
            B[j] = add(B[j], e, -k)

    def at(self, t):
        q = max(0.0, t * 2)
        a = int(q)
        P = self.S[min(a, max(self.S))]
        Q = self.S.get(a + 1, P)
        k = q - a
        return tuple([lerp(p, r, k) for p, r in zip(x, y)] for x, y in zip(P, Q))


# ------------------------------------------------------------------ cizim
class Draw(_Draw):
    rimcol = OUT

    def cape(self, C, out=3.0, col=CLOTH, fold=FOLD, oc=OUT):
        A, B, S = C
        m, cam = self.mono, self.cam
        if m:
            col, fold, oc, out = m[1], m[0], m[0], max(out, 5)
        a, b = [cam.scr(p) for p in A], [cam.scr(p) for p in B]
        k = cam.f / cam.view(A[3])[2]
        N = len(A)
        ctr, e = [], []
        for i in range(N):
            q = cam.scr(add(A[i], S[i], 13 + 2.6 * i))
            s = (q[0] - a[i][0], q[1] - a[i][1])
            d = ((b[i][0] - a[i][0]) / 2 + .01, (b[i][1] - a[i][1]) / 2)
            ctr.append(((a[i][0] + b[i][0]) / 2, (a[i][1] + b[i][1]) / 2))
            e.append((s, d))
        sg = 1 if sum(s[0] * d[0] + s[1] * d[1] for s, d in e) >= 0 else -1
        E = [(s[0] * sg + d[0], s[1] * sg + d[1]) for s, d in e]
        wd = [2 * math.hypot(*q) for q in E]
        n = max(3, min(8, int(max(wd) / (13 * k)) + 2))
        base = 6.5 * k
        at = lambda i, c: (ctr[i][0] + c * E[i][0], ctr[i][1] + c * E[i][1])
        for rim, cc in ((out, oc), (0, col)):
            for j in range(n):
                c = -1 + 2 * j / (n - 1)
                if rim and 0 < j < n - 1:
                    continue
                for i in range(N - 1):
                    w = max(base, (wd[i] + wd[i + 1]) / 2 / (n - 1) * 1.3)
                    self.flat(at(i, c), at(i + 1, c), w + rim, cc)
            for i in ((N - 1,) if rim else (N - 1, N - 2)):
                w = max(base, wd[i] / (n - 1) * 1.3)
                self.flat(at(i, -1), at(i, 1), w + rim, cc)
        for c, i0 in ((-.3, 2), (.42, 4)):                     # kumas kivrimlari
            for i in range(i0, N - 1):
                if wd[i] > 9 * k:
                    self.flat(at(i, c), at(i + 1, c), max(1.0, 2.2 * k * (i - i0 + 1) / (N - i0)), fold)

    def hero(self, R, C=None, out=3.0, rc=OUT, shine=True, tint=None):
        """Saitama. out: kontur payi (px). tint: (renk, miktar) butun renkleri karistirir (silueti karartmak icin)."""
        cam, m = self.cam, self.mono
        if m:
            rc, out = m[1], max(out, 5.0)
        z = lambda *q: sum(cam.view(p)[2] for p in q) / len(q)
        sd = cam.view(add(R["chest"], R["S"], 10))[2] - cam.view(R["chest"])[2]
        cc = (lambda c, k=0: m[0]) if m else (lambda c, k=0: mix(mix(c, tuple(int(q * .7) for q in c), k), tint[0], tint[1]) if tint else mix(c, tuple(int(q * .7) for q in c), k))
        G = []

        def parts(P):
            for p, q, w, c in P:
                self.seg(p, q, w, rc, rim=out)
            for p, q, w, c in P:
                self.seg(p, q, w, c)
        for n, sg in (("r", 1), ("l", -1)):
            k = 0 if m else .5 + .5 * math.tanh(sg * sd * .45)
            s, e, h = R["s" + n], R["e" + n], R["h" + n]
            G.append((z(e, h) + sg * sd * .02, lambda s=s, e=e, h=h, k=k: parts([(s, e, 14, cc(SUIT, k)), (e, lerp(e, h, .5), 14, cc(SUIT, k)), (lerp(e, h, .5), h, 17, cc(GLOVE, k))])))
            p, kn, f = R["p" + n], R["k" + n], R["f" + n]
            G.append((z(kn, f) + sg * sd * .02, lambda p=p, kn=kn, f=f, k=k: parts([(p, kn, 14.5, cc(SUIT, k)), (kn, lerp(kn, f, .42), 14.5, cc(SUIT, k)), (lerp(kn, f, .42), f, 16.5, cc(GLOVE, k))])))

        def torso():
            nk = lerp(R["chest"], R["head"], .7)
            P = [(R["hip"], R["belly"], 15, cc(SUIT)), (R["belly"], R["chest"], 15, cc(SUIT)), (R["chest"], nk, 12, cc(SKIN))]
            if cam.persp:
                P[2:2] = [(R["sr"], R["sl"], 15, cc(SUIT)), (R["pr"], R["pl"], 15, cc(SUIT))]
            parts(P)
            a, b = lerp(R["hip"], R["belly"], .12), lerp(R["hip"], R["belly"], .24)
            self.seg(a, b, 15, cc(OUT) if not m else m[1])
            parts([(lerp(R["chest"], R["head"], .16), lerp(R["chest"], R["head"], .3), 18, m[1] if m else cc(CLOTH))])
        front = dot(R["F"], cam.n)                             # > 0: kamera sirtini goruyor

        def head():
            h = R["head"]
            e = add(h, (.01, 0, 0))
            self.seg(h, e, 40, rc, rim=out)
            self.seg(h, e, 40, cc(SKIN))
            if shine and not m and not tint:
                p, k = cam.scr(h), cam.f / cam.view(h)[2]
                self.flat((p[0] - 11 * k, p[1] - 6 * k), (p[0] - 6.5 * k, p[1] - 11 * k), 3.6 * k, WHITE)
        zt = z(R["hip"], R["chest"])
        G.append((zt, torso))
        G.append((min(z(R["head"]), zt) - .1, head))
        if C:
            G.append((1e9 if front < .15 else zt - .05, lambda: self.cape(C, out, cc(CLOTH), cc(FOLD), rc if not m else m[0])))
        for _, fn in sorted(G, key=lambda q: -q[0]):
            fn()

    def foe(self, R, rim=0.0, col=BLACK):
        self.rimcol = WHITE
        self.fig(R, col, rim)
        self.rimcol = OUT


# ------------------------------------------------------------------ dunya
def skyline(seed=4, x0=-1400, x1=2600):
    r, out, x = random.Random(seed), [], x0
    while x < x1:
        w = r.uniform(60, 150)
        out.append((x, w, r.uniform(90, 330) * (1 if r.random() < .8 else 1.35), r.randrange(3)))
        x += w + r.choice((0, 6, 22, 60))
    return out


SKYLINE = skyline()


def city(dr, k=.35, col=FAR, gone=None):
    """Uzak sehir: acik gri, kamerayla k kat yavas kayar. gone(ekran x) -> 0..1: yikilmis yukseklik payi."""
    cam = dr.cam
    s = cam.f / cam.view((cam.C[0], 0, 0))[2]
    base = cam.scr((cam.C[0], 0, 0))[1]
    s2 = .35 + .65 * s
    for x, w, h, kind in SKYLINE:
        X = W / 2 + (x - cam.C[0] * k) * s2 + cam.kick[0] * .5
        w2, h2 = w * s2, h * s2
        if X > W + 20 or X + w2 < -20:
            continue
        if gone:
            h2 *= 1 - gone(X + w2 / 2)
            if h2 < 8:
                continue
        n = max(2, int(w2 / 22))
        b = w2 / n
        for q in range(n):
            dr.flat((X + b * (q + .5), base), (X + b * (q + .5), base - h2 + b / 2), b + 1, col)
        dr.flat((X + 3, base - h2 + 3), (X + w2 - 3, base - h2 + 3), 9, col)
        if kind == 1:
            dr.flat((X + w2 * .3, base - h2), (X + w2 * .3, base - h2 - 26 * s2), 3, col)


def yer(dr, col=(0xB4, 0xB4, 0xB8), x0=-2400, x1=3600):
    dr.seg((x0, 8.5, 0), (x1, 8.5, 0), 3.4, col)


def puff(dr, p, age, size, seed, n=6, d=0, col=(0xD2, 0xD2, 0xD6), life=11):
    """Kabaran toz: duz renkli, farkli boylarda yumrular; buyur, yukselir, kuculerek biter."""
    if not 0 <= age < life:
        return
    r = random.Random(seed)
    u = age / life
    for q in range(n):
        a = r.uniform(.15, math.pi - .15)
        v = r.uniform(.5, 1.3) * size
        g = 1 - math.exp(-age / 3.2)
        x, y = p[0] + v * g * math.cos(a) * 1.5 + d * size * g * r.uniform(.3, 1.6), p[1] - v * g * math.sin(a) * .8 - age * 1.2
        w = size * r.uniform(.45, .9) * min(1, .4 + age / 3) * (1 - u ** 2)
        if w > 2:
            dr.seg((x, y, p[2] if len(p) > 2 else 0), (x + r.uniform(4, 14), y, p[2] if len(p) > 2 else 0), w, col)


def bag(dr, p, sway=0.0, out=3.0):
    """Market poseti: p sapin tutuldugu nokta; icinden pirasa cikar."""
    q = lambda a, b: (p[0] + a + b * math.sin(sway), p[1] + b * math.cos(sway), 0)
    G = (0x4C, 0xA8, 0x4A)
    for rim, on in ((out, 1), (0, 0)):
        dr.seg(q(9, 30), q(17, -4), 6, OUT if on else (0xF2, 0xF4, 0xEC), rim=rim)
        dr.seg(q(17, -4), q(22, -20), 7, OUT if on else G, rim=rim)
        dr.seg(q(15, -2), q(12, -18), 6, OUT if on else G, rim=rim)
    for rim, on in ((out, 1), (0, 0)):
        c = OUT if on else WHITE
        for x in (-9, 0, 9):
            dr.seg(q(x, 24), q(x * 1.15, 43), 14, c, rim=rim)
        for s in (-1, 1):
            dr.seg(q(0, 0), q(9 * s, 20), 3.2 if on else 2.4, c, rim=rim if on else 0)
    dr.seg(q(-6, 33), q(7, 32), 4, GLOVE)


# ------------------------------------------------------------------ yuz
def face(dr, c, s=1.0, look=(0, 0), out=9.0, mouth=0.0, brow=0.0, col=SKIN):
    """Bos bakisli Saitama (onden, ekran). s=1: 380 px kafa. look: gozbebegi kaymasi, mouth: agiz acikligi."""
    k = lambda x, y: (c[0] + x * s, c[1] + y * s)
    dr.flat(k(-205, 26), k(-198, 40), 62 * s + out, OUT)
    dr.flat(k(205, 26), k(198, 40), 62 * s + out, OUT)
    dr.flat(k(-205, 26), k(-198, 40), 62 * s, col)
    dr.flat(k(205, 26), k(198, 40), 62 * s, col)
    for w, cc in ((out, OUT), (0, col)):
        dr.flat(k(0, -52), k(0.1, -52), 408 * s + w, cc)
        dr.flat(k(0, 40), k(0.1, 60), 352 * s + w, cc)
        dr.flat(k(0, 130), k(0.1, 130), 236 * s + w, cc)
    dr.needle(k(-150, -128), k(-62, -212), 26 * s, WHITE, 9, 2, .4)
    for g in (-1, 1):
        x = 84 * g
        for w, cc in ((9 * s, OUT), (0, WHITE)):
            dr.flat(k(x - 26, 16), k(x + 26, 16), 50 * s + w, cc)
        dr.flat(k(x + look[0], 16 + look[1]), k(x + look[0] + .1, 16 + look[1]), 13 * s, OUT)
        dr.needle(k(x - 38, -56 - brow), k(x + 38, -56 - brow), 9 * s, OUT, 7, 2, .5)
    if mouth > 0:
        dr.flat(k(-9, 116), k(9, 116), (14 + 26 * mouth) * s, OUT)
        dr.flat(k(-6, 120), k(6, 120), (4 + 16 * mouth) * s, (0xB8, 0x4A, 0x44))
    else:
        dr.flat(k(-26, 116), k(24, 114), 6.5 * s, OUT)
    dr.flat(k(2, 62), k(9, 66), 4.5 * s, mix(col, OUT, .55))


def serious(dr, push=0.0, glow=0.0):
    """Ciddi bakis: kadraji dolduran yuz seridi. Ust yari sert golgede; keskin gozler, sakakta tarama."""
    z = 1 + .13 * push
    cx, cy = W / 2, H / 2 + 14
    k = lambda x, y: (cx + x * z, cy + y * z)
    sh, ink = (0xC9, 0x8E, 0x6C), OUT
    dr.flat((-60, H / 2), (W + 60, H / 2), 640, SKIN)
    r = random.Random(8)
    for g in (-1, 1):                                          # golge kas hattini izler
        for q in range(7):
            dr.flat(k(-6 * g, -60 - 52 * q), k(520 * g, -226 - 52 * q), 62 * z, sh)
        dr.needle(k(20 * g, 0), k(360 * g, -92), 70 * z, sh, 14, 5, .4)
    for g in (-1, 1):
        T = lambda u: (54 * g + 232 * g * u, 14 - 70 * u)       # ust kapak hatti
        B = lambda u: (T(u)[0], T(u)[1] + 74 * math.sin(math.pi * min(1, max(0, u)) ** .72) ** .75)
        for q in range(19):                                    # goz aki
            u = .06 + .86 * q / 18
            (x, y), (_, b) = T(u), B(u)
            dr.flat(k(x, y), k(x, max(y + 1, b - 8)), 15 * z, WHITE)
        ix, iy = T(.5)
        iy += 28
        if glow > 0:
            dr.flat(k(ix, iy), k(ix + .1, iy), 66 * z * glow, (0xFF, 0xD9, 0x4A))
        dr.flat(k(ix, iy), k(ix + .1, iy), 48 * z, ink)
        dr.flat(k(ix, iy), k(ix + .1, iy), 34 * z, (0x9A, 0x4A, 0x1C))
        dr.flat(k(ix, iy), k(ix + .1, iy), 16 * z, ink)
        dr.flat(k(ix - 9, iy - 10), k(ix - 8.9, iy - 10), 9 * z, WHITE)
        for q in range(12):                                    # alt kapak goz akini kapatir
            u = .1 + .84 * q / 12
            dr.flat(k(*B(u)), k(*B(u + .07)), (3 + 5 * math.sin(math.pi * q / 12)) * z, ink)
        A, E = T(-.13), T(1.17)
        dr.needle(k(*A), k(*E), 27 * z, ink, 18, 3, .45)
        dr.needle(k(14 * g, -36), k(338 * g, -150), 42 * z, ink, 20, 3, .3)
        dr.needle(k(13 * g, -24), k(25 * g, -92), 8 * z, ink, 6, 1.5, .4)
        dr.needle(k(32 * g, 34), k(17 * g, 150), 13 * z, sh, 9, 2, .3)
        dr.needle(k(92 * g, 92), k(230 * g, 62), 6 * z, mix(sh, ink, .35), 7, 1, .5)
        for q in range(12):
            x = (332 + 12 * q) * g
            y = -66 + 17 * q + r.uniform(-10, 10)
            dr.needle(k(x, y), k(x - 30 * g, y + 70), 5 * z, mix(sh, ink, .6), 6, 1, .4)
    dr.needle(k(-17, 152), k(17, 153), 11 * z, mix(sh, ink, .6), 6, 2, .5)


def flick(dr, p, s, u, out=8):
    """Fiske eli (ekran, saga bakar). u 0: orta parmak basparmaga gergin, 1: acilmis."""
    q = lambda a, b: (p[0] + a * s, p[1] + b * s)
    L = lambda a, b: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
    dk = mix(GLOVE, BLACK, .25)
    fl = [[(-3.4, .55), (-1.5, .1), 1.02, GLOVE]], [[(-.55, .28), (-.12, .52), .3, dk], [(-.12, .52), (-.42, .68), .28, dk]], [[(-.55, .1), (.05, .34), .31, GLOVE], [(.05, .34), (-.2, .56), .29, GLOVE]], \
        [[(-1.35, 0), (-.72, 0), 1.12, GLOVE]], [[(-.6, -.42), (-.05, -.78), .3, GLOVE], [(-.05, -.78), (.42, -.86), .27, GLOVE]], \
        [[(-.52, -.22), L((.1, -.5), (.16, -.3)), .33, GLOVE], [L((.1, -.5), (.16, -.3)), L((.16, .02), (.86, -.2)), .3, GLOVE]], \
        [[(-.95, .3), (-.42, .32), .34, GLOVE], [(-.42, .32), L((.05, .06), (-.02, .26)), .31, GLOVE]]
    for g in fl:
        for a, b, w, c in g:
            dr.flat(q(*a), q(*b), w * s + out, OUT)
        for a, b, w, c in g:
            dr.flat(q(*a), q(*b), w * s, c)


def walk(F, t0, x0, n, stride, st=9, first="rf", d=1, bag_=False, h=97):
    """d yonunde n adim; kollar zit salinir. Bittigi (t, x) doner."""
    foot = {"rf": F.v("rf_x", t0), "lf": F.v("lf_x", t0)}
    for q in range(n):
        a = t0 + q * st
        ft = first if q % 2 == 0 else ("lf" if first == "rf" else "rf")
        foot[ft] = x0 + d * (stride * (q + 1) + 24)
        F.hold(a, "rf", "lf")
        F.step(ft, a, a + st - .5, foot[ft], lift=8)
        s = 1 if ft == "rf" else -1
        F.k(a + st * .5, h=h)
        F.k(a + st, x=x0 + d * stride * (q + 1), h=h - 4, lh=(4 + 15 * s, -71, 0))
        if not bag_:
            F.k(a + st, rh=(4 - 15 * s, -71, 0))
    return t0 + n * st, x0 + d * stride * n


def impact(cam, n, p, draw, seed=3, r0=90, col=None):
    """Tek karelik siyah-beyaz darbe karesi; kamera sabit. draw(dr): figurler."""
    ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[n % 2]
    dr = Draw(cam, (ink, inv))
    dr.rays(cam.scr(p), r0, 900, 44, ink, seed + n, 20)
    draw(dr)
    return make(dr.items, K_ if inv == BLACK else W_)


def blast(dr, x0, y, a, reach=150, spread=1.0, life=12, n=17, seed=1, d=1, col=(OUT, GREY, OUT, GLOVE, (0xA8, 0xA8, 0xAE))):
    """Yumrugun onunden kosan hava: sivri, farkli boylarda darbeler; basta sik, uca dogru acilir."""
    if not 0 <= a < life:
        return
    r = random.Random(seed)
    k = 1 - a / life
    for q in range(n):
        v = (q - (n - 1) / 2) / ((n - 1) / 2)
        L = reach * r.uniform(1.0, 2.6)
        x = reach * a * r.uniform(.75, 1.15) + 30 * abs(v)
        yy = y + v * 84 * spread
        slope = v * .09 * spread
        dr.needle(dr.cam.scr((x0 + d * x, yy + slope * x, 0)), dr.cam.scr((x0 + d * (x + L), yy + slope * (x + L), 0)),
                  r.uniform(5, 15) * k * dr.cam.f / 6000, col[q % len(col)], 8, 1, .72)


def barrage(dr, R, t, aim, n=8, per=5.0, w=1.0, hits=True, seed=0):
    """Seri yumruk: her kol kendi dongusunde uzayip toplanir (n kol, per karede bir tur). aim(r) -> hedef nokta."""
    L = []
    for j in range(n):
        q = t / per + j / n
        ph, cy = q % 1, int(q)
        r = random.Random(j * 97 + cy * 13 + seed)
        A = aim(r)
        s = R["sr"] if (j + cy) % 2 else R["sl"]
        e = math.sin(math.pi * min(1, ph / .78)) ** .6 if ph < .78 else 0
        if e > .3:
            L.append((dr.cam.view(lerp(s, A, e))[2], s, lerp(s, A, e), e, (j + cy) % 2, ph))
    dk = 0 if dr.cam.persp else .3
    for _, s, p, e, near, ph in sorted(L, key=lambda q: -q[0]):
        f = lerp(s, p, 1 - 24 / max(30, math.dist(s, p)))
        k = 0 if near else dk
        su, gl = mix(SUIT, OUT, k), mix(GLOVE, OUT, k)
        if dr.mono:
            su = gl = dr.mono[0]
        rc = dr.mono[1] if dr.mono else OUT
        dr.seg(s, f, 9 * w, rc, wb=14 * w, parts=3, rim=3)
        dr.seg(f, p, 20 * w, rc, rim=3)
        dr.seg(s, f, 9 * w, su, wb=14 * w, parts=3)
        dr.seg(f, p, 20 * w, gl)
        if hits and .34 < ph < .52:
            dr.burst(p, 1 if ph > .42 else 0, 34, int(ph * 100) + int(p[1]), GLOVE)


def shot(K, C, V, t, cam, bagx=None, gone=None):
    """Duz 2B plan: sehir, yer, rakip, poset, Saitama."""
    dr = Draw(cam)
    city(dr, gone=gone)
    yer(dr)
    if bagx is not None:
        bag(dr, (bagx, -43))
    return dr


def cracks(dr, x, a, n=9, size=60, seed=2, col=(0x6E, 0x6E, 0x76), w=5):
    """Yerde catlak: x cevresinden asagi/yana dallanir, uc karede acilir."""
    if a < 0:
        return
    r, k = random.Random(seed), min(1, (a + 1) / 3)
    for q in range(n):
        an = .12 + (math.pi - .24) * (q + r.uniform(-.3, .3)) / (n - 1)
        L = size * r.uniform(.5, 1.25) * (.55 + .8 * abs(math.cos(an))) * k
        p = (x + 14 * math.cos(an), 10)
        for s in range(3):
            e = (p[0] + L / 3 * math.cos(an), p[1] + L / 3 * math.sin(an) * .55)
            dr.seg((*p, 0), (*e, 0), w * (1 - s / 3), col, wb=max(1, w * (1 - (s + 1) / 3)), parts=2)
            p, an = e, max(.05, min(math.pi - .05, an + r.uniform(-.45, .45)))


def cloud(dr, p, s, seed=0, col=WHITE, sh=(0xD6, 0xE6, 0xF2), n=7):
    """Ekran bulutu: alti golgeli, ustu yumrulu."""
    r = random.Random(seed)
    B = [(p[0] + s * (-1 + 2 * (q + .5) / n + r.uniform(-.06, .06)), p[1] - s * .30 * math.sin(math.pi * (q + .5) / n) * r.uniform(.5, 1.2), s * r.uniform(.34, .56)) for q in range(n)]
    for dy, c in ((.09 * s, sh), (0, col)):
        for x, y, w in B:
            dr.flat((x, y + dy), (x + .1, y + dy), w, c)
        dr.flat((p[0] - s * .85, p[1] + .1 * s + dy), (p[0] + s * .85, p[1] + .1 * s + dy), .26 * s, c)


def kart(lines, a, bg=RED, col=WHITE, slash=GLOVE, back=None, y0=None):
    """Tam ekran isim karti: beyaz harf, kalin siyah kontur, kirmizi darbe. lines: [(yazi, boy)]."""
    z = 1 + .5 * (1 - min(1, a / 3)) ** 2
    dr = Draw(Cam((0, 0)))
    if back:
        back(dr)
    tot = sum(s for _, s in lines) + 58 * (len(lines) - 1)
    y = (H - tot) / 2 if y0 is None else y0
    if len(lines) > 1:
        ym = y + lines[0][1] + 29
        dr.needle((-60, ym + 10), (W + 60, ym - 10), 42, slash, 14, 2, .4)
    for s, size in lines:
        sz = size * z
        x = W / 2 - text_w(s, sz) / 2 + 6
        text(dr, s, x, y - (sz - size) / 2, sz, BLACK, w=sz * .33)
        text(dr, s, x, y - (sz - size) / 2, sz, col, w=sz * .2)
        y += size + 58
    return make(dr.items, bg)


def olum(dr, c, s, col, w=.09):
    """Kanji: OLUM (firca darbeleri)."""
    q = lambda a, b: (c[0] + (a - 50) * s / 100, c[1] + (b - 50) * s / 100)
    for P in ([(8, 17), (92, 14)], [(38, 17), (28, 42), (10, 62)], [(27, 38), (55, 36)], [(55, 36), (46, 66), (12, 96)], [(26, 55), (40, 70)],
              [(88, 32), (62, 52)], [(62, 28), (62, 82)], [(62, 82), (68, 90), (90, 88)], [(90, 88), (92, 70)]):
        for a, b in zip(P, P[1:]):
            dr.flat(q(*a), q(*b), w * s, col)
        a, b = P[0], P[-1]
        dr.flat(q(*a), q(a[0] + 1.5, a[1] + 1.5), w * s * 1.35, col)


def kayalar(dr, f, n=16, seed=3, up=5.0, size=1.0, gap=0):
    """Ekranda yavasca yukselen taslar (Cam((0,0)) ile cizilir)."""
    from kj_bomb import chunk
    r = random.Random(seed)
    for q in range(n):
        x, off, sp, L = r.uniform(-W / 2, W / 2), r.uniform(0, H + 160), up * r.uniform(.6, 1.6), r.uniform(18, 62) * size
        y = H / 2 + 80 - (off + sp * f) % (H + 160)
        if abs(x) < gap:
            x = math.copysign(gap + abs(x) * .5, x)
        chunk(dr, x, y, L, L * r.uniform(.5, .75), r.uniform(-1, 1) + .02 * f * (1 if q % 2 else -1), q)
