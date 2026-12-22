"""MKR + I.G FINISHER 3: SKY SPIKE. MKR tirpanla goge savurur, sirtini basamak yapar; I.G ustunden ziplayip gokte rakibi mizrakla yere civiler."""
from ikili import *  # noqa: F401,F403

A, BAS, TEP, P1, P2, END = 20, 36, 58, 64, 74, 116
VX = 60


def scene():
    K = mkr(-112, "t", sx=24, sy=-16, sa=128, yan=-1)
    G = ig(-372, "g", yaw=0, sx=26, sy=-68, sa=90)
    V = bitkin(VX)
    k, g, v = K.k, G.k, V.k
    # ---- MKR: alttan yukari savurur
    K.hold(5, *POZ, "sx", "sy", "sa", "iki")
    K.step("lf", 6, 12, -54, lift=8)
    K.step("rf", 9, 15, -142, lift=6)
    k(10, x=-108, h=88, lean=4, chest=6, neck=-4, sa=160, sx=8, sy=-10)
    k(A - 3, x=-112, h=84, lean=4, chest=4, neck=-6, sa=222, sx=-8, sy=2, iki=1, sl=30)
    k(A, x=-92, h=84, lean=10, chest=6, neck=-10, sa=346, sx=34, sy=-10)
    k(A + 4, x=-90, h=96, lean=-4, chest=-8, neck=-14, sa=442, sx=20, sy=44)
    k(A + 7, sa=448, sx=19, sy=46)
    # ---- comelip sirtini uzatir, basilinca coker, yukari bakar
    K.hold(A + 7, "x", "h", "lean", "chest", "neck", "sx", "sy", "sa", "iki")
    k(BAS - 3, x=-92, h=58, lean=62, chest=16, neck=-10, sa=366, sx=30, sy=-30)
    k(BAS, h=58)
    k(BAS + 2, h=47, lean=66)
    k(BAS + 7, h=60, lean=56, chest=14, neck=-40)
    k(BAS + 18, x=-150, h=92, lean=0, chest=2, neck=-34, sa=488, sx=24, sy=-16, lh=(22, -54, 0), iki=0)
    K.hold(BAS + 7, "rf", "lf")
    K.step("rf", BAS + 8, BAS + 14, -176, lift=6)
    K.step("lf", BAS + 12, BAS + 18, -126, lift=6)
    K.hold(P2 - 1, "neck", "lean", "chest")
    k(P2 + 8, neck=4, lean=6, chest=10)
    # ---- I.G: kosar, MKR'nin sirtina basar, yukselir
    G.hold(A - 6, *POZ, "sx", "sy", "sa", "iki")
    g(A - 5, sa=90)
    run(G, A - 4, BAS - 5, -372, -178, 1, 5)
    g(A + 1, sa=20, sx=-2, sy=-46)
    g(BAS - 5, sa=14, sx=0, sy=-44)
    G.hold(BAS - 5, "rf", "lf")
    g(BAS - 5, air=0)
    g(BAS - 4.5, air=1)
    g(BAS - 5 + 1, ra=(-34, -84, 0), la=(30, -60, 0))
    g(BAS, x=-92, h=150, lean=16, chest=10, neck=-26, ra=(-46, -66, 0), la=(22, -76, 0), lh=(30, 40, 0))
    G.touch(BAS, BAS + 2, "lf", lambda t: add(lerp(K.pose(t)["belly"], K.pose(t)["chest"], .3), (0, -14, 0)), 2)
    g(BAS + 2, x=-80, h=152)
    yay(G, BAS + 2, TEP, 22, 1006, 1010)
    g(BAS + 6, lean=2, chest=0, neck=-20, ra=(-10, -98, 0), la=(6, -98, 0), sa=60, sx=20, sy=30, lh=(20, -50, 0))
    g(BAS + 12, sa=120, sx=14, sy=52, iki=0)
    g(TEP - 4, sa=262, sx=20, sy=56, iki=1, sl=-34, lean=-14, chest=-16, neck=10, ra=(-46, -66, 0), la=(-20, -74, 0))
    g(TEP + 2, sa=266, sx=18, sy=60, lean=-18, chest=-18, neck=14, h=1008, x=24)
    # ---- gokte vurus, birlikte inis
    hv = 818
    g(P1, x=26, h=hv + 74, lean=26, chest=20, neck=-6, sa=270, sx=16, ra=(-40, -76, 0), la=(-14, -84, 0))
    g(P1, "hit", sy=-8)
    g(P2, "l", x=26, h=82)
    g(P2, lean=26, chest=20, neck=-6, sa=270, sx=16, sy=-8, ra=(-34, -76, 0), la=(34, -76, 0))
    g(P2, rf=(-14, 0, 0), lf=(66, 0, 0), air=1)
    g(P2 + .01, air=0)
    g(P2 + 3, h=66, lean=30)
    g(P2 + 15, h=68, lean=30, chest=20, neck=-6, sx=16, sy=-8)
    G.hold(P2 + 15, "x", "rf", "lf", "iki", "var")
    g(P2 + 15.01, var=0)                                       # mizragi sapli birakir
    g(P2 + 15, rh=(16, -8, 0), lh=(14, 26, 0))
    g(P2 + 28, x=-28, h=95, lean=3, chest=5, neck=4, rh=(12, -62, 0), lh=(18, -60, 0))
    G.step("lf", P2 + 17, P2 + 24, -14, lift=16)
    G.step("rf", P2 + 21, P2 + 28, -46, lift=6)
    # ---- rakip
    V.hold(A, *POZ, "pitch", "air")
    v(A + .5, air=1)
    v(A + 2, x=VX + 4, h=150, pitch=-16, lean=30, chest=24, neck=20, rh=(40, -50, 0), lh=(50, -40, 0), ra=(20, -86, 0), la=(34, -78, 0))
    yay(V, A + 2, P1, VX - 34, hv, hv + 6)
    v(A + 10, pitch=-70, lean=6, chest=6, neck=10, rh=(46, 44, 0), lh=(56, 24, 0), ra=(36, -82, 0), la=(52, -68, 0))
    v(A + 24, pitch=-420, lean=10, chest=8, neck=14)
    v(P1 - 6, pitch=-448, lean=4, chest=4, neck=10, rh=(40, 50, 0), lh=(52, 34, 0), ra=(34, -84, 0), la=(50, -70, 0))
    v(P1, pitch=-450)
    v(P1 + 1, lean=32, chest=28, neck=26, rh=(70, 0, 0), lh=(72, -12, 0), ra=(60, -62, 0), la=(68, -52, 0))
    v(P2, "l", x=VX - 34, h=13)
    v(P2 - 1, lean=30, chest=26, neck=24)
    v(P2 + 1, lean=6, chest=8, neck=18, rh=(56, 40, 0), lh=(62, 24, 0), ra=(54, -70, 0), la=(64, -56, 0))
    v(P2 + 8, h=9, lean=1, chest=3, neck=18, rh=(6, 73, 0), lh=(10, -74, 0), ra=(8, -98, 0), la=(26, -84, 0))
    return K, G, V


