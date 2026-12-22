"""Saitama 8: SERIOUS TABLE FLIP. Zemini kenarindan tutar, sehirle birlikte masa gibi devirir."""
import math

from deneme import curve
from sai_motor import *  # noqa: F401,F403

DIG, LIFT, FLIP, KIR, ALT, DUS, MED, END = 18, 30, 42, 66, 78, 98, 132, 172
KX, EX, PX, TH = -112, -64, 900, 118                           # tutulan kenar, menteşe, plaka kalinligi
L = PX - EX
NP = 6
ROCK, ASF = (0x5A, 0x50, 0x4C), (0x8C, 0x8A, 0x8E)
BLD = [(2.35, 92, 230), (3.45, 74, 160), (4.4, 104, 290), (5.35, 70, 190)]     # (parca konumu, en, boy)


def ang(t):
    return curve([(0, 0, "m"), (LIFT, 0, "m"), (FLIP - 2, 8.5, "m"), (FLIP, 10, "l"), (FLIP + 10, 44, "l"), (KIR, 96, "m"), (DUS, 150, "m")], t)


def rigid(t):
    """Plaka: (nokta, aci). Donme merkezi sag uc; firlayinca o da kalkar."""
    e = max(0, t - FLIP - 5)
    return (PX + 5 * e, 8 - 15 * e + .1 * e * e), math.radians(ang(t))


def at(t, u, v):
    """Plaka uzerindeki yerel nokta (u: soldan, v: derinlik) -> dunya."""
    P, a = rigid(t)
    x, y = u - L, v
    return (P[0] + x * math.cos(a) - y * math.sin(a), P[1] + x * math.sin(a) + y * math.cos(a), 0)


def _pieces():
    out = []
    for i in range(NP):
        r = random.Random(i + 4)
        c0, c1 = at(KIR, L * (i + .5) / NP, TH / 2), at(KIR - 1, L * (i + .5) / NP, TH / 2)
        out.append((c0, ((c0[0] - c1[0]) * .5 + r.uniform(-6, 9), (c0[1] - c1[1]) * .45 - r.uniform(1, 9)), r.uniform(-4.5, 4.5)))
    return out


PIECES = _pieces()
G_ = 1.15


def piece(t, i):
    """Kirilma sonrasi parca: (merkez, aci, yere degme ani)."""
    c, v, w = PIECES[i]
    e = max(0, t - KIR)
    fl = 40 + 14 * (i % 3)
    vy = v[1]
    T = (-vy + math.sqrt(max(0, vy * vy + 2 * G_ * (fl - c[1])))) / G_
    q = min(e, T)
    return (c[0] + v[0] * q, c[1] + vy * q + .5 * G_ * q * q), math.radians(ang(KIR) + w * q), KIR + T


def slab(dr, t, dark=0.0):
    m = (lambda c: mix(c, OUT, dark))
    for i in range(NP):
        if t < KIR:
            f = lambda u, v, i=i: at(t, L * (i + .5) / NP + u, v)
        else:
            c, a, _ = piece(t, i)
            f = lambda u, v, c=c, a=a: (c[0] + u * math.cos(a) - (v - TH / 2) * math.sin(a), c[1] + u * math.sin(a) + (v - TH / 2) * math.cos(a), 0)
        w2 = L / NP / 2
        for pos, bw, bh in BLD:                                # binalar plakaya bagli
            if int(pos) == i:
                u0 = (pos - i - .5) * L / NP
                n = 4
                for q in range(n):
                    uu = u0 + bw * ((q + .5) / n - .5)
                    dr.seg(f(uu, -8), f(uu, -bh + bw / n / 2), bw / n + 2, m((0xB4, 0xB8, 0xC2)))
                P = [f(u0 - bw / 2, 0), f(u0 - bw / 2, -bh), f(u0 + bw / 2, -bh), f(u0 + bw / 2, 0)]
                for A, B in zip(P, P[1:]):
                    dr.seg(A, B, 5, OUT)
                for q in range(int(bh / 46)):
                    dr.seg(f(u0 - bw * .24, -30 - 44 * q), f(u0 + bw * .24, -30 - 44 * q), 10, m((0x74, 0x78, 0x84)))
        r = random.Random(i)
        rows = 5
        E = []
        for j in range(rows):                                  # kaya: alta dogru daralan, kenari kirik serit
            v = 14 + (TH - 14) * (j + .5) / rows
            ins = (j / rows) ** 1.5 * 34
            a_, b_ = -w2 + 11 + ins * r.uniform(.3, 1.2), w2 - 11 - ins * r.uniform(.3, 1.2)
            E.append((a_, b_, v))
        for a_, b_, v in E:
            dr.seg(f(a_, v), f(b_, v), 27, OUT)
        for a_, b_, v in E:
            dr.seg(f(a_, v), f(b_, v), 22.5, m(mix(ROCK, OUT, .09 * E.index((a_, b_, v)))))
        dr.seg(f(-w2 + 8, 6), f(w2 - 8, 6), 21, OUT)
        dr.seg(f(-w2 + 8, 6), f(w2 - 8, 6), 15, m(ASF))
        x = -w2 * .3
        for s in range(3):
            y = r.uniform(-24, 24)
            dr.seg(f(x, 26 + 26 * s), f(x + y, 48 + 26 * s), 3, OUT, wb=1.5, parts=2)
            x += y


