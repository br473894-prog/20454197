"""Naoya vs MKR 4: Naoya son hizina cikar; MKR bakmayi birakir ve yumrugunu tam onun gelecegi kareye koyar. Kural Naoya'yi da baglar: cam olur.
MKR camı tiklatir, sayaca bakar, gerilir -> 3B genis aci -> 0'da yumruk -> agir cekim cam -> TOO SLOW."""
from nm import *  # noqa: F401,F403

KS, CA = 26, 82                                                # ilk atilis, carpma
FR = CA + 3
D0 = FR + 62
P_ = D0 + 38
AG = 9                                                         # vurustan sonraki 3B agir cekim (hikaye karesi)
L, YAZI = P_ + 27, P_ + 82
END = P_ + 186
KX = -70
YOL = [(KS, 470, 78), (KS + 2, 300, 82), (KS + 4, 90, 86), (KS + 6, -150, 84), (KS + 8, -350, 80),
       (KS + 13, -350, 74), (KS + 15, -230, 180), (KS + 17, -60, 300), (KS + 19, 130, 210), (KS + 21, 310, 84),
       (KS + 26, 330, 74), (KS + 28, 170, 84), (KS + 30, -40, 86), (KS + 32, -240, 84), (KS + 34, -370, 80),
       (KS + 38, -370, 74), (KS + 40, -210, 210), (KS + 42, -30, 300), (KS + 44, 190, 190), (KS + 46, 400, 82)]


