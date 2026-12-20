"""
MKR vs I.G – deneme: kullanicinin Ingilizce tarifiyle tam bir dovus (kare 1032'den itibaren).

    python3 deneme.py "MKR_vs_IG_MAIN.piv"   -> cikti/MKR_vs_IG_deneme.piv

Kullanicinin 1031 karesi oldugu gibi kalir; sonuna yeni kareler eklenir (tween yok).
Dosya 18 fps (tarif 30 fps diyor; kullanicinin dosyasinin hizi degistirilmez). Sureler tarifteki
saniyelere gore: seri yumruk ~1.5 sn, son darbede 3 kare hit-stop, I.G 8 kare donar, 12 karede solar.

I.G (#646400) solda saga bakar, MKR (siyah) sagda sola bakar. Duz beyaz zemin, yer cizgisi yok
(ayaklar y=265'e basar). Kamera sabit ve biraz uzak; bitiste (atilimin beyaz karesinde) MKR'yi
ortaya alacak sekilde kesilir.

Bolumler (zaman = hit-stop kopyalari haric):
  1   0- 25  karsilikli durus, hafif zipama; MKR kayarak bir adim gelir, I.G bir adim geri
  2  26- 50  I.G jab (MKR basini geri atar) + sag kroşe (MKR egilir, bas yay cizer); MKR dogrulurken
             mideye aparkat, hit-stop; I.G one katlanir, ayaklari yerden kesilir
  3  51- 78  MKR ayaklarini acar, seri yumruk: once sayilir (bir-iki), sonra hizlanir, en son kollar
             yari saydam kopyalardan yelpaze; I.G her darbede sarsilir, ayaklari azar azar geri kayar
  4  79-113  son darbe: kol tamamen geri + govde burulur (4 kare), smear karesi, dev duz yumruk,
             3 kare hit-stop; I.G yay cizerek ucar, sirtustu duser, geriye takla atar, comelip kayar
  5 114-160  I.G eller iterek firlar, kosar, donen ters tekme (MKR kollari capraz bloklar, ayaklari
             kayarak geri itilir); 4 hizli yumruk, MKR on kollariyla saga-sola savusturur
  6 160-203  MKR son yumrugu yakalar, ceker, mideye diz; sonra orijinal sahne (deneme 1. tarifinin
             pozlari): yumruk basin ustune, diz yukari, tepede asili, kol hizli yayla gogse;
             I.G sersem geri sendeler
  7 203-207  MKR comelir, uc kopya titresir, ekrani bolen iz I.G'nin icinden gecer, beyaz parlama
  8 208-     MKR ortada akrobatik pozla iner; I.G 8 kare donar, sonra yavasca solar; MKR bacagini
             toplar, kollarini gevsetir, dogrulur, kisa zafer pozu
Kanallar anahtar karelerden monoton kubikle (durmadan, asmadan) aradegerlenir; vuruslar dogrusal ya da
hizlanarak gider. Kol ve bacaklar IK ile kurulur (boylar sabit); basan ayak adim atmadikca yerinden oynamaz.
"""
import math
import os
import random
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pivot_format import Animation, Frame, Instance  # noqa: E402
from render_piv import BUILTIN  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
MKR_ID, IG_ID = 2706, 2422
IG_COL = (0x64, 0x64, 0x00)
BLACK = (0, 0, 0)
G = 265.0                          # ayaklarin bastigi hiza
CUBUK = 5                          # kullanicinin "çıbuk" figuru (48 px cizgi, 6 kalinlik)
ZOOM = 1.15


def cam_at(cx, cy=160.0):
    return struct.pack("<ffdf", cx - 200.0, cy - 150.0, 0.0, ZOOM)


# ------------------------------------------------------------------ yardimcilar
def unit(v):
    d = math.hypot(*v)
    return (v[0] / d, v[1] / d)


def two_bone(root, end, L1, L2, hint):
    """Uzunluklari koruyan IK. hint: ('p', nokta) o noktaya en yakin dirsek/diz,
    ('v', yon) dirsek/diz o yone bakar. Uc ulasilamazsa kol/bacak duz uzanir."""
    dx, dy = end[0] - root[0], end[1] - root[1]
    d0 = max(math.hypot(dx, dy), 1e-6)
    d = min(d0, L1 + L2 - 1e-6)
    end = (root[0] + dx * d / d0, root[1] + dy * d / d0)
    a = math.atan2(dy, dx)
    b = math.acos(max(-1.0, min(1.0, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))))
    m1 = (root[0] + L1 * math.cos(a + b), root[1] + L1 * math.sin(a + b))
    m2 = (root[0] + L1 * math.cos(a - b), root[1] + L1 * math.sin(a - b))
    kind, h = hint
    if kind == "p":
        mid = m1 if math.dist(m1, h) <= math.dist(m2, h) else m2
    else:
        c = ((root[0] + end[0]) / 2, (root[1] + end[1]) / 2)
        s = lambda m: (m[0] - c[0]) * h[0] + (m[1] - c[1]) * h[1]
        mid = m1 if s(m1) >= s(m2) else m2
    return mid, end


def ik(root, end, L1, L2, face, sign):
    """Insan eklemi: yuzun baktigi uzayda dirsek hep +1 yonunde (on kol 'one' katlanir),
    diz hep -1 yonunde (kaval 'geriye' katlanir). Govde nasil donerse donsun kural ayni kalir;
    boylece dirsek/diz hicbir karede ters tarafa atlamaz."""
    rx, ex = root[0] * face, end[0] * face
    dx, dy = ex - rx, end[1] - root[1]
    d0 = max(math.hypot(dx, dy), 1e-6)
    d = min(d0, L1 + L2 - 1e-6)
    a = math.atan2(dy, dx)
    b = math.acos(max(-1.0, min(1.0, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))))
    m = (rx + L1 * math.cos(a + sign * b), root[1] + L1 * math.sin(a + sign * b))
    e = (rx + dx * d / d0, root[1] + dy * d / d0)
    return (m[0] * face, m[1]), (e[0] * face, e[1])


ARM, LEG = 1, -1


def fdir(face, deg):
    """Yuzun baktigi uzayda derece (0 ileri, 90 asagi, -90 yukari) -> dunya birim yonu."""
    r = math.radians(deg)
    return (math.cos(r) * face, math.sin(r))