def cukur(dr, a=99):
    """Plakanin yerinde kalan bosluk."""
    r = random.Random(3)
    P = [(EX, 8), (EX + 10, 50), (EX + 34, TH - 14)]
    x = EX + 34
    while x < PX - 60:
        x += r.uniform(38, 74)
        P.append((x, TH - 14 + r.uniform(-16, 18)))
    P += [(PX - 12, 58), (PX, 8)]
    dr.seg((-2400, 8.5, 0), (EX, 8.5, 0), 3.4, (0xB4, 0xB4, 0xB8))
    dr.seg((PX, 8.5, 0), (3600, 8.5, 0), 3.4, (0xB4, 0xB4, 0xB8))
    for A, B in zip(P, P[1:]):
        dr.seg((*A, 0), (*B, 0), 8, ROCK)


def scene():
    K = Fig(SUIT, x=KX, h=97, lean=2, chest=6, neck=3, rh=(8, -71, 0), rf=(KX - 14, 0, 0), lf=(KX + 14, 0, 0))
    V = Fig(BLACK, x=150, h=90, yaw=180, lean=9, chest=8, neck=2, rf=(176, 0, 0), lf=(124, 0, 0), rh=(30, -10, 4), lh=(40, -2, -4), pitch=0, air=0, ra=(-6, -86, 0), la=(18, -82, 0))
    k, v = K.k, V.k
    K.hold(5, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    K.step("rf", 5, 10, KX - 30, lift=5)
    k(DIG - 2, x=KX - 16, h=36, lean=46, chest=18, neck=-22, rh=(34, -54, 0), lh=(38, -52, 0))
    k(LIFT, h=36)
    e = lambda t: add(at(t, 0, 0), (-3, 4, 0))
    K.touch(DIG, FLIP - 1, "rh", e, 2)
    K.touch(DIG, FLIP - 1, "lh", lambda t: add(e(t), (6, 0, 0)), 2)
    k(FLIP - 2, x=KX - 8, h=88, lean=10, chest=4, neck=-8, rh=(44, -8, 0), lh=(48, -6, 0))
    k(FLIP + 2, x=KX + 2, h=99, lean=4, chest=-4, neck=-16, rh=(38, 66, 0), lh=(44, 62, 0))
    k(FLIP + 20, rh=(34, 68, 0), lh=(40, 64, 0), x=KX + 2, h=98)
    # ---- ellerini silkeler
    k(MED, x=KX + 2, h=97, lean=2, chest=6, neck=4, rh=(30, -14, 0), lh=(32, -18, 0))
    for q in range(4):
        s = 9 if q % 2 else -9
        k(MED + 5 + 4 * q, rh=(30, -16 + s, 0), lh=(32, -16 - s, 0))
    k(MED + 27, rh=(8, -71, 0), lh=(4, -72, 0), neck=3)
    # ---- rakip: zemin egilince dengesi gider, sonra gokte
    V.hold(LIFT - 1, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    v(LIFT + 2, neck=22, chest=14)                             # yere bakar
    u0 = 150 - EX
    for t in (LIFT + 4, LIFT + 7, FLIP - 2, FLIP):
        p = at(t, u0 + 2.2 * (t - LIFT), 0)
        for f, dx in (("rf", 26), ("lf", -26)):
            q = at(t, u0 + 2.2 * (t - LIFT) + dx, 0)
            v(t, "l", **{f: (q[0], q[1] - 8, 0)})
        v(t, x=p[0] + 4, h=-p[1] + 84, lean=-10, chest=-8, neck=-12, rh=(40, 30, 0), lh=(46, 18, 0))
    p = at(FLIP, u0 + 26, 0)
    v(FLIP + .5, air=1)
    v(FLIP, ra=(-10, -84, 0), la=(24, -78, 0), pitch=0)
    for t in range(FLIP + 1, DUS + 24, 3):
        a = t - FLIP
        v(t, "l", x=p[0] + 11 * a, h=-p[1] + 90 + 34 * a - .47 * a * a, pitch=-22 * a)
    v(FLIP + 6, lean=-10, chest=-14, neck=-20, rh=(50, 40, 0), lh=(60, 10, 0), ra=(30, -80, 0), la=(-10, -90, 0))
    return K, V


def frames():
    K, V = scene()
    C = Cape(K, END, lambda t: (-14 * math.exp(-(t - FLIP) / 9), -12 * math.exp(-(t - FLIP) / 9), 0) if FLIP <= t < FLIP + 26 else (0, 0, 0))
    tl = Timeline(END)
    tl.stop(FLIP, 3)
    T = tl.build()
    I = {n: tl.idx(n) for n in (DIG, LIFT, FLIP, KIR, ALT, DUS, MED)}
    land = [piece(DUS, i)[2] for i in range(NP)]
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        b = since(FLIP)
        RK, RV = K.pose(t), V.pose(t)
        if 0 <= b < 3:
            cam = Cam((40, -120), 1.3)

            def draw(dr):
                slab(dr, FLIP)
                dr.foe(RV)
                dr.hero(RK, C.at(t))
            n = b
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[n % 2]
            dr = Draw(cam, (ink, inv))
            dr.rays(cam.scr((EX, -60, 0)), 90, 900, 44, ink, 5 + n, 20)
            q = Draw(cam)
            slab(q, FLIP)
            for it in q.items:
                it.x24 = bytes(ink if it.x24[:3] == bytes(OUT) else inv) + b"\xff"
            dr.items += q.items
            dr.foe(RV)
            dr.hero(RK, C.at(t))
            out.append(make(dr.items, K_ if inv == BLACK else W_))
            continue
        if t < FLIP:                                           # ---- kenari tutar, kaldirir
            dr = Draw(Cam((40, -120), 1.3, kick=shake(since(LIFT), 3)))
            city(dr)
            title(dr, "SERIOUS TABLE FLIP", i - 2, 36, size=40)
            if t < LIFT:
                yer(dr)
                cracks(dr, EX, since(DIG), 7, 60)
                if t >= DIG + 4:                               # kesilen kenar asagi iner
                    u = smooth(DIG + 4, LIFT, t)
                    dr.seg((EX, 8, 0), (EX + 10 * u, 8 + 60 * u, 0), 5, OUT, wb=2, parts=2)
                puff(dr, (EX, 6), since(DIG), 20, 3, 5)
                dr.foe(RV)
            else:
                cukur(dr)
                slab(dr, t)
                dr.foe(RV)
                for q in range(4):
                    puff(dr, (EX + 50 * q, 30), since(LIFT) - q, 30, 14 + q, 5)
            dr.hero(RK, C.at(t))
            out.append(make(dr.items))
            continue
        if ALT <= t < DUS:                                     # ---- alttan: gokyuzunu kapatan parcalar
            a = since(ALT)
            dr = Draw(Cam((0, 0)))
            from kj_bomb import chunk
            for q in range(4):
                cloud(dr, (130 + 190 * q, 90 + 90 * (q % 2)), 90, 70 + q)
            r = random.Random(17)
            for q in range(22):
                x, y, z0, L_ = r.uniform(-1.5, 1.5), r.uniform(-1.1, 1.1), r.uniform(3.2, 9), r.uniform(120, 330)
                z = z0 - a * .1
                chunk(dr, 300 * x / z * 3, 220 * y / z * 3, L_ * 3 / z, L_ * 2 / z, r.uniform(-2, 2) + a * r.uniform(-.05, .05), q)
            d = Draw(Cam((0, -60), .8 + .012 * a, roll=8 * a, kick=(60, -10)))
            v_ = Fig(BLACK, x=0, h=60, lean=-10, chest=-14, neck=-20, air=1, rh=(50, 40, 0), lh=(60, 10, 0), ra=(30, -80, 0), la=(-10, -90, 0))
            d.foe(v_.pose(0), 3.0)
            dr.items += d.items
            out.append(make(dr.items, SKY))
            continue
        if t < MED:                                            # ---- genis: plaka kalkar, doner, kirilir, yagar
            sh = shake(b - 3, 16, 12)
            for w in land:
                q = shake(i - tl.idx(math.ceil(w)), 12, 8) if w < MED - 1 else (0, 0)
                sh = (sh[0] + q[0], sh[1] + q[1])
            u = smooth(FLIP, FLIP + 12, t)
            dr = Draw(Cam((250 + 190 * u + 170 * smooth(FLIP + 12, KIR + 6, t), -190 - 160 * u), .62 - .20 * u, kick=sh))
            city(dr, gone=lambda X: 0)
            cukur(dr)
            for q in range(9):
                puff(dr, (EX + 110 * q, 60), b - 3 - q * .8, 90, 60 + q, 6, 0, (0xCC, 0xC6, 0xC2), 22)
            slab(dr, t)
            if KIR <= t < KIR + 8:                             # kirilma aninda aradan firlayan kiymik
                for m in range(5):
                    p = at(KIR, L * (m + 1) / NP, TH / 2)
                    dr.burst(p, (t - KIR) / 2, 150, m, ROCK, None)
            for m, w in enumerate(land):
                if t > w:
                    c = piece(t, m)[0]
                    for q in range(3):
                        puff(dr, (c[0] + 70 * (q - 1), 40), t - w - q, 120, 300 + 9 * m + q, 7, q - 1, (0xCC, 0xC6, 0xC2), 24)
            if t < ALT:
                dr.foe(RV)
            dr.hero(RK, C.at(t), 2.4)
            out.append(make(dr.items))
            continue
        a = since(MED)                                         # ---- ellerini silkeler; molozdan bir el
        dr = Draw(Cam((60, -120), 1.3))
        city(dr)
        cukur(dr)
        from kj_bomb import chunk
        r = random.Random(23)
        H_ = 330
        ex, w = smooth(10, 20, a), .22 * math.sin(.5 * a) if a > 20 else 0
        A = (H_, 40 - 80 * ex, 0)
        E = add(A, (10 * w, -38 * ex, 0))
        dr.seg((H_, 60, 0), A, 14, BLACK)
        dr.seg(A, add(E, (30 * w, 0, 0)), 14, BLACK)
        for q in range(5):                                     # molozun ici dolu: tas aralarindan beyaz gorunmesin
            dr.seg((130 + 26 * q, 128 - 17 * q, 0), (700, 128 - 17 * q, 0), 34, (0x2B, 0x2B, 0x30))
        for q in range(26):
            x = 60 + 24 * q + r.uniform(-12, 12)
            chunk(dr, x, 78 - 74 * math.exp(-((x - 330) / 190) ** 2) * r.uniform(.3, 1), r.uniform(60, 120), r.uniform(44, 74), r.uniform(-1, 1), q)
        for q in range(6):
            puff(dr, (100 + 90 * q, 10), a + 7, 70, 400 + q, 6, 0, (0xD6, 0xD2, 0xD0), 26)
        dr.hero(RK, C.at(t))
        for q in range(4):
            e = a - 5 - 4 * q
            if 0 <= e < 7:
                h = lerp(RK["hr"], RK["hl"], .5)
                puff(dr, (h[0] + 6, h[1] + 8), e, 11, 500 + q, 4, 0, life=7)
        out.append(make(dr.items))
    return out
