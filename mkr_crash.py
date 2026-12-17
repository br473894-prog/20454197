"""
MKR vs I.G – parca 2: ikinci crashout (parca 1'in son karesinden sonra).

Kullanici: "kamera MKR'nin yine onune gelsin, MKR kafasini tutsun ve kivransin, aura her saniye
guclensin, sonra kaliteli farkli assetler kullanan benim yaptigim tarzda bir impact frame sequence
olsun, sonra MKR'nin butun aurasi ve gucu (sag) yumruga iletilsin, yumrugunu geriye ve yukari
kaldirsin; aura o kadar guclu olsun ki elektrik gibi her yere dallansin, kalin kalin, slow mo,
yerden de yukselsin."

Cekimler (u = parca 2'nin yerel karesi, 1'den baslar):
  A   1- 72  onden yakin plan: basini tutup kivranir; her saniye (18 kare) bir guc dalgasi:
             aura bir kademe buyur, kirmizi parlama, sarsinti, kivilcim, kirmizi kureler.
  B  73- 82  impact dizisi: 10 kare, her biri farkli grafik (kullanicinin 889-898 dizisi gibi:
             siyah/beyaz zitlik, yerden smear dikenleri, igne cizgileri, KJ light, Destello 04...).
  C  83-126  genis yan plan: dev aura, yerden kalkan taslar. Sonra aura daralip sag yumruga akar.
  C2 127-148 yumrugun yakin plani: kirmizi-pembe parlayan yumruk, etrafinda siyah alev.
  D  149-230 yumrugu geriye-yukari kaldirir; kalin kirmizi simsekler agir cekimde dallanir,
             yerden de yukselir.

Onden gorunus icin yerlesik cop adam rig'siz kurulur (FrontFig): bacaklar dizler yana acilmadan
durur; comelmede uyluk kameraya dogru kisalir (2B'de dizler yana acilan "M" bacak olmaz).
"""
import math
import random
import struct

import mkr_devam as M
import rig
from rig import body_points
from pivot_format import Frame, Instance
from render_piv import BUILTIN

G = M.G
FX = 200.0                        # onden cekimde MKR'nin dunya x'i
RED = (0xd0, 0x00, 0x00)
DARK = (0x1a, 0x00, 0x00)
PINK = (0xff, 0x9a, 0xb4)


# ------------------------------------------------------------------ yardimcilar
def mono(keys, t):
    """Fritsch-Carlson monoton kubik: anahtarlardan durmadan gecer, asma yapmaz; uclarda sabit."""
    if t <= keys[0][0]:
        return keys[0][1]
    if t >= keys[-1][0]:
        return keys[-1][1]
    ts = [k[0] for k in keys]
    vs = [k[1] for k in keys]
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
    s = (t - ts[i]) / h
    h00, h10 = 2 * s ** 3 - 3 * s ** 2 + 1, s ** 3 - 2 * s ** 2 + s
    h01, h11 = -2 * s ** 3 + 3 * s ** 2, s ** 3 - s ** 2
    return h00 * vs[i] + h10 * h * m[i] + h01 * vs[i + 1] + h11 * h * m[i + 1]


def tracks(poses):
    """[(u, {kanal: deger})] -> {kanal: [(u, deger)]}; eksik kanal o anahtarda serbest akar."""
    out = {}
    for u, d in poses:
        for k, v in d.items():
            out.setdefault(k, []).append((u, v))
    return out


def ss(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def dirv(deg):
    r = math.radians(deg)
    return math.cos(r), math.sin(r)


def cam(cx, cy, rot, zoom):
    """Dunya noktasi (cx, cy) ekran ortasina; zoom < 1 yaklasir."""
    return struct.pack("<ffdf", cx - 200.0, cy - 150.0, math.radians(rot), zoom)


def view_rect(cx, cy, zoom):
    return cx - 200 * zoom, cy - 150 * zoom, cx + 200 * zoom, cy + 150 * zoom


def shake_rot(u, events):
    """Kullanicinin sarsintisi: donme, her karede isaret degisir ve ~0.6 ile soner."""
    r = 0.0
    for (us, deg, n) in events:
        if us <= u < us + n:
            k = u - us
            r += deg * (0.6 ** k) * (1 if k % 2 == 0 else -1)
    return r


def ik(root, tip, L1, L2, pick):
    """2 kemikli IK. pick(m1, m2) iki dirsek cozumunden birini secer. Uc ulasilamazsa kola cekilir."""
    dx, dy = tip[0] - root[0], tip[1] - root[1]
    d0 = max(math.hypot(dx, dy), 1e-3)
    d = min(d0, L1 + L2 - 1e-3)
    tip = (root[0] + dx * d / d0, root[1] + dy * d / d0)
    a = math.atan2(dy, dx)
    b = math.acos(max(-1.0, min(1.0, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))))
    m1 = (root[0] + L1 * math.cos(a + b), root[1] + L1 * math.sin(a + b))
    m2 = (root[0] + L1 * math.cos(a - b), root[1] + L1 * math.sin(a - b))
    return pick(m1, m2), tip


