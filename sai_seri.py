"""CONSECUTIVE PUNCHES FINISHER. Oldugu yerde seri yumruk, sonda tek dolu vurus. Finisher (gosterisli): kamera ikisinin cevresinde doner, son yumruk karsidan gelir."""
from sade import *  # noqa: F401,F403

S0, U3, S1, ON_, F, END = 14, 26, 62, 66, 76, 112
KX = -130


def scene(S1=S1, F=F, rakip=bitkin):
    K, V = dur(BLACK, KX), rakip(64)
    k, v = K.k, V.k
    K.hold(4, "x", "h", "lean", "chest", "neck", "rh", "lh", "tw")
    k(9, x=KX + 6, h=92, lean=-3, chest=-3, neck=5, rh=(8, -28, 0), lh=(14, -24, 0))
    K.step("lf", 6, 12, KX + 74, lift=8)
    K.step("rf", 11, 16, KX + 12, lift=5)
    k(S0, x=KX + 48, h=87, lean=11, chest=8, neck=-8, tw=20)
    n = int((S1 - S0) / 3)
    for q in range(n + 1):                                     # omuzlar yumrukla birlikte doner
        t = S0 + 3 * q
        s = 1 if q % 2 == 0 else -1
        k(t, tw=22 * s, lean=11 + s, x=KX + 48 + 12 * q / n, rh=(16, -26, 0), lh=(14, -28, 0))
    k(S1 + 3, x=KX + 58, h=88, lean=6, chest=4, neck=-3, tw=0, rh=(8, -30, 0), lh=(22, -26, 0))
    k(F - 4, x=KX + 52, h=84, lean=-6, chest=-7, neck=10, tw=-32, rh=(-16, -33, 16), lh=(38, -22, -6))
    k(F - 2, x=KX + 51, rh=(-19, -34, 0))
    K.hold(F - 5, "rf", "lf")
    K.step("lf", F - 3, F - 1, KX + 126, lift=6)
    K.step("rf", F - 2, F + 1, KX + 38, lift=4)
    k(F, x=KX + 86, h=83, lean=17, chest=11, neck=-14, tw=34, lh=(-6, -52, 0))
    k(F, "hit", rh=(78, 3, 0))
    k(F + 14, x=KX + 88, h=83, lean=17, chest=11, neck=-14, tw=34, rh=(77, 2, 0), lh=(-6, -52, 0))
    k(F + 24, x=KX + 92, h=96, lean=3, chest=6, neck=2, tw=0, rh=(18, -64, 0), lh=(3, -73, 0))
    K.hold(F + 14, "rf")
    K.step("rf", F + 15, F + 23, KX + 82, lift=7)
    k(F + 29, h=97, rh=(9, -71, 0), lean=2, neck=3)
    # ---- rakip: her vurusta baska yere savrulur, ayaklari yerde
    V.hold(S0, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    P_ = [(-6, -4, -34, (10, -50, 0), (26, -40, 0)), (20, 20, 16, (30, -40, 0), (16, -58, 0)), (-2, -12, -24, (22, -34, 0), (4, -56, 0)), (12, 14, 26, (14, -60, 0), (36, -34, 0))]
    m = int((S1 - S0) / 3)
    for q in range(m):
        a = P_[q % 4]
        v(S0 + 2 + 3 * q, lean=a[0], chest=a[1], neck=a[2], rh=a[3], lh=a[4], x=70 + 12 * q / m, h=90 - 2 * (q % 2))
    V.step("rf", S0 + 3, S0 + 8, 108, lift=6)
    v(S1 + 3, x=84, h=88, lean=-2, chest=-4, neck=-22, rh=(6, -60, 0), lh=(14, -58, 0))
    v(F - 1, x=86, h=88, lean=6, chest=8, neck=10, rh=(8, -66, 0), lh=(14, -64, 0))
    V.hold(F, "x", "h", "rf", "lf", "rh", "lh", "lean", "chest", "neck", "pitch", "air")
    v(F + .5, air=1)
    v(F + 2, x=160, h=112, lean=34, chest=24, neck=18, pitch=-14, rh=(68, 0, 0), lh=(70, -14, 0), ra=(58, -64, 0), la=(66, -52, 0))
    v(F + 9, "l", x=640, h=140, pitch=-150)
    K.touch(F, F + .6, "rh", lambda t: add(V.pose(F)["chest"], (-11, 2, 0)), 1.5)
    return K, V


def havada():
    """3B planin rakibi: yumruklar altinda havada savrulur."""
    V = Fig(DUM, x=96, h=106, z=0, yaw=180, lean=0, chest=0, neck=0, pitch=0, air=1, tw=0, rh=(20, -30, 14), lh=(30, -20, -14), ra=(10, -88, 8), la=(30, -78, -8))
    P_ = [(-12, -16, -34, (14, 20, 26), (30, -30, -20), (24, -80, 10), (44, -66, -10)), (16, 14, 26, (44, -30, 14), (10, 10, -34), (10, -88, 12), (30, -78, -8)),
          (-4, -20, 30, (30, 30, 24), (52, -8, -18), (34, -76, 8), (12, -90, -12)), (20, 6, -30, (8, -40, 30), (36, 26, -24), (20, -84, 10), (48, -60, -10))]
    for q in range(int((S1 - U3) / 3) + 2):
        a = P_[(q * 3) % 4]
        V.k(U3 + 3 * q, lean=a[0], chest=a[1], neck=a[2], rh=a[3], lh=a[4], ra=a[5], la=a[6], h=106 + 5 * (q % 3), tw=(24, -20, 10)[q % 3], pitch=(-8, 4, -14)[q % 3])
    return V


def kollar2(dr, K, V, t, i):
    """2B yumruk yagmuru: dort kol, her biri 4 karelik dongude."""
    R, Q = K.pose(t), V.pose(t)
    for j in range(4):                                 # her kol 4 karelik kendi dongusunde
        c = (i + j) // 4
        ph = (i + j) % 4
        r = random.Random(c * 7 + j * 31)
        e = (.55, 1.0, .8, .4)[ph]
        aim = lerp(Q["belly"], Q["head"], r.uniform(-.1, 1.05))
        aim = (aim[0] - (24 if aim[1] < Q["chest"][1] - 8 else 12), aim[1], 0)
        s = R["chest"]
        p = lerp(s, aim, e)
        dr.seg(s, p, 14, BLACK)
        d = norm(sub(p, s))
        nn = (-d[1], d[0], 0)
        if ph in (0, 1):
            for g in (-13, 13):                        # kolun yaninda ince hiz cizgisi
                dr.needle(dr.cam.scr(add(lerp(s, p, .35), nn, g)), dr.cam.scr(add(lerp(s, p, .95), nn, g * .8)), 3, CIZ, 4, .8, .6)
        if ph == 1:
            dr.vurus(p, 1, 26, c + j)


def frames():
    K, V = scene()
    V3 = havada()

    def kes(t, i, tl, C):
        if U3 <= t < S1:                                       # ---- kamera cevrelerinde doner
            u = (t - U3) / (S1 - U3)
            R, Q = K.pose(t, 1), V3.pose(t, 1)
            dr = Draw(Cam((20, -146, 0), 1.3 + .25 * u, 20 - 235 * (u * .75 + .25 * smooth(0, 1, u)), 4 + 14 * math.sin(math.pi * u), 330, 3 * math.sin(6 * u)))
            dr.hizcizgi(dr.cam.scr(lerp(R["chest"], Q["chest"], .6)), 30, i // 2, 300, 9)
            B = dict(R)
            B["hr"], B["hl"], B["er"], B["el"] = R["sr"], R["sl"], R["sr"], R["sl"]

            def aim(r):
                p = lerp(Q["hip"], Q["head"], r.uniform(.15, 1.0))
                return (p[0] - 8, p[1] + r.uniform(-8, 8), p[2] + r.uniform(-24, 24))
            near = dr.cam.view(R["chest"])[2] < dr.cam.view(Q["chest"])[2]
            if near:
                dr.foe3(Q)
                dr.kollar3(R, i, aim, 8)
                dr.hero3(B, C.at(t))
            else:
                dr.hero3(B, C.at(t))
                dr.kollar3(R, i, aim, 8)
                dr.foe3(Q)
            return make(dr.items)
        if ON_ <= t < F:                                       # ---- karsidan: rakibin omzunun ustunden gerilen yumruk
            u = (t - ON_) / (F - ON_)
            dr = Draw(Cam((KX + 112, -146, 0), 1.35 + .2 * u, 50, -5, 300, 4))
            R = K.pose(t, 1)
            if t > F - 3:
                dr.hizcizgi(dr.cam.scr(R["hr"]), 34, i, 230, 12)
            dr.hero3(R, C.at(t))
            dr.foe3(V.pose(t, 1))
            return make(dr.items)

    def ek(dr, t, i, tl):
        if S0 <= t < S1 + 1:
            kollar2(dr, K, V, t, i)
        if F + 2.5 < t < F + 9:
            dr.iz(V.v("x", t) - 60, -V.v("h", t) - 30, min(220, V.v("x", t) - 150), 5, 4, 1, 6)
    wind = lambda t: (-13, -5, 0) if S0 <= t < S1 else ((-13 * math.exp(-(t - F) / 12), -1, 0) if F <= t < F + 24 else (0, 0, 0))
    return cek(K, V, END, "CONSECUTIVE PUNCHES FINISHER", lambda t: (30, -128, 1.2), [(F, 4)], wind, (F, 3), [(F, lambda t: K.pose(F)["hr"], 80, 0, 15)], ek, kes=kes)
