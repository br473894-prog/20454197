"""
MKR vs I.G – kullanicinin projesine devam (kare 1031'den itibaren).

    python3 mkr_devam.py "MKR_vs_IG_MAIN.piv"   -> cikti/MKR_vs_IG_devam.piv

Kullanicinin dosyasi oldugu gibi okunur, sonuna yeni kareler eklenir (onceki kareler degismez).
Tuval 400x300, 18 fps. Karakterler Pivot'un yerlesik cop adami (nesne turu 1):
    MKR  siyah (renk degisikligi yok), olcek 1.01, nesne kimligi 2706
    I.G  #646400, olcek 1.0, nesne kimligi 2422
Ilk anahtar kare, dosyanin son karesindeki (1030) pozlardan birebir cikarilir: gecis kesintisiz.

Parca 1 (kullanici: "MKR asiri sinirli ve I.G'yi dovuyor, silah yok, el ele dovus"):
  A  I.G aparkatin hiziyla havada; yercekimiyle sirtustu yere carpar, seker.  MKR yere iner, solur.
  B  I.G kalkar (oturur, comelir, ayaga), MKR'nin bakisi altinda geri cekilir, kanini siler, gard alir.
  C  I.G atilip yumruk atar; MKR yumrugu avucunda yakalar, ikisi de zorlanir.
  D  MKR yumrugu burup asagi bastirir; I.G aciyla tek dizine coker.
  E  MKR one adim alip yuzune diz atar: impact kareleri, kan, sarsinti; I.G geriye savrulur.
  F  I.G kalkmaya calisir, coker.  MKR iki agir adimla gelip ayaklarinin dibinde durur.

Parca 2 (mkr_crash.py): ikinci crashout. Onden yakin planda basini tutup kivranir, aura her saniye
buyur; impact dizisi; guc sag yumruga akar (yakin plan); yumrugu geriye-yukari kaldirir, kalin
kirmizi simsekler agir cekimde her yere ve yerden dallanir.  (devami kullanicinin)
"""
import math
import os
import random
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rig  # noqa: E402
from pivot_format import Animation, Frame, Instance  # noqa: E402
from render_piv import BUILTIN  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
FPS = 18
G = 265.0                         # ayaklarin bastigi cizgi (kullanicinin sahnesinde olculen)
rig.configure(ground=G, scale=1.0)
from rig import Actor, P, Rel, Tr, Foot, Ref, body_points, walk  # noqa: E402

MKR_ID, IG_ID = 2706, 2422
IG_COL = (0x64, 0x64, 0x00)
BLOOD = (0xC0, 0x00, 0x00)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAV = 3.0                        # px / kare^2 (boy ~217 px = 2.17 m, 18 fps)
BG_BLACK = 7                      # kullanicinin "siayh" arka plani (impact kareleri)
N = 0                             # yeni kare sayisi (choreo() belirler)


def fwd_deg(theta, face):
    """Dunya acisi (radyan) -> one bakan uzayda derece (rig'in A() donusumunun tersi)."""
    return math.degrees(math.atan2(math.sin(theta), math.cos(theta) * face))


def pose_of(ins, face):
    """Kullanicinin yerlesik cop adam nesnesinden rig anahtar degerleri."""
    d = [fwd_deg(t, face) for t in ins.angles]
    out = dict(x=ins.x, h=G - ins.y, face=face, lean=d[0] + 90, chest=rig.wrap(d[1] - d[0]),
               neck=rig.wrap(d[2] - d[1]))
    for name, (up, lo, _) in list(Actor.ARMS.items()) + list(Actor.LEGS.items()):
        out[name] = (d[up], rig.wrap(d[lo] - d[up]))
    return out


def place(face, lean, chest, neck, point, target):
    """Govde noktasi (`point`: chest/head/...) `target`a gelsin diye kalca (x, h)."""
    p = body_points(0.0, 0.0, face, lean, chest, neck)[point]
    return target[0] - p[0], p[1] - target[1]


# ------------------------------------------------------------------ efekt kayitlari
EFFECTS = []      # (t, kind, params)
SHAKES = []       # (t, derece, kare)
IMPACT = {}       # t -> 'black' | 'invert'


def blood(t, at, direction, s0=0.3, s1=0.55, n=4):
    """Kullanicinin kan efekti (blood violence 6): kucuk baslar, buyurken solar. direction: ekran derecesi."""
    for i in range(n):
        u = i / max(1, n - 1)
        EFFECTS.append((t + i, "blood", dict(at=at, rot=direction - 221.0, scale=s0 + (s1 - s0) * u,
                                             tr=int(255 * u ** 1.5))))


def glow(t, at):
    """Impact karesinde beyaz halkalar (kullanicinin 1028. karesindeki gibi)."""
    for sc, tr in ((1.45, 70), (2.25, 124), (4.3, 180)):
        EFFECTS.append((t, "glow", dict(at=at, scale=sc, tr=tr)))


