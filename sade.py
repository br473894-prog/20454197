"""
Saitama moveset – sade cizim: tek renk cop adam + duz beyaz pelerin, beyaz zemin, tek yer cizgisi.

Hareketi pozlar ve zamanlama tasir; efekt yalnizca vurus aninda birkac kisa kalem cizgisidir.
"""
import math
import random

from kj_ruin import run  # noqa: F401
from sai_motor import *  # noqa: F401,F403
from sai_motor import Draw as _Draw

DUM = (0x8C, 0x8C, 0x94)                                       # rakip: duz gri
CIZ = (0x55, 0x55, 0x5A)


class Draw(_Draw):
    def cape(self, C, oc=BLACK, col=WHITE):
        """Tek parca kumas: boyunda dar, etekte genis ve koseli. Once dolgu, ustune ince kenar cizgisi."""
        A, B, _ = C
        if self.mono:
            oc, col = self.mono
        N = len(A)
        E = []
        for i, (a, b) in enumerate(zip(A, B)):
            d = sub(b, a)
            n = math.hypot(d[0], d[1]) or 1
            E.append(add(a, (d[0] / n, d[1] / n, 0), max(n, 5 + 4.2 * i)))
        m = 6
        for j in range(m + 1):
            for i in range(N - 1):
                p, q = lerp(A[i], E[i], j / m), lerp(A[i + 1], E[i + 1], j / m)
                self.seg(p, q, max(4, math.dist(A[i + 1], E[i + 1]) / m * 1.25), col)
        for P in (A, E, (A[-1], E[-1])):
            for p, q in zip(P, P[1:]):
                self.seg(p, q, 3.4, oc)

    def hero(self, R, C=None):
        m = self.mono
        if C is not None:
            self.cape(C)
        self.govde(R, m[0] if m else BLACK)

    # ---- 3B cekim: ayni duz renk, uzuvlar beyaz ince ayrimla
    def cape3(self, C, oc=BLACK, col=WHITE):
        A, B, S_ = C
        if self.mono:
            oc, col = self.mono
        L, Q = [], []
        sg = None
        for i, (a, b, s) in enumerate(zip(A, B, S_)):
            c = self.cam.scr(lerp(a, b, .5))
            p, q = self.cam.scr(add(lerp(a, b, .5), s, 11 + 27 * (i / 8) ** .75)), self.cam.scr(b)
            u, d = (p[0] - c[0], p[1] - c[1]), (q[0] - c[0], q[1] - c[1])
            if sg is None:
                sg = 1
            t = 1 if u[0] * d[0] + u[1] * d[1] >= 0 else -1
            e = (u[0] + t * d[0], u[1] + t * d[1])
            L.append((c[0] - e[0], c[1] - e[1]))
            Q.append((c[0] + e[0], c[1] + e[1]))
        k = self.cam.f / self.cam.view(A[4])[2]
        N, m = len(A), 9
        at = lambda i, j: (L[i][0] + (Q[i][0] - L[i][0]) * j / m, L[i][1] + (Q[i][1] - L[i][1]) * j / m)
        for j in range(m + 1):
            for i in range(N - 1):
                self.flat(at(i, j), at(i + 1, j), max(4 * k, math.dist(L[i + 1], Q[i + 1]) / m * 1.3), col)
        sag = 7 * k                                            # etek hafif yay
        M = [(L[-1][0] + (Q[-1][0] - L[-1][0]) * u, L[-1][1] + (Q[-1][1] - L[-1][1]) * u + sag * math.sin(math.pi * u)) for u in (0, .25, .5, .75, 1)]
        for p, q in zip(M, M[1:]):
            self.flat((p[0], p[1] - sag * .5), (q[0], q[1] - sag * .5), sag, col)
        for P in (L, Q, M):
            for p, q in zip(P, P[1:]):
                self.flat(p, q, max(2.2, 3.2 * k), oc)
        if min(math.dist(L[-1], Q[-1]), math.dist(L[5], Q[5]) * 1.25) > 34 * k:                   # iki kisa kumas kivrimi
            for j, i0 in ((3, 4), (6, 5)):
                for i in range(i0, N - 1):
                    self.flat(at(i, j), at(i + 1, j), max(1.4, 2.2 * k), oc)

    def fig3(self, R, col, rim=0.0, rc=WHITE):
        """3B cop adam: uzuvlar uzakliga gore siralanir, aralarinda cizgi YOK. rim: yalniz en dista kenar (siyah zemin icin)."""
        cam, m = self.cam, self.mono
        z = lambda *q: sum(cam.view(p)[2] for p in q) / len(q)
        sd = cam.view(add(R["chest"], R["S"], 10))[2] - cam.view(R["chest"])[2]
        G = []
        for n, sg in (("r", 1), ("l", -1)):
            c = m[0] if m else shade(col, .5 + .5 * math.tanh(sg * sd * .45))
            G.append((z(R["e" + n], R["h" + n]) + sg * sd * .02, [(R["s" + n], R["e" + n], 14, c), (R["e" + n], R["h" + n], 14, c)]))
            G.append((z(R["k" + n], R["f" + n]) + sg * sd * .02, [(R["p" + n], R["k" + n], 14, c), (R["k" + n], R["f" + n], 14, c)]))
        c = m[0] if m else col
        G.append((z(R["hip"], R["chest"]), [(R["hip"], R["belly"], 14, c), (R["belly"], R["chest"], 14, c), (R["chest"], lerp(R["chest"], R["head"], .7), 14, c),
                                            (R["sr"], R["sl"], 14, c), (R["pr"], R["pl"], 14, c)]))
        G.append((min(z(R["head"]), z(R["hip"], R["chest"])) - .1, [(R["head"], add(R["head"], (.01, 0, 0)), 40, c)]))
        G.sort(key=lambda q: -q[0])
        if rim:
            for _, P in G:
                for p, q, w, _c in P:
                    self.seg(p, q, w, m[1] if m else rc, rim=rim * 2)
        for _, P in G:
            for p, q, w, cc in P:
                self.seg(p, q, w, cc)

    def hero3(self, R, C=None, rim=0.0, col=BLACK):
        bk = dot(R["F"], self.cam.n) > .15                     # kamera sirtini goruyor: pelerin ustte
        if C is not None and not bk:
            self.cape3(C)
        self.fig3(R, col, rim)
        if C is not None and bk:
            self.cape3(C)
            self.seg(R["head"], add(R["head"], (.01, 0, 0)), 40, self.mono[0] if self.mono else col)

    def foe3(self, R, rim=0.0, col=DUM):
        self.fig3(R, col, rim)

    def kollar3(self, R, i, aim, n=6, col=BLACK, w=14, seed=0):
        """3B seri yumruk: n kol, her biri 4 karelik kendi dongusunde. aim(r) -> dunya noktasi."""
        L = []
        for j in range(n):
            c, ph = divmod(i + j * 4 // n + j, 4)
            r = random.Random(c * 7 + j * 31 + seed)
            e = (.5, 1.0, .82, .4)[ph]
            s = R["sr"] if j % 2 else R["sl"]
            p = lerp(s, aim(r), e)
            L.append((self.cam.view(p)[2], s, p, ph))
        for q, (_, s, p, ph) in enumerate(sorted(L, key=lambda q: -q[0])):
            self.seg(s, p, w, self.mono[0] if self.mono else shade(col, q % 2), parts=2)
            if ph == 1:
                self.vurus(p, 1, 30 * self.cam.f / self.cam.view(p)[2], int(p[1]) + i)

    def hizcizgi(self, c, n, seed, r0=250, w=9, col=BLACK):
        """Kadraj kenarindan iceri kisa manga cizgileri."""
        self.rays(c, r0, 900, n, col, seed, w)

    def foe(self, R, col=DUM):
        self.govde(R, self.mono[0] if self.mono else col)

    def govde(self, R, col):
        for n in "lr":
            for a, b in ((R["p" + n], R["k" + n]), (R["k" + n], R["f" + n]), (R["s" + n], R["e" + n]), (R["e" + n], R["h" + n])):
                self.seg(a, b, 14, col)
        for a, b in ((R["hip"], R["belly"]), (R["belly"], R["chest"]), (R["chest"], lerp(R["chest"], R["head"], .7))):
            self.seg(a, b, 14, col)
        self.seg(R["head"], add(R["head"], (.01, 0, 0)), 40, col)

    def vurus(self, p, age, size, seed, d=None):
        """Vurus isareti: 3 kare, birkac kisa duzensiz cizgi. d: yogun oldugu yon (rad)."""
        if not 0 <= age < 3:
            return
        r, c = random.Random(seed), self.cam.scr(p)
        s = size * self.cam.f / 6000
        n = 7
        for i in range(n):
            a = math.tau * (i + r.uniform(-.35, .35)) / n if d is None else d + (i - 3) * .34 + r.uniform(-.1, .1)
            f0, f1 = ((.35, 1.0), (.8, 1.35), (1.25, 1.5))[int(age)]
            L = s * r.uniform(.7, 1.3)
            self.needle((c[0] + L * f0 * math.cos(a), c[1] + L * f0 * math.sin(a)), (c[0] + L * f1 * math.cos(a), c[1] + L * f1 * math.sin(a)), (5.5, 4.5, 3)[int(age)], BLACK, 5, 1.2, .4)

    def iz(self, x, y, L, n, seed, d=1, w=5, h=46, col=CIZ):
        """Arkada kalan hiz cizgileri (dunya): n tane, x'ten geriye."""
        r = random.Random(seed)
        for q in range(n):
            yy = y + (q - (n - 1) / 2) * h / max(1, n - 1) * 2 + r.uniform(-5, 5)
            a, l = r.uniform(0, .3) * L, L * r.uniform(.5, 1)
            self.needle(self.cam.scr((x - d * a, yy, 0)), self.cam.scr((x - d * (a + l), yy, 0)), w * r.uniform(.6, 1), col, 5, .8, .25)


def uzat(R, n, d=None, L=77.0):
    """3B'de kolu omuzdan d yonune dumduz uzat (varsayilan: bakis yonu)."""
    R = dict(R)
    d = norm(d or R["F"])
    s = R["s" + n]
    R["e" + n], R["h" + n] = add(s, d, L * .49), add(s, d, L)
    return R


def kaydir(R, d):
    return {k: (v if k in "FUS" else add(v, d)) for k, v in R.items()}


def dondur(R, c, a):
    """Butun govdeyi c noktasi etrafinda (xy) a radyan dondur."""
    ca, sa = math.cos(a), math.sin(a)
    q = lambda p: (c[0] + (p[0] - c[0]) * ca - (p[1] - c[1]) * sa, c[1] + (p[0] - c[0]) * sa + (p[1] - c[1]) * ca, p[2])
    return {k: (v if k in "FUS" else q(v)) for k, v in R.items()}


def bulut(dr, x, y, s, seed):
    """Kalemle cizilmis bulut (ekran): siyah kenar, ici beyaz, alti duz."""
    r = random.Random(seed)
    B = [(x + (q - 2) * s * .42, y - (.16, .42, .52, .36, .1)[q] * s * r.uniform(.8, 1.2), s * r.uniform(.5, .72)) for q in range(5)]
    for e, c in ((6, BLACK), (0, WHITE)):
        for a, b, w in B:
            dr.flat((a, b), (a + .1, b), w + e, c)
        dr.flat((x - s * .95, y), (x + s * .95, y), s * .34 + e, c)
    dr.flat((x - s * .62, y - s * .2), (x + s * .62, y - s * .2), s * .34, WHITE)


DAG = [(-1.0, 0), (-.8, .2), (-.68, .17), (-.5, .52), (-.38, .47), (-.17, .88), (-.05, 1.0), (.08, .9), (.17, .93), (.36, .55), (.48, .6), (.66, .27), (.79, .3), (1.0, 0)]


def dag(dr, at, delik=-1, col=(0xD4, 0xD4, 0xDA), w=6, n=64):
    """Tek ton dag + kalem kontur. at(u, v) -> ekran noktasi (u -1..1, v 0..1). delik: vurus yasi."""
    ys = lambda u: next(a[1] + (b[1] - a[1]) * (u - a[0]) / (b[0] - a[0]) for a, b in zip(DAG, DAG[1:]) if a[0] <= u <= b[0])
    s = math.dist(at(-1, 0), at(1, 0)) / n
    for q in range(n):
        u = -1 + 2 * (q + .5) / n
        v = ys(u) - .04
        if v > .02:
            dr.flat(at(u, .03), at(u, v), s * 1.3, col)
    for a, b in zip(DAG, DAG[1:]):
        dr.flat(at(*a), at(*b), w, BLACK)
    for a, b in (((-.17, .84), (-.24, .6)), ((-.24, .6), (-.2, .45)), ((.17, .88), (.25, .62)), ((-.5, .46), (-.56, .28)), ((.48, .52), (.44, .34))):
        dr.flat(at(*a), at(*b), w * .6, BLACK)
    if delik >= 0:
        r = random.Random(3)
        g = (.45, .85, 1.0)[min(2, int(delik))]
        P = []
        for q in range(13):
            a, f = math.tau * q / 12, r.uniform(.82, 1.15) if q < 12 else 0
            P.append((.02 + .17 * g * f * math.cos(a), .47 + .235 * g * f * math.sin(a)))
        P[-1] = P[0]
        c = at(.02, .47)
        k = math.dist(at(.02, .47), at(.19, .47)) * g
        dr.flat(c, (c[0] + .1, c[1]), k * 1.75, WHITE)
        for a, b in zip(P, P[1:]):
            A, B = at(*a), at(*b)
            dr.flat(lerp((*c, 0), (*A, 0), .6)[:2], lerp((*c, 0), (*B, 0), .6)[:2], k * .5, WHITE)
        for a, b in zip(P, P[1:]):
            dr.flat(at(*a), at(*b), w, BLACK)
        for q in range(0, 12, 2):                              # delikten yayilan catlaklar
            A = P[q]
            a = math.tau * q / 12 + r.uniform(-.2, .2)
            B = (A[0] + .07 * g * math.cos(a), A[1] + .1 * g * math.sin(a))
            dr.flat(at(*A), at(*B), w * .6, BLACK)


# ------------------------------------------------------------------ ulti parcalari (hepsi duz renk + kalem kontur)
KIR, KIRK = (0xD0, 0x14, 0x18), (0x86, 0x0A, 0x10)             # yumruk kirmizisi, golgesi
TAS, TASK = (0xD4, 0xD4, 0xDA), (0x3C, 0x3C, 0x42)


def cokgen(dr, P, col, oc=BLACK, w=4.0, ic=()):
    """Dolu disbukey cokgen (ekran noktalari) + kontur. ic: icteki kirik cizgileri."""
    ys = [p[1] for p in P]
    h = max(ys) - min(ys)
    m = max(2, min(26, int(h / 7)))
    t = h / m
    for q in range(m):
        y = min(ys) + t * (q + .5)
        X = [a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) for a, b in zip(P, P[1:] + P[:1]) if (a[1] - y) * (b[1] - y) < 0]
        if len(X) >= 2 and max(X) - min(X) > t * .6:
            dr.flat((min(X) + t * .45, y), (max(X) - t * .45, y), t * 1.3, col)
    if w:
        for a, b in zip(P, P[1:] + P[:1]):
            dr.flat(a, b, w, oc)
        for a, b in ic:
            dr.flat(a, b, w * .6, oc)


