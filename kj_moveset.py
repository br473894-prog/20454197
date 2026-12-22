"""
KJ moveset rework (24 fps, 854x480).

    python3 kj_moveset.py "KJ_Moveset.piv"  -> cikti/KJ_Moveset_rework.piv
"""
import importlib
import os
import sys
from multiprocessing import Pool

from kj_motor import FPS
from pivot_format import Animation

ROOT = os.path.dirname(os.path.abspath(__file__))
MOVES = ["kj_m1", "kj_ravage", "kj_sweep", "kj_ruin", "kj_storm", "kj_slap", "kj_awaken", "kj_bomb", "kj_dropkick", "kj_seasons", "kj_flex"]


def build(m):
    return importlib.import_module(m).frames()


if __name__ == "__main__":
    anim = Animation.load_piv(sys.argv[1])
    anim.frames, anim.fps = [], FPS
    with Pool() as pool:
        parts = pool.map(build, MOVES, chunksize=1)
    for m, fr in zip(MOVES, parts):
        print(f"{m}: {len(anim.frames) + 1}-{len(anim.frames) + len(fr)} ({len(fr) / FPS:.1f} sn)")
        anim.frames += fr
    out = os.path.join(ROOT, "cikti", "KJ_Moveset_rework.piv")
    anim.save_piv(out)
    assert Animation.load_piv(out).to_bytes() == anim.to_bytes()
    print(out, len(anim.frames), "kare, en cok cizgi", max(len(f.instances) for f in anim.frames))
