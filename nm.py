"""
Naoya vs MKR – ortak parcalar (ikili.py uzerine): Naoya'nin cizimi (2B ve 3B), cam kare, kirik cam, kare atlama izi, geri sayim.

Naoya'nin teknigi: saniyenin 24 karesini onceden cizer, o kareleri izleyerek hareket eder. Dokundugu kisi ayni kurala girer; uyamazsa
bir saniye (24 kare) duz bir cam karenin icinde donar. Kendisi planini bozarsa o da donar. Animasyon da zaten 24 fps.
"""
from ikili import *  # noqa: F401,F403
from kj_motor import FONT

FONT.update({"6": ("41 30 10 01 05 16 36 45 43 32 12 03",), "7": ("00 40 16",), "8": ("13 02 01 10 30 41 42 33 13 04 05 16 36 45 44 33",), "9": ("05 16 36 45 41 30 10 01 03 14 34 43",)})

HAIR, HAIR_D = (0xB6, 0xB2, 0x5C), (0x86, 0x82, 0x3C)           # renkler deneme_naoya.py'den (kullanicinin resmi)
TEN, KIM, KIM_L = (0xF3, 0xD3, 0xB8), (0x22, 0x30, 0x42), (0x46, 0x58, 0x6E)
SHIRT, HAK, HAK_D, LINE = (0xF2, 0xF2, 0xF4), (0xBE, 0xC0, 0xCC), (0x8C, 0x8F, 0xA2), (0x2A, 0x2A, 0x32)
GLASS, GLASS_E, GLASS_D, PARLA = (0xD6, 0xEF, 0xFA), (0x4A, 0xA6, 0xCC), (0x8C, 0xC8, 0xE2), (0xF0, 0xFA, 0xFF)

clip = lambda v, m: max(-m, min(m, v))


def nao(x, yaw=180, **kw):
    """Naoya'nin durusu: dimdik, bir eli belinde, umursamaz."""
    s = 1 if yaw == 0 else -1
    return Er(KIM, None, **dict(dict(x=x, h=97, yaw=yaw, lean=0, chest=4, neck=5, tw=0, pitch=0, air=0, rh=(8, -50, 0), lh=(4, -73, 0),
                                     rf=(x - s * 15, 0, 0), lf=(x + s * 15, 0, 0), ra=(-6, -90, 0), la=(16, -84, 0)), **kw))


BEL = dict(rh=(8, -50, 0), lh=(4, -73, 0))                     # el belde
NAO = dict(h=97, lean=0, chest=4, neck=5, **BEL)
SACLAR = [((-11, -5), (-9, 9), 17, 18, 0), ((-9, 9), (6, 13), 18, 15, 0), ((-13, -4), (-13, -14), 11, 5, 0), ((5, 15), (16, 10), 11, 8, 0), ((16, 10), (20, 1), 8, 2.5, 5),
          ((8, 13), (12, 3), 9, 2.5, -7), ((1, 11), (4, 0), 10, 2.5, 9), ((-4, 8), (-4, -8), 9, 3, 13), ((0, 17), (8, 23), 9, 2.5, 3), ((-7, 16), (-3, 24), 9, 2.5, -3),
          ((-13, 9), (-21, 15), 9, 2.5, 4), ((-16, 0), (-23, 1), 9, 2.5, -4)]


