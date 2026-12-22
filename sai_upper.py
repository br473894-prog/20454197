"""Saitama 5: UPPERCUT. Rakip bulutlarin ustune cikar; Saitama bakar, golgeyi fark eder, poseti kurtarir."""
import math

from sai_motor import *  # noqa: F401,F403

LOW, UP, GOK, HOLE, LOOK, SEE, PICK, FALL, END = 15, 26, 29, 47, 60, 86, 94, 116, 150
KX, BX = -112, -84                                             # poset, rakibin dusecegi yerde


def scene():
    K = Fig(SUIT, x=KX, h=97, lean=2, chest=6, neck=3, rh=(8, -71, 0), rf=(KX - 14, 0, 0), lf=(KX + 14, 0, 0), tw=0)
    V = Fig(BLACK, x=64, h=90, yaw=180, lean=9, chest=8, neck=2, rf=(90, 0, 0), lf=(38, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4), pitch=0, air=0, ra=(-6, -88, 0), la=(18, -82, 0))
    k, v = K.k, V.k
    # ---- bir adimla altina girer, cokup kurulur
    K.hold(4, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    k(8, h=93, lean=6)
    K.step("lf", 5, 13, KX + 112, lift=8)
    k(13, x=KX + 78, h=72, lean=16, chest=10, neck=-14, tw=-22, rh=(-6, -72, 10), lh=(34, -26, 0))
    K.step("rf", 11, 18, KX + 64, lift=6)
    k(19, x=KX + 90, h=58, lean=22, chest=12, neck=-20, tw=-30, rh=(-14, -74, 14), lh=(36, -20, 0))
    k(UP - 3, x=KX + 90, h=56, lean=23, chest=12, neck=-20, tw=-32, rh=(-16, -74, 14))
    k(UP, x=KX + 112, h=84, lean=12, chest=4, neck=-14, tw=30, lh=(-14, -46, 0))
    k(UP, "hit", rh=(34, 4, 0))
    k(UP + 2, x=KX + 112, h=104, lean=0, chest=-6, neck=-22, rh=(22, 74, 0), lh=(-12, -56, 0))
    K.touch(UP, UP + .6, "rh", lambda t: add(V.pose(t)["head"], (-6, 25, 0)), 1.4)
    k(LOOK - 1, x=KX + 92, h=97, lean=0, chest=-2, neck=-22, tw=0, rh=(8, -71, 0), lh=(4, -72, 0))
    K.hold(UP + 4, "rf", "lf")
    k(LOOK - 1, rf=(KX + 78, 0, 0), lf=(KX + 106, 0, 0))
    # ---- elini siper edip goge bakar
    k(LOOK, neck=-20, lh=(4, -72, 0))
    k(LOOK + 9, neck=-26, chest=-4, lh=(17, 28, -4))
    k(SEE - 2, neck=-26, chest=-4, lh=(17, 28, -4))
    k(SEE + 5, neck=18, chest=8, lh=(4, -72, 0))               # yerdeki golgeyi gorur
    # ---- poseti alir, bir iki adim one gecer
    K.hold(PICK, "x", "h", "lean", "chest", "neck", "rh", "rf", "lf")
    k(PICK + 6, h=50, lean=12, chest=8, neck=14, rh=(-30, -70, 0))
    k(PICK + 9, h=50, rh=(-30, -70, 0))
    k(PICK + 14, h=96, lean=5, chest=6, neck=4, rh=(-4, -76, 0))
    K.touch(PICK + 6, PICK + 9, "rh", lambda t: (BX + 24, -43, 0), 3)
    x = KX + 92
    for q in range(2):
        t = PICK + 10 + 7 * q
        ft = "lf" if q == 0 else "rf"
        K.hold(t, "lf", "rf")
        K.step(ft, t, t + 6.5, x + 52 * (q + 1) + (24 if q == 0 else 0), lift=8)
        k(t + 7, x=x + 50 * (q + 1), h=95)
    k(PICK + 26, h=97, lean=2, neck=3, rh=(2, -75, 0))
    k(FALL + 12, neck=3)
    k(FALL + 20, neck=16, chest=10)
    # ---- rakip: cenesinden kalkar
    V.hold(UP - 1, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    v(UP, lean=6, chest=4, neck=-2)
    v(UP + .5, air=1)
    v(UP + 2, x=70, h=170, lean=-10, chest=-16, neck=-42, rh=(30, -64, 0), lh=(38, -58, 0), ra=(4, -96, 0), la=(18, -92, 0), pitch=-14)
    v(HOLE, "l", h=2700, x=64, pitch=-40)
    v(LOOK, "l", h=4400, pitch=-60)
    v(LOOK + 1, h=2600, x=BX + 6, pitch=-90)
    v(FALL - 9, h=1000, lean=4, chest=6, neck=12, rh=(56, 24, 0), lh=(60, 4, 0), ra=(40, -80, 0), la=(56, -66, 0))
    v(FALL, "l", h=12, pitch=-90)
    v(FALL + 1, h=10, lean=2, chest=4, neck=14, rh=(40, 40, 0), lh=(48, 26, 0))
    v(FALL + 5, h=34, pitch=-96, ra=(26, -86, 0), la=(12, -94, 0))
    v(FALL + 9, h=9, pitch=-90, ra=(6, -98, 0), la=(24, -86, 0), rh=(0, 74, 0), lh=(10, -76, 0), neck=20)
    return K, V


def frames():
    K, V = scene()
    C = Cape(K, END, lambda t: (0, -16, 0) if UP - 1 <= t < UP + 7 else ((10, -5, 0) if FALL <= t < FALL + 5 else (0, 0, 0)))
    tl = Timeline(END)
    tl.stop(UP, 4)
    tl.stop(FALL, 2)
    T = tl.build()
    I = {n: tl.idx(n) for n in (LOW, UP, GOK, HOLE, LOOK, FALL)}
    r0 = random.Random(6)
    CL = [(r0.uniform(-60, W + 60), -500 - 170 * q, r0.uniform(60, 170), q) for q in range(12)]
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        b = since(UP)
        if LOW <= t < UP:                                      # ---- alcaktan: coker, kurulur
            u = since(LOW) / (UP - LOW)
            dr = Draw(Cam((K.v("x", t) + 16, -104, 0), 1.7 + .15 * u, 48, -20, 270, -5))
            dr.hero(K.pose(t, 1), C.at(t), 4)
            out.append(make(dr.items, YEL))
            continue
        if 0 <= b < 4:
            cam = Cam((40, -170), 1.5)

            def draw(dr):
                q = cam.scr(K.pose(UP)["hr"])
                if b % 2:
                    for m in range(13):
                        x = (m - 6) * 26
                        dr.needle((q[0] + x * .3, q[1] + 24 - 5 * abs(m - 6)), (q[0] + x * 2.6, -260), (40, 12, 26, 8)[(m + b) % 4], dr.mono[0], 9, 1, .5)
                dr.foe(V.pose(UP))
                dr.hero(K.pose(UP), C.at(UP))
            out.append(impact(cam, b, K.pose(UP)["hr"], draw, 15, 110))
            continue
        if GOK <= t < LOOK:                                    # ---- goge dogru takip
            h = V.v("h", t)
            cy = -min(h + 20, 2560)
            sc = 1.25
            dr = Draw(Cam((64, cy), sc))
            if cy > -900:
                city(dr)
                yer(dr)
            for x, y, s, q in CL:
                Y = H / 2 + (y - cy) * sc * .8
                if -200 < Y < H + 200:
                    cloud(dr, (x, Y), s, q)
            if t < HOLE:
                r = random.Random(i // 2)
                for q in range(14):
                    x, y = r.uniform(0, W), r.uniform(-60, H)
                    dr.needle((x, y), (x, y + r.uniform(90, 240)), r.uniform(3, 7), WHITE if q % 3 else (0x7A, 0xA8, 0xCC), 6, 1)
            e = since(HOLE)
            Yb = H / 2 + (-2700 - cy) * sc                     # bulut tabakasi ve acilan delik
            for q in range(15):
                x = -40 + 66 * q
                d = x - W / 2
                push = 0 if e < 0 else (150 * (1 - math.exp(-e / 4))) * math.exp(-(d / 210) ** 2)
                X = x + math.copysign(push, d or 1)
                if -260 < Yb < H + 200:
                    cloud(dr, (X, Yb + 12 * math.sin(q * 2.3)), 92 * (1 - .25 * min(1, push / 150)), 50 + q)
            if e < 0:
                p = V.pose(t)
                dr.foe(p)
            else:                                              # uzaklasip noktaya doner
                k_ = 1.25 * math.exp(-e / 3.2)
                if k_ > .035:
                    p = V.pose(t)
                    d2 = Draw(Cam((p["hip"][0], p["hip"][1]), k_, kick=(0, (Yb - H / 2) * math.exp(-e / 5) - 90 * (1 - math.exp(-e / 5)))))
                    d2.foe(p)
                    dr.items += d2.items
            out.append(make(dr.items, SKY))
            continue
        f = since(FALL)
        if f in (0, 1):
            cam = Cam((-6, -128), 1.36)

            def draw(dr):
                dr.foe(V.pose(FALL))
                dr.hero(K.pose(FALL), C.at(FALL))
            out.append(impact(cam, f, (BX, 0, 0), draw, 21, 90))
            continue
        q = shake(b - 4, 13, 10) if t < GOK else shake(f - 2, 15, 12)
        dr = Draw(Cam((-6, -128), 1.36, kick=(q[0], -abs(q[1]) * 1.4 if t > GOK else q[1])))
        city(dr)
        yer(dr)
        title(dr, "UPPERCUT", i - 2, 30)
        RK, RV = K.pose(t), V.pose(t)
        held = t >= PICK + 9
        if t < UP + 4:
            dr.foe(RV)
        if LOOK <= t < FALL:                                   # dusenin golgesi buyur
            g = smooth(SEE - 6, FALL, t)
            if g > 0:
                L = 10 + 62 * g
                dr.seg((BX - L, 9, 0), (BX + L, 9, 0), 3 + 6 * g, (0x77, 0x77, 0x7E))
        if f >= 2:
            cracks(dr, BX, f - 2, 13, 110)
            for q in range(4):
                puff(dr, (BX + (q - 1.5) * 34, 4), f - 2, 46, 80 + q, 7, (-1, -.4, .4, 1)[q], life=14)
            from kj_bomb import chunk
            r = random.Random(8)
            for q in range(9):
                vx, vy = r.uniform(-9, 9), r.uniform(7, 17)
                y = -vy * (f - 2) + .95 * (f - 2) ** 2
                if y < 8:
                    chunk(dr, BX + vx * (f - 1), y, r.uniform(16, 34), r.uniform(12, 22), .2 * f * (1 if q % 2 else -1), q)
        if not held:
            bag(dr, (BX + 24, -43))
        if t > LOOK:
            dr.foe(RV)
        if held:
            h = RK["hr"]
            bag(dr, (h[0], h[1] + 3), .06 * math.sin(t * .8) * math.exp(-max(0, t - PICK - 26) / 6))
        dr.hero(RK, C.at(t))
        out.append(make(dr.items))
    return out