def pt(p, dx=0.0, dy=0.0):
    return (p[0] + dx, p[1] + dy)


def ease(mode, u):
    return {"l": u, "i": u * u, "o": 1 - (1 - u) ** 2, "s": 0.0}[mode]


def channel(keys, f):
    """keys: [(zaman, deger, mod)] sirali. mod o anahtara gelen araligin bicimi:
    'm' monoton kubik (durmadan gecer, asmaz), 'l' dogrusal, 'i' hizlanan, 'o' yavaslayan, 's' basamak."""
    if f <= keys[0][0]:
        return keys[0][1]
    if f >= keys[-1][0]:
        return keys[-1][1]
    ts = [k[0] for k in keys]
    vs = [k[1] for k in keys]
    i = max(j for j in range(len(keys) - 1) if ts[j] <= f)
    h = ts[i + 1] - ts[i]
    u = (f - ts[i]) / h
    mode = keys[i + 1][2]
    if mode != "m":
        return vs[i] + (vs[i + 1] - vs[i]) * ease(mode, u)

    def slope(j):
        if j <= 0 or j >= len(keys) - 1 or keys[j + 1][2] != "m":
            return 0.0
        d0 = (vs[j] - vs[j - 1]) / (ts[j] - ts[j - 1])
        d1 = (vs[j + 1] - vs[j]) / (ts[j + 1] - ts[j])
        if d0 * d1 <= 0:
            return 0.0
        h0, h1 = ts[j] - ts[j - 1], ts[j + 1] - ts[j]
        w1, w2 = 2 * h1 + h0, h1 + 2 * h0
        return (w1 + w2) / (w1 / d0 + w2 / d1)
    m0 = slope(i) if keys[i][2] == "m" else 0.0
    m1 = slope(i + 1)
    return ((2 * u ** 3 - 3 * u ** 2 + 1) * vs[i] + (u ** 3 - 2 * u ** 2 + u) * h * m0
            + (-2 * u ** 3 + 3 * u ** 2) * vs[i + 1] + (u ** 3 - u ** 2) * h * m1)


def unwrap(keys):
    out = []
    for t, v, m in keys:
        if out:
            p = out[-1][1]
            v = p + ((v - p + 180.0) % 360.0) - 180.0
        out.append((t, v, m))
    return out


ANGC = {"lean", "chest", "neck", "e1", "e2", "k1", "k2"}
PAIR = ("h1", "h2", "f1", "f2")


# ------------------------------------------------------------------ aktor
class Fig:
    """Kanallar: x y (kalca), lean chest neck (derece; lean>0 one egik), face (+1 saga bakar),
    h1 h2 (el; gogse gore, yuzun baktigi uzayda dx dy; h1 arka kol, h2 on kol), e1 e2 (dirsek yonu),
    f1 f2 (ayak, dunya x y; f1 arka, f2 on), k1 k2 (diz yonu)."""
    DEF = dict(lean=0.0, chest=0.0, neck=0.0, e1=100.0, e2=100.0, k1=10.0, k2=10.0)

    def __init__(self, iid, color):
        self.iid, self.color = iid, color
        self.ch = {}
        self.aims = []
        self.extra = []

    def _put(self, c, f, v, mode, keep=False):
        lst = self.ch.setdefault(c, [])
        if keep and any(k[0] == f for k in lst):
            return
        lst[:] = [k for k in lst if k[0] != f]
        lst.append((f, float(v), mode))
        lst.sort(key=lambda k: k[0])

    def k(self, f, mode="m", **kw):
        for name, v in kw.items():
            if name in PAIR:
                self._put(name + "x", f, v[0], mode)
                self._put(name + "y", f, v[1], mode)
            elif name == "face":
                self._put("face", f, v, "s")
            else:
                self._put(name, f, v, mode)

    def raw(self, c, f):
        ks = self.ch.get(c)
        if not ks:
            return self.DEF.get(c, 0.0)
        if c == "face":
            out = ks[0][1]
            for (t, val, _) in ks:
                if t <= f:
                    out = val
            return int(out)
        if c in ANGC:
            ks = unwrap(ks)
        return channel(ks, f)

    def v(self, c, f):
        val = self.raw(c, f)
        for fn in self.extra:
            val += fn(f).get(c, 0.0)
        return val

    def hold(self, f, *names):
        """Kanallarin o anki degerini anahtar yapar (basan ayak, duran kalca kaymasin)."""
        for name in names:
            for c in ([name + "x", name + "y"] if name in PAIR else [name]):
                self._put(c, f, self.raw(c, f), "m", keep=True)

    def mv(self, f0, f1, mode="m", **kw):
        self.hold(f0, *kw.keys())
        self.k(f1, mode, **kw)

    def step(self, foot, f0, f1, x, y=G, lift=8.0, mode="m"):
        """Ayak f0'da kalkar, havada yay cizer, f1'de (x, y)'ye basar."""
        self.hold(f0, foot)
        x0, y0 = self.raw(foot + "x", f0), self.raw(foot + "y", f0)
        fm = (f0 + f1) / 2.0
        self._put(foot + "x", fm, x0 + (x - x0) * 0.5, "m")
        self._put(foot + "y", fm, min(y0, y) - lift, "m")
        self.k(f1, mode, **{foot: (x, y)})

    def aim(self, f, hand, target, mode="m", elbow=None):
        """Eli f aninda dunya noktasina goturur (hedef sonradan, tum govde anahtarlari bitince cozulur)."""
        self.aims.append((f, hand, target, mode, elbow))

    def resolve(self):
        for (f, hand, target, mode, elbow) in self.aims:
            p = target() if callable(target) else target
            face, J, _, _ = self.body(f)
            c = J[2]
            self.k(f, mode, **{hand: ((p[0] - c[0]) * face, p[1] - c[1])})
            if elbow is not None:
                self.k(f, mode, **{"e" + hand[1]: elbow})
        self.aims = []

    def body(self, f):
        face = int(self.raw("face", f))
        hip = (self.v("x", f), self.v("y", f))
        a0 = -90 + self.v("lean", f)
        a1 = a0 + self.v("chest", f)
        a2 = a1 + self.v("neck", f)
        J = {0: hip}
        for j, (L, a) in enumerate(((32, a0), (32, a1), (33, a2)), start=1):
            d = fdir(face, a)
            J[j] = (J[j - 1][0] + L * d[0], J[j - 1][1] + L * d[1])
        d = fdir(face, a2)
        J[4] = (J[3][0] - 20 * d[0], J[3][1] - 20 * d[1])
        head = ((J[3][0] + J[4][0]) / 2, (J[3][1] + J[4][1]) / 2)
        return face, J, head, J[1]

    def joints(self, f):
        face, J, _, _ = self.body(f)
        for hand, (e, t) in (("h1", (5, 7)), ("h2", (6, 8))):
            rel = (self.v(hand + "x", f), self.v(hand + "y", f))
            tgt = (J[2][0] + rel[0] * face, J[2][1] + rel[1])
            J[e], J[t] = ik(J[2], tgt, 38, 40, face, ARM)
        for foot, (kn, t) in (("f1", (9, 11)), ("f2", (10, 12))):
            tgt = (self.v(foot + "x", f), self.v(foot + "y", f))
            J[kn], J[t] = ik(J[0], tgt, 50, 50, face, LEG)
        return J


