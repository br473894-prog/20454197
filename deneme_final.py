"""
MKR vs I.G – deneme, 10. bolum: SON (kare 2491'den itibaren). Kullanici "sen sec" dedi: I.G ayakta kalir.

Alin alina. MKR son bir yumruk daha atar, gucu yetmez: yumruk I.G'nin gogsune yalnizca dokunur ve kayar. Kicustu duser,
kalkmaya calisir, eli kayar. I.G ona elini uzatir: "JOIN ME" (hikayenin basindaki teklif, bu sefer I.G'den).
MKR elini uzatir; tam degecekken virus silinmeye baslar. I.G yakalamaya atilir, avucunda piksel kalir.

    python3 deneme_final.py   -> cikti/MKR_vs_IG_deneme.piv (ilk 2490 kare aynen kalir)
Zaman: T0 = onceki bolumun sonu; bu dosyada anlar T0'a goredir.
"""
import math
import os
import random

import deneme as D
import deneme_seri as Q
import deneme_son as Z
import deneme_sonuc as R
import deneme_yumruk as Y
from kj_motor import FONT, _pts
from pivot_format import Animation, Frame

G, sm, lerp, add = 265.0, Q.smooth, Q.lerp, Q.add
BLACK, WHITE = (0, 0, 0), (255, 255, 255)
N0, T0 = 2490, Y.END
TAP, FALL, SIT, TRY, SLIP, HAND, DZ, GRAB, WIDE, END = 38, 55, 67, 86, 98, 134, 180, 203, 252, 298
EL = (-371.0, 163.0, 0.0)                                      # I.G'nin uzattigi el


class Son(Y.Dov):
    """Oturan figurde diz yukari bakar: diz yonu govdenin onune gore."""

    def pose(self, t, pins=True):
        O, h1, dv = super().pose(t, pins)
        a = math.radians(min(0.0, self.v("lean", t)))
        f, z = O["fw"][0], O["fw"][2]
        if a < -.05:
            for n in "12":
                O["k" + n], O["f" + n] = Q.ik3(O["hip"], (self.v("f" + n + "x", t), self.v("f" + n + "y", t), 0.0), 50, 50, (f * math.cos(a), math.sin(a), z * math.cos(a)))
        return O, h1, dv


def devam(face, P):
    M, s = Son(face), 1 if face < 0 else -1
    M.k(T0, **{n: P.v(n, T0) for n in P.ch})

    def k(t, kind="m", **q):
        w = {n: v for n, v in q.items() if n not in ("a", "b")}
        for c, h in (("a", "h1"), ("b", "h2")):
            if c in q:
                w[h + "x"], w[h + "y"] = s * q[c][0], q[c][1]
        M.k(T0 + t, kind, **w)
    M.adim = lambda f, a, b, x, lift=8: M.step(f, T0 + a, T0 + b, x, lift)
    M.tut = lambda a, b, n, fn, out=3.0, inn=2.0: M.pin(T0 + a, T0 + b, n, lambda t: fn(t - T0), out, inn)
    M.dur = lambda t, *n: Y.dur(M, T0 + t, *n)
    return M, k


