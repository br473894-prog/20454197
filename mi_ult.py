"""
MKR + I.G ORTAK ULT: HANDSHAKE (404).

MKR elini uzatir ("JOIN ME"), I.G bu sefer gercekten sikar -> 3B: guclenme -> elini birakmadan katir tekmesi -> MKR I.G'yi savurur, ucan diz
-> MKR havadan iki yumruk -> sektigi an iki yandan rakibin icinden TOKALASIRLAR -> 3B donmus an -> rakip piksel piksel silinip "404" olur.
"""
from ikili import *  # noqa: F401,F403

C, D0, D1, M, L, N, J, P3, GR, P4 = 52, 55, 107, 113, 134, 142, 154, 166, 170, 186
Q0, Q1 = P4 + 38, P4 + 52
A0, A1 = Q1 + 9, Q1 + 38
F0 = A1 + 24
S1, END = F0 + 38, F0 + 62
VX = 452                                                       # tokalasma noktasi
IGP, MKK = (0x91, 0x91, 0x00), (0xC4, 0x12, 0x16)              # I.G'nin guclu rengi (kullanicinin), MKR'nin kirmizisi
SARI = (0xC2, 0xC2, 0x08)


def ara(t, A):
    """(t, nokta) listesinden yumusak ara deger."""
    if t <= A[0][0]:
        return (*A[0][1], 0)
    for (a, p), (b, q) in zip(A, A[1:]):
        if t <= b:
            k = smooth(a, b, t)
            return (p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k, 0)
    return (*A[-1][1], 0)


def el(t):
    """Birbirini tutan iki elin yeri."""
    return ara(t, [(C, (-62, -138)), (C + 2, (-62, -130)), (C + 5, (-62, -140)), (D1, (-62, -140)), (M - 1, (-102, -136)), (M + 8, (-102, -132)), (M + 12, (-112, -126)),
                   (L - 4, (-44, -122)), (L, (44, -156))])


