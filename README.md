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

- `.stk` = `'z'` + zlib( bayraklar (hangi alanların yazıldığını söyler), segment sayısı, her segment: ebeveyn eklem, uzunluk, açı, kalınlık, daire/dolgu, RGB; çizim sırası )
- `.piv` = zlib( sürüm 5, genişlik, yükseklik, figürler + isimleri, kareler (her figür için mutlak açılar + kök konumu), fps )

Doğrulama: format Pivot 5.2'nin kendi kayıt kodundan çıkarıldı; yazıcı Pivot'un 40 örnek dosyasını **bayt bayt aynı**
yeniden üretiyor (`python3 test_roundtrip.py <pivot klasörü>`).

Desteklenmeyenler: poligonlar, yazı/resim nesneli figürler, resimli arka planlar, kamera,
eski Pivot 2/3/4 dosyaları.
