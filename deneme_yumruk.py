"""
MKR vs I.G – deneme, 9. bolum: SON YUMRUK DOVUSU (kare 2136'dan itibaren).

Ikisi de yorgun ve yarali; agir, tek tek okunan vuruslar. Yerel zaman t (1..END); vuruslarda kisa tutus var.
A genis: agir adimlarla yaklasirlar. B yakin: MKR iskalar (I.G egilir), karin, aparkat; MKR kanda kayip diz coker.
C: I.G bitirmeye gelir, MKR dizinden firlayip kafa atar; yuz, karin, tepeden yumruk; I.G yere kapaklanir.
D yakin: I.G kandan dogrulur. E genis: son guclerini toplar, birbirlerine kosarlar; yumruklar AYNI ANDA iner.
Son: yumruklar duser, alin alina dayanip ayakta kalirlar. Kim kazandi: kullanici karar verecek.

    python3 deneme_yumruk.py   -> cikti/MKR_vs_IG_deneme.piv (ilk 2135 kare aynen kalir)
"""
import math
import os
import random

import deneme as D
import deneme_atom as A
import deneme_firlat as F
import deneme_seri as Q
import deneme_son as Z
import deneme_sonuc as R
from pivot_format import Animation, Frame

G, sm, lerp, add = 265.0, Q.smooth, Q.lerp, Q.add
BLACK, WHITE, CIZ = (0, 0, 0), (255, 255, 255), (0x3A, 0x3A, 0x40)
N0 = 2135                                                      # bu bolumden onceki kare sayisi
MISS, GUT, UP, KNEE, BUTT, HK, GUT2, OVER, DOWN, X_, END = 61, 70, 82, 103, 132, 151, 162, 177, 183, 272, 336
SB, SC, SD, SE, SF, SG = 44, 107, 199, 219, X_, 312              # cekim baslari
MID = -302.0                                                   # son carpismanin yeri


class Dov(F.Act):
    """Act + sabitlenen eller: vurus aninda yumruk hedefe, yerde el zemine tam oturur."""

    def __init__(self, face):
        super().__init__(face)
        self.pins, self.carp = [], []                          # carp: govdenin hizini yitirdigi carpisma anlari

    def pin(self, t0, t1, n, fn, out=3.0, inn=2.0):
        self.pins.append((t0, t1, n, fn, out, inn))

    def build(self, t0, t1):
        """L.Spring.build ile ayni yay; carpisma aninda govde durur, icinden gecip gitmez."""
        self.t0, self.sim, H, sim = t0, None, 8, {}
        for n, (w, z) in self.W.items():
            p, v, out = self.v(n, t0), 0.0, []
            for i in range(int((t1 - t0 + 2) * H)):
                out.append(p)
                v += (w * w * (self.v(n, t0 + i / H) - p) - 2 * z * w * v) / H
                p += v / H
                if n in ("x", "lean") and t0 + i / H in self.carp:
                    v *= .15
            sim[n] = out
        self.sim, self.H = sim, H

    def pose(self, t, pins=True):
        O, h1, dv = super().pose(t)
        f, z = math.cos(math.radians(self.v("yaw", t))), -math.sin(math.radians(self.v("yaw", t)))
        for t0, t1, n, fn, out, inn in self.pins if pins else ():
            k = sm(t0 - inn, t0, t) * (1 - sm(t1, t1 + out, t))
            if k > 0:
                h = lerp(O["h" + n], fn(t), k)
                e = Q.sub(h, O["chest"])
                O["e" + n], O["h" + n] = Q.ik3(O["chest"], h, 38, 40, (-e[1] * f, e[0] * f + e[2] * z, -e[1] * z))
        return O, O["h1"], dv


def devam(face, P):
    """Onceki bolumun son pozundan baslayan figur; s: baktigi yon."""
    M, s = Dov(face), 1 if face < 0 else -1
    M.k(0, **{n: P.v(n, F.END) for n in P.ch})
    k = lambda t, kind="m", **q: M.k(t, kind, **{n: v for n, v in q.items() if n not in ("a", "b")},
                                     **({"h1x": s * q["a"][0], "h1y": q["a"][1]} if "a" in q else {}), **({"h2x": s * q["b"][0], "h2y": q["b"][1]} if "b" in q else {}))
    return M, k


def dur(M, t, *n):
    """Kanallari t'deki anahtar degerinde tut."""
    for c in n or ("x", "y", "lean", "chest", "neck", "h1x", "h1y", "h2x", "h2y"):
        M.k(t, **{c: D.curve(M.ch[c], t)})


