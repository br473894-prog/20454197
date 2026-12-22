"""
KJ moveset rework – motor: 3B iskelet, kamera, cizim, efekt.

Dunya: x saga, y asagi (zemin 0), z izleyiciden uzaga. Olculer Pivot'un cop adami (kol 38+40, bacak 50+50, kafa 40).
Fig  : kanallar anahtarlanir (D.curve). Govde duzleminde aci; eller gogse gore (ileri, yukari, saga);
       ayaklar yerde dunya noktasi, havada kalcaya gore. Dirsek ve diz her zaman insan yonunde bukulur.
touch: bir el/ayak belli karelerde hedefe TAM oturur (kovalama yok).
Zaman: sahne "hikaye zamani"nda yazilir; tutus (hit-stop) ve agir cekim cikti karelerine burada cevrilir.
"""
import math
import random

from deneme import curve
from deneme_seri import add, cross, dot, ik3, lerp, norm, smooth, sub
from pivot_format import Frame, Instance

W, H = 854, 480
KJ_RED, BLACK, WHITE = (0xD6, 0x1C, 0x1C), (0, 0, 0), (255, 255, 255)
BG_WHITE, BG_BLACK = 0, 7
FPS = 24
EFFECT = 2                                                     # kullanicinin "Effect" figuru: tek cizgi, 48 px, 21 kalin


def shade(col, k):
    """k 0 yakin, 1 uzak: uzaktaki kol/bacak bir ton ayrilir (ayni renkte uzuvlar okunsun)."""
    far = (0x3A, 0x3A, 0x42) if sum(col) < 60 else tuple(int(c * .66) for c in col)
    return tuple(int(a + (b - a) * k) for a, b in zip(col, far))


# ------------------------------------------------------------------ iskelet
VEC = {"rh": "fus", "lh": "fus", "rf": "xyz", "lf": "xyz", "ra": "fus", "la": "fus"}       # ra/la: havadaki ayak (kalcaya gore)
REST = dict(x=0, h=97, z=0, yaw=0, pitch=0, lean=4, chest=6, neck=4, tw=0, air=0, rh=(5, -72, 0), lh=(2, -73, 0),
            ra=(6, -92, 0), la=(-10, -90, 0))


