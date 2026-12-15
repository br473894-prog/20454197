"""
Pivot Animator 5 dosya okuyucu / yazici (.stk figur ve .piv animasyon).

Format, Pivot 5.2'nin kendi kayit kodundan (pivot.exe makine kodu) ve ornek
dosyalarindan cozuldu. Yazici, Pivot'un ornek dosyalarini bayt bayt ayni
yeniden uretir -> bkz. test_roundtrip.py

Koordinatlar ekran koordinatidir (y asagi dogru artar). Acilar radyan ve
MUTLAK'tir: 0 = saga, -pi/2 = yukari, +pi/2 = asagi.

.stk  = b'z' + zlib( figur )
.piv  = zlib( u8 5 | u32 genislik | u32 yukseklik
              | u16 arkaplan+1 | arkaplanlar
              | u16 figur+2   | figurler (figur + u8 uzunluklu isim)
              | u32 kare sayisi | kareler
              | u32 fps | u8 0 )

FIGUR
    u8  bayraklar  -- her bit "bu alan tum parcalarda varsayilan, YAZILMADI" demek:
          0x01 tur baytı yok (hepsi cizgi)      0x02 dolgu baytı yok
          0x04 renk yok (hepsi siyah)           0x08 0x28 baytı yok
          0x10 cizim sirasi yok (sirali)        0x20 cocuk eklem yok (= i+1)
          0x40 figur sonunda ek blok VAR        0x80 0x24 blogu yok
    u16 parca sayisi
    her parca:
        u16 ebeveyn eklem   [u16 cocuk eklem]   f32 uzunluk   f64 aci   f32 kalinlik
        [u8 tur] [u8 dolgu] [3 bayt RGB] [u8 x28] [u8 var? + 3 bayt + u8]
    u16 sifir-olmayan ek deger sayisi + (u16 indeks, f64)...
    u16 ek nesne sayisi (desteklenmiyor, 0 olmali)
    [u16 x parca : her parcanin cizim sirasi (z)]
    [f32, 3 bayt, u8 : 0x40 ise]
"""
import math
import struct
import zlib
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

# bayrak bitleri
F_NO_KIND, F_NO_FILL, F_NO_COLOR, F_NO_X28 = 0x01, 0x02, 0x04, 0x08
F_NO_ORDER, F_NO_CHILD, F_EXTRA, F_NO_X24 = 0x10, 0x20, 0x40, 0x80


def wrap_angle(a: float) -> float:
    """Aciyi (-pi, pi] araligina getirir (Pivot arayuzunun urettigi gibi).
    Zaten aralikta olan degerlere dokunulmaz."""
    if -math.pi < a <= math.pi:
        return a
    a = math.fmod(a + math.pi, 2 * math.pi)
    if a <= 0:
        a += 2 * math.pi
    return a - math.pi


class Reader:
    def __init__(self, raw: bytes, pos: int = 0):
        self.raw, self.pos = raw, pos

    def take(self, fmt: str):
        v = struct.unpack_from("<" + fmt, self.raw, self.pos)
        self.pos += struct.calcsize("<" + fmt)
        return v if len(v) > 1 else v[0]

    def arr(self, ch: str, n: int) -> list:
        v = list(struct.unpack_from(f"<{n}{ch}", self.raw, self.pos))
        self.pos += struct.calcsize(f"<{n}{ch}")
        return v

    def bytes(self, n: int) -> bytes:
        b = self.raw[self.pos:self.pos + n]
        if len(b) != n:
            raise ValueError("dosya beklenenden kisa")
        self.pos += n
        return b


@dataclass
class Segment:
    parent: int                 # baslangic ekleminin indeksi
    length: float
    angle: float                # radyan, mutlak
    width: float = 14.0
    kind: int = 0               # 0 cizgi, 1 daire
    fill: int = 0               # daire icin 1 = dolu
    color: Tuple[int, int, int] = (0, 0, 0)
    child: Optional[int] = None  # None = i+1 (normal)
    x28: int = 0
    x24: Optional[bytes] = None  # 4 bayt (3 + 1) ya da None
    obj: Optional[Tuple[int, int, int]] = None   # tur 2 (resim) / 5 (yazi): (indeks, u8, u8)