def arcs(t, root, base_deg, color, scale=1.8):
    """Impact karesinde savrulma yaylari: kullanicinin 1023-1027. karelerindeki ucluyle ayni
    (iki bukulu +-0.54, ortada duz ve biraz kisa; acilar +-16 derece)."""
    for da, ln, sc, bend in ((-16, 86.9, 1.0, 0.54), (16, 86.9, 1.0, -0.54), (0, 76.6, 1.1, 0.0)):
        EFFECTS.append((t, "arc", dict(at=root, deg=base_deg + da, scale=scale * sc, bend=bend,
                                       color=color, length=ln, key=(da, scale))))


def dust(t, at, s0=0.25, s1=0.5, n=5):
    """Yere carpista kalkan gri toz (Explosion Smoke 2), buyurken solar."""
    for i in range(n):
        u = i / max(1, n - 1)
        EFFECTS.append((t + i, "dust", dict(at=at, scale=s0 + (s1 - s0) * u, tr=int(110 + 140 * u))))


def shake(t, deg, n=6):
    SHAKES.append((t, deg, n))


# ------------------------------------------------------------------ MKR'nin ofkesi
# Kullanicinin kendi ofke efektleri: AR 2-2 aura (uc kat, a00000, tr 188/188/211, yavas buyur;
# kare 899-946), electricidad kivilcimlari (c70000, 0.10; kare 859-872), BTS head glow goz
# (fc0000; kare 453-892), ofkede MKR'nin rengi 3e0000 (kare 866). Hepsi MKR'yi takip eder; seviye
# kanallari yumusak (smoothstep) anahtarlarla acilip kapanir: titreme yok, ani acilma yok.
RAGE_KEYS = {}    # kanal -> [(t, deger)]: eye, aura, grow, spark, tint
FLASHES = []      # goz parlamasi (Destello 01) baslangic kareleri
RAGE_COL = (0x3e, 0x00, 0x00)


def rage_key(ch, t, v):
    RAGE_KEYS.setdefault(ch, []).append((t, v))


def rage(ch, t):
    ks = sorted(RAGE_KEYS.get(ch, []))
    if not ks or t <= ks[0][0]:
        return ks[0][1] if ks else 0.0
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t <= t1:
            u = (t - t0) / (t1 - t0)
            return v0 + (v1 - v0) * u * u * (3 - 2 * u)
    return ks[-1][1]


def burst(ch, t0, rise, t1, fall, v=1.0):
    """Kanal t0'dan `rise` karede v'ye cikar, t1'e kadar kalir, `fall` karede soner."""
    for t, val in ((t0, 0.0), (t0 + rise, v), (t1, v), (t1 + fall, 0.0)):
        rage_key(ch, t, val)


# ------------------------------------------------------------------ koreografi
DEBUG = {}


def fly(a, t0, x0, h0, vx, vh, lean0, lean1, h_land, lim0, lim1, body0=None, body1=None, lease="o",
        limm=None, limf=None):
    """Havadaki govde: her kare bir anahtar. Yukseklik yercekimiyle, yere degdigi karede durur.
    lim0/lim1: uzuvlarin (FK) basta ve iniste degerleri; aradaki kareler `lease` ile.
    limf(u, lean): verilirse uzuvlar her karede ondan (govdeyle birlikte donen uzuvlar icin).
    Donus: (inis karesi, inis x)."""
    n = 1
    while h0 + vh * n - 0.5 * GRAV * n * n > h_land:
        n += 1
    for s in range(1, n + 1):
        u = s / n
        ul = rig.EASE[lease](u)
        kw = dict(x=x0 + vx * s, h=max(h_land, h0 + vh * s - 0.5 * GRAV * s * s),
                  lean=lean0 + (lean1 - lean0) * u, ease="lin")
        for nm, v1 in lim1.items():
            v0, w = lim0[nm], ul
            if limm and nm in limm:                      # ara poz: once ona, sonra inis pozuna
                if u <= 0.5:
                    v1, w = limm[nm], rig.EASE[lease](u * 2)
                else:
                    v0, w = limm[nm], rig.EASE[lease](u * 2 - 1)
            kw[nm] = (v0[0] + (v1[0] - v0[0]) * w, v0[1] + (v1[1] - v0[1]) * w)
        for nm, v1 in (body1 or {}).items():
            kw[nm] = body0[nm] + (v1 - body0[nm]) * ul
        if limf:
            kw.update(limf(u, kw["lean"]))
        a.k(t0 + s, **kw)
    return t0 + n, x0 + vx * n


# sirtustu yatan I.G (yuz +1: kafa solda, ayaklar sagda); dizler hafif kalkik
LIE = dict(h=10, lean=-90, chest=0, neck=10)
LIE_LIMBS = dict(ba=(-166, 2), fa=(182, 2), bl=(-40, 80), fl=(-30, 70))
KNEE_UP = dict(bl_hint=(0.3, -1), fl_hint=(0.3, -1))         # yatarken dizler yukari bakar
ARMS_SIDE = dict(ba=(-8, 4), fa=(-4, 2))                       # yatarken kollar govde boyunca
ARMS_SIDE2 = dict(ba=(14, 4), fa=(8, 2))                       # yatarken kollar yanda, eller yerde


