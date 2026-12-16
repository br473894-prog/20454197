"""
Kare kare dovus animasyonu icin iskelet (rig) ve anahtar kare sistemi.

Her karakter icin anahtar kareler verilir; aradaki kareler burada hesaplanir ve
Pivot'a her kare ayri (tween = 1) yazilir.

Bir anahtar karede verilebilenler (verilmeyen deger bir onceki anahtardan kalir):
    x, h      kalca konumu: x dunya koordinati, h zeminden yukseklik (piksel)
    face      +1 saga, -1 sola bakar (anahtar karesinde aninda degisir)
    lean      govde egimi (derece, + = one dogru); -360 geriye tam takla
    chest     ust govdenin alt govdeye gore egimi
    neck      boyun/kafa (ust govdeye gore)
    ba, fa    arka / on kol
    bl, fl    arka / on bacak
    ease      onceki anahtardan buna gecis: 'io', 'i', 'o', 'o3', 'lin', 'step'
    arc       kalcaya eklenen yay yuksekligi (ziplama)
    slide     True: ayaklar kaldirilmadan kayar
    color, tr renk ve saydamlik (impact kareleri icin)
    <uzuv>_hint   dirsek/diz yonu (one bakan uzayda vektor)
    <uzuv>_hold   kol hedefi konumdan ara degerlensin (tutma)
    <uzuv>_delay  uzuv gecise gec baslar (0..1): bindirmeli hareket

Uzuv degerleri:
    (a, b)              FK: ust uzuv mutlak acisi, alt uzuv bagil acisi (one bakan uzayda derece;
                        0 = ileri, 90 = asagi, -90 = yukari)
    Tr(a, b)            FK ama ust uzuv govdeye gore (takla, yerde yuvarlanma)
    P(x, y)             dunya noktasina IK
    Rel(dx, dy)         uzuv kokune gore (omuz / kalca) one bakan uzayda nokta, IK
    Foot(x)             zemindeki nokta (ayak basar)
    Ref(aktor, nokta, dx, dy)   baska karakterin o karedeki bir noktasi; dx onun one bakan yonunde
Konum ile verilen bacaklar arada konumdan ara degerlenir (ayak kaymaz); kollar
acidan (dogal yaylar), _hold=True ise konumdan.
"""
import math
from dataclasses import dataclass, field
from typing import Optional

from clash import FIG, TYPE, GROUND_Y, col, NOCOL
from pivot_format import Instance

G = GROUND_Y
SCALE = 1.2
L_TORSO = (32 * SCALE, 32 * SCALE)
L_NECK = 33 * SCALE
L_ARM = (38 * SCALE, 40 * SCALE)
L_LEG = (50 * SCALE, 50 * SCALE)
HEAD_R = 24.0            # kafanin dis yaricapi (cizgi kalinligi dahil)
BODY_POINTS = ("hip", "belly", "chest", "neck", "head")


@dataclass
class P:
    x: float
    y: float


@dataclass
class Rel:
    dx: float
    dy: float


@dataclass
class Tr:
    a: float
    b: float


def Foot(x):
    return P(x, G)


@dataclass
class Ref:
    actor: str
    point: str
    dx: float = 0.0
    dy: float = 0.0


@dataclass
class Limb:
    mode: str                 # 'fk' | 'pos'
    fk: tuple                 # (ust mutlak, alt bagil) derece
    pos: tuple                # dunya ucu
    hint: tuple
    hold: bool = False
    trel: Optional[tuple] = None   # govdeye gore FK ise bagil degerler


BODY = ("x", "h", "face", "lean", "chest", "neck")


@dataclass
class Key:
    f: int
    x: float = 0.0
    h: float = 110.0
    face: int = 1
    lean: float = 0.0
    chest: float = 0.0
    neck: float = 0.0
    ease: str = "io"
    arc: float = 0.0
    slide: bool = False
    lift: float = 26.0
    color: Optional[tuple] = None
    tr: int = 0
    limbs: dict = field(default_factory=dict)
    delay: dict = field(default_factory=dict)
    lease: dict = field(default_factory=dict)


EASE = {
    "io": lambda t: t * t * (3 - 2 * t),
    "i": lambda t: t * t,
    "i3": lambda t: t * t * t,
    "o": lambda t: 1 - (1 - t) ** 2,
    "o3": lambda t: 1 - (1 - t) ** 3,
    "lin": lambda t: t,
    "step": lambda t: 0.0 if t < 1 else 1.0,
}

