"""KJ rework 2: RAVAGE – karna yumruk rakibi havaya diker; geri cekilis; 2 agir yumruk; barrage (3B); yukselen aparkat;
KJ rakibin etrafinda doner; bakis; tekme."""
import math
import random

from kj_motor import *  # noqa: F401,F403

GUT, PULL, H1, H2, BAR, BAR_E, UP, APEX, SPIN, SPIN_E, EYE, KICK, END = 31, 47, 60, 71, 82, 132, 146, 164, 166, 186, 186, 208, 250
CUT2, CUT3 = 100, 118                                          # barrage kamera kesmeleri
RAD = 92.0


def punches():
    """Barrage vuruslari: (zaman, el, hedef sapmasi); araliklar kisalir."""
    r, t, out, i = random.Random(6), BAR + 2.0, [], 0
    while t < BAR_E - 2:
        out.append((t, "rl"[i % 2], (r.uniform(-4, 4), r.choice((-52, -34, -12, 6, -44)) + r.uniform(-6, 6), r.uniform(-9, 9))))
        t += 4 if i < 2 else 3 if i < 6 else 2
        i += 1
    return out


P = punches()


def orbit(t):
    """KJ'nin rakip etrafindaki yolu: soldan baslar, 1.5 tur atip solda biter (hizlanip frenler)."""
    u = smooth(SPIN, SPIN_E, t)
    return math.pi + math.tau * 2 * u


