"""python3 black_white.py <black vs white.piv> [cikti] [sahne ...]  -> kullanicinin 314 karesi + devami."""
import sys

from bw import derle

HEPSI = ["s1", "s2", "s3", "s4", "klon", "kovala", "s5", "s6", "kara", "hizli", "s7", "s8", "mola", "s9", "s10", "s11"]
if __name__ == "__main__":
    derle(sys.argv[1], sys.argv[3:] or HEPSI, sys.argv[2] if len(sys.argv) > 2 else "cikti/Black_vs_White_2.piv")