def acts():
    W_ = Y.setup()
    M, m = devam(-1, W_[1])
    N, n = devam(1, W_[2])
    J = lambda P, j: lambda t: P.pose(T0 + t, False)[0][j]
    # ================================================= son yumruk: dokunur, kayar
    M.dur(12)
    m(18, a=(2, 60))
    m(26, a=(-24, 38), lean=17, chest=5)
    m(30, a=(-26, 35), x=-364)
    m(TAP, a=(44, 12), lean=16, chest=8, x=-368, y=190)
    M.tut(TAP, FALL - 2, "1", lambda t: add(J(N, "chest")(t), (-12, 9 + 34 * sm(TAP + 6, FALL - 2, t), 0)), 5, 9)
    m(FALL - 6, y=196, lean=14, chest=12, neck=14, x=-369)
    # ---- dizleri cozulur, geri devrilir
    m(FALL, y=205, x=-368, lean=6, chest=6, neck=14, a=(40, 30), b=(10, 60))
    M.adim("f1", FALL - 1, SIT - 2, -384, 12)
    m(FALL + 6, y=228, x=-396, lean=-10, chest=2, neck=4, a=(44, -4), b=(38, 6))
    m(SIT, "hit", y=257)
    m(SIT, x=-426, lean=-26, chest=2, neck=-4, a=(10, 50), b=(20, 40))
    m(SIT + 3, y=251, lean=-20, neck=16)
    m(SIT + 7, y=257, lean=-23, chest=8, neck=16, a=(-34, 60), b=(-20, 64))
    m(SIT + 13, neck=30, chest=12)
    M.adim("f2", SIT - 3, SIT + 5, -366, 5)
    yer = lambda x: lambda t: (x, 260, 0)
    M.tut(SIT + 4, SLIP - 1, "1", yer(-468), 3, 4)
    M.tut(SIT + 5, HAND + 40, "2", yer(-462), 4, 4)
    # ---- kalkmaya calisir, eli kanda kayar
    M.dur(TRY - 2)
    m(TRY + 7, y=248, x=-425, lean=-13, chest=12, neck=2)
    m(SLIP - 2, y=246, x=-424, lean=-11, chest=13, neck=0)
    m(SLIP + 4, "hit", y=257)
    m(SLIP + 4, x=-428, lean=-28, chest=6, neck=4)
    m(SLIP + 8, y=257, lean=-25, chest=9, neck=20)
    m(SLIP + 14, neck=32, lean=-24, chest=12)
    m(SLIP - 1, a=(-46, 58))
    m(SLIP + 3, a=(-62, 40))
    m(SLIP + 9, a=(-30, 62))
    M.tut(SLIP + 9, HAND + 13, "1", yer(-476), 6, 5)
    # ---- ele bakar, uzanir; yarida bir an durur
    M.dur(HAND)
    m(HAND + 8, neck=-14, chest=8, lean=-23)
    M.dur(HAND + 13)
    m(HAND + 20, a=(6, 44), neck=-10)
    m(HAND + 26, a=(20, 18), lean=-20)
    m(HAND + 31, a=(21, 16), lean=-20)
    m(HAND + 41, a=(50, -20), lean=-10, chest=10, neck=-10, x=-427)
    M.tut(HAND + 42, END, "1", lambda t: (EL[0] - 18, EL[1] + 9, 0), 3, 8)
    M.dur(DZ + 1)
    m(DZ + 7, neck=4)                                          # eline bakar
    m(DZ + 11, neck=4)
    m(DZ + 17, neck=-14)                                       # sonra I.G'ye
    # ================================================= I.G
    N.dur(TAP - 2)
    n(TAP + 3, lean=17, x=-242)
    n(TAP + 9, lean=19, neck=12, x=-243)
    N.dur(FALL - 1)
    n(FALL + 6, x=-253, y=190, lean=27, chest=14, neck=0, a=(26, 48), b=(-4, 66))                       # dayandigi sey gidince one tokezler
    N.adim("f1", FALL + 2, FALL + 9, -292)
    N.adim("f2", FALL + 7, FALL + 15, -214, 6)
    n(FALL + 14, x=-262, y=186, lean=20, chest=14, neck=8, a=(14, 66), b=(16, 56))
    n(FALL + 24, x=-256, y=177, lean=10, chest=10, neck=12, a=(8, 71), b=(18, 52))
    N.tut(FALL + 22, HAND - 14, "2", lambda t: add(J(N, "belly")(t), (-13, -4, 0)), 6, 6)
    n(TRY + 6, neck=8)
    n(SLIP + 6, neck=14)
    N.dur(SLIP + 12)
    N.adim("f1", SLIP + 13, SLIP + 21, -304, 7)
    N.adim("f2", SLIP + 20, SLIP + 28, -228, 6)
    n(SLIP + 21, x=-262, y=183, lean=13, chest=10, neck=12)
    n(SLIP + 28, x=-270, y=178, lean=10, chest=9, neck=14, a=(6, 72), b=(12, 60))
    n(HAND - 2, a=(38, 46), lean=22)
    n(HAND + 6, x=-274, y=182, lean=31, chest=15, neck=0, a=(60, 30), b=(-2, 72))
    N.tut(HAND + 8, DZ + 12, "1", lambda t: EL, 6, 8)
    N.dur(DZ + 5)
    n(DZ + 9, neck=-6)
    N.dur(DZ + 13)
    # ---- yakalamaya atilir, avucu bosta kapanir
    n(DZ + 17, x=-268, lean=28)
    n(GRAB, x=-298, y=192, lean=40, chest=20, neck=-14, a=(66, 38), b=(-20, 64))
    N.adim("f2", DZ + 16, GRAB, -240, 6)
    n(GRAB + 5, x=-296, y=190, lean=38, chest=19, neck=-8)
    N.dur(GRAB + 18)
    n(GRAB + 28, x=-286, y=181, lean=18, chest=13, neck=20, a=(40, 22), b=(4, 72))                       # avucuna bakar
    N.dur(GRAB + 40)
    n(WIDE + 6, x=-280, y=174, lean=4, chest=6, neck=10, a=(6, 73), b=(4, 73))
    n(WIDE + 18, neck=-22, chest=0, lean=0, y=172)             # yukari bakar
    for V in (M, N):
        V.carp = []
        V.build(T0, T0 + END + 1)
    return W_, M, N