def acts():
    E = F.setup()
    M, m = devam(-1, E[1])                                     # MKR: solda, saga bakar. f1 arka, f2 on ayak
    N, n = devam(1, E[2])                                      # I.G: sagda, sola bakar. f1 on, f2 arka ayak
    H = lambda P, t: P.pose(t, False)[0]["head"]
    # ================================================= A: yaklasma
    M.step("f1", 3, 11, -466, 9)
    M.step("f2", 12, 20, -376, 8)
    M.step("f1", 23, 31, -430, 8)
    M.step("f2", 32, 40, -346, 7)
    m(2, x=-463, y=204)
    m(11, x=-446, y=190, lean=12)
    m(20, x=-420, y=192, lean=14)
    m(31, x=-404, y=184, lean=11)
    m(40, x=-386, y=189, lean=12, chest=9, neck=-9, a=(34, -4), b=(46, 6))
    N.step("f1", 8, 17, -252, 8)
    N.step("f2", 17, 25, -188, 5)
    N.step("f1", 28, 36, -270, 7)
    N.step("f2", 36, 43, -206, 5)
    n(7, x=-181, y=186)
    n(11, b=(20, 50), a=(34, -6))                              # yarasini tutar
    n(17, x=-206, y=186, lean=16, chest=11, neck=-6)
    n(25, x=-216, y=181, lean=13, b=(20, 50))
    n(36, x=-236, y=187, lean=15, b=(44, 6))
    n(43, x=-234, y=180, lean=11, chest=8, neck=-7, a=(34, -8), b=(46, 4))
    N.pin(12, 26, "2", lambda t: add(H_belly(N, t), (-13, -4, 0)), 6, 5)
    # ================================================= B: iska, karin, aparkat
    dur(M, 47)
    m(51.5, a=(4, 36))                                         # el govdenin altindan geriye: dirsek ters atlamaz
    m(56, x=-398, y=193, lean=-6, chest=-10, neck=9, a=(-46, -12), b=(44, -4))
    m(58, a=(-48, -16), x=-399)
    M.step("f2", 56, 61, -340, 8)
    m(MISS - 1.4, a=(-6, -52))
    m(MISS, "hit", a=(75, -34))
    m(MISS, x=-392, y=194, lean=20, chest=15, neck=-14, b=(-4, 40))
    m(MISS + 4, x=-388, y=198, lean=27, chest=17, neck=-12, a=(60, 40), b=(-26, 48))         # bosa gider, dengesi kacar
    dur(N, 53)
    n(MISS - 1, x=-226, y=212, lean=38, chest=18, neck=-24, a=(30, 8), b=(30, 18))           # altindan gecer
    n(MISS + 5, x=-228, y=212, lean=35, chest=16, neck=-24, b=(-22, 34), a=(32, 4))
    n(GUT, x=-242, y=206, lean=32, chest=22, neck=-26, a=(26, 14))
    n(GUT, "hit", b=(66, 16))
    N.pin(GUT, GUT + 2, "2", lambda t: add(H_belly(M, t), (15, 3, 0)), 4)
    m(GUT - 1, x=-388, y=197, lean=24, chest=16, neck=-10, a=(40, 48), b=(20, 48))
    m(GUT + 3, x=-410, y=184, lean=36, chest=32, neck=20, a=(34, 40), b=(40, 32))
    M.step("f2", GUT + 1, GUT + 5, -354, 4)
    m(UP - 2, x=-408, y=188, lean=32, chest=30, neck=22, a=(6, 52), b=(12, 50))
    M.pin(UP - 6, UP - 1, "1", lambda t: add(H_belly(M, t), (12, 2, 0)), 3, 4)
    n(GUT + 6, x=-250, y=211, lean=22, chest=16, neck=-18, a=(-4, 66), b=(34, 4))
    n(UP - 3, a=(-8, 68), y=212)
    N.step("f2", UP - 4, UP + 1, -230, 5)
    n(UP, x=-268, y=198, lean=15, chest=4, neck=-8, b=(26, 26))
    n(UP, "hit", a=(48, 34))
    N.pin(UP, UP + 1, "1", lambda t: add(H(M, UP), (7, 25, 0)), 2)
    n(UP + 3, a=(36, -66), y=174, lean=0, chest=-6, neck=-4)
    n(UP + 7, a=(34, -58), y=175, lean=1, chest=-3)
    m(UP + 3, x=-414, y=180, lean=-3, chest=-14, neck=-34, a=(8, 62), b=(26, 52))
    m(UP + 7, lean=-6, chest=-12, neck=-24, a=(-26, 58), b=(18, 58))
    # MKR geri sendeler, on ayagi kanda kayar, diz coker
    M.step("f1", UP + 1, UP + 7, -476, 9)
    M.step("f2", UP + 3, UP + 11, -404, 9)
    m(UP + 7, x=-428, y=183)
    m(UP + 13, x=-447, y=184, lean=4, chest=2, neck=2, a=(-34, 40), b=(36, 40))
    m(UP + 14, f2=(-404, G))
    m(UP + 19, f2=(-380, G))
    m(UP + 15, f1=(-476, G))
    M.step("f1", UP + 15, KNEE - 1, -518, 4)
    m(KNEE - 3, y=205, lean=2, a=(-44, 6), b=(48, 4), neck=6)
    m(KNEE + 1, x=-452, y=214, lean=36, chest=20, neck=18, a=(30, 52), b=(16, 74))
    m(KNEE + 8, x=-452, y=214, lean=43, chest=23, neck=26)
    M.pin(KNEE + 5, BUTT - 6, "2", lambda t: (-404, 258, 0), 3, 5)
    dur(M, KNEE + 9)
    m(KNEE + 14, a=(26, -8), neck=14)                          # agzini siler
    M.pin(KNEE + 14, KNEE + 17, "1", lambda t: add(H(M, t), (19 - 2.2 * (t - KNEE - 14), 9, 0)), 4, 3)
    m(KNEE + 20, neck=-24, chest=17, lean=43, a=(34, 46))
    # I.G ayakta zor durur
    N.step("f2", UP + 9, UP + 16, -192, 6)
    n(UP + 14, x=-240, y=180, lean=9, chest=8, neck=8, a=(16, 62), b=(18, 50))
    n(UP + 20, x=-236, y=181, lean=14, chest=12, neck=12, a=(12, 68))
    N.pin(UP + 14, KNEE + 12, "2", lambda t: add(H_belly(N, t), (-13, -4, 0)), 5, 5)
    # ================================================= C: bitirmeye gelir; MKR kafa atar
    dur(N, 106)
    N.step("f1", 108, 115, -312, 8)
    N.step("f2", 113, 121, -246, 6)
    n(110, lean=10, neck=0, chest=8)
    n(116, x=-268, y=184, lean=11, chest=7, neck=4, b=(22, 48), a=(10, 66))
    n(123, x=-278, y=179, lean=2, chest=-6, neck=14, a=(-34, -34), b=(38, 14))
    n(BUTT - 4, x=-276, y=178, lean=-3, chest=-11, neck=19, a=(-32, -46), b=(40, 12))
    n(BUTT, x=-284, y=184, lean=10, chest=8, neck=4, a=(58, -30), b=(20, 40))
    m(BUTT - 7, x=-456, y=216, lean=42, chest=20, neck=-22, a=(-4, 60))
    m(BUTT - 4, x=-450, y=215, a=(-20, 56), b=(-4, 60))
    m(BUTT - 1, "hit", x=-362, y=184)
    m(BUTT + 1, x=-394)
    m(BUTT + 2, x=-396, lean=30)
    m(BUTT, lean=36, chest=6, neck=2, a=(-44, 36), b=(-40, 44))
    M.step("f1", BUTT - 4, BUTT + 1, -426, 10)
    n(BUTT + 1.5, x=-252)
    n(BUTT + 3, x=-248, y=180, lean=-8, chest=-15, neck=-30, a=(30, -30), b=(44, 6))
    N.step("f1", BUTT + 2, BUTT + 8, -252, 9)
    N.step("f2", BUTT + 7, BUTT + 14, -184, 7)
    n(BUTT + 8, x=-236, y=179, lean=-5, chest=-4, neck=-4, a=(20, 40), b=(30, 44))
    n(BUTT + 14, x=-222, y=179, lean=5, chest=8, neck=12, a=(24, 34), b=(28, 40))
    m(BUTT + 5, x=-388, y=184, lean=22, chest=8, neck=-6, a=(-24, 52), b=(10, 58))
    M.step("f1", BUTT + 4, BUTT + 10, -418, 9)
    M.step("f2", BUTT + 9, BUTT + 15, -322, 9)
    m(BUTT + 10, x=-374, y=184, lean=14, chest=9, neck=-9, a=(-8, 26), b=(44, 4))
    # ---- yuz
    m(HK - 7, a=(2, 36))
    m(HK - 3.5, x=-374, y=190, lean=-2, chest=-8, neck=6, a=(-42, 14), b=(46, 2))
    m(HK - 1.3, a=(0, 32))
    m(HK - .6, x=-341, y=189, lean=20, chest=14, neck=-13, b=(12, 28))
    m(HK, "hit", a=(74, -14))
    M.pin(HK, HK + 1, "1", lambda t: add(H(N, t), (-25, 3, 0)), 3)
    n(HK, x=-222, y=179, lean=5, chest=8, neck=6)
    n(HK + 3, x=-208, y=178, lean=-13, chest=-15, neck=-34, a=(26, 20), b=(34, 26))
    n(HK + 8, x=-206, y=181, lean=0, chest=2, neck=2, a=(24, 24), b=(30, 30))
    N.step("f1", HK + 2, HK + 7, -236, 6)
    # ---- karin
    m(HK + 5, x=-346, a=(30, 14), b=(-6, 40), lean=18, chest=10, neck=-10)
    M.step("f1", HK + 3, HK + 8, -398, 6)
    M.step("f2", HK + 6, GUT2 - 1, -300, 6)
    m(GUT2 - 4, x=-340, y=198, lean=12, chest=2, neck=-6, b=(-30, 38), a=(34, 4))
    m(GUT2, x=-326, y=200, lean=26, chest=18, neck=-20, a=(26, 10))
    m(GUT2, "hit", b=(66, 18))
    M.pin(GUT2, GUT2 + 2, "2", lambda t: add(H_belly(N, t), (-15, 3, 0)), 4)
    n(GUT2, x=-206, y=181, lean=2, chest=4, neck=4)
    n(GUT2 + 3, x=-184, y=178, lean=32, chest=30, neck=20, a=(36, 34), b=(40, 28))
    n(OVER - 2, x=-192, y=188, lean=34, chest=30, neck=20, a=(12, 48), b=(14, 46))
    m(GUT2 + 3, x=-340, y=196, lean=18, chest=12, neck=-8, a=(10, 24), b=(30, 26))
    # ---- tepeden: uzun kurulma
    M.step("f1", GUT2 + 3, GUT2 + 8, -418, 6)
    M.step("f2", GUT2 + 7, GUT2 + 12, -326, 6)
    m(GUT2 + 7, x=-352, y=190, lean=6, chest=0, neck=4, a=(-34, 10), b=(38, 12))
    m(OVER - 5, x=-368, y=188, lean=-10, chest=-14, neck=18, a=(-26, -60), b=(46, -2))
    m(OVER - 3, a=(-28, -61), x=-369, lean=-11)
    m(OVER, x=-346, y=196, lean=27, chest=20, neck=-10, b=(-16, 44))
    m(OVER - 1, a=(34, -64))
    m(OVER, "hit", a=(64, 10))
    M.pin(OVER, OVER + 1, "1", lambda t: add(H(N, t), (-14, -21, 0)), 3)
    m(OVER + 4, x=-360, y=199, lean=28, chest=20, neck=-4, a=(30, 66), b=(-30, 44))
    # I.G yere kapaklanir: once dizleri, sonra elleri
    n(OVER + 2, x=-186, y=202, lean=48, chest=36, neck=30, a=(30, 44), b=(24, 50))
    N.step("f1", OVER + 1, DOWN, -158, 5)
    N.step("f2", OVER, DOWN - 1, -118, 4)
    n(DOWN, x=-180, y=214, lean=58, chest=22, neck=20, a=(26, 62), b=(14, 66))
    n(DOWN + 4, x=-181, y=212, lean=54, chest=18, neck=22)
    n(DOWN + 9, x=-181, y=213, lean=57, chest=21, neck=30)
    N.pin(DOWN, 214, "1", lambda t: (-246, 260, 0), 5, 3)
    N.pin(DOWN - 1, 209, "2", lambda t: (-228, 261, 0), 5, 3)
    # MKR kendi savurmasina takilir, geri geri gider, ellerini dizlerine koyar
    M.step("f1", OVER + 6, OVER + 12, -396, 5)
    m(OVER + 12, x=-362, y=188, lean=22, chest=16, neck=6, a=(14, 66), b=(-8, 66))
    M.step("f2", OVER + 13, OVER + 19, -404, 6)
    M.step("f1", OVER + 19, OVER + 26, -470, 6)
    m(OVER + 19, x=-396, y=184, lean=14, chest=12, neck=10)
    m(OVER + 27, x=-436, y=182, lean=18, chest=14, neck=10)
    M.step("f2", OVER + 27, OVER + 34, -424, 5)
    M.step("f1", OVER + 34, OVER + 40, -492, 5)
    m(OVER + 40, x=-456, y=190, lean=44, chest=28, neck=12, a=(6, 60), b=(20, 60))
    dur(M, 226)
    kn = lambda i: lambda t: add(M.pose(t, False)[0]["k" + i], (0, -9, 0))
    M.pin(OVER + 39, 226, "1", kn("1"), 5, 5)
    M.pin(OVER + 38, 224, "2", kn("2"), 5, 5)
    # ================================================= D: I.G kandan dogrulur
    dur(N, 196)
    n(202, neck=6, chest=16)
    n(206, x=-180, y=212, lean=50, chest=14, neck=-14)
    N.step("f1", 206, 213, -204, 7)
    n(214, x=-178, y=210, lean=42, chest=16, neck=-6, a=(20, 60), b=(20, 56))
    n(222, x=-172, y=190, lean=24, chest=14, neck=2, a=(16, 66), b=(16, 62))
    n(229, x=-158, y=172, lean=-2, chest=2, neck=6, a=(4, 72), b=(8, 70))                # fazla kalkar, sendeler
    N.step("f2", 227, 233, -114, 6)
    n(235, x=-156, y=177, lean=6, chest=7, neck=6, a=(8, 71), b=(12, 69))
    m(234, x=-456, y=178, lean=6, chest=8, neck=2, a=(4, 71), b=(8, 70))
    # ================================================= E: son hamle
    for q, V, P in ((m, M, 0), (n, N, 3)):
        dur(V, 240 + P)
        q(247 + P, neck=-4, a=(20, 40), lean=9)
        q(251, a=(22, 30), b=(26, 22), lean=10, chest=8, neck=-8)
        dur(V, 253, "lean", "chest", "neck")
    dur(M, 253, "x", "y")
    dur(N, 253, "x", "y")
    M.step("f1", 253, 259, -398, 10)
    M.step("f2", 259, 265, -352, 9)
    M.step("f1", 265, 271, -420, 6)
    m(259, x=-430, y=186, lean=18, chest=8, neck=-12, a=(18, 34), b=(34, 20))
    m(262, a=(-8, 36))
    m(266, x=-400, y=188, lean=9, chest=-6, neck=2, a=(-44, 10), b=(42, 4))
    m(X_ - 1.3, a=(0, 32))
    N.step("f2", 253, 259, -208, 10)
    N.step("f1", 259, 265, -252, 9)
    N.step("f2", 265, 271, -184, 6)
    n(259, x=-176, y=186, lean=18, chest=8, neck=-12, b=(18, 34), a=(34, 20))
    n(262, b=(-8, 36))
    n(266, x=-204, y=188, lean=9, chest=-6, neck=2, b=(-44, 10), a=(42, 4))
    n(X_ - 1.3, b=(0, 32))
    for q, V, s, c, o in ((m, M, -1, "a", "b"), (n, N, 1, "b", "a")):
        q(X_, x=MID + s * 74, y=191, lean=17, chest=12, neck=-6, **{o: (-18, 44)})
        q(X_, "hit", **{c: (74, -12)})
        q(X_ + 3, neck=-15, chest=9)
        dur(V, X_ + 17)
        # kollar duser, one yigilirlar, alinlari birbirine dayanir
        q(X_ + 27, x=MID + s * 70, y=192, lean=15, chest=10, neck=2, a=(20, 60), b=(4, 68))
        q(X_ + 36, x=MID + s * 59, y=189, lean=20, chest=8, neck=2, a=(6, 73), b=(2, 74))
        q(X_ + 46, y=195)
        q(X_ + 52, y=190)
    M.pin(X_, X_ + 15, "1", lambda t: add(H(N, t), (-24, -7, 0)), 10)
    N.pin(X_, X_ + 15, "2", lambda t: add(H(M, t), (24, 9, 0)), 10)
    M.carp, N.carp = [HK, GUT2, OVER, BUTT, X_], [GUT, UP, X_]
    for V in (M, N):
        V.build(0, END + 1)
    return E, M, N


