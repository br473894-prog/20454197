"""
Pivot Animator 4/5 dosya okuyucu / yazici (.stk figur ve .piv animasyon).

Format, Pivot 5.2 ile gelen ornek dosyalardan bayt duzeyinde cozuldu.
Yazici, Pivot'un kendi run.piv ve archer_man.stk dosyalarini birebir
(bayt bayt) yeniden uretebiliyor -> bkz. test_roundtrip.py

Koordinatlar ekran koordinatidir (y asagi dogru artar). Acilar radyan ve
MUTLAK'tir: 0 = saga, -pi/2 = yukari, +pi/2 = asagi.

.stk  = b'z' + zlib( figur )
.piv  = zlib( 05 | genislik u32 | yukseklik u32 | gradyanlar | figurler | kareler | fps )

figur (bayrak 0xA8 surumu):
    u8  bayrak (0xA8)
    u16 segment sayisi
    her segment (23 bayt):
        u16 ebeveyn eklem   (segment i, eklem[ebeveyn] -> eklem[i+1] arasinda)
        f32 uzunluk
        f64 aci (radyan, mutlak)
        f32 kalinlik
        u8  tur  (0 = cizgi, 1 = daire)
        u8  dolgu (daire icin 1 = dolu)
        u8  R, u8 G, u8 B
    u16 0, u16 0 (poligon sayisi = 0)
    u16 x segment sayisi : cizim sirasi
"""
import math
import struct
import zlib
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

FIG_FLAGS = 0xA8


def wrap_angle(a: float) -> float:
    """Aciyi Pivot'un bekledigi (-pi, pi] araligina getirir.
    Pivot'un kendi dosyalarindaki tum acilar bu araliktadir; disindaki
    degerler karelerin bozuk (X isaretli) gorunmesine yol acar.
    Zaten aralikta olan degerlere dokunulmaz (bayt bayt ayni kalsin diye)."""
    if -math.pi < a <= math.pi:
        return a
    a = math.fmod(a + math.pi, 2 * math.pi)
    if a <= 0:
        a += 2 * math.pi
    return a - math.pi


@dataclass
class Segment:
    parent: int                 # baslangic ekleminin indeksi
    length: float
    angle: float                # radyan, mutlak
    width: float = 14.0
    kind: int = 0               # 0 cizgi, 1 daire
    fill: int = 0               # daire icin 1 = dolu
    color: Tuple[int, int, int] = (0, 0, 0)


@dataclass
class Figure:
    name: str
    segments: List[Segment]
    draw_order: Optional[List[int]] = None
    flags: int = FIG_FLAGS
    poly_header: bytes = b"\x00\x00\x00\x00"

    def order(self):
        return self.draw_order if self.draw_order is not None else list(range(len(self.segments)))

    # ---- ikili yazim -------------------------------------------------
    def to_bytes(self) -> bytes:
        n = len(self.segments)
        out = bytearray(struct.pack("<BH", self.flags, n))
        for s in self.segments:
            r, g, b = s.color
            out += struct.pack("<HfdfBBBBB", s.parent, s.length, s.angle, s.width,
                               s.kind, s.fill, r, g, b)
        out += self.poly_header
        order = self.order()
        assert sorted(order) == list(range(n)), "cizim sirasi 0..n-1 permutasyonu olmali"
        out += struct.pack(f"<{n}H", *order)
        return bytes(out)

    @staticmethod
    def from_bytes(raw: bytes, offset: int = 0, name: str = "") -> Tuple["Figure", int]:
        flags, n = struct.unpack_from("<BH", raw, offset)
        if flags != FIG_FLAGS:
            raise ValueError(f"desteklenmeyen figur bayragi 0x{flags:02x} (yalnizca 0xA8)")
        o = offset + 3
        segs = []
        for _ in range(n):
            p, L, a, w, k, f, r, g, b = struct.unpack_from("<HfdfBBBBB", raw, o)
            segs.append(Segment(p, L, a, w, k, f, (r, g, b)))
            o += 23
        poly = raw[o:o + 4]
        if poly[2:4] != b"\x00\x00":
            raise ValueError("poligonlu figurler desteklenmiyor")
        o += 4
        order = list(struct.unpack_from(f"<{n}H", raw, o))
        o += 2 * n
        return Figure(name, segs, order, flags, poly), o

    # ---- .stk ---------------------------------------------------------
    def save_stk(self, path: str):
        with open(path, "wb") as fh:
            fh.write(b"z" + zlib.compress(self.to_bytes(), 9))

    @staticmethod
    def load_stk(path: str) -> "Figure":
        data = open(path, "rb").read()
        if data[:1] != b"z":
            raise ValueError("eski (Pivot 2/3) stk bicimi desteklenmiyor")
        fig, _ = Figure.from_bytes(zlib.decompress(data[1:]))
        return fig

    # ---- geometri -----------------------------------------------------
    def joints(self, root_xy, angles, scale=1.0):
        """Verilen mutlak acilarla tum eklem konumlarini hesaplar."""
        pts = [None] * (len(self.segments) + 1)
        pts[0] = root_xy
        for i, s in enumerate(self.segments):
            px, py = pts[s.parent]
            L = s.length * scale
            pts[i + 1] = (px + L * math.cos(angles[i]), py + L * math.sin(angles[i]))
        return pts


