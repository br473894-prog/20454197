"""python3 anlar.py [cikti] [sahne ...]  -> cikti/Anlar.piv (kullanicinin VFX paketi + 6 karakter)."""
import sys

import an

HEPSI = """giris patates sandalyeler bomba sirayla telefon tunel kjjk limbo halter silahci uzay asansor kirmizi ates duello saklambac
penalti klon domino sihirbaz elektrik voleybol tirpan hediye tahta_ aurayarisi olta kosubandi ucuc uyku kapilar ipatla agac kalp bilek takim
bowling korku antrenman kulekur halat saitama yumruk foto""".split()
if __name__ == "__main__":
    import importlib.util
    L = sys.argv[2:] or HEPSI
    mods = [m for m in ("an_sahne", "an_sahne2", "an_sahne3", "an_sahne4", "an_sahne5") if importlib.util.find_spec(m)]
    an.derle(L, sys.argv[1] if len(sys.argv) > 1 else "cikti/Anlar.piv", mods[-1])
