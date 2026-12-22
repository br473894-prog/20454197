"""
MKR vs I.G – deneme: ILK KARSILASMA (kare 1032'den itibaren) ve 3B kamerali SERI YUMRUK (deneme_seri.py).

    python3 deneme.py "MKR_vs_IG_MAIN.piv"   -> cikti/MKR_vs_IG_deneme.piv

Jab -> geri kacis -> sag direk -> altina egilme -> I.G geri kacar, MKR kalkip ustune gider.
I.G (#646400) solda, MKR (siyah) sagda. Beyaz zemin, 18 fps, ayaklar y=265'e basar.

Yontem (onceki 8 bolumluk surumden farki):
- Kollar ELLE DEGIL ACIYLA hareket eder: ust kol acisi + dirsek bukulmesi. El omuz etrafinda yay cizer,
  dirsek hicbir zaman taraf degistiremez. Hedefe degmesi gereken karede aci hedeften cozulur (reach).
- Bacaklar ayaktan cozulur; basan ayak kaymaz.
- Vurus anahtari ('hit'): hareket hizlanarak girer ve temasta kesilir. Digerleri durmadan gecer.
- Smear: kolun ara zamanlardaki gercek yeri yari saydam cizilir (yayi izler).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pivot_format import Animation, Frame, Instance  # noqa: E402
from render_piv import BUILTIN  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
MKR_ID, IG_ID = 2706, 2422
IG_COL, BLACK = (0x64, 0x64, 0x00), (0, 0, 0)
G = 265.0
CUBUK = 5                          # kullanicinin "çıbuk" figuru (48 px, 6 kalinlik)


# ------------------------------------------------------------------ egri
def curve(keys, t):
    """keys: [(zaman, deger, tur)]. Monoton kubik; 'hit' anahtarina hizlanarak girer, orada durur."""
    if t <= keys[0][0]:
        return keys[0][1]
    if t >= keys[-1][0]:
        return keys[-1][1]
    i = max(j for j in range(len(keys) - 1) if keys[j][0] <= t)

    def sec(j):
        return (keys[j + 1][1] - keys[j][1]) / (keys[j + 1][0] - keys[j][0])

    def slope(j, side):             # side: -1 anahtara giris, +1 anahtardan cikis
        if keys[j][2] == "hit":
            return 1.8 * sec(j - 1) if side < 0 else 0.0
        if j == 0 or j == len(keys) - 1:
            return 0.0
        a, b = sec(j - 1), sec(j)
        if a * b <= 0:
            return 0.0
        h0, h1 = keys[j][0] - keys[j - 1][0], keys[j + 1][0] - keys[j][0]
        w1, w2 = 2 * h1 + h0, h1 + 2 * h0
        return (w1 + w2) / (w1 / a + w2 / b)
    h = keys[i + 1][0] - keys[i][0]
    u = (t - keys[i][0]) / h
    m0, m1 = slope(i, 1), slope(i + 1, -1)
    return ((2 * u**3 - 3 * u**2 + 1) * keys[i][1] + (u**3 - 2 * u**2 + u) * h * m0
            + (-2 * u**3 + 3 * u**2) * keys[i + 1][1] + (u**3 - u**2) * h * m1)


def limb(root, end, L1, L2, sign):
    """Yuz uzayinda iki kemikli IK. sign: kol +1, bacak -1 (insan bukulme yonu)."""
    dx, dy = end[0] - root[0], end[1] - root[1]
    d = min(max(math.hypot(dx, dy), 1e-6), L1 + L2 - 1e-3)
    a = math.atan2(dy, dx)
    b = math.acos(max(-1.0, min(1.0, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))))
    m = (root[0] + L1 * math.cos(a + sign * b), root[1] + L1 * math.sin(a + sign * b))
    return m, (root[0] + d * math.cos(a), root[1] + d * math.sin(a))


class Fig:
    """Aci uzayi: 0 ileri (bakis yonu), 90 asagi, 180 geri, 270 yukari.
    x y kalca; lean chest neck egim (one +); u1 b1 arka kol (ust kol acisi, dirsek bukulmesi);
    u2 b2 on kol; f1 arka ayak, f2 on ayak (dunya)."""

    def __init__(self, face):
        self.face, self.ch = face, {}

    def k(self, t, kind="m", **kw):
        for n, v in kw.items():
            if n in ("f1", "f2"):
                self.k(t, kind, **{n + "x": v[0], n + "y": v[1]})
                continue
            lst = [q for q in self.ch.setdefault(n, []) if q[0] != t]
            self.ch[n] = sorted(lst + [(t, float(v), kind)])

    def v(self, n, t):
        return curve(self.ch[n], t)

    def step(self, foot, t0, t1, x, lift=9):
        """Basili ayak t0'da kalkar, t1'de x'e basar."""
        x0 = self.v(foot + "x", t0)
        self.k(t0, **{foot: (x0, G)})
        self.k((t0 + t1) / 2, **{foot: (x0 + (x - x0) * 0.55, G - lift)})
        self.k(t1, **{foot: (x, G)})

    def spine(self, t):
        F, p = self.face, (self.v("x", t), self.v("y", t))
        J, a = {0: p}, -90.0
        for j, (n, L) in enumerate((("lean", 32), ("chest", 32), ("neck", 33)), 1):
            a += self.v(n, t)
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            p = (p[0] + F * L * c, p[1] + L * s)
            J[j] = p
        J[4] = (p[0] - F * 20 * c, p[1] - 20 * s)
        return J

    def head(self, t):
        J = self.spine(t)
        return ((J[3][0] + J[4][0]) / 2, (J[3][1] + J[4][1]) / 2)

    def joints(self, t):
        F, J = self.face, self.spine(t)
        for n, e, h in (("1", 5, 7), ("2", 6, 8)):
            u, b = self.v("u" + n, t), self.v("b" + n, t)
            cu, cf = math.radians(u), math.radians(u - b)
            J[e] = (J[2][0] + F * 38 * math.cos(cu), J[2][1] + 38 * math.sin(cu))
            J[h] = (J[e][0] + F * 40 * math.cos(cf), J[e][1] + 40 * math.sin(cf))
        for n, k, f in (("f1", 9, 11), ("f2", 10, 12)):
            m, e = limb((J[0][0] * F, J[0][1]), (self.v(n + "x", t) * F, self.v(n + "y", t)), 50, 50, -1)
            J[k], J[f] = (m[0] * F, m[1]), (e[0] * F, e[1])
        return J

    def reach(self, t, arm, p, kind="m", turn=0):
        """t aninda yumruk p'ye degsin: kol acilarini cozer. turn: kac tam tur ustunde (surekli aci icin)."""
        F, c = self.face, self.spine(t)[2]
        m, e = limb((c[0] * F, c[1]), (p[0] * F, p[1]), 38, 40, 1)
        u = math.degrees(math.atan2(m[1] - c[1], m[0] - c[0] * F))
        w = math.degrees(math.atan2(e[1] - m[1], e[0] - m[0]))
        self.k(t, kind, **{"u" + arm: u + 360 * turn, "b" + arm: (u - w) % 360})