# ------------------------------------------------------------------ pikseller
H_ = 11.0


def kare(dr, x, y, s, col):
    """Dolu kare: ortada kalin dolgu, kenarlarda ince cizgi."""
    if s < 1.2:
        return
    z = lambda a, b: (x + a, y + b, 0.0)
    if s < 4:
        dr.seg(z(-s * .2, 0), z(s * .2, 0), s, col)
        return
    h = s * .22
    m = s / 2 - h / 2
    dr.seg(z(-s * .1, 0), z(s * .1, 0), s * .78, col)
    for a, b in (((-m, -m), (m, -m)), ((m, -m), (m, m)), ((m, m), (-m, m)), ((-m, m), (-m, -m))):
        dr.seg(z(*a), z(*b), h, col)


# (uc, uc, yaricap, dagilmaya basladigi an - DZ): once uzattigi el, en son basi
KEM = (("e1", "h1", 7, 1), ("chest", "e1", 7, 6), ("k2", "f2", 7, 9), ("k1", "f1", 7, 11), ("hip", "k2", 7, 13), ("hip", "k1", 7, 14), ("e2", "h2", 7, 14),
       ("chest", "e2", 7, 16), ("hip", "belly", 7, 17), ("belly", "chest", 7, 19), ("chest", "head", 7, 21), ("head", "head", 20, 23))


def hucre(p, q, r):
    """Bir uzvun kapladigi izgara kareleri."""
    out = []
    for i in range(int((min(p[0], q[0]) - r) / H_) - 1, int((max(p[0], q[0]) + r) / H_) + 2):
        for j in range(int((min(p[1], q[1]) - r) / H_) - 1, int((max(p[1], q[1]) + r) / H_) + 2):
            x, y = i * H_, j * H_
            dx, dy = q[0] - p[0], q[1] - p[1]
            u = max(0, min(1, ((x - p[0]) * dx + (y - p[1]) * dy) / max(1e-6, dx * dx + dy * dy)))
            if math.hypot(x - p[0] - u * dx, y - p[1] - u * dy) < r:
                out.append((x, y))
    return out


def dagilma(M):
    """[(x, y, gorunme ani, kopma ani, vx, vy, omur)]: uzuvlar sirayla karelere ayrilir, kareler tek tek kopar."""
    r, L, dolu = random.Random(6), [], set()
    for a, b, w, t0 in KEM:
        J = M.pose(T0 + DZ + t0)[0]
        h = J[b] if (a, b) == ("e1", "h1") else J[a]
        for x, y in hucre(J[a], J[b], w):
            if (x, y) in dolu:
                continue
            dolu.add((x, y))
            L.append((x, y, DZ + t0, DZ + t0 + math.dist((x, y), h[:2]) * .1 + r.uniform(0, 7), r.uniform(-.5, 1.1), -r.uniform(1.0, 2.6), r.uniform(46, 88)))
    return L


def pikseller(dr, L, t):
    for q, (x, y, tg, t0, vx, vy, omur) in enumerate(L):
        a = max(0.0, t - t0)
        if t < tg or a > omur:
            continue
        k = 1 - (a / omur) ** 1.6
        e = a * a / (a + 5)                                    # yavas kopar, sonra hizlanir
        kare(dr, x + vx * e + 5 * math.sin(a * .11 + q) * sm(0, 12, a), y + vy * e - .014 * e * e, H_ * (.92 * k + .06), BLACK)


def silinen(dr, M, L, t):
    """Henuz sirasi gelmeyen uzuvlar duz cizilir, gelenler kareye doner."""
    J = M.pose(T0 + t)[0]
    for a, b, w, t0 in KEM:
        if t < DZ + t0:
            if a == b:
                dr.dot(J[a], 40, BLACK)
            else:
                dr.seg(J[a], J[b], 14, BLACK)
    if t < DZ + KEM[-1][3]:
        Y.mkr_yara(dr, M, T0 + t)
    pikseller(dr, L, t)