def scene():
    K, G, V = mkr(-132), ig(6, yaw=0), gard(400)
    k, g, v = K.k, G.k, V.k
    # ================================================= el uzatma
    K.hold(7, *POZ)
    k(13, rh=(34, -50, 0), lean=7, chest=10)
    k(18, x=-128, rh=(61, -16, 0), lean=11, chest=9, neck=-8, lh=(12, -62, 0))
    K.hold(33, *POZ)
    k(36, rh=(64, -6, 0))                                      # "hadi"
    k(40, rh=(61, -16, 0))
    K.hold(C - 3, *POZ)
    k(C, x=-126, lean=12)
    k(C + 5, x=-128, lean=11, h=93, rh=(61, -16, 0))
    # I.G arkasina doner, ele bakar, MKR'ye bakar, sikar
    G.hold(21, *POZ, "yaw")
    g(28, yaw=180, h=94, lean=3, chest=4, neck=2, rh=(12, -62, 0), lh=(16, -60, 0))
    g(32, neck=17, chest=7)
    G.hold(40, *POZ)
    g(43, neck=2, chest=4)
    g(47, lean=-1, chest=-6, neck=7, rh=(-30, -44, 0), h=95)
    g(49, rh=(-32, -42, 0))
    g(C, lean=9, chest=8, neck=0, rh=(60, -18, 0), h=92)
    g(C + 5, lean=7, chest=7, rh=(60, -18, 0))
    K.touch(C, L, "rh", el, 3)
    G.touch(C, L, "rh", el, 3)
    # rakip: gardini indirir, anlamaz, sonra irkilir
    V.hold(18, *POZ)
    v(27, h=95, lean=3, chest=5, neck=6, rh=(10, -66, 0), lh=(16, -62, 0))
    v(36, neck=15, lean=6)
    V.hold(C, *POZ)
    v(C + 3, lean=-5, chest=-4, neck=-8, h=93, rh=(26, -36, 0), lh=(32, -28, 0))
    V.hold(84, *POZ)
    v(89, h=80, lean=18, chest=12, neck=-14, rh=(-20, -50, 0), lh=(36, -28, 0))
    run(V, 90, 110, 400, 158, -1, 5)
    v(108, rh=(-34, -30, 0), lh=(40, -30, 0))
    v(M, "l", x=121)
    v(M, h=88, lean=16, chest=16, neck=-14)
    v(M - .5, "hit", rh=(74, 4, 0))
    V.step("rf", 110, M, 96, lift=10)
    # ================================================= katir tekmesi
    for F in (K, G):
        F.hold(D1, *POZ, "pitch", "air")
    K.step("rf", D1, D1 + 4, -196, lift=8)
    k(M - 1, x=-160, h=84, lean=-9, chest=-8, neck=14, lh=(-24, -56, 0))
    K.hold(M + 6, *POZ)
    g(D1 + 2.5, h=78, lean=16, chest=10, neck=-6)
    g(D1 + 2.6, air=0)
    g(D1 + 3, air=1, ra=(-14, -76, 0), la=(-4, -74, 0))
    g(M - 2, x=-6, h=114, pitch=62, lean=6, chest=2, neck=-6, ra=(18, -50, 0), la=(12, -56, 0), lh=(44, 14, 0))
    g(M, x=0, h=114, pitch=72, lean=0, chest=-4, neck=-14)
    g(M, "hit", ra=(-32, -94, 0), la=(-40, -91, 0))
    G.hold(M + 4, "ra", "la", "pitch", "h", "x", "air")
    g(M + 8, pitch=20, h=88, ra=(-8, -84, 0), la=(12, -80, 0), x=2)
    g(M + 9, air=1, rf=(-12, 0, 0), lf=(34, 0, 0))
    g(M + 9.01, air=0)
    g(M + 10, pitch=0, h=78, lean=14, chest=10, neck=-4, lh=(20, -56, 0))
    # ================================================= savurma
    k(M + 12, x=-166, h=76, lean=-13, chest=-14, neck=18)
    K.hold(M + 12, "rf", "lf")
    K.step("lf", M + 12, L - 3, -34, lift=9)
    k(L, x=-66, h=76, lean=28, chest=18, neck=-20, lh=(-40, -44, 0))
    k(L + 3, x=-60, h=78, lean=27)
    K.hold(M + 14, "rf")
    K.step("rf", M + 14, L, -140, lift=6)
    K.step("rf", L + 1, L + 4, -86, lift=16)
    g(M + 13, x=-16, h=80, lean=17, chest=10)
    G.hold(M + 13, "rf", "lf", "yaw")
    g(M + 14, air=0)
    g(M + 14.5, air=1, ra=(-6, -78, 0), la=(20, -70, 0))
    g(L - 1, yaw=0)
    g(L - 4, x=8, h=92, lean=10, chest=8, neck=-8)
    g(L, x=86, h=104, pitch=26, lean=10, chest=6, neck=-20, ra=(-30, -86, 0), la=(-10, -86, 0), lh=(40, 0, 0))
    g(L + 3, rh=(-30, -40, 0))
    yay(G, L, N, 286, 136, 140)
    g(N - 2, pitch=8, ra=(4, -56, 0), la=(-20, -86, 0), lh=(30, -10, 0))
    g(N, pitch=-8, lean=2, chest=0, neck=-4, ra=(38, -42, 0), la=(-24, -90, 0), rh=(-34, -44, 0), lh=(34, -20, 0))
    yay(G, N + 1, N + 11, 312, 66, 146)
    G.hold(N + 4, "pitch", "ra", "la")
    g(N + 10, pitch=0, ra=(-20, -62, 0), la=(26, -58, 0))
    g(N + 11, air=1, rf=(284, 0, 0), lf=(338, 0, 0))
    g(N + 11.01, air=0)
    g(N + 11, lean=22, chest=14, neck=-20, lh=(30, -50, 0), rh=(-10, -60, 0))
    g(N + 13, h=60, lean=26)
    g(N + 18, h=66, lean=20, neck=-40)
    # rakip: tekmeyle ayaklari ustunde geri kayar
    V.hold(M, *POZ, "air", "pitch")
    v(M + .5, air=1)
    yay(V, M, M + 9, 296, 80, 104)
    v(M + 2, lean=34, chest=26, neck=26, pitch=-10, rh=(66, 4, 0), lh=(68, -8, 0), ra=(52, -66, 0), la=(62, -56, 0))
    v(M + 7, pitch=0, lean=30, chest=20, neck=14, ra=(-22, -74, 0), la=(22, -70, 0))
    v(M + 9, air=1, rf=(326, 0, 0), lf=(276, 0, 0))
    v(M + 9.01, air=0)
    v(M + 10, h=62, lean=32, chest=18, neck=8, rh=(20, -56, 0), lh=(36, -50, 0))
    v(M + 18, x=352, rf=(384, 0, 0), lf=(332, 0, 0), h=64)
    v(M + 20, neck=10, lean=30)
    v(L + 2, h=84, lean=12, chest=12, neck=2, rh=(16, -54, 0), lh=(26, -48, 0))
    v(N, x=352, h=86, lean=8, chest=8, neck=-6, rh=(30, -20, 0), lh=(40, -14, 0))
    # ---- ucan diz: havaya
    V.hold(N, *POZ, "air", "pitch")
    v(N + .5, air=1)
    yay(V, N, P3, 440, 330, 346)
    v(N + 2, pitch=-16, lean=-12, chest=-20, neck=-40, rh=(30, -56, 0), lh=(40, -46, 0), ra=(12, -92, 0), la=(26, -84, 0))
    v(N + 12, pitch=-62, lean=-4, chest=-8, neck=-14, rh=(24, 56, 0), lh=(40, 44, 0), ra=(26, -86, 0), la=(44, -74, 0))
    v(P3, pitch=-90, lean=0, chest=0, neck=4)
    # ================================================= MKR kosar, I.G'nin ustunden asar, havada iki yumruk
    k(L + 4, "l", x=-60)
    run(K, L + 4, J, -60, 222, 1, 4)
    k(J, h=74, lean=26, chest=12, neck=-26, rh=(-34, -50, 0), lh=(-28, -54, 0))
    K.hold(J, "rf", "lf")
    k(J, air=0)
    k(J + .5, air=1)
    k(J + 1, ra=(-30, -88, 0), la=(24, -70, 0))
    yay(K, J, P3, 396, 352, 362)
    k(J + 5, lean=4, chest=-6, neck=-8, rh=(0, 70, 0), lh=(8, 70, 0), ra=(-34, -76, 0), la=(-8, -84, 0))
    k(P3 - 3, lean=-12, chest=-22, neck=18, rh=(-34, 62, 0), lh=(-28, 66, 0), ra=(-60, -56, 0), la=(-44, -68, 0))
    k(P3, lean=34, chest=30, neck=-10, ra=(-20, -80, 0), la=(16, -70, 0))
    k(P3, "hit", rh=(40, -58, 0), lh=(44, -54, 0))
    k(P3 + 3, rh=(22, -72, 0), lh=(28, -70, 0), lean=40)
    K.touch(P3, P3 + 1, "rh", lambda t: add(V.pose(t)["belly"], (-6, -10, 0)), 2)
    K.touch(P3, P3 + 1, "lh", lambda t: add(V.pose(t)["belly"], (6, -10, 0)), 2)
    yay(K, P3 + 1, P3 + 11, 574, 72, 366)
    k(P3 + 9, lean=14, chest=10, neck=-10, ra=(-20, -74, 0), la=(24, -70, 0), rh=(-20, -40, 0), lh=(30, -30, 0))
    k(P3 + 11, air=1, rf=(540, 0, 0), lf=(592, 0, 0))
    k(P3 + 11.01, air=0)
    k(P3 + 12, h=62, lean=20)
    k(P3 + 12, yaw=0)
    k(P3 + 16, yaw=180, h=80, x=580, lean=4, chest=-4, neck=0, rh=(-34, -36, 0), lh=(36, -20, 0))
    k(P4 - 2, rh=(-38, -32, 0), x=576, lean=-2, chest=-8)
    K.step("rf", P4 - 4, P4, 514, lift=8)
    # rakip: yere cakilir, seker
    v(P3 + 1, lean=30, chest=24, neck=26, rh=(66, 10, 0), lh=(70, 0, 0), ra=(56, -64, 0), la=(66, -52, 0))
    v(GR, "l", x=464, h=12)
    v(GR, pitch=-90, lean=6, chest=8, neck=18, rh=(40, 40, 0), lh=(48, 26, 0), ra=(36, -80, 0), la=(50, -68, 0))
    v(GR + 1, "l", h=12)
    yay(V, GR + 1, P4, 438, 122, 122.5)
    v(P4 - 6, pitch=-58, lean=-10, chest=-16, neck=-24, rh=(-10, 64, 0), lh=(6, 66, 0), ra=(10, -90, 0), la=(26, -84, 0))
    v(P4, pitch=-22, lean=4, chest=6, neck=-10, rh=(20, 50, 0), lh=(40, 40, 0), ra=(-40, -86, 0), la=(-24, -90, 0))
    # ================================================= icinden tokalasma
    G.hold(P4 - 13, *POZ)
    G.step("lf", P4 - 12, P4 - 6, 400, lift=8)
    G.step("rf", P4 - 7, P4 - 1, 330, lift=6)
    g(P4 - 3, x=350, h=82, lean=-2, chest=-8, neck=0, rh=(-38, -32, 0), lh=(36, -20, 0))
    for F, s in ((K, -1), (G, 1)):
        f = F.k
        f(P4, x=VX - s * 88, h=84, lean=17, chest=12, neck=-16, lh=(-22, -50, 0))
        f(P4, "hit", rh=(66, -10, 0))
        F.touch(P4, Q1, "rh", lambda t: (VX, -152, 0), 3)
        F.hold(Q1 - 3, *POZ)
        f(Q1 - 1, x=VX - s * 85, lean=19)                      # cekmeden once iyice sikarlar
        f(Q1 + 3, x=VX - s * 100, h=88, lean=-4, chest=-8, neck=6, rh=(-26, -40, 0))
        f(Q1 + 6, rh=(-28, -42, 0), x=VX - s * 101)
        f(Q1 + 16, x=VX - s * 98, h=91, lean=4, chest=5, neck=-18, rh=(8, -68, 0), lh=(12, -66, 0))
        f(A1 - 4, neck=-34, chest=0)
        F.hold(F0 + 3, *POZ)
        f(F0 + 14, neck=8, chest=7)
    v(Q0, pitch=-20, rh=(22, 46, 0), lh=(42, 36, 0), ra=(-38, -87, 0), la=(-20, -91, 0))
    K.step("lf", Q1 + 5, Q1 + 13, 572, lift=6)
    # ---- MKR son pikseli ezer; I.G eline bakar
    K.hold(S1 - 14, *POZ)
    k(S1 - 10, neck=22, chest=10)
    K.step("rf", S1 - 7, S1, 502, lift=52)
    k(S1 - 3, h=97, lean=0, x=548)
    k(S1, h=88, x=534, lean=9, chest=10, neck=18)
    k(S1 + 5, h=90)
    k(S1 + 14, neck=0, chest=9, lean=6)
    G.hold(F0 + 20, *POZ)
    g(F0 + 28, rh=(38, -30, 0), neck=16, chest=10)
    G.hold(S1 - 2, *POZ)
    g(S1 + 5, neck=6)
    g(S1 + 14, rh=(10, -66, 0), neck=0, chest=5)
    return K, G, V


