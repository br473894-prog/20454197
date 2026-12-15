"""
Ornek Pivot figuru (.stk) ve animasyonu (.piv) uretir, bir de GIF onizleme cizer.

    python3 make_animation.py

Cikti: cikti/coparkadas.stk, cikti/zemin.stk, cikti/gunes.stk,
       cikti/coparkadas_animasyon.piv, cikti/onizleme.gif
"""
import math
import os

from PIL import Image, ImageDraw

from pivot_format import Animation, Figure, Frame, Instance, Segment, wrap_angle

D = math.radians
W, H = 640, 360
GROUND_Y = 320
FPS = 16
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cikti")

# ---------------------------------------------------------------- renkler
SHIRT, SHIRT_FAR = (220, 50, 50), (175, 35, 35)
SKIN, SKIN_FAR = (255, 205, 160), (228, 178, 138)
PANTS, PANTS_FAR = (40, 70, 150), (28, 52, 118)
SHOE = (40, 40, 40)
CAP = (30, 144, 255)

# ---------------------------------------------------------------- figurler
# segment indeksleri
TORSO1, TORSO2, NECK, HEAD = 0, 1, 2, 3
UARM_F, UARM_N, FARM_F, FARM_N = 4, 5, 6, 7
THIGH_F, THIGH_N, SHIN_F, SHIN_N = 8, 9, 10, 11
SHOE_F, SHOE_N, CAP_DOME, CAP_BRIM = 12, 13, 14, 15


def make_man() -> Figure:
    s = [None] * 16
    s[TORSO1] = Segment(0, 32, D(-90), 14, color=SHIRT)
    s[TORSO2] = Segment(1, 32, D(-90), 14, color=SHIRT)
    s[NECK] = Segment(2, 33, D(-90), 14, color=SKIN)
    s[HEAD] = Segment(3, 20, D(90), 20, kind=1, fill=1, color=SKIN)
    s[UARM_F] = Segment(2, 38, D(110), 14, color=SHIRT_FAR)
    s[UARM_N] = Segment(2, 38, D(70), 14, color=SHIRT)
    s[FARM_F] = Segment(5, 40, D(95), 14, color=SKIN_FAR)
    s[FARM_N] = Segment(6, 40, D(85), 14, color=SKIN)
    s[THIGH_F] = Segment(0, 50, D(100), 14, color=PANTS_FAR)
    s[THIGH_N] = Segment(0, 50, D(80), 14, color=PANTS)
    s[SHIN_F] = Segment(9, 50, D(95), 14, color=PANTS_FAR)
    s[SHIN_N] = Segment(10, 50, D(85), 14, color=PANTS)
    s[SHOE_F] = Segment(11, 14, D(0), 12, color=SHOE)
    s[SHOE_N] = Segment(12, 14, D(0), 12, color=SHOE)
    s[CAP_DOME] = Segment(3, 8, D(-90), 20, kind=1, fill=1, color=CAP)
    s[CAP_BRIM] = Segment(3, 28, D(0), 8, color=CAP)
    order = [UARM_F, FARM_F, THIGH_F, SHIN_F, SHOE_F, TORSO1, TORSO2, NECK, HEAD,
             CAP_DOME, CAP_BRIM, THIGH_N, SHIN_N, SHOE_N, UARM_N, FARM_N]
    # Pivot her parcanin z-sirasini saklar: z[parca] = cizim sirasindaki yeri
    z = [0] * len(s)
    for pos, seg in enumerate(order):
        z[seg] = pos
    return Figure("coparkadas", s, z)


def make_ground() -> Figure:
    return Figure("zemin", [Segment(0, 720, 0.0, 10, color=(70, 160, 70))])


SUN_RAYS = 8


def make_sun() -> Figure:
    yellow, orange = (255, 215, 0), (255, 160, 0)
    segs = [Segment(0, 25, D(-90), 2, color=yellow),            # gizli tasiyici
            Segment(1, 50, D(90), 6, kind=1, fill=1, color=yellow)]  # merkezi kokte daire
    for k in range(SUN_RAYS):
        segs.append(Segment(0, 52, wrap_angle(D(k * 360 / SUN_RAYS)), 5, color=orange))
    order = list(range(2, 2 + SUN_RAYS)) + [0, 1]
    z = [0] * len(segs)
    for pos, seg in enumerate(order):
        z[seg] = pos
    return Figure("gunes", segs, z)