class Fig:
    def __init__(self, col, **st):
        self.col, self.ch, self.pins = col, {}, []
        q = dict(REST, **st)
        q.setdefault("rf", (q["x"] - 15, 0, 0))
        q.setdefault("lf", (q["x"] + 16, 0, 0))
        self.k(0, **q)

    def k(self, t, kind="m", **kw):
        for n, v in kw.items():
            if n in VEC:
                for a, b in zip(VEC[n], v):
                    self.k(t, kind, **{n + "_" + a: b})
                continue
            self.ch[n] = sorted([q for q in self.ch.get(n, []) if q[0] != t] + [(t, float(v), kind)])

    def hold(self, t, *names):
        """Kanallari t anindaki degerinde sabitle (o ana kadar durur)."""
        for n in names or list(self.ch):
            for m in ([n + "_" + a for a in VEC[n]] if n in VEC else [n]):
                self.k(t, **{m: self.ch[m][-1][1] if self.ch[m][-1][0] <= t else self.v(m, t)})

    def v(self, n, t):
        return curve(self.ch[n], t)

    def vec(self, n, t):
        return tuple(self.v(n + "_" + a, t) for a in VEC[n])

    def step(self, foot, t0, t1, x, lift=9, z=0.0):
        p = self.vec(foot, t0)
        self.k(t0, **{foot: p})
        self.k((t0 + t1) / 2, **{foot: (p[0] + (x - p[0]) * .55, -lift, (p[2] + z) / 2)})
        self.k(t1, **{foot: (x, 0, z)})

    def touch(self, t0, t1, limb, fn, ease=1.6):
        """limb rh/lh/rf/lf; fn(t) -> dunya noktasi. t0'da tam deger, t1'e kadar kalir, sonra ease karede birakir."""
        self.pins.append((t0, t1, limb, fn, ease))

    def above(self, t0, t1):
        """Yuvarlanma / yatma: hicbir parca yerin altina girmesin diye kalcayi kare kare yukselt."""
        ts = range(int(t0), int(t1) + 1)
        fix = []
        for t in ts:
            R = self.pose(t)
            low = max(R[j][1] + (19 if j == "head" else 7) for j in ("head", "hip", "chest", "er", "el", "hr", "hl", "kr", "kl", "fr", "fl"))
            fix.append((t, self.v("h", t) + max(0.0, low - 7)))
        for t, h in fix:
            self.k(t, "l", h=h)

    def pose(self, t, w=0.03):
        """w: omuz/kalca genisligi (2B'de ~0, 3B cekimde 1)."""
        v = lambda n: self.v(n, t)
        y, p = math.radians(v("yaw")), math.radians(v("pitch"))
        F0, U0, S = (math.cos(y), 0, math.sin(y)), (0, -1, 0), (math.sin(y), 0, -math.cos(y))
        U = add(tuple(c * math.cos(p) for c in U0), F0, math.sin(p))
        F = add(tuple(c * math.cos(p) for c in F0), U0, -math.sin(p))
        at = lambda o, q, k=1.0: add(add(add(o, F, q[0]), U, q[1]), S, q[2] * k)
        R = {"F": F, "U": U, "S": S, "hip": (v("x"), -v("h"), v("z"))}
        a, o = 0.0, R["hip"]
        for n, j, l in (("lean", "belly", 32), ("chest", "chest", 32), ("neck", "head", 23)):
            a += math.radians(v(n))
            o = R[j] = add(add(o, U, l * math.cos(a)), F, l * math.sin(a))
        tw = math.radians(v("tw"))
        air = v("air")
        for n, sg in (("r", 1), ("l", -1)):
            sh = add(S, F, 0)
            side = tuple(sh[i] * math.cos(tw) * sg + F[i] * math.sin(tw) * sg * w for i in range(3))
            R["s" + n] = add(R["chest"], (side[0] * 12, side[1] * 12, side[2] * 12), w)
            R["p" + n] = add(R["hip"], S, sg * 7 * w)
            hd = at(R["chest"], self.vec(n + "h", t), 1.0 if w > .5 else w)
            ft = lerp(self.vec(n + "f", t), at(R["hip"], self.vec(n + "a", t), 1.0 if w > .5 else w), air)
            if air < .5:
                ft = add(ft, S, sg * 6 * w)
            R["h" + n], R["f" + n] = hd, ft
        for t0, t1, limb, fn, ease in self.pins:
            k = smooth(t0 - 1.8, t0, t) * (1 - smooth(t1, t1 + ease, t))
            if k > 0:
                key = limb[1] + limb[0]
                R[key] = lerp(R[key], fn(t), k)
        for n, sg in (("r", 1), ("l", -1)):
            e = sub(R["h" + n], R["s" + n])
            pole = add(add(tuple(c * dot(e, U) for c in F), U, -dot(e, F)), S, sg * .35 * w * 60)
            R["e" + n], R["h" + n] = ik3(R["s" + n], R["h" + n], 38, 40, pole)
            e = sub(R["f" + n], R["p" + n])
            pole = add(add(tuple(c * -dot(e, U) for c in F), U, dot(e, F)), S, sg * .2 * w * 60)
            R["k" + n], R["f" + n] = ik3(R["p" + n], R["f" + n], 50, 50, pole)
        return R


def face_pt(fig, side, t, out=25.0, dy=0.0):
    """Kafanin 'side' (+1 saga, -1 sola) yanindaki temas noktasi."""
    h = fig.pose(t)["head"]
    return (h[0] + side * out, h[1] + dy, h[2])


def belly_pt(fig, side, t, out=12.0, dy=0.0):
    b = fig.pose(t)["belly"]
    return (b[0] + side * out, b[1] + dy, b[2])


# ------------------------------------------------------------------ kamera
class Cam:
    def __init__(self, T, scale=1.0, az=0.0, el=0.0, dist=6000.0, roll=0.0, kick=(0, 0)):
        a, e = math.radians(az), math.radians(el)
        T = tuple(T) + (0.0,) * (3 - len(T))
        self.C = add(T, (math.sin(a) * math.cos(e), -math.sin(e), -math.cos(a) * math.cos(e)), dist)
        self.f, self.roll, self.kick = dist * scale, math.radians(roll), kick
        self.n = norm(sub(T, self.C))
        self.r = norm(cross((0, 1, 0), self.n))
        self.d = cross(self.n, self.r)
        self.persp = dist < 3000

    def view(self, p):
        v = sub(p, self.C)
        return (dot(v, self.r), dot(v, self.d), dot(v, self.n))

    def proj(self, v):
        x, y = self.f * v[0] / v[2], self.f * v[1] / v[2]
        c, q = math.cos(self.roll), math.sin(self.roll)
        return (W / 2 + self.kick[0] + c * x - q * y, H / 2 + self.kick[1] + q * x + c * y)

    def scr(self, p):
        return self.proj(self.view(tuple(p) + (0.0,) * (3 - len(p))))