def choreo(mkr, ig, by):
    cast = {"MKR": mkr, "IG": ig}
    m0 = pose_of(by[MKR_ID], -1)
    g0 = pose_of(by[IG_ID], 1)
    mkr.k(0, ease="lin", **m0)
    ig.k(0, ease="lin", **g0)

    # ================= A. I.G aparkatla havada -> sirtustu yere (fizik)
    # 1029->1030 arasi olculen hiz: kare basina x -3.3, h +4.2
    # Havada: kafa geriye atilir, govde geriye kavis yapar; dizler bukuk, kollar gevsek yukari savrulur
    # (duz bacak / dik kol yok). Once sirt-omuz yere degir, bacaklar arkadan duser.
    lim0 = {n: g0[n] for n in ("ba", "fa", "bl", "fl")}

    def fall_limbs(u, ln, lim0=lim0):
        # bacaklar govdeyle birlikte doner (havada "yerde duran bacak" olmaz), dizler hafif bukuk;
        # kollar geride kalir: biri yukari-geri savrulur, oteki one (MKR'ye) uzanmis kalir
        w = rig.EASE["io"](min(1.0, u * 1.6))
        mix = lambda a, b: (a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w)
        k = rig.EASE["io"](max(0.0, (u - 0.55) / 0.45))     # inise dogru dizler yukari toplanir
        return dict(bl=mix(lim0["bl"], (90 + ln - 14 - 26 * k, 30 + 60 * k)),
                    fl=mix(lim0["fl"], (90 + ln - 2 - 28 * k, 22 + 58 * k)),
                    ba=mix(lim0["ba"], (39 - 59 * u, -13 + 33 * u)),
                    fa=mix(lim0["fa"], (114 - 150 * u, -14 + 40 * u)))

    tl, xi = fly(ig, 0, g0["x"], g0["h"], -3.3, 4.2, g0["lean"], -88, LIE["h"], lim0, lim0,
                 dict(chest=g0["chest"], neck=g0["neck"]), dict(chest=0, neck=-6), lease="io",
                 limf=fall_limbs)
    shake(tl, 1.4, 4)
    dust(tl, (xi - 40, G))
    ig.k(tl + 3, x=xi - 3, h=10, lean=-89, neck=4, ba=(12, 4), fa=(10, 8), bl=(-34, 84),
         fl=(-26, 76), ease="io", **KNEE_UP)                                # bacaklar ve kollar yere oturur
    xi -= 5
    ig.k(tl + 6, x=xi, ease="io", **LIE, **ARMS_SIDE2, bl=LIE_LIMBS["bl"], fl=LIE_LIMBS["fl"],
         **KNEE_UP)

    # MKR aparkattan iner: kaldirdigi on ayak yere basar, agirligi dizlerine oturur ve kullanicinin
    # MKR durusuna gecer (one egik, dizler bukuk, kollar govdeden ayrik; kare 1010-1018 olcumu).
    # Tek akista: hicbir kanal bir anahtarda durup yeniden hizlanmaz; kafa I.G'yi yere kadar izler.
    mkr.k(3, x=236, h=94.5, lean=4, chest=1.5, neck=8, ba=(20, -92), fa=(118, -20),
          fl=Foot(210), bl=Foot(256), fl_hint=(1, -0.2), bl_hint=(1, -0.2), ease="io")
    mkr.k(6, x=234.2, h=92, lean=7.5, chest=3, neck=11, ba=(66, -104), fa=(118, -22), ease="io")
    mkr.k(10, x=233.3, h=91.2, lean=10.5, chest=3.8, neck=15, ba=(84, -64), fa=(124, -23), ease="io")
    mkr.k(16, x=233.0, h=91, lean=12, chest=4, neck=19.5, ba=(92, -24), fa=(128, -24), ease="io")
    mkr.k(20, neck=21, ease="io")                   # yerdeki I.G'ye bakar
    xm = 233.0
    # bakisi I.G'yi izler: I.G dogrulup ayaga kalkarken basini kaldirir
    mkr.k(tl + 18, neck=21, ease="io")
    mkr.k(tl + 34, neck=8, ease="io")

    # ================= B. I.G kalkar: basini kaldirir -> dirseklerine dayanir -> oturur (eller
    # arkada yerde) -> ayaklarini cekip comelir -> ayaga kalkar; geri cekilir
    t = tl + 12
    ig.k(t, neck=24, ease="io")                                            # basini kaldirir
    t += 5
    ig.k(t, h=12, lean=-62, chest=4, neck=20, ba=(95, -95), fa=(92, -90),
         bl=Foot(xi + 70), fl=Foot(xi + 76), ease="io", **KNEE_UP)          # dirseklerine dayanir
    t += 6
    ig.k(t, x=xi + 2, h=10, lean=-22, chest=8, neck=4, ba=P(xi - 30, G), ba_hint=(-1, -0.2),
         fa=P(xi - 22, G), fa_hint=(-1, -0.2), bl=Foot(xi + 32), fl=Foot(xi + 40), lift=6,
         ease="io", **KNEE_UP)                                              # oturur, eller arkada
    t += 6
    ig.k(t, x=xi + 12, h=50, lean=30, chest=6, neck=-16, ba=P(xi + 14, G), ba_hint=(1, 0.3),
         fa=(100, -24), bl_hint=(1, -0.3), fl_hint=(1, -0.3), ease="io")   # elini yere basip comelir
    t += 6
    x_st = xi + 12
    ig.k(t, x=x_st, h=90, lean=9, chest=4, neck=-4, ba=(82, -38), fa=(98, -30), bl=Foot(x_st - 24),
         bl_hint=(1, 0.15), fl_hint=(1, 0.15), lift=12, ease="io")      # ayaga kalkar, arka ayak geri
    t_up = t
    ig.k(t + 3, x=x_st - 3, h=88, lean=10, neck=6, chest=5, ease="io")  # sendeler
    # yumruk menzili: MKR'nin yakalayacagi nokta yuzunun ~46 px onunde, I.G'nin kolu neredeyse duz
    mkr_lean, mkr_chest, mkr_neck = 10, 4, 6
    head_m = body_points(xm, 91, -1, mkr_lean, mkr_chest, mkr_neck)["head"]
    catch = (head_m[0] - 46, head_m[1] + 6)
    lean_p, chest_p = 12, 6
    x_ig = rig.reach_x(1, 92, lean_p, chest_p, catch, rig.ARM_REACH * 0.97)
    x_s = x_ig - 30                                   # atilma adimi ~30 px
    # MKR'nin bakisi altinda geri cekilir: dizler bukuk, yari gard, iki adim (once arka ayak geri
    # basar, sonra on ayak arkasindan surunur); govde tek akista geri gider, dik durmaz
    t += 5
    n_back = 2
    x0r = x_st - 3
    T = 9 * n_back + 3                      # son adimdan sonra 3 karede yavaslayip durur
    xr = lambda k: x0r - (x0r - x_s) * rig.EASE["io"](k / T)
    step_b = (x0r - x_s) / n_back
    ig.k(t + 4, lean=7, chest=4, neck=-2, ba=Rel(16, 22), ba_hint=(0, 1), fa=Rel(24, 16), fa_hint=(0, 1),
         ease="io")                                                       # yari gard: yumruklar gogus onunde
    for i in range(n_back):
        xb = x0r - step_b * (i + 1)
        # her ayak kendi 4-5 karesinde yavasca gider (on ayak tek karede surunmez)
        ig.k(t + 9 * i + 4, x=xr(9 * i + 4), h=86, bl=Foot(xb - 26), lift=7, ease="io")
        ig.k(t + 9 * i + 9, x=xr(9 * i + 9), h=88, fl=Foot(xb + 18), lift=4, ease="io")
    ig.k(t + T, x=x_s, h=88, ease="io")
    t += 9 * n_back
    bl_ig = x_s - 26
    # agzindaki kani kolunun tersiyle siler, elini kaldirip kana bakar, yumrugunu sikip gard alir
    ig.k(t + 8, fa=Rel(20, -10), fa_hint=(0, 1), neck=-4, ease="io")           # el agza (yavas)
    ig.k(t + 12, fa=Rel(42, 6), fa_hint=(0, 1), neck=0, ease="io")             # siler, el one-asagi
    ig.k(t + 17, fa=Rel(30, -2), fa_hint=(0, 1), neck=12, ease="io")           # elini kaldirip bakar
    ig.k(t + 21, neck=13, ease="io")
    t += 26
    ig.k(t, h=90, lean=8, chest=3, neck=-6, ba=Rel(20, 0), ba_hint=(0, 1), fa=Rel(34, -8),
         fa_hint=(0, 1), ease="io")                                      # gard (5 karede), MKR'ye kilitlenir

    # ================= C. atilip yumruk; MKR avucunda yakalar
    t += 4
    ig.k(t, h=87, lean=3, chest=-2, neck=-6, ba=Rel(14, 4), ba_hint=(0, 1), ease="io")   # hazirlik: yumruk geri
    tp = t + 3
    DEBUG.update(xi=xi, x_st=x_st, x_s=x_s, x_ig=x_ig, catch=catch, tl=tl, tp=tp)
    ig.k(tp, x=x_ig, h=92, lean=lean_p, chest=chest_p, neck=-6, ba=P(*catch), ba_strike=True,
         fa=Rel(20, -24), fl=Foot(x_ig + 28), lift=10, ease="o3")
    mkr.k(tp - 3, h=91, lean=mkr_lean, chest=mkr_chest, neck=mkr_neck, ease="io")
    mkr.k(tp, fa=P(catch[0] + 3, catch[1]), fa_hint=(-0.3, 1), fa_hold=True, neck=6, ease="io",
          fa_delay=0.0)
    shake(tp, 0.8, 3)
    # I.G itmeye devam eder: yumruk yavasca birkac piksel ilerler, MKR'nin kolu biraz esner (titremesiz)
    ig.k(tp + 5, x=x_ig + 3, lean=lean_p + 2, ba=P(catch[0] + 4, catch[1] + 1), ba_hold=True, ease="io")
    mkr.k(tp + 5, h=89.5, lean=mkr_lean - 1.5, fa=P(catch[0] + 7, catch[1] + 1), fa_hold=True, ease="io")  # itisi dizleriyle karsilar
    t = tp + 6

    # ================= D. MKR yumrugu sikip burer; I.G aciyla tek dizine coker
    t += 5
    xk = x_ig + 6
    hold = (xm - 46, G - 124)
    ig.k(t, x=xk, h=50, lean=26, chest=10, neck=-10, ba=P(hold[0] - 3, hold[1]), ba_hold=True,
         fa=Rel(20, 10), fa_hint=(0, 1), bl=P(bl_ig, G - 3), bl_hint=(0.2, 1),
         fl=Foot(x_ig + 28), ease="o")
    mkr.k(t, h=88, lean=16, chest=8, neck=18, fa=P(*hold), fa_hold=True, fa_hint=(0.2, 1), ease="o")   # bastirir
    tq = t
    # ================= E. MKR one gelip yuzune diz atar (en buyuk vurus: impact kareleri)
    head_k = body_points(xk, 50, 1, 22, 10, -6)["head"]
    knee_pt = (head_k[0] + 10, head_k[1] + 8)
    kh = G - knee_pt[1]
    th_k = math.degrees(math.asin(max(-1, min(1, (kh - 95) / 50))))
    xmk = knee_pt[0] + 50 * math.cos(math.radians(th_k))
    DEBUG.update(xk=xk, knee=knee_pt, th_k=th_k, xmk=xmk)
    # one adim: on ayak ileri, kalca on ayagin ustune; arka ayak yerde
    grip = lambda x: (x - 30, G - 130)                 # MKR'nin tuttugu yumruk (kalcasinin onunde)
    # adim: once arka ayagini toplar (bacak geride gerili kalmaz), sonra on ayakla iceri girer
    mkr.k(tq + 2, x=xm - 6, h=89, bl=Foot(xm - 16), lift=8, ease="io")
    t = tq + 5
    xm_s = xmk + 10
    mkr.k(t, x=xm_s, h=90, lean=9, chest=5, neck=14, fl=Foot(xmk + 2), lift=8, fa=P(*grip(xm_s)),
          fa_hold=True, ease="io")
    ig.k(t, x=xk + 2, h=50, lean=22, chest=10, neck=-6, ba=P(grip(xm_s)[0] - 3, grip(xm_s)[1]),
         ba_hold=True, ease="io")
    # diz: arka ayak kalkar, diz alttan one-yukari
    t += 2
    mkr.k(t, x=xmk + 5, h=92, lean=2, chest=3, neck=16, bl=P(xmk + 30, G - 14), bl_hint=(1, 0.15), ease="io")   # arka ayak yerden kopar
    t += 2
    mkr.k(t, x=xmk + 2, h=94, lean=-4, bl=(40, 104), ease="i")
    tk = t + 2
    mkr.k(tk, x=xmk, h=95, lean=-10, chest=-2, neck=18, bl=(-th_k, 112), ease="o")     # DIZ
    ig.k(tk, x=xk + 2, h=50, lean=22, chest=10, neck=-6, ease="io")    # darbe anina kadar yerinde
    IMPACT[tk + 1] = "black"
    IMPACT[tk + 2] = "invert"
    glow(tk + 1, (head_k[0] - 4, head_k[1]))
    arcs(tk + 1, (knee_pt[0] + 6, knee_pt[1] + 6), 205, (0xCB, 0xCB, 0xCB))
    arcs(tk + 2, (knee_pt[0] + 6, knee_pt[1] + 6), 205, WHITE)
    arcs(tk + 2, (knee_pt[0] + 20, knee_pt[1] + 12), 205, BLACK, scale=2.26)
    blood(tk + 3, (head_k[0] - 2, head_k[1]), 235, 0.35, 0.8, 5)
    shake(tk + 3, 3.0, 7)
    # I.G geriye savrulur: kafa once, govde arkadan; sirtustu yere
    g_hit = dict(ba=(150, -20), fa=(170, -30), bl=(90, 90), fl=(50, 110))
    ig.k(tk + 1, x=xk - 4, h=58, lean=-12, chest=-10, neck=-44, ease="o3", **g_hit)

    def hit_limbs(u, ln):
        # bacaklar govdeyle doner (dizler hafif bukuk); kollar gevsekce govdenin yanina iner
        w = rig.EASE["io"](min(1.0, u * 1.6))
        mix = lambda a, b, w: (a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w)
        # dizler katli kalir, bacaklar govdeyle doner (baldir yerin icinden gecmez); inis: dizler yukarda
        return dict(bl=mix(g_hit["bl"], (-40, 90), rig.EASE["io"](u)), fl=mix(g_hit["fl"], (-30, 80), rig.EASE["io"](u)),
                    ba=mix(g_hit["ba"], (14, 4), rig.EASE["io"](u)),
                    fa=mix(g_hit["fa"], (8, 2), rig.EASE["io"](u)))

    tl2, xl = fly(ig, tk + 1, xk - 4, 58.0, -8.0, 8.0, -12, -88, LIE["h"], g_hit, g_hit,
                  dict(chest=-10, neck=-44), dict(chest=0, neck=-4), limf=hit_limbs)
    shake(tl2, 1.6, 4)
    dust(tl2, (xl - 40, G), 0.3, 0.6)
    # yere carpinca hizi (-8 px/kare) ~8 karede sonumlenerek kayar
    slide = lambda k: 8.0 * k * (1 - k / 16.0)
    ig.k(tl2 + 3, x=xl - slide(3), h=10, lean=-89, neck=2, bl=(-34, 84), fl=(-26, 76), ease="io", **KNEE_UP)
    ig.k(tl2 + 6, x=xl - slide(6), ease="io", **LIE, **ARMS_SIDE2, bl=LIE_LIMBS["bl"], fl=LIE_LIMBS["fl"],
         **KNEE_UP)
    xf = xl - slide(8)
    ig.k(tl2 + 8, x=xf, ease="io")                                        # kayar, durur
    # MKR: dizi indirip one basar, birakir; govde azalan hizla (sonumlenerek) dogrulur
    mkr.k(tk + 3, x=xmk - 1, lean=-5, chest=0, neck=16, bl=(-th_k + 20, 100), fa=(100, -30), ease="o")
    mkr.k(tk + 6, x=xmk - 4.5, h=91, lean=4, chest=3, neck=14, bl=Foot(xmk - 36), lift=6, ba=(96, -26),
          fa=(116, -26), ease="io")
    mkr.k(tk + 10, x=xmk - 7, h=90.2, lean=9, chest=3.6, neck=15, ba=(94, -25), fa=(124, -24), ease="io")
    mkr.k(tk + 16, x=xmk - 8, h=90, lean=12, chest=4, neck=16, ba=(92, -24), fa=(128, -24), ease="io")
    xm2 = xmk - 8

    # ================= F. I.G kalkmaya calisir, coker; MKR yavasca gelir, ustunde durur
    t = tl2 + 17
    ig.k(t - 4, neck=20, ease="io")                                       # basini kaldirir
    ig.k(t, h=12, lean=-64, chest=4, neck=18, ba=(95, -95), fa=(92, -90), ease="io")   # dirseklerine dayanir
    t += 6
    ig.k(t, h=13, lean=-58, chest=6, neck=26, fa=(-28, -12), ease="io")   # tek dirsege dayanip eli MKR'ye uzanir
    ig.k(t + 6, lean=-56, chest=7, neck=28, fa=(-36, -8), ease="io")     # kalkamaz
    ig.k(t + 11, ease="i", **LIE, **ARMS_SIDE2)                           # coker
    stand = xf + 122                     # on ayagi I.G'nin ayaklarinin hemen onunde
    steps = 2
    stride = (xm2 - stand) / steps
    end_f, end_x, _ = walk(mkr, tk + 26, xm2, -1, steps, frames=10, stride=stride, lead="bl", lean=12,
                           chest=4, neck=16, arm_swing=14.0, first_contact=False, smooth=True, swing_h=11.0,
                           crouch=5.0, bob=0.5)
    # ustunde durur: kullanicinin kendi pozu (kare 1010-1018: one egik, basi egik, bir kol geride)
    mkr.k(end_f + 4, x=end_x - 3, lean=17, chest=3, neck=20, ba=(112, -20), fa=(90, -16),
          ease="io")                                                     # agirligi one verip asagi bakar
    mkr.k(end_f + 10, x=end_x - 4, lean=22, chest=1, neck=24, ba=(134, -20), fa=(90, -14), ease="io")
    global N
    N = end_f + 20

    # ================= MKR'nin ofke patlamalari (titreme yok: hepsi efekt ve renk)
    # 1) yere indikten sonra I.G'ye kilitlenince gozu yanar ve sonuna kadar yanik kalir
    rage_key("eye", tl + 13, 0.0)
    rage_key("eye", tl + 18, 1.0)
    FLASHES.append(tl + 18)
    # 2) I.G ayaga kalkinca: kucuk aura, kollarda kivilcim, rengi koyu kirmiziya doner;
    #    I.G onun bakisi altinda geri cekilirken soner
    FLASHES.append(t_up + 1)
    burst("aura", t_up, 8, t_up + 20, 12, 0.55)
    burst("spark", t_up + 1, 3, t_up + 12, 4)
    burst("tint", t_up, 8, t_up + 20, 12, 0.6)
    # 3) yumrugu yakalayinca buyuk patlama: aura buyuyerek dize kadar surer, dizden sonra soner
    FLASHES.append(tp)
    burst("aura", tp - 2, 8, tk + 4, 18)
    burst("grow", tp - 2, tk + 4 - tp + 2, tk + 4, 18)
    burst("spark", tp, 3, tk + 8, 6)
    burst("tint", tp - 2, 6, tk + 6, 18)
    # 4) ustunde dururken (kullanicinin kare 899-946'si gibi) aura yavasca yukselir ve kalir
    FLASHES.append(end_f + 10)
    rage_key("aura", end_f - 2, 0.0)
    rage_key("aura", end_f + 12, 0.85)
    rage_key("aura", N, 0.9)
    rage_key("grow", end_f - 2, 0.0)
    rage_key("grow", N, 1.0)
    rage_key("tint", end_f - 2, 0.0)
    rage_key("tint", end_f + 10, 1.0)
    burst("spark", end_f + 9, 3, end_f + 16, 4, 0.67)
    mkr.k(N, ease="io")                                                  # sabit tutus (nefes yok)
    ig.k(N, ease="io")
    DEBUG.update(tk=tk, tl2=tl2, xl=xl, xf=xf, end=end_f, end_x=end_x, N=N)
    return cast


