"""
KJ vs JK – yumruk yumruga agirlikli animasyon (12 fps, ~12 sn).

    python3 yumruk.py        -> cikti/yumruk.piv

Bolumler (kare):
  0-12    bekleses, hazirlik, dash
  13-18   ilk carpisma: temas, 2 impact karesi, hit-stop, geri sekme
  19-51   yumruk yagmuru: 12 carpisma, giderek hizlanir (4 -> 3 -> 2 karelik dongu),
          kollar sirayla, yukseklikler degisir, her 4. carpisma ters renkli impact
  52-59   birbirinden siciyorlar
  60-70   buyuk hazirlik (yavas, aura) ve dash
  71-74   asiri yakin cekim, tween ile agir cekim yaklasma (3+3+2+1 = 9 goruntu)
  75-86   impact yagmuru: her kare farkli grafik
  87-94   camgobegi catlak, kamera geri cekilir
  95-110  kilitlenme
  111-113 patlama
  114-143 sessizlik: firlatilma, kayma, sok dalgasi, toparlanma
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clash import (LIB, TYPE, W, H, RED, PURPLE, WHITE, BLACK, GREY, GROUND_Y, NOCOL,  # noqa: E402
                   Fighter, FX, pose, mix, fx, line, dot, ground, col, cam, shake_seq,
                   bg_solid, bg_linear, ease_in_out, ease_out, GUARD, BREATH, PUSH, KNOCK, SLIDE)
from pivot_format import Animation, Frame, Instance  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
rnd = random.Random(20)
CYAN = (0, 255, 255)
SPARK = (157, 157, 157)


# ------------------------------------------------------------------ vurus pozlari
def punch_front(h):
    return pose(lean=18 - h * 0.3, head=-4, ub=125, fb=-125, uf=h, ff=0, tb=134, sb=124, tf=54, sf=96)


def punch_back(h):
    return pose(lean=24 - h * 0.3, head=-6, ub=h, fb=0, uf=115, ff=-130, tb=138, sb=132, tf=50, sf=98)


def windup(arm):
    if arm == "f":
        return pose(lean=4, head=4, ub=28, fb=-95, uf=150, ff=-155, tb=122, sb=100, tf=58, sf=92)
    return pose(lean=6, head=4, ub=155, fb=-150, uf=30, ff=-100, tb=122, sb=100, tf=58, sf=92)


def recoil(arm, h):
    # yumruk sekip yuze geri gelir, govde hafif geri
    if arm == "f":
        return pose(lean=2, head=10, ub=115, fb=-125, uf=h + 40, ff=-150, tb=124, sb=102, tf=60, sf=90)
    return pose(lean=4, head=10, ub=h + 40, fb=-150, uf=105, ff=-125, tb=124, sb=102, tf=60, sf=90)


def punch(arm, h):
    return punch_front(h) if arm == "f" else punch_back(h)


# yay gerer gibi: on kol tamamen arkada, arka kol rakibe nisan alir
BIG_WINDUP = pose(lean=-16, head=14, ub=-10, fb=-15, uf=188, ff=-22, tb=134, sb=94, tf=46, sf=114)

BACKGROUNDS = [(bg_solid(BLACK), "siyah"),
               (bg_linear((70, 10, 4), (22, 0, 70)), "koyu bolunmus"),
               (bg_solid(WHITE), "beyaz"),
               (bg_linear((90, 0, 235), (225, 30, 20)), "doygun ters bolunmus"),
               (bg_linear((225, 40, 20), (90, 0, 235)), "doygun bolunmus")]
BG_NONE, BG_BLACK, BG_DARK, BG_WHITE, BG_SAT_REV, BG_SAT = 0, 1, 2, 3, 4, 5


def build():
    kj, jk = Fighter("KJ", 1, 11), Fighter("JK", -1, 12)
    N = 144
    F = [dict(back=[], chars=[], front=[], bg=BG_NONE, ground=GREY, cam=[0, 0, 0, 1.0], tw=1) for _ in range(N)]

    def put(f, layer, ins):
        if 0 <= f < N:
            F[f][layer].append(ins)

    def pair(f, p, hip_x, color=None, tr=0, dy=0.0, ids=(11, 12), p2=None):
        """KJ sol (hip_x), JK ayna (W - hip_x)."""
        q = p2 or p
        put(f, "chars", kj.inst(p, hip_x, kj.ground_y(p) + dy, color, tr, ids[0]))
        put(f, "chars", jk.inst(q, W - hip_x, jk.ground_y(q) + dy, color, tr, ids[1]))

    def contact(p, arm):
        J = kj.joints(p)
        fx_, fy_ = J[8] if arm == "f" else J[7]
        hip = W / 2 - fx_
        return hip, (W / 2, kj.ground_y(p) + fy_)

    def rays(f, C, n, lmin, lmax, wmin, wmax, palette, tr_choices=(0,), vertical=False):
        for _ in range(n):
            a = (math.radians(rnd.choice((-90, 90)) + rnd.uniform(-70, 70)) if vertical
                 else rnd.uniform(0, 2 * math.pi))
            L = rnd.uniform(lmin, lmax)
            q = (C[0] + L * math.cos(a), C[1] + L * math.sin(a))
            c = rnd.choice(palette)
            if c == "side":
                c = RED if q[0] < C[0] else PURPLE
            put(f, "front", line(C, q, rnd.uniform(wmin, wmax), c, rnd.choice(tr_choices)))

    def sparks(f, C, scale=0.35, rot=None):
        rot = rnd.uniform(-0.4, 0.4) if rot is None else rot
        for i, (k, tr) in enumerate(((1.0, 83), (1.43, 177), (1.86, 233))):     # 3 karede buyu + sol
            put(f + i, "front", fx("Fig 11", C[0], C[1] - 8, scale * k, rot, SPARK, tr))

    def sonic(f, C, rot):
        for i, (sc, tr) in enumerate(((0.22, 0), (0.29, 147), (0.36, 216))):
            put(f + i, "back", fx("Sonic boom", C[0], C[1], sc, rot, SPARK, tr))

    def shake(f0, deg, n, jolt=0.0):
        for i, (r, y) in enumerate(shake_seq(deg, n, 0.6, jolt)):
            if f0 + i < N:
                F[f0 + i]["cam"][2] += r
                F[f0 + i]["cam"][1] += y

    def speed_cloud(f, xs, count, tr0, band):
        for x0, c, side in ((xs[0], RED, -1), (xs[1], PURPLE, 1)):
            for _ in range(count):
                y = rnd.uniform(*band)
                xa = x0 + side * rnd.uniform(-30, 60)
                xb = W / 2 + side * rnd.uniform(15, 110)
                put(f, "back", line((xa, y), (xb, y), rnd.uniform(1.5, 6), c, min(250, tr0 + rnd.uniform(0, 90))))

    def streaks(f, n, y0, y1, tr=90):
        for _ in range(n):
            y = rnd.uniform(y0, y1)
            x = rnd.uniform(-40, W - 100)
            put(f, "back", line((x, y), (x + rnd.uniform(80, 220), y), rnd.uniform(1, 2.5), (165, 165, 165), tr))

    # ---------------------------------------------------------------- 0-12 bekleses + hazirlik + dash
    X0 = 250.0
    for f in range(0, 8):
        g = f % 8
        p = GUARD if g < 4 else (mix(GUARD, BREATH, ease_in_out((g - 3) / 2)) if g < 6 else BREATH)
        pair(f, p, X0, p2=GUARD if f < 2 else None)
    for f in range(8, 12):
        t = ease_in_out(min(1, (f - 7) / 3))
        p = mix(BREATH, windup("f"), t)
        pair(f, p, X0 - 6 * t)
    for f in range(0, 12):
        F[f]["cam"] = [0, -10, 0, 0.88]
        if f % 3 == 1:
            streaks(f, 1, GROUND_Y - 150, GROUND_Y - 20)
    for f in range(9, 12):        # titresen aura
        for x0, c in ((X0, RED), (W - X0, PURPLE)):
            for _ in range(2 + (f - 9) * 2):
                bx, by = x0 + rnd.uniform(-40, 40), rnd.uniform(GROUND_Y - 230, GROUND_Y - 15)
                L = rnd.uniform(18, 40)
                put(f, "back", line((bx, by), (bx, by - L), rnd.uniform(3, 6), c, rnd.choice((0, 80))))
    hip1, C1 = contact(punch_front(0), "f")
    speed_cloud(12, (X0, W - X0), 16, 0, (C1[1] - 120, GROUND_Y - 8))
    F[12]["cam"] = [0, -10, 0, 0.88]

    # ---------------------------------------------------------------- 13-18 ilk carpisma
    p1 = punch_front(0)
    pair(13, p1, hip1)
    rays(13, C1, 9, 60, 220, 4, 10, ((128, 128, 128), "side"))
    put(13, "front", fx("KJ light", C1[0], C1[1], 1.2, 0.2, (87, 87, 87)))
    speed_cloud(13, (X0, W - X0), 8, 70, (C1[1] - 120, GROUND_Y - 8))
    sparks(13, C1, 0.45)
    F[14].update(bg=BG_BLACK, ground=None)
    pair(14, p1, hip1, WHITE)
    put(14, "front", fx("KJ light", C1[0], C1[1], 2.4, 0.0, WHITE))
    put(14, "back", fx("impact frame circle_v2", C1[0], C1[1], 0.9, 1.0, WHITE))
    F[15].update(bg=BG_WHITE, ground=None)
    pair(15, p1, hip1, BLACK)
    put(15, "back", fx("Destello 01", C1[0], C1[1], 1.6, 0.3, BLACK))
    for f in (16, 17):            # hit-stop: temas tutulur, sarsinti surer
        pair(f, p1, hip1 - (f - 15) * 2)
    sonic(16, C1, 0.0)
    pair(18, recoil("f", 0), hip1 - 6)
    for f in range(13, 19):
        F[f]["cam"] = [0, -10, 0, 0.88]
    shake(13, 2.0, 6, -18)

    # ---------------------------------------------------------------- 19-51 yumruk yagmuru
    seq = [("b", -12), ("f", 10), ("b", 0), ("f", -15), ("b", 12), ("f", 0),
           ("b", -8), ("f", 8), ("b", 0), ("f", -10), ("b", 5), ("f", 0)]
    cycle = [4, 4, 3, 3, 3, 3, 2, 2, 2, 2, 2, 3]
    f = 19
    prev = recoil("f", 0)
    clash_frames = []
    for n, ((arm, h), L) in enumerate(zip(seq, cycle)):
        p = punch(arm, h)
        hip, C = contact(p, arm)
        wu = windup(arm)
        for k in range(L - 2):                       # hazirlik kareleri
            t = ease_in_out((k + 1) / (L - 2))
            pair(f, mix(prev, wu, t), hip - 4)
            f += 1
        inverted = n % 4 == 3
        if inverted:                                 # ters renkli impact, her seferinde farkli grafik
            kind = n // 4
            if kind == 0:
                F[f].update(bg=BG_BLACK, ground=None)
                pair(f, p, hip, WHITE)
                put(f, "front", fx("KJ light", C[0], C[1], 1.8, 0.3 * n, WHITE))
                put(f, "back", fx("impact frame circle_v2", C[0], C[1], 0.7, n, WHITE))
            elif kind == 1:
                F[f].update(bg=BG_WHITE, ground=None)
                pair(f, p, hip, BLACK)
                put(f, "back", fx("Destello 01", C[0], C[1], 1.3, 0.8, BLACK))
                rays(f, C, 8, 80, 260, 2, 5, (BLACK,))
            else:
                F[f].update(bg=BG_SAT_REV, ground=None)
                pair(f, p, hip, WHITE)
                put(f, "front", fx("KJ light", C[0], C[1], 2.2, 0.0, WHITE))
                rays(f, C, 12, 60, 300, 3, 9, (WHITE,))
        else:
            pair(f, p, hip)
            rays(f, C, 3 + n // 3, 40, 150, 3, 8, ((128, 128, 128), "side", (87, 87, 87)))
            put(f, "front", fx("KJ light", C[0], C[1], 0.7 + 0.05 * n, 0.5 * n, (87, 87, 87)))
            if n % 2 == 0:
                sonic(f, C, math.radians(h) * 0.5)
        sparks(f, C, 0.3 + 0.02 * n)
        clash_frames.append(f)
        streaks(f, 2 + n // 3, C[1] - 120, GROUND_Y - 10)
        f += 1
        prev = recoil(arm, h)
        pair(f, prev, hip - 4)                       # geri sekme
        streaks(f, 1 + n // 4, C[1] - 120, GROUND_Y - 10, 130)
        f += 1
    END_EX = f                                       # 52
    for k in range(19, END_EX):
        F[k]["cam"] = [0, -10, 0, 0.82]
    for k, cf in enumerate(clash_frames):
        shake(cf, 1.2 + 0.05 * k, 2, -6 if k % 3 == 2 else 0)

    # ---------------------------------------------------------------- 52-59 sicrama ile ayrilma
    XA = 225.0
    for k, f in enumerate(range(END_EX, 60)):
        t = ease_out(min(1, (k + 1) / 5))
        x = (hip1 - 4) + (XA - (hip1 - 4)) * t
        p = mix(prev, SLIDE, min(1, (k + 1) / 2))
        if k >= 5:
            p = mix(SLIDE, GUARD, min(1, (k - 4) / 2))
        pair(f, p, x)
        F[f]["cam"] = [0, -10, 0, 0.82 + 0.06 * t]
        if k < 5 and k % 2 == 0:
            for xx in (x - 18, W - x + 18):
                for i, (sc, tr) in enumerate(((0.3, 83), (0.45, 177), (0.6, 233))):
                    put(f + i, "back", fx("Fig 11", xx, GROUND_Y - 10, sc, rnd.uniform(-0.4, 0.4), SPARK, tr))
        if k < 3:
            streaks(f, 3 - k, GROUND_Y - 200, GROUND_Y - 10)

    # ---------------------------------------------------------------- 60-70 buyuk hazirlik + dash
    for k, f in enumerate(range(60, 70)):
        t = ease_in_out(min(1, (k + 1) / 8))
        p = mix(GUARD, BIG_WINDUP, t)
        jit = (1.5 if f % 2 else -1.5) if k >= 8 else 0.0
        pair(f, p, XA - 8 * t + jit)
        F[f]["cam"] = [0, -10 + 8 * t, 0, 0.88 - 0.1 * t]
        for x0, c in ((XA, RED), (W - XA, PURPLE)):
            for _ in range(2 + k):
                bx, by = x0 + rnd.uniform(-48, 48), rnd.uniform(GROUND_Y - 240, GROUND_Y - 12)
                L = rnd.uniform(18, 50)
                a = math.radians(-90 + rnd.uniform(-15, 15))
                put(f, "back", line((bx, by), (bx + L * math.cos(a), by + L * math.sin(a)),
                                    rnd.uniform(3, 7), c, rnd.choice((0, 60, 120))))
            if k >= 3:          # yukselen isik noktalari
                put(f, "front", dot(x0 + rnd.uniform(-45, 45), rnd.uniform(GROUND_Y - 200, GROUND_Y - 30),
                                    rnd.uniform(4, 7), WHITE, 0))
        if k in (2, 6):
            for xx in (XA, W - XA):
                for i, (sc, tr) in enumerate(((0.4, 83), (0.55, 177), (0.7, 233))):
                    put(f + i, "back", fx("Fig 11", xx, GROUND_Y - 10, sc, 0.0, SPARK, tr))
    shake(68, 0.8, 2)
    pC_hip, C = contact(punch_front(0), "f")
    speed_cloud(70, (XA, W - XA), 18, 0, (C[1] - 130, GROUND_Y - 8))
    F[70]["cam"] = [0, -2, 0, 0.78]

    # ---------------------------------------------------------------- 71-74 asiri yakin cekim, tween'li yaklasma
    Z = 0.25
    close_cam = [C[0] - W / 2, C[1] - H / 2, 0, Z]
    pf = punch_front(0)
    glints = (FX.nid(), FX.nid())
    stars = [(C[0] + rnd.uniform(-105, 105), C[1] + rnd.uniform(-58, 58), FX.nid()) for _ in range(12)]
    for k, (gap, tw) in enumerate(((72, 3), (40, 3), (15, 2), (3, 1))):
        f = 71 + k
        F[f].update(bg=BG_DARK, ground=None, tw=tw)
        F[f]["cam"] = list(close_cam)
        pair(f, pf, pC_hip - gap)
        for (x, y, iid) in stars:
            put(f, "back", dot(x, y, 1.2, WHITE, 60, iid))
        for side, c, iid in ((-1, RED, glints[0]), (1, PURPLE, glints[1])):
            put(f, "front", fx("KJ light", C[0] + side * (gap + 1), C[1], 0.22 + 0.06 * k, 0.7 * k * side, c, 0, iid))

    # ---------------------------------------------------------------- 75-86 impact yagmuru (her kare farkli)
    def sil(f, color, back=0.0, tr=0, new_ids=False):
        ids = (FX.nid(), FX.nid()) if new_ids else (11, 12)
        pair(f, pf, pC_hip - 3 - back, color, tr, ids=ids)

    plan = [
        (BG_BLACK, WHITE, lambda f: put(f, "front", fx("KJ light", C[0], C[1], 0.6, 0.2, WHITE))),
        (BG_WHITE, BLACK, lambda f: put(f, "back", fx("Destello 01", C[0], C[1], 0.7, 0.4, BLACK))),
        (BG_SAT_REV, None, lambda f: (put(f, "back", fx("speedbackground3", C[0], C[1], 0.3, 0.0, WHITE)),
                                      put(f, "front", fx("KJ light", C[0], C[1], 0.45, 0.9, WHITE)))),
        (BG_BLACK, "after", None),
        (BG_WHITE, "flash", None),
        (BG_BLACK, WHITE, lambda f: [put(f, "back", fx("crack", C[0], C[1], 0.45, r, CYAN)) for r in (0.0, 2.1, 4.2)]),
        (BG_WHITE, BLACK, lambda f: [put(f, "back", fx("crack", C[0], C[1], 0.45, r, BLACK)) for r in (0.5, 2.6, 4.7)]),
        (BG_BLACK, WHITE, lambda f: (put(f, "back", fx("Destello 01", C[0], C[1], 0.7, 1.1, WHITE)),
                                     rays(f, C, 14, 40, 110, 4, 9, ("side",)))),
        (BG_WHITE, BLACK, lambda f: put(f, "front", fx("KJ light", C[0], C[1], 0.7, 0.6, BLACK))),
        (BG_SAT, None, lambda f: rays(f, C, 12, 30, 120, 2, 6, (WHITE,))),
        (BG_BLACK, WHITE, lambda f: put(f, "back", fx("impact frame circle_v2", C[0], C[1], 0.32, 2.0, WHITE))),
        (BG_WHITE, "flash", None),
    ]
    for k, (bgc, cc, extra) in enumerate(plan):
        f = 75 + k
        F[f].update(bg=bgc, ground=None)
        F[f]["cam"] = list(close_cam)
        if cc == "after":
            for j, b in enumerate((24, 16, 8)):
                sil(f, WHITE, b, 212 - 25 * j, True)
            sil(f, WHITE)
        elif cc != "flash":
            sil(f, cc)
        if extra:
            extra(f)
    for k in range(12):           # impact boyunca guclu, sonen olmayan titresim
        F[75 + k]["cam"][2] = math.radians(2.2) * (1 if k % 2 == 0 else -1) * (1 - k / 16)

    # ---------------------------------------------------------------- 87-94 camgobegi catlak, kamera geri cekilir
    pl_hip, CL = contact(PUSH, "f")
    for k, f in enumerate(range(87, 95)):
        t = ease_out((k + 1) / 8)
        F[f].update(bg=BG_BLACK, ground=(30, 30, 30))
        size = Z + (0.9 - Z) * t
        F[f]["cam"] = [CL[0] - W / 2, (CL[1] - H / 2) * (1 - t) + (-10) * t, 0, size]
        pair(f, PUSH, pl_hip)
        tr = min(255, 63 * k)
        for r in (0.0, 2.1, 4.2):
            put(f, "back", fx("crack", CL[0], CL[1], 0.9, r, CYAN, tr, iid=700 + int(r * 10)))
        if k < 6:                 # dikey yildirim: her karede yeni zikzak
            pts = [(CL[0] + rnd.uniform(-6, 6), -260)]
            while pts[-1][1] < CL[1]:
                pts.append((CL[0] + rnd.uniform(-22, 22), min(CL[1], pts[-1][1] + rnd.uniform(50, 90))))
            for a_, b_ in zip(pts, pts[1:]):
                put(f, "front", line(a_, b_, 5 - 0.6 * k, CYAN, 40 * k))
    shake(87, 2.0, 6, -14)

    # ---------------------------------------------------------------- 95-110 kilitlenme
    for k, f in enumerate(range(95, 111)):
        t = k / 15
        F[f].update(bg=BG_DARK, ground=(42, 42, 42))
        jit = 2.0 * (1 + 2 * t) * (1 if f % 2 else -1)
        for fighter, sign, iid in ((kj, 1, 11), (jk, -1, 12)):
            p = dict(PUSH)
            p["uf"] += rnd.uniform(-1.5, 1.5)
            p["ub"] += rnd.uniform(-4, 4)
            p["head"] += rnd.uniform(-3, 3)
            x = pl_hip - 5 * t if sign > 0 else W - (pl_hip - 5 * t)
            put(f, "chars", fighter.inst(p, x + jit * sign, fighter.ground_y(p) + abs(jit) * 0.3, iid=iid))
        rays(f, CL, 5 + int(8 * t), 50, 150 + 160 * t, 3, 9 + 5 * t, (WHITE, WHITE, "side"), (0, 0, 80), vertical=True)
        put(f, "front", fx("KJ light", CL[0], CL[1], 0.7 + 0.6 * t + rnd.uniform(0, 0.3), rnd.uniform(0, 1), WHITE))
        for _ in range(2):
            a = rnd.uniform(0, 2 * math.pi)
            v = rnd.uniform(14, 34)
            iid = FX.nid()
            for j in range(5):
                put(f + j, "front", dot(CL[0] + v * (j + 1) * math.cos(a), CL[1] + v * (j + 1) * math.sin(a),
                                        8 - j, WHITE, 40 * j, iid))
        F[f]["cam"] = [CL[0] - W / 2, CL[1] - H / 2, (0.006 if f % 2 else -0.006) * (1 + t), 0.9 - 0.15 * t]
        if k % 4 == 1:
            sparks(f, (CL[0] + rnd.uniform(-15, 15), CL[1] + rnd.uniform(-20, 10)), 0.35)
    W3 = TYPE["wind3"]
    for f0 in (96, 102, 108):                     # ayna iki koni, 3 karede solar
        for i, tr in enumerate((0, 55, 150)):
            put(f0 + i, "back", Instance(FX.nid(), W3, [-3.06, 0.14, 3.12], CL[0] - 6, CL[1] - 4,
                                          0.55, col((90, 90, 90)), tr))
            ins = Instance(FX.nid(), W3, [-0.09, 3.01, 0.02], CL[0] + 6, CL[1] - 2, 0.55, col((90, 90, 90)), tr)
            ins.values2 = [0.0, -2.679030591692168, 0.0]
            put(f0 + i, "back", ins)

    # ---------------------------------------------------------------- 111-113 patlama
    F[111].update(bg=BG_WHITE, ground=None)
    F[112].update(bg=BG_BLACK, ground=None)
    pair(112, KNOCK, pl_hip - 30, WHITE)
    put(112, "back", fx("impact frame circle_v2", CL[0], CL[1], 1.35, 2.0, WHITE))
    put(112, "back", fx("Destello 01", CL[0], CL[1], 2.2, 0.0, WHITE))
    put(112, "front", fx("Flair #4", CL[0], CL[1], 2.2, 0.0, WHITE))
    F[113].update(bg=BG_WHITE, ground=None)
    pair(113, KNOCK, pl_hip - 55, BLACK)
    put(113, "front", fx("crack", CL[0], CL[1], 1.4, 0.4, BLACK))
    for f in (111, 112, 113):
        F[f]["cam"] = [0, 0, 0, 1.0]
    shake(111, 2.4, 7, -22)

    # ---------------------------------------------------------------- 114-143 sessizlik
    XE = 105.0
    for k, f in enumerate(range(114, N)):
        if k <= 11:
            t = ease_out((k + 1) / 12)
            x = (pl_hip - 55) + (XE - (pl_hip - 55)) * t
            p = KNOCK if k < 2 else mix(KNOCK, SLIDE, ease_out(min(1, (k - 1) / 3)))
        else:
            x, p = XE, SLIDE
        for fighter, delay, xx, iid in ((kj, 0, x, 11), (jk, 2, W - x, 12)):
            q = p
            if k >= 18 + delay:
                q = mix(SLIDE, GUARD, ease_out(min(1, (k - 17 - delay) / 3)))
                if k >= 24 + delay and (k + delay) % 8 >= 4:          # gardda nefes
                    q = mix(GUARD, BREATH, 0.8)
            put(f, "chars", fighter.inst(q, xx, fighter.ground_y(q), iid=iid))
        if k <= 10 and k % 2 == 0:
            for xx in (x - 18, W - x + 18):
                for i, (sc, tr) in enumerate(((0.3, 83), (0.45, 177), (0.6, 233))):
                    put(f + i, "back", fx("Fig 11", xx, GROUND_Y - 10, sc, rnd.uniform(-0.4, 0.4), SPARK, tr))
        if k < 4:
            streaks(f, 5 - k, GROUND_Y - 220, GROUND_Y - 10, 80)
    for i in range(12):
        put(114 + i, "back", fx("skk 3", CL[0], GROUND_Y - 40, 0.55 + 0.02 * i, 0.0, (150, 150, 150), min(255, 23 * i)))
    for i in range(26):
        put(114 + i, "back", fx("crack", CL[0], GROUND_Y + 25, 0.8, 1.57, (90, 90, 90),
                                0 if i < 16 else 25 * (i - 16), iid=950))
    for i in range(8):
        put(114 + i, "back", fx("impact frame circle_v2", CL[0], CL[1], 0.45 * 1.1 ** i, 0.3 * i, SPARK, min(255, 32 * i)))
    for i in range(24):           # ufukta sok dalgasi cizgisi, ~2 sn'de solar
        span = 60 + 32 * i
        put(114 + i, "back", line((CL[0] - span, GROUND_Y - 3), (CL[0] + span, GROUND_Y - 3), 3, (95, 95, 95),
                                  min(255, 11 * i)))
    for j in range(7):            # enkaz
        name = "rock 6 fill" if j % 2 else "rock 3 fill"
        x, y = CL[0] + rnd.uniform(-15, 15), GROUND_Y - 15
        vx, vy = rnd.choice((-1, 1)) * rnd.uniform(5, 13), -rnd.uniform(11, 19)
        sc, rot, vr = rnd.uniform(0.09, 0.18), rnd.uniform(0, 6), rnd.uniform(-0.4, 0.4)
        iid, landed, f = FX.nid(), None, 114
        while f < N:
            if landed is None:
                x += vx
                y += vy
                vy += 2.4
                rot += vr
                if y >= GROUND_Y - 6:
                    y, landed = GROUND_Y - 6, f
            tr = 0 if landed is None or f - landed <= 6 else 63 * (f - landed - 6)
            if tr > 255:
                break
            put(f, "front", fx(name, x, y, sc, rot, (100, 100, 100), tr, iid))
            f += 1

    # ---------------------------------------------------------------- birlestir
    out = []
    for f, d in enumerate(F):
        insts = []
        if d["ground"]:
            g = ground()
            g.x24 = col(d["ground"])
            insts.append(g)
        insts += d["back"] + d["chars"] + d["front"]
        for ins in insts:
            segs = LIB.figures[ins.type_index - 2].segments
            if ins.lengths:
                ins.lengths_tag = max(1, sum(1 for L, sg in zip(ins.lengths, segs) if abs(L - sg.length) > 1e-3))
            if ins.values2:
                ins.values2_tag = max(1, sum(1 for v in ins.values2 if abs(v) > 1e-12))
        cx, cy, rot, size = d["cam"]
        out.append(Frame(insts, tween=d["tw"], background=d["bg"], order=list(range(len(insts))),
                         camera=cam(cx, cy, rot, size)))
    return Animation(width=W, height=H, figures=LIB.figures, frames=out, fps=12,
                     backgrounds=BACKGROUNDS, last_byte=LIB.last_byte)


if __name__ == "__main__":
    anim = build()
    os.makedirs(os.path.join(ROOT, "cikti"), exist_ok=True)
    path = os.path.join(ROOT, "cikti", "yumruk.piv")
    anim.save_piv(path)
    assert Animation.load_piv(path).to_bytes() == anim.to_bytes()
    shown = sum(fr.tween for fr in anim.frames)
    print(path, len(anim.frames), "kare,", shown, "goruntu =", round(shown / 12, 1), "sn,", os.path.getsize(path), "bayt")