class Ciz(Cizim):
    yas = -1                                                   # cam kirilali kac kare oldu (sahne yazar)
    ince = 1.0                                                 # cam kenardan gorununce cizgiler incelir

    def seg(self, a, b, w, col, wb=None, parts=1, rim=0.0):
        k = self.ince
        super().seg(a, b, w * k, col, None if wb is None else wb * k, parts, rim * k)

    def nokta(self, p, d, col, rim=0.0):
        self.seg(p, add(p, (.01, 0, 0)), d, col, rim=rim)

    def naoya(self, R, P=None, dag=1.0):
        """R: poz, P: bir onceki poz (kumas gecikmesi). dag: sac daginikligi."""
        P = P or R
        cam, m = self.cam, self.mono
        c_ = (lambda c: m[1] if c in (LINE, KIM_L, HAK_D, HAIR_D) else m[0]) if m else (lambda c: c)
        F, D_ = R["F"], cam.n
        cam_yan = abs(dot(F, D_)) < .35                        # profil: sac tek katman
        mid = lambda a, b, u: lerp(R[a], R[b], u)

        def cloth(parts, c, rim=2.4):
            for r, cc in ((rim, LINE), (0, c)):
                for p, k, w, wb in parts:
                    self.seg(p, k, w, c_(cc), wb=wb, parts=4 if wb != w else 1, rim=r)
        up = norm(sub(R["head"], R["chest"]))
        fw = add(F, up, -dot(F, up))
        n_ = math.sqrt(dot(fw, fw))
        fw = tuple(c / n_ for c in fw) if n_ > .1 else F
        ax = norm(sub(R["chest"], R["hip"]))
        tf = add(F, ax, -dot(F, ax))
        n_ = math.sqrt(dot(tf, tf))
        tf = tuple(c / n_ for c in tf) if n_ > .1 else F
        front = lambda p, d: add(p, tf, d)
        dv = sub(P["hip"], R["hip"])
        dragx, dragy = clip(dv[0] * .55, 13), clip(dv[1] * .45, 9)
        hv = sub(P["head"], R["head"])
        hd = (clip(hv[0] * .4, 7), clip(hv[1] * .4, 7), 0)

        def arm(n):
            s, e, h = R["s" + n], R["e" + n], R["h" + n]
            cloth([(lerp(e, h, .5), lerp(e, h, .84), 12, 12)], SHIRT)
            self.nokta(h, 12, c_(LINE), 2.4)
            self.nokta(h, 12, c_(TEN))
            parts = [(s, e, 16, 17), (e, lerp(e, h, .5), 17, 17)]
            d = sub(P["h" + n], h)
            for q in range(7):                                 # kolun sarkan kumasi
                u = q / 6.0
                p = lerp(s, e, .45 + 1.1 * u) if u <= .5 else lerp(e, h, 1.12 * (u - .5))
                parts.append((p, add(p, (clip(d[0] * .45 * u, 12), 5 + 19 * u + clip(d[1] * .35 * u, 9), 0)), 9, 9))
            cloth(parts, KIM)
            if not m:
                self.seg(lerp(s, e, .55), add(e, (0, 7, 0)), 1.6, KIM_L)

        def hakama():
            fr, fl = R["fr"], R["fl"]
            gap = math.dist(fr, fl)
            hems = [(R["k" + n], lerp(R["k" + n], R["f" + n], .76)) for n in "rl"]
            path = []
            for q in range(7):
                u = q / 6.0
                short = 1 - .55 * math.sin(math.pi * u) * max(0.0, min(1.0, (gap - 55) / 70))
                kn, hm = lerp(hems[0][0], hems[1][0], u), lerp(hems[0][1], hems[1][1], u)
                e = lerp(kn, hm, max(short, .5))
                path.append((kn, (e[0] + dragx, min(e[1] + dragy * .6, -10), e[2])))
            for n in "rl":                                     # beyaz corap ve sandalet
                kn, ft = R["k" + n], R["f" + n]
                d = norm(sub(ft, kn))
                t_ = add(F, d, -dot(F, d))
                toe = norm((F[0], 0, F[2])) if ft[1] > -3 and abs(F[1]) < .95 else norm(t_) if dot(t_, t_) > .02 else F
                sole = d if ft[1] <= -3 else (0, 1, 0)
                tip = add(ft, toe, 11)
                self.seg(add(add(ft, toe, -4), sole, 5), add(tip, sole, 5), 4, c_(LINE))
                cloth([(lerp(kn, ft, .8), ft, 9, 9), (ft, tip, 9, 8)], SHIRT, 2.0)
            cloth([w for kn, hm in path for w in ((R["hip"], kn, 19, 20), (kn, hm, 20, 23))], HAK)
            if not m:
                for q in (0, 1, 3, 5, 6):                      # pileler
                    kn, hm = path[q]
                    o = (q - 3) * 1.6
                    self.seg(add(R["hip"], (o * .5, 5, 0)), add(kn, (o, 0, 0)), 1.7, HAK_D)
                    self.seg(add(kn, (o, 0, 0)), add(hm, (o, 5, 0)), 1.7, HAK_D)

        def torso():
            cloth([(R["chest"], lerp(R["chest"], R["head"], .6), 13, 12)], SHIRT)
            en = [(add(R["sr"], ax, -3), add(R["sl"], ax, -3), 18, 18)] if cam.persp and not cam_yan else []
            cloth([(mid("hip", "belly", .35), R["belly"], 19, 20), (R["belly"], R["chest"], 20, 21)] + en, KIM)
            if dot(tf, D_) < .3:
                self.seg(front(mid("chest", "head", .15), 5), front(mid("belly", "chest", .5), 7.5), 4.2, c_(SHIRT), wb=1.5, parts=3)      # V yaka
            a, b = mid("hip", "belly", .28), mid("hip", "belly", .48)
            yon = tf if cam_yan else R["S"]
            for r, c in ((2.4, LINE), (0, HAK)):
                self.seg(add(a, yon, -6), add(a, yon, 6), 11, c_(c), rim=r)
            if not m:
                self.seg(add(b, yon, -9), add(b, yon, 9), 1.6, HAK_D)
            if dot(tf, D_) < .3:                               # fiyonk
                for d in (-5, 5):
                    for w, c in ((3.4, LINE), (2, SHIRT)):
                        self.seg(front(a, 6), add(front(a, 7), (d, 17, 0)), w, c_(c))
                self.nokta(front(a, 6), 7, c_(LINE))
                self.nokta(front(a, 6), 5, c_(SHIRT))

        def head():
            h = R["head"]
            S_ = R["S"]
            q = lambda x, y, z=0: add(add(add(h, fw, x), up, y), S_, z)
            z0 = cam.view(h)[2]
            K = []
            for p, k, w, wb, z in SACLAR:
                uc = wb < 6
                k = (k[0] * (dag if uc else 1), k[1] * (dag if uc else 1))
                for zz in ((0,) if cam_yan else ((-9, 9) if not uc else (z, -z * .8))):
                    A, B = q(*p, zz), add(q(*k, zz * (1.2 if uc else 1)), hd if uc else (0, 0, 0))
                    K.append((cam.view(lerp(A, B, .5))[2] - z0, A, B, w, wb))
            arka = [] if cam_yan else [k for k in K if k[0] > 1]
            on = [k for k in K if k not in arka]

            def tel(L):
                for r, c in ((2.0, LINE), (0, HAIR)):
                    for _, a, b, w, wb in L:
                        self.seg(a, b, w, c_(c), wb=wb, parts=5, rim=r)
            tel(arka)
            self.nokta(h, 38, c_(LINE), 2.2)
            self.nokta(h, 38, c_(TEN))
            if not cam_yan and dot(fw, D_) > .35:              # arkadan: kafanin tamami sac
                self.nokta(add(h, up, 3), 37, c_(HAIR))
            tel(on)
            if cam_yan and not m:
                for p, k in (((-2, 16), (9, 13)), ((-9, 12), (-14, 2)), ((-3, 11), (-5, 0)), ((6, 14), (11, 6))):
                    self.seg(q(*p), q(*k), 1.7, HAIR_D)
            if cam_yan:
                self.nokta(q(-7, -5), 8, c_(LINE))             # kulak
                self.nokta(q(-7, -5), 6.4, c_(TEN))
        z = lambda *q: sum(cam.view(p)[2] for p in q) / len(q)
        if cam_yan:
            uzak = "l" if dot(R["S"], D_) < 0 else "r"
            arm(uzak)
            hakama()
            torso()
            head()
            arm("l" if uzak == "r" else "r")
            return
        zt = z(R["hip"], R["chest"])
        G = [(z(R["er"], R["hr"]), lambda: arm("r")), (z(R["el"], R["hl"]), lambda: arm("l")), (z(R["kr"], R["kl"]) + .5, hakama), (zt, torso), (min(z(R["head"]), zt) - .1, head)]
        for _, fn in sorted(G, key=lambda q: -q[0]):
            fn()

    def nao(self, F, t, dag=1.0):
        self.naoya(F.pose(t), F.pose(max(0, t - 1.4)), dag)

    def siluet(self, R, col, w=9):
        """Siyah-beyaz karede ust uste gelen figurleri ayirmak icin altlik."""
        for A, B in (("hip", "belly"), ("belly", "chest"), ("chest", "head"), ("pr", "kr"), ("kr", "fr"), ("pl", "kl"), ("kl", "fl"), ("sr", "er"), ("er", "hr"), ("sl", "el"), ("el", "hl")):
            self.seg(R[A], R[B], 14 + w, col)
        self.nokta(R["head"], 40 + w, col)


