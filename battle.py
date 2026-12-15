"""
Savas sahnesi: kahraman (pelerin + kalkan + kilic) vs kara sovalye (boynuzlu migfer + balta).

    python3 battle.py  ->  cikti/savas.piv, cikti/onizleme_savas.gif

Yapi
  Rig        : isimli parcalardan Pivot figuru kurar (ebeveyn = baska parcanin ucu)
  solve()    : kontrol pozundan (derece, saga bakan cerceve) tum parca acilarini uretir;
               sola bakan karakter icin acilar aynalanir (a -> 180 - a)
  Track      : zamanli anahtar pozlar + yumusatma (easing) ile her an icin poz
  Efektler   : kilic izi, kivilcim, flas, toz, kor, ok, duman, sancak
  Kamera     : odak takibi, yakinlasma, darbe sarsintisi, katman paralaksi
  Saydamlik  : Pivot'un figur opakligi (0 = opak, 255 = gorunmez) ile solan efektler
"""
import math
import os
import random

from PIL import Image, ImageDraw

from pivot_format import Animation, Figure, Frame, Instance, Segment, wrap_angle

W, H = 640, 360
FPS = 24
GROUND = 305.0
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cikti")
D = math.radians
rnd = random.Random(7)


def gradient_bytes(top, bottom):
    """Pivot gradyan arka plani (tur 3): ust renk, alt renk, dikey."""
    def argb(c):
        return bytes([c[2], c[1], c[0], 255])
    return b"\x03" + argb(top) + argb(bottom) + bytes.fromhex("0000003f000000000000003f21297f3f")


SKY_TOP, SKY_BOTTOM = (52, 28, 58), (246, 146, 72)


# =============================================================== RIG
class Rig:
    def __init__(self, name):
        self.name = name
        self.parts = []          # (isim, ebeveyn eklem, uzunluk, kalinlik, renk, tur, dolgu)
        self.index = {}

    def add(self, name, parent, length, width, color, kind=0, fill=0):
        pj = 0 if parent == "root" else self.index[parent] + 1
        self.index[name] = len(self.parts)
        self.parts.append((name, pj, float(length), float(width), color, kind, fill))
        return self

    def figure(self, draw_names, angles=None, name=None):
        names = [p[0] for p in self.parts]
        assert sorted(draw_names) == sorted(names), set(names) ^ set(draw_names)
        z = [0] * len(names)
        for pos, nm in enumerate(draw_names):
            z[self.index[nm]] = pos
        angles = angles or [0.0] * len(names)
        segs = [Segment(pj, L, angles[i], w, kind=k, fill=f, color=c)
                for i, (_, pj, L, w, c, k, f) in enumerate(self.parts)]
        return Figure(name or self.name, segs, z)

    def joints(self, root, ang_deg):
        pts = {0: root}
        for i, (nm, pj, L, *_r) in enumerate(self.parts):
            a = D(ang_deg[nm])
            x, y = pts[pj]
            pts[i + 1] = (x + L * math.cos(a), y + L * math.sin(a))
        return pts


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)


def mixc(c, d, t):
    return tuple(int(c[i] + (d[i] - c[i]) * t) for i in range(3))


# ---------------------------------------------------------------- karakterler
def warrior_rig(name, *, skin, shirt, pants, boots, hair, cape=None, weapon="sword",
                shield=False, helmet=None, horns=None, eye=(20, 20, 20), bulk=1.0,
                band=None, steel=(205, 210, 220), wood=(110, 70, 40), gold=(225, 180, 60)):
    r = Rig(name)
    far = 0.78
    tw = 15 * bulk
    r.add("torso1", "root", 28, tw, shirt)
    r.add("torso2", "torso1", 28, tw + 1, shirt)
    r.add("neck", "torso2", 24, 11, skin)
    r.add("eyec", "neck", 11.4, 1, skin)             # gizli tasiyici
    r.add("head", "neck", 22, 22, skin, 1, 1)
    r.add("eye", "eyec", 1.5, 4.5, eye, 1, 1)
    if helmet:
        r.add("hair", "neck", 10, 26, helmet, 1, 1)
        r.add("visor", "neck", 14, 6, shade(helmet, 0.8))
    else:
        r.add("hair", "neck", 9, 23, hair, 1, 1)
    if horns:
        r.add("horn1", "neck", 15, 6, horns)
        r.add("horn1b", "horn1", 9, 4, horns)
        r.add("horn2", "neck", 15, 6, shade(horns, 0.85))
        r.add("horn2b", "horn2", 9, 4, shade(horns, 0.85))
    if band:
        r.add("band1", "neck", 13, 4, band)
        r.add("band2", "band1", 12, 3, band)
    if cape:
        r.add("cape1", "torso2", 24, 18, cape)
        r.add("cape2", "cape1", 22, 15, shade(cape, 0.92))
        r.add("cape3", "cape2", 18, 11, shade(cape, 0.85))
    r.add("ua_f", "torso2", 33, 12 * bulk, shade(shirt, far))
    r.add("fa_f", "ua_f", 32, 11 * bulk, shade(skin, far))
    r.add("ua_n", "torso2", 33, 12 * bulk, shirt)
    r.add("fa_n", "ua_n", 32, 11 * bulk, skin)
    r.add("th_f", "root", 44, 14 * bulk, shade(pants, far))
    r.add("sh_f", "th_f", 44, 13 * bulk, shade(pants, far))
    r.add("ft_f", "sh_f", 13, 10, shade(boots, far))
    r.add("th_n", "root", 44, 14 * bulk, pants)
    r.add("sh_n", "th_n", 44, 13 * bulk, pants)
    r.add("ft_n", "sh_n", 13, 10, boots)
    if bulk > 1.0:
        r.add("pad", "torso2", 3, 18 * bulk, shade(shirt, 1.25), 1, 1)
    if shield:
        r.add("shc", "fa_f", 14, 1, (90, 60, 35))
        r.add("shield", "shc", 28, 9, (150, 150, 160), 1, 1)
        r.add("shc2", "fa_f", 9, 1, (150, 40, 40))
        r.add("emblem", "shc2", 18, 5, (170, 35, 35), 1, 1)
    if weapon == "sword":
        r.add("pommel", "fa_n", 9, 6, wood)
        r.add("blade", "fa_n", 62, 5, steel)
        r.add("guard1", "fa_n", 9, 5, gold)
        r.add("guard2", "fa_n", 9, 5, gold)
    elif weapon == "axe":
        r.add("hback", "fa_n", 20, 6, wood)
        r.add("handle", "fa_n", 50, 6, wood)
        r.add("axe1", "handle", 17, 17, (150, 150, 160))
        r.add("axe2", "handle", 9, 8, (120, 120, 130))
    return r