def frames():
    K, G, V = scene()
    S0 = G.pose(P2 + 15)["sil"]

    def ciz(dr, t):
        dr.er(V, t)
        if t > P2 + 15:
            dr.silah("g", S0[0], S0[1], S0[2])
        dr.er(K, t)
        dr.er(G, t)

    def cam(t):
        y = -132
        u = smooth(BAS, BAS + 9, t) * (1 - smooth(P1 + 3, P2 - .5, t))
        top = -max(G.v("h", t), 150) + 6
        return (10 - 80 * (1 - smooth(BAS - 4, BAS + 10, t)) * smooth(A - 6, A + 2, t) + 0, y + (top - y) * u, 1.06)

    def once(dr, t, i, tl):
        cy = cam(t)[1]
        if cy < -300:                                          # gok: kalem bulutlar
            for x, y0, s, sd in ((150, 560, 110, 4), (690, 700, 130, 7), (240, 1010, 96, 5), (640, 1130, 84, 9), (100, 1240, 120, 3)):
                Y = dr.cam.scr((0, -y0, 0))[1]
                if -120 < Y < H + 160:
                    bulut(dr, x, Y, s, sd)

    def ek(dr, t, i, tl):
        if A - 1 <= t < A + 6:
            dr.savur(K.pose(t)["hr"], 122, K.v("sa", t) - 90, K.v("sa", t) - 6, 0 if t < A + 3 else t - A - 3, 14)
        vy = abs(cam(t)[1] - cam(t - 1)[1])
        if vy > 26:
            r = random.Random(int(t))
            for q in range(12):
                x, y, L = r.uniform(0, W), r.uniform(-80, H), min(250, vy * 1.8) * r.uniform(.6, 1.2)
                if abs(x - W / 2) > 110:
                    dr.needle((x, y), (x + 1, y + L), r.uniform(2, 5), BLACK, 5, .8, .3)
        a = i - tl.idx(P2) - 3
        if a >= 0:                                             # catlak + taslar
            r = random.Random(4)
            for q in range(9):
                s = 1 if q % 2 else -1
                p = (VX + s * 9 * q, 9)
                for m in range(3):
                    if a < m:
                        break
                    e = (p[0] + s * r.uniform(22, 48), p[1] + r.uniform(5, 15))
                    dr.seg((*p, 0), (*e, 0), 4 - m, BLACK, wb=3 - m, parts=2)
                    p = e
        if 0 <= a < 10:
            r = random.Random(9)
            for q in range(11):
                vx, vy_, z = r.uniform(-17, 17), r.uniform(12, 27), r.uniform(5, 12)
                x, y = VX + vx * a, -vy_ * a + 1.7 * a * a
                if y < 6:
                    dr.seg((x, y, 0), (x + z, y + r.uniform(-5, 5), 0), z, BLACK)
    return sahne([], END, "SKY SPIKE FINISHER", cam, [(A, 2), (P1, 4), (P2, 5)], (P2, 3), ciz=ciz, ek=ek, once=once,
                 hits=[(A, lambda t: (VX - 6, -112, 0), 70, -math.pi / 2, 10), (P1, lambda t: add(V.pose(P1)["belly"], (0, -8, 0)), 84, None, 8), (P2, lambda t: (VX, -10, 0), 110, -math.pi / 2, 22)])