def read_text_object(r: "Reader") -> bytes:
    """Pivot yazi nesnesi (tur 5): ham baytlari dondurur (yalnizca uzunlugu cozulur).
    u32+UTF16 yazi tipi | u8 stil | u32 boyut | u32+UTF16 metin | u8 yol sayisi + yollar |
    bos olmayan her harf icin 8 bayt konum.  Yol: u32 nokta; 4 bitlik kodlar (bayt basina 2);
    veri: kod 3 -> yok, 4/5 -> 4 bayt, digerleri -> 8 bayt (egri kontrol noktalari kod 0)."""
    start = r.pos
    r.bytes(2 * r.take("I"))
    r.take("B")
    r.take("I")
    text = r.bytes(2 * r.take("I")).decode("utf-16-le", "replace")
    counts = []
    for _ in range(r.take("B")):
        n = r.take("I")
        codes = [0] * n
        i = 0
        while i < n:
            b = r.take("B")
            shift = 0
            while i < n and shift < 8:
                c = (b >> shift) & 0xF
                codes[i] = c
                i += 3 if c == 2 else 1
                shift += 4
        for c in codes:
            r.bytes(0 if c == 3 else 4 if c in (4, 5) else 8)
        counts.append(n)
    uniq = []
    for ch in text:
        if ch not in uniq:
            uniq.append(ch)
    for ch in text:
        k = uniq.index(ch)
        if k < len(counts) and counts[k] > 0:
            r.bytes(8)
    return r.raw[start:r.pos]


@dataclass
class Polygon:
    """Eklemler arasini dolduran sekil."""
    joints: List[int]
    color: Tuple[int, int, int]
    flag: int = 0

    def to_bytes(self) -> bytes:
        return (struct.pack("<H", len(self.joints)) + bytes(self.color) + bytes([self.flag])
                + struct.pack(f"<{len(self.joints)}H", *self.joints))

    @staticmethod
    def read(r: "Reader") -> "Polygon":
        n = r.take("H")
        color = tuple(r.bytes(3))
        flag = r.take("B")
        return Polygon(r.arr("H", n), color, flag)


