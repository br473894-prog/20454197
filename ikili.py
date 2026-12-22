"""
MKR + I.G ortak moveset – sade 2B motor (sade.py uzerine): iki dovuscu, tirpan ve mizrak, gri rakip.

MKR siyah ve hep one egik/sinirli; I.G zeytin yesili ve dik gardli. Silah acisi 'sa' DUNYA acisidir
(0 sag, 90 yukari, 180 sol); 'yan' tirpan bicaginin hangi tarafa baktigi (+1: sap saga uzanirken bicak asagi).
"""
from sade import *  # noqa: F401,F403

IGC, IGB, SARGI = (0x64, 0x64, 0x00), (0x80, 0x80, 0x00), (0x7A, 0x4A, 0x2A)


class Er(Fig):
    """silah: None, 't' (tirpan) ya da 'g' (mizrak). Sag el sapta; iki=1 ise sol el de sapta, sl kadar ileride."""

    def __init__(self, col, silah=None, **st):
        self.silah = silah
        super().__init__(col, **dict(dict(sx=20, sy=-40, sa=60, iki=0, sl=34, yan=1, var=1 if silah else 0), **st))

    def kol(self, R, n, p, w):
        F, U, S = R["F"], R["U"], R["S"]
        e = sub(p, R["s" + n])
        pole = add(add(tuple(c * dot(e, U) for c in F), U, -dot(e, F)), S, (1 if n == "r" else -1) * .35 * w * 60)
        R["e" + n], R["h" + n] = ik3(R["s" + n], p, 38, 40, pole)

    def pose(self, t, w=.03):
        R = super().pose(t, w)
        if self.silah and self.v("var", t) > .5:
            a = math.radians(self.v("sa", t))
            d = (math.cos(a), -math.sin(a), 0)
            f = math.cos(math.radians(self.v("yaw", t)))
            self.kol(R, "r", add(R["chest"], (f * self.v("sx", t), -self.v("sy", t), 0)), w)
            k = self.v("iki", t)
            if k > 0:
                self.kol(R, "l", lerp(R["hl"], add(R["hr"], d, self.v("sl", t)), k), w)
            R["sil"] = (R["hr"], d, self.v("yan", t))
        return R

    def uc(self, t, s=118, o=0):
        """Silahin uzerinde bir nokta: sap boyunca s, bicak yonunde o."""
        p, d, y = self.pose(t)["sil"]
        return add(add(p, d, s), (-d[1] * y, d[0] * y, 0), o)


def mkr(x, silah=None, **kw):
    """MKR'nin durusu: one egik, kollar gergin."""
    return Er(BLACK, silah, **dict(dict(x=x, h=94, yaw=0, lean=8, chest=13, neck=-9, tw=0, pitch=0, air=0, rh=(16, -58, 0), lh=(26, -50, 0),
                                        rf=(x - 24, 0, 0), lf=(x + 22, 0, 0), ra=(-6, -90, 0), la=(16, -84, 0)), **kw))


def ig(x, silah=None, yaw=180, **kw):
    """I.G'nin durusu: dik, temiz gard."""
    s = 1 if yaw == 0 else -1
    return Er(IGC, silah, **dict(dict(x=x, h=92, yaw=yaw, lean=5, chest=6, neck=0, tw=0, pitch=0, air=0, rh=(26, -14, 0), lh=(42, -4, 0),
                                      rf=(x - s * 24, 0, 0), lf=(x + s * 24, 0, 0), ra=(-6, -90, 0), la=(16, -84, 0)), **kw))


POZ = ("x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")


def yuzustu(V, t, x, slide=-80):
    """Yuzustu iner, karninin ustunde kayar, basini kaldirip birakir."""
    v = V.k
    v(t, "l", x=x, h=14)
    v(t, pitch=84, lean=-6, chest=-8, neck=-22, rh=(12, 70, 0), lh=(24, 64, 0), ra=(-34, -88, 0), la=(-46, -80, 0))
    v(t + 3, h=22, pitch=98, ra=(-58, -70, 0), la=(-40, -82, 0))
    v(t + 8, h=9, pitch=90, lean=0, chest=0, neck=-8, rh=(3, 77, 0), lh=(6, 74, 0), ra=(-2, -99, 0), la=(-8, -98, 0))
    v(t + 14, x=x + slide)
    V.hold(t + 20, "neck", "chest", "lean")
    v(t + 27, neck=-48, chest=-14)
    v(t + 32, neck=-46, chest=-13)
    v(t + 37, neck=-4, chest=0)