def H_belly(P, t):
    return P.pose(t, False)[0]["belly"]


# ------------------------------------------------------------------ zaman: vuruslarda tutus
STOPS = {GUT: 2, UP: 3, BUTT: 3, HK: 2, GUT2: 2, OVER: 3, X_: 4}


def zaman():
    T = []
    for t in range(1, END + 1):
        T += [float(t)] * (1 + STOPS.get(t, 0))
    return T


# ------------------------------------------------------------------ kan ve vurus cizgileri
def kan(M, N):
    """R.draw_blood bicimi: (dogum, x, y, vx, vy, w, renk)."""
    r, out = random.Random(12), []

    def emit(t, p, n, deg, spread, v0, v1, w0=2.0, w1=4.6):
        for _ in range(n):
            a, v = math.radians(r.gauss(deg, spread)), r.uniform(v0, v1)
            out.append((t + r.random() * .8, p[0] + r.uniform(-4, 4), p[1] + r.uniform(-3, 3), v * math.cos(a), v * math.sin(a), r.uniform(w0, w1), R.BLOOD if r.random() < .75 else R.BLOOD_D))
    h = lambda P, t, x=0, y=0: add(P.pose(t)[0]["head"], (x, y, 0))
    emit(GUT + 1, h(M, GUT + 1, 14, 8), 3, 20, 20, 2, 5)
    emit(UP + 1, h(M, UP + 1, 8, 8), 11, -80, 32, 4, 12)
    emit(BUTT + 1, h(N, BUTT + 1, -10, 6), 10, -60, 34, 4, 11)
    emit(HK + 1, h(N, HK + 1, -6, 6), 10, -25, 26, 4, 12)
    emit(GUT2 + 1, h(N, GUT2 + 1, -14, 10), 5, 160, 24, 2, 6)
    emit(OVER + 1, h(N, OVER + 1, -8, 10), 11, 150, 34, 3, 10)
    emit(X_ + 1, h(M, X_ + 1, 4, 10), 8, -130, 30, 3, 10)
    emit(X_ + 1, h(N, X_ + 1, -4, 10), 9, -50, 30, 3, 10)
    for t in range(6, END, 11):                                # I.G'nin yaralari damlar
        J = F.IgView(N, t).J
        i, j, u, _, _ = R.WOUNDS[(t * 5) % 4]
        emit(t, lerp(J[i], J[j], u), 1, 90, 4, .2, .6, 3, 4)
    for t in list(range(KNEE + 2, KNEE + 14, 4)) + [X_ + 8, X_ + 14, X_ + 22, X_ + 33, X_ + 47]:
        emit(t, h(M, t, 12, 14), 1, 90, 4, .2, .6, 3, 4)       # MKR'nin agzindan
    for t in list(range(DOWN + 3, 212, 5)) + [X_ + 11, X_ + 19, X_ + 40]:
        emit(t, h(N, t, -12, 14), 1, 90, 4, .2, .6, 3, 4.4)
    return out