# ------------------------------------------------------------------ cizim
def find_fig(anim, name):
    for i, f in enumerate(anim.figures):
        if f.name == name:
            return i + 2, f
    raise KeyError(name)


def colb(c):
    return bytes(c) + b"\xff"


def effect_instances(anim, t, next_id):
    out = []
    for (te, kind, p) in EFFECTS:
        if te != t:
            continue
        if kind == "blood":
            ti, f = find_fig(anim, "blood violence 6")
            ang = [s.angle + math.radians(p["rot"]) for s in f.segments]
            out.append(Instance(next_id(("blood", p["at"])), ti, ang, p["at"][0], p["at"][1],
                                p["scale"], colb(BLOOD), p["tr"]))
        elif kind == "dust":
            ti, f = find_fig(anim, "Explosion Smoke 2")
            out.append(Instance(next_id(("dust", p["at"])), ti, [s.angle for s in f.segments],
                                p["at"][0], p["at"][1], p["scale"], colb((0x80, 0x80, 0x80)), p["tr"]))
        elif kind == "glow":
            ti, f = find_fig(anim, "charge stage 12")
            out.append(Instance(next_id(("glow", p["scale"])), ti, [s.angle for s in f.segments],
                                p["at"][0], p["at"][1], p["scale"], colb(WHITE), p["tr"]))
        elif kind == "arc":
            ti, f = find_fig(anim, "çıbuk")
            out.append(Instance(next_id(("arc", p["key"])), ti, [math.radians(p["deg"])], p["at"][0],
                                p["at"][1], p["scale"], colb(p["color"]), 0, lengths=[p["length"]],
                                values2=[p["bend"]] if p["bend"] else None))
    return out


