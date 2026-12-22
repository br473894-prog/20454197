"""Saitama 2: NORMAL PUNCH. Kolunu ceker, bekler, tek yumruk; rakip geri ucar, geriye takla atip tek diz ustunde durur."""
import sai_normal as f
from sade import *  # noqa: F401,F403

P, KX = f.P, f.KX
IN, KALK, END = P + 9, P + 22, P + 56


def scene():
    K, V = f.scene(gard)
    k, v = K.k, V.k
    kirp(K, P + 3)
    K.hold(P + 13, "x", "h", "lean", "chest", "neck", "tw", "rh", "lh", "rf", "lf")
    k(P + 23, x=KX + 90, h=96, lean=3, chest=6, neck=2, tw=0, rh=(20, -62, 0), lh=(3, -73, 0))
    K.step("rf", P + 14, P + 22, KX + 80, lift=7)
    k(P + 28, h=97, rh=(9, -71, 0), lean=2, neck=3)
    # ---- rakip: alcak ucus, omuz ustunde geri takla, tek diz
    kirp(V, P + 1.5)
    v(P + 5, x=236, h=104, pitch=-46, lean=24, chest=20, neck=20)
    v(IN, "l", x=338, h=34, pitch=-96, lean=30, chest=26, neck=30, rh=(40, 20, 0), lh=(44, 6, 0), ra=(56, -56, 0), la=(64, -44, 0))
    v(IN + 5, x=404, h=30, pitch=-190, lean=36, chest=30, neck=30, rh=(34, 10, 0), lh=(40, 0, 0), ra=(48, -44, 0), la=(56, -36, 0))
    v(KALK - 3, x=462, h=44, pitch=-318, lean=34, chest=22, neck=10, rh=(38, -40, 0), lh=(42, -30, 0), ra=(20, -52, 0), la=(40, -44, 0))
    V.above(IN, KALK - 3)
    v(KALK, x=478, h=52, pitch=-360, lean=36, chest=20, neck=-24, rh=(28, -62, 0), lh=(20, -52, 0), ra=(-40, -52, 0), la=(30, -52, 0))
    v(KALK, rf=(518, 0, 0), lf=(448, 0, 0))
    v(KALK + .01, air=0)
    V.hold(KALK, "air")
    v(KALK + .01, air=0)
    v(KALK + 9, x=506, h=52, lean=34, neck=-24, rf=(546, 0, 0), lf=(476, 0, 0))
    v(KALK + 20, x=506, h=56, lean=30, neck=-26)
    V.touch(KALK + 1, END, "rh", lambda t: (V.v("x", t) - 44, 1, 0))
    return K, V


def frames():
    K, V = scene()

    def ek(dr, t, i, tl):
        a = t - P - 1
        if 0 <= a < 5:                                         # yumrugun onunden kacan hava
            r = random.Random(5)
            for q in range(6):
                u = (q - 2.5) / 2.5
                x, L = 60 + 80 * a * r.uniform(.8, 1.15), r.uniform(80, 160)
                dr.needle(dr.cam.scr((x, -140 + u * 60, 0)), dr.cam.scr((x + L, -140 + u * 66, 0)), r.uniform(4, 8) * (1 - a / 5), BLACK, 6, 1, .7)
        if IN <= t < IN + 4:
            dr.scuff(370, 3, 5, 1, size=1.5)
        if KALK <= t < KALK + 8:
            dr.scuff(V.vec("rf", t)[0] - 20, i, 3, -1, size=1.3)
    wind = lambda t: (-34 * math.exp(-(t - P) / 9), 1, 0) if P <= t < P + 24 else (0, 0, 0)
    return cek(K, V, END, "NORMAL PUNCH", lambda t: (30 + 215 * smooth(P + 1, IN + 5, t), -128, 1.2 - .12 * smooth(P + 1, IN + 5, t)), [(P, 3)], wind, None,
               [(P, lambda t: K.pose(P)["hr"], 84, 0, 13), (IN, lambda t: (360, 6, 0), 1, 0, 5)], ek)