def vurus(dr, p, age, size, seed, d=None):
    """Kisa kalem cizgileri, 3 kare."""
    if not 0 <= age < 3:
        return
    r, c = random.Random(seed), dr.cam.proj(dr.cam.view(p))
    s = size * dr.cam.f / 1600
    for i in range(7):
        a = math.tau * (i + r.uniform(-.35, .35)) / 7 if d is None else d + (i - 3) * .32 + r.uniform(-.1, .1)
        f0, f1 = ((.42, 1.0), (.8, 1.3), (1.2, 1.45))[int(age)]
        L = s * r.uniform(.7, 1.3)
        A.needle(dr, (c[0] + L * f0 * math.cos(a), c[1] + L * f0 * math.sin(a)), (c[0] + L * f1 * math.cos(a), c[1] + L * f1 * math.sin(a)), (4.6, 3.8, 2.6)[int(age)], BLACK, 6, .8)


def savrulma(dr, P, h, t, col, n=5, dt=.45, w=11):
    """Yumrugun arkasinda incelen dolu kuyruk (elin gercek yolu)."""
    X = [P.pose(t - dt * q)[0][h] for q in range(n, -1, -1)]
    for q in range(n):
        dr.seg(X[q], X[q + 1], max(1, w * (q / n) ** 1.4), col, wb=max(1, w * ((q + 1) / n) ** 1.4), parts=4)


