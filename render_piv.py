"""
Pivot 5 animasyonlarini (.piv) kare kare cizer ve istenirse MP4'e cevirir.

    python3 render_piv.py girdi.piv cikti.mp4 [--olcek 1.0] [--numara] [--bas 0 --son N]

Pivot'un cizim kurallari (pivot.exe'nin SVG disa aktarma kodundan cozuldu):
  segment turu 0 yuvarlak uclu cizgi, 6 kare uclu cizgi,
             1 daire (ici beyaz), 3 dolu daire (ici segment rengi), 4 bos halka,
             2 resim (sprite), 5 yazi.
  daire: merkez = iki eklemin ortasi, yaricap = uzunluk / 2, kalinlik = segment kalinligi.
  segment x28 = baslangic saydamligi (0 opak .. 255 gorunmez),
          x24 = gradyan bitis rengi (RGB) + bitis saydamligi.
  bukulme (bend): figurde extra_values, karede values2; deger = yayin MERKEZ acisi (pi = yarim
          daire; kalp figurunun loblari tam pi). Yon: pozitif deger segment yonune gore sola (ekran
          koordinatinda) bukulur. Dolgu (polygon) kenarlari iki eklemi baglayan bukulu segmenti izler
          (Pivot 5 surum notu: "Polygons with bent lines").
  yerlesik nesne turu 1 = Pivot'un varsayilan cop adami (12 parca, dosyada tanimi yok).
  nesne x24 = renk degisikligi (RGB + ff), 00000000 = figurun kendi renkleri.
  kare sirasi = nesne indekslerinin cizim sirasi (ilk = en alt).
  kamera = f32 x, f32 y, f64 donus, f32 boyut (kucuk = yakin).
  arka plan renkleri BGR + A.
"""
import argparse
import io
import math
import os
import struct
import subprocess
import sys
import tempfile
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pivot_format import Animation, Figure, Segment  # noqa: E402
from yazi_figur import coz  # noqa: E402

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


# ------------------------------------------------------------------ arka plan
def bgr(b):
    return (b[2], b[1], b[0])


def background_image(data, W, H):
    kind = data[0]
    if kind in (0, 1):
        try:
            return Image.open(io.BytesIO(data[1:])).convert("RGB").resize((W, H), Image.BILINEAR)
        except Exception:
            return Image.new("RGB", (W, H), (128, 128, 128))
    if kind == 2:
        return Image.new("RGB", (W, H), bgr(data[1:4]))
    c1 = np.array(bgr(data[1:4]), float)
    c2 = np.array(bgr(data[5:8]), float)
    f = struct.unpack("<4f", data[9:25])
    yy, xx = np.mgrid[0:H, 0:W]
    u, v = xx / W, yy / H
    if kind == 3:                       # dogrusal: (x1,y1) -> (x2,y2)
        dx, dy = f[2] - f[0], f[3] - f[1]
        t = ((u - f[0]) * dx + (v - f[1]) * dy) / max(dx * dx + dy * dy, 1e-9)
    else:                               # radyal: merkez (f0,f1)
        d = np.hypot((u - f[0]) * W, (v - f[1]) * H) / max(W, H)
        t = (d - f[2] * 0.5) / max(f[3] - f[2] * 0.5, 1e-6)
    t = np.clip(t, 0, 1)[..., None]
    return Image.fromarray((c1 * (1 - t) + c2 * t).astype(np.uint8), "RGB")


# ------------------------------------------------------------------ yardimcilar
def text_info(raw):
    n = struct.unpack_from("<I", raw, 0)[0]
    p = 4 + 2 * n + 1
    size = struct.unpack_from("<I", raw, p)[0]
    m = struct.unpack_from("<I", raw, p + 4)[0]
    return raw[p + 8:p + 8 + 2 * m].decode("utf-16-le", "replace"), size


