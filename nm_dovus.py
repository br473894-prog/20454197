"""
NAOYA VS MKR – ayri dovus (24 fps, 854x480).

    python3 nm_dovus.py "KJ_Moveset.piv"  -> cikti/Naoya_vs_MKR.piv
(girdi yalniz Pivot figur tipleri icin kullanilir)
"""
import importlib
import os
import sys
from multiprocessing import Pool

from pivot_format import Animation
from sai_motor import BACKS, FPS

ROOT = os.path.dirname(os.path.abspath(__file__))
SCENES = ["nm_giris", "nm_seri", "nm_donus", "nm_son"]


def build(m):
    return importlib.import_module(m).frames()


if __name__ == "__main__":
    anim = Animation.load_piv(sys.argv[1])
    anim.frames, anim.fps, anim.backgrounds = [], FPS, list(BACKS)
    with Pool() as pool:
        parts = pool.map(build, SCENES, chunksize=1)
    for m, fr in zip(SCENES, parts):
        print(f"{m}: {len(anim.frames) + 1}-{len(anim.frames) + len(fr)} ({len(fr) / FPS:.1f} sn)")
        anim.frames += fr
    out = os.path.join(ROOT, "cikti", "Naoya_vs_MKR.piv")
    anim.save_piv(out)
    assert Animation.load_piv(out).to_bytes() == anim.to_bytes()
    print(out, len(anim.frames), "kare, en cok cizgi", max(len(f.instances) for f in anim.frames))