def scene():
    K = mkr(KX, h=93, lean=8, chest=13, neck=-9, rh=(12, -62, 0), lh=(18, -60, 0), rf=(KX - 44, 0, 0), lf=(KX + 40, 0, 0))
    N = nao(457, h=56, lean=44, chest=24, neck=-40, rh=(20, -72, 0), lh=(-34, -20, 0), rf=(493, 0, 0), lf=(423, 0, 0))
    k, n = K.k, N.k
    # ================================================= NAOYA kalkar, dalar, carpraz gecer
    N.touch(0, 8, "rh", lambda t: (403, 1, 0), 3)
    N.hold(8, *POZ)
    n(18, h=88, lean=16, chest=12, neck=-16, x=460, rh=(-14, -58, 0), lh=(16, -58, 0))
    n(KS - 3, h=70, lean=36, chest=16, neck=-28, rh=(-42, -30, 0), lh=(-34, -44, 0), x=470)
    N.hold(KS - 2, "rf", "lf", *POZ[:7])
    n(KS, air=0)
    n(KS + 1, air=1)
    for t, x, h in YOL:
        n(t, "l", x=x, h=h)
    d = 180
    for a, b, y in ((KS, KS + 8, 180), (KS + 13, KS + 21, 0), (KS + 26, KS + 34, 180), (KS + 38, KS + 46, 0)):
        atla(N, a, b, 2)
        n(a + .02, yaw=y)
        n(b, yaw=y)
        for q in range(a, b + 1, 2):                           # kosu / havada toplanma
            hv = N.v("h", q) > 140
            i = (q // 2) % 2
            n(q, "l", ra=(34, -56, 0) if hv else (44, -66, 0) if i else (-46, -62, 0), la=(44, -48, 0) if hv else (-46, -62, 0) if i else (44, -66, 0))
        n(b + 2, ra=(-26, -66, 0), la=(30, -64, 0))
        n(b + 3, yaw=y)
    n(KS + 48, yaw=0)
    n(KS + 50, yaw=180, x=404, h=72)
    n(CA - 4, "l", x=404, h=76)
    n(CA - 2, "l", x=220, h=90)
    n(CA, "l", x=40, h=104)
    atla(N, CA - 4, CA, 2)
    n(CA - 4, ra=(44, -66, 0), la=(-46, -62, 0), lean=36, chest=16, neck=-28, rh=(-42, -30, 0), lh=(-34, -44, 0))
    n(CA - 1, lean=24, chest=10, neck=-12, rh=(-40, -20, 0), lh=(-36, -30, 0))
    # yuzu yumruga carpar, govdesi altindan gecer
    n(CA, lean=6, chest=-4, neck=4, ra=(40, -70, 0), la=(-44, -66, 0))
    n(FR, "l", x=30, h=106)
    n(FR, lean=-14, chest=-14, neck=-24, pitch=-10, rh=(56, 44, 0), lh=(-46, 52, 0), ra=(52, -52, 0), la=(-46, -58, 0))
    N.hold(P_, *POZ, "pitch", "air", "ra", "la", "yaw")
    # ---- kirilir, ucar, yuzustu kapaklanir
    yay(N, P_, L, 640, 60, 236)
    n(P_ + 4, lean=26, chest=24, neck=26, rh=(58, 20, 0), lh=(62, 4, 0), ra=(52, -66, 0), la=(64, -52, 0), pitch=-24)
    n(P_ + 14, pitch=-170, lean=16, chest=14, neck=10, rh=(30, 40, 0), lh=(-30, 40, 0), ra=(20, -86, 0), la=(-24, -84, 0))
    n(L, pitch=-330, lean=20, chest=16, ra=(10, -70, 0), la=(-10, -72, 0))
    n(L + 1, "l", x=652, h=30)
    n(L + 2, pitch=-360)
    n(L + 3, pitch=-360, air=1)
    n(L + 3, rf=(710, 0, 0), lf=(700, 0, 0))
    n(L + 6, air=0, h=48, x=676, lean=60, chest=30, neck=0, rh=(40, -50, 0), lh=(50, -40, 0))
    n(L + 12, x=720, rf=(782, 0, 0), lf=(772, 0, 0), h=50, lean=92, chest=20, neck=6, rh=(26, -34, 0), lh=(38, -32, 0))
    n(L + 15, lean=88)
    n(L + 18, lean=92)
    N.above(L - 3, L + 8)
    # ================================================= MKR: iki kez bakar, sonra bakmaz
    K.hold(KS + 1, *POZ, "yaw")
    k(KS + 5, neck=-16)
    k(KS + 8, yaw=0)
    k(KS + 13, yaw=180, neck=-9, lean=5)
    k(KS + 17, yaw=180, neck=-34, chest=4)
    k(KS + 19, yaw=180)
    k(KS + 25, yaw=0, neck=-6, chest=11)
    k(KS + 30, neck=2)
    k(KS + 40, neck=30, chest=12, lean=4, h=96, rh=(4, -74, 0), lh=(6, -73, 0))         # basini eger, dinler
    K.hold(CA - 8, *POZ, "yaw")
    K.step("lf", CA - 7, CA - 3, KX + 66, lift=6)
    k(CA - 4, h=88, lean=-2, chest=-2, neck=20, rh=(-30, -34, 0))
    k(CA - 1, h=83, lean=14, chest=9, neck=2, lh=(-10, -56, 0), x=KX + 30)
    k(CA - 1, "hit", rh=(74, 8, 0))
    k(CA + 1, x=KX + 29)
    K.touch(CA, FR + 9, "rh", lambda t: face_pt(N, -1, FR, 26), 4)
    K.hold(FR + 9, *POZ)
    # ---- elini ceker, egilip bakar, tiklatir
    K.step("lf", FR + 10, FR + 16, KX + 22, lift=7)
    K.step("rf", FR + 14, FR + 20, KX - 42, lift=6)
    k(FR + 16, x=KX - 4, h=93, lean=6, chest=12, neck=-8, rh=(14, -60, 0), lh=(18, -60, 0))
    k(FR + 24, lean=13, chest=13, neck=-12, x=KX - 10)
    k(FR + 27, rh=(38, -10, 0))
    for q in (FR + 31, FR + 36):
        k(q - 2, rh=(42, -4, 0))
        k(q, "hit", rh=(60, 2, 0))
        k(q + 2, rh=(46, -4, 0))
    K.hold(FR + 40, *POZ)
    k(FR + 46, lean=5, chest=10, neck=10, rh=(8, -68, 0), lh=(12, -66, 0), x=KX - 12)    # sayaca bakar
    # ---- iki adim geri, gerilir
    K.step("lf", FR + 48, FR + 54, KX - 52, lift=7)
    K.step("rf", FR + 52, FR + 58, KX - 118, lift=7)
    k(FR + 59, x=KX - 80, h=86, lean=0, chest=2, neck=2, rh=(-28, -34, 0), lh=(36, -18, 0))
    k(D0 + 8, x=KX - 88, h=78, lean=-10, chest=-10, neck=14, rh=(-44, -26, 0), lh=(46, -8, 0))
    k(P_ - 9, x=KX - 90, h=76, lean=-12, chest=-12, neck=17, rh=(-48, -24, 0), lh=(48, -6, 0), tw=0)
    k(P_ - 9, tw=-30)
    K.hold(P_ - 9, "lf", "rf")
    K.step("lf", P_ - 8, P_ - 2, KX + 58, lift=12)
    K.step("rf", P_ - 5, P_ + 1, KX - 34, lift=6)
    k(P_, x=KX + 22, h=82, lean=22, chest=12, neck=-16, lh=(-22, -48, 0), tw=24)
    k(P_, "hit", rh=(77, 4, 0))
    k(P_ + 6, x=KX + 24, lean=24)
    K.hold(P_ + 40, *POZ, "tw")
    k(P_ + 54, x=KX + 10, h=94, lean=6, chest=11, neck=-6, rh=(12, -64, 0), lh=(16, -62, 0), tw=0)
    K.hold(P_ + 54, "yaw", "rf", "lf")
    k(P_ + 66, neck=-10)
    # ---- arkasini doner, gider
    K.hold(P_ + 104, "yaw", *POZ[:7])
    k(P_ + 111, yaw=180, x=KX + 10, h=97, lean=4, chest=8, neck=4)
    walk(K, P_ + 112, KX + 10, 9, 46, 8, "rf", -1)
    return K, N


def frames():
    K, N = scene()
    C = Cam_(N.pose(FR), 24, True)
    FX, Y0, _ = face_pt(N, -1, FR, 18)
    TX = C.c[0] - C.w + 34                                     # tiklattigi yer: camin yuzu
    K.touch(P_, P_ + 40, "rh", lambda t: (FX, Y0, 0), 6)
    for q in (FR + 31, FR + 36):
        K.touch(q, q + 1, "rh", lambda t: (TX, Y0 + 14, 0), 1.5)
    KR = Kirik(C, (FX, Y0), (1, -.16, 0), 32)
    K3 = Kirik(C, (FX, Y0), (.9, -.05, -.55), 34, 9, 5, 7, .5)
    say = lambda t: 24 * (1 - (t - FR) / (P_ - FR)) + .99 if t < P_ else 0

    def salla(t):                                              # tiklatinca hafif sallanir
        return sum(1.6 * math.exp(-(t - q) / 2.6) * math.sin((t - q) * 1.5) for q in (FR + 31, FR + 36) if t >= q)

    def cam_figur(dr, t, g=1.0):
        r = salla(t)
        C.arka(dr, g, r)
        R = N.pose(FR)
        dr.naoya(dondur(R, (C.c[0], C.c[1] + C.h), math.radians(r)) if r else R, None, 1.4)
        C.on(dr, g, r)

    def ciz(dr, t):
        if FR <= t < P_ or t == P_ and (dr.mono or dr.yas < 0):
            cam_figur(dr, t, {0: 1.1, 1: .96, 2: 1.03}.get(int(t - FR), 1.0))
            if t == P_ and not dr.mono:
                C.catlak(dr, (FX, Y0), 1.0, 4, 12)
            if t < P_:
                sayac(dr, (C.c[0] + C.w + 16, C.c[1] + C.h - 22, 0), say(t))
            if dr.mono:
                dr.siluet(K.pose(t), dr.mono[1], 7)
            dr.er(K, t)
            return
        s = bzaman(N, t)
        if KS + 13 <= t < KS + 26 or KS + 38 <= t:             # ustunden asarken onde, yandan gecerken arkada
            dr.er(K, t)
            dr.nao(N, s, 1.4)
        else:
            dr.nao(N, s, 1.4)
            dr.er(K, t)

    def kes(t, i, tl):
        if D0 <= t < P_:                                       # genis aci: onde cam, arkada gerilen MKR
            a = (t - D0) / (P_ - D0)
            cam = Cam(lerp((30, -128, 0), (6, -136, 0), a), 1.42 + .16 * a, 26 + 13 * smooth(0, 1, a), 4, 330 - 40 * a)
            dr = Ciz(cam)
            G = [(cam.view(K.pose(t)["hip"])[2], lambda: dr.fig3(K.pose(t, 1), BLACK))]

            def pane():
                C.arka(dr)
                dr.ince = max(.3, abs(dot((0, 0, 1), cam.n)))
                dr.naoya(N.pose(FR), None, 1.4)
                dr.ince = 1.0
                C.on(dr)
                q = cam.scr((C.c[0] + C.w + 14, C.c[1] + C.h - 40, 0))
                text(dr, str(int(say(t))).rjust(2, "0"), min(q[0], W - 90), min(q[1], H - 60), 40, BLACK, w=7.4)
            G.append((cam.view((*C.c, 0))[2], pane))
            for _, f in sorted(G, key=lambda q: -q[0]):
                f()
            return make(dr.items)
        if P_ < t < P_ + AG:                                   # agir cekim: cam ve Naoya kameraya dogru
            a = t - P_
            cam = Cam((40 + 8 * a, -150, 0), 1.2, 54 - 1.5 * a, 3, 380)
            dr = Ciz(cam)
            R = N.pose(t, 1)
            R = kaydir(R, (0, 0, -9 * a))
            sec = lambda on: (lambda f: (f >= .45) == on)
            dr.fig3(K.pose(t, 1), BLACK)
            K3.ciz(dr, a, False, sec(False))
            dr.naoya(R, kaydir(N.pose(t - 1.4, 1), (0, 0, -9 * (a - 1.4))), 1.6)
            K3.ciz(dr, a, False, sec(True))
            return make(dr.items)

    def once(dr, t, i, tl):
        for x in (KX + 186, KX - 214):                         # onceki sahnenin catlaklari
            cracks(dr, x, 9, 9, 62, int(x) - 123, BLACK, 4.5)
        atlama_izi(dr, N, t, omur=6)
        dr.yas = i - tl.idx(P_) - 9
        if t >= P_ + AG:
            KR.ciz(dr, t - P_, sec=lambda f: f < .5, omur=90)

    def ek(dr, t, i, tl):
        if t >= P_ + AG:
            KR.ciz(dr, t - P_, sec=lambda f: f >= .5, omur=90)
        for b in (KS + 8, KS + 21, KS + 34, KS + 46):
            if b <= t < b + 5:
                dr.scuff(N.v("x", t), i, 5, 1 if N.v("x", t) > 0 else -1, size=1.5)
        for q in (FR + 31, FR + 36):
            if q <= t < q + 3:
                dr.vurus((TX, Y0 + 14, 0), t - q, 30, int(q))
        if L <= t < L + 12:
            dr.scuff(N.v("x", t) - 40, i, 4, -1, size=1.5 * (1 - (t - L) / 14))
        if P_ + AG <= t < L - 2:
            dr.iz(N.v("x", t) - 80, -N.v("h", t) - 6, 130, 4, i // 2, 1, 5)
        if YAZI <= t:
            text(dr, "TOO SLOW.", *dr.cam.scr((KX - 92, -262, 0)), 24, BLACK, w=4.6, reveal=(t - YAZI + 1) / 11)
    cam = lambda t: (ara(t, [(9, (183, -146, .96)), (KS, (60, -146, .92)), (KS + 48, (30, -150, .92)), (CA - 2, (30, -146, 1.0)), (FR + 14, (10, -140, 1.2)), (D0, (-10, -138, 1.2))]) if t <= P_ else
                     ara(t, [(P_ + AG, (240, -150, .9)), (L, (520, -140, .96)), (L + 22, (540, -138, 1.0))]) if t < P_ + 56 else ara(t, [(P_ + 56, (-40, -146, 1.2)), (END, (-60, -146, 1.16))]))
    tl_slow = [(P_ + .0001, P_ + AG, 3)]
    return sahne2(END, "", cam, ciz, [(CA, 3), (FR, 1), (P_, 8)], [(P_, 6)], ek=ek, once=once, kes=kes, slow=tl_slow,
                  hits=[(CA, lambda t: face_pt(N, -1, CA, 14), 60, None, 7), (FR, lambda t: (0, 0, 0), 1, 0, 2), (P_, lambda t: (FX, Y0, 0), 110, 0, 17), (L, lambda t: (650, 4, 0), 60, -math.pi / 2, 8)])