def avuc(dr, N, t):
    """I.G'nin avucunda kalan tek kare; sonra o da yukselip gider."""
    if t < GRAB + 6:
        return
    J, a = N.pose(T0 + min(t, WIDE - 4))[0], max(0.0, t - (WIDE - 4))
    x, y = J["h1"][0] - 4, J["h1"][1] - 12
    kare(dr, x + 8 * math.sin(a * .09), y - 2.3 * a * a / (a + 6), 9 * (1 - .35 * sm(0, 46, a)), BLACK)


# ------------------------------------------------------------------ yazi
def yazi(dr, s, x, y, b, n):
    """El yazisi gibi ince firca harf (dunya); n: kac harf yazildi."""
    u = b / 6.0
    for i, c in enumerate(s[:max(0, int(n))]):
        for st in FONT[c]:
            P = [(x + i * b * .95 + (px + (6 - py) * .2) * u, y + py * u, 0.0) for px, py in _pts(st)]
            for p, q in zip(P, P[1:]):
                dr.seg(p, q, b * .17, BLACK)


# ------------------------------------------------------------------ kare
def camera(t):
    k = (0, 0)
    if SIT <= t < SIT + 6:
        v = 3.5 * math.exp(-(t - SIT) / 1.5) * (-1) ** int(t)
        k = (v * .4, v)
    if t < 13:
        return Z.cam_at(Y.MID, 144, .86, 0, k)
    if t < FALL + 3:
        return Z.cam_at(-302, 152, 1.22, 0, k)
    if t < HAND + 2:
        return Z.cam_at(-350, 156, .98, 0, k)
    if t < WIDE:
        return Z.cam_at(-362, 160, 1.24, 0, k)
    return Z.cam_at(-330, 118, .64, 0, k)


def frame(W_, M, N, L, S, t):
    dr = Q.Draw(camera(t))
    Y.zemin(dr, W_[0], W_[3], T0 + t)
    R.draw_blood(dr, S, t)
    if t < DZ:
        Y.ig_ciz(dr, N, T0 + t)
        Y.mkr_ciz(dr, M, T0 + t)
    else:
        silinen(dr, M, L, t)
        Y.ig_ciz(dr, N, T0 + t)
        avuc(dr, N, t)
    if TAP - 1 <= t < FALL:                                    # MKR'nin yumrugu I.G'nin gogsunun ustunde gorunur
        J = M.pose(T0 + t)[0]
        dr.seg(J["e1"], J["h1"], 14, BLACK)
    for t0, x, d in ((SIT, -440, -1), (SIT, -412, 1), (SLIP, -480, -1), (SLIP + 4, -440, -1), (SLIP + 4, -414, 1)):
        if t0 <= t < t0 + 3:
            Y.yer_izi(dr, x, int(t0) + d, 5, d, R.BLOOD)
    if HAND + 4 <= t < DZ - 2:
        yazi(dr, "JOIN ME", -346, 50, 16, (t - HAND - 3) / 1.6)
    return Frame(dr.items, tween=1, background=0, camera=None)


def damla(M, N):
    r, out = random.Random(31), []
    for t in range(8, END, 12):
        J = Y.F.IgView(N, T0 + t).J
        i, j, u, _, _ = R.WOUNDS[(t * 5) % 4]
        p = lerp(J[i], J[j], u)
        out.append((t + .4, p[0], p[1], r.uniform(-.2, .2), .5, 3.6, R.BLOOD))
    for t in (16, 27, 41, 50, 76, 83, 110, 118, 126):
        h = M.pose(T0 + t)[0]["head"]
        out.append((t + .2, h[0] + 12, h[1] + 14, .1, .5, 3.6, R.BLOOD))
    return out


def frames_new():
    W_, M, N = acts()
    L, S = dagilma(M), damla(M, N)
    return [frame(W_, M, N, L, S, float(t)) for t in range(1, END + 1)]


if __name__ == "__main__":
    out = os.path.join(D.ROOT, "cikti", "MKR_vs_IG_deneme.piv")
    anim = Animation.load_piv(out)
    old = anim.frames[:N0]
    assert len(old) == N0
    new = frames_new()
    anim.frames = old + new
    anim.save_piv(out)
    assert Animation.load_piv(out).to_bytes() == anim.to_bytes()
    print(out, len(anim.frames), "kare; yeni", N0 + 1, "-", len(anim.frames), f"({len(new) / 18:.1f} sn)")