def scene():
    K = Fig(KJ_RED, x=-130, h=97, lean=3, chest=7, neck=6, rh=(10, -70, 0))
    V = Fig(BLACK, x=62, h=91, yaw=180, lean=9, chest=8, neck=2, rf=(88, 0, 0), lf=(38, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4))
    k, v = K.k, V.k
    # ---- dalis: coker, tek hamlede icine girer, alttan karna
    k(14, neck=6)
    k(18, neck=-6)
    k(20, x=-130, h=97, lean=3, chest=7, tw=0)
    K.hold(20, "rh", "lh", "rf", "lf")
    k(26, x=-124, h=74, lean=26, chest=12, neck=-26, rh=(-34, -40, 0), lh=(24, -40, 0), tw=-25)
    K.step("lf", 25, GUT - 1, -18, lift=5)
    K.step("rf", 27, GUT + 1, -90, lift=5)
    k(GUT, x=-50, h=80, lean=20, chest=8, neck=-16, tw=25)
    k(GUT, "hit", rh=(46, -26, 0))
    k(GUT, lh=(-14, -50, 0))
    k(GUT + 5, x=-52, h=92, lean=-2, chest=0, neck=-2, lh=(-16, -58, 0), rh=(50, -8, 0))
    k(PULL - 2, x=-52, h=92, lean=-2, chest=0, neck=-4, lh=(-12, -64, 0), rh=(50, -8, 0), tw=20)
    # ---- yumrugu ceker, bir adim geri
    K.step("rf", PULL, PULL + 6, -122, lift=6)
    K.step("lf", PULL + 1, PULL + 8, -58, lift=6)
    k(PULL + 7, x=-88, h=90, lean=0, chest=-4, neck=0, tw=-34, rh=(-12, -28, 0), lh=(30, -30, 0))
    # ---- agir 1: sag direk
    K.step("lf", H1 - 5, H1, -32, lift=8)
    k(H1 - 4, x=-92, h=88, lean=-7, chest=-8, neck=5, tw=-42, rh=(-24, -20, 0), lh=(36, -22, 0))
    k(H1, x=-76, h=84, lean=16, chest=12, neck=-14, tw=38)
    k(H1, "hit", rh=(75, 18, 0))
    k(H1 + 3, x=-70, h=84, lean=18, chest=12, neck=-14, rh=(74, 18, 0), lh=(-12, -44, 0), tw=38)
    # ---- agir 2: sol, asagidan gelen kroşe
    K.step("rf", H1 + 3, H1 + 9, -62, lift=6)
    k(H2 - 4, x=-32, h=80, lean=6, chest=-4, neck=-2, tw=-36, lh=(-30, -40, 0), rh=(26, -26, 0))
    K.step("lf", H2 - 5, H2, 14, lift=8)
    k(H2, x=-16, h=90, lean=14, chest=10, neck=-12, tw=36)
    k(H2, "hit", lh=(74, 10, 0))
    k(H2 + 3, x=-14, h=88, lean=14, chest=10, neck=-12, tw=36, lh=(73, 12, 0), rh=(10, -36, 0))
    # ---- barrage: govde sabit agirlikla one yaslanir, omuzlar savrulur
    K.step("rf", H2 + 3, BAR, -58, lift=5)
    k(BAR, x=-10, h=86, lean=11, chest=9, neck=-10, rh=(18, -24, 8), lh=(18, -24, -8), tw=0)
    for i, (t, hnd, _) in enumerate(P):
        sg = 1 if hnd == "r" else -1
        k(t, tw=32 * sg, lean=13, chest=10)
        a, b = ("rh", "lh") if hnd == "r" else ("lh", "rh")
        k(t, **{a: (76, 4, 6 * sg), b: (8, -26, -12 * sg)})
    k(BAR_E - 2, x=-4, h=86, lean=12, chest=10, neck=-10)
    # ---- aparkat: dibe coker, bacaklarla patlar, ziplar
    K.step("rf", BAR_E - 1, BAR_E + 5, -22, lift=5)
    k(BAR_E + 7, x=14, h=56, lean=26, chest=16, neck=-22, tw=-38, rh=(-10, -66, 0), lh=(28, -24, 0))
    k(UP - 4, x=14, h=46, lean=28, chest=16, neck=-24, tw=-40, rh=(-14, -66, 0), lh=(28, -24, 0))
    K.hold(UP + 1, "rf", "lf")
    k(UP + 1, air=0)
    k(UP, x=36, h=52, lean=6, chest=-4, neck=-6, tw=30, air=0)
    k(UP, "hit", rh=(26, 26, 0))
    k(UP, lh=(-10, -56, 0), ra=(-14, -92, 0), la=(12, -84, 0))
    k(UP + 2, x=56, h=92)
    k(UP + 4, x=66, h=136, lean=-6, chest=-7, neck=-10, rh=(16, 75, 0), lh=(-14, -64, 0), ra=(-16, -96, 0), la=(16, -72, 0), air=1)
    k(UP + 8, h=142, x=62, lean=-3, chest=-5, rh=(14, 74, 0))
    k(UP + 14, x=46, h=94, air=1, lean=6, chest=6, neck=-10, rh=(12, 20, 0), ra=(-20, -92, 0), la=(18, -88, 0), lh=(4, -60, 0))
    k(UP + 15, air=0, rf=(18, 0, 0), lf=(60, 0, 0))
    k(UP + 17, x=36, h=70, lean=22, chest=12, neck=-26, tw=0, rh=(14, -58, 8), lh=(14, -58, -8), z=0)
    # ---- etrafinda doner (yol: orbit; konum ve yon frame() icinde degil, burada anahtar)
    C = 128.0
    k(SPIN, x=36, h=72, z=0, yaw=0, air=0)
    n = 40
    for i in range(n + 1):
        t = SPIN + (SPIN_E - SPIN) * i / n
        a = orbit(t)
        q = smooth(SPIN, SPIN + 4, t) * (1 - smooth(SPIN_E - 4, SPIN_E, t))
        k(t, x=C + RAD * math.cos(a), z=-RAD * math.sin(a), yaw=(a - math.pi) * -57.29578 + 90 * -q)
    # rakibin soluna indi: agirlik arka ayakta, sirt yari donuk
    X = C - RAD
    k(SPIN + 3, h=66, lean=30, chest=14, neck=-20, air=1, ra=(-46, -48, 0), la=(30, -56, 0), rh=(-30, -40, 14), lh=(-34, -34, -14))
    k(SPIN_E - 3, h=70, lean=26, chest=12, neck=-18, ra=(-30, -60, 0), la=(28, -62, 0), rh=(-20, -48, 12), lh=(-10, -54, -12))
    k(SPIN_E, h=80, lean=10, chest=8, neck=0, air=0, rf=(X - 34, 0, 0), lf=(X + 26, 0, 0), yaw=-720, rh=(8, -66, 4), lh=(6, -68, -4))
    # ---- tekme: tam donus (arkadan gelen topuk)
    k(KICK - 12, x=X, h=88, lean=6, chest=6, neck=2, rh=(10, -66, 0), lh=(8, -66, 0), yaw=-720, tw=0)
    k(KICK - 9, x=X - 2, h=78, lean=16, chest=10, neck=-12, rh=(-10, -56, 0), lh=(20, -46, 0), yaw=-720, tw=-30)
    K.hold(KICK - 7, "rf", "lf")
    k(KICK - 4, x=X - 4, h=95, lean=-4, chest=-2, neck=2, rf=(X - 4, -78, 0), rh=(26, -34, 0), lh=(-10, -50, 0), tw=0)
    k(KICK, x=X - 4, h=93, lean=-34, chest=-10, neck=20, yaw=-720, rh=(-30, -52, 0), lh=(40, -34, 0))
    k(KICK, "hit", rf=(X + 100, -128, 0))
    k(KICK + 14, x=X - 4, h=93, lean=-33, chest=-10, neck=19, rf=(X + 101, -129, 0), rh=(-31, -53, 0), lh=(38, -36, 0))
    k(KICK + 22, x=X + 5, h=97, lean=-10, chest=0, neck=4, rf=(X + 44, -64, 0), rh=(0, -72, 0), lh=(10, -70, 0))
    k(KICK + 29, x=X, h=96, lean=4, chest=6, neck=0, rf=(X - 16, 0, 0), rh=(10, -70, 0), lh=(2, -73, 0))
    k(KICK + 40, x=X, h=97, lean=3, chest=7, neck=7)
    K.touch(GUT, PULL - 1, "rh", lambda t: belly_pt(V, -1, t, 11, 4), 3)
    K.touch(H1, H1 + 1.6, "rh", lambda t: face_pt(V, -1, t))
    K.touch(H2, H2 + 1.6, "lh", lambda t: face_pt(V, -1, t, 24, 4))
    K.touch(UP, UP + 2.2, "rh", lambda t: face_pt(V, -1, t, 7, 26), 2.5)
    K.touch(KICK, KICK + .8, "rf", lambda t: belly_pt(V, -1, t, 13, -10), 3)

    # ================= rakip
    V.hold(GUT)
    v(GUT, ra=(-20, -84, 6), la=(16, -88, -6))
    v(GUT + 2, x=60, h=104, lean=40, chest=24, neck=16, air=1, rh=(44, -34, 6), lh=(48, -26, -6), ra=(4, -92, 6), la=(26, -86, -6))
    v(GUT + 5, x=66, h=122, lean=42, chest=24, neck=16, rh=(20, -72, 6), lh=(26, -70, -6), ra=(-26, -86, 6), la=(-8, -92, -6))
    v(PULL - 1, x=66, h=120, lean=42, chest=24, neck=24, rh=(10, -75, 6), lh=(16, -74, -6), ra=(-14, -92, 6), la=(2, -94, -6))
    v(H1 - 1, x=62, h=110, lean=26, chest=18, neck=22, rh=(18, -66, 6), lh=(26, -62, -6), ra=(-6, -90, 6), la=(18, -84, -6))
    v(H1, x=62, h=110, lean=25, chest=17, neck=20)
    v(H1 + 2, x=74, h=118, lean=-14, chest=-14, neck=-34, rh=(40, -30, 6), lh=(48, -16, -6), ra=(16, -84, 6), la=(34, -72, -6))
    v(H2 - 1, x=98, h=112, lean=2, chest=2, neck=4, rh=(24, -58, 6), lh=(30, -50, -6), ra=(0, -90, 6), la=(22, -82, -6))
    v(H2, x=98, h=112, lean=3, chest=3, neck=6)
    v(H2 + 2, x=106, h=122, lean=-18, chest=-16, neck=-36, rh=(44, -20, 6), lh=(50, -4, -6), ra=(20, -84, 6), la=(38, -70, -6))
    v(BAR, x=110, h=118, lean=-4, chest=0, neck=-10, rh=(24, -52, 6), lh=(28, -46, -6), ra=(4, -92, 6), la=(22, -84, -6))
    for i, (t, hnd, d) in enumerate(P):                        # her vurus baska yere: govde her seferinde o yone kirilir
        s = 1 if i % 2 else -1
        hi = d[1] < -20
        v(t, x=109 + .25 * i, h=118 + .2 * i + (3 if hi else -2), lean=-12 if hi else 16, chest=-10 if hi else 14, neck=-24 if hi else 12, tw=22 * s,
          rh=(30 + 14 * s, -34 - 18 * s, 14), lh=(32 - 14 * s, -34 + 18 * s, -14), ra=(6 + 12 * s, -86, 8), la=(18 - 12 * s, -84, -8))
    # son yumruktan sonra one yigilir, aparkatin ustune duser
    v(BAR_E + 6, x=122, h=112, lean=16, chest=16, neck=18, tw=0, rh=(16, -70, 6), lh=(20, -68, -6), ra=(-4, -92, 6), la=(8, -90, -6))
    v(UP - 1, x=122, h=96, lean=20, chest=16, neck=14, rh=(16, -72, 6), lh=(20, -70, -6), ra=(-2, -90, 6), la=(14, -82, -6), pitch=0)
    v(UP, x=122, h=95, lean=20, chest=15, neck=12, pitch=0)
    v(UP + 2, x=116, h=150, lean=-8, chest=-16, neck=-40, pitch=-14, rh=(18, -62, 6), lh=(24, -56, -6), ra=(4, -96, 6), la=(16, -92, -6))
    v(UP + 7, x=127, h=270, lean=-10, chest=-14, neck=-26, pitch=-44, rh=(26, -60, 8), lh=(34, -52, -8))
    v(APEX, x=127, h=330, lean=-6, chest=-8, neck=-16, pitch=-84, rh=(16, 40, 12), lh=(26, 28, -12), ra=(28, -84, 8), la=(8, -94, -8))
    v(SPIN_E, x=128, h=216, lean=-8, chest=-10, neck=-22, pitch=-128, rh=(34, 34, 12), lh=(44, 18, -12), ra=(34, -80, 8), la=(12, -92, -8))
    v(KICK, x=140, h=126, lean=-6, chest=-6, neck=-20, pitch=-180, rh=(18, 60, 8), lh=(30, 48, -8), ra=(20, -86, 8), la=(-4, -96, -8))
    v(KICK + 2, x=182, h=132, lean=34, chest=24, neck=10, pitch=-192, rh=(54, 20, 8), lh=(58, 4, -8), ra=(56, -60, 8), la=(44, -74, -8))
    v(KICK + 8, x=640, h=150, pitch=-215, lean=36, chest=26, neck=12)
    return K, V