def inst_from(J, iid, color, tr=0, dx=0.0, dy=0.0):
    ang, lens = [], []
    for j, sg in enumerate(BUILTIN.segments):
        p, e = J[sg.parent], J[BUILTIN.end_joint(j)]
        ang.append(math.atan2(e[1] - p[1], e[0] - p[0]))
        lens.append(max(math.dist(p, e), 0.5))
    return Instance(iid, 1, ang, J[0][0] + dx, J[0][1] + dy, 1.0, bytes(color) + b"\xff", int(tr), lengths=lens)


def line(iid, p, q, width, color, tr):
    L = math.dist(p, q)
    k = max(width / 6.0, 0.05)
    return Instance(iid, CUBUK, [math.atan2(q[1] - p[1], q[0] - p[0])], p[0], p[1], k, bytes(color) + b"\xff",
                    int(max(0, min(255, tr))), lengths=[max(L, 0.5) / k])


# ------------------------------------------------------------------ orijinal sahnenin pozlari (tarif / 2)
SPINE = (32.0, 32.0, 33.0)


def pose(hip, head, al, ar, ll, lr):
    """Eklem koordinatlarindan poz: al/ar ekranda soldaki/sagdaki kol, ll/lr bacak: (uc, ipucu)."""
    d = unit((head[0] - hip[0], head[1] - hip[1]))
    J = {0: hip}
    s = 0.0
    for j, L in enumerate(SPINE, start=1):
        s += L
        J[j] = (hip[0] + d[0] * s, hip[1] + d[1] * s)
    J[4] = (J[3][0] - d[0] * 20, J[3][1] - d[1] * 20)
    for (end, hint), (e, f) in ((al, (5, 7)), (ar, (6, 8))):
        J[e], J[f] = two_bone(J[2], end, 38.0, 40.0, hint)
    for (end, hint), (k, f) in ((ll, (9, 11)), (lr, (10, 12))):
        J[k], J[f] = two_bone(J[0], end, 50.0, 50.0, hint)
    return J


P = lambda x, y: ("p", (x, y))
V = lambda x, y: ("v", (x, y))
A1 = pose((158.5, 178), (115, 102.5), ((112.5, 190), V(-1, 0)), ((190, 170), V(0, 1)),
          ((122, 262), V(1, 0)), ((200, 265), V(1, 0)))
A2 = pose((135, 153), (91.5, 77.5), ((95, 165), V(-1, 0)), ((170, 148), V(0, 1)),
          ((118, 253), V(1, 0)), ((188, 236), V(1, 0)))
A3 = pose((136, 156), (92.5, 80.5), ((96, 168), V(-1, 0)), ((171, 151), V(0, 1)),
          ((119, 256), V(1, 0)), ((189, 239), V(1, 0)))
B1 = pose((232, 205), (227.5, 120), ((182.5, 92.5), V(-1, 0.6)), ((249, 215), V(1, 0)),
          ((205, 291), P(200, 241.5)), ((263, 300), V(-1, 0)))
B2 = pose((240, 164), (240, 77.5), ((197.5, 42.5), V(-1, 0)), ((262, 170), V(1, 0)),
          ((203, 241), P(197.5, 192.5)), ((262, 261), V(-1, 0)))
B3 = pose((238, 169), (235, 82), ((191.5, 38.5), V(-1, 0)), ((260, 174), V(1, 0)),
          ((196, 229), P(189, 180)), ((260, 266), V(-1, 0)))
B4 = pose((236, 168), (229, 82), ((182.5, 57.5), P(198, 92)), ((274, 171), P(262, 128)),
          ((196, 235), P(188.5, 185.5)), ((258, 266), V(-1, 0)))
B5 = pose((230, 160), (215, 80), ((142.5, 96), V(0, -1)), ((286, 112.5), V(0, -1)),
          ((172.5, 242.5), V(-1, 0)), ((290, 237.5), V(1, 0)))
B8 = pose((210, 171.5), (150, 107.5), ((80, 132.5), V(0, 1)), ((215, 89), P(175, 92.5)),
          ((185, 265), P(185, 215)), ((309, 152.5), P(260, 169)))
B9 = pose((210, 171.5), (150, 107.5), ((80, 132.5), V(0, 1)), ((207.5, 85), P(175, 92.5)),
          ((185, 265), P(185, 215)), ((284, 124), P(246, 150)))


def from_pose(fig, f, J, face, d=(0.0, 0.0), mode="m", swap_legs=False, **over):
    """Eklem pozunu kanallara cevirir (dogrudan omurga, chest = neck = 0)."""
    J = {k: (p[0] + d[0], p[1] + d[1]) for k, p in J.items()}
    w = math.degrees(math.atan2(J[3][1] - J[0][1], J[3][0] - J[0][0]))
    phi = w if face == 1 else 180.0 - w
    fang = lambda v: math.degrees(math.atan2(v[1], v[0] * face))
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    kw = dict(x=J[0][0], y=J[0][1], lean=phi + 90.0, chest=0.0, neck=0.0)
    for h, (e, t) in (("1", (5, 7)), ("2", (6, 8))):
        kw["h" + h] = ((J[t][0] - J[2][0]) * face, J[t][1] - J[2][1])
        m = mid(J[2], J[t])
        kw["e" + h] = fang((J[e][0] - m[0], J[e][1] - m[1]))
    legs = (("1", (9, 11)), ("2", (10, 12)))
    if swap_legs:
        legs = (("2", (9, 11)), ("1", (10, 12)))
    for h, (k, t) in legs:
        kw["f" + h] = J[t]
        m = mid(J[0], J[t])
        kw["k" + h] = fang((J[k][0] - m[0], J[k][1] - m[1]))
    kw.update(over)
    fig.k(f, mode, **kw)


