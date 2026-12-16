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

## 3D 360° kamera testi

`kamera360.piv`: Python'da gerçek 3D olarak kurulan bir sahne (ızgara zemin, küp, piramit, kule,
kutu ve el sallayan çöp adam). Kamera 7,5 saniyede sahnenin etrafında tam tur atıyor ve başa sorunsuz bağlanıyor.
Her karede 3D çizgiler ekrana izdüşürülüp Pivot parçalarına çevriliyor (açı + kare içi uzunluk).
Perspektif için nesne ölçeği uzaklığa göre ayarlanıyor; Pivot ölçeği hem uzunluğa hem kalınlığa uyguluyor.
Arka plan Pivot'un gökyüzü gradyanı. Üretmek için: `python3 make_3d.py`

![3d önizleme](cikti/onizleme_3d.gif)

## Savaş sahnesi

`savas.piv` (24 fps, ~13 sn, ağır çekim dahil): pelerinli kahraman ile baltalı kara şövalyenin düellosu.
Şarj → kalkan bloğu → kalkan itişi → kılıç kombosu → baltanın üstünden takla → tekme → öfke hücumu →
ağır çekim "içinden geçerek" final kesişi → çöküş → zafer.
Efektler: kılıç/balta izi, kıvılcım, flaş, kesik çizgisi, ekran flaşı, toz, kor, havadayken gölge,
darbe sarsıntısı, sinematik kamera (takip + yakınlaşma + paralaks katmanları).
Arka plan: alacakaranlık gradyanı, güneş, iki kat tepe, duman, uzakta savaşan askerler, oklar, sancaklar, ön plan silüetleri.
Solan efektler Pivot'un figür opaklığını kullanıyor. Üretmek için: `python3 battle.py`

![savaş önizleme](cikti/onizleme_savas.gif)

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

## Ders 1 – VFX paketi (`ders/`)

| Dosya | İçerik |
|---|---|
| `ders/vfx_pack.piv` | Kullanıcının VFX paketi: 351 figür tipi, 12 fps. |
| `ders/NOTLAR.md` | Paketin incelemesi: aşama aşama (flipbook) VFX, görünmez segmentler, zamanlama kuralları. |
| `ders/katalog/` | Tüm figürlerin kataloğu ve örnek diziler (12 fps GIF). Yeniden üretmek için: `python3 katalog_yap.py`. |

## Ders 2 – "KJ vs JK" stil incelemesi (`ders/STIL.md`)

| Dosya | İçerik |
|---|---|
| `render_piv.py` | Herhangi bir Pivot 5 animasyonunu kare kare çizip MP4'e çevirir. Ara kareler, kamera, gradyan ve resimli arka planlar, bükülme, sprite, yazı ve saydamlık desteklenir. Örnek: `python3 render_piv.py girdi.piv cikti.mp4 --numara` |
| `analiz_piv.py` | Stili ölçer: beklemeler, efekt ömürleri, büyüme ve solma, kamera sarsıntısı. Örnek: `python3 analiz_piv.py girdi.piv --karakter KJ JK` |
| `ders/STIL.md` | Kullanıcının stilinden çıkarılan kurallar. |
| `ders/kjjk/` | Rapor, kare sayfaları ve 10 saniyelik örnek video. |

## Clash animasyonu (`clash.py`)

`python3 clash.py` komutu `cikti/clash.piv` dosyasını üretir: 100 kare, 12 fps, KJ vs JK yumruk çarpışması.

- Stil `ders/STIL.md`'deki kurallardan geliyor.
- Figürler `ders/kjjk/figurler.piv`'den alınıyor.
- Önizleme: `cikti/clash_onizleme.mp4`.

## Yumruk yumruğa animasyonu (`yumruk.py`)

`python3 yumruk.py` komutu `cikti/yumruk.piv` dosyasını üretir: 144 kare (ara karelerle 149 görüntü), 12 fps, 12,4 saniye.
Ağırlık yumruk yumruğa çarpışmalarda.

- `clash.py`'deki yardımcıları (figür, efekt, kamera) kullanır.
- Önizleme: `cikti/yumruk_onizleme.mp4`.

## Detaylı dövüş (`dovus.py`, `rig.py`)

`python3 dovus.py` komutu `cikti/dovus.piv` dosyasını üretir: 362 kare, 12 fps, ~30 saniye, her kare ayrı çizilir (tween yok).

- Ayna simetrisi yok: iki karakter ayrı ayrı canlandırılır.
  - KJ ağır ve saldırgan.
  - JK hızlı ve teknik.
  - Üstünlük el değiştirir, KJ kazanır.
- Hareketler: yumruk, tekme, blok, savuşturma, bilek yakalama, diz, omuz üstü fırlatma, yerden kip-up, ters takla, iki yumruk yumruğa çarpışma.
- VFX az: küçük kıvılcım, toz, ince hız izleri, kamera sarsıntısı, yalnızca iki impact karesi.
- `rig.py`: anahtar kare + IK iskeleti.
  - Ayaklar konumla ara değerlenir, yani kaymaz.
  - Vuruşlar rakibin o karedeki kafasına/karnına `Ref` ile kilitlenir.
  - `Tr` ile uzuvlar takla sırasında gövdeyle döner.
- Küçük kıpırtılar tutulur (animatör tutuşu); kamera elle oynatılır gibi kısa hamlelerle kayar.
- Okunurluk:
  - hızlı hareketlere elle ara kare eklenir;
  - vuruşlarda hit-stop, büyük vuruştan önce hazırlık tutuşu yapılır;
  - `cikti/dovus_zaman.txt`: çıktı karesi → vuruş zamanı.
- `rig.walk`: gerçekçi yürüyüş döngüsü (temas, çöküş, geçiş, uzanma; kollar ters sallanır).
- Yumruklar gerçekçi:
  - düz yumruk omuzdan düz çizgide gider, kol hedefe dümdüz uzanır (gerekirse kısaltılır);
  - hazırlıkta yumruk çenede, dirsek aşağıda;
  - aparkat alttan, kırık kolla gelir.
  - Ayrıntı: `ders/STIL.md` §10.
- Önizleme: `cikti/dovus_onizleme.mp4`.