# ------------------------------------------------------------------ sahne
GUARD = dict(u1=78, b1=128, u2=52, b2=112)         # yumruklar cene onunde, dirsekler asagida

T_JAB, T_HOOK, T_END = 12, 23, 42
SMEAR = {}                                          # zaman -> [(figur, kol)]


def scene():
    O, K = Fig(1), Fig(-1)
    # ---- baslangic: gard; MKR yarim adim sokulur, I.G agirligini one alir
    O.k(0, x=114, y=179, lean=8, chest=7, neck=-4, f1=(92, G), f2=(142, G), **GUARD)
    K.k(0, x=290, y=179, lean=8, chest=7, neck=-4, f1=(314, G), f2=(266, G), **GUARD)
    K.step("f2", 0, 3, 252, lift=5)
    K.k(5, x=277, y=181, lean=10, chest=7, neck=-4)
    K.step("f1", 3, 6, 302, lift=4)

    # ---- I.G JAB: coker (hazirlik), on ayakla iceri dalar, omuz one doner
    O.k(5, x=119, y=180, lean=9, chest=7, neck=-4, **GUARD)
    O.k(8, x=113, y=187, lean=2, chest=5, neck=1, u2=74, b2=126, u1=82, b1=130)
    O.step("f2", 8, 11.5, 180, lift=8)
    O.k(T_JAB, x=150, y=185, lean=17, chest=11, neck=-14)
    O.k(T_JAB, "hit", u2=-15, b2=2)
    O.k(T_JAB + 1.5, x=152, y=185, lean=18, chest=11, neck=-14, u2=-14, b2=3)
    O.step("f1", T_JAB + 0.5, T_JAB + 4, 126, lift=6)
    # MKR: arka ayagi acip agirligi geriye alir, bas yumrugun onunden cekilir
    K.k(8.5, x=276, y=181, lean=9, chest=7, neck=-4, **GUARD)
    K.step("f1", 8.5, 12, 324, lift=5)
    K.k(T_JAB, x=289, y=185, lean=-9, chest=-9, neck=-8, u1=96, b1=134, u2=84, b2=126)
    K.k(T_JAB + 2, x=289, y=185, lean=-8, chest=-8, neck=-6)
    K.k(17, x=288, y=184, lean=7, chest=8, neck=-3, **GUARD)

    # ---- I.G SAG DIREK: yumruk kaburgada kurulur, omuzdan DUZ cikar (yukaridan inmez)
    O.k(17, x=149, y=183, lean=5, chest=2, neck=3, u2=54, b2=112, u1=112, b1=122)
    O.k(20, x=145, y=187, lean=-6, chest=-6, neck=12, u1=158, b1=132, u2=46, b2=92)
    O.k(21, x=147, y=187, lean=-3, chest=-4, neck=9, u1=160, b1=130)
    O.k(22, x=153, y=184, lean=8, chest=6, neck=-4, u1=78, b1=92)
    O.k(T_HOOK, x=160, y=184, lean=17, chest=12, neck=-14, u1=-20, b1=3, u2=78, b2=112)
    O.k(24, x=163, y=185, lean=20, chest=14, neck=-16, u1=-14, b1=8)
    O.k(26, x=161, y=185, lean=17, chest=12, neck=-12, u1=34, b1=70, u2=92, b2=112)
    O.k(28, x=153, y=182, lean=9, chest=8, neck=-6, u1=66, b1=112)
    # MKR: dizlerinden coker, bas one-asagi yay cizer, yumruk ustunden gecer
    K.k(20, x=289, y=184, lean=8, chest=8, neck=-4, **GUARD)
    K.k(22.5, x=295, y=198, lean=30, chest=16, neck=-6)
    K.k(24, x=297, y=204, lean=39, chest=18, neck=-14, u1=92, b1=128, u2=66, b2=118)
    # ---- MKR egildigi yerden kalkarken one adimlar, gardi kapali
    K.step("f2", 24, 27, 242, lift=4)
    K.k(27, x=286, y=200, lean=30, chest=14, neck=-14, u1=86, b1=128, u2=60, b2=115)
    K.step("f1", 28, 32, 290, lift=6)
    K.k(32, x=268, y=187, lean=17, chest=9, neck=-6, **GUARD)
    K.k(T_END, x=248, y=182, lean=11, chest=7, neck=0, **GUARD)
    # ---- I.G bosa vurunca dengesini toplamak icin iki adim geri kacar (aparkat yok)
    for a, b, foot, x in ((27, 30.5, "f1", 80), (30, 33.5, "f2", 128), (33, 37, "f1", 24), (36.5, 40.5, "f2", 78)):
        O.step(foot, a, b, x, lift=7)
    O.k(32, x=119, y=182, lean=5, chest=6, neck=-4, **GUARD)
    O.k(37, x=72, y=184, lean=5, chest=6, neck=-4)
    O.k(40.5, x=54, y=187, lean=9, chest=8, neck=-6)
    O.k(T_END, x=50, y=185, lean=9, chest=8, neck=-6, **GUARD)
    SMEAR.update({12: [(O, "2", 0.5)], 22: [(O, "1", 0.8)], 23: [(O, "1", 0.9)], 24: [(O, "1", 0.8)]})
    return O, K