def eyes(dr, age, n, a=0, b=10, drop=0, iris=None):
    """Bakis: yuzu kadraja tasan kirmizi daire; yari kapali gozler rakibi asagi dogru izler."""
    c = (W / 2 - 30, H / 2 + 40 + drop)
    dr.flat(c, (c[0] + .1, c[1]), 640, KJ_RED)
    dy = a + (b - a) * smooth(0, n * .7, age) if a else 10 * smooth(0, n, age)                              # gozbebekleri dusen rakibi izler
    for sx, sc in ((60, 1.0), (232, .8)):
        x, y, w = c[0] + sx, c[1] - 26, 74 * sc
        for i in range(9):                                     # goz aki: ustten kapakla kesik
            u = -1 + (i + .5) / 4.5
            b = 34 * sc * math.sqrt(max(0, 1 - u * u))
            dr.flat((x + u * w, y + 4), (x + u * w, y + 4 + b), w * .26, WHITE)
        if iris:                                               # guc isareti: iris parlar
            dr.flat((x + 16 * sc, y + 11 + dy), (x + 16 * sc, y + 13 + dy), 34 * sc, iris)
        dr.flat((x + 16 * sc, y + 10 + dy), (x + 16 * sc, y + 14 + dy), (13 if iris else 21) * sc, BLACK)
        dr.needle((x - w * 1.25, y + 6), (x + w * 1.2, y - 2), 24 * sc, BLACK, 12, 3, .5)      # ust kapak: agir, duz
        dr.needle((x - w * .7, y + 46 * sc), (x + w * .8, y + 42 * sc), 5, (0x90, 0x10, 0x12), 6, 1)       # goz alti cizgisi
        dr.needle((x - w * 1.15, y - 46 * sc), (x + w * 1.1, y - 42 * sc), 17 * sc, BLACK, 9, 2, .45)       # kas: ifadesiz


