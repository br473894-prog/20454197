"""Saitama 1: M1. Uc duz yumruk ve itme tekmesi; rakip sirtustu duser, dogrulup oturur."""
import sai_m1 as f
from sade import *  # noqa: F401,F403

A, B, C_, D, KX = f.A, f.B, f.C_, f.D, f.KX
IN, OT, END = D + 14, D + 32, D + 58


def scene():
    K, V = f.scene(gard)
    k, v = K.k, V.k
    kirp(K, D + 3)
    k(D + 8, rf=(KX + 158, -44, 0), x=KX + 118, h=95, lean=-8, chest=0, neck=8, rh=(0, -58, 0), lh=(18, -56, 0))
    k(D + 14, rf=(KX + 98, 0, 0), x=KX + 110, h=95, lean=3, chest=5, neck=2)
    k(D + 20, x=KX + 108, h=97, lean=2, chest=6, neck=3, rh=(9, -71, 0), lh=(3, -73, 0))
    kirp(V, D + 2)
    yay(V, D + 2, IN, 380, 12, 122)
    dus(V, IN, 380, 46)
    otur(V, OT, 13)
    return K, V


def frames():
    K, V = scene()
    p = lambda g, *a: (lambda t: g(V, -1, t, *a))
    H_ = [(A, p(face_pt), 46, None, 4), (B, p(face_pt), 50, None, 5), (C_, p(belly_pt), 50, None, 6), (D, lambda t: K.pose(D)["fr"], 74, 0, 12), (IN, lambda t: (410, 6, 0), 1, 0, 5)]

    def ek(dr, t, i, tl):
        if IN <= t < IN + 4:
            dr.scuff(420, 3, 4, 1, size=1.5)
            dr.scuff(360, 4, 3, -1, size=1.3)
    return cek(K, V, END, "M1", lambda t: (96 + 130 * smooth(D + 1, IN + 2, t), -128, 1.2), [(A, 1), (B, 1), (C_, 1), (D, 3)], hits=H_, ek=ek)
