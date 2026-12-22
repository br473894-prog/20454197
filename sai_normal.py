"""Saitama 2: NORMAL PUNCH. Rakibin butun vuruslarina kipirdamaz; sonra siradan tek bir yumruk atar ve ufku siler."""
import math

from sai_motor import *  # noqa: F401,F403

H1, H2, H3, CU, BACK, WIND, FRONT, P, END = 14, 22, 33, 39, 58, 72, 88, 101, 188
KX = -100


def scene():
    K = Fig(SUIT, x=KX, h=97, lean=2, chest=6, neck=3, rh=(8, -71, 0), rf=(KX - 14, 0, 0), lf=(KX + 14, 0, 0))
    V = Fig(BLACK, x=120, h=90, yaw=180, lean=9, chest=8, neck=2, rf=(146, 0, 0), lf=(94, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4))
    k, v = K.k, V.k
    # ---- rakip: sag yumruk, sol karin, kafaya tekme
    v(3, x=118, h=84, lean=3)
    V.step("lf", 3, 9, 6, lift=9)
    V.step("rf", 7, 13, 84, lift=7)
    v(9, x=68, h=84, lean=2, chest=0, tw=-30, rh=(-26, -10, 0))
    v(H1, x=42, h=88, lean=17, chest=12, neck=-14, tw=34, lh=(6, -44, 0))
    v(H1, "hit", rh=(77, 6, 0))
    v(H1 + 2, rh=(75, 5, 0))
    v(H2 - 4, x=46, h=80, lean=10, chest=2, neck=-6, tw=-30, rh=(16, -36, 0), lh=(-22, -46, 0))
    v(H2, x=36, h=78, lean=22, chest=10, neck=-14, tw=30)
    v(H2, "hit", lh=(66, -28, 0))
    v(H2 + 2, lh=(64, -27, 0))
    v(H2 + 6, x=34, h=92, lean=2, chest=0, neck=0, tw=0, rh=(18, -40, 0), lh=(20, -44, 0))
    v(H3 - 7, rf=(84, 0, 0))
    v(H3 - 4, rf=(38, -70, 0))
    v(H3 - 2, h=95, x=28, lean=-10, chest=-4, neck=8, rf=(10, -108, 0))
    v(H3, x=24, h=95, lean=-26, chest=-10, neck=14, rh=(-36, -44, 0), lh=(26, -46, 0))
    v(H3, "hit", rf=(-62, -160, 0))
    V.hold(H3, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf")
    V.touch(H1, H1 + 2, "rh", lambda t: face_pt(K, 1, t))
    V.touch(H2, H2 + 2.5, "lh", lambda t: belly_pt(K, 1, t))
    V.touch(H3, CU + 2, "rf", lambda t: face_pt(K, 1, t, 26, 2), 3)
    # ---- geri sicrar, gard alir
    V.hold(BACK - 3, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    v(BACK, h=82, x=26, lean=2, chest=4, neck=0, rh=(24, -30, 0), lh=(30, -26, 0), rf=(58, -30, 0))
    v(BACK + 3, h=104, x=50)
    v(BACK + 3, lf=(26, -26, 0), rf=(80, -24, 0))
    v(BACK + 8, h=78, x=71, lean=16, chest=10, lf=(45, 0, 0), rf=(101, 0, 0))
    v(BACK + 14, h=88, x=71, lean=10, chest=9, neck=2, rh=(32, 4, 4), lh=(42, 8, -4))
    # ---- Saitama: vuruslarda kipirdamaz, yalniz basi bir tik oynar
    for t_, n in ((H1, -2), (H2, 2), (H3, -3)):
        k(t_, neck=3)
        k(t_ + 2, neck=n)
        k(t_ + 7, neck=3)
    # ---- gelisiguzel gerilme
    K.hold(WIND - 8, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    k(WIND - 8, tw=0)
    K.step("lf", WIND - 4, WIND + 4, KX + 62, lift=7)
    k(WIND + 5, x=KX + 16, h=90, lean=-2, chest=-3, neck=5, tw=-26, rh=(-40, -12, 14), lh=(34, -30, 0))
    k(FRONT, x=KX + 16, h=89, lean=-3, chest=-5, neck=6, tw=-30, rh=(-46, -8, 16), lh=(36, -26, 0))
    k(P - 5, x=KX + 18, h=88, lean=-4, chest=-6, neck=7, tw=-32, rh=(-48, -7, 16))
    k(P, x=KX + 42, h=86, lean=15, chest=11, neck=-11, tw=32, lh=(4, -56, 0))
    k(P, "hit", rh=(78, 4, 0))
    K.hold(P - 6, "rf")
    K.step("rf", P - 3, P + 1, KX + 2, lift=5)
    K.touch(P, P + 1, "rh", lambda t: add(V.pose(t)["chest"], (-12, 4, 0)), 2)
    k(P + 40, x=KX + 42, h=86, lean=15, chest=11, neck=-11, tw=32, rh=(77, 3, 0), lh=(4, -56, 0))
    # ---- kolunu indirir, eldivenine bakar
    k(P + 50, x=KX + 40, h=95, lean=4, chest=6, neck=0, tw=0, rh=(44, -16, 0), lh=(4, -72, 0))
    K.hold(P + 44, "rf")
    K.step("rf", P + 45, P + 53, KX + 26, lift=6)
    k(P + 58, x=KX + 42, h=97, lean=2, chest=8, neck=16, rh=(34, 0, 0))
    k(P + 74, rh=(34, 0, 0), neck=16, chest=8)
    k(P + 85, rh=(30, -20, 0), neck=20, chest=10)
    # ---- rakip ucar
    v(P, pitch=0, air=0, ra=(-4, -86, 0), la=(20, -82, 0), x=71, lean=10, chest=9, neck=2)
    V.hold(P, "rf", "lf", "h", "rh", "lh")
    v(P + .5, air=1)
    v(P + 2, x=160, h=112, lean=30, chest=22, neck=20, rh=(72, 6, 0), lh=(70, -10, 0), ra=(56, -64, 0), la=(66, -50, 0))
    v(P + 12, "l", x=1900, h=190, pitch=-520)
    return K, V


def press(dr, a):
    """Yanaga dayanmis ayak: yuz hic oynamaz, yalniz gozler ayaga kayar."""
    lk = 15 * smooth(8, 12, a)
    c = (W * .37, H * .5)
    face(dr, c, .98, (lk, -2 * smooth(8, 12, a)))
    p = (c[0] + 212, c[1] + 22)
    for q in range(4):                                         # ezilen yanagin kivrimlari
        y = c[1] - 40 + 30 * q
        dr.needle((p[0] - 44 - 5 * (q % 2), y - 10), (p[0] - 34, y + 16), 7, OUT, 5, 1.5, .5)
    dr.flat(p, (W + 160, H * .5 - 74), 128 + 9, WHITE)
    dr.flat(p, (W + 160, H * .5 - 74), 128, BLACK)


def frames():
    K, V = scene()

    def wind(t):
        if P <= t < P + 26:
            return (-34 * math.exp(-(t - P) / 10), -7 * math.exp(-(t - P) / 10), 0)
        return (0, 0, 0)
    C = Cape(K, END, wind)
    tl = Timeline(END)
    for t, n in ((H1 + 1, 1), (H2 + 1, 1), (H3 + 1, 2), (P, 5)):
        tl.stop(t, n)
    tl.slow(P - 5, P, 2)
    T = tl.build()
    I = {n: tl.idx(n) for n in (H1, H2, H3, CU, BACK, WIND, FRONT, P)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        b = since(P)
        if CU <= t < BACK - 2:
            dr = Draw(Cam((0, 0)))
            press(dr, since(CU))
            out.append(make(dr.items, YEL))
            continue
        if FRONT <= t < P:                                     # ---- karsidan, yumruk kameraya gelir
            R = K.pose(t, 1)
            u = since(FRONT) / (I[P] - I[FRONT])
            dr = Draw(Cam((K.v("x", t) + 10, -138, 0), 1.75 + .2 * u, 62, -10, 250, 4))
            if t > P - 4:
                c = dr.cam.scr(R["hr"])
                dr.rays(c, 210, 900, 34, OUT, i, 9)
            dr.hero(R, C.at(t), 4)
            out.append(make(dr.items, YEL))
            continue
        if 0 <= b < 5:                                         # ---- darbe: kamera sabit
            cam = Cam((10, -138), 1.5)
            p = K.pose(P)["hr"]

            def draw(dr):
                if b in (1, 3):
                    q = cam.scr(p)
                    for m in range(15):
                        y = (m - 7) * 30
                        dr.needle((q[0] - 30 + 9 * abs(m - 7), q[1] + y * .3), (W + 300, q[1] + y * 1.5), (46, 14, 30, 9)[(m + b) % 4], dr.mono[0], 10, 1, .55)
                dr.foe(V.pose(P))
                dr.hero(K.pose(P), C.at(P))
            out.append(impact(cam, b, p, draw, 5, 110 if b != 3 else 700))
            continue
        RK, RV = K.pose(t), V.pose(t)
        if 0 <= b and t < P + 40:                              # ---- genis: hava duvari ufka kosar
            a = b - 5
            cam = Cam((330, -205), .66, kick=shake(a, 24, 16))
            dr = Draw(cam)
            fx = cam.scr((K.v("x", t) + 90 + 120 * a, 0, 0))[0]
            city(dr, gone=lambda X: .93 * smooth(0, 7, (fx - X) / 50))
            yer(dr)
            for q in range(9):                                 # yikilan sehrin tozu
                X = 120 + 105 * q
                puff(dr, (X, -20 - 30 * (q % 3)), a - (X - 40) / 120, 70, 60 + q, 6, 1, (0xDC, 0xDE, 0xE2), 19)
            for m, (d, w, h, c) in enumerate(((0, 34, 230, OUT), (2.5, 16, 200, GREY), (4, 24, 250, GLOVE), (7, 12, 180, OUT))):
                e = a - d
                if 0 <= e < 16:
                    from kj_awaken import wave
                    wave(dr, K.v("x", P) + 110 + 112 * e, -130, h * (.35 + .65 * min(1, e / 4)), w * math.exp(-e / 9), c, .34, m)
            blast(dr, K.v("x", P) + 90, -140, a, 170, 1.5, 14, 23, 3)
            for q in range(10):                                # yer boyunca kalkan toz
                puff(dr, (30 + 95 * q, 4), a - q * .75, 42, 30 + q, 5, 1)
            for q in range(16):                                # yerde kalan izler
                x = 40 + 62 * q
                if a * 120 > x:
                    dr.seg((x, 14 + 3 * (q % 2), 0), (x + 40 + 11 * (q % 3), 14 + 3 * (q % 2), 0), 3, (0x9A, 0x9A, 0xA0), wb=1, parts=2)
            if a < 8:
                dr.foe(RV)
            dr.hero(RK, C.at(t), 2.6)
            out.append(make(dr.items))
            continue
        kick = (0, 0)
        for e, a in ((H1, 3), (H2, 3), (H3, 5)):
            q = shake(since(e) - 1, a)
            kick = (kick[0] + q[0], kick[1] + q[1])
        late = t >= P + 40
        cam = Cam((-20, -122), 1.36, kick=kick) if not late else Cam((-20, -132), 1.5)
        dr = Draw(cam)
        city(dr, gone=(lambda X: .93 if X > 250 else 0) if late else None)
        yer(dr)
        title(dr, "NORMAL PUNCH", i - 2, 32)
        if not late:
            dr.foe(RV)
        dr.hero(RK, C.at(t))
        if not late:
            for e, lb in ((H1, "hr"), (H2, "hl"), (H3, "fr")):
                dr.burst(V.pose(e)[lb], since(e), 44, e, GREY)
            if 0 <= t - BACK - 8 < 9:
                puff(dr, (88, 4), t - BACK - 8, 20, 3, 4, 1)
        out.append(make(dr.items))
    return out