# ---------------------------------------------------------------- pozlar
def pose(torso=-90, tilt=0,
         uarm_f=105, elbow_f=15, uarm_n=75, elbow_n=15,
         thigh_f=95, knee_f=5, thigh_n=85, knee_n=5,
         spin=0):
    """Derece cinsinden 'insan dostu' poz -> mutlak radyan aci listesi."""
    a = [0.0] * 16
    a[TORSO1] = torso
    a[TORSO2] = torso
    a[NECK] = torso + tilt
    a[HEAD] = a[NECK] + 180
    a[CAP_DOME] = a[NECK]
    a[CAP_BRIM] = a[NECK] + 90
    a[UARM_F], a[FARM_F] = uarm_f, uarm_f - elbow_f
    a[UARM_N], a[FARM_N] = uarm_n, uarm_n - elbow_n
    a[THIGH_F], a[SHIN_F] = thigh_f, thigh_f + knee_f
    a[THIGH_N], a[SHIN_N] = thigh_n, thigh_n + knee_n
    a[SHOE_F] = a[SHIN_F] - 90
    a[SHOE_N] = a[SHIN_N] - 90
    return [wrap_angle(D(v + spin)) for v in a]


POSE_KEYS = ["torso", "tilt", "uarm_f", "elbow_f", "uarm_n", "elbow_n",
             "thigh_f", "knee_f", "thigh_n", "knee_n"]
STAND = dict(torso=-90, tilt=0, uarm_f=100, elbow_f=10, uarm_n=80, elbow_n=10,
             thigh_f=95, knee_f=0, thigh_n=85, knee_n=0)


def lerp(a, b, t):
    return a + (b - a) * t


def ease(t):
    return 0.5 - 0.5 * math.cos(math.pi * max(0.0, min(1.0, t)))


def mix(p, q, t):
    return {k: lerp(p[k], q[k], t) for k in POSE_KEYS}


def walk_pose(phase):
    s, c = math.sin(phase), math.cos(phase)
    sf, cf = math.sin(phase + math.pi), math.cos(phase + math.pi)
    return dict(
        torso=-84, tilt=-4,
        thigh_n=90 - 30 * s, knee_n=8 + 55 * max(0.0, c) ** 1.4,
        thigh_f=90 - 30 * sf, knee_f=8 + 55 * max(0.0, cf) ** 1.4,
        uarm_n=90 + 32 * s, elbow_n=25 + 20 * max(0.0, -s),
        uarm_f=90 + 32 * sf, elbow_f=25 + 20 * max(0.0, -sf),
    )


MAN = make_man()


def feet_bottom(angles, scale=1.0):
    """Kok (0,0) iken ayakkabilarin en alt noktasi (kalinlik dahil)."""
    pts = MAN.joints((0.0, 0.0), angles, scale)
    ys = [pts[SHIN_F + 1][1], pts[SHIN_N + 1][1], pts[SHOE_F + 1][1], pts[SHOE_N + 1][1]]
    return max(ys) + 6  # ayakkabi kalinliginin yarisi


def grounded_root_y(angles):
    return GROUND_Y - 5 - feet_bottom(angles)