# ------------------------------------------------------------------ cizim
def inst(J, iid, color, tr=0):
    ang, lens = [], []
    for j, sg in enumerate(BUILTIN.segments):
        p, e = J[sg.parent], J[BUILTIN.end_joint(j)]
        ang.append(math.atan2(e[1] - p[1], e[0] - p[0]))
        lens.append(max(math.dist(p, e), 0.5))
    return Instance(iid, 1, ang, J[0][0], J[0][1], 1.0, bytes(color) + b"\xff", int(tr), lengths=lens)


def line(iid, p, q, width, color, tr):
    k = max(width / 6.0, 0.05)
    return Instance(iid, CUBUK, [math.atan2(q[1] - p[1], q[0] - p[0])], p[0], p[1], k, bytes(color) + b"\xff",
                    int(tr), lengths=[max(math.dist(p, q), 0.5) / k])


def frames_new():
    O, K = scene()
    out = []
    for t in range(T_END + 1):
        insts = []
        if t in SMEAR:
            for (F, arm, span) in SMEAR[t]:
                e, h = (5, 7) if arm == "1" else (6, 8)
                col = IG_COL if F is O else BLACK
                for m in range(4):                          # eskiden yeniye: gittikce koyu
                    J = F.joints(t - span * (4 - m) / 4)
                    tr = 215 - 35 * m
                    insts.append(line(91000 + 10 * m, J[2], J[e], 13, col, tr))
                    insts.append(line(91001 + 10 * m, J[e], J[h], 13, col, tr))
        insts += [inst(O.joints(t), IG_ID, IG_COL), inst(K.joints(t), MKR_ID, BLACK)]
        out.append(Frame(insts, tween=1, background=0, camera=None))
    return out


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "MKR_vs_IG_MAIN.piv"
    anim = Animation.load_piv(src)
    n0 = len(anim.frames)
    import deneme_seri
    import deneme_atom
    import deneme_firlat
    import deneme_kilic
    import deneme_naoya
    import deneme_son
    import deneme_sonuc
    import deneme_yumruk
    import deneme_final
    import deneme_iz
    new = frames_new() + deneme_seri.frames_new() + deneme_son.frames_new(anim) + deneme_naoya.frames_new() \
        + deneme_kilic.frames_new() + deneme_atom.frames_new() \
        + deneme_sonuc.frames_new() + deneme_firlat.frames_new() + deneme_yumruk.frames_new() + deneme_final.frames_new() + deneme_iz.frames_new()
    anim.frames.extend(new)
    out = os.path.join(ROOT, "cikti", "MKR_vs_IG_deneme.piv")
    anim.save_piv(out)
    assert Animation.load_piv(out).to_bytes() == anim.to_bytes()
    print(out, f"{n0} + {len(new)} kare (yeni {n0 + 1}-{n0 + len(new)}, {len(new) / 18:.1f} sn)")
