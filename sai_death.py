"""Saitama 7: DEATH COUNTER (oyundaki akis). Rakibin yumrugu bosa gider; Saitama arkasinda belirir; 死; karanlikta dev yumruk ve iki goz; zemin yarilir."""
from sade import *  # noqa: F401,F403

VUR, GIT, ON_, KAR, OLU, YUM, P, END = 18, 19, 27, 57, 61, 88, 128, 186
VX = 40                                                        # rakibin vurdugu yer


def scene():
    K, V = dur(BLACK, -101), gard(170)
    k, v = K.k, V.k
    # ---- rakip bir adimda girer, yuzune vurur
    V.hold(5, "x", "h", "lean", "chest", "neck", "rh", "lh", "rf", "lf")
    v(10, x=150, h=84, lean=0, chest=-2, neck=4, tw=-28, rh=(-12, -34, 0), lh=(36, -14, 0))
    V.step("lf", 8, 15, 6, lift=9)
    V.step("rf", 12, 18, 74, lift=6)
    v(VUR, x=VX, h=86, lean=16, chest=10, neck=-12, tw=30, lh=(4, -46, 0))
    v(VUR, "hit", rh=(77, 6, 0))
    # ---- bosluga gider, dengesini toplar, donup kalir
    v(VUR + 4, x=VX - 12, h=82, lean=24, chest=16, neck=-6, rh=(74, -8, 0))
    v(VUR + 12, x=VX - 6, h=88, lean=9, chest=9, neck=6, tw=0, rh=(40, -44, 10), lh=(20, -58, -10))
    v(KAR, x=VX - 6, h=89, lean=6, chest=8, neck=8, rh=(26, -58, 12), lh=(14, -66, -12))
    # ---- Saitama: arkasinda, yumrugu havada
    k(GIT - .01, x=-101, yaw=0, z=0)
    k(GIT, x=VX + 118, yaw=180, z=0, h=93, lean=2, chest=4, neck=4, tw=-24, rf=(VX + 146, 0, 0), lf=(VX + 96, 0, 0), rh=(-24, 70, 22), lh=(26, -42, -10))
    for c in ("rf", "lf"):
        k(GIT - .01, **{c: K.vec(c, 0)})
    k(GIT - .01, h=97, lean=2, chest=6, neck=3, tw=0, rh=(9, -71, 0), lh=(3, -73, 0))
    k(KAR, rh=(-28, 69, 24), lean=0, chest=2)
    # ---- vurus
    k(P - 4, x=VX + 112, h=90, lean=-6, chest=-7, neck=10, tw=-34, rh=(-16, -30, 14), lh=(38, -22, -6))
    k(P, x=VX + 97, h=85, lean=16, chest=11, neck=-13, tw=34, lh=(-8, -52, 0))
    k(P, "hit", rh=(78, 4, 0))
    K.hold(P - 4, "rf", "lf")
    k(P, rf=(VX + 146, 0, 0), lf=(VX + 54, 0, 0))
    k(P + 34, x=VX + 97, h=85, lean=16, chest=11, neck=-13, tw=34, rh=(77, 3, 0), lh=(-8, -52, 0))
    k(P + 44, x=VX + 84, h=96, lean=3, chest=6, neck=2, tw=0, rh=(20, -62, 0), lh=(3, -73, 0))
    K.hold(P + 34, "rf")
    K.step("rf", P + 35, P + 43, VX + 92, lift=7)
    k(P + 50, h=97, rh=(9, -71, 0), lean=2, neck=3)
    V.hold(P, "x", "h", "rf", "lf", "rh", "lh", "lean", "chest", "neck", "pitch", "air")
    v(P + .5, air=1)
    v(P + 1.5, x=VX - 80, h=112, lean=-20, chest=-24, neck=-30, rh=(-30, -50, 0), lh=(-22, -58, 0), ra=(-40, -80, 0), la=(-30, -86, 0))
    v(P + 6, "l", x=VX - 1700, h=170, pitch=200)
    K.touch(P, P + .6, "rh", lambda t: add(V.pose(P)["chest"], (11, 2, 0)), 1.5)
    return K, V