def yer_izi(dr, x, seed, n=4, d=1, col=CIZ):
    r = random.Random(seed)
    for _ in range(n):
        x0, L, a = x + d * r.uniform(0, 16), r.uniform(6, 17), r.uniform(.1, .7)
        dr.seg((x0, 263, 0), (x0 + d * L * math.cos(a), 263 - L * math.sin(a), 0), 2.6, col, wb=.8, parts=3)


HITS = [(GUT, lambda M, N: add(H_belly(M, GUT), (4, 0, 0)), 46, math.pi, 5), (UP, lambda M, N: add(M.pose(UP)[0]["head"], (4, 8, 0)), 58, -math.pi / 2, 7),
        (BUTT, lambda M, N: lerp(M.pose(BUTT)[0]["head"], N.pose(BUTT)[0]["head"], .5), 60, -math.pi / 2, 7), (HK, lambda M, N: add(N.pose(HK)[0]["head"], (0, 0, 0)), 54, 0, 6),
        (GUT2, lambda M, N: add(H_belly(N, GUT2), (-4, 0, 0)), 46, 0, 5), (OVER, lambda M, N: add(N.pose(OVER)[0]["head"], (-2, -4, 0)), 62, -math.pi / 2, 7),
        (X_, lambda M, N: (MID, 118, 0), 1, 0, 10)]