# ------------------------------------------------------------------ pikseller
HUCRE, BUYUK = 13.0, 22.0
R4 = ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#.")
R0 = (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###.")


def kare(dr, p, s, col, ekran=False):
    """Dolu kare: ortada kalin dolgu, kenarlarda dort ince cizgi (koseler keskin kalsin)."""
    if not ekran:
        z = dr.cam.view(tuple(p) + (0.0,) * (3 - len(p)))[2]
        if z < 40:
            return
        s, p = s * dr.cam.f / z, dr.cam.scr(p)
    if s < 1.5 or not (-s < p[0] < W + s and -s < p[1] < H + s):
        return
    x, y = p[0], p[1]
    if s < 6:
        dr.flat((x - s * .22, y), (x + s * .22, y), s * .95, col)
        return
    h = s * .2
    m = s / 2 - h / 2
    dr.flat((x - s * .1, y), (x + s * .1, y), s * .78, col)
    for a, b in (((-m, -m), (m, -m)), ((m, -m), (m, m)), ((m, m), (-m, m)), ((-m, m), (-m, -m))):
        dr.flat((x + a[0], y + a[1]), (x + b[0], y + b[1]), h, col)


def hucreler(R):
    """Figurun kapladigi izgara kareleri (dunya)."""
    S = [(R["p" + n], R["k" + n], 7) for n in "lr"] + [(R["k" + n], R["f" + n], 7) for n in "lr"] + [(R["s" + n], R["e" + n], 7) for n in "lr"] + \
        [(R["e" + n], R["h" + n], 7) for n in "lr"] + [(R["hip"], R["belly"], 7), (R["belly"], R["chest"], 7), (R["chest"], R["head"], 7), (R["head"], add(R["head"], (.1, 0, 0)), 20)]
    X, Y = [q[j][0] for q in S for j in (0, 1)], [q[j][1] for q in S for j in (0, 1)]
    out = []
    for i in range(int(min(X) / HUCRE) - 3, int(max(X) / HUCRE) + 3):
        for j in range(int(min(Y) / HUCRE) - 3, int(max(Y) / HUCRE) + 3):
            x, y = i * HUCRE, j * HUCRE
            for a, b, r in S:
                dx, dy = b[0] - a[0], b[1] - a[1]
                u = max(0, min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)))
                if math.hypot(x - a[0] - u * dx, y - a[1] - u * dy) < r:
                    out.append((x, y))
                    break
    return out


