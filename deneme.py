"""
MKR vs I.G – deneme: kullanicinin kare kare tarifi (kare 1032'den itibaren 9 kare).

    python3 deneme.py "MKR_vs_IG_MAIN.piv"   -> cikti/MKR_vs_IG_deneme.piv

Kullanicinin 1031 karesi oldugu gibi kalir; sonuna 9 kare eklenir (tween yok, her kare bir poz).
Tarifteki koordinatlar 800x600 tuvalde; bizim tuval 400x300, hepsi yariya bolunur. Yariya bolununce
Pivot'un varsayilan cop adaminin olculerine (bacak 50+50, kol 38+40, kalcadan kafa ortasina 87) tam
uyuyor, bu yuzden pozlar eklem koordinatlarindan dogrudan kurulur (uzunluklar korunarak IK ile).

A = I.G (#646400, kurban, solda), B = MKR (siyah, saldiran). Duz beyaz zemin; yer cizgisi ve dekor yok.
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


def frames_new():
    out = []
    nid = iter(range(90000, 99999))
    trail_ids = [next(nid) for _ in range(9)]
    blur_ids = [next(nid) for _ in range(2)]
    # 1-5: duz pozlar
    for a, b in ((A1, B1), (A2, B2), (A3, B3), (A3, B4), (A3, B5)):
        out.append([inst(a, IG_ID, IG_COL), inst(b, MKR_ID, BLACK)])
    # 6: uc yari saydam kopya yan yana (orta en koyu)
    out.append([inst(A3, IG_ID, IG_COL),
                inst(B5, blur_ids[0], (0x40, 0x40, 0x40), 150, dx=-14),
                inst(B5, blur_ids[1], (0x40, 0x40, 0x40), 150, dx=14),
                inst(B5, MKR_ID, (0x20, 0x20, 0x20), 70)])
    # 7: ekrani bolen iz; A'nin icinden gecer (A altta kalir). Ortadakiler en koyu, uclar solar.
    hips = [70 + 38 * i for i in range(9)]

    def trail(fade):
        tr = []
        for i, x in enumerate(hips):
            k = min(1.0, abs(x - 190) / 180)
            t = int(30 + 190 * k) if fade is None else fade
            col = tuple(int(0x18 + 0x70 * k) for _ in range(3))
            tr.append(inst(B5, trail_ids[i], col, t, dx=x - 230))
        return tr
    out.append([inst(A3, IG_ID, IG_COL)] + trail(None))
    # 8: A solup kayboluyor, iz sonuyor; B ortada bitiris pozunda
    out.append([inst(A3, IG_ID, (0xc8, 0xbe, 0x8c), 205)] + trail(238) + [inst(B8, MKR_ID, BLACK)])
    # 9: yalniz B; tekmeyi toplar
    out.append([inst(B9, MKR_ID, BLACK)])
    return [Frame(insts, tween=1, background=0, camera=None) for insts in out]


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