KACIS = ((MISS - 1, MISS + 3, "M", "h1"), (UP, UP + 3, "N", "h1"), (HK - 1, HK, "M", "h1"), (OVER - 1, OVER, "M", "h1"), (BUTT - 1, BUTT + 1, "N", "h1"))


def camera(t, i, I):
    kick = (0, 0)
    for h, _, _, _, a in HITS:
        q = i - I[h] - (5 if h == X_ else 1)                   # sarsinti hep darbe karesinden SONRA
        if 0 <= q < 7:
            v = a * math.exp(-q / 1.7) * (-1) ** q
            kick = (kick[0] + v, kick[1] - .6 * v)
    if DOWN <= t < DOWN + 5:
        v = 4 * math.exp(-(t - DOWN) / 1.5) * (-1) ** int(t)
        kick = (v * .4, v)
    if t < SB:
        return Z.cam_at(-316, 142, .72, 0, kick)
    if t < SC:
        return Z.cam_at(-334, 158, 1.02, 0, kick)
    if t < SD:
        return Z.cam_at(-310, 158, .95, 0, kick)
    if t < SE:
        return Z.cam_at(-186, 180, 1.34, 0, kick)
    if t < SF:
        return Z.cam_at(-306, 146, .82, 0, kick)
    if t < SG:
        return Z.cam_at(MID, 148, 1.2, 0, kick)
    return Z.cam_at(MID, 144, .86, 0, kick)