def frames():
    K, V = scene()

    def wind(t):
        if GIT - 2 <= t < GIT + 1:
            return (0, 0, 0)
        if P <= t < P + 32:
            return (18 * math.exp(-(t - P) / 24), -1, 0)
        return (0, 0, 0)
    C0, C = Cape(K, GIT - 1), Cape(Kay(K, GIT), END, wind)
    tl = Timeline(END)
    tl.stop(P, 3)
    T = tl.build()
    ip = tl.idx(P)
    out = []
    for i, t in enumerate(T):
        b = i - ip
        if t < ON_:                                            # ---- 2B: yumruk bosa gider
            dr = Draw(Cam((-10, -128), 1.2))
            dr.seg((-2600, 9, 0), (2600, 9, 0), 4, BLACK)
            ad(dr, "DEATH COUNTER", i, 26)
            if t < GIT:
                dr.foe(V.pose(t))
                dr.hero(K.pose(t), C0.at(t))
            else:
                e = t - GIT
                if e < 4:                                      # durdugu yerde kalan birkac cizgi
                    r = random.Random(3)
                    for q in range(7):
                        y = -20 - 24 * q
                        x = -101 + r.uniform(-14, 14)
                        dr.needle(dr.cam.scr((x + 40 * e, y, 0)), dr.cam.scr((x + 40 * e + 90, y, 0)), 6 * (1 - e / 4), BLACK, 5, 1, .6)
                dr.hero(K.pose(t), C.at(t))
                dr.foe(V.pose(t))
            out.append(make(dr.items))
            continue
        if t < KAR:                                            # ---- rakibin onunden: arkasinda kalkmis yumruk
            u = (t - ON_) / (KAR - ON_)
            dr = Draw(Cam((VX + 10, -172, 52), 2.5 + .35 * u, -74, 1, 215, 3))
            dz = (0, 0, 150)
            dr.hero3(kaydir(K.pose(t, 1), dz), tuple([add(p, dz) for p in q] if m < 2 else q for m, q in enumerate(C.at(t))))
            dr.foe3(V.pose(t, 1))
            out.append(make(dr.items))
            continue
        if t < OLU:
            out.append(make([], K_))
            continue
        if t < YUM:                                            # ---- 死
            a = t - OLU
            dr = Draw(Cam((0, 0)))
            z = 172 * (1 + .22 * math.exp(-a / 1.6)) + .5 * a
            olum_firca(dr, (W / 2, H / 2 + 6), z)
            out.append(make(dr.items, K_))
            continue
        if t < P:                                              # ---- karanlik: yaklasan dev yumruk, iki goz
            a = t - YUM
            u = a / (P - YUM)
            s = 96 + 120 * u + 190 * u ** 5
            c = (W * (.37 + .05 * u), H * (.56 + .02 * u))
            dr = Draw(Cam((0, 0)))
            v0 = (W * .56, H * .36)
            r = random.Random(4)
            for q in range(26):
                an, off = r.uniform(0, math.tau), r.random()
                e = (off + .05 * a) % 1
                d0 = 60 + 620 * e
                dr.needle((v0[0] + d0 * math.cos(an), v0[1] + d0 * math.sin(an)), (v0[0] + (d0 + 60 + 200 * e) * math.cos(an), v0[1] + (d0 + 60 + 200 * e) * math.sin(an)), 1 + 5 * e, (KIRK, KIRK, WHITE)[q % 3], 5, .8, .7)
            g = smooth(3, 8, a)
            for x, y in ((.0, .0), (62, 15)):
                e = (W * .575 + x * (1 + .3 * u), H * .30 + y)
                dr.flat((e[0] - 7 * g, e[1] - 2), (e[0] + 7 * g, e[1] + 2), 4 + 25 * g, WHITE)
            yumruk(dr, c, s, -.06, BLACK)
            out.append(make(dr.items, K_))
            continue
        if b < 3:
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[b % 2]
            cam = Cam((VX + 20, -140), 1.35)
            dr = Draw(cam, (ink, inv))
            p = cam.scr(K.pose(P)["hr"])
            if b == 2:
                yildiz(dr, p, ink, 6)
            else:
                dr.rays(p, 90, 900, 44, ink, 3 + b, 22)
            dr.foe(V.pose(P))
            dr.hero(K.pose(P), C.at(P))
            out.append(make(dr.items, K_ if inv == BLACK else W_))
            continue
        a = b - 3                                              # ---- genis: zemin yarilir
        dr = Draw(Cam((-190, -196), .82, kick=shake(a, 30, 20)))
        dr.seg((-2600, 9, 0), (2600, 9, 0), 5, BLACK)
        for m in range(4):                                     # oyundaki ic ice yaylar, kalemle
            e = a - 1.6 * m
            if 0 <= e < 10:
                rad = 60 + 74 * e
                for g in (0, 1):
                    a0 = math.pi + .12 + 1.62 * g
                    dr.ring((VX - 30, -20, 0), rad, 15 * (1 - e / 10) + 1, BLACK, (1, 0, 0), (0, 1, 0), a0, a0 + 1.3, 12, m)
        yarma(dr, VX - 130, -1, 15, 62, a, 5, 92, 1.9)
        for q in range(4):
            ucan(dr, VX - 180 - 210 * q, a - 1.5 - 2.2 * q, 6, 20 + q, -.7, 1.0, (7, 20))
        if a < 8:
            r = random.Random(5)
            for q in range(13):
                y = -140 + (q - 6) * 20
                x = VX - 40 - 130 * a * r.uniform(.8, 1.15)
                dr.needle(dr.cam.scr((x, y, 0)), dr.cam.scr((x - r.uniform(140, 320), y + (q - 6) * 5, 0)), r.uniform(5, 13) * (1 - a / 8), BLACK, 6, 1, .7)
            dr.foe(V.pose(t))
        dr.hero(K.pose(t), C.at(t))
        out.append(make(dr.items))
    return out


class Kay:
    """Isinlanmadan sonrasi: pelerin ilk anda bile yeni yerden baslasin."""

    def __init__(self, K, t0):
        self.K, self.t0 = K, t0

    def pose(self, t, w=.03):
        return self.K.pose(max(t, self.t0), w)
