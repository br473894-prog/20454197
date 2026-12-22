"""Saitama 4: SHOVE. Dirsegiyle iter; rakip ayakta geri kayar, dengesini bulup yeniden gard alir."""
import sai_shove as f
from sade import *  # noqa: F401,F403

P, DUR, KX = f.P, f.DUR, f.KX
END = 78


def scene():
    K, V = f.scene(gard)
    v = V.k
    kirp(V, DUR + 5)
    V.hold(DUR + 8, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    V.step("lf", DUR + 9, DUR + 16, 286, lift=8)               # bir adim one, gard
    V.step("rf", DUR + 14, DUR + 21, 336, lift=6)
    v(DUR + 21, x=310, h=91, lean=8, chest=8, neck=0, rh=(28, -14, 0), lh=(42, -6, 0))
    return K, V


def frames():
    K, V = scene()

    def once(dr, t, i, tl):
        if P + 1 <= t < DUR + 14:                              # topuk izi
            for n in ("rf", "lf"):
                x = V.vec(n, min(t, DUR + 8))[0]
                x0 = max(100 if n == "lf" else 136, V.vec(n, max(P, t - 9))[0]) if t < DUR else x - 90 * max(0, 1 - (t - DUR) / 14)
                if x - x0 > 4:
                    dr.seg((x0, 15, 0), (x, 15, 0), 1, CIZ, wb=5, parts=4)
        if P + 2 <= t < DUR - 1:
            dr.scuff(V.vec("rf", t)[0] - 40, i, 3, -1, size=1.2)
            dr.iz(V.v("x", t) - 46, -150, 130, 4, i // 2, 1, 5)
    wind = lambda t: (-34, 0, 0) if P - 2 <= t < P + 6 else (0, 0, 0)
    return cek(K, V, END, "SHOVE", lambda t: (84 + 100 * smooth(P + 3, DUR + 6, t), -128, 1.2), [(P, 2)], wind, None, [(P, lambda t: K.pose(P)["er"], 56, 0, 8)], once=once)
