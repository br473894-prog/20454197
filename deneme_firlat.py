"""
MKR vs I.G – deneme, 8. bolum: KILIC KIRILIR, FIRLATILIR (deneme.py bunu sonucun arkasina ekler).

Yerel zaman s (1..END).
A yakin: kilic uc hamlede catlar (CR), dagilir (SH); MKR elinde kalan sapa bakar.
B genis: dogrulur, ayaklari yerinde doner, sapi I.G'ye firlatir (REL).
C I.G yakin: arkasina BAKMADAN yakalar (CATCH), agir agir kalkar.
D genis: doner, sapi yere birakir; ikisi de yumruk gardina gecer.
"""
import math
import random

import deneme as D
import deneme_atom as A
import deneme_kilic as L
import deneme_seri as Q
import deneme_son as Z
import deneme_sonuc as R
from pivot_format import Frame

G, sm, lerp, add = 265.0, Q.smooth, Q.lerp, Q.add
BLACK, WHITE = (0, 0, 0), (255, 255, 255)
CLOSE, CR, SH, WIDE, REL, IGC, CATCH, DUEL, DROP, END = 5, (13, 22, 27), 34, 80, 125, 129, 137, 184, 206, 246
H0 = A.HOME


# ------------------------------------------------------------------ govde: dunya koordinati, donus dahil
class Act(L.Spring):
    """Govde yayli; eller gogse gore dunya yonunde; yaw 0 saga, 180 sola bakar. Donus dusey eksende GERCEK donustur
    (kemikler kameraya dogru doner), o yuzden hicbir eklem ters yone atlamaz."""

    def pose(self, t):
        v = lambda n: self.v(n, t)
        f, z = math.cos(math.radians(v("yaw"))), -math.sin(math.radians(v("yaw")))
        p, a = (v("x"), v("y"), 0.0), -90.0
        O = {"fw": (f, 0, z)}
        O["hip"] = O["p1"] = O["p2"] = p
        for n, j, l in (("lean", "belly", 32), ("chest", "chest", 32), ("neck", "head", 23)):
            a += v(n)
            c = l * math.cos(math.radians(a))
            p = O[j] = add(p, (f * c, l * math.sin(math.radians(a)), z * c))
        O["s1"] = O["s2"] = O["chest"]
        for n in "12":
            h = (O["chest"][0] + v("h" + n + "x"), O["chest"][1] + v("h" + n + "y"), O["chest"][2])
            e = Q.sub(h, O["chest"])                           # dirsek hep ayni yone bukulur (insan eklemi): kol nereye donerse donsun
            u = e[0] * f + e[2] * z
            O["e" + n], O["h" + n] = Q.ik3(O["chest"], h, 38, 40, (-e[1] * f, u, -e[1] * z))
            O["k" + n], O["f" + n] = Q.ik3(O["hip"], (v("f" + n + "x"), v("f" + n + "y"), 0.0), 50, 50, (f, 0.0, z))
        d = math.radians(v("sw"))
        return O, O["h1"], (math.cos(d), math.sin(d), 0.0)