def ig_ciz(dr, N, t):
    R.draw_ig(dr, F.IgView(N, t), 999)
    if t >= BUTT:                                              # burnu kanar
        J = N.pose(t)[0]
        h, u = J["head"], Q.norm(Q.sub(J["head"], J["chest"]))
        f = (u[1], -u[0], 0)                                   # yuzunun baktigi yon (sola)
        a = add(add(h, f, 15), u, 1)
        dr.seg(a, add(add(a, u, -12), f, -2), 3.4, R.BLOOD, wb=2, parts=2)


def govde(dr, J):
    """Yarasiz duz siluet (siyah-beyaz kareler icin)."""
    for a, b in (("hip", "belly"), ("belly", "chest"), ("chest", "head"), ("chest", "e1"), ("e1", "h1"), ("chest", "e2"), ("e2", "h2"), ("hip", "k1"), ("k1", "f1"), ("hip", "k2"), ("k2", "f2")):
        dr.seg(J[a], J[b], 14, WHITE)
    dr.dot(J["head"], 40, WHITE)


def mkr_ciz(dr, M, t):
    A.mkr(dr, *M.pose(t), BLACK, None)
    mkr_yara(dr, M, t)


def mkr_yara(dr, M, t):
    if t >= UP and not isinstance(dr, A.Mono):                 # agzi kanar, kasinda kesik
        J = M.pose(t)[0]
        h, u = J["head"], Q.norm(Q.sub(J["head"], J["chest"]))
        f = (-u[1], u[0], 0)                                   # saga bakar
        a = add(add(h, f, 14), u, -8)
        dr.seg(a, add(add(a, u, -8), f, -3), 3.6, R.BLOOD, wb=2, parts=2)
        if t >= X_:
            dr.seg(add(add(h, f, 4), u, 13), add(add(h, f, 14), u, 5), 3.2, R.BLOOD)


def zemin(dr, E, S, t):
    base, _, _, pieces, fall, drips = E
    s = F.END + t
    c = float(R.END) + s
    R.settled(dr, base, c)
    F.draw_pieces(dr, pieces, s)
    x, y, a = fall.at(s - F.DROP)
    d = (math.cos(a), math.sin(a), 0.0)
    F.stub(dr, (x, y, 0.0), d, (-d[1], d[0], 0.0))
    R.draw_scraps(dr, base[7], c)
    R.draw_blood(dr, base[6], c)
    R.draw_blood(dr, drips, s)
    R.draw_blood(dr, S, t)