def mix(c0, c1, u):
    return tuple(int(round(a + (b - a) * u)) for a, b in zip(c0, c1))


def rage_instances(anim, t, cast, next_id, impact):
    """(arkada, onde): aura karakterlerin arkasinda; goz, parlama ve kivilcim onde."""
    mkr = cast["MKR"]
    J, st = mkr.joints_at(t, cast)
    face = st["face"]
    back, front = [], []
    # --- aura: uc kat alev, tabani yerde; govdenin ortasini izler
    lv = 0.0 if impact else rage("aura", t)
    if lv > 0.01:
        ti, f = find_fig(anim, "AR 2-2")
        ang = [s.angle for s in f.segments]
        cx = (J[0][0] + J[3][0]) / 2
        g = rage("grow", t)
        for k, (base, trmax) in enumerate(((0.26, 188), (0.33, 188), (0.40, 211))):
            sc = base * (0.62 + 0.38 * lv) * (1 + 0.14 * g)
            back.append(Instance(next_id(("aura", k)), ti, ang, cx, G + 6 - 310 * sc, sc,
                                 colb((0xa0, 0, 0)), int(round(255 - (255 - trmax) * lv))))
    # --- goz: basin on yuzunde kirmizi parilti (hale + cekirdek)
    head = body_points(st["x"], st["h"], face, st["lean"], st["chest"], st["neck"])["head"]
    tilt = st["lean"] + st["chest"] + st["neck"]
    fx, fy = rig.fwd(face, tilt)
    ux, uy = rig.fwd(face, tilt - 90)
    eye = (head[0] + 14 * fx + 3 * ux, head[1] + 14 * fy + 3 * uy)
    lv = rage("eye", t)
    if lv > 0.01:
        ti, f = find_fig(anim, "BTS head glow")
        ang = [s.angle for s in f.segments]
        for k, (sc, trmax, col) in enumerate(((0.16, 200, (0xfc, 0, 0)), (0.09, 120, (0xfc, 0, 0)),
                                              (0.04, 0, (0xff, 0x30, 0x30)))):
            front.append(Instance(next_id(("eye", k)), ti, ang, eye[0], eye[1], sc, colb(col),
                                  int(round(255 - (255 - trmax) * lv))))
    # --- goz parlamasi: parilti 4 karede buyuyup solar (gozden yana uzanan kirmizi cizgi)
    for tf in FLASHES:
        k = t - tf
        if 0 <= k < 5:
            ti, f = find_fig(anim, "BTS head glow")
            front.append(Instance(next_id(("flash",)), ti, [s.angle for s in f.segments], eye[0], eye[1],
                                  (0.22, 0.30, 0.36, 0.40, 0.43)[k], colb((0xff, 0x10, 0x10)),
                                  (40, 90, 150, 200, 235)[k]))
    # --- kivilcimlar: kollarda kirmizi elektrik; her biri 2 kare yasar, kolla birlikte gider
    lv = 0.0 if impact else rage("spark", t)
    n = int(round(3 * lv))
    if n:
        ti, f = find_fig(anim, "electricidad")
        for slot in range(n):
            rnd = random.Random(1000 * (t // 2) + 17 * slot + 5)
            elbow, fist = ((5, 7), (6, 8))[rnd.random() < 0.5]
            u = 0.25 + 0.75 * rnd.random()
            px = J[elbow][0] + (J[fist][0] - J[elbow][0]) * u + rnd.uniform(-4, 4)
            py = J[elbow][1] + (J[fist][1] - J[elbow][1]) * u + rnd.uniform(-6, 2)
            rot = rnd.uniform(-math.pi, math.pi)
            mirror = rnd.random() < 0.5
            ang = [((math.pi - s.angle) if mirror else s.angle) + rot for s in f.segments]
            front.append(Instance(next_id(("spark", slot)), ti, ang, px, py, rnd.uniform(0.10, 0.13),
                                  colb((0xc7, 0, 0)), 0))
    return back, front


def camera_bytes(ox, rot, size):
    return struct.pack("<ffdf", ox, 0.0, math.radians(rot), size)


def camera_track(cast):
    """Kullanicinin sahnesi sabit kamerali (kare 1030: kamera yok). Kamera yerinde durur; bir
    karakter kadrajdan tasacak olursa yumusakca kayar. Vuruslarda sarsinti (kullanicinin olcusu)."""
    want = []
    for t in range(1, N + 1):
        xs = []
        for a in cast.values():
            J, _ = a.joints_at(t, cast)
            xs += [p[0] for p in J.values()]
        lo, hi = min(xs) - 16, max(xs) + 30
        off = 0.0 if lo >= 0 and hi <= 400 else (lo if lo < 0 else hi - 400)
        want.append(min(0.0, off))
    # ileriye bakan yumusatma: kamera tasmadan once kaymaya baslar
    out, ox = [], 0.0
    for t in range(1, N + 1):
        tgt = min(want[t - 1:t + 8])
        ox += (tgt - ox) * 0.22
        rot = 0.0
        for (ts, deg, n) in SHAKES:
            if ts <= t < ts + n:
                k = t - ts
                rot += deg * (0.65 ** k) * (1 if k % 2 == 0 else -1)
        out.append(camera_bytes(ox, rot, 1.0))
    return out


def build(anim):
    last = anim.frames[-1]
    by = {i.inst_id: i for i in last.instances}
    mkr, ig = make_actors()
    cast = choreo(mkr, ig, by)
    # zemin: kullanicinin gri zemin cubugu (kare 1022'deki nesne)
    ground = next(i for i in anim.frames[1022].instances if i.inst_id == 1841)
    ids = {}
    base = max(i.inst_id for fr in anim.frames for i in fr.instances) + 1

    def next_id(key):
        if key not in ids:
            ids[key] = base + len(ids)
        return ids[key]

    cams = camera_track(cast)
    frames = []
    for t in range(1, N + 1):
        mode = IMPACT.get(t)
        if mode == "black":
            chars = [ig.inst(t, cast, color=WHITE), mkr.inst(t, cast, color=WHITE)]
            insts, bg = chars, BG_BLACK
        elif mode == "invert":
            chars = [ig.inst(t, cast, color=BLACK), mkr.inst(t, cast, color=BLACK)]
            insts, bg = chars, 0
        else:
            tint = rage("tint", t)
            mcol = mix(BLACK, RAGE_COL, tint) if tint > 0.01 else None
            chars = [ig.inst(t, cast, color=IG_COL), mkr.inst(t, cast, color=mcol)]
            insts, bg = [ground] + chars, 0
        back, front = rage_instances(anim, t, cast, next_id, mode is not None)
        n_bg = 1 if mode is None else 0                       # aura zeminin ustunde, karakterlerin arkasinda
        insts = insts[:n_bg] + back + insts[n_bg:] + effect_instances(anim, t, next_id) + front
        frames.append(Frame(insts, tween=1, background=bg, camera=cams[t - 1]))
    # parca 2: ikinci crashout
    import mkr_crash
    frames += mkr_crash.crash(anim, cast, ground, next_id, N)
    return frames, cast


def make_actors():
    mkr = Actor("MKR", MKR_ID, None, fig=BUILTIN, type_index=1, scale=1.01, smooth=True)
    ig = Actor("IG", IG_ID, IG_COL, fig=BUILTIN, type_index=1, scale=1.0, smooth=True)
    return mkr, ig


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "MKR_vs_IG_MAIN.piv"
    anim = Animation.load_piv(src)
    n0 = len(anim.frames)
    new, _ = build(anim)
    anim.frames.extend(new)
    out = os.path.join(ROOT, "cikti", "MKR_vs_IG_devam.piv")
    anim.save_piv(out)
    back = Animation.load_piv(out)
    assert back.to_bytes() == anim.to_bytes()
    print(out, f"{n0} + {len(new)} kare; yeni kisim {len(new) / FPS:.1f} sn")