# ------------------------------------------------------------------ cam kare
class Cam_:
    """Duz cam kare: merkez c, yarim boylar w, h. Icindeki figur z=0 duzleminde yasar. at(p, t) sallanti / buyume icin."""

    def __init__(self, R, pay=22, nao=False):
        P = [R[j] for j in R if j not in "FUS"]
        h = R["head"]
        X = [p[0] for p in P] + [h[0] - 22, h[0] + 22]
        Y_ = [p[1] for p in P] + [h[1] - (26 if nao else 20), h[1] + 20]
        self.c = ((min(X) + max(X)) / 2, (min(Y_) + max(Y_)) / 2)
        self.w, self.h = (max(X) - min(X)) / 2 + pay, (max(Y_) - min(Y_)) / 2 + pay

    def yere(self):
        """Alt kenari yere oturt."""
        ust = self.c[1] - self.h
        self.h = (6 - ust) / 2
        self.c = (self.c[0], ust + self.h)
        return self

    def kose(self, g=1.0, roll=0.0, d=(0, 0)):
        """Dort kose; roll: alt kenarin ortasindan derece."""
        a = math.radians(roll)
        px, py = self.c[0], self.c[1] + self.h
        out = []
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            x, y = self.c[0] + sx * self.w * g - px, self.c[1] + sy * self.h * g - py
            out.append((px + x * math.cos(a) - y * math.sin(a) + d[0], py + x * math.sin(a) + y * math.cos(a) + d[1], 0.0))
        return out

    def arka(self, dr, g=1.0, roll=0.0, d=(0, 0), dolu=True, kal=9.0):
        """Kalinlik + dolgu (figurden once)."""
        K = self.kose(g, roll, d)
        cam = dr.cam
        n = (0, 0, kal if dot((0, 0, 1), cam.n) >= 0 else -kal)
        m = dr.mono
        B = [add(p, n) for p in K]
        if not cam.persp:                                      # 2B: arka yuz capraz kaydirilir
            B = [add(p, (6, -5, 0)) for p in K]
        for a, b in zip(B, B[1:] + B[:1]):
            dr.seg(a, b, 4, m[0] if m else GLASS_D)
        for a, b in zip(K, B):
            dr.seg(a, b, 4, m[0] if m else GLASS_D)
        if dolu:
            cokgen(dr, [cam.scr(p) for p in K], m[1] if m else GLASS, w=0)
            if not m:                                          # capraz parlama: figurun arkasinda kalir
                q = lambda u, v: lerp(lerp(K[0], K[1], u), lerp(K[3], K[2], u), v)
                for u0, w in ((.30, 13), (.44, 5)):
                    e = .2 * self.h / self.w
                    dr.seg(q(min(.95, u0 + e), .05), q(max(.05, u0 - e), .95), w * max(.15, abs(dot((0, 0, 1), cam.n))), PARLA)

    def on(self, dr, g=1.0, roll=0.0, d=(0, 0)):
        """Cerceve (figurden sonra)."""
        K = self.kose(g, roll, d)
        m = dr.mono
        for w, c in ((6, GLASS_E), (2, WHITE)):
            if m and w == 2:
                break
            for a, b in zip(K, K[1:] + K[:1]):
                dr.seg(a, b, w, m[0] if m else c)

    def catlak(self, dr, p, u, seed=3, n=9, w=2.6):
        """p noktasindan kenarlara kosan catlaklar; u 0..1."""
        if u <= 0:
            return
        r = random.Random(seed)
        for q in range(n):
            a = math.tau * (q + r.uniform(-.3, .3)) / n
            x, y, L = p[0], p[1], 0
            for s in range(6):
                l = r.uniform(12, 30)
                L += l
                if L > u * 170:
                    break
                e = (x + l * math.cos(a), y + l * math.sin(a))
                if abs(e[0] - self.c[0]) > self.w or abs(e[1] - self.c[1]) > self.h:
                    break
                dr.seg((x, y, 0), (*e, 0), w * (1 - .1 * s), dr.mono[0] if dr.mono else GLASS_E)
                x, y, a = *e, a + r.uniform(-.55, .55)