def kaya(dr, c, r, seed, rot=0.0, col=TAS, oc=BLACK, w=None):
    """Tek kaya (ekran): duzensiz cokgen, iki kirik cizgi."""
    q = random.Random(seed)
    n = q.choice((5, 6, 6, 7))
    P = []
    for i in range(n):
        a = rot + math.tau * (i + q.uniform(-.28, .28)) / n
        f = r * q.uniform(.78, 1.12)
        P.append((c[0] + f * 1.12 * math.cos(a), c[1] + f * math.sin(a)))
    m = (c[0] + r * .16 * math.cos(rot), c[1] + r * .16 * math.sin(rot))
    cokgen(dr, P, col, oc, w or max(2.0, min(5, r * .09)), ((P[0], m), (P[n // 2], m)) if r > 13 else ())


def kaya3(dr, p, r, seed, rot=0.0, col=TAS, oc=BLACK):
    v = dr.cam.view(p)
    if v[2] > 40:
        c, s = dr.cam.proj(v), r * dr.cam.f / v[2]
        if s > 1.5 and -s < c[0] < W + s and -s < c[1] < H + s:
            kaya(dr, c, s, seed, rot, col, oc)


def yumruk(dr, c, s, an=0.0, oc=BLACK, col=KIR, dk=KIRK, ay=1):
    """Karsidan dev yumruk: yan yana dort parmak + basparmak. s: yarim boy (px). ay -1: aynali."""
    ca, sa = math.cos(an), math.sin(an)
    P = lambda u, v: (c[0] + s * (u * ay * ca - v * sa), c[1] + s * (u * ay * sa + v * ca))
    o = max(2.5, s * .05)
    F = [(-.74, -.36, .40), (-.27, -.52, .46), (.22, -.50, .46), (.68, -.32, .38)]
    dr.flat(P(-.62, .5), P(.5, .5), s * .62 + o * 2, oc)
    dr.flat(P(-.62, .5), P(.5, .5), s * .62, dk)
    for u, a, b in F:
        dr.flat(P(u, a), P(u * .97, b), s * .47 + o * 2, oc)
        dr.flat(P(u, a), P(u * .97, b), s * .47, col)
        dr.flat(P(u - .15, a + .1), P(u * .97 - .15, b - .04), s * .13, dk)
    dr.flat(P(-.66, .70), P(.16, .60), s * .34 + o * 2, oc)
    dr.flat(P(-.66, .70), P(.16, .60), s * .34, col)


def firca(dr, P, w, col, seed, tel=7):
    """Kuru firca darbesi: yan yana teller, uclari farkli yerde biter; kenardan siyrik lekeler."""
    r = random.Random(seed)
    L = sum(math.dist(a, b) for a, b in zip(P, P[1:]))

    def at(d):
        for a, b in zip(P, P[1:]):
            q = math.dist(a, b)
            if d <= q or b is P[-1]:
                k = d / q
                n = ((a[1] - b[1]) / q, (b[0] - a[0]) / q)
                return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k), n
            d -= q
    for q in range(tel):
        o = (q - (tel - 1) / 2) / tel
        a, b = r.uniform(-.05, .05) * L, L * r.uniform(.93, 1.09)
        m = max(3, len(P) * 2)
        X = []
        for i in range(m + 1):
            p, n = at(a + (b - a) * i / m)
            f = w * o * (1 + .12 * math.sin(3 * i / m + q))
            X.append((p[0] + n[0] * f, p[1] + n[1] * f))
        for i in range(m):
            dr.flat(X[i], X[i + 1], w / tel * r.uniform(1.15, 1.7), col)
    for _ in range(4):
        p, n = at(L * r.uniform(.05, 1))
        f = w * r.choice((-1, 1)) * r.uniform(.6, .95)
        e = r.uniform(1.5, 5)
        dr.flat((p[0] + n[0] * f, p[1] + n[1] * f), (p[0] + n[0] * f + e, p[1] + n[1] * f + r.uniform(-3, 3)), e, col)


def olum_firca(dr, c, s, col=KIR):
    """Fircayla yazilmis 死."""
    K = [([(-.95, -.78), (.05, -.86), (1.0, -.92)], .17), ([(-.38, -.74), (-.55, -.3), (-.92, .12)], .15), ([(-.5, -.34), (.02, -.42), (-.12, .1), (-.42, .55), (-.86, .95)], .16),
         ([(-.62, .02), (-.34, .22)], .15), ([(.86, -.42), (.52, -.08), (.3, .04)], .15), ([(.34, -.55), (.3, .1), (.34, .72), (.62, .86), (.95, .8), (1.0, .42)], .17)]
    for q, (P, w) in enumerate(K):
        firca(dr, [(c[0] + s * x, c[1] + s * y) for x, y in P], s * w * 1.2, col, q + 3)


def yildiz(dr, c, ink, seed):
    """Oyundaki siyah-beyaz darbe karesi: ortadan hac gibi patlayan isin + karalama cizgiler."""
    r = random.Random(seed)
    for an, w in ((0, 30), (math.pi, 30), (math.pi / 2, 36), (-math.pi / 2, 36)):
        for q in range(4):
            a = an + r.uniform(-.05, .05)
            dr.needle((c[0] - 30 * math.cos(a), c[1] - 30 * math.sin(a)), (c[0] + 900 * math.cos(a), c[1] + 900 * math.sin(a)), w * r.uniform(.5, 1.1), ink, 8, 2, .2)
    dr.rays(c, 24, 620, 46, ink, seed, 8)
    for q in range(34):                                        # kirik karalamalar
        a, d = r.uniform(0, math.tau), r.uniform(120, 430)
        p = (c[0] + d * math.cos(a), c[1] + d * .7 * math.sin(a))
        for _ in range(3):
            e = (p[0] + r.uniform(-34, 34), p[1] + r.uniform(-34, 34))
            dr.flat(p, e, r.uniform(1.5, 4.5), ink)
            p = e


def yarma(dr, x0, d, n, step, a, seed, hh=70, hiz=2.2, col=TAS):
    """Yer boyunca kosup dikilen kaya sirti (dunya). a: yas; hiz: karede kac kaya."""
    r = random.Random(seed)
    for q in range(n):
        x = x0 + d * step * (q + r.uniform(-.2, .2))
        h, wd, eg = hh * r.uniform(.6, 1.35), step * r.uniform(.8, 1.25), r.uniform(.1, .7)
        e = a - q / hiz
        if e <= 0:
            continue
        g = 1 + .35 * math.exp(-e / 2.2) if e > 1.5 else e / 1.5 * 1.3
        h *= g
        top = [(x + d * h * eg - wd * .22, -h * r.uniform(.8, .95)), (x + d * h * eg + wd * .16, -h), (x + d * h * eg * .7 + wd * .46, -h * r.uniform(.45, .7))]
        P = [dr.cam.scr((*p, 0)) for p in [(x - wd * .55, 9)] + top + [(x + wd * .6, 9)]]
        cokgen(dr, P, col, BLACK, 4 * dr.cam.f / 6000, ((P[1], P[4]),))


def ucan(dr, x0, a, n, seed, d=0, hiz=1.0, rr=(6, 17), col=TAS):
    """Firlayan taslar (dunya, 2B): yay cizip duser."""
    r = random.Random(seed)
    k = dr.cam.f / 6000
    for q in range(n):
        vx, vy, z = (d * r.uniform(2, 22) + r.uniform(-9, 9)) * hiz, r.uniform(9, 27) * hiz, r.uniform(*rr)
        x, y = x0 + vx * a + r.uniform(-20, 20), -vy * a + 1.25 * a * a
        if a > 0 and y < 9 - z * .5:
            kaya(dr, dr.cam.scr((x, y, 0)), z * k, seed * 50 + q, q + .22 * a, col)


def ad(dr, s, i, dur=30):
    if 0 <= i < dur:
        text(dr, s, 40, 38, 27, BLACK, w=5)


def cek(K, V, end, name, cam, stops=(), wind=None, bw=None, hits=(), ek=None, once=None, kes=None, slow=()):
    """Tek planlik sahne; kes(t, i, tl, C) kare dondururse o an baska kameradan cizilir. cam(t) -> (x, y, olcek). hits: (t, nokta fn, boy, yon, sarsinti). bw: siyah-beyaz tek kare(ler) (t, n)."""
    C = Cape(K, end, wind)
    tl = Timeline(end)
    for t, n in stops:
        tl.stop(t, n)
    for q in slow:
        tl.slow(*q)
    T = tl.build()
    I = {h[0]: tl.idx(h[0]) for h in hits}
    out = []
    for i, t in enumerate(T):
        f = kes(t, i, tl, C) if kes else None                  # baska kamera: hazir kare
        if f:
            out.append(f)
            continue
        x, y, s = cam(t)
        if bw and 0 <= i - tl.idx(bw[0]) < bw[1]:
            n = i - tl.idx(bw[0])
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[n % 2]
            dr = Draw(Cam((x, y), s), (ink, inv))
            if n % 2 == 0:
                p = next(h for h in hits if h[0] == bw[0])
                dr.rays(dr.cam.scr(p[1](bw[0])), 120, 900, 26, ink, 3 + n, 16)
            dr.foe(V.pose(t))
            dr.hero(K.pose(t), C.at(t))
            out.append(make(dr.items, K_ if inv == BLACK else W_))
            continue
        kick = [0, 0]
        for t_, fn, sz, d, sh in hits:
            q = shake(i - I[t_] - (bw[1] if bw and bw[0] == t_ else 1), sh, 9)
            kick = [kick[0] + q[0], kick[1] + q[1]]
        dr = Draw(Cam((x, y), s, kick=tuple(kick)))
        dr.seg((-2600, 9, 0), (4200, 9, 0), 4, BLACK)
        ad(dr, name, i)
        if once:
            once(dr, t, i, tl)
        dr.foe(V.pose(t))
        dr.hero(K.pose(t), C.at(t))
        if ek:
            ek(dr, t, i, tl)
        for t_, fn, sz, d, sh in hits:
            dr.vurus(fn(t_), i - I[t_] - (bw[1] if bw and bw[0] == t_ else 0), sz, int(t_) + 1, d)
        out.append(make(dr.items))
    return out


def dur(col, x, yaw=0, **kw):
    """Rahat durus."""
    return Fig(col, **dict(dict(x=x, h=97, yaw=yaw, lean=2, chest=6, neck=3, tw=0, pitch=0, air=0, rh=(9, -71, 0), lh=(3, -73, 0),
                                rf=(x - 14, 0, 0), lf=(x + 14, 0, 0)) | (dict(rf=(x + 14, 0, 0), lf=(x - 14, 0, 0)) if yaw else {}), **kw))


def gard(x, **kw):
    """Rakip: sola bakan, gevsek gard."""
    return Fig(DUM, **dict(dict(x=x, h=91, yaw=180, lean=8, chest=8, neck=0, tw=0, pitch=0, air=0, rf=(x + 26, 0, 0), lf=(x - 24, 0, 0),
                                rh=(28, -14, 0), lh=(42, -6, 0), ra=(-6, -86, 0), la=(18, -82, 0)), **kw))


def bitkin(x):
    """Finisher sahnelerinin rakibi: kollari dusuk, govdesi one cokmus."""
    return gard(x, h=88, lean=12, chest=13, neck=10, rh=(18, -48, 0), lh=(28, -42, 0))


def kirp(F, t):
    """Figurun t'den sonraki butun anahtarlarini siler (normal surum finisher sahnesinden buradan ayrilir)."""
    for n in list(F.ch):
        c = F.ch[n]
        if c[-1][0] > t:
            v = F.v(n, t)
            F.ch[n] = [q for q in c if q[0] < t] + [(t, v, "m")]
    F.pins = [(a, min(b, t), *q) for a, b, *q in F.pins if a <= t]


def yay(V, t0, t1, x1, h1, tepe):
    """Balistik ucus: t0'daki yerden (x1, h1)'e, en cok 'tepe' yuksekligine cikarak."""
    x0, h0 = V.v("x", t0), V.v("h", t0)
    A, B = math.sqrt(max(0, tepe - h0)), math.sqrt(max(0, tepe - h1))
    for q in range(1, int(t1 - t0) + 1):
        u = q / (t1 - t0)
        V.k(t0 + q, "l", x=x0 + (x1 - x0) * u, h=tepe - ((A + B) * u - A) ** 2)


def otur(V, t, n, x1=None, duser=False):
    """Rakip (sola bakan) t aninda bulundugu yerden oturur hale gelir: yatiyorsa dogrulur, ayaktaysa kiciustu duser."""
    V.hold(t, "air", "pitch", "x", "h")                      # yoksa ayaklar onceden yerden kalkar
    R = V.pose(t)
    x0, h0, p0 = V.v("x", t), V.v("h", t), V.v("pitch", t)
    x1 = x0 if x1 is None else x1
    son = {"r": x1 - 60, "l": x1 - 90}
    ayak = {s: (R["f" + s][0], -R["f" + s][1]) for s in "rl"}
    for q in range(0, n + 8):
        u = min(1, q / n)
        e = u * u if duser else u * u * (3 - 2 * u)
        a = q - n
        x, p = x0 + (x1 - x0) * (1 - (1 - u) ** 2), p0 + (-24 - p0) * e
        h = h0 + (13 - h0) * (u ** 2.4 if duser else e) + (9 * math.sin(math.pi * a / 5) if duser and 0 < a < 5 else 0)
        c, s_ = math.cos(math.radians(p)), math.sin(math.radians(p))
        kw = {}
        for s in "rl":
            fx = ayak[s][0] + (son[s] - ayak[s][0]) * e
            fy = ayak[s][1] * (1 - e) + (34 * math.sin(math.pi * u) if duser else 0) + (7 * math.sin(math.pi * a / 5) if duser and 0 < a < 5 else 0)
            f, g = x - fx, fy - h
            kw[s + "a"] = (f * c - g * s_, g * c + f * s_, 0)
        V.k(t + q + (.01 if q == 0 else 0), "l", x=x, h=h, pitch=p, air=1, **kw)
    V.hold(t, "lean", "chest", "neck", "rh", "lh")
    V.k(t + n, lean=10, chest=14, neck=22, rh=(-20, -60, 0), lh=(34, -34, 0))
    V.touch(t + n, t + 999, "rh", lambda q: (V.v("x", q) + 36, 1, 0))
    V.k(t + n + 7, neck=22)
    V.k(t + n + 13, neck=0, chest=12)                          # basini kaldirip bakar


def dus(V, t, x, slide=60, h=12, taban=0):
    """Sirtustu yere duser: carpar, bir kez seker, biraz kayar."""
    v = V.k
    v(t, h=h, pitch=taban - 86, x=x, lean=6, chest=8, neck=16, rh=(30, 50, 0), lh=(40, 36, 0), ra=(30, -84, 0), la=(46, -74, 0))
    v(t + 3, h=26, pitch=taban - 94, ra=(36, -80, 0), la=(20, -90, 0))
    v(t + 7, h=10, pitch=taban - 90, lean=2, chest=3, neck=18, rh=(6, 73, 0), lh=(10, -74, 0), ra=(8, -98, 0), la=(26, -84, 0))
    v(t + 13, x=x + slide)