# ------------------------------------------------------------------ pozlar
GUARD = dict(h2=(28, -18), h1=(16, -24), e1=110, e2=105)


def stance(fig, f, x, face, mode="m", lean=8, y=177, feet=True, guard=True, front=24, back=22, **kw):
    """Dovus durusu: yumruklar yukarda, dizler hafif bukuk, agirlik onde."""
    d = dict(x=x, y=y, lean=lean, chest=4, neck=-8, k1=12, k2=12)
    if feet:
        d.update(f2=(x + face * front, G), f1=(x - face * back, G), face=face)
    if guard:
        d.update(GUARD)
    d.update(kw)
    fig.k(f, mode, **d)


def knee_up(hip, face, thigh, shin):
    """Diz vurusu bacagi: uyluk ve kaval yonu (yuz uzayinda derece) -> ayak noktasi."""
    kn = (hip[0] + 50 * fdir(face, thigh)[0], hip[1] + 50 * fdir(face, thigh)[1])
    return (kn[0] + 50 * fdir(face, shin)[0], kn[1] + 50 * fdir(face, shin)[1])


class Scene:
    pass


def build():
    O = Fig(IG_ID, IG_COL)
    K = Fig(MKR_ID, BLACK)
    S = Scene()
    S.fx = {}
    S.hold = {}
    fx = lambda t, fn: S.fx.setdefault(t, []).append(fn)

    # ================================================= 1. karsilikli durus (0-25)
    stance(O, 0, 128, 1)
    stance(K, 0, 282, -1)

    def bob(ph):          # boksor zipamasi: hafif, yalnizca bu bolumde, yumusak giris-cikis
        def fn(f):
            if f > 27:
                return {}
            env = max(0.0, min(1.0, f / 4.0, (27 - f) / 4.0))
            return {"y": 1.5 * math.sin(2 * math.pi * (f + ph) / 12.0) * env}
        return fn
    O.extra.append(bob(0))
    K.extra.append(bob(5))
    K.step("f2", 8, 13, 234, lift=6)                 # MKR: on ayak kayar,
    K.mv(9, 16, x=258)                               # kalca gelir,
    K.step("f1", 14, 18, 280, lift=4)                # arka ayak toplanir
    O.step("f1", 12, 16, 86, lift=6)                 # I.G: arka ayak geri,
    O.mv(13, 20, x=110)                              # kalca,
    O.step("f2", 17, 21, 132, lift=4)                # on ayak
    stance(O, 24, 110, 1, feet=False)
    stance(K, 24, 258, -1, feet=False)

    # ================================================= 2. ilk karsilasma (26-50)
    # jab: on ayak one, kalca alcalip one; MKR basini geri atar
    O.step("f2", 26, 30, 170, lift=8, mode="o")
    O.mv(26, 30, "o", x=138, y=181, lean=14)
    O.k(27, h2=(28, -18), e2=105)
    O.aim(30, "h2", lambda: pt(K.body(27)[2], -10, 2), mode="l", elbow=90)
    O.k(33, h2=(28, -18), e2=105)
    K.mv(27, 30, "o", lean=-4, neck=-26)
    K.k(33, lean=6, neck=-10)
    # arka ayak toparlanir, kroşe: kol geride kurulur, bas hizasinda genis yayla doner
    O.step("f1", 31, 35, 114, lift=6)
    O.mv(30, 37, x=138, y=178)
    O.k(31, h1=(16, -24), e1=110)
    O.k(33, h1=(-58, -22), e1=170, lean=8)
    O.k(35, "l", h1=(14, -58), e1=-100, lean=14)
    O.k(37, "l", h1=(72, -30), e1=-60, lean=18)
    O.k(40, h1=(40, -8), e1=40, lean=14)
    O.k(43, h1=(16, -24), e1=110, lean=12)
    # MKR egilir: bas asagi-one yay cizer, sonra iceri adimla dogrulur
    K.k(31, y=177, lean=6, neck=-10)
    K.hold(31, "x")
    K.k(34, y=198, lean=20, neck=8, x=268)
    K.k(36, y=202, lean=26, neck=12, x=270)
    K.k(38, y=200, lean=20, neck=8, x=258)
    K.step("f2", 37, 41, 194, lift=6, mode="o")
    K.k(41, "o", x=220, y=186, lean=6, neck=-6)
    K.k(36, h1=(10, -10), e1=110, h2=(26, -20), e2=105)
    K.k(39, h1=(12, 38), e1=150)
    K.aim(42, "h1", lambda: pt(O.body(42)[3], 4, 6), mode="o", elbow=160)
    S.hold[42] = 2
    fx(42, lambda nid: burst(nid, "b42", pt(O.body(42)[3], 6, 0), 26, 1))
    fx(43, lambda nid: burst(nid, "b42", pt(O.body(42)[3], 6, 0), 34, 1, tr=150))
    K.k(46, h1=(20, -10), e1=110)
    K.k(50, h1=(16, -24), h2=(28, -18), e1=110, e2=105)
    # I.G one katlanir, ayaklari yerden biraz kesilir
    O.k(42, lean=12, neck=-8)
    O.hold(42, "x", "y", "f1", "f2")
    O.k(45, "o", lean=30, neck=0, y=168, x=124, f1=(104, G - 8), f2=(152, G - 8))
    O.k(45, h1=(24, 30), e1=120, h2=(30, 26), e2=120)
    O.k(48, y=176, lean=20, x=126, f1=(104, G), f2=(152, G))

    # ================================================= 3. seri yumruk (51-78)
    K.step("f2", 47, 51, 180, lift=5)
    K.step("f1", 49, 53, 258, lift=5)
    K.mv(47, 53, x=216, y=184, lean=10, neck=-4)
    K.k(74, x=213)
    O.k(51, lean=16, neck=8)
    O.k(55, lean=4, neck=-4, h1=(-12, 44), e1=150, h2=(6, 46), e2=120)
    hits = [53, 56, 59, 62, 64, 66, 68, 70] + list(range(71, 79))
    S.hits = hits
    rnd = random.Random(3)
    tg = {}
    for j, fh in enumerate(hits):
        tg[fh] = ("h2" if j % 2 == 0 else "h1", rnd.choice(("head", "chest", "head", "belly")),
                  (rnd.uniform(-5, 5), rnd.uniform(-7, 7)))

    def opoint(f, part, jit):
        face, J, head, belly = O.body(f)
        p = {"head": head, "chest": J[2], "belly": belly}[part]
        return (p[0] + 4 + jit[0], p[1] + jit[1])
    S.opoint = opoint
    chamber = {"h1": (14, -22), "h2": (22, -20)}
    for j, fh in enumerate(hits):
        if fh > 70:
            break
        hand, part, jit = tg[fh]
        K.k(fh - (2 if fh <= 62 else 1), **{hand: chamber[hand], "e" + hand[1]: 105})
        K.aim(fh, hand, (lambda f=fh, p=part, jj=jit: opoint(f, p, jj)), mode="o" if fh <= 62 else "l", elbow=95)
        K.k(fh + 1, **{hand: (40, -18)})
        K.k(fh, lean=12 if hand == "h1" else 9)
    K.k(71, h1=(26, -14), e1=100, h2=(34, -12), e2=100)        # hizli kisim: kollar yelpaze kopyalarinda
    K.k(78, h1=(26, -14), h2=(34, -12), lean=10)
    xo = 126.0
    O.hold(51, "x", "f1", "f2")
    for j, fh in enumerate(hits):                               # ayaklar azar azar geri kayar
        dx = -0.4 * (j + 1)
        O.k(fh, "o", x=xo + dx, f1=(104 + dx, G), f2=(152 + dx, G))
    xo += -0.4 * len(hits)

    def recoil(f):        # bas saga-sola sarsilir, govde her darbede geri teper
        if not 53 <= f <= 85:
            return {}
        out = {"neck": 0.0, "lean": 0.0}
        for j, fh in enumerate(hits):
            if fh <= f:
                k = f - fh
                out["neck"] += (15 if j % 2 else -11) * 0.45 ** k
                out["lean"] += -7 * 0.5 ** k
        return out
    O.extra.append(recoil)
    for f in list(range(64, 71, 2)) + list(range(71, 79)):
        fx(f, (lambda ff: (lambda nid: fan(nid, S, K, ff, tg)))(f))

    # ================================================= 4. son darbe (79-113)
    K.k(79, h1=(16, -14), h2=(26, -16))
    K.mv(79, 83, "o", x=226, lean=-8, chest=-10, neck=-6)
    K.k(83, "o", h1=(-38, -6), e1=100, h2=(26, -22), e2=100)
    K.k(84, "l", x=212, y=186, lean=6, chest=0, h1=(4, -34), e1=100)
    K.k(85, "l", x=200, y=188, lean=18, chest=4, neck=-8, h2=(8, -8), e2=110)
    K.aim(85, "h1", lambda: pt(O.body(85)[2], -4, 4), mode="l", elbow=90)
    fx(84, lambda nid: smear(nid, K))
    S.hold[85] = 2
    fx(85, lambda nid: burst(nid, "b85", pt(O.body(85)[2], 2, 2), 34, 2))
    fx(86, lambda nid: burst(nid, "b85", pt(O.body(85)[2], 2, 2), 44, 2, tr=160))
    O.hold(84, "lean", "neck", "h1", "h2")
    O.k(85, "l", lean=-6, neck=-24, h1=(-6, 24), h2=(4, 20))
    O.hold(85, "x", "y", "f1", "f2", "k1", "k2", "chest", "e1", "e2")
    # ucus: balistik yay; govde geriye yatar, kollar-bacaklar savrulur
    for tt in range(1, 15):
        f = 85 + tt
        u = tt / 14.0
        x = xo - 3.4 * tt
        y = min(255.0, 176 - 8 * tt + 0.974 * tt * tt)
        ln = -6 - 89 * u ** 0.8
        legs = 8 + 14 * math.sin(math.pi * u)
        f1 = pt((x, y), *[78 * c for c in fdir(1, 90 + ln - legs)])
        f2 = pt((x, y), *[72 * c for c in fdir(1, 90 + ln - legs - 16)])
        ha = 90 + ln - 80 - 20 * math.sin(math.pi * u)
        O.k(f, x=x, y=y, lean=ln, chest=-6, neck=-12 * (1 - u) - 6,
            f1=f1, f2=f2, k1=ln + 10, k2=ln + 10,
            h1=tuple(62 * c for c in (math.cos(math.radians(ha)), math.sin(math.radians(ha)))),
            h2=tuple(66 * c for c in (math.cos(math.radians(ha - 18)), math.sin(math.radians(ha - 18)))),
            e1=ha + 70, e2=ha + 70)
    # geriye takla: govde yere degerek doner, dizler gogse toplanir
    xr = xo - 3.4 * 14
    cx0 = xr + 32 * math.cos(math.radians(-185))
    for i in range(1, 9):
        f = 99 + i
        u = i / 8.0
        ln = -95 - 240 * (u * u * (3 - 2 * u) * 0.5 + u * 0.5)
        curl = 32 * math.sin(math.pi * u)
        O.k(f, "m", lean=ln, chest=curl, neck=curl * 0.8)
        rel = fdir(1, -90 + ln)
        O.k(f, x=cx0 - 45 * u - 32 * rel[0], y=ground_hip(O, f, ln, curl))
        w = min(1.0, i / 3.0)
        fa = (90 + ln - 8) * (1 - w) + (20 + ln) * w
        fo = pt((O.raw("x", f), O.raw("y", f)), *[(78 * (1 - w) + 34 * w) * c for c in fdir(1, fa)])
        O.k(f, f1=(fo[0], min(G, fo[1])), f2=(fo[0] + 6, min(G, fo[1] + 3)), k1=ln - 40, k2=ln - 40)
        hd = 90 + ln - 170
        O.k(f, h1=tuple(50 * c for c in (math.cos(math.radians(hd)), math.sin(math.radians(hd)))),
            h2=tuple(46 * c for c in (math.cos(math.radians(hd + 15)), math.sin(math.radians(hd + 15)))),
            e1=hd + 80, e2=hd + 80)
    # comelir, yerde kayip durur (bir el yerde fren)
    xc = cx0 - 45 - 14 - 8
    O.k(110, "o", x=xc + 6, y=226, lean=30, chest=8, neck=-16, f1=(xc - 10, G), f2=(xc + 26, G), k1=-20, k2=-20,
        h2=(26, 64), e2=60, h1=(-30, 40), e1=100)
    O.k(113, "o", x=xc, f1=(xc - 16, G), f2=(xc + 20, G), h2=(30, 70))

    # MKR yumrugu takip eder, gard'a doner, ayaklarini toplar
    K.k(88, x=204, lean=16, h1=(40, -16), e1=100)
    K.k(96, x=234, y=180, lean=8, chest=4, neck=-8, **GUARD)
    K.step("f1", 100, 104, 262, lift=4)
    K.step("f2", 104, 108, 212, lift=4)
    stance(K, 110, 236, -1, feet=False)

    # ================================================= 5. I.G'nin karsi saldirisi (114-160)
    O.hold(116, "x", "y", "lean", "chest", "neck", "h1", "h2")
    O.k(119, "o", x=xc + 14, y=172, lean=22, chest=4, neck=-8, h1=(-24, 30), h2=(24, 26), e1=100, e2=80)
    O.k(119, k1=12, k2=12)
    run = [(120, 124, "f1", 56, 42), (124, 128, "f2", 102, 88), (128, 132, "f1", 138, 124)]
    for (a, b, foot, fx_, hx) in run:
        O.step(foot, a, b, fx_, lift=16)
        O.k(b, "l" if b < 132 else "o", x=hx, y=176, lean=20)
        O.k(a + 2, y=170)
        sw = 1 if foot == "f1" else -1
        O.k(a + 2, h1=(26, 22) if sw < 0 else (-22, 30), h2=(26, 22) if sw > 0 else (-22, 30))
    # donen ters tekme: on ayak (f1) basar, sirt doner, arka bacak (f2) geriye yatay
    O.k(132, lean=14, h1=(12, 40), h2=(18, 38))
    O.k(133, h1=(2, 72), h2=(4, 72), y=172)
    O.hold(132, "f2")
    O.k(134, face=-1, x=130, lean=8, h1=(2, 72), h2=(4, 72))
    O.k(134, f2=(130, G - 20))
    O.k(136, "o", x=134, lean=34, neck=-24, f2=(156, 200), k2=80, h1=(-26, 24), h2=(-30, 14))
    kick = (214.0, 120.0)
    O.k(138, "l", x=136, lean=56, chest=6, neck=-34, f2=kick, k2=80, h1=(20, 20), h2=(-6, 30))
    O.k(141, "o", x=134, lean=36, neck=-20, f2=(160, 206), k2=80)
    O.k(143, f2=(150, G), lean=10, h1=(2, 72), h2=(4, 72), y=172)
    O.k(144, face=1, lean=10, chest=4, neck=-8, h1=(2, 72), h2=(4, 72))
    O.k(146, y=177, **GUARD)
    O.hold(144, "x", "f1", "f2")
    O.k(149, x=142)
    O.step("f2", 145, 148, 164, lift=6)
    O.step("f1", 146, 150, 120, lift=4)
    # MKR kollarini capraz bloklar, darbe onu geri iter, ayaklari kayar
    K.k(134, **GUARD)
    K.aim(137, "h1", (kick[0] - 6, kick[1] - 8), mode="o", elbow=150)
    K.aim(137, "h2", (kick[0] - 10, kick[1] + 6), mode="o", elbow=60)
    K.hold(137, "x", "lean")
    K.aim(138, "h1", (kick[0] - 4, kick[1] - 8), elbow=150)
    K.aim(138, "h2", (kick[0] - 8, kick[1] + 6), elbow=60)
    K.hold(138, "f1", "f2", "x", "lean")
    K.k(143, "o", x=254, lean=-4, f1=(280, G), f2=(230, G))
    K.k(147, lean=6, **GUARD)
    fx(138, lambda nid: burst(nid, "b138", (kick[0] - 2, kick[1]), 22, 3))
    fx(139, lambda nid: burst(nid, "b138", (kick[0] - 2, kick[1]), 30, 3, tr=150))
    # 4 hizli yumruk; MKR her birini on kollariyla savusturur, sonuncuyu yakalar
    punches = [151, 154, 157, 160]
    for j, fp in enumerate(punches):
        hand = "h2" if j % 2 == 0 else "h1"
        O.k(fp - 1, **{hand: (24, -20), "e" + hand[1]: 105})
        O.aim(fp, hand, (lambda f=fp, jj=j: pt(K.body(f)[1][2], -30, -10 if jj % 2 == 0 else 4)), mode="o",
              elbow=95)
        O.k(fp, lean=14 if hand == "h1" else 11)
        if j < 3:
            O.k(fp + 2, **{hand: (24, -20)})
            kh = "h2" if j % 2 == 0 else "h1"
            K.aim(fp, kh, (lambda f=fp, hh=hand: pt(O.joints(f)[8 if hh == "h2" else 7], 2, -3)), mode="o",
                  elbow=120)
            K.k(fp + 1, "o", **{kh: (34, -42) if j % 2 == 0 else (36, 8), "e" + kh[1]: 120})
            K.k(fp + 2, **{kh: GUARD[kh], "e" + kh[1]: GUARD["e" + kh[1]]})
    O.k(150, lean=10)

    # ================================================= 6. MKR isi tersine cevirir (160-203)
    K.aim(160, "h1", lambda: pt(O.joints(160)[7], 2, 0), mode="o", elbow=110)
    O.aim(163, "h1", lambda: pt(K.body(163)[1][2], -30, 10), mode="i")
    O.aim(166, "h1", lambda: pt(K.body(166)[1][2], -28, 12))
    for f in (163, 166):
        K.aim(f, "h1", (lambda f=f: O.joints(f)[7]), elbow=110)
    O.hold(160, "x", "lean")
    O.k(164, "i", x=194, lean=26, neck=-4)
    O.step("f2", 160, 164, 212, lift=6)
    O.step("f1", 162, 166, 164, lift=4)
    K.hold(160, "x", "lean")
    K.k(163, x=258, lean=-6)
    K.k(166, "l", x=252, lean=-4)
    K.hold(162, "f2")
    K.k(166, "l", f2=knee_up((252, 177), -1, -35, 115), k2=-35)
    S.hold[166] = 2
    fx(166, lambda nid: burst(nid, "b166", pt(O.body(166)[3], 10, 2), 26, 4))
    fx(167, lambda nid: burst(nid, "b166", pt(O.body(166)[3], 10, 2), 34, 4, tr=150))
    O.k(166, "o", lean=48, neck=18, y=170, h2=(26, 26), e2=100)
    O.hold(165, "y")
    O.k(170, lean=24, neck=-6, y=176, x=186)
    # MKR birakir, ayagini indirir; orijinal kurulma pozu
    K.k(169, f2=(230, G - 6), k2=10)
    K.step("f1", 167, 171, 287, lift=4)
    dK = (24.0, 0.0)
    from_pose(K, 173, B1, -1, (dK[0], -35), swap_legs=True, f1=(287, G))
    from_pose(K, 177, B1, -1, (dK[0], -35), swap_legs=True, f1=(287, G))
    from_pose(K, 183, B2, -1, (dK[0], 4), swap_legs=True, f1=(287, G))
    from_pose(K, 187, B3, -1, (dK[0], -1), swap_legs=True, f1=(287, G))
    from_pose(K, 190, B3, -1, (dK[0], -1), swap_legs=True, f1=(287, G))
    from_pose(K, 193, B4, -1, (dK[0], -1), "i", swap_legs=True, f1=(287, G))
    from_pose(K, 196, B5, -1, (3.5, 18), "l", swap_legs=True)
    S.hold[196] = 2
    O.step("f1", 167, 171, 146, lift=4)
    O.step("f2", 169, 173, 224, lift=4)
    from_pose(O, 173, A1, 1, (24, 0))
    from_pose(O, 177, A1, 1, (24, 0))
    from_pose(O, 183, A2, 1, (36, 12))
    from_pose(O, 187, A3, 1, (36, 9))
    from_pose(O, 194, A3, 1, (36, 9))
    O.k(196, "l", lean=O.raw("lean", 194) - 10, neck=-16)
    fx(196, lambda nid: burst(nid, "b196", K.joints(196)[7], 30, 5))
    fx(197, lambda nid: burst(nid, "b196", K.joints(196)[7], 40, 5, tr=150))
    # I.G yere iner, sersem geri sendeler
    O.k(199, "o", x=160, y=178, lean=-36, neck=-20, f2=(206, G), k2=12, h1=(-16, 40), e1=150, h2=(30, 24), e2=80)
    O.hold(199, "f1")
    O.step("f1", 199, 203, 122, lift=5)
    O.k(203, x=144, lean=-28, neck=-10)
    O.step("f2", 203, 206, 160, lift=5)
    O.k(206, x=138, lean=-32, neck=-14, h1=(-12, 42), h2=(32, 18))
    # MKR iner (ayaklar yere), comelir
    K.k(199, "o", x=234, y=184, f2=(176, G), f1=(294, G), lean=10, neck=-8)
    K.k(203, "o", x=238, y=198, lean=30, chest=6, neck=-18, h1=(-34, 22), e1=160, h2=(-26, 28), e2=160, k1=20, k2=20)
    S.VIB = (204, 205)
    S.TRAIL, S.FLASH = 206, 207
    K.k(205, x=238, y=198)
    # atilim pozu (yalnizca izdeki kopyalar)
    K.k(206, x=120, y=196, lean=62, chest=0, neck=-34, h1=(-56, 10), e1=120, h2=(-50, 22), e2=120,
        f2=(84, G - 6), f1=(200, G - 30), k1=-10, k2=10)

    # ================================================= 8. bitis
    LAND = 208
    xe = -60.0
    S.LAND, S.XE = LAND, xe
    dB = (xe - 210, 0.0)
    from_pose(K, LAND, B8, -1, dB, swap_legs=True, y=171.5 - 6)
    from_pose(K, LAND + 2, B8, -1, dB, "o", swap_legs=True)
    from_pose(K, LAND + 8, B8, -1, dB, swap_legs=True)
    from_pose(K, LAND + 15, B9, -1, dB, swap_legs=True)
    K.step("f1", LAND + 15, LAND + 23, xe + 26, lift=0)
    K.k(LAND + 18, h1=(-52, 30), e1=110, h2=(30, -8), e2=-60)
    K.k(LAND + 21, x=xe + 4, y=175, lean=18, h1=(-14, 64), e1=150, h2=(12, 62), e2=170, k1=12, k2=12)
    K.k(LAND + 28, x=xe + 4, y=174, lean=-2, chest=2, neck=-10, h1=(-4, 76), h2=(6, 76), e1=170, e2=170)
    K.k(LAND + 35, neck=-18, h2=(26, -70), e2=40, h1=(-4, 54))
    K.k(LAND + 46, neck=-18, h2=(26, -70))
    S.O_FREEZE = LAND + 8
    S.O_GONE = LAND + 20
    S.N = LAND + 46

    O.resolve()
    K.resolve()
    return O, K, S