def shake(age, amp, n=7):
    """Vurustan SONRA: yon degistirerek sonen itme."""
    if not 0 <= age < n:
        return (0, 0)
    a = amp * math.exp(-age / 1.9) * (-1) ** int(age)
    return (a, -.6 * a)


# ------------------------------------------------------------------ cizim
class Draw:
    NEAR = 16.0
    rimcol = WHITE

    def __init__(self, cam, mono=None):
        """mono: (murekkep, zemin): iki renkli impact frame; her sey murekkep, ayirici konturlar zemin rengi."""
        self.cam, self.items, self.id, self.mono = cam, [], 90000, mono

    def flat(self, P, Q, w, col, tr=0):
        self.id += 1
        k = max(w / 21.0, .015)
        self.items.append(Instance(self.id, EFFECT, [math.atan2(Q[1] - P[1], Q[0] - P[0])], P[0], P[1], k, bytes(col) + b"\xff", int(tr),
                                   lengths=[max(math.dist(P, Q), .4) / k]))

    def seg(self, a, b, w, col, wb=None, parts=1, rim=0.0):
        A, B, N = self.cam.view(a), self.cam.view(b), self.NEAR
        if A[2] < N and B[2] < N:
            return
        if A[2] < N:
            A = lerp(B, A, (B[2] - N) / (B[2] - A[2]))
        if B[2] < N:
            B = lerp(A, B, (A[2] - N) / (A[2] - B[2]))
        wb = w if wb is None else wb
        n = max(parts, min(12, int(math.ceil(abs(w / A[2] - wb / B[2]) * self.cam.f / 2)))) if parts > 1 or self.cam.persp else 1
        for i in range(n):
            p, q = lerp(A, B, i / n), lerp(A, B, (i + 1) / n)
            P, Q = self.cam.proj(p), self.cam.proj(q)
            ww = (w + (wb - w) * (i + .5) / n) * self.cam.f / ((p[2] + q[2]) / 2)
            if max(P[0], Q[0]) < -300 or min(P[0], Q[0]) > W + 300 or max(P[1], Q[1]) < -300 or min(P[1], Q[1]) > H + 300:
                continue
            self.flat(P, Q, min(ww, 700) + rim, col)

    def fig(self, R, col, rim=0.0, hot=None):
        """Uzuvlar kameraya uzakliga gore siralanir. hot: (ic renk, dis renk, tasma) parlayan bacaklar. rim > 0: figurun cevresine beyaz ince kontur (3B / impact)."""
        cam, m = self.cam, self.mono
        rc = m[1] if m else self.rimcol
        if m:
            col, rim = m[0], max(rim, 5.0)
        z = lambda *q: sum(cam.view(p)[2] for p in q) / len(q)
        sd = cam.view(add(R["chest"], R["S"], 10))[2] - cam.view(R["chest"])[2]
        G = []

        def limb(pts, c, wd):
            for r, cc in ((rim, rc), (0, c)) if rim else ((0, c),):
                for a, b in zip(pts, pts[1:]):
                    self.seg(a, b, wd, cc, rim=r)
        for n, sg in (("r", 1), ("l", -1)):
            k = 0 if m else .5 + .5 * math.tanh(sg * sd * .45)
            c = shade(col, k)
            G.append((z(R["e" + n], R["h" + n]) + sg * sd * .02, lambda n=n, c=c: limb((R["s" + n], R["e" + n], R["h" + n]), c, 14)))
            leg = (R["p" + n], R["k" + n], R["f" + n])
            G.append((z(R["k" + n], R["f" + n]) + sg * sd * .02, lambda leg=leg, c=c: limb(leg, c, 14)))
            if hot and not m:
                def glow(leg=leg):
                    for cc, e in ((hot[1], hot[2]), (hot[0], 1.0)):
                        self.seg(leg[1], leg[2], 14, cc, rim=e)
                        self.seg(lerp(leg[0], leg[1], .35), leg[1], 10 if e > 1 else 6, cc, wb=14, parts=4, rim=e)
                G[-1] = (G[-1][0], glow)

        def torso():
            limb((R["hip"], R["belly"], R["chest"], lerp(R["chest"], R["head"], .7)), col, 14)
            if cam.persp:
                limb((R["sr"], R["sl"]), col, 14)
                limb((R["pr"], R["pl"]), col, 14)

        def head():
            e = add(R["head"], (.01, 0, 0))
            if rim:
                self.seg(R["head"], e, 40, rc, rim=rim)
            self.seg(R["head"], e, 40, col)
        G.append((z(R["hip"], R["chest"]), torso))
        G.append((min(z(R["head"]), z(R["hip"], R["chest"])) - .1, head))              # boyun hep basin altinda kalir
        for _, fn in sorted(G, key=lambda q: -q[0]):
            fn()

    # ---- efektler
    def needle(self, p, q, w, col, n=8, tip=1.0, fat=.5):
        """Iki ucu sivri firca darbesi (ekran). fat: en kalin yeri."""
        for i in range(n):
            a, b, u = i / n, (i + 1) / n, (i + .5) / n
            k = math.sin(math.pi * (u ** (math.log(.5) / math.log(fat)))) ** .8
            self.flat(lerp((*p, 0), (*q, 0), a)[:2], lerp((*p, 0), (*q, 0), b)[:2], max(tip, w * k), col)

    def tail(self, pts, w, col, parts=4):
        """Uzvun izledigi yol boyunca incelen DOLU kuyruk (pts eskiden yeniye, dunya)."""
        n = len(pts) - 1
        for i in range(n):
            self.seg(pts[i], pts[i + 1], max(1.0, w * (i / n) ** 1.3), col, wb=max(1.0, w * ((i + 1) / n) ** 1.3), parts=parts)

    def burst(self, p, age, size, seed, col=KJ_RED, core=WHITE, d=None):
        """Darbe: duzensiz, sivri darbeler disa kacar, 4 karede biter. d: yon (rad) verilirse o yone yogun."""
        if not 0 <= age < 4:
            return
        r, c = random.Random(seed), self.cam.scr(p)
        s = size * self.cam.f / self.cam.view(tuple(p) + (0.0,) * (3 - len(p)))[2]
        n = 11
        for i in range(n):
            a = math.tau * (i + r.uniform(-.4, .4)) / n if d is None or i % 3 == 0 else r.gauss(d, .65)
            L = s * r.uniform(.5, 1.35)
            f0, f1 = ((.12, .75), (.4, 1.15), (.8, 1.35), (1.15, 1.45))[int(age)]
            w = s * r.uniform(.10, .2) * (1, .8, .5, .25)[int(age)]
            P, Q = [(c[0] + L * f * math.cos(a), c[1] + L * f * math.sin(a)) for f in (f0, f1)]
            self.needle(P, Q, w, col if i % 3 else BLACK, 5, 1.0, .4)
        if age < 1 and core:
            for i in range(5):
                a, L = r.uniform(0, math.tau), s * r.uniform(.25, .5)
                self.needle((c[0] - L * math.cos(a), c[1] - L * math.sin(a)), (c[0] + L * math.cos(a), c[1] + L * math.sin(a)), s * .16, core, 4)

    def ring(self, p, rad, w, col, ax=(1, 0, 0), up=(0, 1, 0), a0=0.0, a1=math.tau, n=26, seed=0):
        """Kalinligi degisen firca halkasi; ax/up duzlemi."""
        r = random.Random(seed)
        ph = r.uniform(0, 6)
        q = lambda a: add(add(p, ax, rad * math.cos(a)), up, rad * math.sin(a))
        for i in range(n):
            u, v = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
            k = .35 + .65 * abs(math.sin(u * 1.5 + ph))
            self.seg(q(u), q(v), max(.8, w * k), col)

    def scuff(self, x, seed, n=4, d=1, z=0.0, size=1.0, col=(0x70, 0x70, 0x74)):
        """Ayak dibinde yerden kopan kisa kalem cizgileri; d: savruldugu yon."""
        r = random.Random(seed)
        for _ in range(n):
            a, L = r.uniform(.1, .7), r.uniform(9, 30) * size
            x0 = x + d * r.uniform(2, 26) * size
            self.seg((x0, 5, z), (x0 + d * L * math.cos(a), 5 - L * math.sin(a), z), 3.0, col, wb=.8, parts=3)

    def lines(self, seed, n, col, y0=0, y1=H, w=5, d=1, gap=None):
        """Yatay hiz cizgileri (ekran). gap: (y, yaricap) bos birakilacak serit."""
        r = random.Random(seed)
        for _ in range(n):
            y = r.uniform(y0, y1)
            if gap and abs(y - gap[0]) < gap[1]:
                continue
            L, x = r.uniform(150, 620), r.uniform(-200, W)
            self.needle((x, y), (x + L * d, y + r.uniform(-2, 2)), r.uniform(.3, 1) * w, col, 5, .8, .7 if d > 0 else .3)

    def rays(self, c, r0, r1, n, col, seed, w=10):
        """Merkeze odaklanan manga cizgileri: disi kalin, iceri dogru sivri."""
        r = random.Random(seed)
        for i in range(n):
            a = math.tau * (i + r.uniform(-.45, .45)) / n
            f, k = r0 * r.uniform(.85, 1.5), r.uniform(.3, 1.2) * w
            P, Q = (c[0] + f * math.cos(a), c[1] + f * .75 * math.sin(a)), (c[0] + r1 * math.cos(a), c[1] + r1 * math.sin(a))
            for j in range(5):
                A, B = lerp((*P, 0), (*Q, 0), j / 5), lerp((*P, 0), (*Q, 0), (j + 1) / 5)
                self.flat(A[:2], B[:2], max(1, k * (j + .6) / 5), col)