ARM_HINT = (-0.35, 1.0)
LEG_HINT = (1.0, 0.15)


def wrap(a):
    return (a + 180) % 360 - 180


def ik2(vx, vy, L1, L2, hint):
    """Kokten (0,0) hedefe iki parcali uzuv; acilar derece. Dirsek/diz hint tarafinda."""
    d = math.hypot(vx, vy)
    th = math.atan2(vy, vx)
    if d >= L1 + L2 - 1e-6:
        return math.degrees(th), 0.0
    d = max(d, abs(L1 - L2) + 1e-3)
    c = (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)
    al = math.acos(max(-1, min(1, c)))
    best = None
    for s in (1, -1):
        u = th + s * al
        mx, my = L1 * math.cos(u), L1 * math.sin(u)
        score = mx * hint[0] + my * hint[1]
        if best is None or score > best[0]:
            lo = math.atan2(vy - my, vx - mx)
            best = (score, math.degrees(u), math.degrees(lo))
    _, ua, la = best
    return ua, wrap(la - ua)


def fwd(face, deg):
    r = math.radians(deg)
    return (math.cos(r) * face, math.sin(r))


def body_points(x, h, face, lean, chest, neck):
    hip = (x, G - h)
    d0 = fwd(face, -90 + lean)
    d1 = fwd(face, -90 + lean + chest)
    d2 = fwd(face, -90 + lean + chest + neck)
    j1 = (hip[0] + L_TORSO[0] * d0[0], hip[1] + L_TORSO[0] * d0[1])
    sh = (j1[0] + L_TORSO[1] * d1[0], j1[1] + L_TORSO[1] * d1[1])
    nk = (sh[0] + L_NECK * d2[0], sh[1] + L_NECK * d2[1])
    hd = (sh[0] + 27.5 * d2[0], sh[1] + 27.5 * d2[1])
    return dict(hip=hip, belly=j1, chest=sh, neck=nk, head=hd)


