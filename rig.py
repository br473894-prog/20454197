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
HEAD_OFF = 27.5          # omuzdan kafa merkezine (KJ/JK icin olculen deger)


def configure(ground, scale):
    """Baska bir proje icin zemin ve olcek (or. MKR vs I.G: 400x300 tuval, yerlesik cop adam 1.0)."""
    global G, SCALE, L_TORSO, L_NECK, L_ARM, L_LEG, HEAD_R, HEAD_OFF, ARM_REACH, LEG_REACH
    G, SCALE = ground, scale
    L_TORSO = (32 * scale, 32 * scale)
    L_NECK = 33 * scale
    L_ARM = (38 * scale, 40 * scale)
    L_LEG = (50 * scale, 50 * scale)
    HEAD_R = 20 * scale
    HEAD_OFF = 23 * scale
    ARM_REACH = sum(L_ARM)
    LEG_REACH = sum(L_LEG)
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
    root: tuple = (0.0, 0.0)       # anahtardaki uzuv koku (omuz / kalca)
    strike: bool = False           # vurus: uc, koke gore duz cizgide ara degerlenir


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


def ground_clamp(root, fk, L1, L2, ymax):
    """FK uzvu (ust mutlak, alt bagil; one bakan uzay, y asagi) zemin cizgisinin (ymax) altina inmeyecek
    sekilde en az donusle duzeltir. Kok zaten altindaysa dokunmaz."""
    a, b = fk
    if root[1] > ymax:
        return fk

    def side_fix(ang, base_y, L):
        y = base_y + L * math.sin(math.radians(ang))
        if y <= ymax:
            return ang
        k = max(-1.0, min(1.0, (ymax - base_y) / L))
        s0 = math.degrees(math.asin(k))
        fwd_side = math.cos(math.radians(ang)) >= 0
        target = s0 if fwd_side else 180.0 - s0
        return ang + wrap(target - ang)

    a2 = side_fix(a, root[1], L1)
    ey = root[1] + L1 * math.sin(math.radians(a2))
    c = side_fix(a2 + b, ey, L2)
    if a2 == a and c == a + b:
        return fk
    return (a2, c - a2)


def hermite_io(tp, pp, ta, pa, tb, pb, tn, pn, s):
    """'io' yumusatmasinin akici hali: anahtardan gecerken durmaz.

    Komsu anahtarlar (tp,pp) ve (tn,pn) ayni yone gidiyorsa o anahtardaki hiz sifir degil,
    egimlerin ortalamasi (Fritsch-Carlson sinirli: asma yapmaz). Yon degisiyor, durus var ya da komsu
    yoksa (None) hiz sifir: bu durumda sonuc tam olarak 'io' ile aynidir.
    """
    h = tb - ta
    d = (pb - pa) / h

    def tan(d0, d1):
        # Fritsch-Carlson: ortalama egim, asma yapmamasi icin en kucuk egimin 3 katiyla sinirli.
        # Hizli bir hareket yavas bir araliga girerken hiz o araliga yayilir: "tak" diye durmaz.
        if d0 is None or d1 is None or d0 * d1 <= 0:
            return 0.0
        m = (d0 + d1) / 2
        lim = 3 * min(abs(d0), abs(d1))
        return max(-lim, min(lim, m))
    ma = tan(None if tp is None else (pa - pp) / (ta - tp), d)
    mb = tan(d, None if tn is None else (pn - pb) / (tn - tb))
    s2, s3 = s * s, s * s * s
    return ((2 * s3 - 3 * s2 + 1) * pa + (s3 - 2 * s2 + s) * h * ma
            + (-2 * s3 + 3 * s2) * pb + (s3 - s2) * h * mb)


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
    hd = (sh[0] + HEAD_OFF * d2[0], sh[1] + HEAD_OFF * d2[1])
    return dict(hip=hip, belly=j1, chest=sh, neck=nk, head=hd)


