"""
Bir Pivot animasyonunun stilini olcer: zamanlama, beklemeler, efekt omurleri, kamera sarsintisi.

    python3 analiz_piv.py animasyon.piv [--karakter KJ JK ...]

Karakter adlari verilmezse en cok kullanilan iki figur tipi karakter sayilir.
"""
import argparse
import math
import struct
from collections import Counter, defaultdict

import numpy as np

from pivot_format import Animation


def joints(a, inst):
    fig = a.figures[inst.type_index - 2]
    L = inst.lengths or [s.length for s in fig.segments]
    pts = {0: (inst.x, inst.y)}
    for j, s in enumerate(fig.segments):
        px, py = pts[s.parent]
        l = L[j] * inst.scale
        pts[fig.end_joint(j)] = (px + l * math.cos(inst.angles[j]), py + l * math.sin(inst.angles[j]))
    return np.array([pts[k] for k in sorted(pts)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("piv")
    ap.add_argument("--karakter", nargs="*")
    args = ap.parse_args()
    a = Animation.load_piv(args.piv)
    F = a.frames
    name = lambda i: "<yerlesik>" if i.type_index < 2 else a.figures[i.type_index - 2].name
    use = Counter(name(i) for f in F for i in f.instances)
    chars = set(args.karakter or [n for n, _ in use.most_common() if n != "<yerlesik>"][:2])

    total = sum(max(1, f.tween) for f in F)
    print(f"== {args.piv}")
    print(f"tuval {a.width}x{a.height}, {a.fps} fps, {len(F)} kare, ara karelerle {total} goruntu "
          f"= {total / (a.fps or 12):.1f} sn; {len(a.figures)} figur tipi, {len(a.backgrounds)} arka plan")
    tw = Counter(f.tween for f in F)
    print(f"ara kare: {tw[1] / len(F):.0%} kare tek tek cizilmis (tween yok); "
          f"tween kullanilan {len(F) - tw[1]} kare, en sik {tw.most_common(5)}")
    print("en cok kullanilan figurler:", ", ".join(f"{n} ({c})" for n, c in use.most_common(15)))

    # karakter hareketi
    prev, mv = {}, defaultdict(list)
    for k, f in enumerate(F):
        cur = {}
        for i in f.instances:
            if i.type_index >= 2 and name(i) in chars:
                cur[i.inst_id] = (joints(a, i), 64 * i.scale)
        for iid, (J, size) in cur.items():
            if iid in prev and prev[iid][0].shape == J.shape:
                d = np.linalg.norm(J - prev[iid][0], axis=1) / max(size, 1e-6)
                mv[iid].append((k, float(d.max())))
        prev = cur
    allv = [v for s in mv.values() for _, v in s]
    if allv:
        print(f"karakterler {sorted(chars)}: {len(allv)} olcum; tam durgun kare orani "
              f"{np.mean([v < 0.002 for v in allv]):.0%}; en hizli eklem (govde boyu/kare) yuzdelik "
              f"50/75/90/97 = {np.round(np.percentile(allv, [50, 75, 90, 97]), 2)}")
        runs_m, runs_h = Counter(), Counter()
        for s in mv.values():
            cur, ln, last = None, 0, None
            for k, v in s:
                st = v > 0.01
                if last is not None and k != last + 1:
                    if cur is not None:
                        (runs_m if cur else runs_h)[ln] += 1
                    cur, ln = None, 0
                if st == cur:
                    ln += 1
                else:
                    if cur is not None:
                        (runs_m if cur else runs_h)[ln] += 1
                    cur, ln = st, 1
                last = k
        med = lambda c: np.median([k for k, n in c.items() for _ in range(n)]) if c else 0
        print(f"hareketli dizi medyan {med(runs_m):.0f} kare, durgun dizi medyan {med(runs_h):.0f} kare")

    # efekt omurleri
    life = defaultdict(list)
    for k, f in enumerate(F):
        for i in f.instances:
            if i.type_index >= 2 and name(i) not in chars:
                life[i.inst_id].append((k, name(i), i.scale, i.transparency))
    stats = defaultdict(list)
    for L in life.values():
        run = [L[0]]
        for x in L[1:] + [None]:
            if x is not None and x[0] == run[-1][0] + 1 and x[1] == run[-1][1]:
                run.append(x)
                continue
            stats[run[0][1]].append(run)
            if x is not None:
                run = [x]
    print("\nefekt omurleri (kullanim, medyan omur, cok kareli olanlarda kare basina buyume ve solma):")
    for nm, rs in sorted(stats.items(), key=lambda kv: -len(kv[1]))[:25]:
        lens = [len(r) for r in rs]
        multi = [r for r in rs if len(r) > 1]
        g = np.median([(r[-1][2] / r[0][2]) ** (1 / (len(r) - 1)) for r in multi if r[0][2] > 0]) if multi else 1
        fd = np.median([(r[-1][3] - r[0][3]) / (len(r) - 1) for r in multi]) if multi else 0
        print(f"  {nm[:26]:26s} {len(rs):5d}  medyan {np.median(lens):4.0f} kare  "
              f"buyume x{g:.2f}/kare  solma {fd:+.0f}/kare")

    # renk degisikligi
    col = Counter(i.x24[:3].hex() for f in F for i in f.instances if i.type_index >= 2 and i.x24[3])
    print("\nen sik renk degisiklikleri:", ", ".join(f"#{c} ({n})" for c, n in col.most_common(10)))

    # kamera
    cams = [struct.unpack("<ffdf", f.camera) if f.camera else None for f in F]
    runs, cur = [], []
    for c in cams + [None]:
        if c:
            cur.append(c)
        elif cur:
            runs.append(cur)
            cur = []
    rot = [r for r in runs if max(abs(c[2]) for c in r) > 1e-3]
    alt = [r for r in rot if all(r[i][2] * r[i + 1][2] <= 0 for i in range(len(r) - 1))]
    print(f"\nkamera: {sum(1 for c in cams if c)} karede; {len(runs)} dizi; donme kullanan {len(rot)}, "
          f"isaret degistiren (sarsinti) {len(alt)}")
    if alt:
        amp = [max(abs(c[2]) for c in r) for r in alt]
        dec = [abs(r[i + 1][2]) / abs(r[i][2]) for r in alt for i in range(len(r) - 1) if abs(r[i][2]) > 1e-4]
        print(f"  sarsinti: medyan {np.median([len(r) for r in alt]):.0f} kare, ilk genlik medyan "
              f"{math.degrees(np.median(amp)):.1f} derece, kare basina sonum x{np.median(dec):.2f}")
    zooms = [c[3] for c in cams if c]
    if zooms:
        print(f"  kamera boyutu (kucuk = yakin) yuzdelik 10/50/90 = {np.round(np.percentile(zooms, [10, 50, 90]), 2)}")


if __name__ == "__main__":
    main()
