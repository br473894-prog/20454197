"""
MKR vs I.G – deneme, 11. bolum: IZ (kare 2789'dan itibaren). Kisa kapanis: MKR geri donecek.

I.G basini egip arkasini doner, topallayarak gider. MKR'yi yakalamaya calistigi elinde siyah bir kare kalmistir; kareler
cogalip kolundan yukari tirmanir. Karanlik; beyaz bir kare imlec gibi yanip soner ve yazar: "MKR: I'M IN."
("JOIN ME" teklifinin cevabi: hem "varim" hem "icerideyim".)

    python3 deneme_iz.py   -> cikti/MKR_vs_IG_deneme.piv (ilk 2788 kare aynen kalir)
"""
import math
import os
import random

import deneme as D
import deneme_final as S_
import deneme_seri as Q
import deneme_son as Z
import deneme_sonuc as R
import deneme_yumruk as Y
from kj_motor import FONT, _pts
from pivot_format import Animation, Frame

G, sm, lerp, add = 265.0, Q.smooth, Q.lerp, Q.add
BLACK, WHITE = (0, 0, 0), (255, 255, 255)
N0, T0 = 2788, S_.T0 + S_.END
DON, YAKIN, TIK, BAK, SILK, YAY, KARA, YAZ, END = 20, 52, 80, 88, 109, 124, 150, 164, 216


def acts():
    W_, M, P = S_.acts()
    N = S_.Son(1)
    N.k(T0, **{c: P.v(c, T0) for c in P.ch})
    n = lambda t, kind="m", **q: N.k(T0 + t, kind, **q)
    dur = lambda t, *c: Y.dur(N, T0 + t, *c)
    adim = lambda f, a, b, x, lift=8: N.step(f, T0 + a, T0 + b, x, lift)
    # ---- basini egar, doner (gercek donus: kemikler kameradan gecer)
    dur(5)
    n(15, neck=20, chest=9, lean=4)
    dur(DON)
    n(DON + 11, yaw=0, neck=14, lean=7, chest=8, x=-268, y=175, h1x=10, h1y=71, h2x=12, h2y=54)
    N.pin(T0 + DON + 9, T0 + YAY + 4, "2", lambda t: add(N.pose(t, False)[0]["belly"], (13, -4, 0)), 6, 6)
    # ---- topallar: 2. bacak yarali, agirlik ona binince govde coker
    adim("f1", 32, 42, -196, 9)
    n(37, x=-246, y=176)
    n(43, x=-222, y=174, h1x=-13, h1y=70)
    adim("f2", 45, 53, -154, 5)
    n(49, x=-198, y=177)
    n(54, x=-176, y=183, lean=13, h1x=15, h1y=69)
    adim("f1", 55, 65, -106, 9)
    n(60, x=-146, y=178, lean=10)
    n(66, x=-126, y=174, lean=7, h1x=-10, h1y=71)
    adim("f2", 68, 76, -74, 5)
    n(72, x=-108, y=177)
    n(78, x=-94, y=175, lean=6, h1x=5, h1y=73, neck=14, chest=8)
    # ---- elindeki tiki fark eder
    dur(TIK + 2)
    n(BAK, neck=27, chest=10)
    n(BAK + 3, h1x=8, h1y=68)
    n(BAK + 13, h1x=43, h1y=21, neck=16, lean=4, x=-95)
    # ---- iki kez silkeler, gitmez
    dur(SILK)
    n(SILK + 4, h1x=36, h1y=50, neck=20)
    n(SILK + 7, h1x=46, h1y=13)
    n(SILK + 11, h1x=36, h1y=48)
    n(SILK + 15, h1x=45, h1y=14, neck=12)
    # ---- kolundan tirmanir: geri kacar, obur eliyle bilegini tutar
    adim("f1", YAY + 3, YAY + 10, -136, 8)
    n(YAY + 3, x=-95, lean=4, chest=8)
    n(YAY + 11, x=-110, y=177, lean=-9, chest=-3, neck=-2, h1x=51, h1y=6)
    adim("f2", YAY + 13, YAY + 20, -96, 6)
    n(YAY + 22, x=-119, y=179, lean=-13, chest=-6, neck=-10, h1x=53, h1y=0)
    n(YAY + 5, h2x=14, h2y=50)
    N.pin(T0 + YAY + 14, T0 + END, "2", lambda t: (lambda J: lerp(J["e1"], J["h1"], .42))(N.pose(t, False)[0]), 6, 6)
    N.carp = []
    N.build(T0, T0 + END + 1)
    return W_, M, P, N


