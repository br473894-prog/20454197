"""MKR vs A.G – kullanicinin 29 karesinin devami. python3 ag.py [cikti] [sahne ...]"""
import sys

from ag_motor import *  # noqa: F401,F403
from ag_ani import *  # noqa: F401,F403
from ag_dovus import *  # noqa: F401,F403
from ag_son import *  # noqa: F401,F403
import ag_ani, ag_dovus, ag_ek, ag_son  # noqa: E401

for _m in (ag_ani, ag_dovus, ag_son, ag_ek):                   # motor zincirinden gelen ayni adli eski sahneler ezmesin
    globals().update({k: v for k, v in vars(_m).items() if getattr(v, "__module__", "") == _m.__name__})

SON_POZ = [math.radians(a) for a in (-90, -90, -90, 90, 107.2, -30.9, 91.6, -30.9, 112.5, 67.5, -19.6, 5.3)]


def gecis():
    """MKR kaydigi yerde diz ustunde; kalkar. Sirt sirta. Kesik sonradan gorunur."""
    S = Ag({"MKR": (-158, -1), "AG": (290, 1)}, 1, 22)
    m, a = S.hep
    S.gizli.append((a, 0, 104))                                 # kullanicinin son karesinde kadrajda yok
    m.kopya = (SON_POZ, 297.5, 631.5, 10, 26)
    m.k(0, h=48, lean=6, chest=8, neck=4, rh=(26, -54, 0), lh=(-46, -28, 0), rf=(-158 + 58, 0, 0), lf=(-158 - 34, 0, 0))
    m.k(26, lh=(-46, -28, 0)), m.k(30, h=50, neck=8), m.k(34, rh=(-14, -66, 0), lh=(0, -76, 0))
    m.k(38, h=62, lean=22, chest=10, neck=-8, lh=(34, -66, 0))
    m.hold(38, "rf", "lf")
    m.step("rf", 40, 50, -158 + 22, lift=8), m.k(54, h=97, lean=2, chest=1, neck=1, rh=(-12, -70, 0), lh=(18, -66, 0))
    S.soz(58, m, "Too slow.", 44)
    # omzunun tozunu alir
    p_(m, 62, 8, lh=(8, -2, 0), neck=14), m.k(74, lh=(22, -14, 0)), m.k(79, lh=(8, -2, 0)), m.k(84, lh=(24, -16, 0)), m.k(94, lh=(18, -66, 0), neck=1)
    W2 = 104
    # A.G: kolu inmis, once basini cevirir, sonra doner
    a.k(0, neck=-4)
    p_(a, W2 + 10, 8, neck=8)
    don(a, W2 + 24, -1), dur_(a, W2 + 24, 9, x=282, rh=(-14, -60, 0), lh=(24, -54, 0), lean=4)
    t = S.soz(W2 + 28, a, "You missed.", 42)
    don(m, t + 2, 1), dur_(m, t + 2, 10, x=-150)
    t = S.soz(t + 6, m, "Did I?", 36)
    C = t + 4
    S.kesik(C, 9999, a)
    p_(a, C + 8, 9, lh=(27, 20, 0), neck=6), a.k(C + 24, lh=(27, 20, 0)), a.k(C + 32, lh=(40, -8, 0), neck=16), a.k(C + 48, lh=(40, -8, 0), neck=16)
    p_(a, C + 50, 8, **GR(a))
    S.cek = [(0, dict(x=0, s=2.175)), (W2, dict(x=66, s=1.45)), (C - 2, dict(x=262, s=2.175))]
    return S.son(C + 66)