def mkr_act():
    M, S = Act(-1), A.POSE
    k = lambda t, kind="m", **q: M.k(t, kind, **q)
    h1 = lambda t, x, y, kind="m": k(t, kind, h1x=x, h1y=y)
    h2 = lambda t, x, y, kind="m": k(t, kind, h2x=x, h2y=y)
    k(0, x=S["x"], y=S["y"], lean=S["lean"], chest=S["chest"], neck=S["neck"], yaw=180, sw=138, f1=(H0 - 60, G), f2=(H0 + 60, G))
    c, h, dv = A.STILL[0]["chest"], A.STILL[1], A.STILL[2]
    h1(0, h[0] - c[0], h[1] - c[1])
    g = A.STILL[0]["h2"]
    h2(0, g[0] - c[0], g[1] - c[1])
    # kilic dagilir: agirligi gidince eli azicik kalkar; once basi, sonra eli
    k(SH, x=S["x"], y=S["y"], lean=S["lean"], chest=S["chest"], neck=S["neck"], sw=138)
    h1(SH, *(M.v(n, 0) for n in ("h1x", "h1y")))
    h2(SH, *(M.v(n, 0) for n in ("h2x", "h2y")))
    h1(SH + 3, -42, 20)
    h1(SH + 8, -42, 25)
    k(SH + 3, sw=146)
    k(SH + 8, sw=138)
    k(SH + 9, neck=-9)
    k(SH + 14, neck=9, chest=12)
    h2(SH + 9, -32, 18)
    h2(SH + 22, 4, 64)
    h1(SH + 14, -42, 27)
    k(SH + 15, sw=136)
    h1(SH + 25, -47, -6)
    k(SH + 26, sw=258, neck=0, chest=8, y=205, lean=17)
    k(SH + 32, sw=246)
    k(SH + 38, sw=275)                                         # bilegini cevirip obur yuzune bakar
    k(SH + 44, sw=256, neck=2)
    h1(WIDE, -47, -4)
    k(WIDE, y=205, lean=17, chest=8, neck=2, sw=256)
    # dogrulur: bacaklar duzelir, donus o anda olur
    k(WIDE + 6, y=208, lean=19, chest=9, neck=6)
    k(WIDE + 17, y=187, lean=0, chest=1, neck=0, x=H0)
    h1(WIDE + 14, -16, 66)
    k(WIDE + 14, sw=126)
    h2(WIDE + 12, 6, 70)
    k(WIDE + 16, yaw=180)
    k(WIDE + 25, yaw=0, x=H0, y=187, lean=0, chest=1, neck=0)
    h1(WIDE + 24, -6, 74)
    h2(WIDE + 24, 8, 71)
    # firlatma: el onden omzun ustune kalkar, geri gerilir, bir an durur, butun govdeyle atar
    k(WIDE + 25, sw=112)
    h1(WIDE + 29, 36, 46)
    k(WIDE + 29, sw=40)
    h1(WIDE + 33, 26, -44)
    k(WIDE + 33, sw=-50)
    k(WIDE + 37, x=H0 - 9, y=200, lean=-13, chest=-9, neck=8, sw=-128)
    h1(WIDE + 35, -8, -72)
    h1(WIDE + 38, -58, -36)
    h2(WIDE + 28, 14, 68)
    h2(WIDE + 37, 48, 8)
    k(REL - 4, x=H0 - 11, y=202, lean=-15, chest=-10, neck=9, sw=-136)
    h1(REL - 4, -66, -24)
    h1(REL - 3, -52, -50)
    h2(REL - 4, 50, 10)
    k(REL - 1, x=H0 + 10, y=201, lean=22, chest=14, neck=-14)
    h1(REL - 2, 2, -75)
    k(REL - 2, sw=-95)
    h1(REL, 70, -14)
    k(REL, sw=-8)
    h2(REL, 6, 60)
    k(REL + 3, x=H0 + 14, y=205, lean=30, chest=18, neck=-20)
    h1(REL + 3, 50, 46)
    h1(REL + 8, 22, 66)
    h2(REL + 6, -18, 62)
    k(REL + 14, x=H0 + 8, y=199, lean=15, chest=9, neck=-8)
    # karsilasma: yakalandigini gorur, dogrulur, yumruklarini sikar
    k(DUEL, x=H0 + 8, y=199, lean=15, chest=9, neck=-8)
    h1(DUEL, 14, 68)
    h2(DUEL, -6, 68)
    k(DUEL + 9, x=H0, y=191, lean=3, chest=2, neck=1)
    h1(DUEL + 10, 6, 71)
    h2(DUEL + 10, -4, 71)
    k(DROP + 4, x=H0, y=191, lean=3, chest=3, neck=7)          # yere dusen sapa bakar
    k(DROP + 11, neck=1, lean=3, chest=3, x=H0, y=191)
    h1(DROP + 11, 6, 71)
    h2(DROP + 11, -4, 71)
    k(DROP + 21, x=H0 + 8, y=203, lean=13, chest=9, neck=-9)
    h1(DROP + 21, 36, -6)
    h2(DROP + 19, 48, 6)
    k(END, x=H0 + 8, y=203, lean=13, chest=9, neck=-9)
    M.build(0, END + 1)
    return M