def aura(dr, R, f, g, cols, size=1.0, seed=3, n=26):
    """Alev aura: govdenin cevresinde DOLU koyu bir kutle, ondan yukari kopan kivrik diller. f: kare (iki karede bir degisir), g: 0..1."""
    if g <= .02:
        return
    J = [("hip", "chest"), ("chest", "head"), ("pr", "kr"), ("kr", "fr"), ("pl", "kl"), ("kl", "fl"), ("sr", "er"), ("er", "hr"), ("sl", "el"), ("el", "hl"), ("head", "head")]
    k = dr.cam.f / dr.cam.view(R["belly"])[2]
    for m, (col, fat, L0) in enumerate(((cols[0], 42, 120), (cols[1], 22, 74))):
        fat, L0 = fat * size * g, L0 * size * g
        for a, b in J:
            d = 40 if b == "head" else 14
            dr.seg(R[a], add(R[b], (.01, 0, 0)), d + fat * (.75 if b in ("fr", "fl") else 1), col, wb=d + fat * (.2 if b in ("fr", "fl") else .55 if b[0] == "h" and b != "head" else .75 if b[0] == "k" else 1), parts=5)
        r = random.Random(seed + m)
        for q in range(n):
            a, b = J[r.randrange(len(J))]
            u, off, sp, wob, side = r.random(), r.random(), r.uniform(.09, .15), r.uniform(0, 6), r.uniform(-1, 1)
            ph = (f // 2 * 2 * sp + off) % 1.0
            p = dr.cam.scr(lerp(R[a], R[b], u))
            x, y = p[0] + side * (12 + fat * .45) * k, p[1] - ph * L0 * .55 * k
            L, w = L0 * k * (.45 + .75 * math.sin(math.pi * ph)), fat * k * .75 * math.sin(math.pi * min(1, ph * .8 + .2))
            if w < 6 * k or g < .3:                                   # sonerken kil gibi cizgi kalmasin
                continue
            P = [(x + 9 * k * math.sin(wob + j * 1.1 + ph * 5) * j / 3, y - L * j / 5) for j in range(6)]
            for j in range(5):
                dr.flat(P[j], P[j + 1], max(1, w * (1 - (j + .4) / 5) ** .9), col)


def ground(dr, x0=-1500, x1=1500, col=(0xB4, 0xB4, 0xB8)):
    dr.seg((x0, 8.5, 0), (x1, 8.5, 0), 3, col)


# ------------------------------------------------------------------ firca yazi (yazi tipi gerektirmez, cizgilerden)
FONT = {  # 4 x 6 izgara, cizgiler nokta dizisi
    "A": ("06 20 46", "14 34"), "B": ("00 06 36 45 44 33 03", "33 42 41 30 00"), "C": ("41 30 10 01 05 16 36 45",), "D": ("00 06 26 44 42 20 00",),
    "E": ("40 00 06 46", "03 33"), "F": ("40 00 06", "03 33"), "G": ("41 30 10 01 05 16 36 45 43 23",), "H": ("00 06", "40 46", "03 43"),
    "I": ("20 26",), "J": ("40 45 36 16 05",), "K": ("00 06", "40 03 46"), "L": ("00 06 46",), "M": ("06 00 23 40 46",), "N": ("06 00 46 40",),
    "O": ("10 01 05 16 36 45 41 30 10",), "P": ("06 00 30 41 42 33 03",), "Q": ("10 01 05 16 36 45 41 30 10", "24 47"),
    "R": ("06 00 30 41 42 33 03", "23 46"), "S": ("41 30 10 01 02 13 33 44 45 36 16 05",), "T": ("00 40", "20 26"), "U": ("00 05 16 36 45 40",),
    "V": ("00 26 40",), "W": ("00 16 23 36 40",), "X": ("00 46", "40 06"), "Y": ("00 23 40", "23 26"), "Z": ("00 40 06 46",),
    "0": ("10 01 05 16 36 45 41 30 10",), "1": ("01 20 26",), "2": ("01 10 30 41 42 06 46",), "3": ("00 40 23 44 45 36 16 05",),
    "4": ("36 30 04 44",), "5": ("40 00 03 33 44 45 36 06",), "-": ("13 33",), " ": (), "!": ("20 24", "26 26"), ".": ("16 16",), "'": ("20 11.5",)}


def _pts(s):
    out = []
    for tok in s.split():
        if "." in tok:                                          # '13.6' -> x 1, y 3.6
            out.append((float(tok[0]), float(tok[1:])))
        else:
            out.append((float(tok[0]), float(tok[1:])))
    return out


def text_w(s, size):
    return len(s) * size * .92


def text(dr, s, x, y, size, col, w=None, slant=-.22, reveal=1.0, shadow=None):
    """Firca harf: her cizgi basta kalin, uca dogru incelir. reveal 0..1 soldan saga yazilir."""
    w = w or size * .2
    u = size / 6.0
    n = len(s)
    for off, cc in ((shadow[0], shadow[1]), ((0, 0), col)) if shadow else (((0, 0), col),):
        for i, chh in enumerate(s):
            if i >= n * reveal:
                break
            ox = x + i * size * .92
            for st in FONT[chh]:
                P = [(ox + (px + (6 - py) * -slant * 1.0) * u * .98 + off[0], y + py * u + off[1]) for px, py in _pts(st)]
                m = len(P) - 1
                if m == 0:
                    dr.flat(P[0], P[0], w * 1.1, cc)
                for j in range(m):
                    dr.flat(P[j], P[j + 1], w * (1.12 - .5 * j / max(m, 2)), cc)


def title(dr, s, age, dur, col=KJ_RED, size=46, y=44):
    """Hareket adi: 5 karede yazilir, altindan firca cizgisi gecer, sonunda cizgiyle birlikte sola silinir."""
    if not 0 <= age < dur:
        return
    x = 46
    out = max(0, age - (dur - 5)) / 5.0
    dx = -900 * out ** 2
    text(dr, s, x + dx, y, size, col, reveal=min(1.0, (age + 1) / 5.0), shadow=((4, 4), BLACK))
    L = text_w(s, size) * min(1.0, max(0, age - 1) / 5.0)
    if L > 0:
        dr.needle((x - 14 + dx, y + size + 17), (x + 20 + L + dx, y + size + 11), 9, BLACK, 9, 1, .3)


# ------------------------------------------------------------------ zaman
class Timeline:
    """Hikaye zamani -> cikti kareleri. stop(t, n): t aninda n kare tutus. slow(a, b, k): a..b arasi k kat yavas."""

    def __init__(self, end):
        self.end, self.stops, self.slows = end, {}, []

    def stop(self, t, n):
        self.stops[t] = n

    def slow(self, a, b, k):
        self.slows.append((a, b, k))

    def build(self):
        T, t = [], 0.0
        while t <= self.end + 1e-6:
            T.append(t)
            q = round(t, 4)
            if q in self.stops:
                T += [t] * self.stops[q]
            k = next((k for a, b, k in self.slows if a - 1e-6 <= t < b - 1e-6), 1)
            t = round(t + 1.0 / k, 4)
        self.T = T
        return T

    def idx(self, t):
        return next(i for i, q in enumerate(self.T) if q >= t - 1e-6)


def make(items, bg=BG_WHITE):
    return Frame(items, tween=1, background=bg, camera=None)