def arc_points(A, B, bend, steps=None):
    """A'dan B'ye dairesel yay. `bend` = yayin isaretli MERKEZ acisi (pi = yarim daire).
    Pozitif deger, A->B yonune gore ekranda SOLA (y asagi koordinatta saat yonunun tersine) siser."""
    a = abs(bend)
    if a < 1e-3:
        return [A, B]
    dx, dy = B[0] - A[0], B[1] - A[1]
    c = math.hypot(dx, dy)
    if c < 1e-6:
        return [A, B]
    a = min(a, 2 * math.pi - 1e-3)
    sg = 1.0 if bend > 0 else -1.0
    ux, uy = dx / c, dy / c
    nbx, nby = uy * sg, -ux * sg                 # sisme yonu (sol normal * isaret)
    R = c / (2 * math.sin(a / 2))
    d = R * math.cos(a / 2)                     # kiris ortasindan merkeze (sismenin tersine)
    mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
    cx, cy = mx - nbx * d, my - nby * d
    a0 = math.atan2(A[1] - cy, A[0] - cx)
    peak = (mx + nbx * (R - d), my + nby * (R - d))
    t = 1.0
    pm = (cx + R * math.cos(a0 + a / 2), cy + R * math.sin(a0 + a / 2))
    if math.dist(pm, peak) > math.dist((cx + R * math.cos(a0 - a / 2), cy + R * math.sin(a0 - a / 2)), peak):
        t = -1.0
    n = steps or max(6, int(a * 8) + 2)
    pts = [(cx + R * math.cos(a0 + t * a * i / n), cy + R * math.sin(a0 + t * a * i / n)) for i in range(n + 1)]
    pts[0], pts[-1] = A, B
    return pts


def lerp_angle(a, b, t):
    d = (b - a + math.pi) % (2 * math.pi) - math.pi
    return a + d * t


def builtin_stickman():
    """Pivot'un yerlesik varsayilan cop adami (nesne turu 1). Dosyada tanimi yoktur.
    12 parca: 0-1 govde, 2 boyun, 3 dolu kafa dairesi, 4/6 arka kol, 5/7 on kol, 8/10 ve 9/11 bacaklar.
    Uzunluklar Pivot'un kaydettigi varsayilanlar (32 32 33 20 38 38 40 40 50 50 50 50); siyah."""
    spec = [(0, 32, 14, 0), (1, 32, 14, 0), (2, 33, 14, 0), (3, 20, 20, 3), (2, 38, 14, 0), (2, 38, 14, 0),
            (5, 40, 14, 0), (6, 40, 14, 0), (0, 50, 14, 0), (0, 50, 14, 0), (9, 50, 14, 0), (10, 50, 14, 0)]
    segs = [Segment(parent=p, length=float(L), angle=0.0, width=float(w), kind=k, fill=1 if k == 3 else 0)
            for p, L, w, k in spec]
    return Figure("<yerlesik>", segs)


BUILTIN = builtin_stickman()


