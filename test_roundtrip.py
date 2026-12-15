"""
Pivot'un kendi ornek dosyalarini okuyup yeniden yazar; bayt bayt ayni mi diye bakar.

    python3 test_roundtrip.py "C:/Program Files/Pivot Animator 5"   (veya pivot_v5-2 klasoru)
"""
import os
import sys
import zlib

from pivot_format import Animation, Figure

root = sys.argv[1] if len(sys.argv) > 1 else "pivot_v5-2"
checks = [
    ("stk", os.path.join(root, "Figures", "archer_man.stk")),
    ("piv", os.path.join(root, "Animations", "Legacy", "run.piv")),
]
ok = True
for kind, path in checks:
    data = open(path, "rb").read()
    if kind == "stk":
        same = Figure.load_stk(path).to_bytes() == zlib.decompress(data[1:])
    else:
        same = Animation.load_piv(path).to_bytes() == zlib.decompress(data)
    print(("OK   " if same else "FARK ") + path)
    ok &= same
sys.exit(0 if ok else 1)
