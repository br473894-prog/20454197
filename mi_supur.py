"""MKR + I.G 3: SWEEP SLAM. I.G ayaklarini supurur; rakip havada yatay kalmisken MKR ustune ziplayip iki yumrukla yere capar."""
from ikili import *  # noqa: F401,F403

A, B, END = 19, 31, 86


def scene():
    K, G, V = mkr(-196), ig(236), gard(30)
    k, g, v = K.k, G.k, V.k
    # ---- I.G: iki adimda yaklasir, coker, supurur
    G.hold(2, *POZ)
    G.step("lf", 3, 8, 164, lift=8)
    G.step("rf", 7, 12, 188, lift=8)
    g(8, x=200, h=88, lean=8, chest=8, neck=-6)
    g(A - 5, x=160, h=60, lean=22, chest=14, neck=-22, rh=(20, -50, 0), lh=(34, -34, 0))
    G.step("lf", A - 7, A - 3, 138, lift=5)
    G.hold(A - 4, "rf")
    g(A - 3, x=150, h=46, lean=6, chest=8, neck=-10, rf=(176, -4, 0))
    g(A, x=134, h=42, lean=-16, chest=-4, neck=12, rh=(-40, -50, 0), lh=(30, -30, 0))
    g(A, "hit", rf=(44, -5, 0))
    g(A + 3, rf=(37, -9, 0))
    G.touch(A - 1, A + 6, "rh", lambda t: (184, 1, 0), 3)
    g(A + 8, x=152, h=50, lean=4, chest=6, neck=-6, rf=(124, -16, 0), rh=(4, -60, 0))
    G.hold(A + 5, "lf")
    g(A + 13, rf=(206, 0, 0), x=184, h=78, lean=10, chest=8, neck=-8)
    G.step("lf", A + 13, A + 18, 176, lift=6)
    G.step("rf", A + 19, A + 24, 262, lift=6)
    G.step("lf", A + 23, A + 29, 214, lift=6)
    g(A + 20, x=200, h=92)
    g(A + 30, x=238, h=94, lean=3, chest=5, neck=4, rh=(14, -58, 0), lh=(20, -56, 0))
    # ---- MKR: iki adim, ziplar, iki yumrugu birden indirir
    K.hold(6, *POZ)
    K.step("rf", 7, 12, -152, lift=9)
    K.step("lf", 11, 16, -116, lift=9)
    k(A - 2, x=-142, h=70, lean=20, chest=14, neck=-18, rh=(-36, -56, 0), lh=(-28, -60, 0))
    K.hold(A, "rf", "lf")
    k(A, x=-134, h=80, lean=12, air=0)
    k(A + .5, air=1)
    k(A + 1, ra=(-30, -92, 0), la=(-6, -98, 0), rh=(30, 40, 0), lh=(34, 36, 0))
    k(A + 7, x=-86, h=178, lean=-12, chest=-12, neck=4, rh=(-14, 75, 0), lh=(-6, 76, 0), ra=(-34, -58, 0), la=(26, -50, 0))
    k(B - 2, x=-72, h=156, lean=-8, chest=-10, rh=(-16, 74, 0), lh=(-8, 76, 0))
    k(B, x=-66, h=68, lean=30, chest=22, neck=-18, ra=(-40, -68, 0), la=(28, -68, 0))
    k(B, "hit", rh=(56, -34, 0), lh=(54, -38, 0))
    k(B, rf=(-106, 0, 0), lf=(-38, 0, 0))
    k(B, air=1)                                                # yoksa bacaklar havada yavas yavas yere uzanir
    k(B + .01, air=0)
    k(B + 2, h=62, lean=33, rh=(50, -54, 0), lh=(48, -56, 0))
    k(B + 12, x=-66, h=62, lean=33, chest=22, neck=-18, rh=(50, -54, 0), lh=(48, -56, 0))
    K.hold(B + 12, "rf", "lf")
    K.step("rf", B + 13, B + 19, -168, lift=7)
    K.step("lf", B + 17, B + 23, -122, lift=7)
    k(B + 24, x=-146, h=94, lean=8, chest=13, neck=-6, rh=(16, -58, 0), lh=(26, -50, 0))
    # ---- rakip: ayaklari one kacar, sirtustu havada kalir, yere capilir
    v(10, neck=-6)
    V.hold(A, *POZ, "pitch", "air")
    v(A + .5, air=1)
    v(A + 2, x=28, h=96, pitch=-24, lean=10, chest=8, neck=16, rh=(50, 10, 0), lh=(40, 40, 0), ra=(46, -78, 0), la=(60, -64, 0))
    v(A + 7, x=22, h=112, pitch=-74, lean=8, chest=8, neck=14, rh=(40, 50, 0), lh=(54, 30, 0), ra=(40, -82, 0), la=(56, -66, 0))
    v(B - 1, h=104, pitch=-86, x=20)
    v(B, h=98, x=20)
    v(B + 1, "l", h=14, x=22, lean=8, chest=10, neck=14, rh=(60, 20, 0), lh=(66, 4, 0), ra=(62, -62, 0), la=(70, -50, 0))
    v(B + 5, h=38, x=30, pitch=-94, lean=4, chest=4, neck=10, ra=(36, -80, 0), la=(20, -90, 0))
    v(B + 9, h=9, x=36, pitch=-90)
    v(B + 12, h=14)
    v(B + 15, h=9, lean=2, chest=3, neck=18, rh=(6, 73, 0), lh=(10, -74, 0), ra=(8, -98, 0), la=(26, -84, 0))
    otur(V, B + 28, 12)
    for n in ("rh", "lh"):
        K.touch(B, B + 1.5, n, lambda t: add(V.pose(min(t, B + .6))["belly"], (-4, -13, 0)), 2)
    return K, G, V


def frames():
    K, G, V = scene()

    def ek(dr, t, i, tl):
        if B <= t < B + 5:
            dr.scuff(70, 3, 6, 1, size=1.8)
            dr.scuff(0, 4, 5, -1, size=1.6)
        a = t - B - 1
        if 0 <= a < 8:                                         # yerden sicrayan birkac tas
            r = random.Random(7)
            for q in range(6):
                vx, vy, z = r.uniform(-13, 13), r.uniform(9, 18), r.uniform(4, 8)
                x, y = 50 + vx * a, -vy * a + 1.7 * a * a
                if y < 6:
                    dr.seg((x, y, 0), (x + z, y + r.uniform(-4, 4), 0), z, BLACK)
        if A <= t < A + 4:                                     # supurme izi
            dr.needle(dr.cam.scr((150 - 20 * (t - A), 2, 0)), dr.cam.scr((40, 2, 0)), 6 * (1 - (t - A) / 4), CIZ, 6, 1, .8)
    return sahne([G, V, K], END, "SWEEP SLAM", lambda t: (14, -140, 1.1), [(A, 1), (B, 3)], ek=ek,
                 hits=[(A, lambda t: (44, -8, 0), 52, math.pi, 6), (B, lambda t: (52, -30, 0), 96, -math.pi / 2, 16)])