# ------------------------------------------------------------------ cizici
class Renderer:
    def __init__(self, anim, scale=1.0):
        self.a = anim
        self.k = scale
        self.W, self.H = int(anim.width * scale), int(anim.height * scale)
        self.bg_cache = {}
        self.sprite_cache = {}
        self.font_cache = {}

    def bg(self, idx):
        if idx not in self.bg_cache:
            if idx <= 0 or idx > len(self.a.backgrounds):
                self.bg_cache[idx] = Image.new("RGB", (self.W, self.H), (255, 255, 255))
            else:
                self.bg_cache[idx] = background_image(self.a.backgrounds[idx - 1][0], self.W, self.H)
        return self.bg_cache[idx]

    def font(self, size):
        size = max(4, min(400, int(size)))
        if size not in self.font_cache:
            self.font_cache[size] = ImageFont.truetype(FONT, size, layout_engine=ImageFont.Layout.BASIC)
        return self.font_cache[size]

    def sprite(self, fi, ii):
        key = (fi, ii)
        if key not in self.sprite_cache:
            try:
                im = Image.open(io.BytesIO(self.a.figures[fi].images[ii][2])).convert("RGBA")
                im.thumbnail((1200, 1200))
            except Exception:
                im = None
            self.sprite_cache[key] = im
        return self.sprite_cache[key]

    # kamera: dunya -> ekran
    def view(self, cam):
        W, H, k = self.a.width, self.a.height, self.k
        if cam is None:
            return lambda p: (p[0] * k, p[1] * k), k
        cx, cy = struct.unpack_from("<ff", cam, 0)
        rot = struct.unpack_from("<d", cam, 8)[0]
        zoom = struct.unpack_from("<f", cam, 16)[0] or 1.0
        ox, oy = W / 2 + cx, H / 2 + cy
        c, s = math.cos(-rot), math.sin(-rot)
        z = k / zoom

        def P(p):
            x, y = p[0] - ox, p[1] - oy
            return ((x * c - y * s) * z + W * k / 2, (x * s + y * c) * z + H * k / 2)
        return P, z

    def draw_instance(self, img, inst, P, z):
        a = self.a
        if inst.type_index < 1:
            return
        fi = inst.type_index - 2
        fig = a.figures[fi] if fi >= 0 else BUILTIN
        n = len(fig.segments)
        lengths = inst.lengths if inst.lengths else [s.length for s in fig.segments]
        pts = {0: (inst.x, inst.y)}
        for j, s in enumerate(fig.segments):
            px, py = pts[s.parent]
            L = lengths[j] * inst.scale
            pts[fig.end_joint(j)] = (px + L * math.cos(inst.angles[j]), py + L * math.sin(inst.angles[j]))
        bends = [0.0] * n
        if inst.values2:
            bends = list(inst.values2)
        else:
            for j, v in fig.extra_values:
                if j < n:
                    bends[j] = v
        over = inst.x24[:3] if inst.x24[3] else None
        opacity = (255 - inst.transparency) / 255
        if opacity <= 0.004:
            return
        layered = opacity < 0.996 or any(s.x28 or (s.x24 and s.x24 != b"\0\0\0\0") for s in fig.segments)
        if layered:
            layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(layer)
        else:
            d = ImageDraw.Draw(img)
        S = {j: P(p) for j, p in pts.items()}
        edge = getattr(fig, "_edge_map", None)
        if edge is None:                      # (eklem, eklem) -> segment: dolgu kenari bukulu segmenti izler
            edge = {}
            for j in range(n):
                edge.setdefault((fig.segments[j].parent, fig.end_joint(j)), (j, False))
                edge.setdefault((fig.end_joint(j), fig.segments[j].parent), (j, True))
            fig._edge_map = edge
        items = []
        if fig.draw_order:
            items = [(fig.draw_order[j], 0, j) for j in range(n)]
            items += [((fig.poly_order or [n + q for q in range(len(fig.polygons))])[q], 1, q)
                      for q in range(len(fig.polygons))]
            items.sort()
        else:
            items = [(j, 0, j) for j in range(n)] + [(n + q, 1, q) for q in range(len(fig.polygons))]
        for _, typ, j in items:
            if typ == 1:
                pg = fig.polygons[j]
                js = [v for v in pg.joints if v in S]
                q = []
                for i, u in enumerate(js):
                    v = js[(i + 1) % len(js)]
                    hit = edge.get((u, v))
                    if hit is not None and bends[hit[0]]:
                        sj, rev = hit
                        arc = arc_points(S[fig.segments[sj].parent], S[fig.end_joint(sj)], bends[sj])
                        if rev:
                            arc = arc[::-1]
                        q.extend(arc[:-1])
                    else:
                        q.append(S[u])
                if len(q) >= 3:
                    col = tuple(over) if over else pg.color
                    d.polygon(q, fill=col + ((255,) if layered else ()))
                continue
            s = fig.segments[j]
            A, B = S[s.parent], S[fig.end_joint(j)]
            w = s.width * inst.scale * z
            col = tuple(over) if over else s.color
            a0 = 255 - s.x28
            grad = s.x24 if (s.x24 and s.x24 != b"\0\0\0\0") else None
            if s.kind == 2:
                self.draw_sprite(img if not layered else layer, fi, s, A, B, inst)
                continue
            if s.kind == 5:
                if s.obj and s.obj[0] < len(fig.texts):
                    # yazinin sol alt kosesi parcanin basinda (kullanicinin AG_VS_MKR dosyasindaki yuz etiketleri boyle oturuyor)
                    K, nl = coz(fig.texts[s.obj[0]])
                    kk = math.dist(A, B) / max(s.length, 1e-6)
                    ca, sa = (B[0] - A[0]) / max(1e-6, s.length), (B[1] - A[1]) / max(1e-6, s.length)
                    h0 = 23 * nl
                    P = [[(A[0] + x * ca - (y - h0) * sa, A[1] + x * sa + (y - h0) * ca) for x, y in q] for q in K]
                    if P:
                        X, Y = [p[0] for q in P for p in q], [p[1] for q in P for p in q]
                        x0, y0 = max(-50, int(min(X)) - 1), max(-50, int(min(Y)) - 1)
                        w_, h_ = min(self.W * 3, int(max(X)) + 2) - x0, min(self.H * 3, int(max(Y)) + 2) - y0
                        if w_ > 0 and h_ > 0:
                            m = Image.new("1", (w_ * 3, h_ * 3), 0)
                            for q in P:                        # tek-cift: harfin ici bos kalir
                                if len(q) > 2:
                                    n_ = Image.new("1", (w_ * 3, h_ * 3), 0)
                                    ImageDraw.Draw(n_).polygon([((x - x0) * 3, (y - y0) * 3) for x, y in q], fill=1)
                                    m = ImageChops.logical_xor(m, n_)
                            (layer if layered else img).paste(col + ((a0,) if layered else ()), (x0, y0), m.convert("L").resize((w_, h_), Image.BOX))
                continue
            if s.kind in (1, 3, 4):
                m = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
                r = math.dist(A, B) / 2
                box = [m[0] - r - w / 2, m[1] - r - w / 2, m[0] + r + w / 2, m[1] + r + w / 2]
                fc = col if s.kind == 3 else ((255, 255, 255) if s.kind == 1 else None)
                if layered:
                    fc = fc + (a0,) if fc else None
                    oc = col + (a0,)
                else:
                    oc = col
                if fc is not None:
                    d.ellipse(box, fill=fc)
                    if fc[:3] != col[:3] and w >= 1:
                        d.ellipse(box, outline=oc, width=max(1, int(round(w))))
                elif w >= 0.5:
                    d.ellipse(box, outline=oc, width=max(1, int(round(w))))
                continue
            if w < 0.35:            # kalinlik 0 = gorunmez
                continue
            pl = arc_points(A, B, bends[j]) if bends[j] else [A, B]
            if grad is not None and layered:
                c2, a1 = tuple(grad[:3]), 255 - grad[3]
                N = 12
                for i in range(N):
                    t0, t1 = i / N, (i + 1) / N
                    u = (t0 + t1) / 2
                    cc = tuple(int(col[c] * (1 - u) + c2[c] * u) for c in range(3)) + (int(a0 * (1 - u) + a1 * u),)
                    p0 = (A[0] + (B[0] - A[0]) * t0, A[1] + (B[1] - A[1]) * t0)
                    p1 = (A[0] + (B[0] - A[0]) * t1, A[1] + (B[1] - A[1]) * t1)
                    self.line(d, [p0, p1], cc, w, square=True)
                continue
            cc = col + ((a0,) if layered else ())
            self.line(d, pl, cc, w, square=(s.kind == 6))
        if layered:
            if opacity < 0.996:
                al = layer.getchannel("A").point(lambda v: int(v * opacity))
                layer.putalpha(al)
            img.paste(layer, (0, 0), layer)

    @staticmethod
    def line(d, pl, col, w, square=False):
        wi = max(1, int(round(w)))
        if square:
            # kare uc: cizgiyi her iki yonde w/2 uzatilmis dikdortgen olarak ciz
            for p0, p1 in zip(pl, pl[1:]):
                dx, dy = p1[0] - p0[0], p1[1] - p0[1]
                L = math.hypot(dx, dy)
                if L < 1e-6:
                    ux, uy = 1.0, 0.0
                else:
                    ux, uy = dx / L, dy / L
                hw = w / 2
                nx, ny = -uy * hw, ux * hw
                a = (p0[0] - ux * hw, p0[1] - uy * hw)
                b = (p1[0] + ux * hw, p1[1] + uy * hw)
                d.polygon([(a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny),
                           (b[0] - nx, b[1] - ny), (a[0] - nx, a[1] - ny)], fill=col)
            return
        if len(pl) > 2:
            d.line(pl, fill=col, width=wi, joint="curve")
        elif w < 2 or math.dist(pl[0], pl[1]) < 1e-6:
            d.line(pl, fill=col, width=wi)
        else:                               # tam kalinlik (PIL capraz cizgiyi ince cizer, uclar boncuk gibi kalir)
            (x0, y0), (x1, y1) = pl
            k = w / 2 / math.dist(pl[0], pl[1])
            nx, ny = -(y1 - y0) * k, (x1 - x0) * k
            d.polygon([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)], fill=col)
        if w >= 2:
            r = w / 2
            for c in (pl[0], pl[-1]):
                d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=col)

    def draw_sprite(self, img, fi, s, A, B, inst):
        ii = inst.obj_byte if inst.obj_byte is not None else 0
        fig = self.a.figures[fi]
        if not fig.images:
            return
        im = self.sprite(fi, min(ii, len(fig.images) - 1) if s.obj is None else min(s.obj[0], len(fig.images) - 1))
        if im is None:
            return
        L = math.dist(A, B)
        if L < 2:
            return
        h = max(1, int(L * im.height / im.width))
        if L * h > 6e7:
            return
        spr = im.resize((max(1, int(L)), h), Image.BILINEAR)
        ang = math.degrees(math.atan2(B[1] - A[1], B[0] - A[0]))
        spr = spr.rotate(-ang, expand=True, resample=Image.BILINEAR)
        m = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
        if inst.transparency:
            op = (255 - inst.transparency) / 255
            spr.putalpha(spr.getchannel("A").point(lambda v: int(v * op)))
        img.paste(spr, (int(m[0] - spr.width / 2), int(m[1] - spr.height / 2)), spr)

    def render_state(self, frame, insts, cam):
        bg = self.bg(frame.background).copy()
        if frame.background2:
            t = min(1.0, frame.bg_mix / 255)
            bg = Image.blend(bg, self.bg(frame.background2), t)
        P, z = self.view(cam)
        for inst in insts:
            self.draw_instance(bg, inst, P, z)
        return bg