def bozuk(dr, R, seed, amp=1):
    """Rakip bir an piksellesir: bazi satirlar yana kayar."""
    r = random.Random(seed)
    sat = {}
    for x, y in hucreler(R):
        if y not in sat:
            sat[y] = r.choice((0, 0, 0, 1, -1, 2, -2)) * HUCRE * amp
        kare(dr, (x + sat[y], y, 0), HUCRE * .94, DUM)


def sac(dr, p, a, n, seed, d=(0, -1), s=(6, 13), hiz=1.0, col=(DUM,), g=1.3, life=16):
    """Vurusta kopan pikseller: yay cizer, kuculerek biter."""
    if not 0 <= a < life:
        return
    r = random.Random(seed)
    for q in range(n):
        vx, vy = (d[0] * 14 + r.uniform(-8, 8)) * hiz, (d[1] * 14 + r.uniform(-9, 5)) * hiz
        x, y = p[0] + vx * a, p[1] + vy * a + g * a * a / 2
        k = 1 - max(0, a - life + 6) / 6
        if y < 4:
            kare(dr, (x, y, 0), r.uniform(*s) * k, col[q % len(col)])


def hedef():
    """"404" yazisinin kare merkezleri, soldan saga."""
    out = []
    x0 = VX - (15 * BUYUK + 2 * 28) / 2 + BUYUK / 2
    for n, D in enumerate((R4, R0, R4)):
        for j, sat in enumerate(D):
            for i, c in enumerate(sat):
                if c == "#":
                    out.append((x0 + n * (5 * BUYUK + 28) + i * BUYUK, -444 + j * BUYUK))
    return sorted(out)


