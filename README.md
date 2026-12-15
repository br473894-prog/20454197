# Pivot Animator figür (.stk) ve animasyon (.piv) üreteci

Python ile doğrudan **Pivot Animator 4/5** dosyaları üretir.

![önizleme](cikti/onizleme.gif)

## Hazır dosyalar (`cikti/`)

| Dosya | Ne işe yarar |
|---|---|
| `coparkadas_animasyon.piv` | 128 karelik (16 fps, ~8 sn) animasyon: yürüyerek giriyor, el sallıyor, zıplayıp öne takla atıyor, "ta-da!" yapıp selam veriyor. Pivot'ta **Dosya → Aç** ile açılır. |
| `coparkadas.stk` | Şapkalı, renkli çöp adam figürü (16 parça). **Figür → Figür Tipi Yükle** ile eklenir. |
| `gunes.stk` | Dönen ışınlı güneş figürü |
| `zemin.stk` | Yeşil zemin çizgisi |
| `onizleme.gif` | Animasyonun önizlemesi (bizim çizicimizle çizildi) |

## Kendin üret

```bash
python3 make_animation.py
```

`make_animation.py` içinde pozlar derece cinsinden tanımlanır (`pose(...)`, `walk_pose(...)`),
yeni sahneler eklemek için `build_keyposes()` fonksiyonunu düzenlemen yeterli.

## Format notları

`pivot_format.py`, formatı belgeler ve okur/yazar:

- `.stk` = `'z'` + zlib( bayrak `0xA8`, segment sayısı, her segment: ebeveyn eklem, uzunluk, açı, kalınlık, daire/dolgu, RGB; çizim sırası )
- `.piv` = zlib( sürüm 5, genişlik, yükseklik, figürler + isimleri, kareler (her figür için mutlak açılar + kök konumu), fps )

Doğrulama: yazıcı, Pivot 5.2 ile gelen `archer_man.stk` ve `run.piv` dosyalarını **bayt bayt aynı**
yeniden üretiyor (`python3 test_roundtrip.py <pivot klasörü>`).

Desteklenmeyenler: poligonlar, resim (sprite) figürler, gradyan arka planlar, ara kare (tween) ayarları,
eski Pivot 2/3 dosyaları.
