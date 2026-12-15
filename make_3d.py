"""
3D sahne + 360 derece donen kamera testi -> Pivot animasyonu.

Pivot 2D'dir; sahne burada gercek 3D olarak kurulur, her karede kamera
sahnenin etrafinda doner ve 3D cizgiler ekrana izdusurulur. Her 3D cizgi bir
Pivot parcasi olur (aci + kare-ici uzunluk). Perspektif icin her nesnenin
olcegi uzakliga gore ayarlanir: Pivot olcegi hem uzunluga hem kalinliga uygular.

    python3 make_3d.py   ->  cikti/kamera360.piv, cikti/onizleme_3d.gif
"""
import math
import os

from PIL import Image

from make_animation import (CAP, PANTS, PANTS_FAR, SHIRT, SHIRT_FAR, SHOE, SKIN,
                            SKIN_FAR, render)
from pivot_format import Animation, Figure, Frame, Instance, Segment

W, H = 640, 360
FPS = 16
FRAMES = 120                     # 7.5 sn, tam tur
CAM_R, CAM_H = 520.0, 230.0      # kamera yorunge yaricapi ve yuksekligi
TARGET = (0.0, 80.0, 0.0)
FOCAL = 430.0
CX, CY = W / 2, H / 2 + 20
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cikti")

# Pivot ornek dosyalarindaki gokyuzu gradyani (acik mavi -> beyaz)
SKY_GRADIENT = bytes.fromhex("03ebce87ffffffffff0000003f000000000000003f21297f3f")