# ------------------------------------------------------------------ 3B 1: guclenme
def serit(dr, R1, R2, u0, u1, faz, r, w, col, on):
    """Iki govdeyi ayaktan ele, elden ayaga saran serit. on: kameraya yakin yarisi mi cizilsin."""
    m = lambda R: lerp(R["fr"], R["fl"], .5)
    A = [m(R1), R1["hip"], R1["belly"], R1["chest"], R1["er"], R1["hr"], R2["er"], R2["chest"], R2["belly"], R2["hip"], m(R2)]
    U = [0.0]
    for a, b in zip(A, A[1:]):
        U.append(U[-1] + math.dist(a, b))

    def at(u):
        d = u * U[-1]
        q = next((i for i in range(len(A) - 1) if d <= U[i + 1]), len(A) - 2)
        c = lerp(A[q], A[q + 1], (d - U[q]) / max(1e-6, U[q + 1] - U[q]))
        lo, hi = max(0, u - .05), min(1, u + .05)              # yumusak teget
        f = lambda z: next((lerp(A[i], A[i + 1], (z * U[-1] - U[i]) / max(1e-6, U[i + 1] - U[i])) for i in range(len(A) - 1) if z * U[-1] <= U[i + 1] + 1e-6), A[-1])
        T = norm(sub(f(hi), f(lo)))
        e1 = norm((T[1], -T[0], 0))
        R_ = r * (1 - .35 * math.exp(-((u - .5) / .12) ** 2))
        a = faz + math.tau * 5 * u
        o = (e1[0] * math.cos(a), e1[1] * math.cos(a), math.sin(a))
        return add(c, o, R_), dot(o, dr.cam.n)
    n = 70
    for q in range(n):
        a, b = q / n, (q + 1) / n
        if b < u0 or a > u1:
            continue
        (p, s), (e, _) = at(a), at(b)
        if (s < 0) == on:
            t = (a - u0) / max(.01, u1 - u0)
            k = max(.12, math.sin(math.pi * max(0, min(1, t))) ** .5)
            dr.seg(p, e, w * k, col)


