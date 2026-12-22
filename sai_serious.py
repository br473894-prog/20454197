"""Saitama 6: SERIOUS MODE (uyanis). Oyundaki gibi yumrugunu avucuna vurur; ruzgar patlar, zemin siyaha doner."""
from sade import *  # noqa: F401,F403

ON_, C_, END = 12, 28, 84


def scene():
    K = dur(BLACK, 0)
    k = K.k
    K.hold(5, "x", "h", "lean", "chest", "neck", "rh", "lh")
    k(14, rh=(26, -34, 34), lh=(26, -34, -34), lean=1, chest=4, neck=6)
    k(C_ - 6, rh=(22, -6, 52), lh=(24, -14, -46), lean=-3, chest=-3, neck=6)
    k(C_ - 3, rh=(21, -5, 56), lh=(23, -13, -50), lean=-4, chest=-4, neck=6)
    k(C_, "hit", rh=(34, -14, 6), lh=(36, -16, -8))
    k(C_, lean=4, chest=6, neck=2, h=95)
    k(C_ + 4, h=97, lean=1, chest=3, neck=5)
    k(END, h=97, lean=0, chest=2, neck=5)
    return (K,)


def yuz_kapatan():
    """Onden gecip figuru ortecek taslar (cizilmez)."""
    if not hasattr(yuz_kapatan, "S"):
        r, S = random.Random(8), set()
        for m in range(22):
            an, d, z = r.uniform(0, math.tau), r.uniform(90, 330), r.uniform(5, 17)
            r.uniform(20, 120), r.uniform(2.2, 5)
            for u in (0, .5, 1):
                cam = Cam((0, -104, 0), 1.12, 58 + 26 * u, -12, 330)
                p = (d * math.cos(an), -100, d * math.sin(an))
                if cam.view(p)[2] < 330 and abs(cam.scr(p)[0] - W / 2) < 105:
                    S.add(m)
        yuz_kapatan.S = S
    return yuz_kapatan.S


def frames():
    K, = scene()
    wind = lambda t: (0, 0, 0) if t < C_ else (-7, -8 + 3 * math.sin(.45 * t), 21 + 4 * math.sin(.6 * t))
    C = Cape(K, END, wind)
    tl = Timeline(END)
    tl.stop(C_, 2)
    T = tl.build()
    ic = tl.idx(C_)
    out = []
    for i, t in enumerate(T):
        b = i - ic
        if t < ON_:
            dr = Draw(Cam((0, -128), 1.2))
            dr.seg((-2600, 9, 0), (2600, 9, 0), 4, BLACK)
            dr.hero(K.pose(t), C.at(t))
            out.append(make(dr.items))
            continue
        R = K.pose(t, 1)
        if b < 3:
            u = smooth(ON_, C_, t)
            cam = Cam((14, -146, 0), 1.45 + .25 * u, 62, -5, 300, 2)
            if b >= 0:                                         # 3 kare siyah-beyaz, kamera sabit
                ink, inv = ((WHITE, BLACK), (BLACK, WHITE))[b % 2]
                dr = Draw(cam, (ink, inv))
                dr.rays(cam.scr(R["hr"]), 90, 900, 36, ink, 5 + b, 20)
                dr.hero3(R, C.at(t), 2.5)
                out.append(make(dr.items, K_ if inv == BLACK else W_))
                continue
            dr = Draw(cam)
            dr.hero3(R, C.at(t))
            out.append(make(dr.items))
            continue
        a = b - 3                                              # ---- siyah: ruzgar disa kosar, taslar kalkar
        u = smooth(0, 50, a)
        q = shake(a, 14, 12)
        dr = Draw(Cam((0, -104 - 6 * u, 0), 1.12 + .16 * u, 58 + 26 * u, -12, 330, 0, kick=q))
        r = random.Random(8)
        rocks = []
        for m in range(22):
            an, d, z = r.uniform(0, math.tau), r.uniform(90, 330), r.uniform(5, 17)
            h = (r.uniform(20, 120) + r.uniform(2.2, 5) * a) * (1 - math.exp(-a / 7))
            rocks.append(((d * math.cos(an), 8 - h, d * math.sin(an)), z, m, m + .05 * a))
        nr = lambda p: dr.cam.view(p)[2] < 330
        rocks = [q for q in rocks if q[2] not in yuz_kapatan()]
        for p, z, m, rot in rocks:
            if not nr(p):
                kaya3(dr, p, z, m, rot, TASK, WHITE)
        for m in range(46):                                    # yerden disari kosan ruzgar cizgileri
            an, off, sp = r.uniform(0, math.tau), r.random(), r.uniform(.045, .08)
            e = (off + sp * a) % 1
            if a < 3 and e > .4:
                continue
            d0, L = 60 + 620 * e, 60 + 160 * e
            y = 6 - 150 * e * e * r.uniform(.2, 1.3)
            A, B = (d0 * math.cos(an), y, d0 * math.sin(an)), ((d0 + L) * math.cos(an), y - 34 * e, (d0 + L) * math.sin(an))
            if dr.cam.view(A)[2] > 50 and dr.cam.view(B)[2] > 50:
                dr.needle(dr.cam.scr(A), dr.cam.scr(B), 7 * math.sin(math.pi * min(1, e * 1.1)) + 1, KIR if m % 4 == 0 else WHITE, 6, .8, .6)
        dr.hero3(R, C.at(t), 2.2)
        for p, z, m, rot in rocks:
            if nr(p):
                kaya3(dr, p, z, m, rot, TASK, WHITE)
        s, z = "SERIOUS MODE", 46
        if a > 5:
            text(dr, s, W / 2 - text_w(s, z) / 2 + 6, 404, z, WHITE, w=9, reveal=min(1, (a - 5) / 7))
        out.append(make(dr.items, K_))
    return out