class Kirik:
    """Camin kirilmasi: ucgen parcalar. p: vurus noktasi, v: hiz yonu (x, y, z), guc."""

    def __init__(self, C, p, v=(1, 0, 0), guc=16.0, seed=5, nx=5, ny=7, g=1.0):
        r = random.Random(seed)
        X = [[(C.c[0] - C.w + 2 * C.w * (i + (r.uniform(-.3, .3) if 0 < i < nx else 0)) / nx, C.c[1] - C.h + 2 * C.h * (j + (r.uniform(-.3, .3) if 0 < j < ny else 0)) / ny)
              for i in range(nx + 1)] for j in range(ny + 1)]
        self.P, self.g = [], g
        for j in range(ny):
            for i in range(nx):
                a, b, c, d = X[j][i], X[j][i + 1], X[j + 1][i + 1], X[j + 1][i]
                for T in ((a, b, c), (a, c, d)) if r.random() < .5 else ((a, b, d), (b, c, d)):
                    m = (sum(q[0] for q in T) / 3, sum(q[1] for q in T) / 3)
                    dx, dy = m[0] - p[0], m[1] - p[1]
                    n = math.hypot(dx, dy) or 1
                    k = guc * math.exp(-n / 190) * r.uniform(.6, 1.3)
                    V = (v[0] * k + dx / n * k * .55 + r.uniform(-1.5, 1.5), v[1] * k + dy / n * k * .55 + r.uniform(-3, 1), v[2] * k + r.uniform(-.4, .4) * k)
                    ax = norm((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-.5, .5)))
                    self.P.append(((*m, 0.0), [(q[0] - m[0], q[1] - m[1], 0.0) for q in T], V, ax, r.uniform(-.34, .34), r.uniform(.1, .3), r.random()))

    def ciz(self, dr, a, yer=True, sec=lambda q: True, k=1.0, omur=60):
        """a: kare olarak yas. Yere degen parca yatar, sonunda tek tek kaybolur."""
        cam = dr.cam
        L = []
        for i, (m, T, V, ax, w, sek, f) in enumerate(self.P):
            if not sec(f):
                continue
            x, y, z = m[0] + V[0] * a, m[1] + V[1] * a + self.g * a * a / 2, m[2] + V[2] * a
            th = w * a
            dus = False
            if yer and y > 4:                                  # yere degme ani
                A_ = self.g / 2
                t0 = (-V[1] + math.sqrt(max(0, V[1] ** 2 + 4 * A_ * (4 - m[1])))) / (2 * A_)
                e = a - t0
                if e > omur * (.35 + .65 * f):
                    continue
                x = m[0] + V[0] * (t0 + 5 * (1 - math.exp(-e / 4)) * .7)
                h = 16 * sek * math.sin(math.pi * e / 7) * 3 if e < 7 else 0
                y, z, th = 5 - max(0, h), m[2] + V[2] * t0, w * t0 + (w * e if e < 7 else w * 7)
                dus = e >= 5
            Q = []
            for q in T:
                if dus:                                        # yatik parca: ince bir dilim
                    c, s = math.cos(th), math.sin(th)
                    q = (q[0] * c - q[1] * s, (q[0] * s + q[1] * c) * .16, 0)
                else:
                    q = dondur3(q, ax, th * 2)
                Q.append((x + q[0] * k, y + q[1] * k, z + q[2] * k))
            z_ = cam.view((x, y, z))[2]
            if z_ > 60:
                L.append((z_, Q))
        for _, Q in sorted(L, key=lambda q: -q[0]):
            S = [cam.scr(p) for p in Q]
            if max(p[0] for p in S) < -40 or min(p[0] for p in S) > W + 40 or max(p[1] for p in S) < -40 or min(p[1] for p in S) > H + 40:
                continue
            al = abs((S[1][0] - S[0][0]) * (S[2][1] - S[0][1]) - (S[2][0] - S[0][0]) * (S[1][1] - S[0][1])) / 2
            m = dr.mono
            if al > 26:
                cokgen(dr, S, m[1] if m else GLASS, m[0] if m else GLASS_E, 2.2)
            else:
                u, v = max(((S[i], S[j]) for i, j in ((0, 1), (1, 2), (0, 2))), key=lambda e: math.dist(*e))
                dr.flat(u, v, 2.4, m[0] if m else GLASS_E)