def guc(K, G, V, t):
    a = t - D0
    z = smooth(2, 40, a)
    H_ = K.pose(t)["hr"]
    cam = Cam(lerp(H_, (-34, -112, 0), z), 3.1 - 1.75 * z, 42 - 106 * smooth(0, 46, a), 6 + 7 * z, 760)
    dr = Cizim(cam)
    K1, G1, V1 = K.pose(t, 1), G.pose(t, 1), V.pose(t, 1)
    sik = smooth(33, 39, a)                                    # seritler ele toplanir
    u = smooth(4, 34, a) * .5
    r = 27 * (1 - .8 * sik)
    S = [(K1, G1, .5 * sik, .02 + .98 * u + .0, MKK, 0.0), (G1, K1, .5 * sik, .02 + .98 * u, SARI, 2.2)] if a < 39 else []
    for q in range(26):                                        # karanlikta yukselen kareler
        e = random.Random(q * 7 + 1)
        x, zz, y = e.uniform(-300, 260), e.uniform(-260, 330), 60 - ((e.uniform(0, 420) + a * e.uniform(2.2, 5)) % 420)
        p = (x, y, zz)
        if a > 6 + q * .8 and cam.view(p)[2] > 420 and abs(x + 60) + abs(zz) > 120:
            kare(dr, p, e.uniform(5, 12) * min(1, (a - 6 - q * .8) / 4), (MKK, SARI, (0x5A, 0x5A, 0x60))[q % 3])
    far = cam.view(V1["hip"])[2] > cam.view(G1["hip"])[2]
    if far and a > 26:
        dr.foe3(V1, 2.0)
    for A, B, u0, u1, c, f in S:
        serit(dr, A, B, u0, u1, f + .22 * a, r, 7, c, False)
    for F, R, c in sorted(((K, K1, BLACK), (G, G1, IGC if a < 39 else IGP)), key=lambda q: -cam.view(q[1]["hip"])[2]):
        dr.fig3(R, c, 2.2)
    for A, B, u0, u1, c, f in S:
        serit(dr, A, B, u0, u1, f + .22 * a, r, 7, c, True)
    e = a - 39
    if 0 <= e < 7:                                             # elden tasan guc: halka + kareler
        h = K1["hr"]
        c = cam.scr(h)
        for q in range(22):                                    # elden disa kacan firca cizgileri
            r_ = random.Random(q + 5)
            b, v_, L = math.tau * (q + r_.uniform(-.4, .4)) / 22, r_.uniform(38, 74), r_.uniform(50, 150)
            d0 = 30 + v_ * e
            dr.needle((c[0] + d0 * math.cos(b), c[1] + d0 * math.sin(b)), (c[0] + (d0 + L) * math.cos(b), c[1] + (d0 + L) * math.sin(b)), 13 * (1 - e / 7.5), (MKK, SARI, WHITE)[q % 3], 7, 1, .35)
        for q in range(16):
            r_ = random.Random(q + 50)
            b, v_ = r_.uniform(0, math.tau), r_.uniform(20, 44)
            kare(dr, add(h, (r_.uniform(-8, 8) * e, v_ * e * math.sin(b), v_ * e * math.cos(b))), 13 * (1 - e / 8), (MKK, SARI)[q % 2])
    return make(dr.items, K_)


# ------------------------------------------------------------------ 3B 2: donmus an
def donuk(K, G, V, t):
    a = t - P4
    n = Q0 - P4
    u = smooth(0, n, a)
    cam = Cam((VX, -150 + 14 * u, 0), 2.0 - .55 * smooth(0, 12, a) - .1 * u, -32 + 66 * (.35 * a / n + .65 * u), 9, 640)
    dr = Cizim(cam)
    K1, G1, V1 = K.pose(P4, 1), G.pose(P4, 1), V.pose(t, 1)
    c = (VX, -152, 0)
    P = []
    for q in range(64):                                        # her yone acilan kareler, agir cekim
        r = random.Random(q + 300)
        th, ph = r.uniform(0, math.tau), math.asin(r.uniform(-1, 1))
        d = (14 + 190 * r.uniform(.25, 1) * (1 - math.exp(-a / 5)) + 1.6 * a) * 1.0
        p = add(c, (d * math.cos(ph) * math.cos(th), d * math.sin(ph) * .8 + .035 * a * a * r.random(), d * math.cos(ph) * math.sin(th)))
        P.append((cam.view(p)[2], "k", p, r.uniform(6, 15), (DUM, DUM, WHITE, DUM, MKK, SARI)[q % 6]))
    L = P + [(cam.view(R["hip"])[2] + o, "f", R, col, 0) for R, col, o in ((K1, BLACK, 0), (G1, IGP, 0), (V1, DUM, 4))]
    for z, tur, p, s, col in sorted(L, key=lambda q: -q[0]):
        if tur == "f":
            dr.fig3(p, s, 2.2)
        elif z > 300:
            kare(dr, p, s, col)
    for R, col in ((K1, BLACK), (G1, IGP)):                    # kenetlenen kollar rakibin onunden de gorunur
        for x, y in ((lerp(R["er"], R["hr"], .55), R["hr"]),):
            dr.seg(x, y, 14, WHITE, rim=4.4)
    for R, col in ((K1, BLACK), (G1, IGP)):
        dr.seg(lerp(R["er"], R["hr"], .5), R["hr"], 14, col)
    return make(dr.items, K_)