def camera(t, K, V, kick):
    """(kamera, omuz genisligi)."""
    if t < BAR:
        return Cam((16, -122), 1.36, kick=kick), .03
    if t < CUT2:
        u = (t - BAR) / (CUT2 - BAR)
        return Cam((52, -140, 0), 1.62, -36 - 5 * u, 6, 430, -4, kick), 1.0
    if t < CUT3:
        u = (t - CUT2) / (CUT3 - CUT2)                         # rakibin omzunun arkasindan KJ'ye
        return Cam((54, -140, 0), 1.45, 48 + 6 * u, 10, 330, 5, kick), 1.0
    if t < BAR_E:
        u = (t - CUT3) / (BAR_E - CUT3)                        # alttan, KJ'nin arkasindan
        return Cam((50, -128, 0), 1.45, 22 - 6 * u, -22, 330, -6, kick), 1.0
    if t < SPIN:
        y = -122 - 130 * smooth(UP + 1, APEX, t)               # aparkatla birlikte yukari bakar
        return Cam((80, y), 1.36 - .36 * smooth(UP + 1, APEX, t), kick=kick), .03
    if t < SPIN_E:
        return Cam((122, -168, 0), 1.14, -10, 20, 620, 0, kick), 1.0
    return Cam((130, -122), 1.36, kick=kick), .03