def ig_act(O):
    """O: sonuc sahnesinin I.G'si; oradaki son pozdan devam eder."""
    M, e, J = Act(1), float(R.END), O.joints(R.END)
    k = lambda t, kind="m", **q: M.k(t, kind, **q)
    h1 = lambda t, x, y, kind="m": k(t, kind, h1x=x, h1y=y)
    h2 = lambda t, x, y, kind="m": k(t, kind, h2x=x, h2y=y)
    st = {n: O.v(n, e) for n in ("x", "y", "lean", "chest", "neck", "f1x", "f1y", "f2x", "f2y")}
    k(0, yaw=0, sw=0, **st)
    for t in (0, CATCH - 8):
        h1(t, J[7][0] - J[2][0], J[7][1] - J[2][1])
        h2(t, J[8][0] - J[2][0], J[8][1] - J[2][1])
    k(CATCH - 3, **{n: st[n] for n in ("x", "y", "lean", "chest", "neck")})
    # bakmadan yakalar: kol onden omzunun ustune savrulur, el bir anda kapanir
    h1(CATCH - 6, 34, 40)
    h1(CATCH - 4, 52, -12)
    h1(CATCH - 2, 18, -64)
    h1(CATCH, -46, -40, "hit")
    k(CATCH, x=st["x"] + 1, y=st["y"] + 1, lean=st["lean"] + 2, chest=st["chest"] + 2, neck=st["neck"] + 5)
    h1(CATCH + 2, -38, -46)
    h1(CATCH + 6, -44, -41)
    k(CATCH + 7, x=st["x"], y=st["y"], lean=st["lean"], chest=st["chest"], neck=st["neck"])
    k(CATCH + 13, neck=st["neck"], chest=st["chest"], y=st["y"], x=st["x"], lean=st["lean"])
    k(CATCH + 19, neck=-14, chest=10)                          # basini kaldirir
    h1(CATCH + 16, -44, -41)
    h2(CATCH + 15, *(M.v(n, 0) for n in ("h2x", "h2y")))
    # kalkar: agirligi bacaklara gecer, arka ayak acilir
    X = st["f1x"]
    k(CATCH + 24, x=X + 26, y=214, lean=42, chest=14, neck=-12)
    h2(CATCH + 24, 32, 68)
    M.step("f2", CATCH + 22, CATCH + 30, X + 46, lift=7)
    k(CATCH + 32, x=X + 24, y=195, lean=24, chest=12, neck=-4)
    h2(CATCH + 33, 12, 73)
    h1(CATCH + 24, 8, -60)                                     # sapi onune indirir, bakar
    h1(CATCH + 31, 46, -8)
    h1(CATCH + 37, 44, 8)
    h1(DUEL - 2, 24, 62)
    k(DUEL, x=X + 23, y=172, lean=5, chest=6, neck=5)
    k(DUEL + 5, x=X + 23, y=170, lean=2, chest=3, neck=4)
    k(DUEL + 3, yaw=0)
    k(DUEL + 12, yaw=180, x=X + 23, y=170, lean=1, chest=2, neck=0)
    h1(DUEL + 4, 8, 74)
    h2(DUEL + 3, 6, 74)
    h1(DUEL + 12, -10, 72)
    h2(DUEL + 12, 8, 73)
    # sapi one uzatir, elini acar
    h1(DROP - 2, -44, 42)
    k(DROP - 2, neck=3, lean=2, chest=3, x=X + 23, y=171)
    h1(DROP + 3, -44, 38)
    h1(DROP + 10, -20, 66)
    k(DROP + 12, x=X + 23, y=171, lean=2, chest=3, neck=1)
    h2(DROP + 12, 8, 73)
    M.step("f1", DROP + 12, DROP + 19, X - 26, lift=8)
    k(DROP + 22, x=X + 6, y=184, lean=12, chest=8, neck=-7)
    h1(DROP + 22, -34, -8)
    h2(DROP + 24, -46, 4)
    k(END, x=X + 6, y=184, lean=12, chest=8, neck=-7)
    M.build(0, END + 1)
    return M


class IgView:
    """sonuc.draw_ig'in bekledigi arayuz; poz s anindan, yaralar tam acik cizilir."""

    def __init__(self, M, s):
        P = M.pose(s)[0]
        self.J = {i: P[n][:2] for i, n in enumerate(("hip", "belly", "chest", "head", "head", "e1", "e2", "h1", "h2", "k1", "k2", "f1", "f2"))}

    def joints(self, _):
        return self.J

    def head(self, _):
        return self.J[3]


# ------------------------------------------------------------------ kilic parcalari
WID = [7.5, 7.5, 7.3, 7.0, 6.6, 6.0, 4.8, 1.2]                 # L.sword ile ayni bicim
CUTS = [(17, 3), (30, -3.5), (41, 2.5), (55, 4), (66, -3), (78, 2), (88, -2)]          # kiriklar: govdede yer, egim
ORDER = (3, 1, 5, 0, 4, 2, 6)                                  # catlama sirasi


def blade_pt(h, dv, side, r, up):
    """Celigin r uzakligindaki kenar noktasi (up +1 / -1)."""
    x = max(0.0, min(1.0, r / L.BLADE))
    i = min(6, int(x * 7))
    w = WID[i] + (WID[i + 1] - WID[i]) * (x * 7 - i)
    return add(add(h, dv, 14 + r), side, -5.5 * math.sin(math.pi * x * .9) + up * w / 2)


