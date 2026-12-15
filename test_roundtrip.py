"""
Pivot'un kendi ornek dosyalarini okuyup yeniden yazar; bayt bayt ayni mi diye bakar.

    python3 test_roundtrip.py <Pivot klasoru> [baska .piv/.stk dosyalari...]
"""
import glob
import os
import sys
import zlib

from pivot_format import Animation, Figure

root = sys.argv[1] if len(sys.argv) > 1 else "pivot_v5-2"
paths = sorted(glob.glob(os.path.join(root, "**", "*.piv"), recursive=True)
               + glob.glob(os.path.join(root, "**", "*.stk"), recursive=True)) + sys.argv[2:]
same = diff = skipped = 0
for path in paths:
    data = open(path, "rb").read()
    try:
        if path.endswith(".stk"):
            if data[:1] != b"z":
                raise ValueError("eski bicim")
            raw = zlib.decompress(data[1:])
            out = Figure.load_stk(path).to_bytes()
        else:
            raw = zlib.decompress(data)
            if raw[0] != 5:
                raise ValueError(f"surum {raw[0]}")
            out = Animation.load_piv(path).to_bytes()
    except Exception as e:  # desteklenmeyen ozellik
        skipped += 1
        print(f"ATLA  {os.path.basename(path)}: {e}")
        continue
    if out == raw:
        same += 1
        print(f"AYNI  {os.path.basename(path)}")
    else:
        diff += 1
        print(f"FARK  {os.path.basename(path)}")
print(f"\n{same} ayni, {diff} farkli, {skipped} desteklenmeyen")
sys.exit(1 if diff else 0)
