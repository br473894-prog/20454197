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
        if math.dist(L[-1], Q[-1]) > 34 * k:                   # iki kisa kumas kivrimi
            for j, i0 in ((3, 4), (6, 5)):
                for i in range(i0, N - 1):
                    self.flat(at(i, j), at(i + 1, j), max(1.4, 2.2 * k), oc)

    def hero3(self, R, C=None, rim=3.0, col=BLACK):
        bk = dot(R["F"], self.cam.n) > .15                     # kamera sirtini goruyor: pelerin ustte
        if C is not None and not bk:
            self.cape3(C)
        self.rimcol = WHITE
        self.fig(R, col, rim)
        if C is not None and bk:
            self.cape3(C)
            c = self.mono[0] if self.mono else col
            self.seg(R["head"], add(R["head"], (.01, 0, 0)), 40, self.mono[1] if self.mono else WHITE, rim=rim)
            self.seg(R["head"], add(R["head"], (.01, 0, 0)), 40, c)

    def foe3(self, R, rim=3.0, col=DUM):
        self.rimcol = WHITE
        self.fig(R, col, rim)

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
        k = self.mono[0] if self.mono else col
        rc = self.mono[1] if self.mono else WHITE
        for _, s, p, ph in sorted(L, key=lambda q: -q[0]):
            self.seg(s, p, w, rc, rim=3.0, parts=2)
            self.seg(s, p, w, k, parts=2)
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


def dus(V, t, x, slide=60, h=12):
    """Sirtustu yere duser: carpar, bir kez seker, biraz kayar."""
    v = V.k
    v(t, h=h, pitch=-86, x=x, lean=6, chest=8, neck=16, rh=(30, 50, 0), lh=(40, 36, 0), ra=(30, -84, 0), la=(46, -74, 0))
    v(t + 3, h=26, pitch=-94, ra=(36, -80, 0), la=(20, -90, 0))
    v(t + 7, h=10, pitch=-90, lean=2, chest=3, neck=18, rh=(6, 73, 0), lh=(10, -74, 0), ra=(8, -98, 0), la=(26, -84, 0))
    v(t + 13, x=x + slide)
