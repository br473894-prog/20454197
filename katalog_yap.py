import sys, math, io
import os; ROOT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ROOT)
from pivot_format import Animation
from PIL import Image, ImageDraw, ImageFont
a = Animation.load_piv(os.path.join(ROOT, 'ders', 'vfx_pack.piv'))
T = 240; S = 3  # tile, supersample
OUT = os.path.join(ROOT, 'ders', 'katalog') + os.sep
def text_of(raw):
    import struct
    n = struct.unpack_from('<I', raw, 0)[0]; p = 4 + 2*n + 1 + 4
    m = struct.unpack_from('<I', raw, p)[0]
    return raw[p+4:p+4+2*m].decode('utf-16-le', 'replace')
def tile(i, f):
    ang = [s.angle for s in f.segments]
    pts = f.joints((0, 0), ang)
    xs = [p[0] for p in pts.values()]; ys = [p[1] for p in pts.values()]
    pad = max((s.width for s in f.segments), default=1) / 2
    x0, x1, y0, y1 = min(xs)-pad, max(xs)+pad, min(ys)-pad, max(ys)+pad
    for s in f.segments:
        if s.kind == 1:
            pass
    k = min((T-30)/max(x1-x0, 1), (T-30)/max(y1-y0, 1), 4)
    im = Image.new('RGB', (T*S, T*S), (235, 235, 235)); d = ImageDraw.Draw(im)
    cx, cy = (x0+x1)/2, (y0+y1)/2
    P = lambda p: ((p[0]-cx)*k*S + T*S/2, (p[1]-cy)*k*S + T*S/2 + 8*S)
    order = sorted(range(len(f.segments)), key=lambda j: (f.draw_order[j] if f.draw_order else j))
    for pg in f.polygons:
        q = [P(pts[j]) for j in pg.joints if j in pts]
        if len(q) >= 3: d.polygon(q, fill=pg.color)
    imgs = list(f.images); txts = list(f.texts)
    for j in order:
        s = f.segments[j]
        a_, b_ = P(pts[s.parent]), P(pts[f.end_joint(j)])
        w = max(1, s.width*k*S)
        col = s.color
        if s.kind == 1:
            mx, my = (a_[0]+b_[0])/2, (a_[1]+b_[1])/2; r = math.dist(a_, b_)/2
            if s.fill: d.ellipse([mx-r-w/2, my-r-w/2, mx+r+w/2, my+r+w/2], fill=col)
            else: d.ellipse([mx-r, my-r, mx+r, my+r], outline=col, width=int(w))
        elif s.kind == 2 and s.obj and s.obj[0] < len(imgs):
            try:
                pic = Image.open(io.BytesIO(imgs[s.obj[0]][2])).convert('RGBA')
                pic.thumbnail((T*S-20, T*S-60)); im.paste(pic, (10, 40*S//3), pic)
            except Exception as e: d.text((10, 60), 'resim?', fill='red')
        elif s.kind == 5 and s.obj and s.obj[0] < len(txts):
            d.text((10, T*S/2), text_of(txts[s.obj[0]])[:30], fill=col, font=ImageFont.load_default(size=16*S))
        else:
            d.line([a_, b_], fill=col, width=int(w))
            r = w/2
            for c in (a_, b_): d.ellipse([c[0]-r, c[1]-r, c[0]+r, c[1]+r], fill=col)
            if s.kind in (3, 4, 6): d.text(((a_[0]+b_[0])/2, (a_[1]+b_[1])/2), str(s.kind), fill='magenta')
    im = im.resize((T, T), Image.LANCZOS)
    dd = ImageDraw.Draw(im); dd.rectangle([0, 0, T, 14], fill=(30, 30, 30))
    dd.text((3, 1), f'{i} {f.name[:30]}', fill=(255, 255, 0))
    return im
figs = a.figures
cols, rows = 8, 5
for p in range(0, len(figs), cols*rows):
    sheet = Image.new('RGB', (cols*T, rows*T), 'white')
    for n, i in enumerate(range(p, min(p+cols*rows, len(figs)))):
        try: t = tile(i, figs[i])
        except Exception as e:
            t = Image.new('RGB', (T, T), 'pink'); ImageDraw.Draw(t).text((3, 3), f'{i} ERR {e}'[:40], fill='black')
        sheet.paste(t, ((n % cols)*T, (n//cols)*T))
    sheet.save(OUT + f'katalog_{p//(cols*rows):02d}.png')
print('ok')
