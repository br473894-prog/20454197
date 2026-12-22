"""Saitama 9: OMNI DIRECTIONAL PUNCH. Alti rakip birden atilir; ayagini yere vurup hepsini havaya kaldirir, her yone ayni anda yumruk atar."""
import math

from kj_ruin import run
from sai_motor import *  # noqa: F401,F403

STOMP, SPIN, STAR, RAIN, END = 24, 40, 66, 88, 152
KX = 0
FOES = [(-1, 372, 118), (1, 380, 104), (-1, 500, 214), (1, 520, 222), (-1, 640, 300), (1, 650, 316)]     # (taraf, baslangic, vuruldugu uzaklik)
AIR = [(-150, 190), (150, 205), (-255, 120), (262, 105), (-90, 285), (104, 300)]                       # havada asili: (x, y yukseklik)
DROP = [(-250, 96), (212, 101), (-150, 107), (300, 112), (-330, 119), (120, 134)]                      # dusus: (x, an)


def scene():
    K = Fig(SUIT, x=KX, h=97, lean=2, chest=6, neck=3, rh=(8, -71, 0), rf=(KX - 14, 0, 0), lf=(KX + 14, 0, 0), tw=0, z=0)
    k = K.k
    K.hold(8, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    k(14, h=97, lean=-2, rh=(-10, -56, 14), lh=(16, -54, -14))
    k(STOMP - 3, rf=(KX + 6, -64, 0), h=99, lean=-4, chest=2)
    k(STOMP, rf=(KX - 26, 0, 0), h=80, lean=12, chest=8, neck=-8, rh=(6, -64, 18), lh=(14, -62, -18))
    k(STOMP + 8, h=78)
    # ---- yumruklar: govde hizla iki yana
    for q in range(int((STAR - SPIN) / 2.5) + 1):
        t = SPIN + 2.5 * q
        k(t, tw=24 if q % 2 else -24, h=86, lean=4, chest=2, neck=0)
    k(STAR, tw=0, h=84, lean=0, chest=0, neck=0)
    k(RAIN - 4, tw=0, h=84, lean=0, chest=0, neck=0, rh=(30, -20, 26), lh=(30, -20, -26))
    k(RAIN + 8, h=97, lean=2, chest=6, neck=3, rh=(8, -71, 0), lh=(4, -72, 0))
    K.hold(RAIN - 2, "rf")
    K.step("rf", RAIN - 2, RAIN + 6, KX - 14, lift=5)
    k(133, neck=3)
    k(138, neck=-14)                                           # son dusen icin yukari bakar
    k(146, neck=6)
    V = []
    for (s, x0, x1), (ax, ay), (dx, dt) in zip(FOES, AIR, DROP):
        F = Fig(BLACK, x=s * x0, h=84, yaw=180 if s > 0 else 0, lean=18, chest=10, neck=-12, pitch=0, air=0, ra=(-10, -84, 0), la=(26, -76, 0))
        f = F.k
        run(F, 0, 20, s * x0, s * (x1 + 14), -s, 5)
        j = abs(ax) + ay
        f(STOMP - 1, x=s * x1, h=82, lean=14)
        F.hold(STOMP, "rf", "lf")
        f(STOMP, h=80, pitch=0)
        f(STOMP + .5, air=1)
        f(STOMP + 7, x=ax, h=ay - 14, lean=-6, chest=-10, neck=-14, pitch=(-24, 18, -40, 30, -14, 26)[int(j) % 6], rh=(40, 44, 0), lh=(54, 24, 0), ra=(16, -84, 0), la=(40, -70, 0))
        f(SPIN, x=ax, h=ay)
        f(STAR, x=ax, h=ay + 4)
        n = math.hypot(ax, ay - 150) or 1
        f(STAR + 2, x=ax + 60 * ax / n, h=ay + 60 * (ay - 150) / n, lean=26, chest=20, neck=18, rh=(70, 0, 0), lh=(66, -20, 0))
        f(STAR + 9, "l", x=ax + 1100 * ax / n, h=ay + 1100 * (ay - 150) / n + 300, pitch=(-500 if s > 0 else 480))
        f(RAIN - 1, "l", x=dx, h=900, pitch=-90)
        f(dt - 8, x=dx, h=900, lean=4, chest=6, neck=10, rh=(50, 24, 0), lh=(58, 6, 0), ra=(40, -80, 0), la=(56, -66, 0), pitch=-90)
        f(dt, "l", h=14, pitch=-92)
        f(dt + 3, h=26, pitch=-97, ra=(28, -86, 0), la=(12, -94, 0))
        f(dt + 6, h=10, pitch=-90, lean=2, chest=4, neck=18, ra=(6, -98, 0), la=(24, -86, 0), rh=(0, 74, 0), lh=(10, -76, 0))
        V.append(F)
    return (K, *V)


def star(dr, R, u, seed=4, n=26):
    """Her yone ayni anda: govdeden disa uzayan dev kollar. u: 0..1 uzama."""
    r = random.Random(seed)
    A = []
    for q in range(n):
        an = math.tau * (q + r.uniform(-.32, .32)) / n
        A.append((r.uniform(150, 400) * u, an, r.uniform(.8, 1.35)))
    c = lerp(R["belly"], R["chest"], .6)
    for L, an, w in sorted(A, key=lambda q: -q[0]):
        d = (math.cos(an), math.sin(an), 0)
        p, f = add(c, d, L), add(c, d, max(6, L - 40 * w))
        su, gl = (dr.mono[0], dr.mono[0]) if dr.mono else (mix(SUIT, OUT, .22 * (q_ := (int(L) % 2))), mix(GLOVE, OUT, .22 * (int(L) % 2)))
        rc = dr.mono[1] if dr.mono else OUT
        dr.seg(c, f, 9 * w, rc, wb=22 * w, parts=4, rim=3.5)
        dr.seg(f, p, 36 * w, rc, rim=3.5)
        dr.seg(c, f, 9 * w, su, wb=22 * w, parts=4)
        dr.seg(f, p, 36 * w, gl)
        m = add(p, d, 9 * w)                                   # parmak araligi
        s = (-d[1], d[0], 0)
        for e in (-.28, 0, .28):
            dr.seg(add(m, s, 36 * w * e), add(add(m, s, 36 * w * e), d, -13 * w), 2.4, rc)


def bare(R):
    """Kollari serisi cizilecegi icin govdeyi kolsuz birak."""
    Q = dict(R)
    Q["hr"], Q["hl"], Q["er"], Q["el"] = R["sr"], R["sl"], R["sr"], R["sl"]
    return Q


def frames():
    K, *V = scene()

    def wind(t):
        if STOMP <= t < STOMP + 8:
            return (0, -20, 0)
        if SPIN <= t < STAR + 4:
            return (-14 * math.cos(.5 * t), -16, 14 * math.sin(.5 * t))
        return (0, 0, 0)
    C = Cape(K, END, wind)
    tl = Timeline(END)
    tl.stop(STOMP, 2)
    tl.stop(STAR, 4)
    T = tl.build()
    I = {n: tl.idx(n) for n in (STOMP, SPIN, STAR, RAIN)}
    from kj_bomb import chunk
    out = []
    for i, t in enumerate(T):
        since = lambda e: i - I[e]
        b, p = since(STOMP), since(STAR)
        RK = K.pose(t)
        cam = Cam((KX, -168), 1.12)
        if b in (0, 1) or 0 <= p < 4:
            n = b if b in (0, 1) else p + 1

            def draw(dr):
                for F in V:
                    dr.foe(F.pose(t))
                if p >= 0:
                    star(dr, RK, (.55, .85, 1, 1)[p])
                    dr.hero(bare(RK), C.at(t))
                else:
                    dr.hero(RK, C.at(t))
            out.append(impact(cam, n, (KX - 20, 0, 0) if p < 0 else RK["chest"], draw, 31, 60))
            continue
        if SPIN <= t < STAR:                                   # ---- kamera cevresinde doner, yumruk her yone
            a = since(SPIN)
            R = K.pose(t, 1)
            dr = Draw(Cam((KX, -132, 0), 1.35, 20 + 6.2 * a, -4 + 10 * math.sin(.12 * a), 330, -4))
            dr.rays((W / 2, H * .47), 230, 900, 34, (0x3A, 0x08, 0x0A), i, 16)
            dr.rays((W / 2, H * .47), 260, 900, 16, GLOVE, i + 50, 8)
            c = R["chest"]

            def aim(r):
                y, an = r.uniform(-.85, .85), r.uniform(0, math.tau)
                q = math.sqrt(1 - y * y)
                L = r.uniform(120, 185)
                return (c[0] + L * q * math.cos(an), c[1] + L * y, c[2] + L * q * math.sin(an))
            H_ = [(F.pose(t, 1)) for F in V]
            nr, far = [], []
            for R_ in H_:
                q = dict(R_)
                (nr if dr.cam.view(R_["hip"])[2] < dr.cam.view(c)[2] else far).append(q)
            for q in far:
                dr.foe(q, 3.0)
            dr.hero(bare(R), C.at(t), 4)
            barrage(dr, R, t, aim, 15, 5.0, 1.15, False, 21)
            out.append(make(dr.items, RED))
            continue
        k_ = shake(b - 2, 12, 10)
        q = shake(p - 4, 22, 14) if p >= 0 else (0, 0)
        kick = [k_[0] * .3 + q[0], -abs(k_[1]) * 1.4 + q[1]]
        for dx, dt in DROP:
            e = t - dt
            if 0 <= e < 5:
                kick[1] -= 5 * math.exp(-e / 1.6)
        dr = Draw(Cam((KX, -168), 1.12, kick=tuple(kick)))
        gone = None
        if p >= 4:
            gone = lambda X: .7 * smooth(0, 8, p - 4 - abs(X - W / 2) / 60)
        city(dr, gone=gone)
        yer(dr)
        title(dr, "OMNI DIRECTIONAL PUNCH", i - 2, 24, size=36)
        if b >= 2:
            cracks(dr, KX - 20, b - 2, 15, 230 if t < SPIN else 260, 6)
        if 2 <= b and t < SPIN:                                # yerden kopan taslar rakiplerle birlikte kalkar
            r = random.Random(14)
            for m in range(17):
                x = KX + (m - 8) * 44 + r.uniform(-12, 12)
                h = r.uniform(40, 250) * (1 - math.exp(-(b - 2) / 4.5))
                chunk(dr, x, 8 - h, r.uniform(16, 44), r.uniform(12, 28), r.uniform(-1, 1) + .03 * b, m)
            for m in range(6):
                puff(dr, (KX + 80 * (m - 2.5), 4), b - 2 - abs(m - 2.5) * .7, 34, 60 + m, 5, 1 if m > 2 else -1)
        for F in V:
            if t < STOMP or t < STAR + 9 or t > RAIN:
                dr.foe(F.pose(t))
        for m, (dx, dt) in enumerate(DROP):
            for s in (-1, 1):
                puff(dr, (dx + 30 * s, 4), t - dt, 24, 700 + 2 * m + s, 5, s)
        if p >= 4 and t < RAIN - 6:
            u = 1 - smooth(STAR + 5, RAIN - 7, t)
            if p < 13:
                for m in range(22):                            # yumruklardan kacan hava
                    an = math.tau * (m + .5 * math.sin(m * 7)) / 22
                    c = dr.cam.scr(RK["chest"])
                    r0 = 300 + 74 * (p - 4)
                    dr.needle((c[0] + r0 * math.cos(an), c[1] + r0 * math.sin(an)), (c[0] + (r0 + 150) * math.cos(an), c[1] + (r0 + 150) * math.sin(an)), (15, 6, 10)[m % 3] * (1 - (p - 4) / 9), (OUT, GREY, GLOVE)[m % 3], 6, 1, .4)
            star(dr, RK, max(.12, u))
            dr.hero(bare(RK), C.at(t))
        else:
            dr.hero(RK, C.at(t))
        out.append(make(dr.items))
    return out
