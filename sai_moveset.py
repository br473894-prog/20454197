"""
Saitama moveset (24 fps, 854x480).

    python3 sai_moveset.py "KJ_Moveset.piv"  -> cikti/Saitama_Moveset.piv
(girdi yalniz Pivot figur tipleri icin kullanilir; zeminler sai_motor.BACKS)
"""
import importlib
import os
import sys
from multiprocessing import Pool

from pivot_format import Animation
from sai_motor import BACKS, FPS

ROOT = os.path.dirname(os.path.abspath(__file__))
MOVES = ["sai_m1_n", "sai_normal_n", "sai_seri_n", "sai_shove_n", "sai_upper_n",      # normal hareketler
         "sai_m1", "sai_normal", "sai_seri", "sai_shove", "sai_upper",                # finisherlar
         "sai_serious", "sai_death", "sai_table", "sai_omni", "sai_punch"]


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
    out = os.path.join(ROOT, "cikti", "Saitama_Moveset.piv")
    anim.save_piv(out)
    assert Animation.load_piv(out).to_bytes() == anim.to_bytes()
    print(out, len(anim.frames), "kare, en cok cizgi", max(len(f.instances) for f in anim.frames))