class Actor:
    ARMS = {"ba": (4, 6, 7), "fa": (5, 7, 8)}       # ust seg, alt seg, uc eklem
    LEGS = {"bl": (8, 10, 11), "fl": (9, 11, 12)}

    def __init__(self, name, iid, color, fig=None, type_index=None, scale=None, smooth=False):
        self.name = name
        self.fig = fig if fig is not None else FIG[name]
        self.type = type_index if type_index is not None else TYPE[name]
        self.scale = scale              # None = modulun SCALE degeri
        self.smooth = smooth            # True: 'io' araliklari anahtardan durmadan gecer
        self.iid = iid
        self.color = color
        self.raw = []
        self.keys = None
        self.bkeys = None
        self._busy = False
        self._cache = {}

    def k(self, f, **kw):
        # ayni kareye ikinci anahtar verilirse birlestir (sifir uzunluklu ara = pozda sicrama olurdu)
        for i, (g, old) in enumerate(self.raw):
            if g == f:
                self.raw[i] = (f, {**old, **kw})
                break
        else:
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

    # ---------------------------------------------------------- kanal kanal doldurma (smooth)
    CH = ("x", "h", "lean", "chest", "neck")

    def channel_fill(self, max_gap=12):
        """smooth aktorde anahtarlar kanal kanal yorumlanir:

        - Govde: govde degeri (x, h, lean, chest, neck) icermeyen bir anahtar govde icin yok sayilir;
          govde onceki ve sonraki govde anahtari arasinda akar (yalniz kol/ayak anahtari govdeyi
          dondurmaz). Govde anahtarinda verilmeyen deger eskisi gibi onceki degerde kalir.
        - FK uzuv: uzvun verilmedigi anahtar, iki yanindaki FK degerleri arasindan doldurulur;
          yalnizca bu iki deger birbirine yakin zamanliysa (max_gap kare). Uzak ise eskisi gibi
          bekler (uzun tutusta uzuv yavasca kaymasin).
        smooth degilse bos sozluk: eski davranis.
        """
        if not self.smooth:
            return {}
        raw = sorted(self.raw, key=lambda r: r[0])
        fill = {f: {} for f, _ in raw}
        # govde anahtarinda verilmeyen tek kanal: o kanalin iki yanindaki acik degeri yakin
        # zamanliysa (max_gap) arasindan akar (or. yalniz boyun veren anahtar x'i dondurmaz)
        for a in self.CH:
            spec = [(f, kw[a]) for f, kw in raw if a in kw]
            for f, kw in raw:
                if a in kw or not any(c in kw for c in self.CH):
                    continue
                pv = [s for s in spec if s[0] < f]
                nx = [s for s in spec if s[0] > f]
                if not (pv and nx):
                    continue
                (f0, v0), (f1, v1) = pv[-1], nx[0]
                if f1 - f0 <= max_gap:
                    u = EASE["io"]((f - f0) / (f1 - f0))
                    w1 = v0 + wrap(v1 - v0) if a == "lean" else v1
                    fill[f][a] = v0 + (w1 - v0) * u
        # govde anahtarlari (tutma kurallariyla tam degerler)
        bodyk, cur = [], None
        for f, kw in raw:
            if cur is None:
                cur = {a: getattr(Key(f), a) for a in self.CH}
            if any(a in kw for a in self.CH) or not bodyk:
                cur = {a: kw.get(a, fill[f].get(a, cur[a])) for a in self.CH}
                bodyk.append((f, dict(cur)))
        for f, kw in raw:
            if any(a in kw for a in self.CH):
                continue
            pv = [b for b in bodyk if b[0] < f]
            nx = [b for b in bodyk if b[0] > f]
            if not (pv and nx):
                continue
            (f0, v0), (f1, v1) = pv[-1], nx[0]
            u = EASE["io"]((f - f0) / (f1 - f0))
            for a in self.CH:
                w1 = v0[a] + wrap(v1[a] - v0[a]) if a == "lean" else v1[a]
                fill[f][a] = v0[a] + (w1 - v0[a]) * u
        # FK uzuvlar
        for name in ("ba", "fa", "bl", "fl"):
            spec = [(f, kw[name]) for f, kw in raw if name in kw]
            for f, kw in raw:
                if name in kw:
                    continue
                pv = [s for s in spec if s[0] < f]
                nx = [s for s in spec if s[0] > f]
                if not (pv and nx):
                    continue
                (f0, v0), (f1, v1) = pv[-1], nx[0]
                if isinstance(v0, tuple) and isinstance(v1, tuple) and f1 - f0 <= max_gap:
                    u = EASE["io"]((f - f0) / (f1 - f0))
                    fill[f][name] = tuple(a + wrap(b - a) * u for a, b in zip(v0, v1))
        return fill

    # ---------------------------------------------------------- yalniz govde (dongusuz referans)
    def resolve_body(self):
        if self.bkeys is not None:
            return
        self.bkeys = []
        prev = None
        fill = self.channel_fill()
        for f, kw in sorted(self.raw, key=lambda r: r[0]):
            k = Key(f) if prev is None else Key(f, *(getattr(prev, a) for a in BODY))
            for a, v in fill.get(f, {}).items():
                if a in self.CH:
                    setattr(k, a, v)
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

    @staticmethod
    def span_i(ks, t):
        if t <= ks[0].f:
            return 0, 0, 0.0
        for i, (a, b) in enumerate(zip(ks, ks[1:])):
            if a.f <= t <= b.f:
                return i, i + 1, (t - a.f) / (b.f - a.f)
        return len(ks) - 1, len(ks) - 1, 0.0

    def smooth_ok(self, ks, i, j, nb=False):
        """i->j araligi akici ara degerlenebilir mi ('io'). nb: komsu aralik olarak bakiliyor;
        'lin' (sabit hizli, ornegin havada) komsu da hizi tasir."""
        ok = ("io", "lin") if nb else ("io",)
        return self.smooth and 0 <= i < j < len(ks) and ks[j].ease in ok

    def body_vals(self, ks, ia, ib, s):
        """Govde degerleri (x, h, lean, chest, neck); smooth ise komsu anahtarlarla akici."""
        a, b = ks[ia], ks[ib]
        if b is a:
            return dict(x=a.x, h=a.h, lean=a.lean, chest=a.chest, neck=a.neck)
        if not self.smooth_ok(ks, ia, ib):
            u = EASE[b.ease](s)
            L = lambda p, q: p + (q - p) * u
            return dict(x=L(a.x, b.x), h=L(a.h, b.h), lean=L(a.lean, a.lean + wrap(b.lean - a.lean)),
                        chest=L(a.chest, b.chest), neck=L(a.neck, b.neck))
        p = ks[ia - 1] if ia > 0 and self.smooth_ok(ks, ia - 1, ia, nb=True) else None
        n = ks[ib + 1] if self.smooth_ok(ks, ib, ib + 1, nb=True) else None
        out = {}
        for at in ("x", "h", "lean", "chest", "neck"):
            va, vb = getattr(a, at), getattr(b, at)
            if at == "lean":
                vb = va + wrap(vb - va)
            vp = vn = None
            if p is not None:
                vp = getattr(p, at)
                vp = va - wrap(va - vp) if at == "lean" else vp
            if n is not None:
                vn = getattr(n, at)
                vn = vb + wrap(vn - vb) if at == "lean" else vn
            out[at] = hermite_io(p.f if p else None, vp, a.f, va, b.f, vb, n.f if n else None, vn, s)
        return out

    def body_state(self, t):
        self.resolve_body()
        ia, ib, s = self.span_i(self.bkeys, t)
        a, b = self.bkeys[ia], self.bkeys[ib]
        v = self.body_vals(self.bkeys, ia, ib, s)
        face = b.face if s >= 1 else a.face
        return dict(x=v["x"], h=v["h"] + b.arc * math.sin(math.pi * s), face=face,
                    lean=v["lean"], chest=v["chest"], neck=v["neck"])

    # ---------------------------------------------------------- tam cozumleme
    def resolve(self, cast):
        if self.keys is not None:
            return
        if self._busy:
            raise RuntimeError(f"{self.name}: dongulu referans")
        self._busy = True
        keys = []
        prev = None
        fill = self.channel_fill()
        for f, kw in sorted(self.raw, key=lambda r: r[0]):
            if prev is None:
                k = Key(f)
            else:
                k = Key(f, *(getattr(prev, a) for a in BODY), "io", 0.0, False, 26.0, None, 0, dict(prev.limbs))
            kfill = fill.get(f, {})
            for a, v in kfill.items():
                if a in self.CH:
                    setattr(k, a, v)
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
                if spec is None and name in kfill and old is not None and old.mode == "fk" and old.trel is None:
                    spec = kfill[name]                     # smooth: FK uzuv kendi anahtarlari arasinda akar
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
                    strike = bool(kw.get(name + "_strike", False))
                    lm = Limb("pos", (ua, la), tgt, hint, hold or strike or name in self.LEGS, None, root,
                              strike)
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
        ia, ib, s = self.span_i(self.keys, t)
        a, b = self.keys[ia], self.keys[ib]
        u = EASE[b.ease](s) if b is not a else 0.0
        L = lambda p, q, w=u: p + (q - p) * w
        face = b.face if s >= 1 else a.face
        # anahtardan anahtara en kisa yoldan don (takla anahtarlari arasi < 180 derece)
        bv = self.body_vals(self.keys, ia, ib, s)
        x, h = bv["x"], bv["h"] + b.arc * math.sin(math.pi * s)
        lean, chest, neck = bv["lean"], bv["chest"], bv["neck"]
        pts = body_points(x, h, face, lean, chest, neck)
        limbs = {}
        armscale = {}
        for name in ("ba", "fa", "bl", "fl"):
            la, lb = a.limbs[name], b.limbs[name]
            d = b.delay.get(name, 0.0)
            sl = min(1.0, max(0.0, (s - d) / (1 - d))) if d < 1 else (1.0 if s >= 1 else 0.0)
            ul = EASE[b.lease.get(name, b.ease)](sl) if b is not a else 0.0
            root = self.limb_root(name, pts)
            hint = (L(la.hint[0], lb.hint[0], ul), L(la.hint[1], lb.hint[1], ul))
            if lb.mode == "pos" and lb.strike and la.mode == "pos" and 0 < ul < 1:
                # vurus: yumruk omuza gore duz cizgide uzar (govde ileri atilsa da kol uzamaya devam eder)
                ra = (la.pos[0] - la.root[0], la.pos[1] - la.root[1])
                rb = (lb.pos[0] - lb.root[0], lb.pos[1] - lb.root[1])
                rel = (L(ra[0], rb[0], ul), L(ra[1], rb[1], ul))
                d = math.hypot(*rel)
                reach = sum(L_ARM)
                if d >= 0.55 * reach:
                    # kol duz kalir, hedefe bakar; kisa gorunmesi perspektif kisaltmasi
                    # (dirsek kameraya donuk); 2B'de V gibi bukulup yamuk durmaz
                    ua = math.degrees(math.atan2(rel[1], rel[0] * face))
                    limbs[name] = (la.fk[0] + wrap(ua - la.fk[0]), 0.0)
                    armscale[name] = min(1.0, d / reach)
                else:
                    ua, lo = self.solve_ik(name, root, face, (root[0] + rel[0], root[1] + rel[1]), hint)
                    limbs[name] = (la.fk[0] + wrap(ua - la.fk[0]), la.fk[1] + wrap(lo - la.fk[1]))
            elif lb.mode == "pos" and lb.hold and 0 < ul < 1:
                px, py = L(la.pos[0], lb.pos[0], ul), L(la.pos[1], lb.pos[1], ul)
                dist = math.dist(la.pos, lb.pos)
                if (name in self.LEGS and not b.slide and la.pos[1] >= G - 1 and lb.pos[1] >= G - 1
                        and dist > 3):
                    py -= min(b.lift, 0.4 * dist) * math.sin(math.pi * ul)
                ua, lo = self.solve_ik(name, root, face, (px, py), hint)
                limbs[name] = (la.fk[0] + wrap(ua - la.fk[0]), la.fk[1] + wrap(lo - la.fk[1]))
            elif lb.mode == "pos" and lb.strike and ul >= 1:
                rel = (lb.pos[0] - root[0], lb.pos[1] - root[1])
                d = math.hypot(*rel)
                ua = math.degrees(math.atan2(rel[1], rel[0] * face))
                limbs[name] = (lb.fk[0] + wrap(ua - lb.fk[0]), 0.0)
                armscale[name] = min(1.0, d / sum(L_ARM))
            elif lb.mode == "pos" and lb.hold and ul >= 1:
                ua, lo = self.solve_ik(name, root, face, lb.pos, lb.hint)
                limbs[name] = (lb.fk[0] + wrap(ua - lb.fk[0]), lb.fk[1] + wrap(lo - lb.fk[1]))
            elif la.mode == "pos" and la.hold and ul <= 0 and b is not a:
                ua, lo = self.solve_ik(name, root, face, la.pos, la.hint)
                limbs[name] = (la.fk[0] + wrap(ua - la.fk[0]), la.fk[1] + wrap(lo - la.fk[1]))
            elif (la.mode == "fk" and lb.mode == "fk" and d == 0 and self.smooth_ok(self.keys, ia, ib)
                  and b.lease.get(name, b.ease) == "io"):
                ks = self.keys

                def nb(j):
                    if not (0 <= j < len(ks)) or ks[j].limbs[name].mode != "fk" or ks[j].delay.get(name, 0):
                        return None
                    return ks[j]
                p = nb(ia - 1) if ia > 0 and self.smooth_ok(ks, ia - 1, ia, nb=True) else None
                n = nb(ib + 1) if self.smooth_ok(ks, ib, ib + 1, nb=True) else None
                vals = []
                for c in (0, 1):
                    va = la.fk[c]
                    vb = va + wrap(lb.fk[c] - va)
                    vp = None if p is None else va - wrap(va - p.limbs[name].fk[c])
                    vn = None if n is None else vb + wrap(n.limbs[name].fk[c] - vb)
                    vals.append(hermite_io(p.f if p else None, vp, a.f, va, b.f, vb, n.f if n else None,
                                           vn, sl))
                limbs[name] = tuple(vals)
            else:
                limbs[name] = (L(la.fk[0], la.fk[0] + wrap(lb.fk[0] - la.fk[0]), ul),
                               L(la.fk[1], la.fk[1] + wrap(lb.fk[1] - la.fk[1]), ul))
        if self.smooth:
            # uzuvlar zemine gomulmez: dirsek/diz ya da uc zeminin altina inerse uzuv en yakin
            # yatay yone dogru yukari dondurulur (surekli; yalniz smooth aktorde)
            for name in limbs:
                k = armscale.get(name, 1.0)
                L1, L2 = (v * k for v in self.lengths(name))
                limbs[name] = ground_clamp(self.limb_root(name, pts), limbs[name], L1, L2, G + 1.0)
        color = b.color if s >= 1 else a.color
        tr = b.tr if s >= 1 else a.tr
        st = dict(x=x, h=h, face=face, lean=lean, chest=chest, neck=neck, limbs=limbs, color=color, tr=tr,
                  armscale=armscale)
        self._cache[ck] = st
        return st

    def angles(self, st):
        face = st["face"]

        def A(deg):
            r = math.radians(deg)
            return math.atan2(math.sin(r), math.cos(r) * face)
        n = len(self.fig.segments)
        a = [0.0] * max(n, 14)
        a[0] = A(-90 + st["lean"])
        a[1] = A(-90 + st["lean"] + st["chest"])
        a[2] = A(-90 + st["lean"] + st["chest"] + st["neck"])
        a[3] = a[2] + math.pi
        a[12] = a[13] = a[2]
        for name in ("ba", "fa", "bl", "fl"):
            up, lo, _ = (self.ARMS.get(name) or self.LEGS[name])
            u, r = st["limbs"][name]
            a[up], a[lo] = A(u), A(u + r)
        return a[:n]

    def joints_at(self, t, cast):
        st = self.state(t, cast)
        lengths = None
        if st.get("armscale"):
            lengths = [sg.length for sg in self.fig.segments]
            for name, k in st["armscale"].items():
                up, lo, _ = self.ARMS[name]
                lengths[up] *= k
                lengths[lo] *= k
        return self.fig.joints((st["x"], G - st["h"]), self.angles(st), self.scale or SCALE, lengths), st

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
        lengths = None
        if st.get("armscale"):
            lengths = [sg.length for sg in self.fig.segments]
            for name, k in st["armscale"].items():
                up, lo, _ = self.ARMS[name]
                lengths[up] *= k
                lengths[lo] *= k
        return Instance(iid or self.iid, self.type, self.angles(st), st["x"], G - st["h"], self.scale or SCALE,
                        col(c) if c else NOCOL, st["tr"] if tr is None else tr, lengths=lengths)


