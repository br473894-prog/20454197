"""Pivot'un kendi YAZI nesnesi (tur 5) uretici: Arial, em 20, satir araligi 23 (kullanicinin AG_VS_MKR.piv dosyasindaki duzen).
Harf cizgileri Arial ile ayni olculu Liberation Sans'tan; Pivot'ta cift tiklayip degistirilince gercek Arial olur."""
import struct
from functools import lru_cache

from pivot_format import Figure, Segment

TTF = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
EM, TABAN, SATIR = 20.0, 18.759765625, 22.998


class Font:
    def __init__(self, yol):
        d = self.d = open(yol, "rb").read()
        u = lambda f, o: struct.unpack_from(">" + f, d, o)
        T = {d[12 + 16 * i:16 + 16 * i].decode(): u("II", 20 + 16 * i) for i in range(u("H", 4)[0])}
        self.upm, self.locf = u("H", T["head"][0] + 18)[0], u("h", T["head"][0] + 50)[0]
        self.loca, self.glyf, self.hmtx = T["loca"][0], T["glyf"][0], T["hmtx"][0]
        self.nh = u("H", T["hhea"][0] + 34)[0]
        c = T["cmap"][0]
        for i in range(u("H", c + 2)[0]):
            pid, eid, off = u("HHI", c + 4 + 8 * i)
            if u("H", c + off)[0] == 4:
                b = c + off
        n = u("H", b + 6)[0] // 2
        self.cm = {}
        for i in range(n):
            e, s = u("H", b + 14 + 2 * i)[0], u("H", b + 16 + 2 * n + 2 * i)[0]
            dl, ro = u("h", b + 16 + 4 * n + 2 * i)[0], u("H", b + 16 + 6 * n + 2 * i)[0]
            for ch in range(s, min(e, 0x2100) + 1):
                g = (ch + dl) & 65535 if ro == 0 else u("H", b + 16 + 6 * n + 2 * i + ro + 2 * (ch - s))[0]
                self.cm[ch] = g
        self.u = u

    def adv(self, g):
        return self.u("H", self.hmtx + 4 * min(g, self.nh - 1))[0]

    def kontur(self, g):
        """[[(x, y, on)]] tasarim biriminde."""
        u = self.u
        a, b = (u("II", self.loca + 4 * g) if self.locf else [2 * v for v in u("HH", self.loca + 2 * g)])
        if a == b:
            return []
        o = self.glyf + a
        n = u("h", o)[0]
        o += 10
        if n < 0:
            out = []
            while 1:
                fl, gi = u("HH", o)
                o += 4
                dx, dy = u("hh", o) if fl & 1 else u("bb", o)
                o += 4 if fl & 1 else 2
                o += 2 if fl & 8 else 4 if fl & 64 else 8 if fl & 128 else 0
                out += [[(x + dx, y + dy, k) for x, y, k in c] for c in self.kontur(gi)]
                if not fl & 32:
                    return out
        E = u(f"{n}H", o)
        o += 2 * n
        o += 2 + u("H", o)[0]
        F = []
        while len(F) <= E[-1]:
            f = self.d[o]
            o += 1
            F.append(f)
            if f & 8:
                F += [f] * self.d[o]
                o += 1
        XY = []
        for sh, sm in ((2, 16), (4, 32)):
            v, L = 0, []
            for f in F:
                if f & sh:
                    v += self.d[o] if f & sm else -self.d[o]
                    o += 1
                elif not f & sm:
                    v += u("h", o)[0]
                    o += 2
                L.append(v)
            XY.append(L)
        P = [(x, y, f & 1) for x, y, f in zip(*XY, F)]
        return [P[s:e + 1] for s, e in zip([0] + [e + 1 for e in E], E)]


@lru_cache(None)
def font():
    return Font(TTF)


@lru_cache(None)
def harf(c):
    """(ilerleme, komutlar): M/L/C/Z, em 20, y asagi."""
    f = font()
    g = f.cm[ord(c)]
    k = EM / f.upm
    out = []
    for K in f.kontur(g):
        P = []
        for i, p in enumerate(K):                              # ortuk noktalar
            q = K[(i + 1) % len(K)]
            P.append(p)
            if not p[2] and not q[2]:
                P.append(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 1))
        i0 = next(i for i, p in enumerate(P) if p[2])
        P = P[i0:] + P[:i0] + [P[i0]]
        z = lambda p: (p[0] * k, TABAN - p[1] * k)
        a = z(P[0])
        out.append(("M", a))
        i = 1
        while i < len(P):
            if P[i][2]:
                a = z(P[i])
                if i < len(P) - 1:
                    out.append(("L", a))
                i += 1
            else:
                q, e = z(P[i]), z(P[i + 1])
                out.append(("C", (a[0] + (q[0] - a[0]) * 2 / 3, a[1] + (q[1] - a[1]) * 2 / 3), (e[0] + (q[0] - e[0]) * 2 / 3, e[1] + (q[1] - e[1]) * 2 / 3), e))
                a = e
                i += 2
        out.append(("Z",))
    return f.adv(g) * k, tuple(out)