# ---------------------------------------------------------------- 3D matematik
def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def add(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def mul(a, k): return (a[0] * k, a[1] * k, a[2] * k)
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def norm(a): return mul(a, 1.0 / math.sqrt(dot(a, a)))


class Camera:
    def __init__(self, theta):
        self.pos = (CAM_R * math.sin(theta), CAM_H, CAM_R * math.cos(theta))
        self.f = norm(sub(TARGET, self.pos))
        self.r = norm(cross(self.f, (0.0, 1.0, 0.0)))
        self.u = cross(self.r, self.f)

    def depth(self, p):
        return dot(sub(p, self.pos), self.f)

    def project(self, p):
        d = sub(p, self.pos)
        z = dot(d, self.f)
        return (CX + FOCAL * dot(d, self.r) / z, CY - FOCAL * dot(d, self.u) / z)


# ---------------------------------------------------------------- sahne nesneleri
class WireObject:
    """Kose + kenar listesiyle tanimli tel kafes. Pivot figuru bir agac oldugu icin
    her kenar, baslangic kosesinin eklemine baglanan ayri bir parca olur."""

    def __init__(self, name, verts, edges, color, width):
        self.name, self.verts, self.color, self.width = name, verts, color, width
        joint_of = {0: 0}
        self.plan = []                    # (ebeveyn eklem, baslangic kose, bitis kose)
        todo = list(edges)
        while todo:
            for k, (a, b) in enumerate(todo):
                if a in joint_of or b in joint_of:
                    if a not in joint_of:
                        a, b = b, a
                    self.plan.append((joint_of[a], a, b))
                    joint_of.setdefault(b, len(self.plan))
                    del todo[k]
                    break
            else:
                raise ValueError("kenarlar bagli degil")
        self.figure = None

    def center(self):
        n = len(self.verts)
        return tuple(sum(v[i] for v in self.verts) / n for i in range(3))

    def pose(self, cam):
        """(kok ekran konumu, olcek, acilar, uzunluklar)"""
        s = CAM_R / cam.depth(self.center())
        pts = [cam.project(v) for v in self.verts]
        ang, ln = [], []
        for _, a, b in self.plan:
            (x0, y0), (x1, y1) = pts[a], pts[b]
            ang.append(math.atan2(y1 - y0, x1 - x0))
            ln.append(math.hypot(x1 - x0, y1 - y0) / s)
        return pts[0], s, ang, ln

    def make_figure(self, cam):
        _, _, ang, ln = self.pose(cam)
        segs = [Segment(p, ln[i], ang[i], self.width, color=self.color)
                for i, (p, _, _) in enumerate(self.plan)]
        self.figure = Figure(self.name, segs)
        return self.figure


def box(name, cx, cz, sx, sy, sz, color, width=6, y0=0.0):
    v = [(cx + dx * sx / 2, y0 + dy * sy, cz + dz * sz / 2)
         for dy in (0, 1) for dz in (-1, 1) for dx in (-1, 1)]
    e = [(0, 1), (1, 3), (3, 2), (2, 0), (4, 5), (5, 7), (7, 6), (6, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    return WireObject(name, v, e, color, width)


def pyramid(name, cx, cz, base, height, color, width=6):
    b = base / 2
    v = [(cx - b, 0, cz - b), (cx + b, 0, cz - b), (cx + b, 0, cz + b), (cx - b, 0, cz + b),
         (cx, height, cz)]
    e = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)]
    return WireObject(name, v, e, color, width)


def grid(name, half=240, step=60, color=(120, 150, 120), width=2):
    n = 2 * half // step + 1
    v = [(-half + i * step, 0.0, -half + j * step) for j in range(n) for i in range(n)]
    e = []
    for j in range(n):
        for i in range(n):
            k = j * n + i
            if i + 1 < n:
                e.append((k, k + 1))
            if j + 1 < n:
                e.append((k, k + n))
    return WireObject(name, v, e, color, width)


# ---------------------------------------------------------------- 3D cop adam
# make_animation'daki figurle ayni parca yapisi (16 parca)
MAN_SEGS = [  # (ebeveyn eklem, kalinlik, tur, dolgu, renk)
    (0, 14, 0, 0, SHIRT), (1, 14, 0, 0, SHIRT), (2, 14, 0, 0, SKIN), (3, 20, 1, 1, SKIN),
    (2, 14, 0, 0, SHIRT_FAR), (2, 14, 0, 0, SHIRT), (5, 14, 0, 0, SKIN_FAR), (6, 14, 0, 0, SKIN),
    (0, 14, 0, 0, PANTS_FAR), (0, 14, 0, 0, PANTS), (9, 14, 0, 0, PANTS_FAR), (10, 14, 0, 0, PANTS),
    (11, 12, 0, 0, SHOE), (12, 12, 0, 0, SHOE), (3, 20, 1, 1, CAP), (3, 8, 0, 0, CAP),
]


def man_joints(t, cam):
    """Zamana gore 3D eklemler (adam +z yonune bakiyor, sag kolla el salliyor)."""
    bob = 2.0 * math.sin(t * 2 * math.pi * 2)
    hip = (0.0, 100.0 + bob, 0.0)
    J = {0: hip}
    J[1] = add(hip, (0, 32, 0))
    J[2] = add(J[1], (0, 32, 0))
    J[3] = add(J[2], (0, 33, 0))
    J[4] = add(J[3], mul(cam.u, -20))                 # kafa: ekranda hep tam daire
    J[5] = add(J[2], mul(norm((-0.35, -0.93, 0.08)), 38))     # sol ust kol
    J[6] = add(J[2], mul(norm((0.75, 0.6, 0.15)), 38))         # sag ust kol (yukarida)
    J[7] = add(J[5], mul(norm((-0.12, -0.98, 0.18)), 40))
    wave = math.radians(25 * math.sin(t * 2 * math.pi * 3))
    J[8] = add(J[6], mul(norm((math.sin(wave) * 0.9, math.cos(wave), 0.2)), 40))
    J[9] = add(hip, mul(norm((-0.18, -0.98, 0.0)), 50))
    J[10] = add(hip, mul(norm((0.18, -0.98, 0.0)), 50))
    J[11] = add(J[9], mul(norm((-0.02, -1, 0.0)), 50))
    J[12] = add(J[10], mul(norm((0.02, -1, 0.0)), 50))
    J[13] = add(J[11], (0, 0, 14))
    J[14] = add(J[12], (0, 0, 14))
    J[15] = add(J[3], mul(cam.u, 8))                  # sapka kubbesi
    J[16] = add(J[3], (0, -2, 28))                    # sapka siperligi (+z, ileri)
    return J


class Man:
    name = "adam3d"

    def __init__(self):
        self.variants = {}               # z-sirasi -> Figure

    def center(self):
        return (0.0, 100.0, 0.0)

    def pose(self, t, cam):
        J = man_joints(t, cam)
        s = CAM_R / cam.depth(self.center())
        pts = {k: cam.project(v) for k, v in J.items()}
        ang, ln, depth = [], [], []
        for i, (p, *_rest) in enumerate(MAN_SEGS):
            (x0, y0), (x1, y1) = pts[p], pts[i + 1]
            ang.append(math.atan2(y1 - y0, x1 - x0))
            ln.append(math.hypot(x1 - x0, y1 - y0) / s)
            depth.append(cam.depth(mul(add(J[p], J[i + 1]), 0.5)))
        # z-sirasi uzuv gruplariyla: uzak grup once (az sayida figur tipi yeter)
        groups = [(0, 1, 2), (4, 6), (5, 7), (8, 10, 12), (9, 11, 13), (3, 14), (15,)]
        gdepth = [sum(depth[i] for i in g) / len(g) for g in groups]
        gdepth[5] -= 30          # kafa govdenin onunde dursun
        order = sorted(range(len(groups)), key=lambda gi: -gdepth[gi])
        draw = [i for gi in order for i in groups[gi]]
        z = [0] * len(MAN_SEGS)
        for pos, i in enumerate(draw):
            z[i] = pos
        return pts[0], s, ang, ln, tuple(z)

    def figure_for(self, z, ang, ln):
        if z not in self.variants:
            segs = [Segment(p, ln[i], ang[i], w, kind=k, fill=f, color=c)
                    for i, (p, w, k, f, c) in enumerate(MAN_SEGS)]
            self.variants[z] = Figure(f"{self.name}_{len(self.variants) + 1}", segs, list(z))
        return self.variants[z]


# ---------------------------------------------------------------- animasyon
def build():
    floor = grid("zemin_izgara")
    objects = [
        box("kirmizi_kup", 140, 110, 70, 70, 70, (220, 50, 50)),
        pyramid("mavi_piramit", -150, 70, 90, 100, (40, 90, 220)),
        box("yesil_kule", 50, -160, 50, 160, 50, (40, 170, 70)),
        box("sari_kutu", -110, -120, 60, 30, 60, (230, 180, 0)),
    ]
    man = Man()
    cam0 = Camera(0.0)
    for o in [floor] + objects:
        o.make_figure(cam0)

    frames_data = []
    for k in range(FRAMES):
        theta = 2 * math.pi * k / FRAMES
        cam = Camera(theta)
        t = k / FPS
        items = []          # (derinlik, nesne-anahtari, figur, kok, olcek, acilar, uzunluklar)
        for o in objects:
            root, s, ang, ln = o.pose(cam)
            items.append((cam.depth(o.center()), o.name, o.figure, root, s, ang, ln))
        root, s, ang, ln, z = man.pose(t, cam)
        items.append((cam.depth(man.center()), "adam", man.figure_for(z, ang, ln), root, s, ang, ln))
        items.sort(key=lambda it: -it[0])                       # uzak once
        root, s, ang, ln = floor.pose(cam)
        items.insert(0, (0, floor.name, floor.figure, root, s, ang, ln))  # zemin hep en altta
        frames_data.append(items)

    figures = [floor.figure] + [o.figure for o in objects] + list(man.variants.values())
    anim = Animation(W, H, figures, fps=FPS, backgrounds=[(SKY_GRADIENT, "gokyuzu")])
    ids = {}
    for items in frames_data:
        insts = []
        for _, key, fig, (x, y), s, ang, ln in items:
            iid = ids.setdefault(fig.name, len(ids) + 1)
            insts.append(Instance(iid, anim.type_index(fig), ang, x, y, s, lengths=ln))
        anim.frames.append(Frame(insts, background=1))
    return anim


def sky_image(ss=2):
    img = Image.new("RGB", (W * ss, H * ss))
    top, bottom = (135, 206, 235), (255, 255, 255)
    for yy in range(H * ss):
        t = yy / (H * ss - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        img.paste(c, (0, yy, W * ss, yy + 1))
    return img


def main():
    os.makedirs(OUT, exist_ok=True)
    anim = build()
    path = os.path.join(OUT, "kamera360.piv")
    anim.save_piv(path)
    assert Animation.load_piv(path).to_bytes() == anim.to_bytes()
    frames = render(anim, background=sky_image())
    frames[0].save(os.path.join(OUT, "onizleme_3d.gif"), save_all=True, append_images=frames[1:],
                   duration=int(1000 / FPS), loop=0, optimize=True)
    print(f"{len(anim.frames)} kare, {len(anim.figures)} figur tipi "
          f"({len([f for f in anim.figures if f.name.startswith('adam3d')])} adam z-varyanti)")


if __name__ == "__main__":
    main()