# ------------------------------------------------------------------ ara kareler
def interp_instance(i0, i1, t):
    import copy
    r = copy.copy(i0)
    r.angles = [lerp_angle(a, b, t) for a, b in zip(i0.angles, i1.angles)]
    r.x = i0.x + (i1.x - i0.x) * t
    r.y = i0.y + (i1.y - i0.y) * t
    r.scale = i0.scale + (i1.scale - i0.scale) * t
    r.transparency = int(round(i0.transparency + (i1.transparency - i0.transparency) * t))
    if i0.lengths and i1.lengths:
        r.lengths = [a + (b - a) * t for a, b in zip(i0.lengths, i1.lengths)]
    if i0.values2 and i1.values2:
        r.values2 = [a + (b - a) * t for a, b in zip(i0.values2, i1.values2)]
    return r


def interp_camera(c0, c1, t):
    if c0 is None and c1 is None:
        return None
    dflt = struct.pack("<ffdf", 0, 0, 0, 1)
    a = struct.unpack("<ffdf", c0 or dflt)
    b = struct.unpack("<ffdf", c1 or dflt)
    return struct.pack("<ffdf", *[x + (y - x) * t for x, y in zip(a, b)])


def timeline(anim):
    """(kare indeksi, ara adim, ara toplam) listesi: Pivot oynatirken gosterilen her goruntu."""
    out = []
    for k, fr in enumerate(anim.frames):
        steps = max(1, fr.tween)
        if k == len(anim.frames) - 1:
            steps = 1
        for s in range(steps):
            out.append((k, s, steps))
    return out


