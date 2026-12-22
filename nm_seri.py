"""Naoya vs MKR 2: Naoya'nin kare serisi (dort vurus, dort ayri yer), dokunus -> cam kare. 3B: cam kagit gibi ince; geri sayim bitince tekme."""
from nm import *  # noqa: F401,F403

R1, R2, R3, R4, T_ = 28, 41, 55, 69, 82
D0, D1 = T_ + 9, T_ + 53
KICK = T_ + 60
L, END = KICK + 24, KICK + 86


def scene():
    K = mkr(0, yaw=180, h=58, lean=50, chest=26, neck=-46, rh=(20, -72, 0), lh=(-40, 6, 0), rf=(30, 0, 0), lf=(-36, 0, 0))
    N = nao(-418, yaw=0, neck=-4, rf=(-392, 0, 0), lf=(-444, 0, 0))
    k, n = K.k, N.k
    # ================================================= MKR dogrulur, gard alir
    K.touch(0, 5, "rh", lambda t: (-66, 1, 0), 3)
    K.hold(5, *POZ)
    k(15, h=90, lean=10, chest=13, neck=-10, rh=(22, -40, 0), lh=(36, -28, 0), x=0)
    K.hold(R1, *POZ)
    # 1: yuze avuc
    k(R1 + 2, x=16, lean=-10, chest=-8, neck=-34, rh=(16, -50, 0), lh=(30, -40, 0))
    K.step("rf", R1 + 1, R1 + 6, 54, lift=7)
    k(R1 + 7, x=20, lean=2, chest=4, neck=-6, h=90, rh=(24, -34, 0), lh=(38, -20, 0))
    K.hold(R2 - 1, *POZ)
    # 2: sirttan tekme, gogsu one firlar
    k(R2 + 2, x=0, lean=-14, chest=-20, neck=-30, rh=(-30, 30, 0), lh=(-24, 40, 0), h=92)
    K.step("lf", R2 + 1, R2 + 6, -66, lift=9)
    k(R2 + 7, x=-22, lean=22, chest=14, neck=-14, h=86, rh=(20, -40, 0), lh=(40, -20, 0))
    K.step("rf", R2 + 5, R2 + 11, 18, lift=7)
    K.hold(R3 - 1, *POZ)
    # 3: tepeden topuk, coker
    k(R3 + 2, h=58, lean=34, chest=30, neck=42, x=-26, rh=(16, -66, 0), lh=(30, -60, 0))
    k(R3 + 6, h=64, lean=30, chest=24, neck=30)
    K.hold(R4 - 1, *POZ, "air", "pitch")
    # 4: alttan tekme, havada cirpinir
    k(R4, air=0, ra=(-16, -58, 0), la=(18, -56, 0))
    k(R4 + .5, air=1)
    yay(K, R4, T_, -6, 178, 192)
    k(R4 + 2, lean=-8, chest=-18, neck=-36, pitch=-6, rh=(30, 50, 0), lh=(-30, 56, 0), ra=(20, -92, 0), la=(-12, -94, 0))
    k(T_ - 4, rh=(48, 40, 0), lh=(-46, 30, 0), ra=(54, -56, 0), la=(-36, -78, 0), lean=-4, chest=-12, neck=-20, pitch=2)
    k(T_, rh=(54, 50, 0), lh=(-52, 46, 0), ra=(48, -44, 0), la=(-48, -66, 0), lean=4, chest=-10, neck=-12, pitch=4)
    K.hold(KICK, *POZ, "air", "pitch", "ra", "la")
    # ================================================= cam kirilir, MKR ucar
    yay(K, KICK, L, 470, 12, 250)
    k(KICK + 4, lean=16, chest=20, neck=24, rh=(56, 20, 0), lh=(60, 4, 0), ra=(50, -70, 0), la=(62, -58, 0))
    k(KICK + 12, pitch=-60, lean=-6, chest=-12, neck=-20, rh=(20, 60, 0), lh=(40, 44, 0), ra=(10, -92, 0), la=(30, -82, 0))
    dus(K, L, 470, 70)
    # ================================================= NAOYA
    N.hold(10, *POZ)
    n(17, h=72, lean=34, chest=16, neck=-28, rh=(-40, -34, 0), lh=(-30, -50, 0))
    N.hold(19, *POZ)
    for t, x in ((21, -330), (23, -210), (25, -100)):
        n(t, "l", x=x, rf=(x + 30, 0, 0), lf=(x - 56, 0, 0))
    atla(N, 19, 25, 2)
    n(23, h=74, lean=34, chest=14, neck=-26)
    n(25, h=84, lean=2, chest=0, neck=0, rh=(-32, -24, 0), lh=(34, -30, 0))
    n(R1, x=-92, h=90, lean=14, chest=8, neck=-10, lh=(-14, -46, 0))
    n(R1, "hit", rh=(76, 6, 0))
    n(R1 + 4, rh=(72, 0, 0), x=-90, h=90, lean=13)
    # sag yanina gecer
    N.hold(R1 + 4, "rf", "lf", "yaw", "air")
    for t, x in ((R1 + 6, 0), (R1 + 8, 118)):
        n(t, "l", x=x, rf=(x - 40, 0, 0), lf=(x + 30, 0, 0))
    atla(N, R1 + 4, R1 + 8, 2)
    n(R1 + 6, h=66, lean=26, chest=16, neck=-16, rh=(-20, -50, 0), lh=(26, -46, 0), yaw=0)
    n(R1 + 7.9, yaw=0)
    n(R1 + 8, yaw=180, h=88, lean=0, chest=2, neck=0, rh=(16, -44, 0), lh=(26, -34, 0), rf=(150, 0, 0), lf=(96, 0, 0))
    N.hold(R1 + 8, "x")
    n(R2 - 2.5, rf=(108, -60, 0))
    n(R2, x=112, h=97, lean=-24, chest=-8, neck=16, rh=(-30, -40, 0), lh=(34, -40, 0))
    n(R2, "hit", rf=(38, -122, 0))
    n(R2 + 4, rf=(40, -118, 0), x=112, h=97, lean=-22)
    # tepesine cikar
    N.hold(R2 + 4, "air", "pitch", "lf", *POZ[:5])
    n(R2 + 5, air=1, ra=(40, -70, 0), la=(-6, -92, 0))
    for t, x, h in ((R2 + 6, 92, 180), (R2 + 8, 52, 262), (R2 + 10, 26, 292)):
        n(t, "l", x=x, h=h)
    atla(N, R2 + 4, R2 + 10, 2)
    n(R2 + 6, lean=20, chest=16, neck=0, ra=(20, -66, 0), la=(34, -54, 0), rh=(26, -48, 0), lh=(30, -44, 0))
    n(R2 + 10, lean=-14, chest=-10, neck=14, ra=(60, 66, 0), la=(4, -70, 0), rh=(-30, -30, 0), lh=(-20, -50, 0))
    n(R3 - 2, "l", x=18, h=278)
    n(R3 - 2, ra=(56, 72, 0))
    n(R3, "l", x=8, h=242)
    n(R3, lean=18, chest=12, neck=4)
    n(R3, "hit", ra=(50, -84, 0))
    n(R3 + 3, ra=(44, -88, 0))
    yay(N, R3 + 3, R3 + 9, -104, 66, 284)
    atla(N, R3 + 3, R3 + 9, 2)
    n(R3 + 7, ra=(-10, -66, 0), la=(24, -62, 0), lean=20, chest=14, neck=-10, rh=(-30, -30, 0), lh=(20, -50, 0))
    N.hold(R3 + 4, "yaw")
    n(R3 + 8, yaw=0)
    n(R3 + 9, air=1, rf=(-146, 0, 0), lf=(-84, 0, 0))
    n(R3 + 9.01, air=0)
    n(R3 + 10, h=56, lean=34, chest=18, neck=-22)
    # alttan tekme
    n(R4 - 3, h=54, x=-104, lean=18, chest=10, neck=-14, rf=(-150, -8, 0))
    n(R4, h=78, x=-92, lean=-34, chest=-10, neck=20, rh=(-40, -40, 0), lh=(20, -60, 0))
    n(R4, "hit", rf=(-46, -124, 0))
    n(R4 + 3, rf=(-52, -138, 0), h=84)
    n(R4 + 8, rf=(-124, -10, 0), h=92, lean=-4, chest=2, neck=-6, x=-96, rh=(-10, -50, 0), lh=(16, -60, 0))
    n(R4 + 9, rf=(-128, 0, 0))
    # dokunur
    n(T_ - 2, rh=(-6, -40, 0))
    n(T_, h=96, lean=8, chest=4, neck=-8, x=-92)
    n(T_, "hit", rh=(66, 26, 0))
    N.hold(T_ + 12, *POZ)
    # ---- 3B: elini ceker, belinde; sonra gerilir
    n(T_ + 19, x=-104, **NAO)
    n(T_ + 26, neck=14)
    n(T_ + 33, neck=-2, lean=4)
    N.hold(D1 - 16, *POZ)
    N.step("rf", D1 - 14, D1 - 7, -168, lift=7)
    n(D1 - 5, x=-124, h=84, lean=-4, chest=-8, neck=8, rh=(-24, -46, 0), lh=(32, -34, 0))
    n(KICK - 4, x=-126, h=82, lean=-8, chest=-10, neck=12)
    N.hold(KICK - 4, "rf", "lf")
    n(KICK - 2, rf=(-116, -58, 0), x=-116, h=94)
    n(KICK, x=-104, h=96, lean=-30, chest=-8, neck=22, rh=(-40, -34, 0), lh=(24, -56, 0))
    n(KICK, "hit", rf=(-14, -128, 0))
    n(KICK + 5, rf=(-12, -126, 0), lean=-28, x=-103)
    n(KICK + 12, rf=(-94, -30, 0), lean=-4, chest=2, neck=0, x=-108, rh=(-10, -56, 0), lh=(10, -64, 0))
    n(KICK + 16, rf=(-132, 0, 0), h=97, lean=0, chest=4, neck=0)
    # ---- ellerini cirpar, arkasini doner, gider
    N.hold(KICK + 26, *POZ, "yaw")
    for q, (a, b) in enumerate((((40, -14), (36, 6)), ((38, 4), (38, -12)), ((40, -14), (36, 6)))):
        n(KICK + 32 + 5 * q, rh=(a[0], a[1], 0), lh=(b[0], b[1], 0), chest=8, neck=10)
    n(KICK + 50, rh=(4, -72, 0), lh=(2, -73, 0), chest=4, neck=2)
    N.hold(KICK + 50, "yaw", "x", "rf", "lf")
    n(KICK + 58, yaw=180)
    walk(N, KICK + 60, -108, 4, 34, 8, "rf", -1)
    N.touch(R1, R1 + 2, "rh", lambda t: face_pt(K, -1, min(t, R1 + 1)), 2)
    N.touch(R2, R2 + 2, "rf", lambda t: add(K.pose(min(t, R2 + 1))["belly"], (16, -14, 0)), 2)
    N.touch(R3, R3 + .5, "rf", lambda t: add(K.pose(min(t, R3 + 1))["head"], (4, -26, 0)), 2)
    N.touch(R4, R4 + 1, "rf", lambda t: add(K.pose(R4)["head"], (-16, 18, 0)), 2)
    return K, N


