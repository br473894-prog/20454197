"""
KJ vs JK – kisa clash animasyonu (kullanicinin stilinde, 12 fps).

    python3 clash.py            -> cikti/clash.piv (+ istenirse render_piv.py ile MP4)

Kullanilan kurallar (ders/STIL.md):
  * kare kare cizim (tween 1), poz -> 2-3 karede yeni poz -> bekleme
  * 6-8 karelik yavas hazirlik, tek karelik dash, temas
  * temas aninda 2-5 karelik impact frame (siyah/beyaz ters siluet, ardil goruntu, beyaz flas)
  * donme sarsintisi: ~2 derece, isaret degisir, her kare x0.6
  * tek karelik Effect cizgileri her karede yeniden; kivilcimlar 3 karede buyu + sol
  * efekt rengi = karakterin rengi ya da beyaz/gri
"""
import math
import os
import random
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pivot_format import Animation, Frame, Instance  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
LIB = Animation.load_piv(os.path.join(ROOT, "ders", "kjjk", "figurler.piv"))
FIG = {f.name.split(".")[0]: f for f in LIB.figures}
TYPE = {f.name.split(".")[0]: k + 2 for k, f in enumerate(LIB.figures)}

W, H = 854, 480
RED = (203, 49, 25)       # KJ
PURPLE = (68, 0, 225)     # JK
WHITE, BLACK = (255, 255, 255), (0, 0, 0)
GREY = (128, 128, 128)
GROUND_Y = 391            # zemin cizgisinin ustu
rnd = random.Random(7)


def col(c):
    return bytes(c) + b"\xff"


NOCOL = b"\0\0\0\0"


# ------------------------------------------------------------------ pozlar
# Ileri-yon uzayinda acilar (derece): 0 = rakibe dogru, 90 = asagi, -90 = yukari, 180 = geri.
STANCE = dict(lean=8, head=0, ub=60, fb=-40, uf=35, ff=-55, tb=112, sb=95, tf=62, sf=100)


def mix(p, q, t):
    return {k: p[k] + (q[k] - p[k]) * t for k in p}


def pose(**kw):
    d = dict(STANCE)
    d.update(kw)
    return d


class Fighter:
    def __init__(self, name, facing, iid, scale=1.2):
        self.fig = FIG[name]
        self.type = TYPE[name]
        self.facing = facing          # +1 saga bakar, -1 sola
        self.iid = iid
        self.scale = scale

    def ang(self, deg):
        r = math.radians(deg)
        return r if self.facing > 0 else math.pi - r

    def angles(self, p):
        up = -90
        a = [0.0] * 14
        a[0] = self.ang(up + p["lean"])
        a[1] = self.ang(up + p["lean"] * 1.15)
        a[2] = self.ang(up + p["lean"] * 1.2 + p["head"])
        a[3] = a[2] + math.pi           # kafa diski boyun boyunca geri
        a[12] = a[13] = a[2]            # yuz
        a[4], a[6] = self.ang(p["ub"]), self.ang(p["ub"] + p["fb"])
        a[5], a[7] = self.ang(p["uf"]), self.ang(p["uf"] + p["ff"])
        a[8], a[10] = self.ang(p["tb"]), self.ang(p["sb"])
        a[9], a[11] = self.ang(p["tf"]), self.ang(p["sf"])
        return a

    def joints(self, p, x=0.0, y=0.0):
        return self.fig.joints((x, y), self.angles(p), self.scale)

    def ground_y(self, p):
        """Kalca yuksekligi: en alttaki ayak zemine degsin."""
        J = self.joints(p)
        return GROUND_Y - max(J[11][1], J[12][1])

    def fist(self, p):
        return self.joints(p)[8]      # on kolun ucu

    def inst(self, p, x, y, color=None, tr=0, iid=None):
        return Instance(iid or self.iid, self.type, self.angles(p), x, y, self.scale,
                        col(color) if color else NOCOL, tr)


# ------------------------------------------------------------------ efekt yardimcilari
class FX:
    next_id = 1000

    @classmethod
    def nid(cls):
        cls.next_id += 1
        return cls.next_id