def olc(s):
    """(genislik, satir sayisi)"""
    L = s.split("\n")
    return max(sum(harf(c)[0] for c in q) for q in L), len(L)


def ham(s):
    t = s.replace("\n", "\r\n")
    u16 = lambda q: struct.pack("<I", len(q)) + q.encode("utf-16-le")
    b = u16("Arial") + b"\0" + struct.pack("<I", 1) + u16(t)
    un = list(dict.fromkeys(t))
    b += bytes([len(un)])
    for c in un:
        K = harf(c)[1] if c not in "\r\n " else ()
        kod, veri, n = [], b"", 0
        son = None
        for q in K:
            if q[0] == "Z":
                kod.append(3)
                n += 1
            elif q[0] == "C":
                kod.append(2)
                n += 3
                veri += struct.pack("<6f", *q[1], *q[2], *q[3])
                son = q[3]
            else:
                p = q[1]
                n += 1
                if q[0] == "L" and abs(p[1] - son[1]) < 1e-4:
                    kod.append(5)
                    veri += struct.pack("<f", p[0])
                elif q[0] == "L" and abs(p[0] - son[0]) < 1e-4:
                    kod.append(4)
                    veri += struct.pack("<f", p[1])
                else:
                    kod.append(0 if q[0] == "M" else 1)
                    veri += struct.pack("<2f", *p)
                son = p
        pk = bytes((kod[i] | (kod[i + 1] << 4 if i + 1 < len(kod) else 0)) for i in range(0, len(kod), 2))
        b += struct.pack("<I", n) + pk + veri
    x = y = 0.0
    for c in t:
        if c == "\n":
            x, y = 0.0, y + SATIR
        elif c != "\r":
            if c != " ":
                b += struct.pack("<2f", x, y)
            x += harf(c)[0]
    return b


def yazi_figur(s, col=(0, 0, 0)):
    ad = s.replace("\n", " ")[:20]
    return Figure(ad, [Segment(0, olc(s)[0], 0.0, 10.0, 5, 0, tuple(col), obj=(0, 0, 0))], texts=[ham(s)])


# ------------------------------------------------------------------ cizim (render_piv icin)
@lru_cache(None)
def coz(raw):
    """Ham yazi nesnesi -> dolu konturlar [[(x, y)...]] (em 20, sol ust kose 0,0) ve satir sayisi."""
    p = 0

    def T(f):
        nonlocal p
        v = struct.unpack_from("<" + f, raw, p)
        p += struct.calcsize("<" + f)
        return v
    p = 4 + 2 * struct.unpack_from("<I", raw, 0)[0] + 5
    m = T("I")[0]
    t = raw[p:p + 2 * m].decode("utf-16-le", "replace")
    p += 2 * m
    G = []
    for _ in range(T("B")[0]):
        n, i, kod = T("I")[0], 0, []
        while i < n:
            b, sh = T("B")[0], 0
            while i < n and sh < 8:
                c = (b >> sh) & 15
                kod.append(c)
                i += 3 if c == 2 else 1
                sh += 4
        K, x, y = [], 0, 0
        for c in kod:
            if c == 3:
                continue
            if c == 0:
                x, y = T("2f")
                K.append([(x, y)])
            elif c == 2:
                q = T("6f")
                for j in range(1, 7):
                    v = j / 6
                    w = 1 - v
                    K[-1].append(tuple(w ** 3 * a + 3 * w * w * v * q[e] + 3 * w * v * v * q[e + 2] + v ** 3 * q[e + 4] for e, a in ((0, x), (1, y))))
                x, y = q[4:]
            else:
                x, y = T("2f") if c == 1 else (x, T("f")[0]) if c == 4 else (T("f")[0], y)
                K[-1].append((x, y))
        G.append(K)
    un, out = list(dict.fromkeys(t)), []
    for c in t:
        k = un.index(c)
        if k < len(G) and G[k]:
            dx, dy = T("2f")
            out += [[(a + dx, b + dy) for a, b in q] for q in G[k]]
    return out, t.count("\n") + 1