def polys(h, dv, side):
    E = [(0, 0)] + CUTS + [(L.BLADE, 0)]
    q = lambda r, u: blade_pt(h, dv, side, r, u)[:2]
    return [[q(a + s, 1), q(b + t, 1), q(b - t, -1), q(a - s, -1)] for (a, s), (b, t) in zip(E, E[1:])]


def steel(dr, W):
    R.fill(dr, W, L.STEEL)
    for a, b in zip(W, W[1:] + W[:1]):
        dr.seg((*a, 0), (*b, 0), 1.6, L.LINE)


def stub(dr, h, dv, side):
    """Kabza ve kirik celik."""
    steel(dr, polys(h, dv, side)[0])
    L.hilt(dr, h, dv, side)


def cracked(s):
    """Catlaklar celigi boydan boya zikzakla keser; her hamlede biri degil bir kaci."""
    n = sum((1, 2, 4)[i] for i, t in enumerate(CR) if s >= t)

    def draw(dr, h, dv, side):
        L.sword(dr, h, dv, side)
        for j in ORDER[:n]:
            r, e = CUTS[j]
            p = [blade_pt(h, dv, side, r + e * u + (1.8 if m == 1 else -1.4 if m == 2 else 0), u) for m, u in enumerate((1.3, .35, -.35, -1.3))]
            for a, b in zip(p, p[1:]):
                dr.seg(a, b, 1.7, L.LINE)
    return draw


class Body:
    """Dusen kati parca: yercekimi, seker, uzun ekseni yere yatar. path[i]: i. karede (x, y, aci)."""

    def __init__(self, x, y, vx, vy, a, w, half, n, thick=3.0):
        self.path = [(x, y, a)]
        hit = 0
        for _ in range(n):
            for _ in range(4):
                vy += .85 / 4
                x, y, a = x + vx / 4, y + vy / 4, a + w / 4
                low = 265 - thick - half * abs(math.sin(a)) * (1 if hit < 2 else .6)
                if y > low and vy > 0:
                    y, hit = low, hit + 1
                    vy *= -.38 if vy > 1.4 else 0
                    vx, w = vx * .6, w * -.45
                if hit:
                    flat = math.pi * round(a / math.pi)
                    a += (flat - a) * (.05 if hit < 2 else .14)
                    w *= .8
            self.path.append((x, y, a))

    def at(self, t):
        t = max(0.0, min(len(self.path) - 1.001, t))
        i = int(t)
        return lerp(self.path[i], self.path[i + 1], t - i)


def make_pieces(M):
    h, dv = M.pose(SH)[1:]
    side, r, out = (dv[1], -dv[0], 0.0), random.Random(3), []
    base = math.atan2(dv[1], dv[0])
    for i, W in enumerate(polys(h, dv, side)[1:]):
        x, y = sum(p[0] for p in W) / 4, sum(p[1] for p in W) / 4
        shape = [((p[0] - x) * math.cos(-base) - (p[1] - y) * math.sin(-base), (p[0] - x) * math.sin(-base) + (p[1] - y) * math.cos(-base)) for p in W]
        half = max(abs(q[0]) for q in shape)
        out.append((shape, Body(x, y, r.uniform(-2.2, 1.6), r.uniform(-4.6, -1.2), base, r.uniform(.12, .3) * r.choice((-1, 1)), half, 90)))
    for _ in range(12):                                        # kiymiklar
        u = r.uniform(12, 92)
        p = blade_pt(h, dv, side, u, 0)
        L_ = r.uniform(2, 4)
        out.append((L_, Body(p[0], p[1], r.uniform(-5, 4), r.uniform(-7.5, -1), r.uniform(0, 3), r.uniform(-.6, .6), L_, 90, 1.5)))
    return out


def draw_pieces(dr, B, s):
    for shape, b in B:
        x, y, a = b.at(s - SH)
        c, q = math.cos(a), math.sin(a)
        if isinstance(shape, float):
            dr.seg((x - c * shape, y - q * shape, 0), (x + c * shape, y + q * shape, 0), 2.2, L.STEEL_D)
        else:
            steel(dr, [(x + p[0] * c - p[1] * q, y + p[0] * q + p[1] * c) for p in shape])


# ------------------------------------------------------------------ sapin yolu
SPIN = 900.0


def flight(M, N, s):
    """REL..CATCH: MKR'nin elinden I.G'nin eline (iki ucta da ele oturur)."""
    (_, p, d), (_, q, _) = M.pose(REL), N.pose(CATCH)
    u = (s - REL) / (CATCH - REL)
    a = math.radians(M.v("sw", REL) + SPIN * u)
    x = lerp(p, q, u)
    return (x[0], x[1] - 4 * 13 * u * (1 - u), 0.0), (math.cos(a), math.sin(a), 0.0)