def ground_hip(fig, f, lean, curl):
    """Yuvarlanirken govdenin en alt noktasi yere degsin: kalca yuksekligi."""
    face = 1
    a0 = -90 + lean
    a1, a2 = a0 + curl, a0 + curl * 1.8
    p, low = (0.0, 0.0), 8.0
    for L, a in ((32, a0), (32, a1), (33, a2)):
        d = fdir(face, a)
        q = (p[0] + L * d[0], p[1] + L * d[1])
        low = max(low, q[1] + 8)
        p = q
    d = fdir(face, a2)
    head = (p[0] - 10 * d[0], p[1] - 10 * d[1])
    low = max(low, head[1] + 10)
    return G - low


# ------------------------------------------------------------------ efektler
def burst(nid, key, p, size, seed, tr=0):
    """Darbe yildizi: kisa kalin isinlar."""
    r = random.Random(seed)
    out = []
    for m in range(7):
        a = 2 * math.pi * m / 7 + r.uniform(-0.25, 0.25)
        r0, r1 = size * 0.45, size * r.uniform(0.85, 1.15)
        q0 = (p[0] + r0 * math.cos(a), p[1] + r0 * math.sin(a))
        q1 = (p[0] + r1 * math.cos(a), p[1] + r1 * math.sin(a))
        out.append(line(nid((key, m)), q0, q1, 3.0, (0, 0, 0), tr))
    return out