@dataclass
class Figure:
    name: str
    segments: List[Segment]
    draw_order: Optional[List[int]] = None   # her parcanin z-sirasi; None = sirali
    extra_values: List[Tuple[int, float]] = field(default_factory=list)
    tail: Optional[bytes] = None              # 0x40 blogu (8 bayt)
    images: List[Tuple[float, float, bytes]] = field(default_factory=list)   # gomulu resimler
    texts: List[bytes] = field(default_factory=list)                         # yazi nesneleri (ham)
    polygons: List["Polygon"] = field(default_factory=list)
    poly_order: Optional[List[int]] = None

    def has_objects(self):
        return any(s.kind in (2, 5) for s in self.segments)

    def flags(self) -> int:
        """Pivot'un kendi hesapladigi sekilde bayraklari uretir."""
        segs = self.segments
        f = 0
        if all(s.kind == 0 for s in segs):
            f |= F_NO_KIND
        if all(s.fill == 0 for s in segs):
            f |= F_NO_FILL
        if all(tuple(s.color) == (0, 0, 0) for s in segs):
            f |= F_NO_COLOR
        if all(s.x28 == 0 for s in segs):
            f |= F_NO_X28
        if (self.draw_order is None or list(self.draw_order) == list(range(len(segs)))) \
                and not self.polygons:
            f |= F_NO_ORDER
        if all(s.child is None or s.child == i + 1 for i, s in enumerate(segs)):
            f |= F_NO_CHILD
        if self.tail is not None:
            f |= F_EXTRA
        if all(s.x24 is None for s in segs):
            f |= F_NO_X24
        return f

    def to_bytes(self, base: int = 0) -> bytes:
        """base: bu figurun tum akistaki (sikistirilmamis) baslangic konumu (resimler icin)."""
        f = self.flags()
        n = len(self.segments)
        out = bytearray(struct.pack("<BH", f, n))
        for i, s in enumerate(self.segments):
            out += struct.pack("<H", s.parent)
            if not f & F_NO_CHILD:
                out += struct.pack("<H", i + 1 if s.child is None else s.child)
            out += struct.pack("<fdf", s.length, s.angle, s.width)
            if not f & F_NO_KIND:
                out += bytes([s.kind])
            if not f & F_NO_FILL:
                out += bytes([s.fill])
            if not f & F_NO_COLOR:
                out += bytes(s.color)
            if not f & F_NO_X28:
                out += bytes([s.x28])
            if not f & F_NO_X24:
                out += b"\x00" if s.x24 is None else b"\x01" + s.x24
            if s.kind in (2, 5):
                out += struct.pack("<HBB", *s.obj)
        out += struct.pack("<H", len(self.extra_values))
        for idx, val in self.extra_values:
            out += struct.pack("<Hd", idx, val)
        if any(s.kind == 2 for s in self.segments):
            out += struct.pack("<H", len(self.images))
            for a, b, blob in self.images:
                out += struct.pack("<dd", a, b)
                end = base + len(out) + 8 + len(blob)
                out += struct.pack("<Q", end) + blob
        if any(s.kind == 5 for s in self.segments):
            out += struct.pack("<H", len(self.texts))
            for tx in self.texts:
                out += tx
        out += struct.pack("<H", len(self.polygons))
        for pg in self.polygons:
            out += pg.to_bytes()
        if not f & F_NO_ORDER:
            order = list(self.draw_order)
            out += struct.pack(f"<{n}H", *order)
            out += struct.pack(f"<{len(self.polygons)}H", *(self.poly_order or []))
        if f & F_EXTRA:
            out += self.tail
        return bytes(out)

    @staticmethod
    def read(r: Reader, name: str = "") -> "Figure":
        f, n = r.take("BH")
        segs = []
        for i in range(n):
            parent = r.take("H")
            child = None if f & F_NO_CHILD else r.take("H")
            L, a, w = r.take("fdf")
            kind = 0 if f & F_NO_KIND else r.take("B")
            fill = 0 if f & F_NO_FILL else r.take("B")
            color = (0, 0, 0) if f & F_NO_COLOR else tuple(r.bytes(3))
            x28 = 0 if f & F_NO_X28 else r.take("B")
            x24 = None
            if not f & F_NO_X24 and r.take("B"):
                x24 = r.bytes(4)
            obj = r.take("HBB") if kind in (2, 5) else None
            if child == i + 1:
                child = None
            segs.append(Segment(parent, L, a, w, kind, fill, color, child, x28, x24, obj))
        extra = [r.take("Hd") for _ in range(r.take("H"))]
        images = []
        if any(sg.kind == 2 for sg in segs):
            for _ in range(r.take("H")):
                a, b = r.take("dd")
                end = r.take("Q")
                images.append((a, b, r.bytes(end - r.pos)))
        texts = []
        if any(sg.kind == 5 for sg in segs):
            texts = [read_text_object(r) for _ in range(r.take("H"))]
        polys = [Polygon.read(r) for _ in range(r.take("H"))]
        order = poly_order = None
        if not f & F_NO_ORDER:
            order = r.arr("H", n)
            poly_order = r.arr("H", len(polys))
        tail = r.bytes(8) if f & F_EXTRA else None
        return Figure(name, segs, order, extra, tail, images, texts, polys, poly_order)

    # ---- .stk ---------------------------------------------------------
    def save_stk(self, path: str):
        with open(path, "wb") as fh:
            fh.write(b"z" + zlib.compress(self.to_bytes(), 9))

    @staticmethod
    def load_stk(path: str) -> "Figure":
        data = open(path, "rb").read()
        if data[:1] != b"z":
            raise ValueError("eski (Pivot 2/3) stk bicimi desteklenmiyor")
        return Figure.read(Reader(zlib.decompress(data[1:])))

    # ---- geometri -----------------------------------------------------
    def joints(self, root_xy, angles, scale=1.0, lengths=None):
        """Verilen mutlak acilarla tum eklem konumlarini hesaplar."""
        pts = {0: root_xy}
        for i, s in enumerate(self.segments):
            px, py = pts[s.parent]
            L = (lengths[i] if lengths else s.length) * scale
            pts[i + 1 if s.child is None else s.child] = (px + L * math.cos(angles[i]),
                                                          py + L * math.sin(angles[i]))
        return pts

    def end_joint(self, i):
        s = self.segments[i]
        return i + 1 if s.child is None else s.child