# ---------------------------------------------------------------- sahne
def build_keyposes():
    """Her kare icin (x, y, acilar) uretir."""
    frames = []

    # 1) Soldan yururek giris: 40 kare (2.5 adim dongusu)
    walk_frames, cycle = 40, 16
    x0, step_px = -120.0, 11.5
    for i in range(walk_frames):
        p = walk_pose(2 * math.pi * i / cycle)
        ang = pose(**p)
        frames.append((x0 + step_px * i, grounded_root_y(ang), ang))
    x = x0 + step_px * walk_frames

    # 2) Durma: 6 karede yurumeden ayakta durmaya gecis
    last = walk_pose(2 * math.pi * walk_frames / cycle)
    for i in range(1, 7):
        t = ease(i / 6)
        p = mix(last, STAND, t)
        ang = pose(**p)
        x += step_px * (1 - t) * 0.8
        frames.append((x, grounded_root_y(ang), ang))

    # 3) El sallama: 26 kare
    wave_up = dict(STAND, uarm_n=-50, elbow_n=40, tilt=-6, uarm_f=105)
    for i in range(1, 7):
        p = mix(STAND, wave_up, ease(i / 6))
        ang = pose(**p)
        frames.append((x, grounded_root_y(ang), ang))
    for i in range(20):
        p = dict(wave_up, elbow_n=40 + 35 * math.sin(2 * math.pi * i / 6.5))
        ang = pose(**p)
        frames.append((x, grounded_root_y(ang), ang))
    last = p

    # 4) Comelme (hazirlik): 8 kare
    crouch = dict(torso=-70, tilt=-10, uarm_f=150, elbow_f=-20, uarm_n=140, elbow_n=-20,
                  thigh_f=30, knee_f=115, thigh_n=25, knee_n=118)
    for i in range(1, 9):
        p = mix(last, crouch, ease(i / 8))
        ang = pose(**p)
        frames.append((x, grounded_root_y(ang), ang))

    # 5) Ziplayip one takla: 18 kare havada
    air = 18
    base_y = grounded_root_y(pose(**STAND))
    tuck = dict(torso=-60, tilt=-20, uarm_f=60, elbow_f=60, uarm_n=50, elbow_n=60,
                thigh_f=-10, knee_f=150, thigh_n=-15, knee_n=150)
    reach = dict(torso=-90, tilt=0, uarm_f=-80, elbow_f=0, uarm_n=-100, elbow_n=0,
                 thigh_f=95, knee_f=5, thigh_n=85, knee_n=5)
    land_x = x + 120
    for i in range(1, air + 1):
        t = i / air
        if t < 0.25:
            p = mix(reach, tuck, ease(t / 0.25))
        elif t < 0.75:
            p = tuck
        else:
            p = mix(tuck, STAND, ease((t - 0.75) / 0.25))
        spin = 360 * ease(min(1.0, max(0.0, (t - 0.1) / 0.8)))
        ang = pose(**p, spin=spin)
        height = 150 * 4 * t * (1 - t)
        frames.append((lerp(x, land_x, t), base_y - height, ang))
    x = land_x

    # 6) Inis: dizleri bukup toparlanma (8 kare)
    land = dict(crouch, uarm_f=60, uarm_n=40, elbow_f=10, elbow_n=10)
    for i in range(1, 9):
        t = i / 8
        p = mix(STAND, land, math.sin(math.pi * t) * 0.8)
        ang = pose(**p)
        frames.append((x, grounded_root_y(ang), ang))

    # 7) "Ta-da!" pozu + selam: 22 kare
    tada = dict(STAND, uarm_f=-140, elbow_f=-10, uarm_n=-40, elbow_n=10, tilt=-8,
                thigh_f=105, thigh_n=75)
    for i in range(1, 7):
        p = mix(STAND, tada, ease(i / 6))
        ang = pose(**p)
        frames.append((x, grounded_root_y(ang), ang))
    for _ in range(8):
        frames.append(frames[-1])
    bow = dict(STAND, torso=-20, tilt=10, uarm_f=170, elbow_f=-10, uarm_n=40, elbow_n=60)
    for i in range(1, 9):
        p = mix(tada, bow, ease(i / 8)) if i <= 4 else mix(bow, STAND, ease((i - 4) / 4))
        ang = pose(**p)
        frames.append((x, grounded_root_y(ang), ang))
    return frames


def build_animation():
    man, ground, sun = MAN, make_ground(), make_sun()
    anim = Animation(W, H, [ground, sun, man], fps=FPS)
    man_frames = build_keyposes()
    sun_x, sun_y = 565.0, 70.0
    for i, (x, y, ang) in enumerate(man_frames):
        rot = D(1.5 * i)
        sun_ang = [D(-90), D(90)] + [wrap_angle(D(k * 360 / SUN_RAYS) + rot) for k in range(SUN_RAYS)]
        anim.frames.append(Frame([
            Instance(1, anim.type_index(ground), [0.0], -40.0, GROUND_Y, 1.0),
            Instance(2, anim.type_index(sun), sun_ang, sun_x, sun_y, 1.0),
            Instance(3, anim.type_index(man), ang, x, y, 1.0),
        ]))
    return anim