def centre(name):
    f = FIG[name]
    p = f.joints((0, 0), [s.angle for s in f.segments])
    xs = [v[0] for v in p.values()]
    ys = [v[1] for v in p.values()]
    return (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2


def fx(name, x, y, scale=1.0, rot=0.0, color=None, tr=0, iid=None, centred=True):
    f = FIG[name]
    ang = [s.angle + rot for s in f.segments]
    if centred:
        cx, cy = centre(name)
        c, s = math.cos(rot), math.sin(rot)
        x -= (cx * c - cy * s) * scale
        y -= (cx * s + cy * c) * scale
    return Instance(iid or FX.nid(), TYPE[name], ang, x, y, scale,
                    col(color) if color else NOCOL, max(0, min(255, int(tr))))


def line(p, q, width, color, tr=0, bend=None, iid=None):
    """Effect figuruyle p'den q'ya kalinligi `width` piksel olan cizgi."""
    sc = max(width, 0.3) / 21.0
    L = math.dist(p, q)
    a = math.atan2(q[1] - p[1], q[0] - p[0])
    ins = Instance(iid or FX.nid(), TYPE["Effect"], [a], p[0], p[1], sc, col(color),
                   max(0, min(255, int(tr))), lengths=[max(L, 0.1) / sc])
    if bend:
        ins.values2 = [bend]
    return ins


def dot(x, y, d, color, tr=0, iid=None):
    """flare: dolu daire, cap ~ d piksel."""
    sc = d / 54.0
    return Instance(iid or FX.nid(), TYPE["flare"], [-math.pi / 2], x, y + 24 * sc, sc,
                    col(color), max(0, min(255, int(tr))))


def ground():
    # kullanicinin zemini: 20 olcekli gri Effect cizgisi (kalinlik 420 px, ustu GROUND_Y)
    return Instance(1, TYPE["Effect"], [0.0], -60, GROUND_Y + 210, 20.0, col(GREY), 0)


def ease_in_out(t):
    return t * t * (3 - 2 * t)


def ease_out(t):
    return 1 - (1 - t) ** 3


def ease_in(t):
    return t ** 3


# ------------------------------------------------------------------ poz kutuphanesi
GUARD = pose(lean=10, ub=40, fb=-120, uf=25, ff=-95, tb=118, sb=98, tf=62, sf=88)
BREATH = pose(lean=12, ub=44, fb=-122, uf=28, ff=-97, tb=119, sb=99, tf=63, sf=89)
ANTIC = pose(lean=-10, head=10, ub=8, fb=-22, uf=118, ff=-118, tb=128, sb=94, tf=52, sf=108)
PUNCH = pose(lean=24, head=-4, ub=150, fb=55, uf=0, ff=0, tb=140, sb=145, tf=48, sf=98)
PUSH = pose(lean=30, head=-6, ub=160, fb=60, uf=2, ff=-4, tb=148, sb=152, tf=45, sf=100)
KNOCK = pose(lean=-22, head=-14, ub=165, fb=20, uf=-40, ff=-25, tb=105, sb=118, tf=62, sf=82)
SLIDE = pose(lean=-8, head=-4, ub=120, fb=-20, uf=40, ff=-70, tb=128, sb=100, tf=55, sf=70)
READY = pose(lean=6, head=4, ub=70, fb=-60, uf=60, ff=-70, tb=105, sb=92, tf=72, sf=90)


def bg_solid(c):
    return bytes([2, c[2], c[1], c[0], 255])


def bg_linear(c1, c2, p1=(0.0, 0.5), p2=(1.0, 0.5)):
    return (bytes([3, c1[2], c1[1], c1[0], 255, c2[2], c2[1], c2[0], 255])
            + struct.pack("<4f", p1[0], p1[1], p2[0], p2[1]))


BACKGROUNDS = [(bg_solid(BLACK), "siyah"),
               (bg_linear((70, 10, 4), (22, 0, 70)), "kj-jk bolunmus"),
               (bg_solid(WHITE), "beyaz")]
BG_NONE, BG_BLACK, BG_SPLIT, BG_WHITE = 0, 1, 2, 3


def cam(cx=0.0, cy=0.0, rot=0.0, size=1.0):
    if abs(cx) < 1e-6 and abs(cy) < 1e-6 and abs(rot) < 1e-9 and abs(size - 1) < 1e-6:
        return None
    return struct.pack("<ffdf", cx, cy, rot, size)


def shake_seq(start_deg, n, decay=0.6, jolt=0.0):
    """Donme sarsintisi: isaret degisir, her kare x decay; ilk iki karede dikey sicrama."""
    out = []
    a = math.radians(start_deg)
    for i in range(n):
        y = jolt if i == 0 else (jolt / 3 if i == 1 else 0.0)
        out.append(((-1) ** i * a, y))
        a *= decay
    return out


# ------------------------------------------------------------------ sahne
def build():
    kj, jk = Fighter("KJ", 1, 11), Fighter("JK", -1, 12)
    N = 100
    frames = [dict(back=[], chars=[], front=[], bg=BG_NONE, ground=GREY, cam=[0, 0, 0, 1.0])
              for _ in range(N)]

    def put(f, layer, ins):
        if 0 <= f < N:
            frames[f][layer].append(ins)

    def place(f, fighter, p, x, color=None, tr=0, dy=0.0, iid=None):
        put(f, "chars", fighter.inst(p, x, fighter.ground_y(p) + dy, color, tr, iid))

    # temas noktasi: iki yumruk ortada bulusur
    fxo, fyo = kj.fist(PUNCH)
    C = (W / 2, kj.ground_y(PUNCH) + fyo)
    hip_punch = W / 2 - fxo
    pfx, _ = kj.fist(PUSH)
    hip_push = W / 2 - pfx
    START_KJ, START_JK = 215.0, W - 215.0

    def mirror_x(x):
        return W - x

    # ---- 0-13: bekleses (poz -> 2 karede nefes -> bekle)
    for f in range(0, 14):
        for fighter, x0, off in ((kj, START_KJ, 0), (jk, START_JK, 2)):
            g = (f - off) % 12
            if g < 4:
                p = GUARD
            elif g < 6:
                p = mix(GUARD, BREATH, ease_in_out((g - 3) / 2))
            elif g < 10:
                p = BREATH
            else:
                p = mix(BREATH, GUARD, ease_in_out((g - 9) / 2))
            place(f, fighter, p, x0)
    # ortam: yere yakin suzulen toz noktalari + tek karelik ruzgar cizgileri
    dust = [(rnd.uniform(0, W), rnd.uniform(GROUND_Y - 60, GROUND_Y - 5), rnd.uniform(4, 8), FX.nid())
            for _ in range(7)]
    for f in range(0, 22):
        for (x, y, d, iid) in dust:
            put(f, "back", dot((x - 3 * f) % W, y - 0.6 * f, d, (150, 150, 150), 60, iid))
        if f % 3 == 0:
            y = rnd.uniform(GROUND_Y - 150, GROUND_Y - 20)
            x = rnd.uniform(0, W - 150)
            put(f, "back", line((x, y), (x + rnd.uniform(60, 140), y), 1.5, (170, 170, 170), 90))

    # ---- 14-21: hazirlik (8 kare, yavas; kamera hafif iceri)
    for f in range(14, 22):
        t = ease_in_out((f - 13) / 8)
        p = mix(GUARD, ANTIC, t)
        place(f, kj, p, START_KJ - 10 * t)
        place(f, jk, p, START_JK + 10 * t)
        frames[f]["cam"] = [0, 10 * t, 0, 1.0 - 0.1 * t]
        if f >= 16:   # titresen aura: her karede yeni, karakter renginde kisa cizgiler
            for fighter, x0, c in ((kj, START_KJ, RED), (jk, START_JK, PURPLE)):
                J = fighter.joints(p, x0, fighter.ground_y(p))
                for _ in range(3 + (f - 16)):
                    bx = x0 + rnd.uniform(-45, 45)
                    by = rnd.uniform(J[3][1] - 10, GROUND_Y - 10)
                    L = rnd.uniform(18, 45)
                    a = math.radians(-90 + rnd.uniform(-20, 20))
                    put(f, "back", line((bx, by), (bx + L * math.cos(a), by + L * math.sin(a)),
                                        rnd.uniform(3, 7), c, rnd.choice((0, 60, 120))))
                put(f, "front", dot(x0 + rnd.uniform(-40, 40), rnd.uniform(J[3][1], GROUND_Y - 20),
                                    rnd.uniform(4, 7), WHITE, 0))
    # ayak tozu (3 karede buyu + sol)
    for fighter, x0 in ((kj, START_KJ - 10), (jk, START_JK + 10)):
        for i, (sc, tr) in enumerate(((0.35, 83), (0.5, 177), (0.65, 233))):
            put(19 + i, "back", fx("Fig 11", x0, GROUND_Y - 12, sc, 0, (157, 157, 157), tr))

    # ---- 22: dash karesi (beden yok, iz cizgileri + renkli hiz cizgileri)
    def speed_cloud(f, count, alpha_base):
        for fighter, x0, c, side in ((kj, START_KJ, RED, -1), (jk, START_JK, PURPLE, 1)):
            for _ in range(count):
                y = rnd.uniform(C[1] - 130, GROUND_Y - 8)
                xa = x0 + side * rnd.uniform(-30, 60)
                xb = W / 2 + side * rnd.uniform(15, 120)
                put(f, "back", line((xa, y), (xb, y), rnd.uniform(1.5, 6), c,
                                    min(250, alpha_base + rnd.uniform(0, 90))))
    speed_cloud(22, 16, 0)
    for fighter, x0, side in ((kj, START_KJ, -1), (jk, START_JK, 1)):
        for k in range(6):
            y = rnd.uniform(C[1] - 110, GROUND_Y - 10)
            put(22, "front", line((x0, y), (W / 2 + side * 40, y + rnd.uniform(-6, 6)),
                                  rnd.uniform(1, 2.5), (157, 157, 157), 60))
    speed_cloud(23, 9, 70)                   # temas karesinde seyrelmis hiz cizgileri; impact kareleri temiz

    # ---- 23: temas
    place(23, kj, PUNCH, hip_punch)
    place(23, jk, PUNCH, mirror_x(hip_punch))
    put(23, "front", fx("KJ light", C[0], C[1], 1.3, 0.2, (87, 87, 87)))
    for _ in range(9):
        a = rnd.uniform(0, 2 * math.pi)
        L = rnd.uniform(60, 220)
        q = (C[0] + L * math.cos(a), C[1] + L * math.sin(a))
        c = rnd.choice(((128, 128, 128), RED if q[0] < C[0] else PURPLE))
        put(23, "front", line(C, q, rnd.uniform(4, 10), c))
    for i, (sc, tr) in enumerate(((0.45, 83), (0.6, 177), (0.75, 233))):
        put(23 + i, "front", fx("Fig 11", C[0], C[1] - 10, sc, 0.2, (157, 157, 157), tr))

    # ---- 24-28: impact frame dizisi
    def silhouettes(f, color, tr=0, back=0.0):
        place(f, kj, PUNCH, hip_punch - back, color, tr, iid=FX.nid() if back else None)
        place(f, jk, PUNCH, mirror_x(hip_punch - back), color, tr, iid=FX.nid() if back else None)

    frames[24].update(bg=BG_BLACK, ground=None)
    silhouettes(24, WHITE)
    put(24, "front", fx("KJ light", C[0], C[1], 2.6, 0.0, WHITE))
    put(24, "front", fx("KJ light", C[0] - 140, C[1] - 90, 0.8, 0.4, WHITE))
    put(24, "front", fx("KJ light", C[0] + 150, C[1] + 60, 0.6, -0.3, WHITE))
    put(24, "back", fx("impact frame circle_v2", C[0], C[1], 0.95, rnd.uniform(0, 6), WHITE))

    frames[25].update(bg=BG_WHITE, ground=None)
    silhouettes(25, BLACK)
    put(25, "back", fx("Destello 01", C[0], C[1], 1.6, 0.3, BLACK))

    frames[26].update(bg=BG_BLACK, ground=None)   # ust uste ardil goruntuler
    for k, b in enumerate((90, 60, 30)):
        silhouettes(26, WHITE, 212 - 30 * k, back=b)
    silhouettes(26, WHITE)

    frames[27].update(bg=BG_WHITE, ground=None)
    silhouettes(27, BLACK)
    put(27, "back", fx("speedbackground3", C[0], C[1], 1.25, 0.0, BLACK))
    put(27, "front", fx("KJ light", C[0], C[1], 1.8, 0.8, BLACK))

    frames[28].update(bg=BG_WHITE, ground=None)     # beyaz flas

    for i, (r, y) in enumerate(shake_seq(2.0, 7, 0.6, -18)):
        frames[23 + i]["cam"] = [0, y, r, 1.0]

    # ---- 29-58: kilitlenme (titreme, her karede yeni cizgiler, nabiz halkalari)
    S0, S1 = 29, 59
    for f in range(S0, S1):
        t = (f - S0) / (S1 - S0)
        frames[f].update(bg=BG_SPLIT, ground=(42, 42, 42))
        jit = 2.0 * (1 + 2 * t) * (1 if f % 2 else -1)
        for fighter, sign, iid in ((kj, 1, 11), (jk, -1, 12)):
            p = dict(PUSH)
            p["uf"] += rnd.uniform(-1.5, 1.5)
            p["ub"] += rnd.uniform(-4, 4)
            p["head"] += rnd.uniform(-3, 3)
            x = hip_push - 6 * t if sign > 0 else mirror_x(hip_push - 6 * t)
            put(f, "chars", fighter.inst(p, x + jit * sign, fighter.ground_y(p) + abs(jit) * 0.3))
        # tek karelik enerji cizgileri: sol yari KJ rengi, sag yari JK rengi, cogu beyaz
        for _ in range(5 + int(8 * t)):
            a = math.radians(rnd.choice((-90, 90)) + rnd.uniform(-70, 70))
            L = rnd.uniform(50, 150 + 160 * t)
            q = (C[0] + L * math.cos(a), C[1] + L * math.sin(a))
            c = WHITE if rnd.random() < 0.5 else (RED if q[0] < C[0] else PURPLE)
            put(f, "front", line(C, q, rnd.uniform(3, 9 + 5 * t), c, rnd.choice((0, 0, 80))))
        put(f, "front", fx("KJ light", C[0], C[1], 0.7 + 0.6 * t + rnd.uniform(0, 0.3), rnd.uniform(0, 1), WHITE))
        # kivilcim noktalari: disari ucar, 5 karede kuculur ve solar
        for _ in range(2):
            a = rnd.uniform(0, 2 * math.pi)
            v = rnd.uniform(14, 34)
            iid = FX.nid()
            for k in range(5):
                put(f + k, "front", dot(C[0] + v * (k + 1) * math.cos(a), C[1] + v * (k + 1) * math.sin(a),
                                        8 - k, WHITE, 40 * k, iid))
        # kamera: yavas iceri, surekli ince titreme
        frames[f]["cam"] = [C[0] - W / 2, C[1] - H / 2, (0.006 if f % 2 else -0.006) * (1 + t), 0.9 - 0.18 * t]
    for f0 in (31, 35, 40, 47, 52, 56):        # gri kivilcim: 3 karede buyu + sol
        ox, oy = rnd.uniform(-20, 20), rnd.uniform(-25, 15)
        for i, (sc, tr) in enumerate(((0.35, 83), (0.5, 177), (0.65, 233))):
            put(f0 + i, "front", fx("Fig 11", C[0] + ox, C[1] + oy, sc, rnd.uniform(-0.3, 0.3), (157, 157, 157), tr))
    W3 = TYPE["wind3"]
    for f0 in (33, 42, 51):                     # nabiz: ayna iki koni, 3 karede solar (0 -> 55 -> 150)
        for i, tr in enumerate((0, 55, 150)):
            sc = 0.55
            put(f0 + i, "back", Instance(FX.nid(), W3, [-3.06, 0.14, 3.12], C[0] - 21 * sc / 0.28 * 0.28, C[1] - 4,
                                          sc, col((90, 90, 90)), tr))
            ins = Instance(FX.nid(), W3, [-0.09, 3.01, 0.02], C[0] + 21 * sc / 0.28 * 0.28, C[1] - 2,
                           sc, col((90, 90, 90)), tr)
            ins.values2 = [0.0, -2.679030591692168, 0.0]
            put(f0 + i, "back", ins)
    # 2 karelik asiri yakin cekim (yumruklar)
    for f in (38, 39):
        frames[f]["cam"] = [C[0] - W / 2, C[1] - H / 2, (0.02 if f == 38 else -0.012), 0.32]
        frames[f]["front"].append(fx("KJ light", C[0], C[1], 0.55 + 0.15 * (f - 38), 0.4 * f, WHITE))
    # ara impact: 44-45
    for f, (bgc, cc) in ((44, (BG_BLACK, WHITE)), (45, (BG_WHITE, BLACK))):
        frames[f].update(bg=bgc, ground=None)
        frames[f]["chars"] = [fi.inst(PUSH, (hip_push - 3 if s > 0 else mirror_x(hip_push - 3)),
                                      fi.ground_y(PUSH), cc) for fi, s in ((kj, 1), (jk, -1))]
        frames[f]["front"] = [fx("KJ light", C[0], C[1], 2.0, 0.5 * (f - 44), cc)]
        frames[f]["back"] = []
    for i, (r, y) in enumerate(shake_seq(1.4, 4, 0.6, -8)):
        frames[44 + i]["cam"][2] = r
        frames[44 + i]["cam"][1] += y

    # ---- 59-61: patlama
    frames[59].update(bg=BG_WHITE, ground=None)          # flas
    frames[60].update(bg=BG_BLACK, ground=None)
    place(60, kj, KNOCK, hip_punch - 25, WHITE)
    place(60, jk, KNOCK, mirror_x(hip_punch - 25), WHITE)
    put(60, "back", fx("impact frame circle_v2", C[0], C[1], 1.35, 2.0, WHITE))
    put(60, "front", fx("Flair #4", C[0], C[1], 2.2, 0.0, WHITE))
    put(60, "back", fx("Destello 01", C[0], C[1], 2.2, 0.0, WHITE))
    frames[61].update(bg=BG_WHITE, ground=None)
    place(61, kj, KNOCK, hip_punch - 45, BLACK)
    place(61, jk, KNOCK, mirror_x(hip_punch - 45), BLACK)
    put(61, "front", fx("crack", C[0], C[1], 1.4, 0.4, BLACK))
    for i, (r, y) in enumerate(shake_seq(2.4, 7, 0.6, -22)):
        frames[59 + i]["cam"] = [0, y, r, 1.0]

    # ---- 62-99: geri kayma, toz, enkaz, sakinlesme
    END_KJ, END_JK = 175.0, W - 175.0
    for f in range(62, N):
        if f <= 71:
            t = ease_out((f - 61) / 10)
            x = (hip_punch - 45) + (END_KJ - (hip_punch - 45)) * t
            p = KNOCK if f < 64 else mix(KNOCK, SLIDE, ease_out(min(1, (f - 63) / 3)))
        else:
            x = END_KJ
            p = SLIDE
        for fighter, delay, xx in ((kj, 0, x), (jk, 2, mirror_x(x))):
            q = p
            if f >= 80 + delay:
                q = mix(SLIDE, READY, ease_out(min(1, (f - 79 - delay) / 3)))
            if f >= 90 + delay and f < 92 + delay:
                q = mix(READY, pose(**{**READY, "lean": 9, "head": 6}), 0.5)
            elif f >= 92 + delay:
                q = pose(**{**READY, "lean": 9, "head": 6})
            place(f, fighter, q, xx)
        # ayak tozu kayarken
        if f <= 70 and f % 2 == 0:
            for xx in (x - 20, mirror_x(x) + 20):
                for i, (sc, tr) in enumerate(((0.3, 83), (0.45, 177), (0.6, 233))):
                    put(f + i, "back", fx("Fig 11", xx, GROUND_Y - 10, sc, rnd.uniform(-0.4, 0.4), (157, 157, 157), tr))
    # ortada duman bulutu (10 karede solar) ve yer catlagi
    for i in range(12):
        put(62 + i, "back", fx("skk 3", C[0], GROUND_Y - 40, 0.55 + 0.02 * i, 0.0, (150, 150, 150), min(255, 23 * i)))
    for i in range(30):
        put(62 + i, "back", fx("crack", C[0], GROUND_Y + 25, 0.8, 1.57, (90, 90, 90), 0 if i < 18 else 21 * (i - 18), iid=900))
    # genisleyen halka: x1.12/kare, +22 saydamlik
    for i in range(8):
        put(62 + i, "back", fx("impact frame circle_v2", C[0], C[1], 0.45 * 1.1 ** i, 0.3 * i, (157, 157, 157), min(255, 32 * i)))
    # zemin boyunca sok dalgasi cizgisi: yayilir ve 20 karede solar
    for i in range(22):
        span = 60 + 30 * i
        put(62 + i, "back", line((C[0] - span, GROUND_Y - 3), (C[0] + span, GROUND_Y - 3), 3, (110, 110, 110), min(255, 12 * i)))
    # enkaz: balistik, yere dusunce durur, sonra 4 karede solar (+63/kare)
    for k in range(7):
        name = "rock 6 fill" if k % 2 else "rock 3 fill"
        x, y = C[0] + rnd.uniform(-15, 15), GROUND_Y - 15
        vx, vy = rnd.choice((-1, 1)) * rnd.uniform(5, 13), -rnd.uniform(11, 19)
        sc, rot, vr = rnd.uniform(0.09, 0.18), rnd.uniform(0, 6), rnd.uniform(-0.4, 0.4)
        iid, landed, f = FX.nid(), None, 62
        while f < N:
            if landed is None:
                x += vx; y += vy; vy += 2.4; rot += vr
                if y >= GROUND_Y - 6:
                    y, landed = GROUND_Y - 6, f
            tr = 0
            if landed is not None and f - landed > 6:
                tr = 63 * (f - landed - 6)
                if tr > 255:
                    break
            put(f, "front", fx(name, x, y, sc, rot, (100, 100, 100), tr, iid))
            f += 1
    # patlama sonrasi kisa yatay hiz cizgileri
    for f in range(62, 67):
        for _ in range(6 - (f - 62)):
            y = rnd.uniform(C[1] - 120, GROUND_Y - 10)
            x = rnd.uniform(0, W - 200)
            put(f, "back", line((x, y), (x + rnd.uniform(120, 260), y), rnd.uniform(1.5, 3), (150, 150, 150), 80))

    # ---- kareleri birlestir
    out = []
    for f, d in enumerate(frames):
        insts = []
        if d["ground"]:
            g = ground()
            g.x24 = col(d["ground"])
            insts.append(g)
        insts += d["back"] + d["chars"] + d["front"]
        for ins in insts:     # Pivot'un sakladigi sayilar: degisen uzunluk / sifir olmayan bukulme adedi
            segs = LIB.figures[ins.type_index - 2].segments
            if ins.lengths:
                ins.lengths_tag = max(1, sum(1 for L, sg in zip(ins.lengths, segs) if abs(L - sg.length) > 1e-3))
            if ins.values2:
                ins.values2_tag = max(1, sum(1 for v in ins.values2 if abs(v) > 1e-12))
        cx, cy, rot, size = d["cam"]
        out.append(Frame(insts, tween=1, background=d["bg"], order=list(range(len(insts))),
                         camera=cam(cx, cy, rot, size)))
    return Animation(width=W, height=H, figures=LIB.figures, frames=out, fps=12,
                     backgrounds=BACKGROUNDS, last_byte=LIB.last_byte)


if __name__ == "__main__":
    anim = build()
    os.makedirs(os.path.join(ROOT, "cikti"), exist_ok=True)
    path = os.path.join(ROOT, "cikti", "clash.piv")
    anim.save_piv(path)
    back = Animation.load_piv(path)
    assert back.to_bytes() == anim.to_bytes()
    print(path, len(anim.frames), "kare", os.path.getsize(path), "bayt")