def frame(W_, t, i, I):
    E, M, N, S = W_
    cam = camera(t, i, I)
    n = i - I[X_]
    if t == X_ and n < 4:                                      # dort kare siyah-beyaz; kamera sabit
        ink = WHITE if n % 2 == 0 else BLACK
        dr = A.Mono(Z.cam_at(MID, 148, 1.2), ink)
        r = random.Random(20 + n)
        P = dr.cam.proj(dr.cam.view((MID, 122, 0)))
        dr.raw = True
        for q in range(34):
            a = math.tau * (q + r.uniform(-.4, .4)) / 34
            r0 = r.uniform(118, 175)
            A.needle(dr, (P[0] + r0 * math.cos(a), P[1] + r0 * .8 * math.sin(a)), (P[0] + 420 * math.cos(a), P[1] + 420 * math.sin(a)), r.uniform(3, 11), ink, 7)
        dr.raw = False
        govde(dr, N.pose(t)[0])
        A.mkr(dr, *M.pose(t), BLACK, None)
        return Frame(dr.items, tween=1, background=Z.BG_BLACK if ink == WHITE else 0, camera=None)
    dr = Q.Draw(cam)
    zemin(dr, E, S, t)
    for a, b, who, h in KACIS:
        if a <= t <= b:
            savrulma(dr, M if who == "M" else N, h, t, BLACK if who == "M" else D.IG_COL)
    on = (GUT - 6 <= t < KNEE)                                 # vuran one cizilir
    for w in ((mkr_ciz, M), (ig_ciz, N)) if on else ((ig_ciz, N), (mkr_ciz, M)):
        w[0](dr, w[1], t)
    if X_ <= t < X_ + 18:                                      # I.G'nin yumrugu MKR'nin yuzunun ustunde gorunur
        J = N.pose(t)[0]
        dr.seg(lerp(J["e2"], J["h2"], .72), J["h2"], 14, D.IG_COL)
    if UP + 14 <= t < UP + 20:                                 # kanda kayan ayak
        yer_izi(dr, M.v("f2x", t), int(t), 5, 1, R.BLOOD)
    for t0, x, d in ((KNEE + 1, -470, -1), (KNEE + 1, -392, 1), (DOWN, -262, -1), (DOWN, -186, 1), (BUTT - 3, -508, -1)):
        if t0 <= t < t0 + 3:
            yer_izi(dr, x, int(t0) + d, 5, d)
    for V in (M, N):                                           # agir basan adimlar
        for f in ("f1", "f2"):
            y0, y1 = V.v(f + "y", t - 1), V.v(f + "y", t)
            if y1 > G - .3 > y0 + .3 or (y1 > G - .3 and V.v(f + "y", t - 2) < G - 1.5):
                yer_izi(dr, V.v(f + "x", t) - 6, int(t * 7), 2, 1)
                yer_izi(dr, V.v(f + "x", t) + 6, int(t * 5), 2, -1)
    for h, fn, sz, d, _ in HITS[:-1]:
        vurus(dr, fn(M, N), i - I[h], sz, h, d)
    return Frame(dr.items, tween=1, background=0, camera=None)


def setup():
    E, M, N = acts()
    return E, M, N, kan(M, N)


def frames_new():
    W_, T = setup(), zaman()
    I = {h: T.index(float(h)) for h in STOPS}
    return [frame(W_, t, i, I) for i, t in enumerate(T)]


if __name__ == "__main__":
    out = os.path.join(D.ROOT, "cikti", "MKR_vs_IG_deneme.piv")
    anim = Animation.load_piv(out)
    old = anim.frames[:N0]
    assert len(old) == N0
    anim.frames = old + frames_new()
    anim.save_piv(out)
    assert Animation.load_piv(out).to_bytes() == anim.to_bytes()
    T = zaman()
    print(out, len(anim.frames), "kare; yeni", N0 + 1, "-", len(anim.frames), f"({len(T) / 18:.1f} sn)")
    for n in ("SB", "GUT", "UP", "KNEE", "SC", "BUTT", "HK", "GUT2", "OVER", "DOWN", "SD", "SE", "X_", "SG"):
        print(n, N0 + 1 + T.index(float(globals()[n])), end=" | ")