class FrontFig:
    """Onden gorunen yerlesik cop adam. Eklemleri kendimiz hesaplayip aci+uzunluga ceviririz."""
    SC = 1.01

    def __init__(self, poses):
        self.tr = tracks(poses)

    def ch(self, name, u, default=0.0):
        k = self.tr.get(name)
        return mono(k, u) if k else default

    def joints(self, u):
        c = lambda n, d=0.0: self.ch(n, u, d)
        s = self.SC
        x, h = c("x", FX), c("h", 96)
        lean, chest, neck = c("lean"), c("chest"), c("neck")
        J = {0: (x, G - h)}
        a0, a1, a2 = -90 + lean, -90 + lean + chest, -90 + lean + chest + neck
        for j, (p, L, a) in enumerate(((0, 32, a0), (1, 32, a1), (2, 33, a2)), start=1):
            dx, dy = dirv(a)
            J[j] = (J[p][0] + L * s * dx, J[p][1] + L * s * dy)
        dx, dy = dirv(a2 + 180)
        J[4] = (J[3][0] + 20 * s * dx, J[3][1] + 20 * s * dy)
        head = ((J[3][0] + J[4][0]) / 2, (J[3][1] + J[4][1]) / 2)
        # kollar: yumruk = serbest kol ucu ile kafa tutusu arasinda (grip) karisim
        grip = c("grip")
        for side, (e, f) in ((-1, (5, 7)), (1, (6, 8))):
            ua = c("ua_l" if side < 0 else "ua_r", 100 if side < 0 else 80)
            la = c("la_l" if side < 0 else "la_r", 0)
            ex, ey = dirv(ua)
            el = (J[2][0] + 38 * s * ex, J[2][1] + 38 * s * ey)
            fx2, fy2 = dirv(ua + la)
            free = (el[0] + 40 * s * fx2, el[1] + 40 * s * fy2)
            hdx, hdy = c("hdx", 23), c("hdy", 4)
            px, py = dirv((a2 + a1) / 2 + 90)            # basa dik (yarisi kadar): kafayla birlikte doner
            hold = (head[0] + side * hdx * px, head[1] + hdy + side * hdx * py)
            # el yolu disaridan yay cizer (omzun dibinden gecmez; dirsek takla atmaz)
            bul = math.sin(math.pi * grip)
            tip = (free[0] + (hold[0] - free[0]) * grip + side * 30 * bul,
                   free[1] + (hold[1] - free[1]) * grip + 6 * bul)
            # dirsek asagi ve disari (eller bastayken kafanin ustunde yumak olmaz); el yolu yay
            # cizdigi icin iki cozum hic yer degistirmez (takla yok)
            sh = J[2]
            score = (lambda m, sd=side, sh=sh: (m[1] - sh[1]) + 0.5 * sd * (m[0] - sh[0]))
            pick = (lambda m1, m2: m1 if score(m1) >= score(m2) else m2)
            J[e], J[f] = ik(J[2], tip, 38 * s, 40 * s, pick)
        # bacaklar: ayaklar yerde; uyluk kameraya dogru kisalir, dizler hafif iceri
        for side, (kn, ft) in ((-1, (9, 11)), (1, (10, 12))):
            fxp = c("fl_x" if side < 0 else "fr_x", x + side * 20)
            lift = c("fl_lift" if side < 0 else "fr_lift", 0.0)
            foot = (fxp, G - lift)
            d = math.dist(J[0], foot)
            k = min(1.0, d / (100 * s * 0.985))
            L = 50 * s * k
            knee_in = c("knee_in", 1.0)          # +1 dizler hafif iceri, -1 disari
            pick = (lambda m1, m2, sd=side, ki=knee_in: m1 if (m1[0] - m2[0]) * sd * -ki > 0 else m2)
            mid, foot = ik(J[0], foot, L, L, pick)
            J[kn], J[ft] = mid, foot
        return J, head, a2

    def inst(self, u, iid, color=None, tr=0):
        J, _, _ = self.joints(u)
        segs = BUILTIN.segments
        ang, lens = [], []
        for j, sg in enumerate(segs):
            p, e = J[sg.parent], J[BUILTIN.end_joint(j)]
            ang.append(math.atan2(e[1] - p[1], e[0] - p[0]))
            lens.append(math.dist(p, e) / self.SC)
        col = M.colb(color) if color is not None else rig.NOCOL
        return Instance(iid, 1, ang, J[0][0], J[0][1], self.SC, col, tr, lengths=lens)