@dataclass
class Instance:
    """Bir karede bir figurun durumu."""
    inst_id: int                # kareler boyunca ayni kalan benzersiz kimlik
    type_index: int             # figur listesindeki sira + 2 (0,1 yerlesik: 1 = kamera)
    angles: List[float]
    x: float
    y: float
    scale: float = 1.0
    x24: bytes = b"\x00\x00\x00\x00"   # ham saklanir (bazen NaN)
    transparency: int = 0       # 0 = opak, 255 = gorunmez (Pivot'ta 'Opacity')
    lengths: Optional[List[float]] = None    # kare-ici parca uzunluklari
    values2: Optional[List[float]] = None
    tail: Optional[Tuple[int, int]] = None
    lengths_tag: int = 1              # uzunluk dizisinin onundeki sayi (Pivot'un sakladigi deger)
    values2_tag: int = 1
    obj_byte: Optional[int] = None    # yalnizca resimli figurlerde (hangi resim karesi)

    def to_bytes(self) -> bytes:
        out = bytearray(struct.pack("<IHf", self.inst_id, self.type_index, self.scale))
        out += self.x24 + bytes([self.transparency])
        if self.obj_byte is not None:
            out.append(self.obj_byte)
        out += struct.pack(f"<{len(self.angles)}d", *self.angles)
        out += struct.pack("<ff", self.x, self.y)
        for arr, fmt, tag in ((self.lengths, "f", self.lengths_tag), (self.values2, "d", self.values2_tag)):
            if arr:
                out += struct.pack("<H", tag) + struct.pack(f"<{len(arr)}{fmt}", *arr)
            else:
                out += struct.pack("<H", 0)
        out += b"\x00" if self.tail is None else struct.pack("<BHH", 1, *self.tail)
        return bytes(out)

    @staticmethod
    def read(r: Reader, figs: List[Figure]) -> "Instance":
        iid, tidx, scale = r.take("IHf")
        x24 = r.bytes(4)
        x28 = r.take("B")
        if tidx == 1:          # Pivot'un yerlesik varsayilan cop adami (12 parca, dosyada tanimi yok)
            fig, n = None, 12
        elif tidx < 1:
            raise ValueError("yerlesik nesne turu 0 desteklenmiyor")
        else:
            fig = figs[tidx - 2]
            n = len(fig.segments)
        obj_byte = r.take("B") if (fig is not None and (fig.images or fig.texts)) else None
        ang = r.arr("d", n)
        x, y = r.take("ff")
        lengths = values2 = None
        ltag = r.take("H")
        if ltag:
            lengths = r.arr("f", n)
        vtag = r.take("H")
        if vtag:
            values2 = r.arr("d", n)
        tail = r.take("HH") if r.take("B") else None
        return Instance(iid, tidx, ang, x, y, scale, x24, x28, lengths, values2, tail,
                        max(ltag, 1), max(vtag, 1), obj_byte)


@dataclass
class Frame:
    instances: List[Instance]
    # Saklanan deger = ara kare sayisi + 1. Pivot en az 1 kabul eder (arayuzde "Inbetweens 0");
    # 0 yazilirsa arayuz -1 gosterir ve oynatici kareyi ATLAR.
    tween: int = 1
    background: int = 0         # 0 = arka plan yok
    background2: Optional[int] = None
    order: Optional[List[int]] = None
    camera: Optional[bytes] = None   # None = varsayilan kamera
    bg_mix: int = 1                  # ikinci arka plan varken saklanan bayt (0'dan buyuk; gecis orani olabilir)

    def to_bytes(self) -> bytes:
        out = bytearray(struct.pack("<HB", self.tween, 0 if self.background2 is None else self.bg_mix))
        out += struct.pack("<H", self.background)
        if self.background2 is not None:
            out += struct.pack("<H", self.background2)
        out += struct.pack("<H", len(self.instances))
        for inst in self.instances:
            out += inst.to_bytes()
        order = self.order if self.order is not None else list(range(len(self.instances)))
        out += struct.pack(f"<{len(order)}H", *order)
        out += b"\x01" if self.camera is None else b"\x00" + self.camera
        return bytes(out)

    @staticmethod
    def read(r: Reader, figs) -> "Frame":
        tween, has2 = r.take("HB")
        bg = r.take("H")
        bg2 = r.take("H") if has2 else None
        n = r.take("H")
        insts = [Instance.read(r, figs) for _ in range(n)]
        order = [r.take("H") for _ in range(n)]
        camera = None if r.take("B") else r.bytes(20)
        return Frame(insts, tween, bg, bg2, order, camera, has2 or 1)