def held(M, N, s):
    """I.G'nin elinde: omzunun ustunden onune gelir, sonra asagi sarkar."""
    a0 = M.v("sw", REL) + SPIN
    a = D.curve([(CATCH, a0, "m"), (CATCH + 2, a0 + 16, "m"), (CATCH + 6, a0 - 4, "m"), (CATCH + 16, a0, "m"), (CATCH + 24, 970, "m"),
                 (CATCH + 32, 1010, "m"), (CATCH + 38, 1016, "m"), (DUEL - 1, 1130, "m"), (DUEL + 12, 1200, "m"), (DROP - 2, 1244, "m"),
                 (DROP, 1248, "m")], s)
    return N.pose(s)[1], (math.cos(math.radians(a)), math.sin(math.radians(a)), 0.0), math.radians(a)


# ------------------------------------------------------------------ kare
def camera(s):
    a = [(SH, 4), (CATCH + 1, 5)]                               # sarsinti impact frame'den SONRA
    kick = (0, 0)
    for t, k in a:
        if 0 <= s - t < 6:
            v = k * math.exp(-(s - t) / 1.6) * (-1) ** int(s)
            kick = (v, -.6 * v)
    if s < CLOSE:
        return Z.cam_at(A.CX, A.CY, A.SC, 0, kick)
    if s < WIDE:
        return Z.cam_at(-542, 176, 1.32, 0, kick)
    if IGC <= s < DUEL:
        return Z.cam_at(-128, 170, 1.24, 0, kick)
    return Z.cam_at(-316, 142, .72, 0, kick)


def frame(E, s):
    base, M, N, pieces, fall, drips = E
    cam, V = camera(s), IgView(N, s)
    R1, h, dv = M.pose(s)
    if s == CATCH:                                             # tek kare: siyah zeminde beyaz, kamera sabit
        dr = A.Mono(cam)
        p, r = N.pose(s)[1], random.Random(5)
        dr.raw = True
        for i in range(11):
            a = math.tau * (i + r.uniform(-.35, .35)) / 11
            f0, f1 = r.uniform(26, 38), r.uniform(52, 120)
            dr.seg((p[0] + f0 * math.cos(a), p[1] + f0 * math.sin(a), 0), (p[0] + f1 * math.cos(a), p[1] + f1 * math.sin(a), 0),
                   r.uniform(5, 9), WHITE, wb=1, parts=4)
        dr.raw = False
        q, d, _ = held(M, N, s)
        stub(dr, q, d, (-d[1], d[0], 0.0))
        R.draw_ig(dr, V, 999)
        return Frame(dr.items, tween=1, background=Z.BG_BLACK, camera=None)
    dr = Q.Draw(cam)
    c = float(R.END) + s
    R.settled(dr, base, c)
    if s >= SH:
        draw_pieces(dr, pieces, s)
    if CATCH < s < DROP:
        q, d, _ = held(M, N, s)
        stub(dr, q, d, (-d[1], d[0], 0.0))
    R.draw_ig(dr, V, 999)
    if not IGC <= s < DUEL:
        A.mkr(dr, R1, h, dv, BLACK, cracked(s) if s < SH else stub if s < REL else None)
    if REL <= s < CATCH:
        p, d = flight(M, N, s)
        stub(dr, p, d, (-d[1], d[0], 0.0))
    if s >= DROP:
        x, y, a = fall.at(s - DROP)
        d = (math.cos(a), math.sin(a), 0.0)
        stub(dr, (x, y, 0.0), d, (-d[1], d[0], 0.0))
    R.draw_scraps(dr, base[7], c)
    R.draw_blood(dr, base[6], c)
    R.draw_blood(dr, drips, s)
    return Frame(dr.items, tween=1, background=0, camera=None)


def setup():
    base = R.setup()
    M, N = mkr_act(), ig_act(base[3])
    q, d, a = held(M, N, DROP)
    fall = Body(q[0], q[1], -3.0, -2.0, a, -.16, 14, 60, 4.0)
    r, drips = random.Random(9), []
    for t in range(4, END, 9):                                 # yaralardan tek tek damlar
        J = IgView(N, t).J
        i, j, u, _, _ = R.WOUNDS[(t * 5) % 4]
        p = lerp(J[i], J[j], u)
        drips.append((t + .3, p[0], p[1], r.uniform(-.3, .3), .5, 3.5, R.BLOOD))
    return base, M, N, make_pieces(M), fall, drips


def frames_new():
    E = setup()
    return [frame(E, float(s)) for s in range(1, END + 1)]