def dondur3(p, ax, a):
    """Rodrigues donusu."""
    c, s = math.cos(a), math.sin(a)
    k = dot(ax, p) * (1 - c)
    x = cross(ax, p)
    return tuple(p[i] * c + x[i] * s + ax[i] * k for i in range(3))


def ara(t, A):
    """[(t, (a, b, ..))] listesinden yumusak ara deger (kamera yolu)."""
    if t <= A[0][0]:
        return A[0][1]
    for (a, p), (b, q) in zip(A, A[1:]):
        if t <= b:
            k = smooth(a, b, t)
            return tuple(x + (y - x) * k for x, y in zip(p, q))
    return A[-1][1]


# ------------------------------------------------------------------ kare atlama
def fircaiz(dr, A, B, a, seed=1):
    """Atlamanin izi: eski pozdan yenisine kendi renginde incelen firca cizgileri. a: yas (0..2)."""
    if not 0 <= a < 2:
        return
    r = random.Random(seed)
    k = (1, .5)[int(a)]
    for j, c, w in (("head", HAIR, 13), ("chest", KIM, 17), ("belly", KIM, 14), ("hip", HAK, 17), ("kr", HAK, 14), ("fl", HAK, 9)):
        u = r.uniform(.15, .5) + .25 * a
        o = (0, r.uniform(-5, 5), 0)
        dr.seg(add(lerp(A[j], B[j], u), o), lerp(A[j], B[j], .93), 1.5, c, wb=w * k, parts=8)


