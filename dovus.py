"""
KJ vs JK – yakin dovus (12 fps, ~30 sn, her kare ayri cizilir; ara kareler elle).

    python3 dovus.py        -> cikti/dovus.piv

Ayna simetrisi yok: iki karakter ayri ayri canlandirilir (rig.py).
KJ (kirmizi) agir ve saldirgan, JK (mor) hizli ve teknik. Ust el gidip gelir, KJ kazanir.
VFX az: kucuk kivilcim, toz, kamera sarsintisi; yalnizca iki impact karesi.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clash import LIB, W, H, RED, PURPLE, WHITE, BLACK, GREY, fx, line, col, cam, shake_seq, bg_solid  # noqa: E402
from pivot_format import Animation, Frame  # noqa: E402
from rig import (Actor, P, Rel, Tr, Foot, Ref, G, reach_x, body_points, ARM_REACH, LEG_REACH,  # noqa: E402
                 HEAD_R, walk)

ROOT = os.path.dirname(os.path.abspath(__file__))
N = 220
rnd = random.Random(5)

kj = Actor("KJ", 11, RED)
jk = Actor("JK", 12, PURPLE)
CAST = {"KJ": kj, "JK": jk}


# ------------------------------------------------------------------ kisayollar
def kj_guard():
    return dict(ba=Rel(18, -26), ba_hint=(-0.2, 1), fa=Rel(40, -34), fa_hint=(0, 1))


def jk_guard():
    return dict(ba=Rel(22, -22), ba_hint=(-0.35, 1), fa=Rel(50, -18), fa_hint=(-0.35, 1))


def kj_feet(x, face):
    return dict(bl=Foot(x - 52 * face), fl=Foot(x + 46 * face))


def jk_feet(x, face):
    return dict(bl=Foot(x - 34 * face), fl=Foot(x + 28 * face))


def bp(actor, f, name):
    """Yalniz govdeden hesaplanan nokta (dongusuz)."""
    return actor.point_at(name, f)


def place_shoulder(face, lean, chest, S):
    """Omuz S noktasina gelsin diye govde (x, h): bukulu vuruslarda (aparkat) kol bicimini korur."""
    sh = body_points(0.0, 0.0, face, lean, chest, 0.0)["chest"]
    return S[0] - sh[0], sh[1] - S[1]


# ------------------------------------------------------------------ zamanlama
# Koreografi "vurus zamani"nda (orijinal kare numaralari) yazilir. Cikti kareleri bu zamandan
# ornekleme ile uretilir: hizli araliklara ara kare eklenir (elle tween), vuruslarda tutus yapilir.
SLOW = {}            # orijinal kare f -> f..f+1 araligi icin cikti kare sayisi (elle)
HOLD = {}            # orijinal kare f -> o pozda kac ek kare durulsun (vurus tutusu)
EVENTS = []          # (f, off, katman, instance): f aninin ilk cikti karesinden off kare sonra
SHAKES = []          # (f, derece, kare, sicrama)
SMEARS = []          # (aktor, eklem, f, kalinlik)
IMPACT = {}          # orijinal kare -> (arka plan, karakter rengi): tek cikti karesi
ORDER = {}           # orijinal kare -> one cizilecek karakter adi
CAM_OVERRIDE = {}
MAX_STEP = 52.0      # bir cikti karesinde bir eklemin gidebilecegi en fazla yol (piksel)


def put(f, layer, ins, off=0):
    EVENTS.append((f, off, layer, ins))


def spark(f, C, n=5, size=1.0, palette=((70, 70, 70),), jolt_dir=None):
    """Tek karelik kucuk carpma cizgileri."""
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi) if jolt_dir is None else jolt_dir + rnd.uniform(-1.0, 1.0)
        r0 = rnd.uniform(4, 10) * size
        L = rnd.uniform(18, 46) * size
        p = (C[0] + r0 * math.cos(a), C[1] + r0 * math.sin(a))
        q = (C[0] + (r0 + L) * math.cos(a), C[1] + (r0 + L) * math.sin(a))
        put(f, "front", line(p, q, rnd.uniform(2, 4.5) * size, rnd.choice(palette)))


def dust(f, x, s=0.35, n=1, spread=10, off=0):
    for _ in range(n):
        xx = x + rnd.uniform(-spread, spread)
        rot = rnd.uniform(-0.5, 0.5)
        for i, (k, tr) in enumerate(((1.0, 83), (1.4, 177), (1.8, 233))):
            put(f, "back", fx("Fig 11", xx, G - 10 * s / 0.35, s * k, rot, (157, 157, 157), tr), off + i)


def shake(f, deg, n=4, jolt=0.0):
    SHAKES.append((f, deg, n, jolt))


def smear(actor, joint, f, width=6):
    SMEARS.append((actor, joint, f, width))


# ================================================================== A: bekleses (0-14)
def section_a():
    x = 300
    kj.k(0, x=x, h=100, face=1, lean=10, chest=6, neck=-8, **kj_guard(), **kj_feet(x, 1))
    kj.k(3)
    kj.k(5, h=103, lean=8, chest=4, neck=-10)                       # nefes al
    kj.k(8, h=99, lean=11, chest=7, neck=-7)                        # nefes ver
    kj.k(11)
    kj.k(12, h=97, lean=4, neck=-16, ba=Rel(12, -30), fa=Rel(30, -40), ease="o")   # aldatmacaya irkilme
    kj.k(14, h=99, lean=9, neck=-9, ba=Rel(18, -26), fa=Rel(40, -34))

    x = 600
    jk.k(0, x=x, h=108, face=-1, lean=2, chest=4, neck=4, **jk_guard(), **jk_feet(x, -1))
    jk.k(2, h=102, lean=4)
    jk.k(4, h=108, lean=2)
    jk.k(5, x=592, h=104, lean=6, fl=Foot(548))                      # on ayak adim
    jk.k(6, x=580, h=106, bl=Foot(612))                              # arka ayak gelir
    jk.k(8, h=102, lean=4)
    jk.k(9, h=105, lean=0, chest=2, fa=Rel(40, -16))                  # aldatma hazirligi
    jk.k(10, h=104, lean=12, chest=8, fa=Rel(90, -14), fa_hint=(-0.2, 1), ease="o")   # yalanci cab
    jk.k(11, h=108, lean=3, chest=4, fa=Rel(50, -18), fa_hint=(-0.35, 1))
    jk.k(13, h=103, lean=5)
    jk.k(14, x=568, h=103, lean=5, fl=Foot(510), lift=12)              # adim adim yaklas: on ayak


# ================================================================== B: kroşe, kacis, karsi kombo (15-34)
def section_b():
    # JK yaklasir; KJ'nin buyuk kroşesinin altindan egilir; karin-karin-aparkat
    jk.k(15, x=552, h=107, lean=4, bl=Foot(578), lift=12)             # arka ayak gelir
    jk.k(16, x=528, h=103, lean=6, fl=Foot(470), lift=12)
    jk.k(17, x=504, h=107, lean=4, bl=Foot(536), lift=12)
    jk.k(18, x=502, h=98, lean=12, chest=4, neck=6, ba=Rel(16, -14), fa=Rel(30, -12))
    jk.k(19, x=506, h=70, lean=24, chest=8, neck=10, bl=Foot(540), ease="o")        # altindan egil
    jk.k(20, x=516, h=72, lean=18, chest=6, neck=6)
    jk.k(21, x=524, h=84, lean=14, chest=4, neck=2, ba=Rel(6, 4), fa=Rel(22, 0))

    # KJ: buyuk sag kros (arka kol); JK altindan egilir
    kj.k(16, h=97, lean=2, chest=-10, neck=-4, ba=Rel(16, -28), ba_hint=(0, 1), fa=Rel(56, -24), fa_hint=(0, 1))
    kj.k(17, x=306, h=95, lean=-4, chest=-14, ba=Rel(12, -26), ease="o")
    kj.k(18, x=326, h=97, lean=2, chest=-8, ba=Rel(14, -26), fa=Rel(50, -22), fl=Foot(384), ease="i")
    kj.k(19, x=344, h=98, lean=16, chest=8, neck=-2, ba=Rel(90, -12), ba_hint=(-0.4, 1),
         fa=Rel(20, -26), fa_hint=(0, 1), ease="lin")
    kj.k(20, x=352, h=95, lean=22, chest=10, neck=4, ba=Rel(88, 8), ba_hint=(-0.4, 1),
         bl=Foot(286), ease="o")
    kj.k(21, x=354, h=93, lean=22, chest=10, neck=6, ba=Rel(60, 30), ba_hint=(-0.4, 1))
    kj.k(22, x=354, h=93, lean=21, chest=9, neck=6, ba=Rel(42, 32), fa=Rel(20, -6))
    kj.k(23, x=342, h=90, lean=30, chest=10, neck=16, ba=Rel(28, 28), ba_hint=(-0.5, 1),
         fa=Rel(22, 22), ease="o")                                    # 1. karin darbesi
    kj.k(24, x=340, lean=30)
    kj.k(25, x=330, h=87, lean=34, chest=12, neck=18, fl=Foot(366), ease="o")   # 2. darbe, geri adim
    kj.k(26, x=330, h=93, lean=18, chest=6, neck=10, ease="io")        # dogrulurken aparkat gelir
    kj.k(27, x=330, h=110, lean=-12, chest=-16, neck=-46, ba=Rel(-34, -10), ba_hint=(-1, 0.3),
         fa=Rel(10, -34), fa_hint=(0, 1), ease="o3")                  # aparkat: kafa geri, kollar acilir
    kj.k(28, x=320, h=106, lean=-22, chest=-12, neck=-32, ba=Rel(-40, 4), fa=Rel(0, -30))
    kj.k(29, x=310, h=104, lean=-16, chest=-8, neck=-20, fl=Foot(350), ba=Rel(-8, -14),
         fa=Rel(26, -26))
    kj.k(30, x=300, h=100, lean=-6, chest=-2, neck=-10, bl=Foot(248), ba=Rel(10, -18), fa=Rel(30, -24))
    kj.k(31, x=300, h=98, lean=4, chest=2, neck=-2)
    kj.k(32, neck=10, lean=6)                                          # kafasini silker
    kj.k(33, neck=-8)
    kj.k(34, h=100, lean=10, chest=6, neck=-6, **kj_guard())

    # JK karsi kombo: govde konumu kurbanin govdesinden hesaplanir
    t = bp(kj, 22, "belly")
    x22 = reach_x(-1, 86, 16, 8, (t[0] + 14, t[1] + 6), ARM_REACH * 0.98)
    jk.k(22, x=x22, h=86, lean=16, chest=8, neck=2, fa=Ref("KJ", "belly", 14, 6), fa_hint=(-0.3, 1),
         fl=Foot(x22 - 30), ease="o")
    jk.k(23, x=x22 + 2, h=90, lean=12, chest=-2, fa=Rel(26, -6), ba=Rel(-6, 2))
    t = bp(kj, 24, "belly")
    x24 = reach_x(-1, 86, 18, 12, (t[0] + 14, t[1]), ARM_REACH * 0.98)
    jk.k(24, x=x24, h=86, lean=18, chest=12, ba=Ref("KJ", "belly", 14, 0), ba_hint=(-0.3, 1),
         bl=Foot(x24 + 34), ease="o")
    # aparkat: JK coker, yumruk kalca hizasinda (dirsek geride-asagida), sonra alttan yukari;
    # temasta on kol dik, ust kol one-asagi (kirik kol, duz kol degil)
    jk.k(25, x=x24 + 2, h=80, lean=22, chest=4, ba=Rel(18, -16), ba_hint=(0, 1),
         fa=Rel(16, 26), fa_hint=(-0.6, 1))
    t = bp(kj, 26, "head")
    chin = (t[0] + 12, t[1] + 20)
    x26, h26 = place_shoulder(-1, 12, -2, (chin[0] + 50, chin[1] + 12))
    jk.k(26, x=x26, h=h26, lean=12, chest=-2, neck=-8, fa=P(*chin), fa_hint=(0, 1), fa_strike=False,
         ba=Rel(20, -20), fl=Foot(x26 - 30), ease="o3")
    jk.k(27, x=x26 + 4, h=112, lean=-2, chest=-10, fa=Rel(30, -84), fa_hint=(0.3, 1))
    jk.k(28, h=108, lean=2, chest=2, fa=Rel(42, -30), fa_hint=(-0.35, 1), ba=Rel(22, -22))
    xb = x26 + 36
    jk.k(30, x=xb, h=102, arc=12, lean=4, bl=Foot(xb + 34), fl=Foot(xb - 28))   # geri sekme
    jk.k(31, h=108)
    jk.k(32, h=103, lean=5)
    jk.k(33, h=107, fa=Rel(66, -42), fa_hint=(0, 1), neck=8)               # el sallayarak cagir
    jk.k(34, h=104, fa=Rel(50, -18), fa_hint=(-0.35, 1), neck=4)

    # efektler: kucuk
    smear(kj, "bfist", 19, 7)
    smear(kj, "bfist", 20, 6)
    smear(jk, "ffist", 26, 6)
    for f, who in ((22, "ffist"), (24, "bfist")):
        spark(f, jk.point_at(who, f, CAST), 4, 0.7)
    spark(26, jk.point_at("ffist", 26, CAST), 6, 1.0, ((70, 70, 70), PURPLE))
    shake(26, 1.6, 4, -10)
    shake(22, 0.6, 2)
    shake(24, 0.7, 2)
    ORDER.update({f: "JK" for f in range(19, 30)})


def meet(f, a, b, ka, kb, gap=9.0, dy=-6.0):
    """Iki karakterin yumruklarinin carpisacagi nokta (omuzlarin ortasi); a'ya ve b'ye hedef."""
    sa = body_points(**{k: ka[k] for k in ("x", "h", "face", "lean", "chest")}, neck=0)["chest"]
    sb = body_points(**{k: kb[k] for k in ("x", "h", "face", "lean", "chest")}, neck=0)["chest"]
    m = ((sa[0] + sb[0]) / 2, (sa[1] + sb[1]) / 2 + dy)
    return m, P(m[0] - ka["face"] * gap, m[1]), P(m[0] - kb["face"] * gap, m[1])


# ================================================================== C: tekme, blok, ilk yumruk yumruga (35-52)
def section_c():
    # JK: sekerek on itme tekmesi
    jk.k(35, x=494, h=108, lean=-4, bl=Foot(506), ease="o")          # arka ayak one gelir
    jk.k(36, x=486, h=112, lean=-10, chest=-4, fl=Rel(30, 62), fl_hint=(1, -0.6),
         ba=Rel(20, -24), fa=Rel(30, -12))                            # diz yukari
    t = bp(kj, 37, "chest")
    tgt = (t[0] + 40, t[1] + 34)
    x37 = reach_x(-1, 112, -22, -6, tgt, LEG_REACH * 0.97, root="hip")
    jk.k(37, x=x37, h=112, lean=-22, chest=-6, neck=6, fl=P(*tgt), fl_hint=(1, -0.3),
         ba=Rel(-24, 18), ba_hint=(-1, 0.5), fa=Rel(36, -34), ease="o3")
    jk.k(38, x=x37 + 4, h=112, lean=-20)
    jk.k(39, x=x37 + 10, h=110, lean=-8, chest=0, fl=Rel(30, 60), fl_hint=(1, -0.6),
         ba=Rel(20, -24), fa=Rel(40, -16))
    xl = x37 + 14
    jk.k(40, x=xl, h=104, lean=2, fl=Foot(xl - 30), **{k: v for k, v in jk_guard().items()})
    jk.k(41, h=108, lean=4)
    jk.k(43, x=xl + 24, h=104, arc=10, bl=Foot(xl + 58), fl=Foot(xl - 6))   # geri sekme
    jk.k(44, h=108)

    # KJ: blok, kayma, sinirli adim
    kj.k(35, h=98, lean=8, neck=-10, ba=Rel(30, -18), fa=Rel(40, -14))
    kj.k(36, h=96, lean=4, chest=4, neck=-14, ba=Rel(34, -36), ba_hint=(-0.2, 1),
         fa=Rel(46, -22), fa_hint=(-0.2, 1), ease="o")                 # kollar capraz
    kj.k(37, h=96)
    kj.k(38, x=286, lean=-4, chest=0, neck=-8, bl=Foot(234), fl=Foot(336), slide=True, ease="o")
    kj.k(39, x=270, lean=2, bl=Foot(218), fl=Foot(320), slide=True)
    kj.k(40, x=262, h=97, lean=10, chest=4, neck=-10, bl=Foot(210), fl=Foot(312), slide=True, ease="o")
    kj.k(41, h=98, neck=-6)
    kj.k(42, lean=14, chest=6, ba=Rel(20, -8), fa=Rel(30, -6), ease="o")   # kollari indirir
    kj.k(43, h=96, lean=16, neck=-12)
    # carpisma noktasi M: iki kalca buradan geriye hesaplanir (kollar acik bulussun)
    M = (398.0, G - 172.0)
    R = ARM_REACH * 0.9
    xk = reach_x(1, 96, 16, 8, (M[0] - 9, M[1]), R)
    xj46 = reach_x(-1, 100, 14, 8, (M[0] + 9, M[1]), R)
    kj.k(44, x=xk - 10, h=100, fl=Foot(xk + 40), lift=30, lean=12, **kj_guard())   # agir adim
    kj.k(45, x=xk - 14, h=98, bl=Foot(xk - 62), lean=12, chest=-4, ba=Rel(12, -26), ba_hint=(0, 1))   # arka kol geri
    dust(38, 336, 0.3)
    dust(38, 234, 0.25)
    dust(40, 312, 0.25)
    spark(37, (bp(kj, 37, "chest")[0] + 40, bp(kj, 37, "chest")[1] + 34), 4, 0.8)
    shake(37, 1.0, 3)

    # ilk yumruk yumruga
    jk.k(45, x=xj46 + 14, h=104, lean=4, fa=Rel(24, -18), fl=Foot(xj46 - 8), bl=Foot(xj46 + 50),
         ease="o")
    m = M
    kj.k(46, x=xk, h=96, lean=16, chest=8, neck=-4, ba=P(M[0] - 9, M[1]), ba_hint=(-0.3, 1),
         fl=Foot(xk + 50), fa=Rel(22, -24), ease="o3")
    jk.k(46, x=xj46, h=100, lean=14, chest=8, neck=-2, fa=P(M[0] + 9, M[1]), fa_hint=(-0.3, 1),
         fl=Foot(xj46 - 36), ba=Rel(16, -26), ease="o3")
    kj.k(47, x=xk + 1)                                               # vurus duraklamasi (titrer)
    jk.k(47, x=xj46 - 1)
    kj.k(48, x=xk - 2, lean=16, neck=-12, ba=Rel(54, -26), ease="o")
    jk.k(48, x=xj46 + 16, lean=-14, chest=-12, neck=-16, fa=Rel(-18, -50), fa_hint=(-1, 0.3),
         bl=Foot(xj46 + 66), fl=Foot(xj46 - 20), slide=True, ease="io")
    kj.k(49, x=xk + 2, lean=20, neck=-2, ba=Rel(62, -30))
    jk.k(49, x=xj46 + 34, lean=-8, chest=-4, neck=-8, bl=Foot(xj46 + 84), fl=Foot(xj46 - 2), slide=True)
    kj.k(50, lean=14, ba=Rel(18, -26), neck=-6)
    jk.k(50, x=xj46 + 42, lean=0, chest=2, bl=Foot(xj46 + 92), fl=Foot(xj46 + 6), slide=True, ease="o")
    jk.k(51, h=104, fa=Rel(34, 12), fa_hint=(-1, 0.3), neck=6)       # elini silkeler
    kj.k(51, h=100, lean=10)
    jk.k(52, h=106, fa=Rel(30, 0))
    kj.k(52, lean=12)
    spark(46, m, 8, 1.1, ((70, 70, 70), RED, PURPLE))
    for i, (k, tr) in enumerate(((1.0, 83), (1.4, 177), (1.8, 233))):
        put(46, "front", fx("Fig 11", m[0], m[1] - 6, 0.28 * k, 0.3, (120, 120, 120), tr), i)
    shake(46, 1.8, 5, -10)
    dust(48, xj46 + 40, 0.25)
    dust(49, xj46 + 70, 0.3)
    smear(kj, "bfist", 46, 7)
    smear(jk, "ffist", 46, 6)
    smear(jk, "ffoot", 37, 7)
    ORDER.update({f: "JK" for f in range(35, 41)})


# ================================================================== D: cab, tutma, diz, kacis (53-70)
def section_d():
    xk = kj.body_state(52)["x"]
    xj = jk.body_state(52)["x"]
    # 53-54: KJ iki adimla yaklasir (once on ayak, sonra arka ayak); JK de bir adim gelir
    kj.k(53, x=xk + 22, h=96, lean=13, fl=Foot(xk + 92), lift=14)
    jk.k(53, x=xj - 14, h=104, fl=Foot(xj - 60), lift=12)
    kj.k(54, x=xk + 44, h=99, lean=12, bl=Foot(xk - 2), lift=12, ease="io")
    jk.k(54, x=xj - 34, h=106, bl=Foot(xj + 4), lift=12, fa=Rel(50, -18), fa_hint=(-0.35, 1), neck=2)
    # 55: KJ on el cab (on ayak kisa kayar); JK arka eliyle yukaridan savusturur, kafayi geri ceker
    t = bp(jk, 55, "head")
    jab = (t[0] - 26, t[1] + 4)                   # JK sola bakar: yuzunun onu -x
    x55 = min(max(reach_x(1, 100, 14, 6, jab, ARM_REACH * 0.97), xk + 44), xk + 92)
    kj.k(55, x=x55, h=100, lean=14, chest=6, neck=-6, fa=P(*jab), fa_hint=(0, 1),
         fl=Foot(x55 + 40), lift=8, ease="o3")
    jk.k(55, lean=-6, neck=-16, ba=P(jab[0] - 4, jab[1] - 14), ba_hint=(-0.2, 1), ease="o")
    # 56: KJ'nin kolu asagi itilir; JK yuklenir
    kj.k(56, x=x55 - 8, lean=10, fa=Rel(60, 30), fa_hint=(-0.2, 1), neck=-4)
    jk.k(56, lean=8, chest=4, neck=0, ba=Rel(30, 6), fa=Rel(10, -16))
    # 57: JK duz yumruk; KJ arka eliyle bilegini yakalar (yumruk yuzunden 40 px once durur)
    t = bp(kj, 57, "head")
    grab = (t[0] + 42, t[1] + 6)
    x57 = max(reach_x(-1, 104, 14, 6, grab, ARM_REACH * 0.94), x55 + 140)
    jk.k(57, x=x57, h=104, lean=14, chest=6, fa=P(*grab), fa_hint=(-0.3, 1), ba=Rel(20, -24),
         fl=Foot(x57 - 36), lift=10, ease="o3")
    kj.k(57, x=x55 - 10, lean=4, neck=-12, ba=P(grab[0] + 2, grab[1]), ba_hint=(-0.2, 1),
         fa=Rel(30, -10), ease="o")
    kj.k(58, neck=-6, lean=3)                                        # tutus: bakisma
    jk.k(58, neck=-8, lean=16)
    # 59: KJ geriye yaslanip ceker; JK one sendeler, govdesi egilir
    kx = x55 - 22
    q = (kx + 46, G - 112)
    kj.k(59, x=kx, h=100, lean=-14, chest=-6, neck=2, ba=P(*q), ba_hint=(-1, 0.4), fa=Rel(36, -14),
         fl=Foot(kx + 26), lift=10, ease="o")                       # cekerken on ayak geri adim
    jx59 = kx + 150
    jk.k(59, x=jx59, h=94, lean=40, chest=10, neck=14, fa=P(q[0] + 4, q[1]), fa_hint=(0.3, 1),
         fl=Foot(jx59 - 50), lift=10, ease="o")
    # 60: diz: KJ arkaya yaslanir, arka dizi yuksek ve onde; JK'nin karni diz ucunda katlanir
    lean_k = -22
    hip_k = (kx - 4, G - 106)
    thigh = -18                                    # uyluk acisi (one bakan uzay; - = yukari)
    knee = (hip_k[0] + 60 * math.cos(math.radians(thigh)), hip_k[1] + 60 * math.sin(math.radians(thigh)))
    lean_j = 58
    bo = body_points(0, 0, -1, lean_j, 12, 0)["belly"]
    jx, jy = knee[0] + 10 - bo[0], knee[1] - (bo[1] - G)
    jh = G - jy
    kj.k(60, x=hip_k[0], h=106, lean=lean_k, chest=-6, neck=10, bl=(thigh, 125), bl_hint=(1, -0.4),
         fl=Foot(hip_k[0] + 14),
         ba=P(q[0] - 10, q[1] + 14), fa=Rel(44, -20), ease="o3")
    jk.k(60, x=jx, h=jh, lean=lean_j, chest=12, neck=30, fa=P(q[0] - 6, q[1] + 14),
         ba=Rel(30, 30), ba_hint=(-1, 0.3), bl=Tr(52, 50), fl=Tr(24, 76), ease="o3")
    kj.k(61, lean=lean_k - 2, bl=(thigh + 8, 118))
    jk.k(61, x=jx + 4, h=jh + 6, lean=lean_j + 6, chest=14, neck=36, bl=Tr(58, 40), fl=Tr(34, 62))
    # 62: KJ birakir, dizini indirir; JK yere iner, karnini tutar
    kj.k(62, x=kx - 6, h=100, lean=-2, chest=0, neck=-4, bl=Foot(kx - 56), ba=Rel(20, -10), fa=Rel(36, -18))
    jx62 = jx + 22
    jk.k(62, x=jx62, h=88, lean=46, chest=12, neck=18, bl=Foot(jx62 + 38), fl=Foot(jx62 - 22),
         fa=Rel(22, 40), fa_hint=(-1, 0.3), ease="i")
    # 63-64: KJ iki eli tepede (cekic); JK once karnini tutar, sonra yukari bakar
    # eller birlesik basin ustunde ve biraz geride, dirsekler one-yukari (kol dimdik degil)
    kj.k(63, h=106, lean=-12, chest=-6, neck=-10, ba=Rel(-12, -64), ba_hint=(1, -0.2), fa=Rel(-4, -68),
         fa_hint=(1, -0.2), ease="o")
    jk.k(63, h=86, lean=48, neck=20, ba=Rel(26, 36))
    kj.k(64, h=107, lean=-15, chest=-8, ba=Rel(-14, -68), ba_hint=(1, -0.2), fa=Rel(-6, -72), fa_hint=(1, -0.2))
    jk.k(64, h=96, lean=30, neck=-10, ba=Rel(12, -22), ba_hint=(-0.3, 1), fa=Rel(20, -10))
    # 65: JK dogrulurken arka el ile yuze; KJ'nin kollari havada, yuzu acik
    kj.k(65, h=105, lean=-8, chest=-4, neck=-6, ba=Rel(-8, -64), ba_hint=(1, -0.2), fa=Rel(0, -68),
         fa_hint=(1, -0.2))
    t = bp(kj, 65, "head")
    face = (t[0] + 22, t[1] + 2)
    x65 = max(reach_x(-1, 112, 12, 6, face, ARM_REACH * 0.95), kx + 120)
    jk.k(65, x=x65, h=112, lean=12, chest=6, neck=-4, ba=P(*face), ba_hint=(-0.3, 1),
         fa=Rel(24, -20), bl=Foot(x65 + 40), fl=Foot(x65 - 30), ease="o3")
    # 66+: KJ kafasi geri, sendeler, agzini siler
    kj.k(66, x=kx - 18, h=108, lean=-18, chest=-14, neck=-46, ba=Rel(-34, -40), ba_hint=(-0.3, 1),
         fa=Rel(-10, -54), fa_hint=(0.3, 1), ease="o3")
    jk.k(66, x=x65 + 4, h=110, lean=12, ba=Rel(60, -24))
    kj.k(67, x=kx - 32, h=103, lean=-20, chest=-10, neck=-28, bl=Foot(kx - 84), lift=12, ba=Rel(-16, -10),
         fa=Rel(10, -40))
    jk.k(67, x=x65 + 8, h=106, lean=4, chest=2, neck=0, ba=Rel(22, -22))
    kj.k(68, x=kx - 44, h=100, lean=-8, chest=-4, neck=-12, fl=Foot(kx - 8), lift=12, fa=Rel(18, -22),
         fa_hint=(0, 1))                                              # agzini siler
    jk.k(68, x=x65 + 34, h=104, arc=10, bl=Foot(x65 + 68), fl=Foot(x65 + 6), **jk_guard())
    kj.k(69, lean=0, neck=-6, fa=Rel(64, -8))
    jk.k(69, h=108)
    kj.k(70, h=100, lean=10, chest=6, neck=-8, **kj_guard())
    jk.k(70, h=103, lean=6)

    smear(kj, "ffist", 55, 6)
    smear(jk, "ffist", 57, 6)
    smear(jk, "bfist", 65, 6)
    spark(60, knee, 6, 1.0, ((70, 70, 70), RED))
    shake(60, 1.8, 4, -12)
    spark(65, face, 6, 1.0, ((70, 70, 70), PURPLE))
    shake(65, 1.6, 4, -10)
    ORDER.update({f: "KJ" for f in range(53, 63)})
    ORDER.update({f: "JK" for f in range(63, 68)})


# ================================================================== E: kombo, firlatma, yere carpma, kip-up (71-90)
def section_e():
    xk = kj.body_state(70)["x"]
    xj = jk.body_state(70)["x"]
    # 71: JK kayarak girer
    jk.k(71, x=xj - 26, h=100, lean=20, chest=6, fl=Foot(xj - 64), ease="o")
    # 72: cab
    t = bp(kj, 72, "head")
    x72 = max(reach_x(-1, 104, 14, 6, (t[0] + 22, t[1]), ARM_REACH * 0.95), xk + 150)
    jk.k(72, x=x72, h=104, lean=14, chest=6, neck=-2, fa=Ref("KJ", "head", 22, 0), fa_hint=(-0.3, 1),
         bl=Foot(x72 + 36), ease="o3")
    kj.k(72, neck=-8)
    # 73: KJ kafasi geri; JK cabi toplar, krosu yukler
    kj.k(73, x=xk - 4, lean=2, chest=2, neck=-26, ease="o")
    jk.k(73, lean=12, chest=-6, fa=Rel(30, -18), ba=Rel(14, -24), ba_hint=(0, 1))
    # 74: kros
    t = bp(kj, 74, "head")
    x74 = max(reach_x(-1, 102, 16, 8, (t[0] + 22, t[1] + 2), ARM_REACH * 0.96), xk + 146)
    jk.k(74, x=x74, h=102, lean=16, chest=8, neck=-2, ba=Ref("KJ", "head", 22, 2), ba_hint=(-0.3, 1),
         fl=Foot(x74 - 34), ease="o3")
    kj.k(74, neck=-20, lean=0)
    # 75: KJ sersemler
    kj.k(75, x=xk - 14, h=98, lean=-14, chest=-8, neck=-30, ba=Rel(14, 18), ba_hint=(-0.5, 1),
         fa=Rel(34, 12), fa_hint=(-0.5, 1), fl=Foot(xk + 22), ease="o")
    xk75 = xk - 14
    # 76: JK yakasina yapisir
    kj.k(76, x=xk75 - 2, lean=-8, neck=-20)
    c = bp(kj, 76, "chest")
    jk.k(76, x=xk75 + 104, h=100, lean=14, chest=6, neck=0, ba=P(c[0] + 14, c[1] + 4), fa=P(c[0] + 18, c[1] + 14),
         fl=Foot(xk75 + 70), bl=Foot(xk75 + 134), ease="o")
    # 77: JK doner (sirti KJ'ye), alttan girer; KJ one cekilir
    jx = xk75 + 46
    kj.k(77, x=xk75 + 8, h=104, lean=34, chest=10, neck=10, ba=Rel(64, 26), fa=Rel(70, 34))
    c = bp(kj, 77, "chest")
    jk.k(77, x=jx, h=86, face=1, lean=30, chest=10, neck=10, ba=P(c[0] + 8, c[1] + 2), fa=P(c[0] + 16, c[1] + 8),
         bl=Foot(jx - 30), fl=Foot(jx + 28), ease="o")
    # 78: kaldirir; KJ sirtinin ustunden gecer
    kj.k(78, x=jx + 14, h=190, lean=112, chest=8, neck=14, ba=Tr(-80, -40), fa=Tr(30, 40),
         bl=Tr(64, 56), fl=Tr(96, 26), ease="lin")                    # bacaklar bukuk, kol savrulur
    c = bp(kj, 78, "chest")
    jk.k(78, h=100, lean=70, chest=10, neck=0, ba=P(c[0] - 4, c[1] + 6), fa=P(c[0] + 4, c[1] + 10), ease="o")
    kj.k(79, x=jx + 88, h=150, lean=196, chest=8, neck=16, ba=Tr(-120, 20), fa=Tr(-30, 60),
         bl=Tr(58, 64), fl=Tr(92, 30), ease="lin")
    c = bp(kj, 79, "chest")
    jk.k(79, h=98, lean=88, chest=14, neck=8, ba=P(c[0] - 6, c[1] + 4), fa=P(c[0] + 4, c[1] + 6))
    # 80: yere carpar (sirt ustu)
    kl = jx + 184
    kj.k(80, x=kl, h=13, lean=270, chest=0, neck=16, ba=(196, -6), fa=(174, 8), bl=(-14, 22), fl=(-24, 30),
         ease="i")
    jk.k(80, h=96, lean=96, chest=10, neck=10, ba=Rel(40, 40), fa=Rel(56, 40))
    # 81-82: sekme, oturma
    kj.k(81, h=26, lean=262, neck=10, ba=(214, -20), fa=(190, -10), bl=(-26, 22), fl=(-34, 28), ease="o")
    jk.k(81, h=104, lean=36, chest=4, neck=0, ba=Rel(30, -10), fa=Rel(46, -4))
    kj.k(82, h=13, lean=270, neck=18, ba=(198, -4), fa=(178, 6), bl=(0, 2), fl=(-6, 8), ease="i")
    jk.k(82, h=106, lean=6, chest=4, neck=4, **jk_guard())
    # 83: KJ dizlerini karnina ceker (kip-up baslar); JK ezmek icin dizini kaldirir
    kj.k(83, h=16, lean=264, neck=32, ba=(150, 10), fa=(140, 20), bl=(-120, 150), fl=(-112, 140))
    head83 = bp(kj, 83, "head")
    jk.k(83, x=jx + 40, h=110, bl=Foot(jx + 10), lean=-6, chest=-2, neck=12, fl=Rel(28, 56), fl_hint=(1, -0.6),
         ba=Rel(10, -20), fa=Rel(40, -24))
    # 84: KJ omuzlarina yuvarlanir, kalca yukari
    kj.k(84, x=kl - 14, h=54, lean=236, neck=62, ba=(130, 30), fa=(124, 40), bl=(-168, 30), fl=(-160, 22),
         ease="o")
    jk.k(84, x=jx + 58, h=114, lean=-10, fl=Rel(26, 46), neck=16)
    # 85: KJ firlar (bacaklar yukari-ileri); JK'nin ayagi bos yere iner
    kj.k(85, x=kl + 26, h=84, lean=296, neck=10, ba=(150, 20), fa=(140, 30), bl=(-58, 14), fl=(-46, 6),
         ease="o3")
    jk.k(85, x=head83[0] - 22, h=100, lean=14, chest=6, neck=22, fl=Foot(head83[0] + 6), fl_hint=(1, 0.1),
         ease="i")
    # 86-88: havada donup comelerek iner
    kj.k(86, x=kl + 56, h=112, lean=330, neck=-4, ba=Tr(-10, -30), fa=Tr(10, -20), bl=(60, 70), fl=(40, 80))
    jk.k(86, h=104, lean=6, neck=-6)
    xl = kl + 74
    kj.k(87, x=xl, h=78, lean=376, chest=6, neck=-4, bl=Foot(xl - 34), fl=Foot(xl + 34),
         ba=Rel(-30, 10), fa=Rel(50, 0), fa_hint=(-0.3, 1), ease="i")
    jk.k(87, h=106, lean=2, neck=-2)
    kj.k(88, h=96, lean=368, chest=4, neck=-8, **kj_guard())
    jk.k(88, x=head83[0] - 34, h=108, bl=Foot(head83[0] - 66), **jk_guard())
    # 89: KJ arkasini doner (JK solda)
    kj.k(89, face=-1, lean=8, chest=6, neck=-8, bl=Foot(xl + 34), fl=Foot(xl - 34), ease="step",
         **kj_guard())
    jk.k(89, h=104)
    kj.k(90, h=99)
    jk.k(90, h=107)

    smear(jk, "ffist", 72, 5)
    smear(jk, "bfist", 74, 6)
    spark(72, jk.point_at("ffist", 72, CAST), 4, 0.7)
    spark(74, jk.point_at("bfist", 74, CAST), 5, 0.9)
    shake(74, 1.0, 3)
    # yere carpma
    shake(80, 2.4, 6, -18)
    for dx in (-70, -20, 30):
        dust(80, kl + dx, 0.32)
    dust(85, head83[0] + 6, 0.35, 2, 14)
    shake(85, 1.0, 3, -6)
    dust(87, xl - 34, 0.28)
    dust(87, xl + 34, 0.28)
    ORDER.update({f: "JK" for f in range(71, 80)})
    ORDER.update({f: "KJ" for f in range(80, 91)})


# ================================================================== F: yakalama, aparkat, ters takla, yumruk yumruga 2 (91-125)
LO = -360          # JK takladan sonra: egim degerleri 360 kaydirilir (ara deger dogru donsun)


def section_f():
    xk = kj.body_state(90)["x"]
    xj = jk.body_state(90)["x"]
    # 91-92: JK hizla yaklasir
    jk.k(91, x=xj + 26, h=104, lean=12, fl=Foot(xj + 76), ease="o")
    jk.k(92, x=xj + 44, h=102, lean=14, bl=Foot(xj + 12), fa=Rel(22, -16), neck=2)
    kj.k(91, h=100, lean=6, neck=-6)
    kj.k(92, h=98, lean=4, neck=-10)
    # 93: JK duz yumruk; KJ on eliyle yakalar
    t = bp(kj, 93, "head")
    catch = (t[0] - 30, t[1] + 6)
    x93 = min(reach_x(1, 104, 14, 6, catch, ARM_REACH * 0.95), xk - 140)
    jk.k(93, x=x93, h=104, lean=14, chest=6, neck=0, fa=P(*catch), fa_hint=(-0.3, 1), ba=Rel(18, -24),
         fl=Foot(x93 + 36), ease="o3")
    kj.k(93, lean=6, chest=4, neck=-12, fa=P(catch[0] + 3, catch[1]), fa_hint=(-0.3, 1), ease="o3")
    kj.k(94, neck=-14, lean=7)                                       # tutus: bakisma
    jk.k(94, neck=-6, lean=19)
    # 95: KJ bilegi asagi burar; JK one egilir
    q = (xk - 54, G - 112)
    x95 = q[0] - 96
    kj.k(95, h=96, lean=14, chest=6, neck=-6, fa=P(q[0] + 3, q[1]), fa_hold=True, fa_hint=(-0.3, 1), ease="o")
    jk.k(95, x=x95, h=94, lean=46, chest=10, neck=14, fa=P(*q), fa_hold=True, fa_hint=(0.3, 1),
         fl=Foot(x95 + 44), ba=Rel(30, 10), ease="o")
    # 96-98: buyuk aparkat hazirligi (yavas)
    kj.k(96, h=90, lean=18, chest=8, neck=-4, ba=Rel(-14, 64), ba_hint=(-1, 0.2))
    jk.k(96, x=x95 + 2, h=92, lean=48, neck=10, ba=P(q[0] - 12, q[1] + 4), ba_hint=(0, 1))
    kj.k(97, h=86, lean=20, chest=10, ba=Rel(-24, 62))
    jk.k(97, lean=46, neck=0)
    kj.k(98, x=xk + 1, h=84, lean=21, ba=Rel(-26, 60))
    jk.k(98, lean=44, neck=-10)                                       # yukari bakar: gordu
    # 99: APARKAT
    # JK dogrulmaya calisirken KJ asagidan girer: omuz JK'nin cenesinin altinda, on kol dik,
    # yumruk yukari (asagi dogru duz kol degil); 100'de KJ bacaklariyla patlar, kol tepeye uzar
    jk.k(99, h=98, lean=28, chest=4, neck=-18, ease="lin")
    t = bp(jk, 99, "head")
    chin = (t[0] + 14, t[1] + 22)
    x99, h99 = place_shoulder(-1, 8, 0, (chin[0] + 48, chin[1] + 14))
    kj.k(99, x=x99, h=h99, lean=8, chest=0, neck=-14, ba=P(*chin), ba_hint=(0, 1), ba_strike=False,
         fa=Rel(22, -24), fa_hint=(0, 1), ease="o3")
    # 100-106: JK firlar, geriye takla atar
    x = x95 + 2
    path = [(100, -26, 150, -40), (101, -26, 196, -95), (102, -26, 222, -150), (103, -26, 230, -205),
            (104, -26, 214, -255), (105, -26, 178, -300), (106, -24, 128, -335)]
    for f, dx, h, lean in path:
        x += dx
        tuck = 101 <= f <= 104
        kw = dict(x=x, h=h, lean=lean, chest=0, neck=-40 if f == 100 else -6, ease="lin")
        if f == 100:
            kw.update(ba=Tr(-120, -10), fa=Tr(-70, 20), bl=Tr(110, 10), fl=Tr(96, 20))
        elif tuck:
            kw.update(ba=Tr(-30, -60), fa=Tr(-10, -70), bl=Tr(-30, 140), fl=Tr(-20, 130), neck=10)
        else:
            kw.update(ba=Tr(-120, 10), fa=Tr(-80, 20), bl=Tr(70, 30), fl=Tr(56, 40), neck=-4)
        jk.k(f, **kw)
    kj.k(100, h=122, lean=-8, chest=-12, neck=-14, ba=Rel(18, -92), ba_hint=(-0.5, 1))
    kj.k(102, h=106, lean=0, chest=-2, neck=-8, ba=Rel(30, -40))
    kj.k(104, h=100, lean=8, chest=4, neck=-6, **kj_guard())
    kj.k(105, ba=Rel(34, -4))                                          # elini silkeler
    kj.k(106, ba=Rel(30, -14))
    kj.k(107, ba=Rel(18, -26))
    # 107: JK comelerek iner, eli yerde, geriye kayar
    xl = x - 20
    jk.k(107, x=xl, h=80, lean=LO + 18, chest=6, neck=-6, bl=Foot(xl - 36), fl=Foot(xl + 30),
         fa=P(xl + 62, G - 4), fa_hint=(-0.3, 1), ba=Rel(-30, 10), ba_hint=(-1, 0.3), ease="i")
    jk.k(108, x=xl - 22, h=78, lean=LO + 20, bl=Foot(xl - 58), fl=Foot(xl + 8), fa=P(xl + 40, G - 4),
         slide=True, ease="o")
    jk.k(110, x=xl - 36, h=80, bl=Foot(xl - 72), fl=Foot(xl - 6), fa=P(xl + 26, G - 4), slide=True, ease="o")
    xs = xl - 36
    jk.k(112, h=96, lean=LO + 8, neck=-2, fa=Rel(30, -10), ba=Rel(22, -22), ease="io")
    jk.k(113, h=104, lean=LO + 4, fa=Rel(16, -22), fa_hint=(0, 1))     # agzini siler
    jk.k(114, fa=Rel(60, -6))
    jk.k(115, h=106, lean=LO + 6, neck=-6, **jk_guard())
    kj.k(110, h=98, lean=10, neck=-8)
    kj.k(113, h=101, lean=9)
    kj.k(115, h=99, lean=11, neck=-10)
    for f in (107, 108, 109):
        dust(f, xl - 30 - (f - 107) * 14, 0.3)
    # 116-119: ikisi birden kosar
    M = ((xs + xk) / 2 + 10, G - 170.0)
    R = ARM_REACH * 0.9
    kx = reach_x(-1, 96, 16, 8, (M[0] + 9, M[1]), R)
    jx = reach_x(1, 100, 14, 8, (M[0] - 9, M[1]), R)
    # atilma: comel (agirlik arka ayakta, arka kol geride) -> it -> buyuk adim -> vurus
    jb, jf = jk.point_at("bfoot", 115, CAST)[0], jk.point_at("ffoot", 115, CAST)[0]
    jk.k(117, x=xs - 6, h=94, lean=LO + 10, chest=4, neck=-8, ba=Rel(-26, -14), ba_hint=(-1, 0.3),
         fa=Rel(44, -28), ease="io")                                   # comel, yuklen
    jk.k(118, x=xs + 18, h=100, lean=LO + 22, fl=P(jf + 18, G - 20), fl_hint=(1, 0.1), ease="i")
    jk.k(119, x=(xs + jx) / 2 + 10, h=96, lean=LO + 24, fl=Foot(jx + 40), ease="lin")
    kb, kf = kj.point_at("bfoot", 115, CAST)[0], kj.point_at("ffoot", 115, CAST)[0]
    kj.k(116, x=xk + 8, h=95, lean=6, chest=4, neck=-12, ba=Rel(-30, -12), ba_hint=(-1, 0.3), ease="io")
    kj.k(117, x=xk + 10, h=93, lean=4)                                 # bakisma, bekler
    kj.k(118, x=xk - 18, h=99, lean=20, fl=P(kf - 20, G - 22), fl_hint=(1, 0.1), ease="i")
    kj.k(119, x=(xk + kx) / 2 - 6, h=95, lean=24, fl=Foot(kx - 52), ease="lin")
    SLOW.update({117: 2, 118: 2, 119: 2})
    # 120: YUMRUK YUMRUGA 2
    kj.k(120, x=kx, h=96, lean=16, chest=8, neck=-6, ba=P(M[0] + 9, M[1]), ba_hint=(-0.3, 1),
         fl=Foot(kx - 52), bl=Foot(kx + 54), lift=16, fa=Rel(20, -24), ease="o3")
    jk.k(120, x=jx, h=100, lean=LO + 14, chest=8, neck=-4, fa=P(M[0] - 9, M[1]), fa_hint=(-0.3, 1),
         fl=Foot(jx + 40), bl=Foot(jx - 34), lift=16, ba=Rel(16, -26), ease="o3")
    kj.k(121, x=kx - 1)
    jk.k(121, x=jx + 1)
    kj.k(122, x=kx + 1)
    jk.k(122, x=jx - 1)
    # 123: KJ'nin gucu basar: JK'nin kolu savrulur, kayar
    kj.k(123, x=kx - 14, lean=30, chest=12, neck=-2, ba=Rel(84, -20), ba_hint=(-0.3, 1), ease="o")
    jk.k(123, x=jx - 22, lean=LO - 18, chest=-12, neck=-18, fa=Rel(-20, -52), fa_hint=(-1, 0.3),
         ba=Rel(30, 4), bl=Foot(jx - 56), fl=Foot(jx + 18), slide=True, ease="io")
    jk.k(124, x=jx - 46, lean=LO - 10, chest=-6, neck=-10, bl=Foot(jx - 80), fl=Foot(jx - 6), slide=True)
    jk.k(125, x=jx - 56, lean=LO - 4, neck=-8, bl=Foot(jx - 90), fl=Foot(jx - 16), slide=True, ease="o")
    kj.k(124, x=kx - 18, lean=22, ba=Rel(50, -24))
    kj.k(125, lean=16, neck=-6, **kj_guard())

    smear(kj, "bfist", 99, 8)
    spark(99, chin, 7, 1.2, ((70, 70, 70), RED))
    shake(99, 2.4, 5, -18)
    smear(kj, "bfist", 120, 7)
    smear(jk, "ffist", 120, 6)
    spark(120, M, 10, 1.3, ((70, 70, 70), RED, PURPLE))
    for i, (k, tr) in enumerate(((1.0, 83), (1.4, 177), (1.8, 233))):
        put(120, "front", fx("Fig 11", M[0], M[1] - 6, 0.34 * k, 0.5, (120, 120, 120), tr), i + 2)
    IMPACT[121] = (1, WHITE)
    shake(120, 2.4, 6, -14)
    dust(123, jx - 40, 0.3)
    dust(124, jx - 70, 0.3)
    ORDER.update({f: "KJ" for f in range(93, 100)})
    ORDER.update({f: "JK" for f in range(100, 108)})


# ================================================================== G: KJ bitirir (126-150)
def section_g():
    xk = kj.body_state(125)["x"]
    xj = jk.body_state(125)["x"]
    # JK uyusan kolunu silkeler, sersem one adim atar; KJ iki adimda ustune gelir
    jk.k(126, h=102, lean=LO + 2, neck=4, fa=Rel(30, 22), fa_hint=(-1, 0.3), ba=Rel(22, -18))
    jk.k(127, x=xj + 18, h=104, fl=Foot(xj + 58), fa=Rel(38, 8), neck=-2)
    J, _ = kj.joints_at(125, CAST)
    kbf, kff = J[11][0], J[12][0]
    kj.k(126, x=xk - 32, h=97, lean=18, chest=8, neck=-8, fl=Foot(kff - 62), lift=14, **kj_guard())
    kj.k(127, x=xk - 66, h=99, lean=20, bl=Foot(kbf - 62), lift=14, ease="io")
    SLOW.update({125: 2, 126: 2})
    # 128: on el kroşe
    t = bp(jk, 128, "head")
    hk = (t[0] + 22, t[1] - 4)
    x128 = max(reach_x(-1, 100, 14, 8, hk, ARM_REACH * 0.8), xj + 140)
    kj.k(128, x=x128, h=100, lean=14, chest=8, neck=-6, fa=P(*hk), fa_hint=(0.3, -1), fl=Foot(x128 - 50),
         ba=Rel(16, -26), ease="o3")
    jk.k(128, h=104)
    # 129-130: JK'nin kafasi savrulur, kollar duser
    jx = xj + 18
    jk.k(129, x=jx - 12, h=100, lean=LO - 14, chest=-10, neck=-38, ba=(96, -20), fa=(70, 10), ease="o3")
    jk.k(130, x=jx - 18, h=95, lean=LO - 6, chest=-4, neck=-16, ba=(92, -8), fa=(84, 4), bl=Foot(jx - 58))
    kj.k(129, x=x128 + 6, lean=14, chest=6, fa=Rel(56, -20), fa_hint=(-0.3, 1))
    # 130-133: son vurus icin buyuk hazirlik; JK sallanir
    kj.k(130, x=x128 + 10, h=96, lean=2, chest=-8, neck=-8, ba=Rel(16, -28), ba_hint=(0, 1),
         fa=Rel(58, -26), fa_hint=(0, 1), ease="o")
    kj.k(131, x=x128 + 16, h=93, lean=-4, chest=-12, neck=-10, ba=Rel(12, -26))
    kj.k(132, x=x128 + 13, h=91)
    kj.k(133, x=x128 + 16, h=92, ba=Rel(12, -26))
    jk.k(131, x=jx - 14, h=96, lean=LO + 6, neck=10, ease="io")
    jk.k(132, x=jx - 19, lean=LO - 6, neck=-10)
    jk.k(133, x=jx - 16, h=94, lean=LO + 2, neck=4)
    # 134: SON VURUS (arka el duz)
    t = bp(jk, 134, "head")
    hit = (t[0] + 22, t[1] + 2)
    x134 = reach_x(-1, 100, 18, 8, hit, ARM_REACH * 0.97)
    kj.k(134, x=x134, h=100, lean=18, chest=8, neck=-6, ba=P(*hit), ba_hint=(-0.3, 1),
         fl=Foot(x134 - 52), fa=Rel(20, -26), ease="o3")
    jk.k(134, neck=-6)
    # 135: impact karesi; JK'nin kafasi kopar gibi geri
    xj134 = jx - 16
    jk.k(135, x=xj134 - 10, h=106, lean=LO - 30, chest=-10, neck=-56, ba=(40, 10), fa=(20, 20), ease="o3")
    IMPACT[135] = (1, WHITE)
    # 136-141: JK geriye ucar; kollar ve bacaklar one dogru geride kalir
    path = [(136, -36, 124, -50), (137, -36, 138, -62), (138, -34, 140, -72), (139, -32, 126, -80),
            (140, -30, 96, -86), (141, -28, 52, -90)]
    x = xj134 - 10
    for f, dx, h, lean in path:
        x += dx
        jk.k(f, x=x, h=h, lean=LO + lean, chest=-6, neck=-40 if f < 139 else -24,
             ba=(-20 + 8 * (f % 2), 46), fa=(-40, 30 - 10 * (f % 2)), bl=(18, 38 + 6 * (f % 2)),
             fl=(-6, 64 - 8 * (f % 2)), ease="lin", ba_delay=0.3, fa_delay=0.5)
    # 142: yere carpar, 143 seker, 144-147 kayip durur
    xg = x - 22
    jk.k(142, x=xg, h=14, lean=LO - 90, chest=0, neck=16, ba=(-150, 10), fa=(-120, -10), bl=(2, 2),
         fl=(-6, 8), ease="i")
    jk.k(143, x=xg - 14, h=30, lean=LO - 96, neck=8, ba=(-120, 20), fa=(-100, 0), bl=(-40, 24),
         fl=(-52, 30), ease="o")
    jk.k(144, x=xg - 30, h=14, lean=LO - 90, neck=16, ba=(-160, 10), fa=(-140, 0), bl=(-4, 6), fl=(-10, 12),
         ease="i")
    jk.k(146, x=xg - 40, neck=18, fa=(-170, 4), ease="o")
    jk.k(148, ba=(-178, 2), ease="i")                                 # son kol yere duser
    # KJ: vurusun takibi, dengesini toplar, nefes nefese
    kj.k(135, x=x134 + 4, lean=22, chest=10, ba=Rel(92, -14))
    kj.k(136, x=x134 + 2, lean=30, neck=-4, bl=Foot(x134 + 30), ease="o")       # arka ayak suruklenir
    kj.k(138, lean=22, chest=10, ba=Rel(86, -6))
    kj.k(140, h=98, lean=14, chest=6, neck=-4, ba=Rel(50, 20), ease="io")
    kj.k(143, h=101, lean=8, chest=4, neck=-6, ba=Rel(24, 30), fa=Rel(30, 20), fa_hint=(-0.3, 1))
    kj.k(146, h=97, lean=12, chest=8)
    kj.k(149, h=101, lean=8, chest=4)

    smear(kj, "ffist", 128, 6)
    spark(128, hk, 5, 0.9, ((70, 70, 70), RED))
    shake(128, 1.2, 3)
    smear(kj, "bfist", 134, 9)
    spark(134, hit, 9, 1.4, ((60, 60, 60), RED))
    shake(134, 2.8, 7, -20)
    shake(142, 1.6, 4, -10)
    for dx in (-40, 10, 50):
        dust(142, xg + dx, 0.32)
    dust(144, xg - 50, 0.28)
    ORDER.update({f: "KJ" for f in range(126, 141)})


# ================================================================== H: sessizlik, KJ yuruyup gider (150-179)
def section_h():
    xg = jk.body_state(148)["x"]
    xk = kj.body_state(149)["x"]
    # JK kalkmaya calisir, basaramaz
    jk.k(152, neck=26, fa=(-150, 40), ease="io")
    jk.k(154, neck=40, lean=LO - 84, fa=P(xg - 50, G - 4), fa_hint=(1, 0), ease="io")
    jk.k(156, h=20, lean=LO - 72, neck=34, bl=(-20, 30), ease="io")
    jk.k(157, h=21, lean=LO - 70, neck=36)
    jk.k(159, h=14, lean=LO - 90, neck=14, fa=(-170, 4), bl=(2, 4), ease="i")      # cokup kalir
    jk.k(160, neck=20, ease="o")
    jk.k(161, neck=14)
    jk.k(N - 1)
    # KJ izler, kollarini indirir, doner ve yorgun yuruyup gider
    for f, h, lean, chest in ((152, 97, 11, 7), (155, 101, 8, 4), (158, 98, 10, 6)):
        kj.k(f, h=h, lean=lean, chest=chest, neck=-8)
    kj.k(161, h=102, lean=4, chest=2, neck=-4, ba=(84, -10), fa=(96, -16), ease="io")   # kollar duser
    kj.k(164, neck=10, lean=6)                                         # son bir bakis, kafa egik
    J, _ = kj.joints_at(164, CAST)
    left, right = sorted((J[11][0], J[12][0]))
    # donus: govde yan doner (kollar govdeye yakin), ayaklar yerinde
    kj.k(166, face=1, h=104, lean=2, chest=2, neck=8, bl=Foot(left), fl=Foot(right),
         ba=(92, -6), fa=(86, -10), ease="step")
    kj.k(167, neck=6, lean=4)
    xw = (left + right) / 2
    # ilk adim: arka ayak (sol) one
    end, xe, _ = walk(kj, 168, xw, 1, 8, frames=6, stride=64, lead="fl", lean=6, chest=3, neck=4,
                      tired=0.4, first_contact=False)
    # sabit genis plan: JK solda yerde, KJ sagdan cikar
    J, _ = jk.joints_at(170, CAST)
    left_edge = min(p[0] for p in J.values()) - 60
    size = 1.08
    CAM_OVERRIDE.update({f: (left_edge + W * size / 2 - W / 2, size) for f in range(162, N)})


# ================================================================== kare kurma
BACKGROUNDS = [(bg_solid(BLACK), "siyah"), (bg_solid(WHITE), "beyaz")]


def camera_target(t):
    a, b = kj.body_state(t), jk.body_state(t)
    mid = (a["x"] + b["x"]) / 2
    dist = abs(a["x"] - b["x"])
    top = min(G - a["h"], G - b["h"]) - 140
    s_t = max(0.84, min(1.25, 0.66 + dist / 620))
    s_t = max(s_t, (G - top + 50) / (0.86 * H))
    if int(t) in CAM_OVERRIDE:
        return CAM_OVERRIDE[int(t)]
    return mid - W / 2, s_t


def strike_keys():
    """Bir onceki anahtardan 1-2 kare sonra gelen 'o3' anahtarlar: vuruslar."""
    out = set()
    for a in (kj, jk):
        a.resolve(CAST)
        for p, k in zip(a.keys, a.keys[1:]):
            if k.ease == "o3" and k.f - p.f <= 2:
                out.add(k.f)
    return out


def motion(t0, t1):
    d = 0.0
    for a in (kj, jk):
        J0, _ = a.joints_at(t0, CAST)
        J1, _ = a.joints_at(t1, CAST)
        d = max(d, max(math.dist(J0[k], J1[k]) for k in J0))
    return d


def timeline(last):
    """Cikti kareleri icin orijinal zamanlar; orijinal kare -> ilk cikti karesi."""
    strikes = strike_keys()
    times, first = [], {}
    for f in range(last):
        first[f] = len(times)
        times += [float(f)] * (1 + HOLD.get(f, 0))
        if f + 1 >= last:
            break
        if f in SLOW:
            n = SLOW[f]
        else:
            n = max(1, min(3, math.ceil(motion(f, f + 1) / MAX_STEP)))
            if f + 1 in strikes:
                n = min(n, 2)
        warp = any(k.f == f + 1 and p.f == f and k.ease == "o3"
                   for a in (kj, jk) for p, k in zip(a.keys, a.keys[1:]))
        for k in range(1, n):
            u = k / n
            if warp:
                # 1 karelik 'o3' (vurus/tepki) bolunurken etkin egri: vuruslarda ara kare %80
                # (kol neredeyse acik, okunur), tepkilerde 1-(1-u)^1.5
                target = 1 - (1 - u) ** (2.3 if f + 1 in strikes else 1.5)
                u = 1 - (1 - target) ** (1 / 3)
            times.append(f + u)
    return times, first


def camera_track(times, shake_tab, dx_max=46.0, ds_max=0.08, dur=4):
    """Elle oynatilan kamera gibi: hedeften yeterince uzaklasinca 4 karede kayar, sonra durur."""
    out = []
    cx, size = camera_target(times[0])
    move = None
    for i, t in enumerate(times):
        tx, ts = camera_target(t)
        if move is None and (abs(tx - cx) > dx_max or abs(ts - size) > ds_max):
            move = (i, cx, size, tx, ts)
        if move is not None:
            i0, x0, s0, x1, s1 = move
            u = (i - i0 + 1) / dur
            e = u * u * (3 - 2 * u)
            cx, size = x0 + (x1 - x0) * e, s0 + (s1 - s0) * e
            if u >= 1:
                move = None
        cy = G - H / 2 - 0.34 * H * size
        out.append([cx, cy + shake_tab[i][1], shake_tab[i][0], size])
    return out


def held_instances(times, impact_frames, threshold=5):
    """Animatorun tutuslari: bir onceki cizilen pozdan en fazla `threshold` px oynayan kare yeni
    cizilmez, onceki poz tutulur."""
    out = {kj.name: [], jk.name: []}
    for a in (kj, jk):
        prev = prevJ = None
        for i, t in enumerate(times):
            ins = a.inst(t, CAST)
            J = a.fig.joints((ins.x, ins.y), ins.angles, ins.scale, ins.lengths)
            if prev is not None and i not in impact_frames and i - 1 not in impact_frames:
                d = max(math.dist(J[k], prevJ[k]) for k in J)
                if d < threshold:
                    ins.angles, ins.x, ins.y = list(prev.angles), prev.x, prev.y
                    ins.lengths = list(prev.lengths) if prev.lengths else prev.lengths
                    J = prevJ
            out[a.name].append(ins)
            prev, prevJ = ins, J
    return out


def smear_lines(actor, joint, t0, t1, width, steps=4, tr0=120):
    pts = [actor.point_at(joint, t0 + (t1 - t0) * i / steps, CAST) for i in range(steps + 1)]
    out = []
    for i in range(steps):
        w = width * (0.35 + 0.65 * (i + 1) / steps)
        out.append(line(pts[i], pts[i + 1], w, actor.color, tr0 + (steps - 1 - i) * 30))
    return out


def build(last=N):
    times, first = timeline(last)
    n_out = len(times)
    fxl = [dict(back=[], front=[]) for _ in range(n_out)]
    for f, off, layer, ins in EVENTS:
        if f in first and first[f] + off < n_out:
            fxl[first[f] + off][layer].append(ins)
    for actor, joint, f, width in SMEARS:
        i = first.get(f)
        if i:
            fxl[i]["back"] += smear_lines(actor, joint, times[i - 1], times[i], width)
    shake_tab = [[0.0, 0.0] for _ in range(n_out)]
    for f, deg, n, jolt in SHAKES:
        for k, (r, y) in enumerate(shake_seq(deg, n, 0.6, jolt)):
            if f in first and first[f] + k < n_out:
                shake_tab[first[f] + k][0] += r
                shake_tab[first[f] + k][1] += y
    impact = {first[f]: v for f, v in IMPACT.items() if f in first}
    cams = camera_track(times, shake_tab)
    held = held_instances(times, impact)
    frames = []
    for i, t in enumerate(times):
        insts = [line((-2000, G + 210), (W + 2000, G + 210), 420, GREY, iid=1)]
        bg = 0
        insts += fxl[i]["back"]
        order = [kj, jk] if ORDER.get(int(t), "KJ") == "JK" else [jk, kj]     # sonra cizilen onde
        chars = [held[a.name][i] for a in order]
        if i in impact:
            bg, c = impact[i]
            for ins in chars:
                ins.x24 = col(c)
            insts = chars
        else:
            insts += chars + fxl[i]["front"]
        cx, cy, rot, size = cams[i]
        frames.append(Frame(insts, tween=1, background=bg, order=list(range(len(insts))),
                            camera=cam(cx, cy, rot, size)))
    for fr in frames:
        for ins in fr.instances:
            segs = LIB.figures[ins.type_index - 2].segments
            if ins.lengths:
                ins.lengths_tag = max(1, sum(1 for L, sg in zip(ins.lengths, segs) if abs(L - sg.length) > 1e-3))
            if ins.values2:
                ins.values2_tag = max(1, sum(1 for v in ins.values2 if abs(v) > 1e-12))
    anim = Animation(width=W, height=H, figures=LIB.figures, frames=frames, fps=12,
                     backgrounds=BACKGROUNDS, last_byte=LIB.last_byte)
    anim.times = times
    return anim


SECTIONS = [section_a, section_b, section_c, section_d, section_e, section_f, section_g, section_h]


def straight_strikes():
    """Hedefe giden her vurus kolu (o3 anahtarinda P/Ref hedefli kol) yumrugu dunya uzayinda duz
    cizgide tasir: ara karede kol aci ile donup yay cizmez, dirsek IK ile asagida kalir."""
    for a in (kj, jk):
        for f, kw in a.raw:
            if kw.get("ease") != "o3":
                continue
            for arm in ("ba", "fa"):
                if isinstance(kw.get(arm), (P, Ref)):
                    kw.setdefault(arm + "_strike", True)
        a.keys = a.bkeys = None
        a._cache = {}
    # KJ'nin kaciran buyuk krosu: yumruk omuza gore duz uzar
    for f, kw in kj.raw:
        if 19 <= f <= 20 and "ba" in kw:
            kw["ba_strike"] = True
    kj.keys = kj.bkeys = None
    kj._cache = {}


def timing():
    """Elle zamanlama: tutuslar ve ara kare sayilari (otomatik kuralin ustune)."""
    straight_strikes()
    # vurus tutuslari: temas pozunda ek kare (hit-stop); buyuk vuruslarda 2
    HOLD.update({22: 1, 24: 1, 26: 2, 37: 1, 46: 2, 57: 1, 60: 2, 65: 1, 72: 1, 74: 1, 80: 2,
                 85: 1, 99: 2, 121: 1, 128: 1, 135: 1, 142: 1})
    # hazirlik tutuslari: buyuk vuruslardan once poz okunsun
    HOLD.update({17: 1, 59: 1, 64: 1, 98: 1, 133: 1})
    # firlatma: yukselis yavas, inis hizli
    SLOW.update({76: 2, 77: 3, 78: 3, 79: 2})
    # kip-up: her evre 2 kare
    SLOW.update({83: 2, 84: 3, 85: 3, 86: 2, 87: 2})
    # ters takla ve geri ucus: balistik, cok yavaslamasin
    SLOW.update({f: 2 for f in range(99, 107)})
    SLOW.update({99: 3, 100: 3})
    SLOW.update({f: 2 for f in range(135, 142)})
    # JK'nin adim adim yaklasmasi: her adim 2 kare
    SLOW.update({13: 2, 14: 2, 15: 2, 16: 2})

if __name__ == "__main__":
    for sec in SECTIONS:
        sec()
    timing()
    last = max(f for a in (kj, jk) for f, _ in a.raw) + 1
    last = min(N, last)
    anim = build(last)
    os.makedirs(os.path.join(ROOT, "cikti"), exist_ok=True)
    path = os.path.join(ROOT, "cikti", "dovus.piv")
    anim.save_piv(path)
    assert Animation.load_piv(path).to_bytes() == anim.to_bytes()
    print(path, len(anim.frames), "kare =", round(len(anim.frames) / 12, 1), "sn,", os.path.getsize(path), "bayt")
    with open(os.path.join(ROOT, "cikti", "dovus_zaman.txt"), "w") as fh:     # cikti karesi -> vurus zamani
        fh.write("\n".join(f"{i} {t:.3f}" for i, t in enumerate(anim.times)) + "\n")