def reach_x(face, h, lean, chest, target, R, root="chest"):
    """Uzvun ucu `target`a R uzakliktan degsin diye kalcanin x'i."""
    pts = body_points(0.0, h, face, lean, chest, 0.0)
    r = pts[root]
    dy = target[1] - r[1]
    dx = math.sqrt(max(R * R - dy * dy, 0.0))
    return target[0] - face * dx - r[0]


ARM_REACH = sum(L_ARM)
LEG_REACH = sum(L_LEG)


def walk(actor, f0, x0, face, steps, frames=6, stride=64, lead="fl", lean=5.0, chest=2.0, neck=-2.0,
         tired=0.0, arm_swing=18.0, arms=True, first_contact=True, smooth=False, swing_h=20.0,
         crouch=0.0, bob=1.0):
    """Gercekci yuruyus. Her adim (frames kare): temas -> cokme -> gecis -> yukselis -> temas.

    f0 aninda iki ayak yerde: `lead` bacagi onde (x0 + stride/2), oteki geride. Kalca temas
    aninda en alcakta degil; cokmede (temastan 1 kare sonra) en alcak, geciste en yuksek.
    tired: 0..1, yorgunluk (daha alcak, kafa onde, kollar gevsek, daha kisa adim).
    smooth: tum anahtarlar 'io' (aktor smooth ise adimlar arasinda hiz kesilmez, sendeleme olmaz).
    swing_h: geciste sallanan ayagin yerden yuksekligi (agir, ofkeli yuruyuste dusuk).
    crouch: kalca bu kadar asagida (dizler bukuk yurur); bob: kalcanin inip kalkma olcegi.
    Donus: (son kare, son kalca x, ondeki bacak).
    """
    s = stride * (1 - 0.15 * tired)
    hc = math.sqrt(sum(L_LEG) ** 2 - (s / 2) ** 2) - 3 - 4 * tired - crouch
    nk = neck + 12 * tired
    sw = arm_swing * (1 - 0.45 * tired)
    other = {"fl": "bl", "bl": "fl"}

    def arm_pose(fwd_leg, phase):
        # fwd_leg ondeyken karsi kol onde; phase 0 temas, 1 gecis
        amp = sw * (1 - phase)
        a_fwd, a_back = 90 - amp, 90 + amp
        arm_of = {"fl": "ba", "bl": "fa"}[fwd_leg]          # bacagin karsisindaki kol
        opp = "fa" if arm_of == "ba" else "ba"
        return {arm_of: (a_fwd, -22 - 0.4 * amp), opp: (a_back, -8)}

    x = x0
    f = f0
    if first_contact:
        kw = dict(x=x, h=hc, face=face, lean=lean, chest=chest, neck=nk,
                  **{lead: Foot(x + face * s / 2), other[lead]: Foot(x - face * s / 2)})
        if arms:
            kw.update(arm_pose(lead, 0))
        actor.k(f, **kw)
    front = lead
    for i in range(steps):
        back = other[front]
        fr = frames
        c = f
        # cokme: agirlik on ayaga
        xq = (lambda k, q: x + face * s * (k / fr if smooth else q))
        # smooth: anahtarlar adima orantili yayilir (uzun adimda temas cevresi tek kareye sikismaz)
        k_dn = max(1, round(fr * 0.2)) if smooth else 1
        k_rc = max(fr // 2 + 1, round(fr * 0.8)) if smooth else fr - 1
        kw = dict(x=xq(k_dn, 0.14), h=hc - (6 + 2 * tired) * bob, lean=lean + 1, neck=nk + 2,
                  ease="io" if smooth else "o")
        actor.k(c + k_dn, **kw)
        # gecis: arkadaki ayak kalkar, govdenin altindan gecer; kalca en yuksekte
        mid = c + fr // 2
        kw = dict(x=xq(fr // 2, 0.5), h=hc + (4 - tired * 2) * bob, lean=lean, neck=nk, ease="io",
                  **{back: P(x + face * (s * 0.5 - 6), G - swing_h + 6 * tired)}, **{back + "_hint": (1, 0.15)})
        if arms:
            kw.update(arm_pose(front, 1))
        actor.k(mid, **kw)
        # uzanma: sallanan ayak one, yerden biraz yukarida
        reach = c + k_rc
        kw = dict(x=xq(k_rc, 0.8), h=hc + bob, lean=lean, ease="io",
                  **{back: P(x + face * (s * 1.42), G - 9 + 4 * tired)})
        if arms and smooth:
            kw.update(arm_pose(back, 0.35))          # kollar temasa dogru salinmaya devam eder
        actor.k(reach, **kw)
        # temas
        x = x + face * s
        f = c + fr
        kw = dict(x=x, h=hc, lean=lean, neck=nk, ease="io" if smooth else "i",
                  **{back: Foot(x + face * s / 2)})
        if arms:
            kw.update(arm_pose(back, 0))
        actor.k(f, **kw)
        front = back
    return f, x, front
