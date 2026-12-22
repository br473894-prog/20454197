"""Saitama 5: UPPERCUT. Coker, aparkat; rakip havaya kalkar, doner, sirtustu duser, sonra basini kaldirir."""
import sai_upper as f
from sade import *  # noqa: F401,F403

U, KX = f.U, f.KX
IN, END = U + 24, U + 62


def scene():
    K, V = f.scene(gard)
    k, v = K.k, V.k
    kirp(K, U + 2)
    K.hold(U + 13, "x", "h", "lean", "chest", "neck", "tw", "rh", "lh", "rf", "lf")
    k(U + 23, x=KX + 98, h=97, lean=2, chest=6, neck=-4, tw=0, rh=(9, -71, 0), lh=(3, -73, 0))
    K.step("rf", U + 14, U + 22, KX + 84, lift=6)
    k(U + 28, neck=3)
    kirp(V, U + 2)
    yay(V, U + 2, IN, 148, 12, 345)
    v(U + 9, pitch=-60, lean=-14, chest=-16, neck=-24, rh=(10, 66, 0), lh=(30, 62, 0), ra=(10, -96, 0), la=(-8, -94, 0))
    v(U + 16, pitch=-86, lean=4, chest=6, neck=4, rh=(50, 40, 0), lh=(58, 20, 0), ra=(44, -74, 0), la=(58, -58, 0))
    dus(V, IN, 148, 36)
    V.hold(IN + 15, "neck", "chest", "lh")
    v(IN + 23, neck=52, chest=16, lh=(30, -56, 0))             # basini kaldirir, bakar, birakir
    v(IN + 30, neck=50, chest=15)
    v(IN + 35, neck=14, chest=3, lh=(10, -74, 0))
    return K, V


def frames():
    K, V = scene()

    def ek(dr, t, i, tl):
        a = t - U - 1
        if 0 <= a < 6:                                         # yukari giden hava
            r = random.Random(U)
            for q in range(6):
                y = -190 - 40 * a * r.uniform(.7, 1.2)
                dr.needle(dr.cam.scr((20 + 17 * q, y, 0)), dr.cam.scr((20 + 17 * q + (q - 2.5) * 4, y - r.uniform(50, 110), 0)), r.uniform(4, 7) * (1 - a / 6), BLACK, 6, 1, .6)
        if IN <= t < IN + 4:
            dr.scuff(190, 3, 5, 1, size=1.6)
            dr.scuff(120, 4, 4, -1, size=1.4)
    wind = lambda t: (0, -9, 0) if U - 1 <= t < U + 6 else (0, 0, 0)
    cam = lambda t: (40, -128 - 48 * smooth(U + 1, U + 9, t) + 48 * smooth(U + 16, IN + 3, t), 1.2 - .1 * smooth(U + 1, U + 9, t) + .1 * smooth(U + 16, IN + 3, t))
    return cek(K, V, END, "UPPERCUT", cam, [(U, 3)], wind, None, [(U, lambda t: K.pose(U)["hr"], 66, -math.pi / 2, 10), (IN, lambda t: (170, 6, 0), 1, 0, 8)], ek)