def fan(nid, S, K, f, tg):
    """Seri yumrukta kollarin yari saydam kopyalari (hizli kisimda yelpaze)."""
    out = []
    face, Jb, _, _ = K.body(f)
    fast = f >= 71
    r = random.Random(f * 7)
    n = 5 if fast else 2
    for m in range(n):
        for hand in ("h1", "h2"):
            if not fast and tg.get(f, ("",))[0] != hand:
                continue
            part = r.choice(("head", "chest", "belly", "chest"))
            p = S.opoint(f, part, (r.uniform(-6, 10), r.uniform(-26, 22)))
            if not fast:
                q = K.joints(f)[7 if hand == "h1" else 8]
                p = (q[0] + 10 * (m + 1), q[1] + (m * 2 - 1) * 9)
            el, fi = ik(Jb[2], p, 38, 40, face, ARM)
            tr = (140 + 22 * m) if fast else (160 + 40 * m)
            col = (0x30, 0x30, 0x30)
            out.append(line(nid(("fan", hand, m, 0)), Jb[2], el, 14, col, tr))
            out.append(line(nid(("fan", hand, m, 1)), el, fi, 14, col, tr))
    return out


def smear(nid, K):
    """Dev yumrugun smear karesi: kolun gectigi yol yari saydam kopyalarla."""
    f = 84
    face, Jb, _, _ = K.body(f)
    J = K.joints(f)
    out = []
    back = (Jb[2][0] - 34 * face, Jb[2][1] - 6)
    fwd = (Jb[2][0] + 76 * face, Jb[2][1] - 30)
    for m, u in enumerate((0.15, 0.4, 0.65, 0.9)):
        p = (back[0] + (fwd[0] - back[0]) * u, back[1] + (fwd[1] - back[1]) * u)
        el, fi = ik(Jb[2], p, 38, 40, face, ARM)
        tr = 200 - 30 * m
        out.append(line(nid(("sm", m, 0)), Jb[2], el, 14, (0x20, 0x20, 0x20), tr))
        out.append(line(nid(("sm", m, 1)), el, fi, 14, (0x20, 0x20, 0x20), tr))
    tip = J[7]
    for m, (dy, L) in enumerate(((-4, 60), (3, 80), (9, 50))):
        out.append(line(nid(("sml", m)), (tip[0] - face * L, tip[1] + dy), (tip[0] - face * 8, tip[1] + dy),
                        2.5, (0x40, 0x40, 0x40), 120))
    return out