def cerceve(dr, p, w, h, a, omur=5, roll=0.0):
    """Gecip gittigi 'kare'nin bos cercevesi: ince cam rengi cizgi, birkac karede kapanir."""
    if not 0 <= a < omur:
        return
    k = 1 - .55 * max(0, a - 1) / omur
    c, s = math.cos(roll), math.sin(roll)
    q = [(p[0] + (x * c - y * s), p[1] + (x * s + y * c), 0) for x, y in ((-w, -h * k), (w, -h * k), (w, h * k), (-w, h * k))]
    for u, v in zip(q, q[1:] + q[:1]):
        dr.seg(u, v, 4.2 * (1 - a / (omur + 1)), GLASS_E)


def atla(N, t0, t1, n=2):
    """N'nin t0..t1 arasindaki cizim zamanini n karelik basamaklara indirger (dusuk kare hizi hissi)."""
    N.basamak = getattr(N, "basamak", []) + [(t0, t1, n)]


def bzaman(N, t):
    for a, b, n in getattr(N, "basamak", []):
        if a <= t < b:
            return a + n * ((t - a) // n)
    return t


def atlama_izi(dr, N, t, n=2, omur=5, firca=True, w=46):
    """atla() araliklarinda: her basamakta eski pozdan firca izi + gecilen karelerin bos cerceveleri."""
    for a, b, m in getattr(N, "basamak", []):
        if not a <= t < b + omur:
            continue
        q = a + m
        while q < b + m:
            e = t - q
            P, R = N.pose(q - m), N.pose(min(q, b))
            if firca and 0 <= e < 2:
                fircaiz(dr, P, R, e, int(q))
            c = lerp(P["belly"], P["chest"], .3)
            cerceve(dr, c, w, 104, t - q + m - 1, omur)
            q += m


def sayac(dr, p, n, boy=22, col=BLACK):
    """Camin kosesindeki geri sayim (dunya noktasi)."""
    s = str(max(0, int(n))).rjust(2, "0")
    x, y = dr.cam.scr(p)
    text(dr, s, x, y, boy, col, w=boy * .19)


def sahne2(end, name, cam, ciz, stops=(), bw=None, hits=(), ek=None, once=None, slow=(), kes=None, ad_=0, zemin=True):
    """ikili.sahne ile ayni, Ciz sinifiyla; bw: [(t, n)] birden cok siyah-beyaz an. hits: (t, fn, boy, yon, sarsinti)."""
    tl = Timeline(end)
    for t, n in stops:
        tl.stop(t, n)
    for q in slow:
        tl.slow(*q)
    T = tl.build()
    I = {h[0]: tl.idx(h[0]) for h in hits}
    B = dict(bw or [])
    out = []
    for i, t in enumerate(T):
        f = kes(t, i, tl) if kes else None
        if f:
            out.append(f)
            continue
        x, y, s = cam(t)
        b = next((q for q in B if 0 <= i - tl.idx(q) < B[q]), None)
        if b is not None:
            n = i - tl.idx(b)
            ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[n % 2]
            dr = Ciz(Cam((x, y), s), (ink, inv))
            p = next(h for h in hits if h[0] == b)
            dr.rays(dr.cam.scr(p[1](b)), 110, 900, 28, ink, 3 + n, 16)
            ciz(dr, t)
            out.append(make(dr.items, K_ if inv == BLACK else W_))
            continue
        kick = [0, 0]
        for t_, fn, sz, d, sh in hits:
            q = shake(i - I[t_] - B.get(t_, 1), sh, 9)
            kick = [kick[0] + q[0], kick[1] + q[1]]
        dr = Ciz(Cam((x, y), s, kick=tuple(kick)))
        if zemin:
            dr.seg((-3200, 9, 0), (4200, 9, 0), 4, BLACK)
        if ad_:
            ad(dr, name, i, ad_)
        if once:
            once(dr, t, i, tl)
        ciz(dr, t)
        if ek:
            ek(dr, t, i, tl)
        for t_, fn, sz, d, sh in hits:
            if sz > 1:
                dr.vurus(fn(t_), i - I[t_] - B.get(t_, 0), sz, int(t_) + 1, d)
        out.append(make(dr.items))
    return out
