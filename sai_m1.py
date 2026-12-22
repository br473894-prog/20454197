"""Saitama 1: giris + M1 "HERO FOR FUN". Marketten donerken yolu kesilir; poseti yere birakir, uc bezgin vurus, son vurus fiske."""
import math

from sai_motor import *  # noqa: F401,F403

DROP, BAG0, J0, J1, J2, J3 = 18, 43, 83, 89, 98, 109
CU, FL, END = 127, 145, 196
KX, BX = -110, -136


def scene():
    K = Fig(SUIT, x=-358, h=93, lean=3, chest=7, neck=5, rh=(4, -73, 0), rf=(-378, 0, 0), lf=(-342, 0, 0))
    V = Fig(BLACK, x=95, h=560, yaw=180, lean=14, chest=10, neck=4, air=1, rh=(18, -34, 0), lh=(30, -24, 0), ra=(4, -62, 0), la=(30, -56, 0), rf=(122, 0, 0), lf=(66, 0, 0))
    k, v = K.k, V.k
    # ---- posetle yurur, rakip onune atlar
    walk(K, 0, -358, 4, 62, 9, "rf", 1, True)
    k(36, neck=5, lean=3)
    k(40, h=97, lh=(5, -73, 0), lean=2, neck=2)
    K.step("lf", 36, 43, KX + 14, lift=5)
    K.hold(43, "rf")
    v(DROP, h=560)
    v(DROP + 7, "l", h=72, air=1)
    v(DROP + 7.5, air=0)
    v(DROP + 7, lean=14, chest=10, neck=4)
    v(DROP + 9, h=52, lean=34, chest=20, neck=-10, rh=(20, -50, 0), lh=(30, -40, 0))
    v(DROP + 14, h=54)
    v(DROP + 24, h=90, lean=9, chest=8, neck=2, rh=(30, -10, 4), lh=(40, -2, -4))
    # ---- poseti yanina birakir: dizleri kirar, kolu dimdik asagi
    K.hold(BAG0, "x", "h", "lean", "chest", "neck", "rh")
    k(BAG0 + 9, h=51, lean=12, chest=10, neck=16, rh=(-14, -76, 0), lh=(24, -60, 0))
    K.touch(BAG0 + 9, BAG0 + 11, "rh", lambda t: (BX, -43, 0), 3)
    k(BAG0 + 12, h=51)
    k(BAG0 + 21, h=97, lean=2, chest=6, neck=2, rh=(8, -71, 0), lh=(3, -73, 0))
    k(BAG0 + 27, neck=-3)
    # ---- rakip atilir, yumrugu bosa gider: Saitama yalniz basini ceker
    V.hold(J0 - 12, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    v(J0 - 8, x=100, h=80, lean=2, chest=-2, tw=-30, rh=(-30, -10, 0), lh=(46, 0, 0))
    V.step("lf", J0 - 7, J0 - 1, -26, lift=9)
    V.step("rf", J0 - 4, J0 + 2, 62, lift=6)
    v(J0, x=20, h=86, lean=18, chest=12, neck=-14, tw=32, lh=(4, -46, 0))
    v(J0, "hit", rh=(77, 6, 0))
    v(J0 + 3, x=17, lean=19)
    K.hold(J0 - 3, "lean", "chest", "neck", "rh", "lh", "h", "x")
    k(J0, lean=-7, chest=-6, neck=-7)
    k(J0 + 3, lean=-6, chest=-5, neck=-4)
    # ---- 1: sol, 2: sag, 3: sol elin tersi. Govde az doner, ifade hic degismez
    k(J1, x=KX + 2, lean=8, chest=8, neck=-6, tw=22)
    k(J1, "hit", lh=(74, 10, 0))
    k(J1 + 2, lh=(72, 9, 0))
    k(J2 - 3, lean=2, chest=0, neck=2, tw=-26, lh=(20, -50, 0), rh=(-10, -30, 0), x=KX + 6)
    K.hold(J1 + 2, "lf")
    K.step("lf", J1 + 3, J2 - 1, KX + 46, lift=7)
    k(J2, x=KX + 24, h=92, lean=14, chest=11, neck=-11, tw=32)
    k(J2, "hit", rh=(76, 6, 0))
    k(J2 + 2, rh=(75, 5, 0), lh=(10, -60, 0))
    k(J3 - 4, x=KX + 26, h=94, lean=2, chest=-2, neck=2, tw=26, rh=(6, -66, 0), lh=(-34, 30, 0))
    K.hold(J2 + 3, "rf")
    K.step("rf", J2 + 4, J3 - 2, KX + 4, lift=6)
    k(J3, x=KX + 44, h=93, lean=12, chest=9, neck=-8, tw=-26)
    k(J3, "hit", lh=(72, 12, 0))
    k(J3 + 3, lh=(66, -30, 0))
    k(J3 + 9, x=KX + 40, h=97, lean=2, chest=6, neck=0, tw=0, lh=(3, -73, 0))
    # ---- fiske: eli rahatca alnina kaldirir
    k(J3 + 6, rh=(6, -70, 0))
    k(CU - 6, rh=(52, 14, 0), lean=4)
    k(CU, rh=(56, 16, 0), neck=2)
    k(FL + 1, rh=(66, 16, 0))
    k(FL + 16, rh=(66, 15, 0), lean=4, chest=6)
    k(FL + 26, rh=(9, -71, 0), lean=2, x=KX + 40, h=95)
    K.hold(FL + 18, "rf")
    K.step("rf", FL + 18, FL + 26, KX + 26, lift=6)
    k(FL + 30, h=97, x=KX + 38)
    k(FL + 36, neck=0)
    k(FL + 44, neck=12, chest=8)
    K.touch(J1, J1 + 1.5, "lh", lambda t: face_pt(V, -1, t))
    K.touch(J2, J2 + 1.5, "rh", lambda t: face_pt(V, -1, t))
    K.touch(J3, J3 + 1, "lh", lambda t: face_pt(V, -1, t, 22, -4))
    K.touch(CU - 2, FL, "rh", lambda t: face_pt(V, -1, t, 30, -6), 3)
    # ---- rakibin tepkileri: once kafa, sonra govde
    v(J1 - 1, x=20, lean=16, chest=10, neck=-10, rh=(60, -10, 0))
    v(J1, x=20, lean=16, chest=10, neck=-10)
    v(J1 + 2, x=28, lean=4, chest=0, neck=-36, rh=(36, -30, 0), lh=(26, -46, 0))
    v(J1 + 5, x=32, lean=2, neck=-20, h=89)
    v(J2 - 1, x=34, lean=6, chest=6, neck=-4)
    v(J2, x=34, lean=6, chest=6, neck=-4)
    v(J2 + 2, x=46, lean=-8, chest=-12, neck=-38, rh=(12, -46, 0), lh=(24, -42, 0))
    V.hold(J1, "lf")
    V.step("lf", J1 + 1, J1 + 6, 6, lift=6)
    V.hold(J2, "lf", "rf")
    V.step("rf", J2 + 1, J2 + 6, 88, lift=8)
    V.step("lf", J2 + 4, J2 + 9, 34, lift=6)
    v(J2 + 7, x=60, lean=-4, chest=-2, neck=-16, h=90)
    v(J3 - 1, x=64, lean=4, chest=6, neck=2)
    v(J3, x=64, lean=4, chest=6, neck=2)
    v(J3 + 2, x=70, lean=12, chest=10, neck=44, rh=(22, -58, 0), lh=(28, -54, 0))
    v(J3 + 8, x=70, lean=2, chest=12, neck=24, h=88, rh=(6, -70, 0), lh=(10, -70, 0))
    v(CU - 4, x=68, lean=6, chest=8, neck=6)
    v(CU + 6, x=68, lean=3, chest=7, neck=2)
    v(FL, x=68, lean=3, chest=7, neck=2, pitch=0)
    V.hold(FL, "rf", "lf", "h")
    v(FL, ra=(-6, -86, 0), la=(18, -84, 0), air=0)
    v(FL + .5, air=1)
    v(FL + 2, x=150, h=112, pitch=-60, lean=-14, chest=-18, neck=-36, rh=(58, 20, 0), lh=(62, 4, 0), ra=(30, -84, 0), la=(46, -74, 0))
    v(FL + 10, "l", x=1150, h=150, pitch=-60 - 360 * 4)
    return K, V


def close(dr, t):
    """Fiske yakin plan: rakibin kafasi, gerilen parmak."""
    a = t - CU
    u = 1 if t >= FL else 0
    pull = smooth(0, 12, a)
    c = (W * .74 + (46 if u else 0), H * .47)
    dr.flat((c[0] + 60, c[1] + 180), (c[0] + 120, H + 160), 120, BLACK)
    dr.flat(c, (c[0] + .1, c[1]), 330, BLACK)
    tr = .012 * pull * math.sin(a * 2.4) if a > 9 and not u else 0
    flick(dr, (W * .37 + 10 * pull - (0 if u else 8 * smooth(12, 17, a)), H * .47 + 200 * tr), 205, u)


def frames():
    K, V = scene()
    C = Cape(K, END, lambda t: (6, -2, 0) if FL <= t < FL + 3 else (0, 0, 0))
    tl = Timeline(END)
    for t, n in ((J1 + 1, 1), (J2 + 1, 2), (J3 + 1, 2), (FL, 4)):
        tl.stop(t, n)
    T = tl.build()
    I = {n: tl.idx(n) for n in (DROP + 7, J1, J2, J3, CU, FL)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        b = since(FL)
        if CU <= t < FL or b in (0, 1, 2, 3):                  # ---- yakin plan + impact
            dr = Draw(Cam((0, 0)), None if b < 1 else ((WHITE, BLACK), (BLACK, WHITE), (WHITE, BLACK))[b - 1])
            if b < 1:
                close(dr, t)
                out.append(make(dr.items, YEL))
                continue
            ink, inv = dr.mono
            p = (W * .37 + 205 * .9, H * .43)
            dr.rays(p, 70, 900, 40, ink, 4 + b, 26)
            dr.flat((W * .76, H * .47), (W * .76 + .1, H * .47), 330 + 16, inv)
            dr.flat((W * .76, H * .47), (W * .76 + .1, H * .47), 330, ink)
            q = Draw(dr.cam)
            flick(q, (W * .37 + 10, H * .47), 205, 1)
            for it in q.items:                                 # el de iki renge iner
                it.x24 = bytes(inv if it.x24[:3] == bytes(OUT) else ink) + b"\xff"
            dr.items += q.items
            out.append(make(dr.items, K_ if inv == BLACK else W_))
            continue
        kick = (0, 0)
        for e, a in ((DROP + 7, 9), (J1, 2), (J2, 3), (J3, 4)):
            q = shake(since(e) - 1, a)
            kick = (kick[0] + q[0], kick[1] + q[1])
        q = shake(b - 4, 16, 12)
        cam = Cam((0, -122), 1.3, kick=(kick[0] + q[0], kick[1] + q[1]))
        RK, RV = K.pose(t), V.pose(t)
        dr = Draw(cam)
        front = cam.scr((RV["hip"][0], 0, 0))[0]
        city(dr, gone=(lambda X: .5 * smooth(0, 5, b - 10) if 500 < X < 700 else 0) if b >= 4 else None)
        yer(dr)
        title(dr, "HERO FOR FUN", i - 57, 40)
        for q in range(5):                                     # inis: toz + catlak
            if 0 <= since(DROP + 7) - q < 11 and q < 2:
                puff(dr, (95 + (q * 2 - 1) * 26, 4), since(DROP + 7) - q, 30, 5 + q, 5, q * 2 - 1)
        if t >= DROP + 7:
            r = random.Random(2)
            for q in range(7):
                a = -1.2 + .4 * q
                L = r.uniform(18, 46) * min(1, (since(DROP + 7) + 1) / 3)
                dr.seg((95 + 12 * q - 36, 10, 0), (95 + 12 * q - 36 + L * a * .7, 10 + L * .45, 0), 4, (0x8A, 0x8A, 0x90), wb=1, parts=3)
        on = t < BAG0 + 10
        if not on:
            bag(dr, (BX, -43))
        if b >= 4:                                             # fiskenin actigi hava yolu
            e = b - 4
            for q in range(13):
                y = -178 + (q - 6) * 13
                if e < 9:
                    x0 = KX + 140 + 150 * e * (.6 + .06 * (q * 5 % 7))
                    dr.needle(cam.scr((x0, y, 0)), cam.scr((x0 + 260 - 14 * e, y * (1 + .02 * e), 0)), (9, 4, 6)[q % 3] * (1 - e / 10), (OUT, GREY, GLOVE)[q % 3], 7, 1, .7)
            for q in range(5):
                puff(dr, (120 + 80 * q, 6), e - q * .8, 34, 20 + q, 5, 1)
        for q in range(6):                                     # uzaktaki binaya carpma
            puff(dr, (205 + 18 * q, -130 + 24 * (q % 3)), b - 13 - q * .7, 34, 40 + q, 5, 0, (0xDC, 0xDE, 0xE2), 15)
        dr.foe(RV)
        if on:
            h = RK["hr"]
            bag(dr, (h[0], h[1] + 3), .07 * math.sin(t * .7) if t < 38 else 0)
        prev = [K.pose(max(0, t - q)) for q in (1.5, 1.0, .5)]
        for e, lb, w in ((J1, "hl", 15), (J2, "hr", 17), (J3, "hl", 17)):
            if -1.6 <= t - e <= 0 and since(e) <= 0:
                dr.tail([p[lb] for p in prev] + [RK[lb]], w, mix(GLOVE, BLACK, .25 if lb == "hl" else 0), 3)
        dr.hero(RK, C.at(t))
        for e, lb, s, d in ((J1, "hl", 44, 0), (J2, "hr", 58, 0), (J3, "hl", 62, .3)):
            dr.burst(K.pose(e)[lb], since(e), s, e, GLOVE, d=d)
        out.append(make(dr.items))
    return out