# ------------------------------------------------------------------ kareler
def frames_new():
    O, K, S = build()
    ids = {}

    def nid(key):
        if key not in ids:
            ids[key] = 90000 + len(ids)
        return ids[key]

    CAM1 = cam_at(160.0)
    CAM2 = cam_at(S.XE + 40.0)
    out = []
    view = (160.0 - 200 * ZOOM, 160.0 + 200 * ZOOM)
    for t in range(S.N + 1):
        JO, JK = O.joints(t), K.joints(t)
        if t < S.VIB[0]:
            insts = [inst_from(JO, IG_ID, IG_COL), inst_from(JK, MKR_ID, BLACK)]
        elif t <= S.VIB[1]:                                   # uc kopya titresir
            w = 8 if t == S.VIB[0] else 14
            insts = [inst_from(JO, IG_ID, IG_COL),
                     inst_from(JK, nid("v1"), (0x40, 0x40, 0x40), 150, dx=-w),
                     inst_from(JK, nid("v2"), (0x40, 0x40, 0x40), 150, dx=w),
                     inst_from(JK, MKR_ID, (0x20, 0x20, 0x20), 60 + 30 * (t - S.VIB[0]))]
        elif t < S.LAND:                                      # iz ve parlama
            flash = t == S.FLASH
            JO = O.joints(S.TRAIL)
            insts = [inst_from(JO, IG_ID, IG_COL, 150 if flash else 0)]
            JD = K.joints(S.TRAIL)
            n = 11
            for i in range(n):
                x = view[0] + 10 + (view[1] - view[0] - 20) * i / (n - 1)
                k = min(1.0, abs(x - 160.0) / 230.0)
                tr = int(20 + 205 * k) if not flash else int(170 + 80 * k)
                col = tuple(int(0x14 + 0x80 * k) for _ in range(3))
                insts.append(inst_from(JD, nid(("tr", i)), col, min(250, tr), dx=x - JD[0][0]))
            r = random.Random(t)
            for m in range(12):                               # hiz cizgileri
                y = r.uniform(40, 255)
                x0 = r.uniform(view[0], view[1] - 120)
                insts.append(line(nid(("sp", m)), (x0, y), (x0 + r.uniform(70, 180), y), 2.0,
                                  (0x70, 0x70, 0x70), 110 if not flash else 200))
        else:
            insts = []
            if t < S.O_GONE:                                  # I.G donar, sonra yavasca solar
                u = max(0.0, (t - S.O_FREEZE) / (S.O_GONE - S.O_FREEZE))
                u = u * u * (3 - 2 * u)
                insts.append(inst_from(O.joints(S.TRAIL), IG_ID, IG_COL, int(250 * u)))
            insts.append(inst_from(JK, MKR_ID, BLACK))
        for fn in S.fx.get(t, []):
            insts += fn(nid)
        cam = CAM1 if t < S.LAND else CAM2
        fr = Frame(insts, tween=1, background=0, camera=cam)
        out.append(fr)
        for _ in range(S.hold.get(t, 0)):                     # hit-stop: kare donar
            out.append(Frame(list(insts), tween=1, background=0, camera=cam))
    return out


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "MKR_vs_IG_MAIN.piv"
    anim = Animation.load_piv(src)
    n0 = len(anim.frames)
    new = frames_new()
    anim.frames.extend(new)
    out = os.path.join(ROOT, "cikti", "MKR_vs_IG_deneme.piv")
    anim.save_piv(out)
    back = Animation.load_piv(out)
    assert back.to_bytes() == anim.to_bytes()
    print(out, f"{n0} + {len(new)} kare (yeni kareler {n0 + 1}-{n0 + len(new)}, {len(new) / 18:.1f} sn)")
