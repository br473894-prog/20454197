"""Naoya vs MKR 3: MKR kalas gibi dikilir. Ikinci cam: basi camin ICINDE doner, kolu disari cikip Naoya'yi yakalar. Kafa, karin, cene, iki yana savurma, firlatma."""
from nm import *  # noqa: F401,F403

RISE, SES, T_ = 12, 40, 74
HEAD = T_ + 26
BR = HEAD + 15
HB, G_, U_, AN, S1, S2, TH, L = BR + 13, BR + 29, BR + 44, BR + 57, BR + 66, BR + 83, BR + 98, BR + 116
END = L + 28
KX = -95                                                       # MKR'nin durdugu yer


def scene():
    K = mkr(0, yaw=180, h=10, pitch=-90, lean=2, chest=3, neck=18, rh=(6, 73, 0), lh=(10, -74, 0), ra=(8, -98, 0), la=(26, -84, 0), air=1)
    N = nao(-300, yaw=180)
    k, n = K.k, N.k
    # ================================================= kalas gibi dikilir (topuklar yerinde)
    K.hold(RISE - 8, "rh", "lh", "ra", "la", "neck", "lean", "chest")
    k(RISE - 4, rh=(66, 6, 0))
    k(RISE, rh=(3, -77, 0), lh=(3, -77, 0), ra=(4, -98, 0), la=(-4, -98, 0), neck=2, chest=2, lean=0)
    P = [(0, -90), (4, -89), (8, -80), (12, -62), (16, -36), (19, -12), (21, 2), (23, 7), (26, 4), (30, 0)]
    for q in range(31):
        p = next(a[1] + (b[1] - a[1]) * (q - a[0]) / (b[0] - a[0]) for a, b in zip(P, P[1:]) if a[0] <= q <= b[0])
        c, s_ = math.cos(math.radians(p)), math.sin(math.radians(p))
        k(RISE + q, "l", pitch=p, x=KX - s_ * 98 + (0 if q else 0), h=max(10, 98 * c))
    k(RISE + 19, neck=2, chest=2)
    k(RISE + 25, neck=36, chest=9)                             # basi one duser
    k(RISE + 30, neck=32)
    k(RISE + 30, air=1, rf=(KX + 4, 0, 0), lf=(KX - 4, 0, 0))
    k(RISE + 30.01, air=0)
    K.hold(RISE + 30, *POZ, "yaw")
    # ---- camin icinde yalniz basi doner
    K.hold(HEAD, *POZ)
    k(HEAD + 5, neck=-12)
    K.hold(BR - 2, *POZ)
    k(BR, x=KX - 22, h=92, lean=16, chest=10, neck=-14)
    k(BR, "hit", rh=(76, -4, 0))
    K.step("lf", BR + 1, BR + 6, KX - 46, lift=9)
    # ---- kafa
    k(HB - 5, x=KX - 28, lean=-10, chest=-10, neck=-20, rh=(64, -8, 0), lh=(-16, -52, 0), h=93)
    k(HB, x=KX - 30, h=90, lean=26, chest=18)
    k(HB, "hit", neck=20)
    k(HB + 3, neck=16, lean=25)
    k(HB + 7, x=KX - 30, h=90, lean=6, chest=8, neck=-4, rh=(22, -46, 0), lh=(-28, -40, 0))
    # ---- karin
    K.step("lf", G_ - 6, G_ - 1, KX - 140, lift=8)
    K.step("rf", G_ - 3, G_ + 2, KX - 52, lift=5)
    k(G_ - 4, x=KX - 62, h=70, lean=14, chest=8, neck=-6, lh=(-34, -46, 0))
    k(G_, x=KX - 98, h=64, lean=30, chest=12, neck=-18, rh=(-10, -50, 0))
    k(G_, "hit", lh=(64, -16, 0))
    k(G_ + 5, lh=(64, -2, 0), x=KX - 100, h=68)
    # ---- cene
    k(U_ - 4, x=KX - 100, h=66, lean=28, chest=18, neck=-18, rh=(-26, -58, 0), lh=(24, -44, 0))
    k(U_, x=KX - 104, h=97, lean=-4, chest=-6, neck=-8, lh=(-14, -56, 0))
    k(U_, "hit", rh=(40, 62, 0))
    k(U_ + 4, rh=(24, 72, 0), h=98, lean=-6)
    K.step("rf", U_ + 2, U_ + 7, KX - 86, lift=5)
    k(AN - 5, x=KX - 112, h=90, lean=2, chest=0, neck=-28, rh=(26, 40, 0), lh=(20, 30, 0))
    k(AN, h=98, lean=-2, chest=-4, neck=-26)
    # ---- iki yana savurur
    X = KX - 112
    k(S1 - 5, h=96, lean=-6, chest=-6, neck=-10, x=X)
    K.hold(S1 - 5, "yaw", "rf", "lf")
    k(S1 - 1, yaw=0)
    K.step("rf", S1 - 5, S1 - 1, X - 34, lift=6)
    K.step("lf", S1 - 4, S1, X + 44, lift=6)
    k(S1, h=64, lean=44, chest=24, neck=-16, x=X + 14)
    k(S1 + 4, h=66)
    k(S2 - 6, h=95, lean=0, chest=-4, neck=-6, x=X + 4)
    K.hold(S2 - 6, "yaw", "rf", "lf")
    k(S2 - 1, yaw=180)
    K.step("lf", S2 - 5, S2, X - 46, lift=6)
    K.step("rf", S2 - 6, S2 - 1, X + 34, lift=6)
    k(S2, h=64, lean=44, chest=24, neck=-16, x=X - 14)
    k(S2 + 4, h=66)
    k(TH - 7, h=92, lean=0, chest=-6, neck=-4, x=X - 4)
    K.hold(TH - 6, "yaw", "rf", "lf")
    k(TH - 1, yaw=0)
    K.step("rf", TH - 6, TH - 1, X - 30, lift=6)
    K.step("lf", TH - 4, TH, X + 54, lift=8)
    k(TH, h=84, lean=26, chest=16, neck=-16, x=X + 20)
    k(TH + 5, h=80, lean=34, x=X + 24, rh=(56, -30, 0), lh=(48, -40, 0), neck=-24)
    k(TH + 18, h=93, lean=8, chest=13, neck=-9, x=X + 14, rh=(12, -62, 0), lh=(18, -60, 0))
    # ================================================= NAOYA
    walk(N, 0, -300, 4, 30, 9, "rf", -1)
    N.hold(SES, *POZ, "yaw")
    n(SES + 5, neck=-8, chest=1)                               # durur, basi kalkar
    N.step("rf", SES + 9, SES + 15, -432, lift=5)
    N.step("lf", SES + 13, SES + 18, -404, lift=4)
    N.hold(SES + 8, "yaw")
    n(SES + 16, yaw=0, x=-418)
    n(SES + 17, neck=2, chest=4, rh=(8, -50, 0))
    n(SES + 23, neck=22, chest=9, lean=4)                      # "yine mi" diye ic ceker
    N.hold(T_ - 10, *POZ)
    n(T_ - 7, h=78, lean=28, chest=12, neck=-18, rh=(-34, -40, 0), lh=(-20, -60, 0))
    for t, x in ((T_ - 5, -320), (T_ - 3, KX - 110)):
        n(t, "l", x=x, rf=(x - 44, 0, 0), lf=(x + 26, 0, 0))
    N.hold(T_ - 7, "x", "rf", "lf")
    atla(N, T_ - 7, T_ - 3, 2)
    n(T_, h=96, lean=2, chest=2, neck=-2, x=KX - 104, lh=(4, -73, 0))
    n(T_, "hit", rh=(66, 2, 0))
    N.hold(T_ + 7, *POZ)
    n(T_ + 13, **NAO)
    N.hold(T_ + 13, "x")
    # gerilir: tekme bacagi arkada, kollar acik
    N.step("rf", T_ + 14, T_ + 20, KX - 168, lift=7)
    n(T_ + 22, x=KX - 130, h=86, lean=-6, chest=-8, neck=10, rh=(-26, -40, 0), lh=(36, -30, 0))
    N.hold(HEAD + 2, *POZ)
    n(HEAD + 6, neck=-2, lean=-2)                              # basi ona dondu: donup kalir
    N.hold(BR - 1, *POZ)
    n(BR + 2, x=KX - 122, lean=-10, chest=-6, neck=-16, rh=(20, 20, 0), lh=(34, 8, 0), h=92)
    n(HB - 5, x=KX - 140, lean=4, chest=2, neck=-14, rh=(30, 0, 0), lh=(40, -8, 0), h=95)
    N.step("rf", HB - 9, HB - 4, KX - 172, lift=6)
    N.step("lf", HB - 12, HB - 7, KX - 118, lift=5)
    n(HB - 1, x=KX - 139, lean=10, neck=-8)
    n(HB, lean=9)
    n(HB + 2, x=KX - 154, lean=-14, chest=-14, neck=-34, rh=(26, -20, 0), lh=(36, -14, 0), h=92)
    N.step("rf", HB + 1, HB + 6, KX - 218, lift=7)
    N.step("lf", HB + 6, HB + 11, KX - 166, lift=6)
    n(HB + 8, x=KX - 184, lean=0, chest=4, neck=0, h=90, rh=(20, 4, 0), lh=(30, 0, 0))
    n(G_ - 1, x=KX - 192, lean=4, chest=6, neck=4)
    N.hold(G_ - 1, "rf", "lf", "air", "pitch")
    n(G_, lean=5, chest=7, neck=4, h=90, x=KX - 192)
    n(G_ + .5, air=1)
    n(G_ + .5, ra=(-20, -88, 0), la=(12, -90, 0))
    n(G_ + 2, x=KX - 200, h=124, lean=26, chest=24, neck=20, rh=(60, -20, 0), lh=(64, -32, 0), ra=(30, -84, 0), la=(46, -76, 0), pitch=10)
    n(G_ + 6, x=KX - 201, h=121)
    n(U_ - 4, x=KX - 200, h=90, lean=28, chest=24, neck=20, pitch=0, ra=(-8, -80, 0), la=(16, -78, 0), rh=(30, -50, 0), lh=(36, -46, 0))
    n(U_, h=86, lean=26, chest=22, neck=8, x=KX - 198)
    # ---- yukari ucar, ayak bilegi yakalanir
    H = lambda t: ara(t, [(AN, (X - 26, -226)), (S1 - 5, (X, -232)), (S1 - 2, (X + 70, -168)), (S1, (X + 112, -14)), (S1 + 4, (X + 112, -14)), (S2 - 7, (X + 20, -226)), (S2 - 5, (X - 10, -230)),
                          (S2 - 2, (X - 70, -168)), (S2, (X - 112, -14)), (S2 + 4, (X - 112, -14)), (TH - 6, (X - 30, -224)), (TH - 3, (X + 20, -226)), (TH, (X + 92, -160))])
    TE = lambda t: ara(t, [(AN, (96,)), (S1 - 5, (118,)), (S1 - 2, (84,)), (S1, (0,)), (S1 + 4, (2,)), (S2 - 9, (52,)), (S2 - 5, (72,)), (S2 - 2, (98,)), (S2, (180,)), (S2 + 4, (178,)),
                           (TH - 8, (128,)), (TH - 4, (112,)), (TH, (24,))])[0]

    def asili(t):
        a, h = math.radians(TE(t)), H(t)
        return dict(x=h[0] + 97 * math.cos(a), h=max(10, -h[1] + 97 * math.sin(a)), pitch=90 - TE(t))
    x0, h0 = N.v("x", U_), 86
    q1 = asili(AN)
    for q in range(1, int(AN - U_) + 1):
        u = q / (AN - U_)
        n(U_ + q, "l", x=x0 + (q1["x"] - x0) * u, h=h0 + (q1["h"] - h0) * (1 - (1 - u) ** 2), pitch=q1["pitch"] - 360 * smooth(0, 1, u) if False else -20 * math.sin(math.pi * u) + q1["pitch"] * u)
    n(U_ + 2, lean=-10, chest=-16, neck=-34, rh=(20, -60, 0), lh=(26, -56, 0), ra=(10, -94, 0), la=(-8, -95, 0))
    n(AN - 3, lean=-4, chest=-6, neck=-14, rh=(40, 40, 0), lh=(-40, 36, 0))
    n(AN - 1, ra=(4, -97, 0), la=(18, -88, 0))
    for t in range(int(AN), int(TH) + 1):
        n(t, "l", **asili(t))
    n(S1 - 3, lean=0, chest=0, neck=-8, rh=(14, 74, 0), lh=(-10, 75, 0), la=(20, -84, 0))
    n(S1 + 1, rh=(-20, 70, 0), lh=(-40, 60, 0), neck=-20, la=(-30, -84, 0))
    n(S1 + 6, rh=(-6, 74, 0), lh=(-10, 72, 0), neck=0, la=(12, -90, 0))
    n(S2 - 3, rh=(-14, 74, 0), lh=(10, 75, 0), neck=6, la=(-20, -84, 0))
    n(S2 + 1, rh=(20, 70, 0), lh=(40, 60, 0), neck=20, la=(34, -80, 0))
    n(S2 + 6, rh=(6, 74, 0), lh=(10, 72, 0), neck=4, la=(12, -90, 0))
    n(TH, rh=(10, 74, 0), lh=(-10, 74, 0), neck=0)
    # ---- firlatilir: takla atip ayaklarinin ustunde durur
    yay(N, TH, L, 292, 70, 250)
    n(TH + 9, pitch=230, ra=(34, -60, 0), la=(46, -48, 0), lean=24, chest=20, neck=10, rh=(34, -40, 0), lh=(38, -34, 0))
    n(L, pitch=360, ra=(-20, -66, 0), la=(26, -62, 0))
    n(L, air=1, rf=(262, 0, 0), lf=(318, 0, 0))
    n(L + .01, air=0)
    n(L + .02, pitch=0)
    N.hold(TH + 8, "yaw")
    n(L - 2, yaw=180)
    n(L, rf=(328, 0, 0), lf=(258, 0, 0), lean=26, chest=16, neck=-10, rh=(20, -60, 0), lh=(-40, 0, 0))
    n(L + 1, h=56, lean=44, chest=24, neck=-20)
    n(L + 12, x=334, rf=(370, 0, 0), lf=(300, 0, 0))
    N.touch(L + 1, END, "rh", lambda t: (N.v("x", t) - 54, 1, 0), 2)
    n(L + 20, neck=-40, lh=(-34, -20, 0))
    # ---- eller
    N.touch(T_, T_ + 7, "rh", lambda t: (KX - 47, -N.v("h", T_) - 62, 0), 3)
    K.touch(BR, HB - 1, "rh", lambda t: add(N.pose(t)["chest"], (10, 4, 0)), 3)
    K.touch(G_, G_ + 6, "lh", lambda t: add(N.pose(t)["belly"], (14, 4, 0)), 2)
    K.touch(U_, U_ + 1, "rh", lambda t: add(N.pose(U_)["head"], (12, 20, 0)), 2)
    for e in ("rh", "lh"):
        K.touch(AN, TH, e, lambda t: (*H(t), 0), 2)
    N.touch(AN, TH, "rf", lambda t: (*H(t), 0), 1)
    return K, N