# ------------------------------------------------------------------ simsek
class Bolt:
    """Kalin, dallanan simsek. Kok kalin, uca dogru incelir; agir cekimde buyur.
    Her parca 3 kat cizilir: koyu dis (murekkep), kirmizi govde, pembe cekirdek."""

    def __init__(self, seed, origin, theta, length, width, t0, speed=7.0, hold=14, fade=8, depth=0,
                 s0=0.0, wiggle=30.0):
        rnd = random.Random(seed)
        self.t0, self.speed, self.hold, self.fade, self.s0 = t0, speed, hold, fade, s0
        self.segs, self.kids = [], []
        p, ang, s = origin, theta, 0.0
        while s < length:
            L = min(rnd.uniform(14, 24), length - s)
            if L < 3:
                break
            ang = theta + max(-42.0, min(42.0, (ang - theta) * 0.3 + rnd.uniform(-wiggle, wiggle)))
            dx, dy = dirv(ang)
            q = (p[0] + L * dx, p[1] + L * dy)
            w0 = width * (1 - 0.82 * s / length)
            w1 = width * (1 - 0.82 * (s + L) / length)
            self.segs.append((p, q, s, s + L, w0, w1, ang))
            if depth < 2 and s > 20 and rnd.random() < (0.3 if depth == 0 else 0.14):
                sign = rnd.choice((-1, 1))
                self.kids.append(Bolt(seed * 31 + len(self.segs), q, ang + sign * rnd.uniform(24, 50),
                                      (length - s) * rnd.uniform(0.3, 0.55), w1 * 0.6, t0, speed,
                                      hold, fade, depth + 1, s0 + s + L, wiggle))
            p, s = q, s + L
        self.length = s

    def total_end(self):
        return max([self.s0 + self.length] + [k.total_end() for k in self.kids])

    def pieces(self, t):
        """(p, q, genislik, saydamlik) listesi."""
        reveal = (t - self.t0) * self.speed - self.s0
        if reveal <= 0:
            return []
        full_t = self.t0 + self.total_end() / self.speed
        tr = 0
        if t > full_t + self.hold:
            tr = int(255 * min(1.0, (t - full_t - self.hold) / self.fade))
            if tr >= 250:
                return []
        out = []
        for (p, q, s0, s1, w0, w1, ang) in self.segs:
            if s0 >= reveal:
                break
            if s1 > reveal:
                k = (reveal - s0) / (s1 - s0)
                q = (p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k)
            # buyuyen uc sivri: on cephe incelir (kut "sosis" ucu olmaz)
            sm = (s0 + min(s1, reveal)) / 2
            taper = max(0.22, min(1.0, (reveal - sm) / 34.0))
            out.append((p, q, max(1.2, (w0 + w1) / 2 * taper), tr))
        for kid in self.kids:
            out += kid.pieces(t)
        return out


def line(iid, p, q, width, color, tr):
    """cubuk (48 px, 6 kalinlik) ile p->q kalin cizgi."""
    L = math.dist(p, q)
    k = max(width / 6.0, 0.05)
    return Instance(iid, CUBUK, [math.atan2(q[1] - p[1], q[0] - p[0])], p[0], p[1], k, M.colb(color), tr,
                    lengths=[max(L, 0.5) / k])


def bolt_insts(nid, key, bolts, t, layers=((DARK, 4.0, 30), (RED, 0.0, 0), ((0xff, 0x70, 0x70), -0.3, 0)),
               shift=None):
    out = []
    pcs = []
    for j, b in enumerate(bolts):
        dx, dy = shift[j] if shift else (0.0, 0.0)
        pcs += [((p[0] + dx, p[1] + dy), (q[0] + dx, q[1] + dy), w, tr) for (p, q, w, tr) in b.pieces(t)]
    for li, (col, extra, tr0) in enumerate(layers):
        for j, (p, q, w, tr) in enumerate(pcs):
            ww = w + extra if extra >= 0 else w * -extra
            if extra < 0 and w < 5:
                continue
            out.append(line(nid((key, li, j)), p, q, ww, col, max(tr, tr0)))
    return out


# ------------------------------------------------------------------ zamanlama
A0, A1 = 1, 72
B0, B1 = 73, 82
C0, C1 = 83, 126
T0, T1 = 107, 126           # aura yumruga akar (C'nin ikinci yarisi)
F0, F1 = 127, 148           # yumruk yakin plani
D0, D1 = 149, 230
SURGES = [6, 24, 42, 60]    # her saniye bir dalga
CUBUK = 0


