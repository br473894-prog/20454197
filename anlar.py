"""python3 anlar.py [cikti] [sahne ...]  -> cikti/Anlar.piv (kullanicinin VFX paketi + 6 karakter)."""
import sys

import an

HEPSI = """giris kj_sira patates sb_mim sandalyeler im_gosteri bomba kj_cak telefon tunel kjjk limbo sb_semsiye halter silahci im_tas uzay kirmizi
kj_hiz ates duello saklambac sb_balon penalti klon domino im_yumruk sihirbaz elektrik voleybol kj_okur tirpan hediye tahta_ aurayarisi olta
kosubandi ucuc sb_dovus uyku kapilar im_elma ipatla agac kalp bilek takim bowling korku antrenman asansor sirayla kulekur halat saitama yumruk foto""".split()
if __name__ == "__main__":
    import importlib.util
    L = sys.argv[2:] or HEPSI
    mods = [m for m in ("an_sahne", "an_sahne2", "an_sahne3", "an_sahne4", "an_sahne5", "an_sahne6") if importlib.util.find_spec(m)]
    an.derle(L, sys.argv[1] if len(sys.argv) > 1 else "cikti/Anlar.piv", mods[-1])
