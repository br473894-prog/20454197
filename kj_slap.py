"""KJ rework 6: FURIOUS SLAP – duvar kombosu. Iter, duvara yapistirir; basi egik bekler, basini kaldirir; yere vurur, sok dalgasi
rakibi duvardan soker; gerilir, tokatla sola yollar. Tokat cekimi KJ'nin arkasindan 3B: dunyada +z = ekranda sol."""
import math
import random

from kj_motor import *  # noqa: F401,F403
from kj_ravage import eyes

PUSH, WALL, BOW, EYE, EYE_E = 27, 34, 56, 78, 90
SLAM = EYE_E + 13
CUT = SLAM + 7
SLAP = CUT + 22
END = SLAP + 46
WX = 168                                                       # duvarin yuzu
GX = 86                                                        # yumrugun yere indigi yer
CRK = (0x26, 0x26, 0x2A)


def scene():
    K = Fig(KJ_RED, x=-92, h=97, lean=3, chest=7, neck=6, rh=(10, -70, 0))
    V = Fig(BLACK, x=36, h=91, yaw=180, lean=9, chest=8, neck=2, rf=(60, 0, 0), lf=(14, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4))
    k, v = K.k, V.k
    # ---- iki avucla iter
    K.hold(15, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    k(20, x=-88, h=84, lean=12, chest=6, neck=-8, rh=(4, -34, 5), lh=(10, -32, -5))
    K.step("lf", 19, PUSH - 1, -50, lift=8)
    k(PUSH, x=-84, h=84, lean=24, chest=12, neck=-20)
    k(PUSH, "hit", rh=(62, 0, 5), lh=(62, -6, -5))
    K.touch(PUSH, PUSH + 1, "rh", lambda t: add(V.pose(t)["chest"], (-9, 10, 0)), 2)
    K.touch(PUSH, PUSH + 1, "lh", lambda t: add(V.pose(t)["chest"], (-9, 18, 0)), 2)
    k(PUSH + 3, x=-78, h=83, lean=27, chest=13, neck=-22, rh=(74, 0, 5), lh=(74, -6, -5))
    k(PUSH + 9, x=-78, h=83, lean=25, chest=12, neck=-20, rh=(72, -4, 5), lh=(72, -10, -5))
    V.hold(PUSH, *("x h lean chest neck rh lh rf lf".split()))
    v(PUSH, ra=(6, -92, 0), la=(26, -84, 0))
    v(PUSH + 1.5, air=1)
    v(PUSH + 4, x=96, h=98, lean=30, chest=14, neck=14, rh=(66, -8, 0), lh=(64, -20, 0), ra=(50, -74, 0), la=(60, -58, 0))
    v(WALL, x=WX - 9, h=104, lean=-2, chest=-2, neck=-12, rh=(52, 6, 0), lh=(56, -8, 0), ra=(42, -78, 0), la=(54, -62, 0))
    v(WALL + 4, x=WX - 10, h=96, lean=8, chest=10, neck=20, rh=(24, -52, 0), lh=(28, -48, 0), ra=(26, -92, 0), la=(36, -84, 0))
    # duvardan asagi kayar, ayakta yigilir
    v(WALL + 10, x=WX - 10, h=86, lean=8, chest=18, neck=30, air=1, ra=(34, -86, 0), la=(46, -86, 0), rh=(14, -68, 0), lh=(20, -66, 0))
    v(WALL + 10.5, air=0, rf=(WX - 44, 0, 0), lf=(WX - 56, 0, 0))
    v(WALL + 18, x=WX - 10, h=82, lean=9, chest=20, neck=34, rh=(12, -70, 0), lh=(17, -68, 0))
    # ---- KJ agir agir yanasir, basi one duser, bekler
    k(PUSH + 15, x=-62, h=93, lean=6, chest=8, neck=0, rh=(14, -66, 0), lh=(10, -70, 0))
    K.step("rf", PUSH + 10, PUSH + 18, -18, lift=8)
    K.step("lf", PUSH + 18, PUSH + 26, 38, lift=8)
    K.step("rf", PUSH + 25, PUSH + 32, 10, lift=6)
    k(PUSH + 23, x=-6, h=95, lean=6, chest=9, neck=10, rh=(4, -72, 0), lh=(12, -70, 0))
    k(BOW + 3, x=24, h=96, lean=5, chest=13, neck=36, rh=(6, -72, 0), lh=(3, -73, 0))
    k(BOW + 7, x=24, h=96, lean=5, chest=14, neck=41)
    K.hold(EYE, "x", "h", "lean", "chest", "neck", "rh", "lh")
    # ---- bakis cekiminden sonra bas kalkmis; yumruk tepeye cikar, yere iner
    k(EYE_E, x=24, h=97, lean=2, chest=3, neck=0, rh=(6, -72, 0), lh=(3, -73, 0))
    k(EYE_E + 2, neck=0, rh=(6, -72, 0), h=97, lean=2, chest=3)
    k(SLAM - 4, x=22, h=97, lean=-9, chest=-10, neck=8, rh=(-8, 76, 0), lh=(30, -40, 0))
    k(SLAM - 3, x=22, h=97, lean=-9, chest=-10, neck=8, rh=(-12, 75, 0))
    k(SLAM, x=28, h=48, lean=44, chest=20, neck=-34, lh=(-20, -48, 0))
    k(SLAM, "hit", rh=(40, -62, 0))
    K.touch(SLAM, SLAM + 4, "rh", lambda t: (GX, 1, 0), 3)
    k(SLAM + 6, x=28, h=52, lean=42, chest=20, neck=-34)
    # ---- sok dalgasi rakibi duvardan kaldirir; havada asili kalir
    V.hold(SLAM + 1, *("x h lean chest neck rh lh rf lf".split()))
    v(SLAM + 1, air=0, ra=(34, -76, 0), la=(46, -66, 0))
    v(SLAM + 2.5, air=1)
    v(CUT, x=WX - 24, h=140, lean=2, chest=4, neck=4, rh=(42, 0, 24), lh=(46, -8, -24), ra=(12, -92, 8), la=(26, -84, -8))
    v(CUT + 7, x=WX - 30, h=154, lean=0, chest=2, neck=-6, rh=(44, 10, 34), lh=(48, 2, -34), ra=(4, -94, 8), la=(20, -86, -8))
    v(SLAP, x=WX - 34, h=116, lean=6, chest=6, neck=0, rh=(38, 22, 36), lh=(44, 12, -36), ra=(-6, -92, 8), la=(12, -88, -8), yaw=180, pitch=0, z=0)
    v(CUT, yaw=180, pitch=0, z=0)
    # ---- KJ dogrulur, belden sola-saga gerilir: sag kol dunyanin gerisinde
    k(CUT, yaw=0, tw=0, z=0)
    K.step("rf", CUT - 1, CUT + 6, 34, lift=6, z=-84)
    K.step("lf", CUT + 5, CUT + 11, 82, lift=6, z=-52)
    k(CUT + 9, x=54, z=-68, h=89, yaw=-8, tw=-14, lean=2, chest=0, neck=-2, rh=(-10, 2, 68), lh=(40, -20, -22))
    k(SLAP - 4, x=50, z=-72, h=85, yaw=-20, tw=-20, lean=0, chest=-3, neck=-2, rh=(-20, 14, 70), lh=(44, -14, -18))
    k(SLAP, x=70, z=-64, h=90, yaw=34, tw=20, lean=10, chest=6, neck=-8, lh=(-6, -48, -30))
    k(SLAP, "hit", rh=(70, 20, 6))
    K.touch(SLAP, SLAP + .4, "rh", lambda t: add(V.pose(t, 1)["head"], (-10, 4, -20)), 1.6)
    k(SLAP + 4, x=72, z=-60, h=88, yaw=92, tw=26, lean=12, chest=8, neck=-10, rh=(66, 10, -30), lh=(-20, -48, -26))
    k(SLAP + 13, x=72, z=-60, h=88, yaw=88, tw=30, lean=12, chest=8, neck=-10, rh=(64, 6, -30), lh=(-18, -50, -24))
    # bas sola donuk izler, sonra kol iner
    K.hold(SLAP + 13, "rf", "lf")
    k(SLAP + 27, x=66, z=-64, h=96, yaw=66, tw=0, lean=3, chest=7, neck=4, rh=(10, -70, 8), lh=(3, -73, -6))
    K.step("rf", SLAP + 17, SLAP + 24, 56, lift=5, z=-78)
    k(SLAP + 38, neck=8)
    # ---- rakip: bas once, ekranda sola (+z); duvari cizerek gider
    v(SLAP + 1.5, x=WX - 30, z=18, h=118, yaw=140, pitch=20, lean=20, chest=20, neck=30, ra=(-10, -90, 8), la=(8, -88, -8))
    v(SLAP + 4, x=WX - 20, z=130, h=124, yaw=94, pitch=72, lean=10, chest=8, neck=16, rh=(-20, -60, 20), lh=(-10, -66, -20), ra=(-20, -88, 8), la=(-34, -76, -8))
    v(SLAP + 10, x=WX - 16, z=520, h=112, yaw=80, pitch=100)
    v(SLAP + 16, z=940)
    return K, V


def cracks(dr, c, u, A, B, size, seed, n=9, clip=None):
    """Kirik: c'den disa pencere cami gibi dagilan kesik cizgiler; A, B: duzlem eksenleri."""
    r = random.Random(seed)
    for i in range(n):
        a, L = math.tau * (i + r.uniform(-.3, .3)) / n, size * r.uniform(.55, 1.3)
        q, d = add(add(c, A, 7 * math.cos(a)), B, 7 * math.sin(a)), 7
        for m in range(4):
            if (m + .3) / 4 > u:
                break
            a += r.uniform(-.45, .45)
            e = add(add(q, A, L / 4 * math.cos(a)), B, L / 4 * math.sin(a))
            if clip and not clip(e):
                break
            dr.seg(q, e, 5 * (1 - m / 4), CRK, wb=5 * (1 - (m + 1) / 4) + .8)
            q = e


def wall2d(dr, t):
    """Yandan duvar: acik gri blok, on yuzu koyu cizgi, birkac kalem taramasi."""
    for q in range(6):
        dr.seg((WX + 6 + 11.2 * q, -700, 0), (WX + 6 + 11.2 * q, 2, 0), 12.5, (0xDC, 0xDC, 0xE0))
    dr.seg((WX, -700, 0), (WX, 8, 0), 4.5, CRK)
    dr.seg((WX + 68, -700, 0), (WX + 68, 8, 0), 3, CRK)
    r = random.Random(5)
    for _ in range(17):
        x, y, L = WX + r.uniform(12, 48), -r.uniform(8, 330), r.uniform(8, 18)
        dr.seg((x, y, 0), (x + L * .6, y - L, 0), 2.4, (0xA6, 0xA6, 0xAC), wb=.8)
    if t >= WALL:
        cracks(dr, (WX + 2, -150, 0), min(1, (t - WALL + 1) / 3), (1, 0, 0), (0, 1, 0), 74, 4, 11, lambda e: WX + 1 < e[0] < WX + 66)


def wall3d(dr, t):
    """Arkadan bakista duvar yuzeyi: yalniz kalem izleri ve kirik, zemin yok."""
    r = random.Random(9)
    for _ in range(44):
        z, y, L = r.uniform(-420, 620), -r.uniform(-60, 420), r.uniform(16, 44)
        dr.seg((WX, y, z), (WX, y, z + L), 2.6, (0xC2, 0xC2, 0xC8), wb=.8)
    cracks(dr, (WX, -150, 0), 1, (0, 0, 1), (0, 1, 0), 128, 4, 13)
    if t > SLAP + 3:                                           # suruklenen govdenin duvarda actigi yarik
        z1 = min(700, 130 + 65 * (t - SLAP - 4))
        rr, z, y = random.Random(2), 96, -138
        while z < z1:
            e = (z + rr.uniform(26, 46), -132 + rr.uniform(-13, 13))
            dr.seg((WX, y, z), (WX, e[1], e[0]), rr.uniform(5, 13), CRK)
            if rr.random() < .55:
                L = rr.choice((-1, 1)) * rr.uniform(18, 74)
                dr.seg((WX, y, z), (WX, y + L, z + rr.uniform(-20, 60)), 4.5, CRK, wb=.8)
            z, y = e


def slam_fx(dr, a):
    """Yere inen yumruk: basik kirik + yerden iki yana kosan kirmizi dalga."""
    r = random.Random(8)
    u = min(1, (a + 1) / 3)
    for i in range(11):
        s = 1 if i % 2 else -1
        q, L = (GX + s * 5, 10), r.uniform(50, 150)
        dy = r.uniform(.02, .24)
        for m in range(4):
            if (m + .4) / 4 > u:
                break
            e = (q[0] + s * L / 4, q[1] + L / 4 * dy + r.uniform(-2, 4))
            if e[0] > WX - 3:
                break
            dr.seg((*q, 0), (*e, 0), 4.4 * (1 - m / 4), CRK, wb=4.4 * (1 - (m + 1) / 4) + .6)
            q = e


def shock(dr, a):
    if not 0 <= a < 7:
        return
    for m, (w, col, hgt) in enumerate(((34, KJ_RED, 150), (15, BLACK, 96))):
        for s in (-1, 1):
            d = 30 + (150 - 36 * m) * (1 - math.exp(-a / 2.2))
            P = []
            for j in range(9):                                 # yerden kabaran kivrik dalga
                f = j / 8
                P.append((min(WX - 8, GX + s * (d - 46 * f + 34 * f * f)), 6 - hgt * f * (1 - a / 9), 0))
            for j in range(8):
                f = (j + .5) / 8
                dr.seg(P[j], P[j + 1], max(1, w * (1 - f) ** .8 * math.exp(-a / 4)), col)


def frames():
    K, V = scene()
    tl = Timeline(END)
    for t, n in ((PUSH, 2), (WALL, 2), (SLAM, 3), (SLAP, 4)):
        tl.stop(t, n)
    tl.slow(CUT + 9, SLAP - 4, 2)
    T = tl.build()
    I = {e: tl.idx(e) for e in (PUSH, WALL, EYE, SLAM, SLAP)}
    n_eye = tl.idx(EYE_E) - I[EYE]
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        kick = (0, 0)
        for e, a, d in ((WALL, 9, 0), (SLAM, 15, 1), (SLAP, 18, 4)):
            q = shake(since(e) - d, a, 8)
            kick = (kick[0] + q[0], kick[1] + q[1])
        if EYE <= t < EYE_E:
            dr = Draw(Cam((0, 0)))
            eyes(dr, since(EYE), n_eye, 26, 0, 70 * (1 - smooth(0, 6, since(EYE))))
            out.append(make(dr.items))
            continue
        three = t >= CUT
        w = 1.0 if three else .03
        cam3 = lambda kk: Cam((WX - 50, -140, 6), 1.34, -98, 7, 560, 0, kk)
        cam = cam3(kick) if three else Cam((52, -132), 1.3, kick=kick)
        RK, RV = K.pose(t, w), V.pose(t, w)
        s = since(SLAP)
        if s in (1, 2, 3) or since(SLAM) == 1:                 # impact frame: birer kare, kamera sabit
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE), (WHITE, BLACK))[s - 1 if three else 0]
            dr = Draw(cam3((0, 0)) if three else Cam((52, -132), 1.3), (ink, inv))
            p = dr.cam.scr(RK["hr"] if three else (GX, 0, 0))
            if not three:
                dr.seg((WX, -700, 0), (WX, 8, 0), 5, ink)
                ground(dr, col=ink)
                for q in range(9):
                    a = math.radians(-90 + (q - 4) * 19)
                    dr.needle((p[0] + 20 * math.cos(a), p[1] + 20 * math.sin(a)), (p[0] + 430 * math.cos(a), p[1] + 430 * math.sin(a)), (26, 10, 16)[q % 3], ink, 10, 1, .3)
            elif s == 2:
                for q in range(13):                            # tokadin gittigi yone (sola) akan yarma
                    y = p[1] + (q - 6) * 34 + 9 * math.sin(q * 5)
                    dr.needle((p[0] + 190 - 14 * abs(q - 6), y), (-160, y + (q - 6) * 9), (34, 10, 20)[q % 3], ink, 12, 1, .4)
            else:
                dr.rays(p, 130, 700, 40, ink, 3 + s, 17)
            for _, R_, c in sorted([(dr.cam.view(RV["chest"])[2], RV, BLACK), (dr.cam.view(RK["chest"])[2], RK, KJ_RED)], key=lambda q: -q[0]):
                dr.fig(R_, c)
            out.append(make(dr.items, BG_BLACK if inv == BLACK else BG_WHITE))
            continue
        dr = Draw(cam)
        if three:
            wall3d(dr, t)
        else:
            wall2d(dr, t)
            if t >= SLAM:
                slam_fx(dr, since(SLAM))
            if t >= SLAM:
                shock(dr, since(SLAM) - 2)
            ground(dr, x1=WX)
            title(dr, "FURIOUS SLAP", i - 3, 21, size=50)
        if s > 3 and s < 10:
            for m, col in enumerate((KJ_RED, (0x40, 0x40, 0x46), KJ_RED)):       # sola giden rakibin arkasinda firca izi
                a, b = (WX - 40, -150 - 20 + 22 * m, -10), (WX - 26, -140 - 20 + 22 * m, RV["hip"][2] - 40)
                dr.seg(a, b, 1.5, col, wb=max(1, (20, 9, 13)[m] * (1 - (s - 4) / 6)), parts=6)
        for _, R_, c in sorted([(cam.view(RV["chest"])[2], RV, BLACK), (cam.view(RK["chest"])[2] - (0 if three else 9), RK, KJ_RED)], key=lambda q: -q[0]):
            if c == KJ_RED and -1.8 <= t - SLAP <= 3:
                dr.tail([K.pose(t - q, w)["hr"] for q in (2.6, 2.1, 1.6, 1.1, .5)] + [RK["hr"]], 24, KJ_RED, 3)
            dr.fig(R_, c, 2.0 if three else 0.0)
        if 0 <= since(PUSH) < 4:
            dr.burst(K.pose(PUSH)["hr"], since(PUSH), 78, 5, d=0)
        if 0 <= since(WALL) < 5:
            for q in range(6 - since(WALL)):                   # duvardan kopan kirintilar
                r = random.Random(q)
                a = since(WALL) + 1
                x, y = WX - 6 - r.uniform(3, 11) * a, -150 + r.uniform(-60, 50) + 3 * a * a
                dr.seg((x, y, 0), (x - r.uniform(5, 14), y + r.uniform(-8, 8), 0), r.uniform(4, 9), CRK, wb=1.5)
        if since(SLAM) >= 2 and not three:
            dr.scuff(GX, i, 6, -1, size=1.5)
            dr.scuff(GX, i + 9, 4, 1, size=1.2)
        if s == 0 or 4 <= s < 7:
            dr.burst(K.pose(SLAP, 1)["hr"], 0 if s == 0 else s - 3, 120, 14, d=math.pi)
        out.append(make(dr.items))
    return out
