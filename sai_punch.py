"""Saitama 10: SERIOUS PUNCH. Dev isin gelir; tek ciddi yumruk isini, geceyi, bulutlari yarar. Sonra indirim gunu aklina gelir."""
import math

from kj_awaken import bars, wave
from kj_bomb import chunk
from kj_ruin import run, zap
from sai_motor import *  # noqa: F401,F403
from sai_serious import DK, PUR, PUR2, top

YUZ, S2, KUR, ISIN, KART, P, SKYC, UZAY, SON, YUZ2, KOS, END = 42, 62, 84, 122, 136, 164, 196, 226, 250, 306, 344, 376
KX, VX = -190, 270
NC = (0x1B, 0x21, 0x48)                                        # gece sehri


def scene():
    K = Fig(SUIT, x=KX, h=97, lean=2, chest=6, neck=3, rh=(8, -71, 0), rf=(KX - 14, 0, 0), lf=(KX + 14, 0, 0), tw=0)
    V = Fig(BLACK, x=VX, h=90, yaw=180, lean=6, chest=6, neck=2, rf=(VX + 28, 0, 0), lf=(VX - 26, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4), pitch=0, air=0, ra=(-6, -86, 0), la=(18, -82, 0))
    k, v = K.k, V.k
    # ---- rakip: iki eli belinde toplar, sonra ileri iter
    V.hold(3, "x", "h", "lean", "chest", "neck", "rh", "lh")
    v(12, h=78, lean=8, chest=2, neck=-6, tw=-34, rh=(-34, -36, 0), lh=(-26, -44, 0))
    v(ISIN - 1, h=74, lean=6, chest=0, neck=-5, tw=-36, rh=(-37, -36, 0), lh=(-28, -45, 0))
    v(ISIN + 2, h=78, lean=16, chest=8, neck=-12, tw=0)
    v(ISIN + 2, "hit", rh=(72, 2, 0), lh=(72, -8, 0))
    # ---- Saitama: agir, tam bir kurulma
    K.hold(KUR - 4, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf", "tw")
    K.step("lf", KUR - 2, KUR + 8, KX + 62, lift=8, z=8)
    K.step("rf", KUR + 4, KUR + 12, KX - 34, lift=5, z=-8)
    k(KUR + 16, x=KX + 8, h=80, lean=-4, chest=-7, neck=9, tw=-34, rh=(-48, -10, 18), lh=(46, -6, -8))
    k(ISIN, h=77, x=KX + 6, lean=-7, chest=-10, neck=13, tw=-40, rh=(-55, -6, 20), lh=(52, 0, -10))
    k(P - 4, h=76, x=KX + 5, lean=-8, chest=-11, neck=14, tw=-42, rh=(-57, -5, 20))
    k(P, x=KX + 44, h=78, lean=22, chest=13, neck=-17, tw=36, lh=(-10, -52, 0))
    k(P, "hit", rh=(78, 5, 0))
    K.hold(P - 5, "lf", "rf")
    K.step("lf", P - 4, P - 1, KX + 98, lift=8)
    K.step("rf", P - 3, P, KX - 12, lift=4)
    k(P + 2, x=KX + 46)
    k(SON + 24, x=KX + 46, h=79, lean=21, chest=13, neck=-17, tw=36, rh=(77, 4, 0), lh=(-10, -52, 0))
    K.hold(SON + 22, "rf")
    K.step("rf", SON + 25, SON + 34, KX + 66, lift=6)
    k(SON + 38, x=KX + 82, h=97, lean=2, chest=6, neck=3, tw=0, rh=(8, -71, 0), lh=(4, -72, 0))
    # ---- hatirlar ve kosarak gider
    K.hold(KOS, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    k(KOS + 1, yaw=0)
    k(KOS + 5, yaw=180, h=88, lean=8)
    run(K, KOS + 5, KOS + 25, KX + 82, KX - 520, -1, 4)
    k(KOS + 3, rf=(KX + 80, -8, 0), lf=(KX + 82, -6, 0))
    k(KOS + 5, rf=(KX + 90, 0, 0), lf=(KX + 66, 0, 0))
    V.hold(ISIN + 3, "x", "h", "lean", "chest", "neck", "rh", "lh")
    v(P + 3, air=0, pitch=0)
    V.hold(P + 3, "rf", "lf", "h", "x", "lean", "chest", "neck", "rh", "lh")
    v(P + 3.5, air=1)
    v(P + 5.5, x=VX + 70, h=130, pitch=-26, lean=30, chest=22, neck=20, rh=(72, 6, 0), lh=(70, -10, 0), ra=(56, -64, 0), la=(66, -50, 0))
    v(P + 15, "l", x=VX + 1500, h=330, pitch=-560)
    return K, V


def isin(dr, x0, x1, y, w, f):
    """Isin: katmanli govde, kenarda kosan dalgalar, bas kisimda patlama."""
    for m, c in ((1.3, DK), (1.12, PUR), (.74, PUR2), (.4, WHITE)):
        dr.seg((x0, y, 0), (x1, y, 0), w * m, c)
    r = random.Random(3)
    s = 1 if x1 > x0 else -1
    for q in range(16):
        off, sp, L = r.random(), r.uniform(30, 60), r.uniform(120, 260)
        X = min(x0, x1) + (off * 2000 + sp * f * s) % max(1, abs(x1 - x0))
        e = 1 if q % 2 else -1
        Y = y + e * w * r.uniform(.5, .68)
        dr.needle(dr.cam.scr((X, Y, 0)), dr.cam.scr((X - s * L, Y + e * 10, 0)), 15, (DK, PUR, PUR2)[q % 3], 7, 1, .3)


def gece(dr, col=(0x0C, 0x0F, 0x24)):
    city(dr, col=NC)
    dr.seg((-2400, 60, 0), (3600, 60, 0), 104, col)
    dr.seg((-2400, 9, 0), (3600, 9, 0), 3.4, (0x5C, 0x6A, 0xB4))


def yarik(dr, x0, x1):
    """Yumrugun actigi, ufka giden yarik."""
    r = random.Random(2)
    G = (0x5A, 0x50, 0x4C)
    dr.seg((-2400, 8.5, 0), (x0, 8.5, 0), 3.4, (0xB4, 0xB4, 0xB8))
    P_ = [(x0, 8.5)]
    x = x0
    while x < x1:
        x += r.uniform(26, 60)
        P_.append((x, 8 + 96 * min(1, (x - x0) / 210) ** .7 + r.uniform(-9, 9)))
    for A, B in zip(P_, P_[1:]):
        dr.seg((*A, 0), (*B, 0), 8, G)
    for q, (x, y) in enumerate(P_[2::3]):
        dr.seg((x, y, 0), (x + r.uniform(-24, 24), y + r.uniform(20, 60), 0), 5, G, wb=1, parts=3)
        if q % 2:
            chunk(dr, x + 20, y - 8, r.uniform(20, 46), r.uniform(14, 28), r.uniform(-1, 1), q)


def frames():
    K, V = scene()

    def wind(t):
        if KUR - 4 <= t < P:
            g = smooth(KUR - 4, KUR + 20, t)
            return ((-24 - 4 * math.sin(.4 * t)) * g, (-9 - 4 * math.sin(.55 * t)) * g, 0)
        if P <= t < SON + 20:
            return (-32 * math.exp(-max(0, t - P - 30) / 40), -8, 0)
        return (0, 0, 0)
    C = Cape(K, END, wind)
    tl = Timeline(END)
    tl.stop(P, 7)
    T = tl.build()
    I = {n: tl.idx(n) for n in (YUZ, S2, KUR, ISIN, KART, P, SKYC, UZAY, SON, YUZ2, KOS)}
    fp = K.pose(P)["hr"]
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        RK, RV = K.pose(t), V.pose(t)
        orb = lerp(RV["hr"], RV["hl"], .5)
        if t < YUZ:                                            # ---- gece coker, rakip toplar
            dr = Draw(Cam((40, -138), 1.12))
            gece(dr)
            g = smooth(10, YUZ + 10, t)
            r = random.Random(7)
            for q in range(20):
                an, off = r.uniform(0, math.tau), r.random()
                e = 1 - (off + t * .05) % 1
                R_ = 40 + 270 * e
                if t > 9:
                    dr.needle(dr.cam.scr((orb[0] + R_ * math.cos(an), min(4, orb[1] + R_ * math.sin(an)), 0)), dr.cam.scr((orb[0] + (R_ + 44) * math.cos(an), min(4, orb[1] + (R_ + 44) * math.sin(an)), 0)), 6, (PUR, PUR2)[q % 2], 5, 1)
            dr.foe(RV, 3.0)
            if g > 0:
                top(dr, (orb[0] + 6, orb[1]), 10 + 70 * g, i)
            dr.hero(RK, C.at(t))
            out.append(make(dr.items, NIGHT))
            continue
        if t < KUR:                                            # ---- bakis + soz
            a = since(YUZ)
            dr = Draw(Cam((0, 0)))
            serious(dr, .3 + .7 * a / (KUR - YUZ), .8)
            bars(dr, 1)
            s, a2 = ("KILLER MOVE...", a) if t < S2 else ("SERIOUS SERIES...", since(S2))
            if a2 >= 2:
                text(dr, s, W / 2 - text_w(s, 27) / 2, 442, 27, WHITE, w=5.4, reveal=min(1, (a2 - 1) / 9))
            out.append(make(dr.items))
            continue
        if t < ISIN:                                           # ---- kurulma: hava yumruga dogru cekilir
            a = since(KUR)
            u = smooth(0, 38, a)
            R = K.pose(t, 1)
            dr = Draw(Cam((0, 0)))
            kayalar(dr, a, 10, 5, 3.4, .9, 90)
            d = Draw(Cam((K.v("x", t) - 6, -124, 0), 1.72 + .3 * u, -36, 5, 360, -4))
            h = d.cam.scr(R["hr"])
            r = random.Random(5)
            for q in range(34):
                an, off, sp = r.uniform(0, math.tau), r.random(), r.uniform(.05, .09)
                e = 1 - (off + sp * a) % 1
                R_ = 60 + 620 * e * e
                L = 40 + 190 * e
                if a > 9:
                    dr.needle((h[0] + R_ * math.cos(an), h[1] + R_ * math.sin(an)), (h[0] + (R_ + L) * math.cos(an), h[1] + (R_ + L) * math.sin(an)), 4 + 9 * e, ((0x14, 0x04, 0x06), GLOVE, WHITE)[q % 3 if q % 5 else 2], 6, 1, .6)
            d.hero(R, C.at(t), 4.5)
            dr.items += d.items
            out.append(make(dr.items, RED))
            continue
        if t < KART:                                           # ---- isin gelir
            a = t - ISIN
            q = shake(int(a - 2) % 4, 6) if a > 2 else (0, 0)
            dr = Draw(Cam((40, -138), 1.12, kick=q))
            gece(dr)
            if a < 2:
                dr.foe(RV, 3.0)
                top(dr, (orb[0] - 10, orb[1]), 84, i)
            else:
                xb = max(KX + 118, orb[0] - 62 * (a - 1))
                isin(dr, orb[0] - 20, xb, -146, 150 * min(1, (a - 1) / 3), i)
                for m in range(9):
                    an = math.pi - 1.35 + 2.7 * m / 8
                    c = dr.cam.scr((xb - 20, -146, 0))
                    dr.needle((c[0] + 70 * math.cos(an), c[1] + 70 * math.sin(an)), (c[0] + (130 + 26 * ((m * 5 + i) % 4)) * math.cos(an * .96), c[1] + (130 + 26 * ((m * 5 + i) % 4)) * math.sin(an)), 26, (DK, PUR, PUR2)[m % 3], 6, 1, .3)
                dr.foe(RV, 3.0)
            dr.hero(RK, C.at(t))
            out.append(make(dr.items, NIGHT))
            continue
        if t < P:
            if t < P - 4:
                a = since(KART)

                def back(dr):
                    kayalar(dr, a, 14, 11, 2.6, 1.2)
                out.append(kart([("SERIOUS", 122), ("PUNCH", 122)], a, RED, back=back))
            else:                                              # bir nefeslik sessizlik: bembeyaz, yalniz o
                dr = Draw(Cam((KX + 60, -124), 1.36))
                dr.hero(RK, C.at(t))
                out.append(make(dr.items))
            continue
        b = since(P)
        if b < 7:                                              # ---- darbe: 7 kare, kamera kipirdamaz
            cam = Cam((KX + 150, -136), 1.36)
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[b % 2]
            dr = Draw(cam, (ink, inv))
            p = cam.scr(fp)
            if b in (0, 1, 3):
                dr.rays(p, 60 if b else 20, 1000, 60, ink, 40 + b, 30)
            if b == 2:
                dr.flat((p[0] + 20, p[1]), (W + 300, p[1]), 26, ink)
            if b >= 3:                                         # isin ortadan yarilir
                for m in range(25):
                    y = (m - 12) * 20
                    dr.needle((p[0] - 10 + 6 * abs(m - 12), p[1] + y * .25), (W + 340, p[1] + y * (1.5 + .25 * b)), (44, 10, 24, 8, 32)[(m + b) % 5], ink, 11, 1, .55)
            dr.hero(RK, C.at(t))
            out.append(make(dr.items, K_ if inv == BLACK else W_))
            continue
        if t < SKYC:                                           # ---- isin ve gece yarilir, arkasindan gunduz cikar
            a = b - 7
            cam = Cam((250, -205), .74, kick=shake(a, 30, 22))
            dr = Draw(cam)
            fx = fp[0] + 60 + 74 * a
            gece(dr)
            u = max(0, (a - 3) / 20)
            if fx < VX - 10:
                isin(dr, orb[0] - 20, fx + 60, -146, 150, i)
            c = cam.scr((fp[0], fp[1], 0))
            # acilan gunduz: yumruktan saga genisleyen kama; sonunda tepe noktasi sola kayar, gece kalmaz
            X1 = min(W + 60, cam.scr((fp[0] + 74 * a * 1.5 + 200, 0, 0))[0])
            k_ = smooth(.45, 1, u)
            ax, th = c[0] - 1500 * k_ ** 2, .08 + .5 * min(1, u * 1.6) + 1.2 * k_
            x = max(-30, ax)
            r = random.Random(1)
            while x < X1:
                h_ = min(H * 1.4, (x - ax) * math.tan(min(1.45, th))) * r.uniform(.94, 1.06) + 5
                dr.flat((x, c[1] - h_ + 14), (x, c[1] + h_ - 14) if h_ > 15 else (x, c[1]), 30, WHITE)
                x += 21
            for q in range(26):                                # yana savrulan isin parcalari
                r = random.Random(q)
                e = a - (q % 13)
                if 0 <= e < 12:
                    s = 1 if q % 2 else -1
                    x = fp[0] + 60 + 74 * (q % 13)
                    X, Y = x + 16 * e, fp[1] + s * (50 + 30 * e)
                    dr.needle(cam.scr((X, Y, 0)), cam.scr((X + 120, Y + s * r.uniform(60, 150), 0)), 34 * (1 - e / 12), (PUR, DK, PUR2)[q % 3], 7, 1, .35)
            for m, (d, w_, h, col) in enumerate(((0, 48, 260, OUT), (2, 22, 230, SUIT), (4, 38, 300, GLOVE), (7, 18, 240, OUT), (10, 26, 320, GREY), (14, 14, 260, OUT))):
                e = a - d
                if 0 <= e < 18:
                    wave(dr, fp[0] + 60 + 84 * e, -140, h * (.3 + .7 * min(1, e / 5)) + 6 * e, w_ * math.exp(-e / 11), col, .34, m)
            blast(dr, fp[0] + 40, fp[1], a, 150, 1.8, 20, 27, 41)
            for q in range(10):
                puff(dr, (fp[0] + 60 + 96 * q, 4), a - q * 1.1, 60, 600 + q, 6, 1, (0xD6, 0xD2, 0xD0), 20)
            if t < P + 22 and t >= P:
                dr.foe(RV, 0 if u > .5 else 3.0)
            dr.hero(RK, C.at(t), 2.8)
            out.append(make(dr.items, NIGHT))
            continue
        if t < UZAY:                                           # ---- bulut denizi ufka kadar ikiye ayrilir
            a = since(SKYC)
            dr = Draw(Cam((0, 0)))
            hz = 150
            for q in range(13):
                d = 1 - q / 13                                 # 1 uzak, 0 yakin
                y = hz + (H - hz + 60) * (1 - d) ** 1.7
                s = 26 + 190 * (1 - d) ** 1.4
                g = smooth(3 + 13 * d, 13 + 16 * d, a)
                n = int(W / s) + 4
                for m in range(-n, n + 1):
                    x = m * s * 1.15 + (q % 2) * s * .5
                    x += math.copysign(1, x or 1) * g * (30 + 330 * (1 - d) ** 1.2) * math.exp(-abs(x) / (120 + 420 * (1 - d)))
                    if abs(x) < W / 2 + s:
                        for w_, cc, dy in ((s * 1.12, (0xC4, 0xD8, 0xEA), .14 * s), (s, WHITE if q % 2 else (0xF2, 0xF8, 0xFC), 0)):
                            dr.flat((W / 2 + x, y + dy), (W / 2 + x + s * .22, y + dy), w_, cc)
            if a < 17:                                         # onden giden basinc cizgisi
                u = a / 17
                y0, y1 = H + 40 - (H - hz) * min(1, u * 1.25), H + 40 - (H - hz) * max(0, u * 1.25 - .4)
                dr.needle((W / 2, y0), (W / 2, y1), 46 * (1 - u) + 5, OUT, 9, 1, .7)
            out.append(make(dr.items, SKY))
            continue
        if t < SON:                                            # ---- uzaydan: iz gezegenin kenarindan disari tasar
            a = since(UZAY)
            dr = Draw(Cam((0, 0)))
            r = random.Random(19)
            for q in range(70):
                x, y = r.uniform(0, W), r.uniform(0, H)
                dr.flat((x, y), (x + .1, y), r.choice((1.4, 2, 2, 3.2)), WHITE if q % 4 else (0xB8, 0xCC, 0xFF))
            c, R_ = (W * .42, H + 330), 560
            dr.flat(c, (c[0] + .1, c[1]), 2 * R_ + 22, (0x9A, 0xD4, 0xFA))
            dr.flat(c, (c[0] + .1, c[1]), 2 * R_, (0x2A, 0x78, 0xC4))
            for q in range(26):                                # kara ve bulut seritleri
                an, rr, L = r.uniform(-2.6, -.55), r.uniform(.62, .97) * R_, r.uniform(.05, .2)
                col = (0x4E, 0x9A, 0x5A) if q < 9 else WHITE
                P_ = [(c[0] + rr * math.cos(an + L * s / 5), c[1] + rr * math.sin(an + L * s / 5)) for s in range(6)]
                for s in range(5):
                    dr.flat(P_[s], P_[s + 1], (26 if q < 9 else 11) * math.sin(math.pi * (s + .6) / 5.2), col)
            u = min(1, a / 9)
            n = 22
            for w_, cc in ((26, (0x16, 0x4E, 0x92)), (11, WHITE)):
                for s in range(int(n * u)):
                    A, B = [(c[0] + R_ * .93 * math.cos(q), c[1] + R_ * .93 * math.sin(q)) for q in (-2.35 + 1.2 * s / n, -2.35 + 1.2 * (s + 1) / n)]
                    dr.flat(A, B, w_ * (.35 + .65 * s / n), cc)
            if a > 7:                                          # uzaya kacan basinc
                e = a - 7
                A = (c[0] + R_ * .93 * math.cos(-1.15), c[1] + R_ * .93 * math.sin(-1.15))
                for m in range(9):
                    an = -.36 + .05 * (m - 4)
                    L0, L1 = 60 * max(0, e - 5) * (1 + .1 * (m % 3)), min(900, 95 * e * (1 + .13 * (m * 3 % 4)))
                    if L1 > L0:
                        dr.needle((A[0] + L0 * math.cos(an), A[1] + L0 * math.sin(an)), (A[0] + L1 * math.cos(an), A[1] + L1 * math.sin(an)), (13, 6, 9)[m % 3], (WHITE, SUIT, GLOVE)[m % 3], 9, 1, .5)
            out.append(make(dr.items, K_))
            continue
        if YUZ2 <= t < KOS:                                    # ---- "indirim gunu bugundu!"
            a = since(YUZ2)
            m = 1.0 * smooth(12, 14, a)
            dr = Draw(Cam((0, 0)))
            if a >= 12:
                dr.rays((W / 2, H * .5), 330, 900, 34, OUT, 3 + (a // 3) % 3, 12)
            face(dr, (W / 2, H / 2 - 24), .92, (0, 0), 9, m, 16 * m)
            if a >= 13:
                s, z = "SALE DAY IS TODAY!", 1 + .35 * (1 - min(1, (a - 13) / 3)) ** 2
                size = 50 * z
                x = W / 2 - text_w(s, size) / 2 + 5
                text(dr, s, x, 446 - size / 2 - 24, size, BLACK, w=size * .36)
                text(dr, s, x, 446 - size / 2 - 24, size, WHITE, w=size * .2)
            out.append(make(dr.items, YEL if a >= 12 else W_))
            continue
        a = since(SON)                                         # ---- sessizlik: ufka giden yarik, ayrilmis bulutlar
        far = t < SON + 24
        dr = Draw(Cam((190, -190), .74) if far else Cam((KX + 170, -132), 1.24))
        for q in range(9):
            s = 1 if q % 2 else -1
            cloud(dr, (W * .62 + s * (190 + 62 * q) + (0 if far else 40 * s), 54 + 15 * (q % 4)), 78 + 9 * (q % 3), 80 + q)
        yarik(dr, KX + 150, 1500)
        for q in range(9):
            puff(dr, (KX + 230 + 100 * q, 40), a + 5 + q, 60, 800 + q, 5, 0, (0xE2, 0xE4, 0xE8), 34)
        if t >= KOS + 5:
            e = t - KOS - 5
            for q in range(7):
                puff(dr, (KX + 70 - 86 * q, 4), e - 2.6 * q, 44, 900 + q, 6, 1, life=15)
        dr.hero(RK, C.at(t), 2.8 if far else 3.0)
        if KOS + 9 < t < KOS + 22:
            dr.lines(i // 2, 7, (0x9A, 0x9A, 0xA2), 150, 400, 5, -1)
        out.append(make(dr.items, SKY))
    return out