def crash(anim, cast, ground, next_id, n1):
    """Parca 2 karelerini dondurur. n1: parca 1'in son yerel karesi (cast anahtarlari ona kadar)."""
    global CUBUK
    CUBUK, _ = M.find_fig(anim, "çıbuk")
    fig = lambda name: M.find_fig(anim, name)
    mkr, ig = cast["MKR"], cast["IG"]
    t_of = lambda u: n1 + u
    rnd = random.Random(7)

    # ---------------- A/B: onden MKR
    front = FrontFig([
        (1, dict(x=FX, h=97, lean=0, chest=0, neck=0, grip=0, ua_l=104, la_l=-6, ua_r=76, la_r=6,
                 fl_x=FX - 19, fr_x=FX + 19, hdx=23, hdy=4, knee_in=0.4)),
        (4, dict(h=96, neck=3)),
        (12, dict(grip=1, h=92, lean=-2, neck=6, hdx=22, hdy=6)),                 # eller basa
        (18, dict(x=FX + 5, h=89, lean=-10, chest=-5, neck=-9, knee_in=1.0)),    # sola bukulur
        (30, dict(x=FX - 6, h=87, lean=11, chest=5, neck=10, fr_x=FX + 27)),      # saga, ayak acilir
        (34, dict(fr_lift=0)),
        (40, dict(x=FX - 1, h=82, lean=-4, chest=-4, neck=-9, hdx=20, hdy=9)),    # coker, basini sikar
        (50, dict(x=FX + 7, h=84, lean=-13, chest=-6, neck=-12, fl_x=FX - 27)),   # en buyuk kivranma
        (58, dict(x=FX + 2, h=90, lean=-5, chest=-2, neck=-6)),
        (62, dict(grip=1, hdx=22, hdy=5)),
        (68, dict(grip=0, x=FX, h=95, lean=0, chest=0, neck=0, ua_l=136, la_l=-26, ua_r=44, la_r=26,
                  fl_x=FX - 31, fr_x=FX + 31, knee_in=0.2)),                      # patlar: kollar acilir
        (82, dict(ua_l=142, la_l=-30, ua_r=38, la_r=30)),
    ])
    # adimlar: ayak kalkip yer degistirir (kayma yok)
    front.tr["fr_lift"] = [(24, 0), (27, 7), (30, 0)]
    front.tr["fr_x"] = [(1, FX + 19), (24, FX + 19), (30, FX + 27), (62, FX + 27), (68, FX + 31)]
    front.tr["fl_lift"] = [(44, 0), (47, 6), (50, 0)]
    front.tr["fl_x"] = [(1, FX - 19), (44, FX - 19), (50, FX - 27), (62, FX - 27), (68, FX - 31)]

    def level(u):
        """Aura kademesi: 0.25'ten basar, her dalgada 4 karede bir basamak cikar."""
        v = 0.25
        for us, inc in zip(SURGES, (0.2, 0.2, 0.17, 0.18)):
            v += inc * ss((u - us) / 4)
        return v

    shakesA = [(us, 1.4 + 0.5 * i, 5) for i, us in enumerate(SURGES)]
    rocks = []
    rr = random.Random(11)
    rock_names = ["rock 3 fill", "rock 5 fill", "rock 6 fill", "rock1 fill", "rock 2 fill"]
    for i in range(14):
        rocks.append(dict(name=rr.choice(rock_names), x=FX + rr.uniform(-150, 150), u0=SURGES[2] + rr.uniform(-4, 30),
                          sc=rr.uniform(0.12, 0.3), vy=rr.uniform(0.5, 1.3), rot=rr.uniform(0, 6.28),
                          vr=rr.uniform(-0.03, 0.03), z=rr.random() < 0.5))

    def eyes(head, a2, sep=6.5):
        nx, ny = dirv(a2 + 90)
        ux, uy = dirv(a2)
        return [(head[0] + s * sep * nx + 2 * ux, head[1] + s * sep * ny + 2 * uy) for s in (-1, 1)]

    def glow_eye(p, k, lv, key, big=1.0):
        ti, f = fig("BTS head glow")
        out = []
        for j, (sc, trmax, col) in enumerate(((0.12, 200, (0xfc, 0, 0)), (0.065, 120, (0xfc, 0, 0)),
                                              (0.03, 0, (0xff, 0x40, 0x40)))):
            out.append(Instance(next_id((key, k, j)), ti, [s.angle for s in f.segments], p[0], p[1], sc * big,
                                M.colb(col), int(round(255 - (255 - trmax) * lv))))
        return out

    def aura(cx, base_y, lv, key, scale=1.0, col=(0xa0, 0, 0), outer=True, trs=(188, 188, 211)):
        out = []
        ti, f = fig("AR 2-2")
        ang = [s.angle for s in f.segments]
        if outer and lv > 0.6:
            ti2, f2 = fig("AR 1-1")
            sc = 0.5 * scale * (0.7 + 0.5 * lv)
            out.append(Instance(next_id((key, "o")), ti2, [s.angle for s in f2.segments], cx, base_y - 316 * sc, sc,
                                M.colb(col), int(255 - (255 - 222) * ss((lv - 0.6) / 0.3))))
        for k, (b, trm) in enumerate(zip((0.26, 0.33, 0.40), trs)):
            sc = b * scale * (0.4 + 0.8 * lv)
            out.append(Instance(next_id((key, k)), ti, ang, cx, base_y - 308 * sc, sc, M.colb(col),
                                int(round(255 - (255 - trm) * min(1.0, lv / 0.4)))))
        return out

    def wash(rect, col, tr, key):
        x0, y0, x1, y1 = rect
        w = (y1 - y0) + 40
        return line(next_id((key,)), (x0 - 30, (y0 + y1) / 2), (x1 + 30, (y0 + y1) / 2), w, col, tr)

    def sparks(pts_pairs, n, u, key, sc=(0.10, 0.13)):
        ti, f = fig("electricidad")
        out = []
        for slot in range(n):
            r = random.Random(1000 * (u // 2) + 17 * slot + 3)
            a, b = r.choice(pts_pairs)
            k = r.uniform(0.2, 1.0)
            px, py = a[0] + (b[0] - a[0]) * k + r.uniform(-5, 5), a[1] + (b[1] - a[1]) * k + r.uniform(-6, 3)
            rot = r.uniform(-math.pi, math.pi)
            mir = r.random() < 0.5
            ang = [((math.pi - s.angle) if mir else s.angle) + rot for s in f.segments]
            out.append(Instance(next_id((key, slot)), ti, ang, px, py, r.uniform(*sc), M.colb((0xc7, 0, 0)), 0))
        return out

    def blobs(centers, u, us, key):
        """Kullanicinin kirmizi kureleri (yubarlak, cf0000, tr 154) dalga aninda yumruklarda."""
        ti, f = fig("yubarlak")
        out = []
        k = u - us
        if not 0 <= k < 4:
            return out
        r = random.Random(us * 13)
        for j, c in enumerate(centers):
            for m in range(2):
                ox, oy = r.uniform(-9, 9), r.uniform(-9, 9)
                out.append(Instance(next_id((key, j, m)), ti, [s.angle for s in f.segments], c[0] + 12 + ox,
                                    c[1] + 26 + oy, 0.3 + 0.06 * k, M.colb((0xcf, 0, 0)), 154 + 30 * k))
        return out

    def rock_insts(u, rect_ground, key, xshift=0.0, behind=None):
        out = []
        for j, r in enumerate(rocks):
            if u < r["u0"] or (behind is not None and r["z"] != behind):
                continue
            ti, f = fig(r["name"])
            k = u - r["u0"]
            y = G + 4 - r["vy"] * k - 0.012 * k * k
            if y < rect_ground[1] - 40:
                continue
            ang = [s.angle + r["rot"] + r["vr"] * k for s in f.segments]
            out.append(Instance(next_id((key, j)), ti, ang, r["x"] + xshift, y, r["sc"], M.colb((0x80, 0x80, 0x80)),
                                int(255 * ss((k - 60) / 20))))
        return out

    frames = []

    # ================= A: onden yakin plan, kivranma
    for u in range(A0, A1 + 1):
        J, head, a2 = front.joints(u)
        lv = level(u)
        zoom = 0.8 - 0.13 * ss((u - 1) / 71)
        cx, cy = (J[0][0] * 0.5 + FX * 0.5), 160 - 22 * ss((u - 1) / 71)
        rot = shake_rot(u, shakesA)
        rect = view_rect(cx, cy, zoom)
        bg = 0 if u < SURGES[3] else 19
        tint = min(1.0, 0.35 + 0.65 * max([0.0] + [math.exp(-max(0, u - us) / 7.0) * (u >= us) for us in SURGES])
                   + 0.2 * (lv - 0.25))
        if u < SURGES[0]:
            tint = 0.35 * ss((u - 1) / 5)
        col = M.mix(M.BLACK, M.RAGE_COL, tint)
        insts = [ground]
        insts += rock_insts(u, rect, "rockA", behind=True)
        insts += aura(J[0][0], G + 6, lv, "auraA")
        insts.append(front.inst(u, M.MKR_ID, color=col))
        insts += rock_insts(u, rect, "rockA2", behind=False)
        for i, e in enumerate(eyes(head, a2)):
            insts += glow_eye(e, i, 1.0, "eyeA")
        n = min(4, sum(1 for us in SURGES if u >= us))
        if n:
            insts += sparks([(J[5], J[7]), (J[6], J[8]), (J[2], J[5]), (J[2], J[6])], n, u, "sparkA")
        for us in SURGES:
            insts += blobs([J[7], J[8]], u, us, ("blobA", us))
            k = u - us
            if 0 <= k < 4:
                strength = SURGES.index(us)
                insts.append(wash(rect, (0xff, 0, 0), min(254, 196 - 12 * strength + 20 * k), ("washA", us)))
        frames.append(Frame(insts, tween=1, background=bg, camera=cam(cx, cy, rot, zoom)))

    # ================= B: impact dizisi (her kare farkli grafik)
    def user_insts(src_frame, names, dx=0.0, dy=0.0, color=None, tr=None, scale_k=1.0, about=None):
        out = []
        for i in anim.frames[src_frame].instances:
            if i.type_index >= 2 and anim.figures[i.type_index - 2].name in names:
                x, y = i.x + dx, i.y + dy
                if about:
                    x, y = about[0] + (x - about[0]) * scale_k, about[1] + (y - about[1]) * scale_k
                out.append(Instance(next_id(("ub", src_frame, i.inst_id)), i.type_index, list(i.angles), x, y,
                                    i.scale * scale_k, M.colb(color) if color else i.x24,
                                    i.transparency if tr is None else tr, lengths=i.lengths, values2=i.values2))
        return out

    W, K = M.WHITE, M.BLACK
    uB = 72
    JB, headB, a2B = front.joints(uB)
    # kullanicinin MKR'si (203,197) civarinda; bizimki kalcasi (FX, G-95)
    odx, ody = FX - 203, (G - 95) - 197 + 20
    comps = []
    for j in range(B1 - B0 + 1):
        u = B0 + j
        insts, bg = [], 0
        zoom, rot, cxy = 0.66, 0.0, (FX, 150)
        if j == 0:      # siyah, beyaz siluet, yerden beyaz dikenler (kullanicinin 890'i)
            bg = 7
            insts = [front.inst(u, M.MKR_ID, color=W)]
            insts += user_insts(890, {"smear 2"}, odx + 8, ody + 30, W)
            zoom = 0.7
        elif j == 1:    # beyaz, siyah siluet, capraz igne cizgileri (892)
            insts = [front.inst(u, M.MKR_ID, color=K)] + user_insts(892, {"BTS head glow"}, odx, ody - 20, K)
            rot, zoom = -6, 0.62
        elif j == 2:    # kirmizi gradyan, siyah siluet ve dev siyah aura
            bg = 2
            insts = aura(JB[0][0], G + 6, 1.0, "auraB", scale=1.3, col=K, outer=True, trs=(150, 150, 170))
            insts.append(front.inst(u, M.MKR_ID, color=W))
            zoom = 0.9
        elif j == 3:    # siyah, beyaz siluet, KJ light yildizlari + DUZT4 izi (893)
            bg = 7
            insts = [front.inst(u, M.MKR_ID, color=W)] + user_insts(893, {"KJ light", "DUZT4"}, odx, ody - 10)
            for i in insts[1:]:
                if i.type_index == fig("KJ light")[0]:
                    i.x24 = M.colb(W)
            rot, zoom = 5, 0.58
        elif j == 4:    # anime impact resmi tum ekran, siyah siluet
            ti, f = fig("impact1")
            x0, y0, x1, y1 = view_rect(FX, 150, 0.66)
            sc = (y1 - y0) / 168 * 1.08              # beyaz patlama MKR'nin arkasinda
            insts = [Instance(next_id(("img",)), ti, [0.0], FX - 0.8 * 300 * sc, (y0 + y1) / 2, sc, M.colb(W), 0,
                              obj_byte=0)]
            insts.append(front.inst(u, M.MKR_ID, color=K))
        elif j == 5:    # beyaz, gri isinsal Destello 04 (895)
            insts = user_insts(895, {"Destello 04"}, FX - 196, (headB[1] + JB[0][1]) / 2 - 145)
            insts += [front.inst(u, M.MKR_ID, color=K)] + user_insts(895, {"smear 2"}, odx, ody, K)
            zoom = 0.75
        elif j == 6:    # siyah, beyaz siluet, catlak + halka
            bg = 7
            tc, fc = fig("Crack.f986f934fc718194e055")
            ti, fi = fig("impact frame circle_v2.e4325f74")
            insts = [Instance(next_id(("ring",)), ti, [s.angle for s in fi.segments], JB[2][0] + 6, JB[2][1] - 120,
                              0.75, M.colb(W), 0)]
            insts.append(front.inst(u, M.MKR_ID, color=W))
            for m, (px, py, a, sc) in enumerate(((FX - 150, 120, -0.25, 1.0), (FX + 10, 215, 0.35, 0.9))):
                insts.append(Instance(next_id(("crack", m)), tc, [s.angle + a for s in fc.segments], px, py, sc,
                                      M.colb(W), 0))
            rot, zoom = -4, 0.7
        elif j == 7:    # siyah, kirmizi siluet, kalin simsekler (sonrasinin habercisi)
            bg = 7
            bolts = [Bolt(900 + m, JB[2], -90 + d, 170, 9, u - 30, speed=12) for m, d in
                     enumerate((-70, -35, 0, 35, 70, 115, -115))]
            insts = bolt_insts(next_id, "boltB", bolts, u, layers=((RED, 0.0, 0), (W, -0.4, 0)))
            insts.append(front.inst(u, M.MKR_ID, color=(0xff, 0, 0)))
            zoom = 0.8
        elif j == 8:    # tam beyaz flas, cok saydam silüet
            insts = [front.inst(u, M.MKR_ID, color=(0xff, 0xd0, 0xd0), tr=120)]
        elif j == 9:    # karanlikta yalnizca iki kirmizi goz
            bg = 7
            for i, e in enumerate(eyes(headB, a2B, 7.0)):
                insts += glow_eye(e, i, 1.0, "eyeB", big=2.2)
            zoom = 0.4
            cxy = (headB[0], headB[1] + 10)
        frames.append(Frame(insts, tween=1, background=bg, camera=cam(cxy[0], cxy[1], rot, zoom)))

    # ================= C, C2, D: yan plan (parca 1'in aktorleri devam eder)
    st_end = mkr.state(n1, cast)
    xm = st_end["x"]
    stI = ig.state(n1, cast)
    lim = st_end["limbs"]
    # C: dikilir, gucu genis planda; sonra sag yumrugu (arka kol) gogsunun onune kaldirir
    mkr.k(t_of(C0), x=xm, h=91, lean=7, chest=4, neck=-2, ba=(104, -26), fa=(76, -24), ease="step")
    mkr.k(t_of(C0 + 10), lean=8, chest=4, neck=8, ease="io")
    mkr.k(t_of(C0 + 22), lean=11, chest=3, neck=20, ba=(98, -30), fa=(80, -20), ease="io")
    mkr.k(t_of(T0 + 8), lean=9, chest=4, neck=26, ba=(52, -72), fa=(86, -18), ease="io")    # yumruk gogus onunde
    mkr.k(t_of(T1), lean=8, chest=4, neck=28, ba=(50, -76), ease="io")
    # D: yumrugu geriye ve yukari kaldirir (agir), on kol I.G'ye uzanir, govde geriye yay gibi gerilir
    mkr.k(t_of(D0), lean=8, chest=4, neck=28, ba=(50, -76), fa=(86, -18), h=91, ease="step")
    mkr.k(t_of(D0 + 10), x=xm + 3, h=88, lean=2, chest=0, neck=20, ba=(-40, -100), fa=(70, -10), ease="io")
    mkr.k(t_of(D0 + 24), x=xm + 6, h=86, lean=-6, chest=-7, neck=26, ba=(-128, -62), fa=(58, -4),
          fl=rig.Foot(xm + 40), lift=8, ease="io")              # arkadaki ayak geri basar (ondeki yerinde)
    mkr.k(t_of(D0 + 40), lean=-8, chest=-8, neck=27, ba=(-140, -58), ease="io")
    mkr.k(t_of(D1), lean=-9, chest=-9, neck=28, ba=(-146, -56), ease="io")
    ig.k(t_of(D1), ease="io")

    def side_cast(t):
        J, st = mkr.joints_at(t, cast)
        return J, st

    # yan planda yerden kalkan taslar
    rocksC = []
    rr = random.Random(5)
    for i in range(18):
        rocksC.append(dict(name=rr.choice(rock_names), x=xm + rr.uniform(-170, 170), u0=C0 + rr.uniform(-6, 30),
                           sc=rr.uniform(0.1, 0.26), vy=rr.uniform(0.45, 1.1), rot=rr.uniform(0, 6.28),
                           vr=rr.uniform(-0.025, 0.025), z=rr.random() < 0.5))

    def rocks_side(u, key, behind, u_end=None):
        out = []
        for j, r in enumerate(rocksC):
            if u < r["u0"] or r["z"] != behind:
                continue
            ti, f = fig(r["name"])
            k = u - r["u0"]
            y = G + 4 - r["vy"] * k
            ang = [s.angle + r["rot"] + r["vr"] * k for s in f.segments]
            out.append(Instance(next_id((key, j)), ti, ang, r["x"], y, r["sc"], M.colb((0x80, 0x80, 0x80)),
                                int(255 * ss((y - 0) / -40))))
        return out

    # C2: yumrugun yakin plani (referans: pembe-kirmizi parlayan yumruk, etrafinda siyah alev)
    def glowing_fist(fist, elbow, k, key, flame=1.0):
        out = []
        ti, f = fig("AR 2-2")
        for m, (sc, trm) in enumerate(((0.075, 110), (0.06, 50), (0.045, 10))):
            s2 = sc * flame * (1 + 0.3 * ss(k))
            out.append(Instance(next_id((key, "fl", m)), ti, [s.angle for s in f.segments], fist[0],
                                fist[1] + 14 - 308 * s2, s2, M.colb(K), trm))
        tg, fg = fig("charge stage 12")
        out.append(Instance(next_id((key, "halo")), tg, [s.angle for s in fg.segments], fist[0], fist[1],
                            1.1 * flame, M.colb((0xff, 0x10, 0x30)), 200))
        return out

    def drawn_fist(fist, elbow, key, size=1.0):
        """Kullanicinin cizili yumrugu (KJ punch2), on kol yonunde: koyu kontur, pembe, acik pembe."""
        ti, f = fig("KJ punch2")
        phi = math.atan2(fist[1] - elbow[1], fist[0] - elbow[0])
        d = phi - math.atan2(-126, 114)
        out = []
        for m, (sc, col) in enumerate(((0.112, (0x20, 0x00, 0x06)), (0.097, (0xff, 0x4a, 0x7a)),
                                       (0.07, (0xff, 0xa0, 0xc0)), (0.04, (0xff, 0xe6, 0xee)))):
            sc *= size
            c = (fist[0] + 6 * size * math.cos(phi), fist[1] + 6 * size * math.sin(phi))
            o = (c[0] - 170 * sc * math.cos(phi), c[1] - 170 * sc * math.sin(phi))
            out.append(Instance(next_id((key, "fist", m)), ti, [s.angle + d for s in f.segments], o[0], o[1], sc,
                                M.colb(col), 0))
        return out

    def fist_core(fist, elbow, key, size=1.0):
        out = [line(next_id((key, "vein")), elbow, fist, 5 * size, (0xff, 0x20, 0x30), 90)]
        if size >= 0.9:
            return out + drawn_fist(fist, elbow, key, size=min(size, 1.0))
        tg, fg = fig("charge stage 12")
        for m, (sc, col, trm) in enumerate(((0.36, (0xff, 0x5a, 0x8a), 0), (0.24, (0xff, 0xa8, 0xc8), 0),
                                           (0.1, (0xff, 0xf0, 0xf4), 20))):
            out.append(Instance(next_id((key, "core", m)), tg, [s.angle for s in fg.segments], fist[0], fist[1],
                                sc * size, M.colb(col), trm))
        return out


    def eye_side(st):
        head = body_points(st["x"], st["h"], st["face"], st["lean"], st["chest"], st["neck"])["head"]
        tilt = st["lean"] + st["chest"] + st["neck"]
        fx_, fy_ = rig.fwd(st["face"], tilt)
        ux, uy = rig.fwd(st["face"], tilt - 90)
        return head[0] + 14 * fx_ + 3 * ux, head[1] + 14 * fy_ + 3 * uy

    # C: genis plan, dev aura; T: aura daralip yumruga akar
    for u in range(C0, C1 + 1):
        t = t_of(u)
        J, st = side_cast(t)
        fist, elbow = J[7], J[5]
        tr_k = ss((u - T0) / (T1 - T0)) if u >= T0 else 0.0          # aktarim ilerlemesi
        grow = ss((u - C0) / 20)
        cxm = J[0][0]
        zoom = 1.22 - 0.12 * ss((u - C0) / (C1 - C0))
        ccx = (cxm + stI["x"]) / 2 + 20
        ccy = 160
        rect = view_rect(ccx, ccy, zoom)
        insts = [ground, wash(rect, (0x60, 0, 0), 222, "washC")]
        insts += rocks_side(u, "rockC", True)
        # aura (kullanicinin 899-946'si gibi dev); aktarimda kuculup yumruga dogru kayar ve koyulasir
        acx = cxm + (fist[0] - cxm) * tr_k
        aby = (G + 6) + (fist[1] + 30 - (G + 6)) * tr_k
        scale = (1.25 + 0.15 * grow) * (1 - 0.9 * tr_k)
        insts += aura(acx, aby, 1.0, "auraC", scale=scale, trs=(188 - 50 * tr_k, 188 - 50 * tr_k, 211 - 50 * tr_k))
        insts.append(ig.inst(t, cast, color=M.IG_COL))
        insts.append(mkr.inst(t, cast, color=M.mix(M.BLACK, M.RAGE_COL, 1.0 - 0.5 * tr_k)))
        insts += rocks_side(u, "rockC2", False)
        if u >= T0:
            # yerden ve govdeden yumruga akan ince simsekler (3 tane, kisa omurlu)
            bolts = []
            for m in range(3):
                r = random.Random(u // 3 * 7 + m)
                src = (cxm + r.choice((-1, 1)) * r.uniform(50, 140), G - r.uniform(0, 30))
                ang = math.degrees(math.atan2(fist[1] - src[1], fist[0] - src[0]))
                bolts.append(Bolt(5000 + u // 3 * 11 + m, src, ang, math.dist(src, fist), 3.0,
                                  t_of(u // 3 * 3) - 1, speed=60, hold=1, fade=2, wiggle=20))
            insts += bolt_insts(next_id, "flow", bolts, t, layers=((DARK, 2.5, 60), (RED, 0.0, 0)))
            insts += glowing_fist(fist, elbow, tr_k, "fC", flame=tr_k)
            insts += fist_core(fist, elbow, "fC", size=0.4 + 0.6 * tr_k)
        insts += glow_eye(eye_side(st), 0, 1.0, "eyeC", big=1.3)
        insts += sparks([(J[5], J[7]), (J[6], J[8])], 2 if u < T0 else 3, u, "sparkC")
        frames.append(Frame(insts, tween=1, background=19, camera=cam(ccx, ccy, 0, zoom)))

    for u in range(F0, F1 + 1):
        t = t_of(T1)                           # poz sabit (yumruk gogus onunde)
        J, st = side_cast(t)
        fist, elbow = J[7], J[5]
        k = (u - F0) / (F1 - F0)
        zoom = 0.2 - 0.04 * ss(k)
        phi = math.atan2(fist[1] - elbow[1], fist[0] - elbow[0])
        ccx, ccy = fist[0] + 12 * math.cos(phi), fist[1] + 12 * math.sin(phi) + 4
        insts = glowing_fist(fist, elbow, k, "fF", flame=1.0)
        insts.append(mkr.inst(t, cast, color=(0x24, 0x00, 0x08)))
        insts += fist_core(fist, elbow, "fF")
        insts += sparks([(elbow, fist)], 2, u, "sparkF", sc=(0.03, 0.045))
        frames.append(Frame(insts, tween=1, background=13, camera=cam(ccx, ccy, 0, zoom)))


    # D: yumrugu kaldirir; simsekler her yere dallanir (agir cekim), yerden de yukselir
    tD = t_of(D0)
    r = random.Random(42)
    specs = []
    for m in range(10):                       # yumruktan: kaldirma bitince (D0+22) baslar, ~6 karede bir
        ts = tD + 22 + m * 6 + r.uniform(0, 2)
        th = -90 + ((m * 71) % 200 - 100) + r.uniform(-12, 12)     # cogu yukari ve yanlara
        specs.append(("fist", ts, th, r.uniform(140, 210), r.uniform(7.5, 10), 7000 + m))
    for m in range(8):                        # yerden: kalin sutunlar gibi gokyuzune, ~7 karede bir
        ts = tD + 28 + m * 7 + r.uniform(0, 3)
        gx = xm + (1 if m % 2 else -1) * r.uniform(70, 230)
        specs.append(("ground", ts, -90 + r.uniform(-12, 12), r.uniform(210, 290), r.uniform(8, 11), 8000 + m, gx))
    built = {}

    def get_bolt(spec, origin):
        key = spec[5]
        if key not in built:
            if spec[0] == "fist":
                _, ts, th, L, w, sd = spec
                built[key] = (Bolt(sd, origin, th, L, w, ts, speed=6.5, hold=16, fade=10), origin)
            else:
                _, ts, th, L, w, sd, gx = spec
                built[key] = (Bolt(sd, (gx, G - 4), th, L, w, ts, speed=8.0, hold=16, fade=10, wiggle=24), None)
        return built[key]

    for u in range(D0, D1 + 1):
        t = t_of(u)
        J, st = side_cast(t)
        fist, elbow = J[7], J[5]
        k = ss((u - D0 - 20) / 60)
        zoom = 1.0 + 0.22 * k
        ccx = J[0][0] + 8 + 20 * k
        ccy = 158
        rect = view_rect(ccx, ccy, zoom)
        insts = [ground, wash(rect, (0x50, 0, 0), 212, "washD")]
        gb = [get_bolt(sp, None)[0] for sp in specs if sp[0] == "ground" and t >= sp[1]]
        insts += bolt_insts(next_id, "boltG", gb, t)                      # yerden: arkada
        insts += rocks_side(u + 40, "rockD", True)
        insts.append(ig.inst(t, cast, color=M.IG_COL))
        insts += glowing_fist(fist, elbow, 1.0, "fD", flame=1.6 + 0.6 * k)
        insts.append(mkr.inst(t, cast, color=M.RAGE_COL))
        insts += fist_core(fist, elbow, "fD", size=1.2)
        insts += rocks_side(u + 40, "rockD2", False)
        fb, sh = [], []
        for sp in specs:
            if sp[0] == "fist" and t >= sp[1]:
                b, o = get_bolt(sp, fist)
                fb.append(b)
                sh.append((fist[0] - o[0], fist[1] - o[1]))                # yumrukla birlikte gider
        insts += bolt_insts(next_id, "boltF", fb, t, shift=sh)
        insts += glow_eye(eye_side(st), 0, 1.0, "eyeD", big=1.3)
        insts += sparks([(J[5], J[7]), (J[6], J[8]), (J[2], J[5])], 3, u, "sparkD")
        rot = shake_rot(u, [(D0 + 22, 1.2, 5)])
        frames.append(Frame(insts, tween=1, background=0, camera=cam(ccx, ccy, rot, zoom)))
    return frames
