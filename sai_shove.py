"""Saitama 4: SHOVE. Rakip butun gucuyle yuklenir, Saitama tek avucuyla tutar ve esner; sonra hafifce iter."""
import math

from kj_ruin import run
from sai_motor import *  # noqa: F401,F403

HIT, YAWN, PUSH, SLIDE, WALL, BACK, END = 18, 32, 66, 74, 98, 116, 140
KX, WX = -100, 1520                                            # WX: carptigi duvar


def scene():
    K = Fig(SUIT, x=KX, h=97, lean=2, chest=6, neck=3, rh=(8, -71, 0), rf=(KX - 14, 0, 0), lf=(KX + 14, 0, 0), tw=0)
    V = Fig(BLACK, x=318, h=84, yaw=180, lean=22, chest=10, neck=-8, rf=(344, 0, 0), lf=(292, 0, 0), rh=(24, -30, 4), lh=(-14, -40, -4), pitch=0)
    k, v = K.k, V.k
    # ---- elini kaldirir (bakmadan), rakip kosup avucuna carpar
    K.hold(8, "rh", "x", "h", "lean", "chest", "neck")
    k(14, rh=(68, 0, 0), lean=1)
    k(HIT, rh=(70, 2, 0))
    k(HIT + 2, rh=(68, 2, 0), lean=0)
    run(V, 2, 17, 318, 72, -1, 5)
    V.hold(17, "rf", "lf")
    V.step("lf", 17, 20, 92, lift=8)
    V.step("rf", 17, 19, 124, lift=8)
    v(HIT, x=66, h=74, lean=34, chest=10, neck=-22, rh=(64, 8, 0), lh=(66, 0, 0))
    v(HIT + 3, x=64, h=72, lean=37, chest=8, neck=-20)
    V.touch(HIT, PUSH + 1, "rh", lambda t: add(K.pose(t)["hr"], (10, -7, 0)), 3)
    V.touch(HIT, PUSH + 1, "lh", lambda t: add(K.pose(t)["hr"], (10, 9, 0)), 3)
    # ---- ayaklari yerinde patinaj yapar
    for q in range(6):
        t = HIT + 3 + 7 * q
        ft = ("lf", "rf")[q % 2]
        V.step(ft, t, t + 3, 88, lift=12)
        v(t + 6.5, **{ft: (123, 0, 0)})
        v(t + 3, h=71)
        v(t + 6.5, h=74)
    V.hold(PUSH - 1, "rf", "lf", "h", "x")
    # ---- esneme: obur eli agzina gider, basi geriye
    K.hold(YAWN - 6, "lh", "neck", "chest", "lean")
    k(YAWN, lh=(24, 12, -6), neck=-6, chest=2)
    k(YAWN + 5, neck=-16, chest=-3, lean=-3)
    k(YAWN + 17, neck=-17, chest=-3, lean=-3, lh=(24, 13, -6))
    k(YAWN + 25, neck=4, chest=6, lean=1, lh=(3, -73, 0))
    # ---- itis: yalniz bilek ve bir karislik kol
    k(PUSH - 4, rh=(58, 2, 0), lean=0)
    k(PUSH - 7, rh=(66, 2, 0))
    k(PUSH, "hit", rh=(77, 3, 0))
    k(PUSH, lean=6, chest=8, neck=-3)
    k(PUSH + 8, rh=(76, 2, 0), lean=5)
    # ---- ayakta kayar, topuklar yere sapli
    v(PUSH, x=64)
    v(PUSH + 2, x=110, lean=14, chest=16, neck=6, rh=(66, 4, 0), lh=(68, -8, 0), h=82)
    v(PUSH + 2, rf=(150, 0, 0), lf=(110, 0, 0))
    v(PUSH + 6, "l", x=330, lean=22, chest=20, neck=16, h=76)
    v(PUSH + 6, "l", rf=(362, 0, 0), lf=(318, 0, 0))
    v(WALL, "l", x=WX - 26, lean=20, chest=20, neck=18, h=74, rh=(66, 0, 0), lh=(68, -14, 0))
    v(WALL, "l", rf=(WX - 12, 0, 0), lf=(WX - 46, 0, 0))
    v(WALL + 2, x=WX - 12, lean=-6, chest=-14, neck=-26, h=84, rh=(14, 40, 0), lh=(26, 34, 0))
    v(WALL + 8, lean=-4, chest=-6, neck=-4, h=82, rh=(12, -10, 0), lh=(20, -16, 0))
    v(WALL + 18, lean=4, chest=14, neck=26, h=80, rh=(10, -66, 0), lh=(14, -64, 0), x=WX - 14)
    k(BACK + 2, rh=(76, 2, 0), lean=5, chest=8)
    k(BACK + 12, rh=(8, -71, 0), lean=2, chest=6, neck=2)
    k(BACK + 20, neck=3)
    return K, V