def state_at(anim, k, s, steps):
    fr = anim.frames[k]
    order = fr.order if fr.order is not None else list(range(len(fr.instances)))
    insts = [fr.instances[i] for i in order if i < len(fr.instances)]
    cam = fr.camera
    if s and k + 1 < len(anim.frames):
        t = s / steps
        nxt = {i.inst_id: i for i in anim.frames[k + 1].instances}
        insts = [interp_instance(i, nxt[i.inst_id], t)
                 if i.inst_id in nxt and nxt[i.inst_id].type_index == i.type_index else i for i in insts]
        cam = interp_camera(fr.camera, anim.frames[k + 1].camera, t)
    return fr, insts, cam


# ------------------------------------------------------------------ paralel cikti
_G = {}


def _init(path, scale, number):
    _G["a"] = Animation.load_piv(path)
    _G["r"] = Renderer(_G["a"], scale)
    _G["n"] = number


def _job(args):
    idx, k, s, steps, out = args
    fr, insts, cam = state_at(_G["a"], k, s, steps)
    img = _G["r"].render_state(fr, insts, cam)
    if _G["n"]:
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, 92, 13], fill=(0, 0, 0))
        d.text((3, 1), f"{k}" + (f"+{s}" if s else "") + f"  t{idx / 12:.1f}", fill=(255, 255, 0))
    img.save(out)
    return idx


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("piv")
    ap.add_argument("out")
    ap.add_argument("--olcek", type=float, default=1.0)
    ap.add_argument("--numara", action="store_true")
    ap.add_argument("--bas", type=int, default=0)
    ap.add_argument("--son", type=int, default=None)
    ap.add_argument("--is", type=int, default=os.cpu_count())
    ap.add_argument("--kareler", default=None, help="PNG karelerin yazilacagi klasor")
    args = ap.parse_args()
    anim = Animation.load_piv(args.piv)
    tl = [t for t in timeline(anim) if args.bas <= t[0] < (args.son or len(anim.frames))]
    tmp = args.kareler or tempfile.mkdtemp()
    os.makedirs(tmp, exist_ok=True)
    jobs = [(n, k, s, st, os.path.join(tmp, f"f{n:05d}.png")) for n, (k, s, st) in enumerate(tl)]
    with Pool(args.is_ if hasattr(args, "is_") else getattr(args, "is"), _init,
              (args.piv, args.olcek, args.numara)) as pool:
        for n, _ in enumerate(pool.imap_unordered(_job, jobs, chunksize=8)):
            if n % 200 == 0:
                print(f"{n}/{len(jobs)}", flush=True)
    if args.out.endswith(".mp4"):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(anim.fps or 12),
                        "-i", os.path.join(tmp, "f%05d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                        "-crf", "20", "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2", args.out], check=True)
    print("tamam", len(jobs), "goruntu")


if __name__ == "__main__":
    main()