# ------------------------------------------------------------------ I.G (donebilen)
def ig(dr, N, t):
    J = N.pose(T0 + t)[0]
    c = math.cos(math.radians(N.v("yaw", T0 + t)))
    z = lambda p: (p[0], p[1], 0.0)
    B = lambda a, b: dr.seg(z(J[a]), z(J[b]), 14, D.IG_COL)
    far, near = ("1", "2") if c < 0 else ("2", "1")
    for a, b in (("chest", "e" + far), ("e" + far, "h" + far), ("hip", "k1"), ("k1", "f1"), ("hip", "belly"), ("belly", "chest"), ("chest", "head"), ("hip", "k2"), ("k2", "f2")):
        B(a, b)
    dr.dot(z(J["head"]), 40, D.IG_COL)
    B("chest", "e" + near)
    B("e" + near, "h" + near)
    V = Y.F.IgView(N, T0 + t).J
    for a, b, u, deg, L_ in R.WOUNDS:                          # kemige bagli kesikler
        p, d = lerp(V[a], V[b], u), math.atan2(V[b][1] - V[a][1], V[b][0] - V[a][0]) + math.radians(deg)
        v = (math.cos(d) * L_ / 2, math.sin(d) * L_ / 2)
        for f0, f1, w in ((-1, 0, 1.6), (0, 1, 4)):
            dr.seg((p[0] + v[0] * f0, p[1] + v[1] * f0, 0), (p[0] + v[0] * f1, p[1] + v[1] * f1, 0), w, R.BLOOD, wb=5.6 - w)
    h = z(J["head"])                                           # yuzdeki izler donusle birlikte kayar
    dr.seg((h[0] - 2 * c, h[1] - 14, 0), (h[0] - 14 * c, h[1] + 1, 0), 3.4, R.BLOOD)
    u = Q.norm(Q.sub(h, z(J["chest"])))
    f = (u[1] * -c, -u[0] * -c, 0)
    a = add(add(h, f, 15), u, 1)
    dr.seg(a, add(add(a, u, -12), f, -2), 3.4, R.BLOOD, wb=2, parts=2)
    return J, c


# ------------------------------------------------------------------ virus
def virus():
    """[(kemik, u, yan, boy, dogum)]: kemige bagli kareler; elden omza, sonra govdeye."""
    r = random.Random(4)
    L = [("e1", "h1", .98, 0, 8, DON + 6), ("e1", "h1", .80, 3.5, 7, SILK - 9), ("e1", "h1", .86, -4, 7, SILK - 4)]

    def kol(a, b, n, t0, t1, geri=False, w=3.6, uc=1.0):
        for i in range(n):
            for s in (-1, 1):
                u = (i + .5) / n * uc
                k = u if geri else 1 - u
                L.append((a, b, u, s * w + r.uniform(-1, 1), r.uniform(7.5, 9.5), t0 + (t1 - t0) * k + r.uniform(-1, 1.5)))
    kol("e1", "h1", 7, SILK + 13, YAY + 13, uc=1.13)
    kol("chest", "e1", 6, YAY + 12, YAY + 21)
    kol("belly", "chest", 5, YAY + 20, YAY + 25)
    kol("chest", "head", 3, YAY + 21, YAY + 24, True)
    return L