def draw_order(r: Rig):
    names = [p[0] for p in r.parts]
    order = []
    for nm in ["cape3", "cape2", "cape1", "ua_f", "fa_f", "th_f", "sh_f", "ft_f",
               "torso1", "torso2", "pad", "neck", "band2", "band1", "eyec", "head", "eye",
               "hair", "visor", "horn2b", "horn2", "horn1b", "horn1",
               "th_n", "sh_n", "ft_n", "shc", "shield", "shc2", "emblem",
               "hback", "handle", "axe2", "axe1", "ua_n", "fa_n",
               "pommel", "blade", "guard1", "guard2"]:
        if nm in names:
            order.append(nm)
    return order


# ---------------------------------------------------------------- poz cozucu
CONTROLS = ["torso", "tilt", "ua_f", "fa_f", "ua_n", "fa_n",
            "th_f", "sh_f", "th_n", "sh_n", "w", "x", "hy", "cape", "spin"]


def solve(r: Rig, p, t, facing=1):
    """Kontrol pozu (derece, saga bakan) -> {parca: mutlak aci}"""
    a = {}
    torso = p["torso"]
    a["torso1"] = torso
    a["torso2"] = torso
    neck = torso + p["tilt"]
    a["neck"] = neck
    a["head"] = neck + 180
    a["eyec"] = neck + 180 - 38
    a["eye"] = neck
    a["hair"] = neck - 8
    a["visor"] = neck + 180 - 60
    a["horn1"] = neck + 50
    a["horn1b"] = neck + 15
    a["horn2"] = neck + 35
    a["horn2b"] = neck + 5
    flap = math.sin(t * 9.0)
    a["band1"] = neck + 180 + 70 + 10 * flap
    a["band2"] = a["band1"] - 25 + 18 * math.sin(t * 9.0 - 1.2)
    cape = p.get("cape", 0.0)          # 0 = sarkik, 1 = savrulan
    c1 = torso + 180 + 14 + 55 * cape + 5 * math.sin(t * 5.0)
    a["cape1"] = c1
    a["cape2"] = c1 + 12 + 20 * cape * math.sin(t * 7.0 - 0.8) + 4 * math.sin(t * 4.0)
    a["cape3"] = a["cape2"] + 10 + 25 * cape * math.sin(t * 7.0 - 1.6) + 5 * math.sin(t * 4.0 - 1)
    for k in ("ua_f", "fa_f", "ua_n", "fa_n", "th_f", "sh_f", "th_n", "sh_n"):
        a[k] = p[k]
    a["ft_f"] = p["sh_f"] - 90 + 8
    a["ft_n"] = p["sh_n"] - 90 + 8
    a["pad"] = torso
    w = p["w"]
    a["pommel"] = w + 180
    a["blade"] = w
    a["guard1"] = w + 90
    a["guard2"] = w - 90
    a["hback"] = w + 180
    a["handle"] = w
    a["axe1"] = w + 90
    a["axe2"] = w - 90
    a["shc"] = a["fa_f"] + 90
    a["shield"] = a["shc"] + 180
    a["shc2"] = a["fa_f"] + 90
    a["emblem"] = a["shc2"] + 180
    spin = p.get("spin", 0.0)
    out = {}
    for nm, *_ in r.parts:
        v = a[nm] + spin
        out[nm] = v if facing > 0 else 180 - v
    return out


def grounded(r: Rig, ang, x):
    pts = r.joints((x, 0.0), ang)
    body = ("sh_f", "sh_n", "ft_f", "ft_n", "torso1", "torso2", "neck", "fa_f", "fa_n")
    low = max(pts[r.index[n] + 1][1] for n in body)
    low = max(low, 0.0)
    return GROUND - low - 5


# ---------------------------------------------------------------- anahtar kareler
def ease(kind, u):
    u = max(0.0, min(1.0, u))
    if kind == "lin":
        return u
    if kind == "in":
        return u * u * u
    if kind == "out":                 # hizli baslar, yavas biter (vurus)
        return 1 - (1 - u) ** 3
    if kind == "snap":
        return 1 - (1 - u) ** 5
    if kind == "back":                # hafif tasma
        s = 1.7
        u -= 1
        return u * u * ((s + 1) * u + s) + 1
    return u * u * (3 - 2 * u)        # "io"