def frames():
    K, G, V = scene()
    BAS = hucreler(V.pose(Q1))
    HED = hedef()
    r = random.Random(11)
    es = sorted(BAS, key=lambda p: p[0] + r.uniform(-40, 40))   # soldaki kareler soldaki rakama gider
    fazla = es[len(HED):] if len(es) > len(HED) else []
    YOL = [(es[q % len(es)], h, q) for q, h in enumerate(HED)]
    son = max(range(len(HED)), key=lambda q: (HED[q][0] < VX + 100, HED[q][1], HED[q][0]))      # yerde kalan son kare

    def pikseller(dr, t):
        a = t - Q1
        c = (VX, -152)

        def patla(p, q):
            e = random.Random(q + 77)
            d = (p[0] - c[0], p[1] - c[1])
            n = math.hypot(*d) or 1
            k = (1 - math.exp(-a / 4)) * e.uniform(18, 62)
            return (p[0] + d[0] / n * k + e.uniform(-10, 10) * k / 40, p[1] + d[1] / n * k * .8)
        for q, p in enumerate(fazla):                          # artanlar kuculup kaybolur
            k = 1 - a / (8 + q % 7)
            if k > 0:
                kare(dr, (*patla(p, q + 100), 0), HUCRE * .94 * k, DUM)
        for p, h, q in YOL:
            t0 = A0 + (A1 - A0 - 11) * q / len(YOL)
            u = smooth(t0, t0 + 11, t)
            b = patla(p, q)
            x, y = b[0] + (h[0] - b[0]) * u, b[1] + (h[1] - b[1]) * u - 26 * math.sin(math.pi * u)
            s = HUCRE + (BUYUK - HUCRE) * u
            col = mix(DUM, BLACK, smooth(t0 + 8, t0 + 12, t))
            e = t - F0 - random.Random(q + 9).uniform(0, 9) - (0 if q != son else 6)
            if e > 0:                                          # yazi dagilip duser
                yer_ = 9 - s / 2
                y2 = y + 1.55 * e * e
                te = math.sqrt((yer_ - y) / 1.55)
                if q == son:
                    x += (508 - h[0]) * min(1, e / (te + 15))
                    s = BUYUK - 4 * smooth(0, te, e)
                    yer_ = 9 - s / 2
                    if e > te:                                 # iki kez seker
                        f = e - te
                        y2 = yer_ - (44 * math.sin(math.pi * f / 9) if f < 9 else 12 * math.sin(math.pi * (f - 9) / 6) if f < 15 else 0)
                    if t >= S1:
                        continue
                elif e > te:
                    s *= 1 - (e - te) / 4
                    if s <= 2:
                        continue
                    y2 = 9 - s / 2
                y = min(y2, yer_ if q == son else 9 - s / 2)
            kare(dr, (x, y, 0), s * .92, col)

    def ciz(dr, t):
        G.col = IGC if t < D1 else IGP
        if t < Q1:
            i = int(t)
            if not dr.mono and (t in (M + 2, M + 3, N + 2, N + 3, GR + 2, GR + 3) or Q0 + 4 <= t < Q0 + 6 or t >= Q0 + 9):
                bozuk(dr, V.pose(t), i // 2, .5 if t < Q0 else .7)
            else:
                dr.er(V, t)
        if dr.mono:                                            # siyah-beyaz karede figurler birbirine karismasin
            m = dr.mono
            for F in (K, G):
                R = F.pose(t)
                for w, c in ((9, m[1]), (0, m[0])):
                    for A, B in (("hip", "belly"), ("belly", "chest"), ("chest", "head"), ("pr", "kr"), ("kr", "fr"), ("pl", "kl"), ("kl", "fl"), ("sr", "er"), ("er", "hr"), ("sl", "el"), ("el", "hl")):
                        dr.seg(R[A], R[B], 14 + w, c)
                    dr.seg(R["head"], add(R["head"], (.01, 0, 0)), 40 + w, c)
            return
        dr.er(K, t)
        dr.er(G, t)

    def cam(t):
        if t < D1:
            return (128, -134, 1.0)
        if t >= P4 - 5:
            return (VX, -150, 1.06) if t < Q0 else (VX, -214, .92)
        q = ara(t, [(M + 1, (40, 0)), (M + 17, (120, 0)), (L - 2, (130, 0)), (N + 2, (250, 0)), (P3 - 4, (400, 0)), (P3 + 8, (VX, 0))])
        s = ara(t, [(M + 1, (1.06, -132)), (M + 17, (1.0, -134)), (N, (.98, -140)), (P3 - 3, (.86, -224)), (P3, (.86, -224)), (P3 + 10, (1.06, -150))])
        return (q[0], s[1], s[0])

    def kes(t, i, tl):
        if D0 <= t < D1:
            return guc(K, G, V, t)
        if P4 < t < Q0:
            return donuk(K, G, V, t)

    def once(dr, t, i, tl):                                    # hiz cizgileri figurlerin arkasinda kalir
        if D1 <= t < M:
            dr.iz(V.v("x", t) + 40, -90, 150, 5, i, -1, 5, 56)
        a = i - tl.idx(M) - 4
        if 0 <= a < 9:
            dr.iz(V.v("x", t) - 72, -110, max(10, min(190, V.v("x", t) - 190)), 5, 4, 1, 6 * (1 - a / 10), 44)
        if L <= t < N + 1:
            dr.iz(G.v("x", t) - 44, -G.v("h", t) - 20, 210, 5, i // 2, 1, 6, 44, SARI)
        if L + 5 <= t < J:
            dr.iz(K.v("x", t) - 50, -104, 150, 4, i // 2, 1, 5, 50, MKK)
        if P3 + 1 < t < GR + 1:
            for q in range(5):
                x = V.v("x", t) + 26 * (q - 2)
                y = -V.v("h", t) - 30
                dr.needle(dr.cam.scr((x, y - 200 - 20 * (q % 2), 0)), dr.cam.scr((x, y, 0)), 6, BLACK, 6, 1, .75)

    def ek(dr, t, i, tl):
        if 15 <= t < D0:
            text(dr, "JOIN ME", *[p - o for p, o in zip(dr.cam.scr((-206, -246, 0)), (0, 0))], 22, BLACK, w=4.4, reveal=(t - 14) / 9)
        if M + 9 <= t < M + 17:
            dr.scuff(V.vec("lf", t)[0] - 10, i, 4, -1, size=1.4)
        if J + 2 <= t < J + 8:                                     # sicrama izi
            R = [K.pose(q)["hip"] for q in (max(J, t - 4), max(J, t - 2), t)]
            for o in (-16, 0, 16):
                dr.tail([add(p, (o * .6 - 8, 30 + o * .3, 0)) for p in R], 5, MKK)
        b = i - tl.idx(GR) - 2
        if b >= 0 and t < Q0 + 999:
            if t < P4:
                cat(dr, b)
                ucan(dr, 458, b * 1.0, 9, 5, 0, .8, (5, 13)) if b < 24 else None
            elif t >= Q0:
                cat(dr, 9)
        sac(dr, (108, -128), i - tl.idx(M) - 4, 7, 2, (.9, -.7))
        sac(dr, (340, -190), i - tl.idx(N) - 3, 9, 3, (.3, -1))
        sac(dr, (460, -20), b, 13, 4, (0, -1.1), hiz=1.1)
        if t >= Q1:
            pikseller(dr, t)
        if A1 - 2 <= t < F0 + 4:
            text(dr, "NOT FOUND", *dr.cam.scr((VX - 118, -274, 0)), 24, BLACK, w=4.6, reveal=(t - A1 + 3) / 9)
        c = t - S1
        if 0 <= c < 5:
            dr.scuff(502, 3, 4, -1, size=1.3)
            dr.scuff(502, 5, 3, 1, size=1.1)

    def cat(dr, b):
        r = random.Random(4)
        for q in range(9):
            s = 1 if q % 2 else -1
            p = (456 + s * 9 * q, 9)
            for m in range(3):
                if b < m:
                    break
                e = (p[0] + s * r.uniform(22, 44), p[1] + r.uniform(5, 14))
                dr.seg((*p, 0), (*e, 0), 4 - m, BLACK, wb=3 - m, parts=2)
                p = e
    return sahne([], END, "HANDSHAKE", cam, [(C, 1), (M, 3), (N, 2), (P3, 3), (GR, 1), (P4, 3)], (P4, 4), ciz=ciz, ek=ek, once=once, kes=kes,
                 hits=[(C, lambda t: (-62, -138, 0), 54, -math.pi / 2, 5), (M, lambda t: (106, -124, 0), 92, 0, 14), (N, lambda t: add(V.pose(N)["head"], (-14, 14, 0)), 84, -math.pi / 2, 10),
                       (P3, lambda t: add(V.pose(P3)["belly"], (0, -8, 0)), 100, -math.pi / 2, 12), (GR, lambda t: (462, 2, 0), 120, -math.pi / 2, 18), (P4, lambda t: (VX, -152, 0), 1, 0, 1),
                       (S1, lambda t: (502, 4, 0), 34, -math.pi / 2, 2)])
