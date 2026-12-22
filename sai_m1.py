"""M1 FINISHER. Uc duz yumruk, itme tekmesi; finisher (basit): havada yetisip tek vurusla yere capalar."""
from sade import *  # noqa: F401,F403

A, B, C_, D, S_, END = 12, 21, 31, 47, 65, 104
KX = -120


def scene(rakip=bitkin):
    K, V = dur(BLACK, KX), rakip(60)
    k, v = K.k, V.k
    # ---- 1: sol
    K.hold(5, "x", "h", "lean", "chest", "neck", "rh", "lh")
    k(9, x=KX + 8, lean=0, chest=0, neck=4, tw=-20, lh=(-14, -34, 0), h=93)
    K.step("lf", 6, A - 1, KX + 66, lift=8)
    K.step("rf", A - 3, A + 1, KX + 4, lift=4)
    k(A, x=KX + 40, h=90, lean=11, chest=8, neck=-8, tw=26, rh=(10, -40, 0))
    k(A, "hit", lh=(76, 8, 0))
    k(A + 2, lh=(74, 7, 0), x=KX + 42)
    # ---- 2: sag
    k(B - 4, x=KX + 44, h=92, lean=2, chest=0, neck=2, tw=-26, rh=(-10, -34, 0), lh=(24, -36, 0))
    K.hold(A + 2, "rf")
    K.step("rf", B - 7, B - 2, KX + 30, lift=6)
    k(B, x=KX + 60, h=89, lean=13, chest=10, neck=-10, tw=30, lh=(12, -44, 0))
    k(B, "hit", rh=(76, 6, 0))
    k(B + 2, rh=(74, 5, 0), x=KX + 62)
    # ---- 3: sol, karina
    k(C_ - 4, x=KX + 66, h=84, lean=6, chest=2, neck=-2, tw=28, lh=(-24, -48, 0), rh=(24, -36, 0))
    K.hold(B + 2, "lf")
    K.step("lf", C_ - 7, C_ - 2, KX + 116, lift=7)
    k(C_, x=KX + 94, h=78, lean=20, chest=10, neck=-14, tw=-30, rh=(10, -44, 0))
    k(C_, "hit", lh=(66, -26, 0))
    k(C_ + 3, lh=(63, -26, 0), x=KX + 95)
    # ---- 4: diz goguse, itme tekmesi
    K.hold(C_ + 3, "rf")
    k(D - 8, x=KX + 104, h=92, lean=-2, chest=-4, neck=6, tw=0, rh=(20, -44, 0), lh=(18, -46, 0))
    k(D - 7, rf=(KX + 108, -40, 0))
    k(D - 4, x=KX + 104, h=96, lean=-9, chest=0, neck=10, rf=(KX + 146, -78, 0))
    k(D - 2, rf=(KX + 150, -80, 0), lean=-9)
    k(D, x=KX + 124, h=95, lean=-20, chest=-4, neck=18, rh=(-20, -48, 0), lh=(34, -40, 0))
    k(D, "hit", rf=(KX + 222, -112, 0))
    k(D + 3, rf=(KX + 219, -110, 0), x=KX + 124, lean=-19)
    # ---- finisher: iki adimda yetisir, kolunu kaldirip indirir
    k(D + 7, rf=(KX + 196, 0, 0), x=KX + 146, h=88, lean=14, chest=10, neck=-10, rh=(-20, -50, 0), lh=(24, -46, 0))
    K.hold(D + 5, "lf")
    K.step("lf", D + 6, D + 12, KX + 296, lift=22)
    K.hold(D + 11, "rf")
    K.step("rf", D + 11, D + 16, KX + 232, lift=12)
    k(S_ - 5, x=KX + 250, h=96, lean=-6, chest=-8, neck=2, rh=(4, 77, 0), lh=(30, -20, 0))
    k(S_ - 2, x=KX + 256, h=98, lean=-9, chest=-10, neck=4, rh=(-10, 76, 0), lh=(34, -16, 0))
    k(S_, x=KX + 270, h=76, lean=26, chest=20, neck=-14, lh=(-20, -44, 0))
    k(S_, "hit", rh=(56, -34, 0))
    k(S_ + 2, h=70, lean=30, rh=(52, -52, 0))
    k(S_ + 12, x=KX + 270, h=70, lean=30, chest=20, neck=-12, rh=(51, -52, 0), lh=(-20, -44, 0))
    k(S_ + 23, x=KX + 266, h=97, lean=2, chest=6, neck=4, rh=(9, -71, 0), lh=(3, -73, 0))
    K.hold(S_ + 13, "lf", "rf")
    K.step("rf", S_ + 14, S_ + 21, KX + 262, lift=6)
    k(S_ + 23, lf=(KX + 290, 0, 0))
    # ---- rakip
    V.hold(A - 1, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    v(A, lean=8, neck=0)
    v(A + 2, x=68, lean=-4, chest=0, neck=-34, rh=(16, -44, 0), lh=(30, -34, 0))
    v(A + 6, x=72, lean=4, chest=6, neck=-8)
    V.step("rf", A + 1, A + 6, 104, lift=6)
    v(B - 1, x=74, lean=8, chest=8, neck=-2)
    v(B, x=74, lean=8, chest=8)
    v(B + 2, x=86, lean=-8, chest=-8, neck=-38, rh=(6, -50, 0), lh=(18, -46, 0))
    V.hold(B, "lf")
    V.step("lf", B + 1, B + 6, 62, lift=6)
    v(B + 7, x=94, lean=4, chest=4, neck=-6)
    v(C_ - 1, x=96, lean=6, chest=8, neck=0)
    V.hold(C_, "rf")
    v(C_, x=96, h=90)
    v(C_ + 2, x=108, h=86, lean=32, chest=26, neck=18, rh=(26, -52, 0), lh=(32, -46, 0))
    V.step("rf", C_ + 1, C_ + 6, 140, lift=6)
    v(C_ + 8, x=110, h=84, lean=26, chest=20, neck=14)
    v(D - 1, x=112, h=86, lean=20, chest=16, neck=8)
    V.hold(D, "x", "h", "rf", "lf", "rh", "lh", "lean", "chest", "neck", "pitch", "air")
    v(D + .5, air=1)
    v(D + 2, x=150, h=108, lean=34, chest=24, neck=16, pitch=-16, rh=(66, -14, 0), lh=(70, -24, 0), ra=(58, -66, 0), la=(66, -54, 0))
    v(D + 9, x=212, h=164, pitch=-50, lean=16, chest=10, neck=10)
    v(S_ - 1, x=236, h=122, pitch=-84, lean=4, chest=4, neck=8, rh=(40, 40, 0), lh=(50, 22, 0), ra=(34, -84, 0), la=(52, -70, 0))
    v(S_, x=237, h=112, pitch=-86)
    v(S_ + 1, "l", h=14, x=240, lean=8, chest=10, neck=14, rh=(60, 20, 0), lh=(66, 4, 0), ra=(62, -62, 0), la=(70, -50, 0))
    v(S_ + 5, h=40, x=246, pitch=-94, lean=4, chest=4, neck=10, ra=(36, -80, 0), la=(20, -90, 0))
    v(S_ + 9, h=9, x=250, pitch=-90)
    v(S_ + 12, h=14)
    v(S_ + 15, h=9, lean=2, chest=3, neck=18, rh=(6, 73, 0), lh=(10, -74, 0), ra=(8, -98, 0), la=(26, -84, 0))
    K.touch(A, A + 1.5, "lh", lambda t: face_pt(V, -1, t))
    K.touch(B, B + 1.5, "rh", lambda t: face_pt(V, -1, t))
    K.touch(C_, C_ + 2.5, "lh", lambda t: belly_pt(V, -1, t))
    K.touch(D, D + 1, "rf", lambda t: add(V.pose(min(t, D))["belly"], (-10, -8, 0)), 2)
    K.touch(S_, S_ + 1.5, "rh", lambda t: add(V.pose(min(t, S_ + .6))["belly"], (-4, -13, 0)), 2)
    return K, V


def frames():
    K, V = scene()
    p = lambda f, *a: (lambda t: f(V, -1, t, *a))
    H_ = [(A, p(face_pt), 46, None, 4), (B, p(face_pt), 50, None, 5), (C_, p(belly_pt), 50, None, 6), (D, lambda t: K.pose(D)["fr"], 74, 0, 14),
          (S_, lambda t: (V.v("x", S_) - 40, 0, 0), 90, -math.pi / 2, 20)]

    def ek(dr, t, i, tl):
        a = i - tl.idx(S_) - 4
        if a >= 0:                                             # kursun kalem catlak: birkac kirik cizgi
            r = random.Random(4)
            x = V.v("x", S_)
            for q in range(7):
                s = 1 if q % 2 else -1
                p = (x + s * 8 * q, 9)
                for m in range(3):
                    if a < m:
                        break
                    e = (p[0] + s * r.uniform(22, 46), p[1] + r.uniform(5, 15))
                    dr.seg((*p, 0), (*e, 0), 4 - m, BLACK, wb=3 - m, parts=2)
                    p = e
        if 0 <= a < 9:                                         # yerden firlayan kucuk taslar
            r = random.Random(9)
            for q in range(9):
                vx, vy, z = r.uniform(-15, 15), r.uniform(11, 24), r.uniform(5, 11)
                x, y = V.v("x", S_) + vx * a, -vy * a + 1.7 * a * a
                if y < 6:
                    dr.seg((x, y, 0), (x + z, y + r.uniform(-5, 5), 0), z, BLACK)
    return cek(K, V, END, "M1 FINISHER", lambda t: (96, -128, 1.2), [(A, 1), (B, 1), (C_, 1), (D, 3), (S_, 3)], hits=H_, ek=ek, wind=lambda t: (-48, 2, 0) if S_ - 2 <= t < S_ + 6 else ((-17, 4, 0) if S_ <= t < S_ + 18 else (0, 0, 0)), bw=(S_, 1), slow=[(D + 9, S_ - 3, 1.5)])