def frames():
    K, N = scene()
    C = Cam_(K.pose(T_), 24)
    KY = N.pose(T_)["hr"][1]
    kol = lambda t: (C.c[0] - C.w, KY, 0)
    N.touch(T_, T_ + 12, "rh", lambda t: add(kol(t), (-6, 0, 0)), 4)
    N.touch(KICK, KICK + 4, "rf", lambda t: (C.c[0] - C.w - 8, C.c[1] + 14, 0), 3)
    P = (C.c[0] - C.w, C.c[1] + 14)
    KR = Kirik(C, P, (1, -.18, 0), 30)
    say = lambda t: 24 * (1 - (t - T_) / (KICK - T_)) + .99 if t < KICK else 0

    def cam_figur(dr, t, g=1.0):
        C.arka(dr, g)
        dr.er(K, T_)
        C.on(dr, g)

    def ciz(dr, t):
        if t == KICK and not dr.mono and dr.yas < 0:            # catlayip bir an ayakta kalir
            cam_figur(dr, t)
            C.catlak(dr, P, 1.0, 4, 12)
            dr.nao(N, t)
            return
        if T_ <= t <= KICK and (dr.mono or t < KICK):
            if t < T_ + 3:                                     # kucuk 'pop'
                cam_figur(dr, t, {0: 1.1, 1: .96, 2: 1.03}[int(t - T_)])
            else:
                cam_figur(dr, t)
            if not dr.mono:
                sayac(dr, (C.c[0] + C.w + 16, C.c[1] + C.h - 22, 0), say(t))
            dr.nao(N, t)
            return
        s = bzaman(N, t)
        if R1 + 4 <= t < R1 + 8 or R2 <= t < R3 - 1:           # Naoya arkasindan gecer
            dr.nao(N, s)
            dr.er(K, t)
        else:
            dr.er(K, t)
            dr.nao(N, s)

    def kes(t, i, tl):
        """3B: kamera Naoya'nin sirtina doner; cam yandan bir cizgi kadar ince."""
        if not D0 <= t < D1:
            return None
        a = (t - D0) / (D1 - D0)
        az = -84 * smooth(0, .42, a) + 62 * smooth(.62, 1, a)
        cam = Cam(ara(a, [(0, (-30, -148, 0)), (.42, (-40, -158, 0)), (1, (-30, -146, 0))]), 1.12 + .1 * smooth(0, .42, a) - .1 * smooth(.62, 1, a), az, 5 * smooth(0, .4, a), 900)
        dr = Ciz(cam)

        def pane():
            C.arka(dr)
            dr.ince = max(.16, abs(dot((0, 0, 1), cam.n)))
            dr.er(K, T_)
            dr.ince = 1.0
            C.on(dr)
        for _, f in sorted(((cam.view((*C.c, 0))[2], pane), (cam.view(N.pose(t)["hip"])[2] - 40, lambda: dr.naoya(N.pose(t, 1), N.pose(t - 1.4, 1)))), key=lambda q: -q[0]):
            f()
        q = cam.scr((C.c[0] + C.w + 16, C.c[1] + C.h - 22, 0))           # sayi Naoya'nin arkasinda kalmasin
        text(dr, str(int(say(t))).rjust(2, "0"), max(q[0], cam.scr(N.pose(t)["hip"])[0] + 74), q[1], 22, BLACK, w=4.2)
        return make(dr.items)

    def once(dr, t, i, tl):
        atlama_izi(dr, N, t)
        a = dr.yas = i - tl.idx(KICK) - 6
        if a >= 0:
            KR.ciz(dr, a, sec=lambda f: f < .5)

    def ek(dr, t, i, tl):
        a = i - tl.idx(KICK) - 6
        if a >= 0:
            KR.ciz(dr, a, sec=lambda f: f >= .5)
        if L <= t < L + 12:
            dr.scuff(K.v("x", t) + 10, i, 4, -1, size=1.5 * (1 - (t - L) / 14))
        if KICK + 3 <= t < L - 2:
            dr.iz(K.v("x", t) - 80, -K.v("h", t) - 6, 130, 4, i // 2, 1, 5)
    cam = lambda t: ara(t, [(12, (-223, -138, 1.02)), (R1 - 2, (-40, -140, 1.12)), (R2 + 4, (0, -146, 1.12)), (R3 - 2, (0, -196, .98)), (R3 + 9, (-10, -140, 1.1)), (T_, (-30, -148, 1.12)),
                            (KICK, (-30, -140, 1.12)), (L - 2, (232, -142, .98)), (KICK + 44, (232, -142, .98)), (END, (190, -142, .98))])
    return sahne2(END, "", cam, ciz, [(R1, 2), (R2, 2), (R3, 2), (R4, 2), (T_, 2), (KICK, 7)], [(KICK, 4)], ek=ek, once=once, kes=kes,
                  hits=[(R1, lambda t: face_pt(K, -1, R1), 48, None, 5), (R2, lambda t: add(K.pose(R2)["belly"], (16, -14, 0)), 50, None, 5),
                        (R3, lambda t: add(K.pose(R3)["head"], (4, -24, 0)), 54, -math.pi / 2, 7), (R4, lambda t: add(K.pose(R4)["head"], (-14, 18, 0)), 54, -math.pi / 2, 7),
                        (T_, lambda t: kol(t), 1, 0, 2), (KICK, lambda t: (*P, 0), 96, 0, 15), (L, lambda t: (480, 4, 0), 1, 0, 9)])