def tirman(dr, L, J, t):
    for a, b, u, yan, boy, t0 in L:
        if t < t0 or (u > .97 and TIK <= t < TIK + 3):         # ilk kare bir kez yanip soner
            continue
        p, q = J[a], J[b]
        d = Q.norm((q[0] - p[0], q[1] - p[1], 0))
        k = min(1.0, .5 + (t - t0) * .3)
        S_.kare(dr, p[0] + (q[0] - p[0]) * u - d[1] * yan, p[1] + (q[1] - p[1]) * u + d[0] * yan, boy * k, BLACK)


# ------------------------------------------------------------------ karanlik
METIN, B_, X0, Y0 = "MKR: I'M IN.", 24.0, -106.0, 138.0
GEN = {"'": .42, "I": .72, ".": .6, ":": .6, " ": .6}         # harf araligi (B_ kati); otekiler .92
ARA = [0, 2.4, 4.8, 7.2, 9, 15, 17.6, 19, 21, 23, 26, 30]      # harflerin yazilis ani: ":" sonrasi durur


def karanlik(dr, t):
    n = sum(t - YAZ >= a for a in ARA)
    u, x1 = B_ / 6, X0
    for c in METIN[:n]:
        x = x1
        x1 += B_ * GEN.get(c, .92)
        if c == "I":
            x -= u
        if c in ".:":
            for y in ((5.4,) if c == "." else (1.8, 5.0)):
                S_.kare(dr, x + 1.2 * u, Y0 + y * u, 4.6, WHITE)
        elif c == "'":
            dr.seg((x + 1.0 * u, Y0, 0), (x + .6 * u, Y0 + 1.6 * u, 0), 3.6, WHITE)
        elif c != " ":
            for st in FONT[c]:
                P = [(x + px * u, Y0 + py * u, 0.0) for px, py in _pts(st)]
                for p, q in zip(P, P[1:]):
                    dr.seg(p, q, 3.8, WHITE)
    bas, son = t < YAZ, t >= YAZ + ARA[-1] + 1
    yan = (int(t - KARA) // 5) % 2 == 0 if bas else (int(t - YAZ - ARA[-1] - 1) // 5) % 2 == 0 if son else True
    if yan and t >= KARA:
        S_.kare(dr, x1 + 2 * u, Y0 + 4.3 * u, 13, WHITE)


# ------------------------------------------------------------------ kare
def frame(E, t):
    W_, M, P, N, S, L = E
    if t >= KARA:
        dr = Q.Draw(Z.cam_at(0, 150, 1))
        karanlik(dr, t)
        return Frame(dr.items, tween=1, background=Z.BG_BLACK, camera=None)
    dr = Q.Draw(S_.camera(S_.END) if t < YAKIN else Z.cam_at(-104, 160, 1.3))
    Y.zemin(dr, W_[0], W_[3], T0 + t)
    R.draw_blood(dr, S, S_.END + t)
    J, c = ig(dr, N, t)
    if t < YAKIN:
        S_.avuc(dr, P, S_.END + t)
    if c > 0:
        tirman(dr, L, J, t)
        if t >= YAY + 9:                                       # bilegini tutan el karelerin ustunde
            p, q = J["e2"], J["h2"]
            dr.seg((*lerp(p, q, .55)[:2], 0), (*q[:2], 0), 14, D.IG_COL)
    return Frame(dr.items, tween=1, background=0, camera=None)


def damla(N):
    r, out = random.Random(8), []
    for t in range(6, KARA - 4, 13):
        i, j, u, _, _ = R.WOUNDS[(t * 5) % 4]
        J = Y.F.IgView(N, T0 + t).J
        p = lerp(J[i], J[j], u)
        out.append((S_.END + t + .4, p[0], p[1], r.uniform(-.2, .2), .5, 3.6, R.BLOOD))
    return out


def setup():
    W_, M, P, N = acts()
    return W_, M, P, N, S_.damla(M, P) + damla(N), virus()


def frames_new():
    E = setup()
    return [frame(E, float(t)) for t in range(1, END + 1)]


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