def ilk():
    """Ilk temas: MKR silahsiz, elleri rahat, kacar; A.G'nin tek yumrugu oturur. MKR o yumrugu tanir."""
    S = Ag({"MKR": (-150, 1), "AG": (282, -1)}, 2, 22)
    m, a = S.hep
    S.kesik(0, 9999, a)
    a.k(0, **bw.GARD[1][0]), dur_(m, 0, 1)
    S.soz(6, m, "Show me what she taught you.", 52)
    p_(m, 14, 9, lh=(52, -20, 0)), m.k(28, lh=(52, -20, 0)), m.k(31, lh=(46, -4, 0)), m.k(34, lh=(52, -20, 0)), m.k(46, lh=(18, -66, 0))
    # A.G yaklasir: iki temkinli adim, sonra kosu
    kos(a, 58, -20, 5, 60)
    t = cift_(82)
    S.vur(a, m, t, "jab", "geri", w=9, bos=1)
    S.vur(a, m, t + 20, "kros", "egil", w=9, bos=1)
    S.vur(a, m, t + 42, "yuksek", "egil", w=11, bos=1)
    t += 42
    kes(m, t + 12), dur_(m, t + 12, 9, x=m.v("x", t) - 60, rh=(-26, -58, 0), lh=(-22, -60, 0))   # eller arkada
    S.soz(t + 14, m, "Slow. Slow. Slow.", 40)
    kes(a, t + 16), gard(a, t + 16, 8)
    # yumrugu havada tutar
    V = cift_(t + 66)
    S.vur(a, m, V, "kros", "yok", w=10, it=0)
    p0 = a.pose(V)["hr"]
    m.touch(V - 1, V + 34, "lh", lambda q: a.pose(q)["hr"], 5)
    kes(m, V - 5), m.k(V, lean=2, neck=0, h=95), a.touch(V, V + 34, "rh", lambda q: p0, 4)
    kes(a, V), a.k(V + 8, lean=14, neck=-4, h=88), a.k(V + 20, lean=17, h=86), a.k(V + 34, lean=12, h=88)
    # iter
    m.k(V + 34, lean=-4), m.k(V + 38, "hit", lean=14)
    x = a.v("x", V + 36)
    a.k(V + 36, x=x), a.k(V + 44, x=x + 74, lean=-10, neck=4, rh=(20, -30, 0), lh=(40, -24, 0)), ayak(a, V + 36, V + 45, x + 74, -1), gard(a, V + 50, 8)
    kes(m, V + 40), dur_(m, V + 42, 8)
    # aldatma + gercek yumruk
    Z = cift_(V + 88)
    kos(a, V + 66, m.v("x", V + 60) + 128, 5, 60)
    S.vur(a, m, Z, "jab", "geri", w=8, bos=1)
    S.vur(a, m, Z + 16, "kroki", "yuz", w=9, it=66, agir=1)
    S.bw[Z + 16] = 1
    q = Z + 16
    # MKR'nin basi yanda kalir. sessizlik.
    kes(m, q + 8), m.k(q + 14, h=93, lean=-4, chest=-4, neck=-24, rh=(-18, -64, 0), lh=(20, -60, 0)), m.k(q + 44, neck=-24)
    m.k(q + 56, neck=4, lean=2, chest=2, h=97), m.k(q + 58, lh=(20, -60, 0)), m.k(q + 68, lh=(24, 12, 0)), m.k(q + 92, lh=(24, 12, 0)), m.k(q + 102, lh=(18, -66, 0))
    kes(a, q + 12), gard(a, q + 12, 9)
    t = S.soz(q + 52, m, "That punch...", 46)
    t = S.soz(t + 2, m, "I know that punch.", 50)
    S.cek = [(0, dict(x=66, s=1.45)), (58, dict(max=1.5)), (V - 14, dict(max=1.9)), (V + 60, dict(max=1.5)), (q + 40, dict(max=2.1))]
    return S.son(t + 6)


def anlat():
    """MKR, A.G'nin cevresinde agir agir yurur ve anlatmaya baslar."""
    S = Ag({"AG": (40, -1), "MKR": (-190, 1)}, 3, 22)
    a, m = S.hep
    S.kesik(0, 9999, a)
    a.k(0, **bw.GARD[1][1]), dur_(m, 0, 1)
    t = S.soz(6, a, "I.G taught me everything.", 52)
    p_(a, 10, 8, lh=(16, -16, 0)), a.k(36, lh=(16, -16, 0)), a.k(44, lh=(44, -10, 0))
    t = S.soz(t, m, "Everything? Did she tell you\nabout the hand?", 66)
    jest(m, t - 56, "avuc", 8, 26)
    # yuruyup arkasina gecer
    e = yuru(m, t - 6, 250)
    don(a, t + 58, 1), dur_(a, t + 58, 8, rh=(6, -40, 0), lh=(36, -28, 0), lean=3)
    a.k(t + 20, neck=8)
    u = S.soz(t + 8, a, "What hand?", 40)
    dur_(m, e, 8)
    u = S.soz(max(u, e) + 4, m, "The one she offered me.", 50)
    don(m, u - 18, -1), dur_(m, u - 18, 8), p_(m, u - 8, 9, lh=(62, -20, 0), lean=4)
    S.soz(u + 4, m, "The one that killed her.", 58)
    S.cek = [(0, dict(x=-70, s=1.9)), (t - 6, dict(x=40, s=1.55)), (u - 2, dict(x=170, s=2.175))]
    return S.son(u + 66)


TUM = ["gecis", "ilk", "yumruk", "kapis", "anlat", "el", "ofke", "bulasma", "yedek", "cek", "duello", "duello2", "pencereler", "kol", "birak", "kirik", "veda", "teklif",
       "kopya", "isiksiz", "mavi", "ic", "uyan", "esit", "kovala", "bulastir", "havada", "cizgiler", "takas", "son_yumruk", "karantina", "bitis"]


if __name__ == "__main__":
    derle(sys.argv[2:] or TUM, sys.argv[1] if len(sys.argv) > 1 else "cikti/AG_vs_MKR.piv")