def frames():
    K, V = scene()
    tl = Timeline(END)
    for t, n in ((GUT + 1, 4), (H1 + 1, 3), (H2 + 1, 3), (UP, 4), (KICK + 1, 5)):
        tl.stop(t, n)
    T = tl.build()
    ev = [GUT, H1, H2, UP, KICK]
    I = {e: tl.idx(e) for e in ev + [t for t, _, _ in P] + [SPIN, SPIN_E, KICK + 9]}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        kick = (0, 0)
        for e, a, d in [(GUT, 9, 2), (H1, 8, 1), (H2, 8, 1), (UP, 12, 3), (KICK, 15, 4), (KICK + 9, 6, 0)] + [(q[0], 2.5, 0) for q in P[2:]]:
            q = shake(since(e) - d, a, 7 if a > 3 else 2)
            kick = (kick[0] + q[0], kick[1] + q[1])
        cam, w = camera(t, K, V, kick)
        still = camera(t, K, V, (0, 0))[0]
        RK, RV = K.pose(t, w), V.pose(t, w)
        # ---- bakis: tek cekim
        if SPIN_E <= t < KICK - 12:
            dr = Draw(still)
            eyes(dr, t - SPIN_E, KICK - 12 - SPIN_E)
            out.append(make(dr.items))
            continue
        # ---- impact frame'ler: kamera sabit, yalniz siyah beyaz
        imp = {(GUT, 1): 0, (UP, 1): 0, (UP, 2): 1, (KICK, 1): 0, (KICK, 2): 1, (KICK, 3): 2}
        mode = next((m for (e, a), m in imp.items() if since(e) == a), None)
        if mode is not None:
            ink, inv = (WHITE, BLACK) if mode != 1 else (BLACK, WHITE)
            dr = Draw(still, (ink, inv))
            e = max(q for q in ev if since(q) >= 0)
            p = still.scr(RK["fr"] if e == KICK else RK["hr"])
            if e == KICK and mode == 2:                        # yalniz tekme cizgisi: ekrani boydan boya
                dr.needle((-60, p[1] + 26), (W + 60, p[1] - 22), 46, ink, 26, 2, .62)
                dr.needle((60, p[1] + 60), (W + 60, p[1] + 34), 10, ink, 12, 1, .6)
                dr.needle((160, p[1] - 64), (W + 60, p[1] - 90), 8, ink, 12, 1, .6)
            elif e == UP:
                for q in range(9):
                    x = p[0] + (q - 4) * 26 + 9 * math.sin(q * 5)
                    dr.needle((x, H + 30), (x + 10, -60 + 40 * abs(q - 4)), (18, 9, 14)[q % 3], ink, 12, 1, .4)
            else:
                dr.rays(p, 105, 640, 34, ink, e + mode, 10)
            dr.fig(RV, BLACK)
            dr.fig(RK, KJ_RED)
            out.append(make(dr.items, BG_BLACK if inv == BLACK else BG_WHITE))
            continue
        dr = Draw(cam)
        three = w > .5
        if not three:
            ground(dr)
            title(dr, "RAVAGE", i - 3, 26, size=58)
        if BAR <= t < BAR_E:
            dr.rays(still.scr(RV["chest"]), 250, 640, 22, (0xD8, 0xD8, 0xDC), i // 2, 13)
        rim = 2.0 if three else 0.0
        # ---- hiz: dalis, donus, tekme sonrasi
        if 27 <= t <= GUT:
            dr.lines(i, 8, (0xC8, 0xC8, 0xCC), 200, 380, 6)
        if 4 <= since(KICK) < 12:
            dr.lines(i, 16, (0xB8, 0xB8, 0xBE), 90, 380, 8)
        if SPIN < t < SPIN_E + 1:                              # donusun izi: yerde, KJ'nin arkasinda kapanan firca yayi
            a1 = orbit(t)
            for q, (dt, wd, y) in enumerate(((6, 24, -96), (5, 12, -52), (6.5, 9, -136), (4.5, 7, -14))):
                a0 = orbit(max(SPIN, t - dt))
                n = 14
                pt = lambda a: (128 + RAD * math.cos(a), y, -RAD * math.sin(a))
                for m in range(n):
                    dr.seg(pt(a0 + (a1 - a0) * m / n), pt(a0 + (a1 - a0) * (m + 1) / n), max(1, wd * (m + 1) / n), KJ_RED if q % 2 == 0 else (0x40, 0x40, 0x46))
        order = [(cam.view(RV["chest"])[2], RV, BLACK), (cam.view(RK["chest"])[2] - (0 if three else 9), RK, KJ_RED)]
        order.sort(key=lambda q: -q[0])

        def tails():
            for e, lb, wd in ((GUT, "hr", 17), (H1, "hr", 17), (H2, "hl", 17), (UP, "hr", 20), (KICK, "fr", 24)):
                if -1.6 <= t - e <= (1.0 if e != UP else 3) and since(e) <= 1:
                    dr.tail([K.pose(max(0, t - q), w)[lb] for q in (2, 1.5, 1, .5)] + [RK[lb]], wd, KJ_RED, 3)
        for _, R_, c in order:
            if c == KJ_RED:
                tails()
                if BAR + 14 < t < BAR_E - 1:                   # hiz arttikca ayni anda gorunen kollar: dolu, sivri
                    r = random.Random(i)
                    for m in range(2 if t < CUT2 else 4):
                        s0 = RK["s" + "rl"[m % 2]]
                        q = add(RV["belly"], (-12, r.uniform(-56, 14), r.uniform(-24, 24)))
                        o = lerp(s0, q, .28)
                        dr.seg(o, q, 5, shade(KJ_RED, .55 * (m % 2)), wb=17, parts=5, rim=rim)
                        dr.seg(q, add(q, (.01, 0, 0)), 18, shade(KJ_RED, .55 * (m % 2)))
            if KICK + 9 < t and c == BLACK:
                continue
            dr.fig(R_, c, rim)
        # ---- temas patlamalari
        for e, lb, s, d in ((GUT, "hr", 80, -.7), (H1, "hr", 86, -.1), (H2, "hl", 86, -.3), (UP, "hr", 110, -1.4), (KICK, "fr", 130, -.05)):
            a = since(e) - (0 if since(e) < 1 else {GUT: 1, UP: 2, KICK: 3}.get(e, 0))
            if 0 <= a < 4:
                dr.burst(K.pose(e + .5, w)[lb], a, s, e, d=d)
        for q, (e, hnd, d) in enumerate(P):
            if 0 <= since(e) < 2:
                dr.burst(add(V.pose(e, w)["belly"], (-12 + d[0], d[1], d[2])), since(e) * 1.5, 40, q)
        if 24 <= t <= GUT:
            dr.scuff(RK["fr"][0], i, 5, -1, size=1.3)
        if SPIN_E - 5 <= t < SPIN_E and three:
            dr.scuff(RK["hip"][0], i, 6, 1, RK["hip"][2], 1.2)
        if UP <= t < UP + 5 or UP + 15 <= t < UP + 19:
            dr.scuff(K.v("rf_x", UP), i, 5, -1, size=1.4)
            dr.scuff(K.v("lf_x", UP), i + 9, 5, 1, size=1.4)
        if 0 <= since(KICK + 9) < 5:                           # kadraj disinda carpar: sag kenardan parcalar
            r = random.Random(i)
            for _ in range(8 - since(KICK + 9)):
                y = r.uniform(230, 400)
                dr.needle((W + 20, y), (W - r.uniform(30, 130), y + r.uniform(-50, 26)), r.uniform(4, 10), (0x70, 0x70, 0x74), 5, 1, .3)
        out.append(make(dr.items))
    return out