class Cizim(Draw):
    def yol(self, P, W_, col):
        """Kalinligi degisen kirik cizgi (dunya noktalari)."""
        for q in range(len(P) - 1):
            self.seg(P[q], P[q + 1], W_[q], col, wb=W_[q + 1], parts=3)

    def silah(self, tur, p, d, yan=1.0):
        m = self.mono
        n = (-d[1] * yan, d[0] * yan, 0)
        P = lambda s, o=0: add(add(p, d, s), n, o)
        if tur == "t":
            c = m[0] if m else BLACK
            self.seg(P(-60), P(118), 6, c)
            self.seg(P(-60), P(-78), 9, c, wb=1, parts=3)
            self.seg(P(-8), P(36), 7.5, m[0] if m else SARGI)
            self.yol([P(120, -16), P(126, 8), P(124, 36), P(113, 63), P(95, 87), P(70, 106)], (16, 30, 29, 22, 13, 2), c)
            h = P(116, 2)
            self.seg(h, add(h, (.01, 0, 0)), 17, m[1] if m else WHITE)
            self.seg(h, add(h, (.01, 0, 0)), 7, c)
        else:
            c = m[0] if m else IGB
            self.seg(P(-84), P(64), 5.5, c)
            self.yol([P(60, 2), P(74, 5), P(96, 6), P(118, 4), P(138, -3)], (8, 18, 19, 13, 2), c)
            self.yol([P(68, -4), P(86, -8), P(104, -10)], (8, 7, 1), c)

    def er(self, F, t):
        R = F.pose(t)
        c = self.mono[0] if self.mono else F.col
        self.govde(R, c)
        if "sil" in R:
            self.silah(F.silah, *R["sil"])
            for n in "rl" if F.v("iki", t) > .5 else "r":
                self.seg(R["s" + n], R["e" + n], 14, c)
                self.seg(R["e" + n], R["h" + n], 14, c)

    def savur(self, c, r, a0, a1, yas, w=16, col=BLACK, n=14):
        """Silah savrulus izi: uca dogru kalinlasan, 4 karede incelen tek firca yayi. Acilar dunya derecesi."""
        if not 0 <= yas < 4:
            return
        k = (1, .7, .4, .18)[int(yas)]
        b0 = a0 + (a1 - a0) * (0, .25, .5, .7)[int(yas)]
        q = lambda u: add(c, (r * math.cos(math.radians(b0 + (a1 - b0) * u)), -r * math.sin(math.radians(b0 + (a1 - b0) * u)), 0))
        for i in range(n):
            self.seg(q(i / n), q((i + 1) / n), max(.8, w * k * (i / n) ** .8), col, wb=max(.8, w * k * ((i + 1) / n) ** .8 * (1 if i < n - 1 else .2)), parts=1)


def sahne(F, end, name, cam, stops=(), bw=None, hits=(), ek=None, once=None, ciz=None, slow=(), kes=None):
    """cek()'in cok kisilik hali. F: arkadan one cizim sirasi. ciz(dr, t): figurleri kendisi cizer. bw=(t, n) siyah-beyaz kareler."""
    tl = Timeline(end)
    for t, n in stops:
        tl.stop(t, n)
    for q in slow:
        tl.slow(*q)
    T = tl.build()
    I = {h[0]: tl.idx(h[0]) for h in hits}
    figur = ciz or (lambda dr, t: [dr.er(f, t) for f in F])
    out = []
    for i, t in enumerate(T):
        f = kes(t, i, tl) if kes else None
        if f:
            out.append(f)
            continue
        x, y, s = cam(t)
        if bw and 0 <= i - tl.idx(bw[0]) < bw[1]:
            n = i - tl.idx(bw[0])
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[n % 2]
            dr = Cizim(Cam((x, y), s), (ink, inv))
            p = next(h for h in hits if h[0] == bw[0])
            dr.rays(dr.cam.scr(p[1](bw[0])), 110, 900, 28, ink, 3 + n, 16)
            figur(dr, t)
            out.append(make(dr.items, K_ if inv == BLACK else W_))
            continue
        kick = [0, 0]
        for t_, fn, sz, d, sh in hits:
            q = shake(i - I[t_] - (bw[1] if bw and bw[0] == t_ else 1), sh, 9)
            kick = [kick[0] + q[0], kick[1] + q[1]]
        dr = Cizim(Cam((x, y), s, kick=tuple(kick)))
        dr.seg((-3200, 9, 0), (4200, 9, 0), 4, BLACK)
        ad(dr, name, i, 22)
        if once:
            once(dr, t, i, tl)
        figur(dr, t)
        if ek:
            ek(dr, t, i, tl)
        for t_, fn, sz, d, sh in hits:
            if sz > 1:
                dr.vurus(fn(t_), i - I[t_] - (bw[1] if bw and bw[0] == t_ else 0), sz, int(t_) + 1, d)
        out.append(make(dr.items))
    return out