class Actor:
    ARMS = {"ba": (4, 6, 7), "fa": (5, 7, 8)}       # ust seg, alt seg, uc eklem
    LEGS = {"bl": (8, 10, 11), "fl": (9, 11, 12)}

    def __init__(self, name, iid, color):
        self.name = name
        self.fig = FIG[name]
        self.type = TYPE[name]
        self.iid = iid
        self.color = color
        self.raw = []
        self.keys = None
        self.bkeys = None
        self._busy = False
        self._cache = {}

    def k(self, f, **kw):
        self.raw.append((f, kw))
        self.keys = self.bkeys = None
        self._cache = {}
        return self

    def last(self, attr):
        """Son verilen deger (koreografi yazarken kolaylik)."""
        for f, kw in sorted(self.raw, key=lambda r: r[0], reverse=True):
            if attr in kw:
                return kw[attr]
        return None

    # ---------------------------------------------------------- geometri
    def limb_root(self, name, pts):
        return pts["chest"] if name in self.ARMS else pts["hip"]

    def lengths(self, name):
        return L_ARM if name in self.ARMS else L_LEG

    def fk_end(self, name, root, face, fk):
        L1, L2 = self.lengths(name)
        d1 = fwd(face, fk[0])
        d2 = fwd(face, fk[0] + fk[1])
        return (root[0] + L1 * d1[0] + L2 * d2[0], root[1] + L1 * d1[1] + L2 * d2[1])

    def solve_ik(self, name, root, face, target, hint):
        L1, L2 = self.lengths(name)
        vx, vy = (target[0] - root[0]) * face, target[1] - root[1]
        return ik2(vx, vy, L1, L2, hint)

    @staticmethod
    def torso_dir(name, lean, chest):
        return lean + chest if name in Actor.ARMS else lean

    # ---------------------------------------------------------- yalniz govde (dongusuz referans)
    def resolve_body(self):
        if self.bkeys is not None:
            return
        self.bkeys = []
        prev = None
        for f, kw in sorted(self.raw, key=lambda r: r[0]):
            k = Key(f) if prev is None else Key(f, *(getattr(prev, a) for a in BODY))
            for a in BODY + ("ease", "arc"):
                if a in kw:
                    setattr(k, a, kw[a])
            self.bkeys.append(k)
            prev = k

    @staticmethod
    def span(ks, t):
        if t <= ks[0].f:
            return ks[0], ks[0], 0.0
        for a, b in zip(ks, ks[1:]):
            if a.f <= t <= b.f:
                return a, b, (t - a.f) / (b.f - a.f)
        return ks[-1], ks[-1], 0.0

    def body_state(self, t):
        self.resolve_body()
        a, b, s = self.span(self.bkeys, t)
        u = EASE[b.ease](s) if b is not a else 0.0
        L = lambda p, q: p + (q - p) * u
        face = b.face if s >= 1 else a.face
        return dict(x=L(a.x, b.x), h=L(a.h, b.h) + b.arc * math.sin(math.pi * s), face=face,
                    lean=L(a.lean, b.lean), chest=L(a.chest, b.chest), neck=L(a.neck, b.neck))

    # ---------------------------------------------------------- tam cozumleme
    def resolve(self, cast):
        if self.keys is not None:
            return
        if self._busy:
            raise RuntimeError(f"{self.name}: dongulu referans")
        self._busy = True
        keys = []
        prev = None
        for f, kw in sorted(self.raw, key=lambda r: r[0]):
            if prev is None:
                k = Key(f)
            else:
                k = Key(f, *(getattr(prev, a) for a in BODY), "io", 0.0, False, 26.0, None, 0, dict(prev.limbs))
            for a in BODY + ("ease", "arc", "slide", "lift", "color", "tr"):
                if a in kw:
                    setattr(k, a, kw[a])
            pts = body_points(k.x, k.h, k.face, k.lean, k.chest, k.neck)
            for name in ("ba", "fa", "bl", "fl"):
                root = self.limb_root(name, pts)
                tdir = self.torso_dir(name, k.lean, k.chest)
                old = k.limbs.get(name)
                spec = kw.get(name)
                hold = kw.get(name + "_hold", False)
                default_hint = ARM_HINT if name in self.ARMS else LEG_HINT
                hint = kw.get(name + "_hint") or (old.hint if old and spec is None else default_hint)
                if name + "_delay" in kw:
                    k.delay[name] = kw[name + "_delay"]
                if name + "_ease" in kw:
                    k.lease[name] = kw[name + "_ease"]
                trel = None
                if spec is None:
                    if old is None:
                        raise ValueError(f"{self.name} {name} ilk anahtarda verilmeli")
                    if old.mode == "pos" and (old.hold or name in self.LEGS):   # ayak basili / tutus surer
                        spec, hold = P(*old.pos), True
                    elif old.trel is not None:
                        spec = Tr(*old.trel)
                    else:
                        spec = old.fk
                if isinstance(spec, Tr):
                    trel = (spec.a, spec.b)
                    spec = (spec.a + tdir, spec.b)
                if isinstance(spec, tuple):
                    lm = Limb("fk", spec, self.fk_end(name, root, k.face, spec), hint, False, trel)
                else:
                    if isinstance(spec, Rel):
                        tgt = (root[0] + spec.dx * k.face, root[1] + spec.dy)
                    elif isinstance(spec, Ref):
                        tgt = cast[spec.actor].point_at(spec.point, f, cast)
                        of = cast[spec.actor].body_state(f)["face"]
                        tgt = (tgt[0] + spec.dx * of, tgt[1] + spec.dy)
                    else:
                        tgt = (spec.x, spec.y)
                    ua, la = self.solve_ik(name, root, k.face, tgt, hint)
                    if old is not None:               # en kisa yoldan don
                        ua = old.fk[0] + wrap(ua - old.fk[0])
                        la = old.fk[1] + wrap(la - old.fk[1])
                    lm = Limb("pos", (ua, la), tgt, hint, hold or name in self.LEGS)
                k.limbs[name] = lm
            keys.append(k)
            prev = k
        self.keys = keys
        self._busy = False

    def state(self, t, cast):
        """t anindaki (kesirli olabilir) poz."""
        ck = round(t, 4)
        if ck in self._cache and self.keys is not None:
            return self._cache[ck]
        self.resolve(cast)
        a, b, s = self.span(self.keys, t)
        u = EASE[b.ease](s) if b is not a else 0.0
        L = lambda p, q, w=u: p + (q - p) * w
        face = b.face if s >= 1 else a.face
        x, h = L(a.x, b.x), L(a.h, b.h) + b.arc * math.sin(math.pi * s)
        lean, chest, neck = L(a.lean, b.lean), L(a.chest, b.chest), L(a.neck, b.neck)
        pts = body_points(x, h, face, lean, chest, neck)
        limbs = {}
        for name in ("ba", "fa", "bl", "fl"):
            la, lb = a.limbs[name], b.limbs[name]
            d = b.delay.get(name, 0.0)
            sl = min(1.0, max(0.0, (s - d) / (1 - d))) if d < 1 else (1.0 if s >= 1 else 0.0)
            ul = EASE[b.lease.get(name, b.ease)](sl) if b is not a else 0.0
            root = self.limb_root(name, pts)
            hint = (L(la.hint[0], lb.hint[0], ul), L(la.hint[1], lb.hint[1], ul))
            if lb.mode == "pos" and lb.hold and 0 < ul < 1:
                px, py = L(la.pos[0], lb.pos[0], ul), L(la.pos[1], lb.pos[1], ul)
                dist = math.dist(la.pos, lb.pos)
                if (name in self.LEGS and not b.slide and la.pos[1] >= G - 1 and lb.pos[1] >= G - 1
                        and dist > 3):
                    py -= min(b.lift, 0.4 * dist) * math.sin(math.pi * ul)
                ua, lo = self.solve_ik(name, root, face, (px, py), hint)
                limbs[name] = (la.fk[0] + wrap(ua - la.fk[0]), la.fk[1] + wrap(lo - la.fk[1]))
            elif lb.mode == "pos" and lb.hold and ul >= 1:
                ua, lo = self.solve_ik(name, root, face, lb.pos, lb.hint)
                limbs[name] = (lb.fk[0] + wrap(ua - lb.fk[0]), lb.fk[1] + wrap(lo - lb.fk[1]))
            elif la.mode == "pos" and la.hold and ul <= 0 and b is not a:
                ua, lo = self.solve_ik(name, root, face, la.pos, la.hint)
                limbs[name] = (la.fk[0] + wrap(ua - la.fk[0]), la.fk[1] + wrap(lo - la.fk[1]))
            else:
                limbs[name] = (L(la.fk[0], lb.fk[0], ul), L(la.fk[1], lb.fk[1], ul))
        color = b.color if s >= 1 else a.color
        tr = b.tr if s >= 1 else a.tr
        st = dict(x=x, h=h, face=face, lean=lean, chest=chest, neck=neck, limbs=limbs, color=color, tr=tr)
        self._cache[ck] = st
        return st

    def angles(self, st):
        face = st["face"]

        def A(deg):
            r = math.radians(deg)
            return math.atan2(math.sin(r), math.cos(r) * face)
        a = [0.0] * 14
        a[0] = A(-90 + st["lean"])
        a[1] = A(-90 + st["lean"] + st["chest"])
        a[2] = A(-90 + st["lean"] + st["chest"] + st["neck"])
        a[3] = a[2] + math.pi
        a[12] = a[13] = a[2]
        for name in ("ba", "fa", "bl", "fl"):
            up, lo, _ = (self.ARMS.get(name) or self.LEGS[name])
            u, r = st["limbs"][name]
            a[up], a[lo] = A(u), A(u + r)
        return a

    def joints_at(self, t, cast):
        st = self.state(t, cast)
        return self.fig.joints((st["x"], G - st["h"]), self.angles(st), SCALE), st

    def point_at(self, name, t, cast=None):
        if name in BODY_POINTS:
            b = self.body_state(t)
            return body_points(b["x"], b["h"], b["face"], b["lean"], b["chest"], b["neck"])[name]
        J, _ = self.joints_at(t, cast)
        idx = dict(bfist=7, ffist=8, belbow=5, felbow=6, bknee=9, fknee=10, bfoot=11, ffoot=12)[name]
        return J[idx]

    def inst(self, t, cast, color=None, tr=None, iid=None):
        st = self.state(t, cast)
        c = color if color is not None else st["color"]
        return Instance(iid or self.iid, self.type, self.angles(st), st["x"], G - st["h"], SCALE,
                        col(c) if c else NOCOL, st["tr"] if tr is None else tr)


def reach_x(face, h, lean, chest, target, R, root="chest"):
    """Uzvun ucu `target`a R uzakliktan degsin diye kalcanin x'i."""
    pts = body_points(0.0, h, face, lean, chest, 0.0)
    r = pts[root]
    dy = target[1] - r[1]
    dx = math.sqrt(max(R * R - dy * dy, 0.0))
    return target[0] - face * dx - r[0]


ARM_REACH = sum(L_ARM)
LEG_REACH = sum(L_LEG)
