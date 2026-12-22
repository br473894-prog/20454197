"""
MKR + I.G ortak moveset (24 fps, 854x480): 4 temel hareket, 3 finisher, ortak ult.

    python3 mi_moveset.py "KJ_Moveset.piv"  -> cikti/MKR_IG_Moveset.piv
(girdi yalniz Pivot figur tipleri icin kullanilir)
"""
import importlib
import os
import sys
from multiprocessing import Pool

from pivot_format import Animation
from sai_motor import BACKS, FPS

ROOT = os.path.dirname(os.path.abspath(__file__))
MOVES = ["mi_m1", "mi_vole", "mi_supur", "mi_tirpan",                                 # temel hareketler
         "mi_sandvic", "mi_capraz", "mi_gok",                                         # finisherlar
         "mi_ult"]                                                                    # ortak ult (404)


def build(m):
    return importlib.import_module(m).frames()


if __name__ == "__main__":
    anim = Animation.load_piv(sys.argv[1])
    anim.frames, anim.fps, anim.backgrounds = [], FPS, list(BACKS)
    with Pool() as pool:
        parts = pool.map(build, MOVES, chunksize=1)
    for m, fr in zip(MOVES, parts):
        print(f"{m}: {len(anim.frames) + 1}-{len(anim.frames) + len(fr)} ({len(fr) / FPS:.1f} sn)")
        anim.frames += fr
    out = os.path.join(ROOT, "cikti", "MKR_IG_Moveset.piv")
    anim.save_piv(out)
    assert Animation.load_piv(out).to_bytes() == anim.to_bytes()
    print(out, len(anim.frames), "kare, en cok cizgi", max(len(f.instances) for f in anim.frames))
