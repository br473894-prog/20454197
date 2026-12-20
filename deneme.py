"""
MKR vs I.G – deneme: kullanicinin kare kare tarifi (kare 1032'den itibaren 9 kare).

    python3 deneme.py "MKR_vs_IG_MAIN.piv"   -> cikti/MKR_vs_IG_deneme.piv

Kullanicinin 1031 karesi oldugu gibi kalir; sonuna yeni kareler eklenir.
Tarifteki koordinatlar 800x600 tuvalde; bizim tuval 400x300, hepsi yariya bolunur. Yariya bolununce
Pivot'un varsayilan cop adaminin olculerine (bacak 50+50, kol 38+40, kalcadan kafa ortasina 87) tam
uyuyor, bu yuzden pozlar eklem koordinatlarindan dogrudan kurulur (uzunluklar korunarak IK ile).

A = I.G (#646400, kurban, solda), B = MKR (siyah, saldiran). Duz beyaz zemin; yer cizgisi ve dekor yok.
Tarifin 9 karesi anahtar poz; aralari kendi ara karelerimizle (aci, monoton kubik) yumusatilir:
47 kare (2.6 sn). Tween kullanilmaz.
  1 kurulma   2 kol tepeye, diz kalkar   3 tepede asili   4 kol iner   5 temas (T pozu)
  6 uc kopya titresim   7 ekrani bolen afterimage izi (A'nin icinden gecer)
  8 A solarak yok olur, B ortada bitiris pozunda   9 tekmeyi toplar, dengeye gelir
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pivot_format import Animation, Frame, Instance  # noqa: E402
from render_piv import BUILTIN  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
MKR_ID, IG_ID = 2706, 2422
IG_COL = (0x64, 0x64, 0x00)
BLACK = (0, 0, 0)
SPINE = (32.0, 32.0, 33.0)        # kalca -> karin -> gogus -> kafa tepesi; kafa ortasi 87'de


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


def pose(hip, head, al, ar, ll, lr):
    """Eklemler (yerlesik cop adamin numaralari). al/ar ekranda soldaki/sagdaki kol,
    ll/lr soldaki/sagdaki bacak: (uc, ipucu)."""
    d = unit((head[0] - hip[0], head[1] - hip[1]))
    J = {0: hip}
    s = 0.0
    for j, L in enumerate(SPINE, start=1):
        s += L
        J[j] = (hip[0] + d[0] * s, hip[1] + d[1] * s)
    J[4] = (J[3][0] - d[0] * 20, J[3][1] - d[1] * 20)            # kafa dairesi (cap 20, kalinlik 20)
    for (end, hint), (e, f) in ((al, (5, 7)), (ar, (6, 8))):
        J[e], J[f] = two_bone(J[2], end, 38.0, 40.0, hint)
    for (end, hint), (k, f) in ((ll, (9, 11)), (lr, (10, 12))):
        J[k], J[f] = two_bone(J[0], end, 50.0, 50.0, hint)
    return J


def inst(J, iid, color, tr=0, dx=0.0):
    ang, lens = [], []
    for j, sg in enumerate(BUILTIN.segments):
        p, e = J[sg.parent], J[BUILTIN.end_joint(j)]
        ang.append(math.atan2(e[1] - p[1], e[0] - p[0]))
        lens.append(math.dist(p, e))
    return Instance(iid, 1, ang, J[0][0] + dx, J[0][1], 1.0, bytes(color) + b"\xff", tr, lengths=lens)


P = lambda x, y: ("p", (x, y))
V = lambda x, y: ("v", (x, y))

# ------------------------------------------------------------------ pozlar (tarifin koordinatlari / 2)
# A (I.G, saga bakar): sersem, geriye-sola yatik; dizler one (saga) bukulur
A1 = pose((158.5, 178), (115, 102.5),
          ((112.5, 190), V(-1, 0)), ((190, 170), V(0, 1)),
          ((122, 262), V(1, 0)), ((200, 265), V(1, 0)))
A2 = pose((135, 153), (91.5, 77.5),                                   # geri itilir, hafif kalkar
          ((95, 165), V(-1, 0)), ((170, 148), V(0, 1)),
          ((118, 253), V(1, 0)), ((188, 236), V(1, 0)))
A3 = pose((136, 156), (92.5, 80.5),                                   # yerlesir, sonra donar
          ((96, 168), V(-1, 0)), ((171, 151), V(0, 1)),
          ((119, 256), V(1, 0)), ((189, 239), V(1, 0)))

# B (MKR, sola bakar): dizler one (sola) bukulur
B1 = pose((232, 205), (227.5, 120),                                   # kurulma: yumruk basin ustunde
          ((182.5, 92.5), V(-1, 0.6)), ((249, 215), V(1, 0)),
          ((205, 291), P(200, 241.5)), ((263, 300), V(-1, 0)))
B2 = pose((240, 164), (240, 77.5),                                    # kol tepede, diz yukari-one
          ((197.5, 42.5), V(-1, 0)), ((262, 170), V(1, 0)),
          ((203, 241), P(197.5, 192.5)), ((262, 261), V(-1, 0)))
B3 = pose((238, 169), (235, 82),                                      # tepede asili (govde biraz iner)
          ((191.5, 38.5), V(-1, 0)), ((260, 174), V(1, 0)),
          ((196, 229), P(189, 180)), ((260, 266), V(-1, 0)))
B4 = pose((236, 168), (229, 82),                                      # kol iner: dirsek bas hizasinda
          ((182.5, 57.5), P(198, 92)), ((274, 171), P(262, 128)),
          ((196, 235), P(188.5, 185.5)), ((258, 266), V(-1, 0)))
B5 = pose((230, 160), (215, 80),                                      # temas: T pozu, genis durus
          ((142.5, 96), V(0, -1)), ((286, 112.5), V(0, -1)),
          ((172.5, 242.5), V(-1, 0)), ((290, 237.5), V(1, 0)))
B8 = pose((210, 171.5), (150, 107.5),                                 # bitiris: capraz govde, kol sola
          ((80, 132.5), V(0, -1)), ((215, 89), P(175, 92.5)),
          ((185, 265), P(185, 215)), ((309, 152.5), P(260, 169)))
B9 = pose((210, 171.5), (150, 107.5),                                 # tekme toplanir
          ((80, 132.5), V(0, -1)), ((207.5, 85), P(175, 92.5)),
          ((185, 265), P(185, 215)), ((284, 124), P(260, 169)))


def params(J):
    """Poz -> (kalca, parca acilari). Uzunluklar hep varsayilan; aci aradegerlemesi boylari korur."""
    ang = []
    for j, sg in enumerate(BUILTIN.segments):
        p, e = J[sg.parent], J[BUILTIN.end_joint(j)]
        ang.append(math.atan2(e[1] - p[1], e[0] - p[0]))
    return J[0], ang


def inst_p(prm, iid, color, tr=0, dx=0.0):
    (hx, hy), ang = prm
    lens = [sg.length for sg in BUILTIN.segments]
    return Instance(iid, 1, list(ang), hx + dx, hy, 1.0, bytes(color) + b"\xff", tr, lengths=lens)


def mono(keys, t):
    """Fritsch-Carlson monoton kubik: anahtarlardan durmadan gecer, asmaz; tutma = ayni deger."""
    if t <= keys[0][0]:
        return keys[0][1]
    if t >= keys[-1][0]:
        return keys[-1][1]
    ts, vs = [k[0] for k in keys], [k[1] for k in keys]
    n = len(keys)
    d = [(vs[i + 1] - vs[i]) / (ts[i + 1] - ts[i]) for i in range(n - 1)]
    m = [0.0] * n
    for i in range(1, n - 1):
        if d[i - 1] * d[i] > 0:
            h0, h1 = ts[i] - ts[i - 1], ts[i + 1] - ts[i]
            w1, w2 = 2 * h1 + h0, h1 + 2 * h0
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    i = max(j for j in range(n - 1) if ts[j] <= t)
    h = ts[i + 1] - ts[i]
    u = (t - ts[i]) / h
    return ((2 * u ** 3 - 3 * u ** 2 + 1) * vs[i] + (u ** 3 - 2 * u ** 2 + u) * h * m[i]
            + (-2 * u ** 3 + 3 * u ** 2) * vs[i + 1] + (u ** 3 - u ** 2) * h * m[i + 1])


class Track:
    """Anahtar pozlardan kare kare poz. ease 'i' hizlanarak, 'l' sabit hizla (vurus); digerleri yumusak."""

    def __init__(self, keys):
        self.keys = keys                      # [(kare, poz, ease)]
        prm = [params(J) for _, J, _ in keys]
        # acilari bir oncekine gore ac (en kisa yoldan don)
        self.ang = []
        for k, (_, a) in enumerate(prm):
            if k == 0:
                self.ang.append(list(a))
            else:
                prev = self.ang[-1]
                self.ang.append([p + (x - p + math.pi) % (2 * math.pi) - math.pi for p, x in zip(prev, a)])
        self.hip = [h for h, _ in prm]

    def at(self, f):
        ks = self.keys
        for k in range(len(ks) - 1):
            f0, f1, ease = ks[k][0], ks[k + 1][0], ks[k + 1][2]
            if f0 <= f <= f1 and ease in ("i", "l"):
                u = (f - f0) / (f1 - f0)
                u = u * u if ease == "i" else u
                hip = tuple(a + (b - a) * u for a, b in zip(self.hip[k], self.hip[k + 1]))
                return hip, [a + (b - a) * u for a, b in zip(self.ang[k], self.ang[k + 1])]
        T = [k[0] for k in ks]
        hip = tuple(mono(list(zip(T, [h[c] for h in self.hip])), f) for c in (0, 1))
        ang = [mono(list(zip(T, [a[j] for a in self.ang])), f) for j in range(12)]
        return hip, ang


# zamanlama (18 fps). Tarifin 9 karesi anahtar; aralar yumusak, onemli pozlar tutulur.
F_CONTACT = 23                 # 5: temas
F_BLUR = (26, 27)              # 6: uc kopya
F_TRAIL = (28, 29)             # 7: iz
F_END = 30                     # 8: bitiris pozu belirir
N_FR = 47

TB = Track([(0, B1, "o"), (4, B1, "o"),          # 1 kurulma, tutulur
            (10, B2, "o"),                       # 2 kol tepeye, diz kalkar
            (14, B3, "o"), (17, B3, "o"),        # 3 tepede asili (gerilim)
            (20, B4, "i"),                       # 4 kol iner (hizlanarak)
            (F_CONTACT, B5, "l"), (25, B5, "o")])  # hiz kesilmeden temasa  # 5 temas
TA = Track([(0, A1, "o"), (4, A1, "o"), (10, A2, "o"), (14, A3, "o"), (29, A3, "o")])
TE = Track([(F_END, B8, "o"), (F_END + 4, B8, "o"),     # 8 bitiris pozu tutulur
            (F_END + 10, B9, "o"), (N_FR - 1, B9, "o")])  # 9 tekmeyi toplar, durur


def frames_new():
    out = []
    nid = iter(range(90000, 99999))
    trail_ids = [next(nid) for _ in range(9)]
    blur_ids = [next(nid) for _ in range(2)]
    B5p = params(B5)
    A3p = params(A3)
    hips = [70 + 38 * i for i in range(9)]

    def trail(extra_tr):
        tr = []
        for i, x in enumerate(hips):
            k = min(1.0, abs(x - 190) / 180)
            t = min(255, int(30 + 190 * k) + extra_tr)
            col = tuple(int(0x18 + 0x70 * k) for _ in range(3))
            tr.append(inst_p(B5p, trail_ids[i], col, t, dx=x - 230))
        return tr

    for f in range(N_FR):
        if f < F_BLUR[0]:
            insts = [inst_p(TA.at(f), IG_ID, IG_COL), inst_p(TB.at(f), MKR_ID, BLACK)]
        elif f <= F_BLUR[1]:            # 6: titresim, ikinci karede kopyalar biraz daha acilir
            w = 14 if f == F_BLUR[0] else 22
            insts = [inst_p(A3p, IG_ID, IG_COL),
                     inst_p(B5p, blur_ids[0], (0x40, 0x40, 0x40), 150, dx=-w),
                     inst_p(B5p, blur_ids[1], (0x40, 0x40, 0x40), 150, dx=w),
                     inst_p(B5p, MKR_ID, (0x20, 0x20, 0x20), 70 + 30 * (f - F_BLUR[0]))]
        elif f <= F_TRAIL[1]:           # 7: ekrani bolen iz, I.G altta kalir
            insts = [inst_p(A3p, IG_ID, IG_COL)] + trail(0 if f == F_TRAIL[0] else 25)
        else:                           # 8-9: I.G ve iz 5 karede solar; MKR bitiris pozunda
            k = f - F_END
            insts = []
            if k < 5:
                fade = k / 5
                insts.append(inst_p(A3p, IG_ID, (0xc8, 0xbe, 0x8c), int(205 + 45 * fade)))
                insts += trail(int(60 + 150 * fade) + 0)
            insts.append(inst_p(TE.at(f), MKR_ID, BLACK))
        out.append(Frame(insts, tween=1, background=0, camera=None))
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
    print(out, f"{n0} + {len(new)} kare (yeni kareler {n0 + 1}-{n0 + len(new)})")
