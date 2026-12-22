"""MKR + I.G 4: SCYTHE THROW. I.G mizragin sapiyla sirtindan iter; MKR tirpani arkasindan takip basinin ustunden savurur, obur tarafa atar."""
from ikili import *  # noqa: F401,F403

A, B, R_, L, END = 20, 31, 42, 48, 98


def scene():
    K = mkr(-104, "t", sx=24, sy=-16, sa=128, yan=-1)
    G = ig(300, "g", sx=32, sy=-68, sa=90)
    V = gard(64)
    k, g, v = K.k, G.k, V.k
    # ---- I.G: mizragi cevirir, sapiyla durter
    G.hold(3, *POZ, "sx", "sy", "sa", "iki", "sl")
    G.step("lf", 5, 11, 204, lift=9)
    G.step("rf", 9, 15, 270, lift=7)
    g(9, sa=60, sy=-34, sx=22)
    g(14, sa=4, sx=-10, sy=-20, sl=-38, x=256, h=88, lean=0, chest=0, neck=4)
    g(8, iki=0)
    g(13, iki=1)
    g(A - 3, x=250, h=86, lean=-4, chest=-3, neck=7, sx=-16, sa=2)
    G.hold(A - 4, "lf", "rf")
    G.step("lf", A - 4, A - 1, 172, lift=5)
    g(A, x=214, h=85, lean=14, chest=9, neck=-10, sa=0, sy=-14)
    g(A, "hit", sx=46)
    g(A + 3, x=212, sx=44)
    g(A + 12, x=218, h=92, lean=4, chest=6, neck=-2, sx=6, sy=-20)
    G.hold(A + 14, "sa", "sx", "sy", "iki", "rf")
    G.step("rf", A + 12, A + 18, 244, lift=6)
    g(A + 16, iki=0, sa=20, x=214)
    g(A + 26, sa=90, sx=32, sy=-68, h=95, lean=3, chest=5, neck=0, lh=(10, -64, 0))
    # ---- rakip: one tokezler
    V.hold(A, *POZ)
    v(A + 2, x=48, h=88, lean=-12, chest=-16, neck=-26, rh=(-10, 60, 0), lh=(30, 56, 0))
    v(A + 6, x=24, h=89, lean=2, chest=0, neck=-4, rh=(40, 30, 0), lh=(52, 10, 0))
    v(B - 2, x=6, h=88, lean=8, chest=6, neck=4, rh=(30, -40, 0), lh=(46, -20, 0))
    V.step("lf", A + 1, A + 6, -10, lift=8)
    V.step("rf", A + 5, A + 10, 34, lift=8)
    v(B, x=4, h=88, lean=8, chest=6, neck=2)
    # ---- MKR: tirpani omzundan kaldirip rakibin arkasina indirir, takar, savurur
    K.hold(8, *POZ, "sx", "sy", "sa", "iki", "yan")
    k(A, x=-108, h=88, lean=0, chest=4, neck=-2, sa=118, sx=14, sy=24, iki=1, sl=-32, yan=-1)
    k(B - 6, sa=84, yan=1, sx=22, sy=34, x=-112, h=90)
    k(B - 5, sl=-32)
    k(B, x=-112, h=86, lean=8, chest=8, neck=-4, sx=46, sy=2)
    k(B, "hit", sa=1)
    k(B + 3, sx=32, sy=0, sa=-4, x=-116, h=78, lean=0)          # ceker
    k(B + 7, sa=52, sx=26, sy=34, x=-112, h=92, lean=-4, chest=-4, neck=-2)
    k(B + 3, yaw=0)
    k(B + 10, yaw=180)
    k(R_, sa=136, sx=26, sy=36, lean=6, chest=4, x=-112, h=92)
    k(R_ + 3, sa=184, sx=42, sy=4, lean=18, chest=12, neck=-14, h=84)
    k(R_ + 6, sa=200, sx=42, sy=-14, lean=20)
    k(R_ + 15, sa=198, sx=41, sy=-14, lean=18, chest=12, neck=-12, h=85, x=-112, yan=1)
    k(R_ + 28, sa=52, sx=24, sy=-16, lean=8, chest=13, neck=-9, h=94, x=-112)
    k(R_ + 16, iki=1)
    k(R_ + 22, iki=0, lh=(20, -56, 0))
    K.hold(B + 2, "rf", "lf")
    K.step("lf", B + 3, B + 9, -150, lift=8)
    K.step("rf", B + 7, B + 13, -84, lift=6)
    # ---- rakip tirpana takili: sapa gore yeri sabit
    V.hold(B, *POZ, "pitch", "air")
    p, d, _ = K.pose(B)["sil"]
    h = V.pose(B)["hip"]
    e = (h[0] - p[0], h[1] - p[1])
    s0, o0 = e[0] * d[0] + e[1] * d[1], -e[0] * d[1] + e[1] * d[0]
    a0 = K.v("sa", B)
    v(B + .5, air=1)
    for q in range(1, int(R_ - B) + 1):
        p, d, _ = K.pose(B + q)["sil"]
        n = (-d[1], d[0])
        u = min(1, q / 6)
        s, o = s0 + (96 - s0) * u, o0 + (52 - o0) * u
        a = K.v("sa", B + q) - a0
        v(B + q, "l", x=p[0] + d[0] * s + n[0] * o, h=-(p[1] + d[1] * s + n[1] * o), pitch=a * .92)
    v(B + 4, lean=24, chest=20, neck=10, rh=(52, 0, 0), lh=(58, -16, 0), ra=(36, -78, 0), la=(48, -68, 0))
    v(R_, lean=18, chest=14, neck=8, rh=(40, 56, 0), lh=(52, 40, 0), ra=(20, -92, 0), la=(36, -80, 0))
    yay(V, R_, L, -372, 12, V.v("h", R_) + 14)
    dus(V, L, -372, -30, taban=360)
    V.hold(L + 18, "rh")
    v(L + 25, rh=(74, 14, 0), neck=24)                          # bir elini kaldirip birakir
    v(L + 30, rh=(72, 18, 0))
    v(L + 36, rh=(8, 73, 0), neck=16)
    return K, G, V


def frames():
    K, G, V = scene()

    def ek(dr, t, i, tl):
        if B + 6 <= t < R_ + 5:
            dr.savur(K.pose(t)["hr"], 122, K.v("sa", t) - 74, K.v("sa", t) - 4, 0 if t < R_ else t - R_, 13)
        if L <= t < L + 4:
            dr.scuff(-330, 3, 5, 1, size=1.7)
            dr.scuff(-400, 4, 5, -1, size=1.7)
    return sahne([G, V, K], END, "SCYTHE THROW", lambda t: (74 - 172 * smooth(B + 3, L + 3, t), -152, 1.0), [(A, 2), (B, 1), (L, 1)], ek=ek,
                 hits=[(A, lambda t: (66, -146, 0), 60, math.pi, 8), (B, lambda t: (14, -100, 0), 40, math.pi, 4), (L, lambda t: (-350, 4, 0), 84, -math.pi / 2, 14)])