class Track:
    def __init__(self, start_pose):
        self.keys = [(0.0, dict(start_pose), "io")]

    def key(self, t, pose, kind="io", **changes):
        p = dict(self.keys[-1][1]) if pose is None else dict(pose)
        if pose is not None and "x" not in pose:
            p["x"] = self.keys[-1][1]["x"]
        p.update(changes)
        self.keys.append((t, p, kind))
        return self

    def hold(self, t):
        return self.key(t, None, "lin")

    def at(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return dict(ks[0][1])
        for (t0, p0, _), (t1, p1, kind) in zip(ks, ks[1:]):
            if t <= t1:
                u = ease(kind, (t - t0) / max(1e-9, t1 - t0))
                return {k: p0.get(k, 0.0) + (p1.get(k, 0.0) - p0.get(k, 0.0)) * u
                        for k in set(p0) | set(p1)}
        return dict(ks[-1][1])


def P(base, **kw):
    d = dict(base)
    d.update(kw)
    return d


# saga bakan cercevede temel pozlar (derece; 0 saga, -90 yukari, 90 asagi)
GUARD = dict(torso=-82, tilt=-4, ua_f=70, fa_f=5, ua_n=75, fa_n=-25, w=-55,
             th_f=118, sh_f=100, th_n=62, sh_n=92, hy=0, cape=0.1, spin=0)
STAND = dict(torso=-90, tilt=0, ua_f=95, fa_f=90, ua_n=80, fa_n=60, w=40,
             th_f=100, sh_f=92, th_n=80, sh_n=88, hy=0, cape=0, spin=0)


# =============================================================== KOREOGRAFI
def choreography():
    hero = Track(P(GUARD, x=170))
    foe = Track(P(GUARD, x=470, ua_n=40, fa_n=-40, w=-100, torso=-86, ua_f=80, fa_f=60))
    events = []          # (zaman, tur, veri)

    # --- 0.0-1.6 nefes / tehdit
    hero.key(0.8, None, "io", torso=-84, ua_n=78, fa_n=-22).key(1.6, None, "io", torso=-81, ua_n=74)
    foe.key(0.7, None, "io", torso=-80, tilt=-12, ua_n=10, fa_n=-70, w=-120)       # baltayi omuzla
    foe.key(1.3, None, "back", torso=-95, tilt=8, ua_n=-60, fa_n=-110, w=-150)      # kukre
    foe.key(1.6, None, "io", torso=-84, tilt=0, ua_n=30, fa_n=-40, w=-90)

    # --- 1.6-2.35 kara sovalye kosarak saldiriyor (3 adim)
    run_x = [470, 430, 385, 340, 300]
    for i, tt in enumerate([1.75, 1.9, 2.05, 2.2]):
        stride = 1 if i % 2 == 0 else -1
        foe.key(tt, None, "lin", x=run_x[i + 1], torso=-62, tilt=-8,
                th_n=90 - 45 * stride, sh_n=90 - 25 * stride + (40 if stride < 0 else 0),
                th_f=90 + 45 * stride, sh_f=90 + 25 * stride + (40 if stride > 0 else 0),
                ua_n=-70, fa_n=-115, w=-160, ua_f=60 + 30 * stride, fa_f=20, cape=0.9)
        events.append((tt, "dust", run_x[i + 1]))
    hero.key(2.1, None, "io", torso=-78, th_f=125, th_n=55, ua_f=40, fa_f=-40)       # kalkan hazir

    # --- 2.35-2.55 tepeden balta darbesi -> kalkan blogu
    foe.key(2.35, None, "in", x=290, torso=-55, tilt=-10, ua_n=-90, fa_n=-150, w=-200,
            th_n=50, sh_n=95, th_f=130, sh_f=115, cape=1.0)
    foe.key(2.5, None, "snap", x=282, torso=-35, tilt=5, ua_n=20, fa_n=10, w=-20,
            th_n=45, sh_n=100, th_f=135, sh_f=120)
    hero.key(2.42, None, "out", x=172, ua_f=-30, fa_f=-70, torso=-75, tilt=6, th_f=130, sh_f=115,
             th_n=50, sh_n=95, w=-90, ua_n=95, fa_n=40)
    hero.key(2.55, None, "out", x=160, torso=-95, tilt=10, th_f=140, sh_f=125, cape=0.8)
    events.append((2.5, "clash", (230, 200)))

    # --- 2.55-3.15 kalkan itisi
    hero.key(2.8, None, "in", x=150, torso=-100, ua_f=110, fa_f=80, th_f=110, th_n=70)
    hero.key(2.98, None, "snap", x=215, torso=-60, tilt=-10, ua_f=-5, fa_f=-5, th_f=135, sh_f=120,
             th_n=40, sh_n=85, cape=1.0)
    foe.key(2.9, None, "io", x=285, torso=-60, ua_n=-20, fa_n=-80, w=-140)
    foe.key(3.1, None, "out", x=360, torso=-115, tilt=12, ua_n=-80, fa_n=-150, w=-200,
            ua_f=-30, fa_f=-60, th_f=95, th_n=55, sh_n=70, cape=0.8)
    events.append((2.98, "hit", (262, 225)))

    # --- 3.15-3.75 kilic kombosu 1: yukselen capraz kesis
    hero.key(3.3, None, "in", x=235, torso=-70, ua_n=120, fa_n=150, w=150, ua_f=60, fa_f=10,
             th_f=120, sh_f=105, th_n=60, sh_n=92, cape=0.5)                                    # hazirlik
    hero.key(3.45, None, "snap", x=262, torso=-80, tilt=-12, ua_n=-60, fa_n=-80, w=-110,
             th_f=128, sh_f=110, th_n=50, sh_n=95, cape=0.9)                                    # vurus
    foe.key(3.35, None, "io", x=365, torso=-90, tilt=0, ua_n=40, fa_n=-40, w=-80, ua_f=60, fa_f=20,
            th_f=110, th_n=70, sh_n=92)
    foe.key(3.45, None, "out", x=368, torso=-98, ua_n=10, fa_n=-60, w=-95)                     # sap ile karsila
    events.append((3.45, "clash", (330, 172)))

    # --- kombo 2: yatay geri kesis
    hero.key(3.6, None, "in", x=268, torso=-95, ua_n=-110, fa_n=-150, w=-190, cape=0.6)
    hero.key(3.72, None, "snap", x=290, torso=-72, ua_n=40, fa_n=15, w=10, cape=1.0)
    foe.key(3.62, None, "io", x=378, torso=-110, tilt=-15)
    foe.key(3.74, None, "out", x=398, torso=-128, tilt=-20, ua_n=70, fa_n=20, w=-60, th_n=70, sh_n=80)  # geri kacar
    events.append((3.72, "whiff", None))

    # --- 3.75-4.6 alcak balta supurmesi, kahraman ustunden ziplar
    foe.key(3.95, None, "in", x=392, torso=-75, tilt=0, ua_n=-130, fa_n=-170, w=-210,
            th_f=125, sh_f=110, th_n=55, sh_n=95, cape=0.6)
    foe.key(4.15, None, "snap", x=382, torso=-45, ua_n=50, fa_n=30, w=20, th_n=40, sh_n=100, cape=1.0)
    foe.key(4.45, None, "out", x=382, torso=-60, ua_n=120, fa_n=150, w=170)                    # takip
    hero.key(3.95, None, "in", x=280, torso=-65, th_f=60, sh_f=140, th_n=20, sh_n=150, ua_n=60,
             fa_n=10, w=-40, ua_f=80, fa_f=30)                                                  # comel
    hero.key(4.12, None, "out", x=285, hy=70, torso=-80, th_f=10, sh_f=150, th_n=-10, sh_n=140,
             ua_n=-40, fa_n=-80, w=-120, cape=1.0)
    hero.key(4.35, None, "io", x=292, hy=100, spin=-180, torso=-70)
    hero.key(4.6, None, "in", x=298, hy=0, spin=-360, torso=-75, th_f=120, sh_f=150, th_n=50, sh_n=140,
             ua_n=60, fa_n=0, w=-40)
    events.append((4.15, "whoosh", None))
    events.append((4.6, "dust", 300))

    # --- 4.6-5.3 dusen kahraman tekme: kara sovalye geri savrulur
    hero.key(4.75, None, "out", x=300, spin=-360, th_f=118, sh_f=100, th_n=62, sh_n=92, torso=-82)
    hero.key(4.9, None, "in", x=298, torso=-100, th_n=40, sh_n=10, ua_n=110, fa_n=70, w=30)   # diz cek
    hero.key(5.02, None, "snap", x=305, torso=-110, th_n=-5, sh_n=-5, cape=1.0)                 # tekme
    hero.key(5.3, None, "io", x=300, torso=-82, th_n=62, sh_n=92, ua_n=75, fa_n=-25, w=-55, cape=0.4)
    foe.key(4.9, None, "io", x=380, torso=-85, ua_n=40, fa_n=-30, w=-70)
    foe.key(5.05, None, "out", x=392, torso=-125, tilt=25, ua_f=-60, fa_f=-90, ua_n=-50, fa_n=-80,
            w=-150, th_n=60, sh_n=60, cape=1.0)
    foe.key(5.35, None, "out", x=445, torso=-100, tilt=10, th_f=125, sh_f=110, th_n=60, sh_n=90,
            ua_f=60, fa_f=40, ua_n=30, fa_n=-40, w=-90, cape=0.5)
    events.append((5.02, "hit", (378, 228)))
    events.append((5.35, "dust", 445))

    # --- 5.3-6.3 ofke: buyuk hazirlik ve hucum
    foe.key(5.75, None, "io", x=448, torso=-105, tilt=-20, ua_n=-100, fa_n=-150, w=-210,
            ua_f=-110, fa_f=-130, th_f=115, th_n=65, cape=0.3)                                   # bagir
    foe.key(5.95, None, "in", x=444, torso=-100, tilt=-10)
    foe.key(6.25, None, "out", x=368, torso=-55, tilt=-5, ua_n=-95, fa_n=-160, w=-215,
            ua_f=40, fa_f=0, th_n=45, sh_n=100, th_f=135, sh_f=125, cape=1.0)
    hero.key(5.8, None, "io", torso=-80, ua_n=100, fa_n=140, w=160, ua_f=50, fa_f=0)            # kilic arkada
    events.append((5.75, "roar", None))

    # --- 6.25-7.3 AGIR CEKIM final: kahraman sovalyenin icinden gecerek keser
    hero.key(6.35, None, "in", x=290, torso=-62, tilt=-6, th_f=150, sh_f=150, th_n=30, sh_n=120,
             ua_n=120, fa_n=170, w=175, ua_f=60, fa_f=20, cape=0.7)                             # yay gibi gerin
    hero.key(6.6, None, "snap", x=448, torso=-40, tilt=-25, ua_n=-10, fa_n=10, w=20, ua_f=150,
             fa_f=170, th_f=165, sh_f=150, th_n=20, sh_n=95, cape=1.0)                         # gecis
    hero.key(7.0, None, "out", x=462, torso=-55, tilt=-15, ua_n=40, fa_n=60, w=80, th_f=150, sh_f=130,
             th_n=35, sh_n=95)                                                                   # takip, dizde
    foe.key(6.45, None, "snap", x=360, torso=-30, ua_n=40, fa_n=50, w=60, th_n=40, sh_n=110)  # bos vurus
    foe.key(6.62, None, "out", x=358, torso=-110, tilt=30, ua_f=-40, fa_f=-80, ua_n=-30, fa_n=-60,
            w=-100, th_n=70, sh_n=85, th_f=110, sh_f=100)                                      # isabet: geri esner
    events.append((6.58, "finisher", (362, 185)))

    # --- 7.0-8.0 cokus: once dizler, sonra yuzustu
    foe.key(7.15, None, "io", x=356, torso=-100, tilt=25, ua_n=60, fa_n=100, w=150, ua_f=80, fa_f=100)
    foe.key(7.45, None, "in", x=350, torso=-70, tilt=35, th_n=20, sh_n=95, th_f=100, sh_f=170,
            ua_n=85, fa_n=95, w=170, ua_f=95, fa_f=100, cape=0.0)                               # diz cok
    foe.key(7.75, None, "io", x=350, torso=-60, tilt=40)
    foe.key(8.05, None, "in", x=335, torso=-4, tilt=0, th_n=172, sh_n=178, th_f=176, sh_f=180,
            ua_n=10, fa_n=0, w=-80, ua_f=160, fa_f=170, cape=0.0)                               # yuzustu
    events.append((7.45, "dust", 330))
    events.append((8.05, "thud", 330))

    # --- zafer: arkasi donuk, kilici silkeler ve kaldirir
    hero.key(7.6, None, "io", x=465, torso=-88, tilt=4, ua_n=60, fa_n=40, w=60, th_f=110, sh_f=95,
             th_n=70, sh_n=90, ua_f=90, fa_f=70, cape=0.3)
    hero.key(8.1, None, "io", x=465, torso=-86, ua_n=70, fa_n=110, w=120)                     # silkele
    hero.key(8.25, None, "snap", x=465, torso=-90, ua_n=70, fa_n=60, w=95)
    hero.key(9.0, None, "back", x=468, torso=-92, tilt=-12, ua_n=-80, fa_n=-90, w=-92, ua_f=95,
             fa_f=85, th_f=105, sh_f=92, th_n=76, sh_n=88, cape=0.6)
    hero.key(11.0, None, "io", torso=-91, tilt=-10, cape=0.5)
    foe.hold(11.0)
    return hero, foe, events


# =============================================================== EFEKT FIGURLERI
def fig_trail():
    r = Rig("iz")
    cols = [(255, 255, 255), (255, 250, 220), (255, 235, 175), (255, 210, 140), (245, 175, 100),
            (235, 140, 85)]
    prev = "root"
    for i, c in enumerate(cols):
        r.add(f"t{i}", prev, 10, 11 - i * 1.5, c)
        prev = f"t{i}"
    return r


def fig_spark():
    r = Rig("kivilcim")
    for i in range(10):
        r.add(f"s{i}", "root", 20, 3.5 if i % 2 else 2.5, (255, 245, 170) if i % 3 else (255, 255, 255))
    return r


def fig_flash():
    r = Rig("flas")
    r.add("c", "root", 30, 1, (255, 250, 220))
    r.add("glow", "c", 60, 24, (255, 235, 170), 1, 1)
    r.add("c2", "root", 14, 1, (255, 255, 255))
    r.add("core", "c2", 28, 10, (255, 255, 255), 1, 1)
    return r


def fig_cut():
    r = Rig("kesik")
    r.add("glow", "root", 240, 12, (255, 225, 170))
    r.add("line", "root", 240, 4, (255, 255, 255))
    return r


def fig_screen_flash():
    r = Rig("ekran_flas")
    r.add("c", "root", 1, 1, (255, 245, 225))
    r.add("big", "c", 900, 10, (255, 245, 225), 1, 1)
    return r


def fig_dust():
    r = Rig("toz")
    cols = [(150, 120, 95), (170, 140, 112), (135, 108, 86)]
    for i, (dx, sz) in enumerate([(-14, 22), (0, 30), (15, 20)]):
        r.add(f"c{i}", "root", max(1, abs(dx)), 1, cols[i])
        r.add(f"d{i}", f"c{i}", sz, 10, cols[i], 1, 1)
    return r


def fig_ember():
    return Rig("kor").add("e", "root", 2, 4, (255, 170, 60), 1, 1)


def fig_arrow():
    r = Rig("ok")
    r.add("shaft", "root", 34, 2, (60, 40, 30))
    r.add("tip", "shaft", 6, 4, (90, 90, 100))
    r.add("f1", "root", 6, 2, (200, 200, 190))
    r.add("f2", "root", 6, 2, (200, 200, 190))
    return r


def fig_smoke(c):
    r = Rig("duman")
    prev = "root"
    for i in range(6):
        r.add(f"k{i}", prev, 26, 1, shade(c, 1 + i * 0.05))
        r.add(f"p{i}", f"k{i}", 30 + i * 9, 16, shade(c, 1 + i * 0.05), 1, 1)
        prev = f"k{i}"
    return r


def fig_banner(cloth):
    r = Rig("sancak")
    r.add("pole", "root", 120, 4, (50, 35, 25))
    prev = "pole"
    for i in range(4):
        r.add(f"f{i}", prev, 13, 26 - i * 3, shade(cloth, 1 - i * 0.07))
        prev = f"f{i}"
    return r


def fig_sun():
    r = Rig("gunes")
    r.add("c", "root", 40, 1, (255, 200, 120))
    r.add("halo", "c", 80, 30, (250, 175, 100), 1, 1)
    r.add("c2", "root", 26, 1, (255, 225, 150))
    r.add("disc", "c2", 52, 6, (255, 225, 150), 1, 1)
    return r


def fig_hills(color, pts, width):
    r = Rig("tepe")
    prev = "root"
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        r.add(f"h{i}", prev, math.hypot(x1 - x0, y1 - y0), width, color)
        prev = f"h{i}"
    return r


def fig_rocks():
    r = Rig("kaya")
    c = (30, 18, 22)
    r.add("c1", "root", 1, 1, c)
    r.add("r1", "c1", 70, 40, c, 1, 1)
    r.add("c2", "root", 60, 1, c)
    r.add("r2", "c2", 46, 30, c, 1, 1)
    r.add("sp1", "root", 120, 5, (25, 15, 18))
    r.add("sp1t", "sp1", 14, 9, (25, 15, 18))
    r.add("sp2", "c2", 100, 4, (25, 15, 18))
    return r


def chain_angles(pts):
    return [math.degrees(math.atan2(y1 - y0, x1 - x0)) for (x0, y0), (x1, y1) in zip(pts, pts[1:])]


# =============================================================== SAHNE
class Scene:
    """Bir karedeki tum ogeler: (katman paralaksi, figur anahtari, aci{} veya liste,
    kok, olcek, saydamlik, uzunluklar)"""

    def __init__(self):
        self.items = []

    def put(self, layer, key, angles, root, scale=1.0, alpha=0, lengths=None):
        self.items.append((layer, key, angles, root, scale, alpha, lengths))


def build():
    hero_rig = warrior_rig("kahraman", skin=(250, 200, 160), shirt=(190, 40, 40), pants=(60, 60, 80),
                           boots=(70, 45, 30), hair=(70, 40, 25), cape=(150, 20, 35),
                           weapon="sword", shield=True, band=(220, 200, 80), eye=(30, 20, 20))
    foe_rig = warrior_rig("kara_sovalye", skin=(70, 70, 82), shirt=(48, 48, 58), pants=(38, 38, 46),
                          boots=(25, 25, 30), hair=(0, 0, 0), cape=(60, 25, 70), weapon="axe",
                          helmet=(85, 88, 100), horns=(225, 215, 190), eye=(255, 40, 30), bulk=1.25)
    # uzak askerler: atmosfer icin gokyuzu rengine karistirilmis
    haze = (128, 72, 84)
    sold_a = warrior_rig("asker_kizil", skin=mixc((240, 190, 150), haze, .72), shirt=mixc((180, 40, 40), haze, .72),
                         pants=mixc((60, 60, 80), haze, .72), boots=mixc((60, 40, 30), haze, .72),
                         hair=mixc((60, 40, 25), haze, .72), weapon="sword", eye=mixc((0, 0, 0), haze, .5))
    sold_b = warrior_rig("asker_kara", skin=mixc((70, 70, 82), haze, .72), shirt=mixc((45, 45, 55), haze, .72),
                         pants=mixc((35, 35, 45), haze, .72), boots=mixc((25, 25, 30), haze, .72),
                         hair=(0, 0, 0), helmet=mixc((85, 88, 100), haze, .72), weapon="axe",
                         eye=mixc((255, 40, 30), haze, .3))
    rigs = {r.name: r for r in (hero_rig, foe_rig, sold_a, sold_b)}

    far_hill_pts = [(-80, 250), (40, 205), (150, 228), (260, 190), (380, 222), (500, 196), (620, 230), (720, 210)]
    mid_hill_pts = [(-80, 285), (60, 255), (170, 270), (300, 248), (430, 268), (560, 250), (720, 275)]
    fx = {
        "iz": fig_trail(), "kivilcim": fig_spark(), "flas": fig_flash(), "toz": fig_dust(),
        "kor": fig_ember(), "ok": fig_arrow(), "duman": fig_smoke((110, 70, 86)),
        "sancak_k": fig_banner((170, 35, 40)), "sancak_s": fig_banner((55, 40, 75)), "gunes": fig_sun(),
        "tepe_uzak": fig_hills((122, 62, 72), far_hill_pts, 60),
        "tepe_orta": fig_hills((88, 46, 56), mid_hill_pts, 70),
        "zemin": fig_hills((62, 40, 34), [(-120, GROUND + 52), (760, GROUND + 52)], 110),
        "zemin_ust": fig_hills((92, 62, 46), [(-120, GROUND + 4), (760, GROUND + 4)], 14),
        "kesik": fig_cut(), "ekran_flas": fig_screen_flash(),
        "golge": fig_hills((40, 25, 25), [(0, 0), (44, 0)], 8),
        "kaya": fig_rocks(),
    }
    for k, r in fx.items():
        r.name = k
    rigs.update(fx)
    hill_ang = {k: chain_angles(p) for k, p in (("tepe_uzak", far_hill_pts), ("tepe_orta", mid_hill_pts))}

    hero, foe, events = choreography()

    # ---- zaman egrisi: final darbesinde agir cekim
    def speed(t):
        if 6.45 <= t <= 6.85:
            return 0.22
        if 6.25 <= t < 6.45:
            return 1 - 0.78 * (t - 6.25) / 0.2
        if 6.85 < t <= 7.15:
            return 0.22 + 0.78 * (t - 6.85) / 0.3
        return 1.0

    times, t = [], 0.0
    while t < 11.0:
        times.append(t)
        t += speed(t) / FPS

    # ---- arka plan aktorleri
    fighters = []
    for i in range(5):
        x = 60 + i * 130 + rnd.uniform(-25, 25)
        fighters.append(dict(x=x, y=GROUND - 62 - rnd.uniform(0, 10), s=rnd.uniform(0.3, 0.38),
                             ph=rnd.uniform(0, 6.28), sp=rnd.uniform(4.5, 6.5), red_left=i % 2 == 0))
    smokes = [dict(x=110, y=222, s=0.9, ph=0.3), dict(x=520, y=215, s=1.1, ph=2.0), dict(x=330, y=205, s=0.7, ph=4.0)]
    banners = [dict(x=70, y=GROUND - 62, k="sancak_k", ph=0.7, s=0.55), dict(x=585, y=GROUND - 66, k="sancak_s", ph=2.2, s=0.55),
               dict(x=200, y=GROUND - 70, k="sancak_k", ph=1.9, s=0.45)]
    arrows = []
    for i in range(14):
        t0 = rnd.uniform(-0.5, 10.5)
        left = rnd.random() < 0.5
        x0 = -30 if left else 670
        arrows.append(dict(t0=t0, x0=x0, y0=rnd.uniform(70, 150), vx=(1 if left else -1) * rnd.uniform(260, 360),
                           vy=-rnd.uniform(120, 190), dur=rnd.uniform(1.4, 1.9), s=rnd.uniform(0.6, 0.9)))
    embers = [dict(x=rnd.uniform(0, 640), ph=rnd.uniform(0, 1), sp=rnd.uniform(0.12, 0.25),
                   amp=rnd.uniform(8, 25), s=rnd.uniform(0.6, 1.3)) for _ in range(18)]

    # ---- olay -> efekt zamanlamasi
    shakes = []           # (zaman, siddet)
    sparks = []           # (zaman, x, y, olcek, aci tohumu)
    flashes = []
    dusts = []
    for te, kind, data in events:
        if kind == "clash":
            sparks.append((te, data[0], data[1], 1.0, rnd.uniform(0, 6)))
            flashes.append((te, data[0], data[1], 0.8))
            shakes.append((te, 7))
        elif kind == "hit":
            sparks.append((te, data[0], data[1], 0.7, rnd.uniform(0, 6)))
            shakes.append((te, 9))
        elif kind == "finisher":
            sparks.append((te, data[0], data[1], 1.6, rnd.uniform(0, 6)))
            sparks.append((te + 0.04, data[0] + 10, data[1] + 15, 1.2, rnd.uniform(0, 6)))
            flashes.append((te, data[0], data[1], 0.9))
            shakes.append((te, 12))
        elif kind == "dust":
            dusts.append((te, data, 1.0))
        elif kind == "thud":
            dusts.append((te, data - 30, 1.5))
            dusts.append((te, data + 40, 1.3))
            shakes.append((te, 10))
        elif kind == "roar":
            shakes.append((te, 4))

    def shake_at(t):
        sx = sy = 0.0
        for te, amp in shakes:
            dt = t - te
            if 0 <= dt < 0.45:
                k = amp * math.exp(-dt * 9)
                sx += k * math.sin(dt * 95)
                sy += k * math.cos(dt * 80)
        return sx, sy

    # kamera: odak ve yakinlik anahtarlari
    cam_keys = [(0.0, 320, 210, 1.0), (1.6, 320, 212, 1.05), (2.4, 300, 215, 1.12), (3.8, 330, 210, 1.1),
                (5.3, 360, 210, 1.06), (6.2, 380, 205, 1.15), (6.6, 380, 200, 1.32), (7.2, 400, 205, 1.22),
                (8.2, 400, 212, 1.1), (9.0, 455, 200, 1.3), (11.0, 462, 196, 1.42)]

    def cam_at(t):
        for (t0, x0, y0, z0), (t1, x1, y1, z1) in zip(cam_keys, cam_keys[1:]):
            if t <= t1:
                u = ease("io", (t - t0) / (t1 - t0))
                return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, z0 + (z1 - z0) * u
        return cam_keys[-1][1:]

    def weapon_tip(rig, track, tt, facing):
        p = track.at(tt)
        ang = solve(rig, p, tt, facing)
        y = grounded(rig, solve(rig, P(p, spin=0), tt, facing), p["x"]) - p.get("hy", 0)
        pts = rig.joints((p["x"], y), ang)
        nm = "blade" if "blade" in rig.index else "axe1"
        return pts[rig.index[nm] + 1]

    frames = []
    for fi, t in enumerate(times):
        sc = Scene()
        # gunes ve tepeler
        sc.put(0.05, "gunes", {k: 0 for k in ("c", "halo", "c2", "disc")} | {"c": -90, "halo": 90, "c2": -90, "disc": 90},
               (470, 196))
        for key, pts in (("tepe_uzak", far_hill_pts), ("tepe_orta", None)):
            if key == "tepe_uzak":
                sc.put(0.15, key, hill_ang[key], pts[0])
        # duman sutunlari (uzak)
        for s in smokes:
            ang = {}
            for i in range(6):
                ang[f"k{i}"] = -90 + 14 * math.sin(t * 0.8 + s["ph"] + i * 0.7) + i * 4
                ang[f"p{i}"] = ang[f"k{i}"] + 180
            sc.put(0.25, "duman", ang, (s["x"], s["y"]), s["s"], alpha=165)
        sc.put(0.3, "tepe_orta", hill_ang["tepe_orta"], mid_hill_pts[0])
        # uzak sancaklar
        for b in banners:
            ang = {"pole": -90}
            base = 0
            for i in range(4):
                base += 8 * math.sin(t * 6 + b["ph"] - i * 0.9) + (6 if i else 0)
                ang[f"f{i}"] = base
            sc.put(0.45, b["k"], ang, (b["x"], b["y"]), b.get("s", 0.8))
        # uzakta savasan askerler (ikili duellolar)
        for f in fighters:
            ph = t * f["sp"] + f["ph"]
            u = 0.5 + 0.5 * math.sin(ph)
            atk = P(GUARD, ua_n=-60, fa_n=-90, w=-130, torso=-75)
            hit = P(GUARD, ua_n=60, fa_n=40, w=20, torso=-70)
            pa = {k: atk[k] + (hit[k] - atk[k]) * u for k in GUARD}
            pb = {k: atk[k] + (hit[k] - atk[k]) * (1 - u) for k in GUARD}
            ka, kb = ("asker_kizil", "asker_kara") if f["red_left"] else ("asker_kara", "asker_kizil")
            for key, pp, dx, facing in ((ka, pa, -20, 1), (kb, pb, 20, -1)):
                rig = rigs[key]
                ang = solve(rig, pp, t + f["ph"], facing)
                sc.put(0.5, key, ang, (f["x"] + dx * f["s"] * 2.2, f["y"]), f["s"])
        # oklar
        for a in arrows:
            dt = t - a["t0"]
            if 0 <= dt <= a["dur"]:
                x = a["x0"] + a["vx"] * dt
                y = a["y0"] + a["vy"] * dt + 0.5 * 260 * dt * dt
                vx, vy = a["vx"], a["vy"] + 260 * dt
                th = math.degrees(math.atan2(vy, vx))
                tail = th + 180
                sc.put(0.55, "ok", {"shaft": th, "tip": th, "f1": tail + 25, "f2": tail - 25}, (x, y), a["s"])
        # zemin
        sc.put(1.0, "zemin", [0.0], (-120, GROUND + 52))
        sc.put(1.0, "zemin_ust", [0.0], (-120, GROUND + 4))
        # toz bulutlari (savascilarin arkasi)
        for te, x, k in dusts:
            dt = t - te
            if 0 <= dt < 0.7:
                u = dt / 0.7
                ang = {}
                for i, dx in enumerate((-18, 0, 18)):
                    ang[f"c{i}"] = 0 if dx >= 0 else 180
                    ang[f"d{i}"] = -90
                sc.put(1.0, "toz", ang, (x + (u * 10), GROUND - 4 - 14 * u), k * (0.6 + 1.1 * u),
                       alpha=int(70 + 185 * u))
        # savascilar
        for rig, track, facing in ((foe_rig, foe, -1), (hero_rig, hero, 1)):
            p = track.at(t)
            ang = solve(rig, p, t, facing)
            y = grounded(rig, solve(rig, P(p, spin=0), t, facing), p["x"]) - p.get("hy", 0)
            if p.get("spin", 0):
                # donuste kok kalcadir; govde ortasina gore dondurmek icin kaydir
                s = math.radians(p["spin"])
                y += -28 + 28 * math.cos(s)
                p["x"] -= 28 * math.sin(s) * facing
            sc.put(1.0, rig.name, ang, (p["x"], y))
            if p.get("hy", 0) > 5:      # havadayken yerde golge
                sc.put(1.0, "golge", [0.0], (p["x"] - 22 + 0 * y, GROUND - 1), max(0.4, 1 - p["hy"] / 160),
                       alpha=120)
        # kilic / balta izi
        for rig, track, facing in ((hero_rig, hero, 1), (foe_rig, foe, -1)):
            pts = [weapon_tip(rig, track, t - k * 0.011, facing) for k in range(7)]
            vel = math.hypot(pts[0][0] - pts[2][0], pts[0][1] - pts[2][1]) / 0.022
            if vel > 700:
                ang = chain_angles(pts)
                ln = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
                fade = int(max(0, min(200, 255 - (vel - 700) / 6)))
                sc.put(1.0, "iz", ang, pts[0], 1.0, alpha=fade, lengths=ln)
        # kivilcimlar
        for te, x, y, k, seed in sparks:
            dt = t - te
            if 0 <= dt < 0.32:
                u = dt / 0.32
                ang, ln = [], []
                for i in range(10):
                    ang.append(math.degrees(seed + i * 0.63 + 0.3 * math.sin(i * 7.1)))
                    ln.append((8 + 50 * math.sin(math.pi * min(1, u * 1.4)) * (0.6 + 0.4 * math.sin(i * 3.3) ** 2)))
                sc.put(1.0, "kivilcim", ang, (x, y), k, alpha=int(255 * u ** 2), lengths=ln)
        for te, x, y, k in flashes:
            dt = t - te
            if 0 <= dt < 0.18:
                u = dt / 0.18
                sc.put(1.0, "flas", {"c": -90, "glow": 90, "c2": -90, "core": 90}, (x, y), k * (0.7 + 0.8 * u),
                       alpha=int(60 + 195 * u))
        # final kesik cizgisi: aninda cizilir, agir cekimde yavasca soner
        te = 6.58
        if te <= t < te + 0.55:
            u = (t - te) / 0.55
            grow = min(1.0, (t - te) / 0.04)
            L = 250 * grow
            a = -24
            cx, cy = 362, 192
            x0 = cx - math.cos(D(a)) * L / 2
            y0 = cy - math.sin(D(a)) * L / 2
            sc.put(1.0, "kesik", [a, a], (x0, y0), 1.0, alpha=int(255 * u ** 1.5), lengths=[L, L])
        if te <= t < te + 0.09:
            sc.put(1.0, "ekran_flas", [0.0, -90.0], (362, 640), 1.0, alpha=int(110 + 145 * (t - te) / 0.09))
        # korlar (on plan)
        for e in embers:
            yy = GROUND + 20 - ((t * e["sp"] + e["ph"]) % 1.0) * 320
            xx = e["x"] + e["amp"] * math.sin(t * 2 + e["ph"] * 9)
            life = ((t * e["sp"] + e["ph"]) % 1.0)
            sc.put(1.2, "kor", {"e": -90}, (xx, yy), e["s"], alpha=int(255 * max(0, life - 0.6) / 0.4))
        # on plan silueti (kameradan hizli kayar)
        rk = {"c1": 0, "r1": -90, "c2": 0, "r2": -90, "sp1": -62, "sp1t": -62, "sp2": -115}
        sc.put(1.35, "kaya", rk, (-20, GROUND + 38), 1.35)
        rk2 = {"c1": 0, "r1": -90, "c2": 180, "r2": -90, "sp1": -120, "sp1t": -120, "sp2": -70}
        sc.put(1.35, "kaya", rk2, (675, GROUND + 45), 1.15)
        frames.append((t, sc))

    # ---- Pivot'a donustur
    order = ["gunes", "tepe_uzak", "duman", "tepe_orta", "sancak_k", "sancak_s", "asker_kizil", "asker_kara",
             "ok", "zemin", "zemin_ust", "golge", "toz", "kara_sovalye", "kahraman", "iz", "kivilcim", "flas",
             "kesik", "kor", "ekran_flas", "kaya"]
    figs = {}
    for key in order:
        r = rigs[key]
        if key in ("kahraman", "kara_sovalye", "asker_kizil", "asker_kara"):
            rest = solve(r, P(STAND, x=0), 0.0)
            figs[key] = r.figure(draw_order(r), [wrap_angle(D(rest[p[0]])) for p in r.parts])
        else:
            figs[key] = r.figure([p[0] for p in r.parts])
    anim = Animation(W, H, [figs[k] for k in order], fps=FPS,
                     backgrounds=[(gradient_bytes(SKY_TOP, SKY_BOTTOM), "alacakaranlik")])
    next_id = [1]
    stable = {}

    for t, sc in frames:
        fx_, fy_, zoom = cam_at(t)
        shx, shy = shake_at(t)
        insts = []
        counters = {}
        sc.items.sort(key=lambda it: order.index(it[1]))
        for layer, key, angles, (x, y), scale, alpha, lengths in sc.items:
            r = rigs[key]
            if isinstance(angles, dict):
                ang = [D(angles[p[0]]) for p in r.parts]
            else:
                ang = [D(a) if isinstance(a, (int, float)) else a for a in angles]
            ang = [wrap_angle(a) for a in ang]
            lay = layer
            z = 1 + (zoom - 1) * lay
            sx = 320 + (x - fx_) * z + shx * lay
            sy = 200 + (y - fy_) * z + shy * lay
            n = counters.get(key, 0)
            counters[key] = n + 1
            iid = stable.setdefault((key, n), next_id[0])
            if iid == next_id[0]:
                next_id[0] += 1
            insts.append(Instance(iid, anim.type_index(figs[key]), ang, sx, sy, scale * z,
                                  transparency=max(0, min(255, alpha)), lengths=lengths))
        anim.frames.append(Frame(insts, background=1))
    return anim


# =============================================================== ONIZLEME
def render(anim: Animation, ss=2):
    top, bottom = SKY_TOP, SKY_BOTTOM
    sky = Image.new("RGB", (W * ss, H * ss))
    dr = ImageDraw.Draw(sky)
    for yy in range(H * ss):
        dr.line([(0, yy), (W * ss, yy)], fill=mixc(top, bottom, yy / (H * ss - 1)))
    out = []
    for fr in anim.frames:
        img = sky.copy().convert("RGBA")
        for inst in fr.instances:
            fig = anim.figures[inst.type_index - 2]
            pts = fig.joints((inst.x, inst.y), inst.angles, inst.scale, inst.lengths)
            layer = Image.new("RGBA", img.size, (0, 0, 0, 0)) if inst.transparency else img
            d = ImageDraw.Draw(layer)
            z = fig.draw_order or list(range(len(fig.segments)))
            for si in sorted(range(len(fig.segments)), key=lambda k: z[k]):
                seg = fig.segments[si]
                (x0, y0), (x1, y1) = pts[seg.parent], pts[fig.end_joint(si)]
                w = seg.width * inst.scale
                L = (inst.lengths[si] if inst.lengths else seg.length) * inst.scale
                col = tuple(seg.color) + (255,)
                if seg.kind == 1:
                    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                    R = (L / 2 + w / 2) * ss
                    d.ellipse([cx * ss - R, cy * ss - R, cx * ss + R, cy * ss + R], fill=col)
                else:
                    ww = max(1, int(round(w * ss)))
                    d.line([x0 * ss, y0 * ss, x1 * ss, y1 * ss], fill=col, width=ww)
                    rr = ww / 2
                    for px, py in ((x0, y0), (x1, y1)):
                        d.ellipse([px * ss - rr, py * ss - rr, px * ss + rr, py * ss + rr], fill=col)
            if inst.transparency:
                a = layer.getchannel("A").point(lambda v: v * (255 - inst.transparency) // 255)
                layer.putalpha(a)
                img = Image.alpha_composite(img, layer)
        out.append(img.convert("RGB").resize((W, H), Image.LANCZOS))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    anim = build()
    path = os.path.join(OUT, "savas.piv")
    anim.save_piv(path)
    assert Animation.load_piv(path).to_bytes() == anim.to_bytes()
    print(f"{len(anim.frames)} kare ({len(anim.frames) / FPS:.1f} sn), {len(anim.figures)} figur tipi, "
          f"kare basina en cok {max(len(f.instances) for f in anim.frames)} nesne")
    frames = render(anim)
    frames[0].save(os.path.join(OUT, "onizleme_savas.gif"), save_all=True, append_images=frames[1:],
                   duration=int(1000 / FPS), loop=0, optimize=True)


if __name__ == "__main__":
    main()