# ---------------------------------------------------------------- onizleme
def render(anim: Animation, ss=2, background=None):
    """Pivot'a yakin bir gorunumle kareleri cizer (yuvarlak uclu kalin cizgiler)."""
    images = []
    for fr in anim.frames:
        img = (background.copy() if background is not None
               else Image.new("RGB", (anim.width * ss, anim.height * ss), (255, 255, 255)))
        dr = ImageDraw.Draw(img)
        for idx in (fr.order or range(len(fr.instances))):
            inst = fr.instances[idx]
            fig = anim.figures[inst.type_index - 2]
            pts = fig.joints((inst.x, inst.y), inst.angles, inst.scale, inst.lengths)
            z = fig.draw_order or list(range(len(fig.segments)))
            for si in sorted(range(len(fig.segments)), key=lambda k: z[k]):
                seg = fig.segments[si]
                (x0, y0), (x1, y1) = pts[seg.parent], pts[fig.end_joint(si)]
                w = seg.width * inst.scale
                if seg.kind == 1:
                    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                    r = (inst.lengths[si] if inst.lengths else seg.length) * inst.scale / 2
                    if seg.fill:
                        R = (r + w / 2) * ss
                        dr.ellipse([cx * ss - R, cy * ss - R, cx * ss + R, cy * ss + R], fill=seg.color)
                    else:
                        R = r * ss
                        dr.ellipse([cx * ss - R, cy * ss - R, cx * ss + R, cy * ss + R],
                                   outline=seg.color, width=max(1, int(w * ss)))
                else:
                    ww = max(1, int(round(w * ss)))
                    dr.line([x0 * ss, y0 * ss, x1 * ss, y1 * ss], fill=seg.color, width=ww)
                    rr = ww / 2
                    for (px, py) in ((x0, y0), (x1, y1)):
                        dr.ellipse([px * ss - rr, py * ss - rr, px * ss + rr, py * ss + rr], fill=seg.color)
        images.append(img.resize((anim.width, anim.height), Image.LANCZOS))
    return images


def main():
    os.makedirs(OUT, exist_ok=True)
    anim = build_animation()
    for fig in anim.figures:
        fig.save_stk(os.path.join(OUT, fig.name + ".stk"))
    piv_path = os.path.join(OUT, "coparkadas_animasyon.piv")
    anim.save_piv(piv_path)

    # dogrulama: yazilan dosyalari geri oku, bayt bayt ayni mi?
    back = Animation.load_piv(piv_path)
    assert back.to_bytes() == anim.to_bytes()
    for fig in anim.figures:
        assert Figure.load_stk(os.path.join(OUT, fig.name + ".stk")).to_bytes() == fig.to_bytes()

    # teshis icin sade surum: tek figur (yalnizca adam), ilk 40 kare (yuruyus)
    simple = Animation(W, H, [MAN], fps=FPS)
    for fr in anim.frames[:40]:
        man = fr.instances[2]
        simple.frames.append(Frame([Instance(1, 2, man.angles, man.x, man.y, 1.0)]))
    simple.save_piv(os.path.join(OUT, "test_sadece_adam.piv"))

    # en sade surum: tek kare, ayakta duran adam
    stand = pose(**STAND)
    one = Animation(W, H, [MAN], fps=FPS)
    one.frames.append(Frame([Instance(1, 2, stand, 320.0, grounded_root_y(stand), 1.0)]))
    one.save_piv(os.path.join(OUT, "test_tek_kare.piv"))

    frames = render(anim)
    frames[0].save(os.path.join(OUT, "onizleme.gif"), save_all=True, append_images=frames[1:],
                   duration=int(1000 / FPS), loop=0, optimize=True)
    print(f"{len(anim.frames)} kare, {len(anim.frames) / FPS:.1f} sn -> {OUT}")


if __name__ == "__main__":
    main()