@dataclass
class Animation:
    width: int
    height: int
    figures: List[Figure]
    frames: List[Frame] = field(default_factory=list)
    fps: int = 16
    backgrounds: List[Tuple[bytes, str]] = field(default_factory=list)  # (ham veri, isim)
    last_byte: int = 0

    def type_index(self, fig: Figure) -> int:
        return self.figures.index(fig) + 2

    @staticmethod
    def _name(s: str) -> bytes:
        try:
            nm = s.encode("cp1254")
        except UnicodeEncodeError:
            nm = s.encode("latin-1", "replace")
        return struct.pack("<B", len(nm)) + nm

    def to_bytes(self) -> bytes:
        out = bytearray(struct.pack("<BII", 5, self.width, self.height))
        out += struct.pack("<H", len(self.backgrounds) + 1)
        for data, name in self.backgrounds:
            if data[:1] in (b"\x00", b"\x01"):   # resim: tur | u64 mutlak bitis | resim
                out += data[:1] + struct.pack("<Q", len(out) + 9 + len(data) - 1) + data[1:]
            else:
                out += data
            out += self._name(name)
        out += struct.pack("<H", len(self.figures) + 2)
        for fig in self.figures:
            out += fig.to_bytes(len(out)) + self._name(fig.name)
        out += struct.pack("<I", len(self.frames))
        for k, fr in enumerate(self.frames):
            for inst in fr.instances:
                if inst.type_index < 2:
                    continue
                n = len(self.figures[inst.type_index - 2].segments)
                if len(inst.angles) != n or (inst.lengths and len(inst.lengths) != n):
                    raise ValueError(f"kare {k}: '{self.figures[inst.type_index - 2].name}' "
                                     f"{n} parca bekliyor, {len(inst.angles)} aci verildi")
            out += fr.to_bytes()
        out += struct.pack("<IB", self.fps, self.last_byte)
        return bytes(out)

    def save_piv(self, path: str):
        with open(path, "wb") as fh:
            fh.write(zlib.compress(self.to_bytes(), 9))

    @staticmethod
    def from_bytes(raw: bytes) -> "Animation":
        r = Reader(raw)
        ver, w, h = r.take("BII")
        if ver != 5:
            raise ValueError(f"surum {ver} desteklenmiyor (yalnizca Pivot 5)")

        def name():
            b = r.bytes(r.take("B"))
            try:
                return b.decode("cp1254")
            except UnicodeDecodeError:
                return b.decode("latin-1")

        bgs = []
        for _ in range(r.take("H") - 1):
            kind = r.raw[r.pos]
            if kind in (0, 1):     # resim (0 PNG, 1 JPEG): u64 = dosyadaki mutlak bitis konumu
                r.take("B")
                end = r.take("Q")
                data = bytes([kind]) + r.bytes(end - r.pos)
            else:                  # 2 duz renk, 3 dogrusal gradyan, 4 radyal gradyan
                size = {2: 5, 3: 25, 4: 25}.get(kind)
                if size is None:
                    raise ValueError(f"bilinmeyen arka plan turu {kind}")
                data = r.bytes(size)
            bgs.append((data, name()))
        figs = []
        for _ in range(r.take("H") - 2):
            fig = Figure.read(r)
            fig.name = name()
            figs.append(fig)
        frames = [Frame.read(r, figs) for _ in range(r.take("I"))]
        fps, last = r.take("IB")
        if r.pos != len(raw):
            raise ValueError("beklenmeyen dosya sonu")
        return Animation(w, h, figs, frames, fps, bgs, last)

    @staticmethod
    def load_piv(path: str) -> "Animation":
        return Animation.from_bytes(zlib.decompress(open(path, "rb").read()))