def wall(dr, a):
    """Tugla duvar; carpinca kirilir."""
    c, L = (0xC8, 0x86, 0x6A), (0x8E, 0x54, 0x40)
    for q in range(7):
        dr.seg((WX + 40 + 40 * q, -540, 0), (WX + 40 + 40 * q, -14, 0), 46, c)
    dr.seg((WX + 28, -4, 0), (WX + 320, -4, 0), 22, c)
    dr.seg((WX + 18, -560, 0), (WX + 18, 6, 0), 4, OUT)
    r = random.Random(3)
    for m in range(20):
        y = -26 * m - 10
        dr.seg((WX + 22, y, 0), (WX + 300, y, 0), 2, L)
        for q in range(4):
            x = WX + 50 + 62 * q + 30 * (m % 2)
            dr.seg((x, y, 0), (x, y - 26, 0), 2, L)
    if a >= 0:
        k = min(1, (a + 1) / 3)
        for q in range(17):                                    # catlaklar
            an = -1.25 + 2.5 * (q + r.uniform(-.3, .3)) / 16
            p, L_ = (WX + 18, -146), r.uniform(60, 190) * k
            for s in range(3):
                e = (p[0] + L_ / 3 * math.cos(an), p[1] + L_ / 3 * math.sin(an))
                dr.seg((*p, 0), (*e, 0), 8 - 2.6 * s, OUT, wb=6 - 2.6 * s, parts=2)
                p, an = e, max(-1.4, min(1.4, an + r.uniform(-.5, .5)))
        for q in range(12):                                    # dokulen tugla
            x, y, vx, vy = WX + 6, -210 + 11 * q, -r.uniform(3, 15), -r.uniform(2, 12)
            X, Y = x + vx * min(a, 22), y + vy * a + .9 * a * a
            Y = min(Y, 0)
            d = r.uniform(-.2, .2) * min(a, 18)
            for w, cc in ((15, OUT), (11, c)):
                dr.seg((X - 7 * math.cos(d), Y - 7 * math.sin(d), 0), (X + 7 * math.cos(d), Y + 7 * math.sin(d), 0), w, cc)


def frames():
    K, V = scene()
    C = Cape(K, END, lambda t: (-9, -2, 0) if HIT <= t < HIT + 3 or PUSH <= t < PUSH + 4 else (0, 0, 0))
    tl = Timeline(END)
    tl.stop(HIT, 2)
    tl.stop(PUSH, 3)
    tl.stop(WALL, 3)
    T = tl.build()
    I = {n: tl.idx(n) for n in (HIT, PUSH, SLIDE, WALL, BACK)}
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        RK, RV = K.pose(t), V.pose(t)
        if SLIDE <= t < BACK:                                  # ---- takip: ayakta kayan rakip, sonra duvar
            x = V.v("x", t)
            w = since(WALL)
            if w in (0, 1, 2):
                cam = Cam((WX - 70, -132), 1.4)

                def draw(dr):
                    dr.seg((WX + 200, -600, 0), (WX + 200, 200, 0), 364, dr.mono[0])
                    dr.foe(RV)
                out.append(impact(cam, w, (WX + 14, -150, 0), draw, 12, 90))
                continue
            tx = min(x + 40, WX - 70)
            tx = tx if t < WALL - 6 else WX - 70 - max(0, WALL - t) * 14
            dr = Draw(Cam((tx, -132), 1.4, kick=shake(w - 3, 18, 14)))
            city(dr)
            yer(dr)
            wall(dr, w - 3 if w >= 3 else -1)
            dr.seg((x - 640, 12, 0), (x + 10, 12, 0), 9, (0x8A, 0x8A, 0x90), wb=6)
            if w < 0:
                for q in range(5):                             # topuktan kalkan toz geride kalir
                    puff(dr, (x - 20 - 62 * q, 2), 1 + 1.6 * q, 30, i - q, 4, -1)
                dr.lines(i // 2, 10, (0xC4, 0xC4, 0xCA), 30, 330, 5, 1)
            else:
                for q in range(3):
                    puff(dr, (WX - 10, -40 - 70 * q), w - 3 - q, 44, 70 + q, 6, -1, (0xDC, 0xD0, 0xCA), 14)
            dr.foe(RV)
            out.append(make(dr.items))
            continue
        kick = (0, 0)
        q = shake(since(HIT) - 1, 5)
        u = shake(since(PUSH) - 3, 11, 9)
        dr = Draw(Cam((6, -124), 1.36, kick=(q[0] + u[0], q[1] + u[1])))
        city(dr)
        yer(dr)
        title(dr, "SHOVE", i - 2, 34)
        p = since(PUSH)
        if t < SLIDE:
            if HIT <= t < PUSH:                                # patinaj cizgileri
                ph = (t - HIT - 3) % 7
                if ph > 3 and t > HIT + 3:
                    ft = "lf" if int((t - HIT - 3) // 7) % 2 == 0 else "rf"
                    dr.scuff(V.vec(ft, t)[0], i, 4, 1, size=1.1)
                puff(dr, (128, 4), (i - I[HIT]) % 12, 17, i // 12, 4, 1)
            if p >= 3:
                blast(dr, K.v("x", t) + 110, -150, p - 3, 110, .8, 9, 13, 8)
                dr.seg((104, 12, 0), (V.v("x", t) + 30, 12, 0), 5, (0x8A, 0x8A, 0x90), wb=8)
                for q in range(4):
                    puff(dr, (110 + 60 * q, 4), p - 3 - q, 26, 33 + q, 4, 1)
            dr.foe(RV)
        dr.hero(RK, C.at(t))
        h = K.pose(HIT)["hr"]
        dr.burst(add(h, (10, 0, 0)), since(HIT), 54, 5, GREY)
        dr.burst(add(K.pose(PUSH)["hr"], (10, 0, 0)), p - 1, 66, 6, GLOVE, d=0)
        if YAWN + 4 <= t < YAWN + 18:                          # esneme cizgileri
            e = RK["head"]
            for q in range(3):
                dr.seg((e[0] + 34 + 9 * q, e[1] - 20 - 9 * q, 0), (e[0] + 40 + 9 * q, e[1] - 32 - 9 * q, 0), 3, GREY, wb=1.4, parts=2)
        out.append(make(dr.items))
    return out