def frames():
    K, N = scene()
    C = Cam_(K.pose(T_), 30).yere()
    C.w += 6
    KR = Kirik(C, (C.c[0] - C.w + 14, C.c[1] - 40), (-1, -.15, 0), 15, 8, 4, 8)
    say = lambda t: max(13, 24 - (t - T_) / 2.2 + .5)

    def cam_figur(dr, t, g=1.0):
        C.arka(dr, g)
        dr.er(K, t if t >= HEAD else T_)
        C.on(dr, g)
        C.catlak(dr, K.pose(min(t, BR - 1))["head"], smooth(HEAD + 3, BR - 2, t), 6, 10)

    def ciz(dr, t):
        s = bzaman(N, t)
        d = 1.0 if t < HB else 1.35                            # saci dagilir
        if T_ <= t < BR:
            g = {0: 1.1, 1: .96, 2: 1.03}.get(int(t - T_), 1.0)
            cam_figur(dr, t, g)
            sayac(dr, (C.c[0] + C.w + 16, C.c[1] + C.h - 22, 0), say(t))
            dr.nao(N, s)
            return
        if G_ - 2 <= t:
            dr.nao(N, s, d)
            dr.er(K, t)
        else:
            dr.er(K, t)
            dr.nao(N, s, d)
            if BR <= t < HB + 2:                               # yakasindaki el ustte
                R = K.pose(t)
                dr.seg(R["er"], R["hr"], 14, BLACK)

    def once(dr, t, i, tl):
        atlama_izi(dr, N, t)
        a = i - tl.idx(BR)
        if a >= 0:
            KR.ciz(dr, a, sec=lambda f: f < .5)
        for t0, x in ((S1, KX + 88), (S2, KX - 312)):
            b = i - tl.idx(t0)
            if b >= 1:
                cracks(dr, x, b, 9, 62, int(x), BLACK, 4.5)

    def ek(dr, t, i, tl):
        a = i - tl.idx(BR)
        if a >= 0:
            KR.ciz(dr, a, sec=lambda f: f >= .5)
            if a < 34:                                         # sayac da yere duser
                x, y = C.c[0] + C.w + 16 + 1.4 * a, C.c[1] + C.h - 22 - 5 * a + .9 * a * a
                t0 = (5 + math.sqrt(max(0, 25 + 3.6 * (-20 - (C.c[1] + C.h - 22))))) / 1.8
                if a > t0:
                    e = a - t0
                    y = -20 - (14 * abs(math.sin(math.pi * e / 7)) * math.exp(-e / 6))
                sayac(dr, (x, y, 0), 13)
        for t0, x in ((S1, KX + 88), (S2, KX - 312)):
            b = i - tl.idx(t0) - 1
            if 0 <= b < 16:
                ucan(dr, x, b, 7, int(abs(x)), 0, .7, (5, 11))
        if L <= t < L + 11:
            dr.scuff(N.v("x", t) - 20, i, 4, -1, size=1.4 * (1 - (t - L) / 14))
        if TH + 2 <= t < L - 2:
            dr.iz(N.v("x", t) - 70, -N.v("h", t) - 6, 110, 4, i // 2, 1, 5)
    cam = lambda t: ara(t, [(10, (70, -104, 1.5)), (SES, (-190, -134, 1.02)), (T_ - 7, (-250, -134, 1.02)), (T_, (-170, -134, 1.2)), (HEAD - 4, (-172, -136, 1.24)), (HB, (-190, -136, 1.24)), (U_, (-225, -140, 1.18)), (AN - 2, (-205, -212, .86)),
                            (TH - 4, (-200, -206, .86)), (L, (60, -146, .96)), (END, (60, -146, .96))])
    return sahne2(END, "", cam, ciz, [(T_, 2), (BR, 3), (HB, 4), (G_, 4), (U_, 3), (AN, 2), (S1, 3), (S2, 4)], ek=ek, once=once,
                  hits=[(T_, lambda t: (0, 0, 0), 1, 0, 1), (BR, lambda t: (0, 0, 0), 1, 0, 6), (HB, lambda t: add(K.pose(HB)["head"], (-21, 0, 0)), 72, -math.pi / 2, 10),
                        (G_, lambda t: add(N.pose(G_)["belly"], (-4, 2, 0)), 74, math.pi, 11), (U_, lambda t: add(N.pose(U_)["head"], (10, 18, 0)), 74, -math.pi / 2, 11),
                        (S1, lambda t: (KX + 88, 4, 0), 84, -math.pi / 2, 13), (S2, lambda t: (KX - 312, 4, 0), 96, -math.pi / 2, 16), (L, lambda t: (0, 0, 0), 1, 0, 4)])