@dataclass
class Instance:
    """Bir karede bir figurun durumu."""
    inst_id: int                # kareler boyunca ayni kalan benzersiz kimlik
    type_index: int             # figur listesindeki sira + 2 (0,1 yerlesik: 1 = kamera)
    angles: List[float]
    x: float
    y: float
    scale: float = 1.0
    pre: bytes = b"\x00" * 5    # olcekten sonraki 5 bayt (hep sifir)
    post: bytes = b"\x00" * 5   # u16 uzunluk-degisikligi sayisi (0) + 3 bayt

    def to_bytes(self) -> bytes:
        out = bytearray(struct.pack("<IHf", self.inst_id, self.type_index, self.scale))
        out += self.pre
        out += struct.pack(f"<{len(self.angles)}d", *(wrap_angle(a) for a in self.angles))
        out += struct.pack("<ff", self.x, self.y)
        out += self.post
        return bytes(out)


@dataclass
class Frame:
    instances: List[Instance]
    tween: int = 0              # sonraki kareye kadar ara kare sayisi
    head_rest: bytes = b"\x00\x00\x00\x00"
    order: Optional[List[int]] = None
    tail: int = 1

    def to_bytes(self) -> bytes:
        out = bytearray(struct.pack("<B", self.tween)) + self.head_rest
        out += struct.pack("<H", len(self.instances))
        for inst in self.instances:
            out += inst.to_bytes()
        order = self.order if self.order is not None else list(range(len(self.instances)))
        out += struct.pack(f"<{len(order)}H", *order)
        out += struct.pack("<B", self.tail)
        return bytes(out)


@dataclass
class Animation:
    width: int
    height: int
    figures: List[Figure]
    frames: List[Frame] = field(default_factory=list)
    fps: int = 16

    def type_index(self, fig: Figure) -> int:
        return self.figures.index(fig) + 2

    def to_bytes(self) -> bytes:
        out = bytearray(struct.pack("<BII", 5, self.width, self.height))
        out += struct.pack("<H", 1)                       # gradyan arka plan yok
        out += struct.pack("<H", len(self.figures) + 2)
        for fig in self.figures:
            out += fig.to_bytes()
            nm = fig.name.encode("latin-1")
            out += struct.pack("<B", len(nm)) + nm
        out += struct.pack("<I", len(self.frames))
        for fr in self.frames:
            out += fr.to_bytes()
        out += struct.pack("<BI", self.fps, 0)
        return bytes(out)

    def save_piv(self, path: str):
        with open(path, "wb") as fh:
            fh.write(zlib.compress(self.to_bytes(), 9))

    @staticmethod
    def from_bytes(raw: bytes) -> "Animation":
        ver, w, h, ngrad = struct.unpack_from("<BIIH", raw, 0)
        if ver != 5 or ngrad != 1:
            raise ValueError("yalnizca gradyansiz Pivot 5 animasyonlari okunur")
        o = 11
        nfig = struct.unpack_from("<H", raw, o)[0] - 2
        o += 2
        figs = []
        for _ in range(nfig):
            fig, o = Figure.from_bytes(raw, o)
            L = raw[o]
            fig.name = raw[o + 1:o + 1 + L].decode("latin-1")
            o += 1 + L
            figs.append(fig)
        nframes = struct.unpack_from("<I", raw, o)[0]
        o += 4
        frames = []
        for _ in range(nframes):
            tween = raw[o]
            head_rest = raw[o + 1:o + 5]
            ninst = struct.unpack_from("<H", raw, o + 5)[0]
            o += 7
            insts = []
            for _ in range(ninst):
                iid, tidx, sc = struct.unpack_from("<IHf", raw, o)
                o += 10
                pre = raw[o:o + 5]
                o += 5
                nseg = len(figs[tidx - 2].segments)
                ang = list(struct.unpack_from(f"<{nseg}d", raw, o))
                o += 8 * nseg
                x, y = struct.unpack_from("<ff", raw, o)
                o += 8
                if raw[o:o + 2] != b"\x00\x00":
                    raise ValueError("kare-ici uzunluk degisiklikleri desteklenmiyor")
                post = raw[o:o + 5]
                o += 5
                insts.append(Instance(iid, tidx, ang, x, y, sc, pre, post))
            order = list(struct.unpack_from(f"<{ninst}H", raw, o))
            o += 2 * ninst
            tail = raw[o]
            o += 1
            frames.append(Frame(insts, tween, head_rest, order, tail))
        fps, zero = struct.unpack_from("<BI", raw, o)
        o += 5
        if o != len(raw) or zero != 0:
            raise ValueError("beklenmeyen dosya sonu")
        return Animation(w, h, figs, frames, fps)

    @staticmethod
    def load_piv(path: str) -> "Animation":
        return Animation.from_bytes(zlib.decompress(open(path, "rb").read()))
