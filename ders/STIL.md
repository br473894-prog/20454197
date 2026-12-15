# Ders 2 – "KJ vs JK" stil incelemesi

Kaynak: kullanıcının kendi animasyonu `KJ vs JK.piv`. Dosya 52 MB ve depoya eklenmedi.

| Özellik | Değer |
|---|---|
| Tuval | 854×480 |
| Hız | 12 fps |
| Kare | 3269 (ara karelerle 4483 görüntü ≈ 6,2 dakika) |
| Figür tipi | 460 |
| Arka plan | 77 |

Dosya codec'le birebir okunup yazılabiliyor. Video `render_piv.py` ile çizildi, ölçümler
`analiz_piv.py` ile alındı. Sayılar bu iki aracın çıktısından.

## 1. Zamanlama: kare kare, kesik kesik ritim

- Karelerin **%91'i tek tek çizilmiş** (tween = 1). Tween yalnızca yavaş şeylerde
  kullanılmış: gölge ve parıltı solması, zoom, aura büyümesi. Dövüş tamamen kare kare.
- Karakterler zamanın **%68'inde tamamen sabit**. Bu bir hata değil, ritim:
  - Hareketli dizi medyan **3 kare**, durgun dizi medyan **4 kare**.
  - Yani poz → 2–3 karede hızla yeni poz → poz bekletme.
- **Yakın dövüş yağmuru:** iki karakter yan yana, her vuruş **2–3 kare**, arada hiç
  bekleme yok (örnek: kare 662–698). Her vuruşta yeni bir silüet; kollar karşı karşıya
  çapraz.
- **Büyük vuruşa hazırlık:** kol **6–8 kare** boyunca küçük adımlarla geri çekiliyor
  (sakin, yavaş). Ardından tek karede vuruş ve hemen impact frame
  (örnek: 732–747 hazırlık, 748–758 yakın çekim, 754–755 impact).
- **Dash ve ışınlanma:**
  - Tek karede beden kaybolur, yerinde yalnızca ince gri iz çizgileri kalır (660).
  - Ya da karakterin renginde ekranı boydan boya kaplayan yatay hız çizgileri çıkar.
    Bu çizgiler **~12 karede seyrelerek** kaybolur (719–731).
  - Varışta karakterin 2–3 yarı saydam **kopyası** (afterimage) birleşip karakteri
    oluşturur (717–718, 726–728).

## 2. VFX kuralları

### Tek karelik efektler (en önemlisi)

Efektlerin çoğu **1 kare** yaşıyor (medyan omur 1):
- `Effect` (936 kez)
- `impact frame circle`
- `speedbackground`
- `Destello`
- `KJ light`

Bunlar her karede yeniden konuyor ve her seferinde farklı yere ya da açıya geliyor.
Titreşen, canlı bir enerji etkisi buradan geliyor.

### Çok kareli efektler: büyü + sol

| Efekt | Süre | Kare başına büyüme | Saydamlık |
|---|---|---|---|
| Darbe kıvılcımı (`Fig 11`, gri) | 3 kare | ×1.13 | 83 → 177 → 233 |
| `Sonic boom`, `Flair #4` | 3 kare | – | 0 → ~140 → ~210 |
| `Flair #4` | – | ölçek 1.0 → 1.1 → 1.2 | – |
| `windburst` (yavaş halka) | 17 kare | ×1.08 | +18/kare |
| `electricidad` | 2 kare | ×1.23 | +63/kare |
| Enkaz kayaları (`rock 6 fill`) | 4 kare (sabit duruyor, sonra) | – | 0 → 63 → 127 → 191 → 255 |

`rock 4 fill` ise 12–16 kare ekranda kalıyor.

### Renk

Paketteki siyah efektler animasyonda **boyanıyor** (nesne renk değişikliği):

| Renk | Kullanım |
|---|---|
| Beyaz | Parıltı, ışık, impact |
| Gri tonları (57, 65, 80, 9d) | Toz, kıvılcım, iz, rüzgâr |
| KJ kırmızısı `#cb3119` | KJ'nin dash çizgileri, aurası, vuruş izleri |
| JK moru `#4400e1` | JK'nin dash çizgileri, aurası, vuruş izleri |
| Eflatun `#ae77ff` | – |

Her karakterin efektleri **kendi renginde**.

### Diğer teknikler

- **`Effect` çizgisi her işe yarar:** 48 uzunluk, 21 kalınlıkta tek bir kalın çizgi.
  - 0.2 ölçekte kıvılcım.
  - 1 ölçekte vuruş izi. Bükülerek (bend) kıvrık bir savruluşa dönüşür.
  - 20 ölçekte ekranı kaplayan flaş ya da şerit olur.
  - Bir karede 9 taneye kadar çıkabiliyor.
- **Parçacık / yıldız katmanı:** `flare` dolu daireleri, karede 40–60 tane, çoğu sabit.
  Gri ve beyaza boyanmış, yaklaşık 30 kare kalıyor.
- **Impact frame (2–3 kare):**
  1. Siyah zemin ve beyaz siluetler, büyük 4 köşeli parıltılar (`KJ light`).
  2. Resimli ya da uzay arka planı.
  3. Açık zemin ve siyah siluetler.

  Siluetlerin içi yatay çizgili de olabilir (754–755). Çarpışmada siyah zemine beyaz
  sıçrama, çatlak ve halkalar konuyor.
- **Bükülme:** `wind2`, `shadıow2` ve `eye` gibi kıvrık şekiller bend ile yapılmış.
  Bükülme kare kare değiştirilebiliyor.
- **Gölge/vinyet:** `darkness (moveable)` şeffaftan siyaha giden dev bir gradyan
  şerit (ölçek 100–170). Sahneyi karartmak için kaydırılıyor.

## 3. Kamera

- **Sarsıntı = dönme.** Kamera kaydırılmıyor, döndürülüyor.
  - Her karede işaret değişiyor.
  - Medyan **4 kare** sürüyor, ilk açı yaklaşık **2°**.
  - Her karede açı **yaklaşık %59'una** iniyor. Örnek: −1,1° → +0,9° → −0,7°.
  - Ağır darbede bunun yanında dikey bir sıçrama var: y −18 → −6 → 0. Dönme 6 kareye
    uzuyor (1,7° → 0,2°).
- 78 kamera dizisinin 60'ında dönme sarsıntısı var.
- **Zoom:** yüz ve göz yakın çekimleri için kamera 0.2–0.5 boyuta küçülüyor. Bazen
  0.98 → 0.065'e 6 karede hızlı dalış yapılıyor.
- Uzak plan çoğunlukla sabit. Hareket karakterlerde ve efektlerde.

## 4. Kurgu ve anlatım

- **Sık kesme.** Çekimler genelde 8–20 kare (0,7–1,7 sn); arada 1–2 karelik flaş ve
  impact ara çekimleri var.
- **Tepki yakın çekimleri:** göz, kaş ve yüz ifadesi (`1.Eye`, `eye brow`, `>:(`).
  Ağız yok; duygu kaşla veriliyor.
- **Uzun anlatım bölümleri:** telefon, uzay, gezegen, galaksi resimleri.
- **Final:**
  - Renkli ışın patlaması.
  - Kara delik.
  - Bölünmüş ekranda karakter rengindeki elektrik yumakları.
  - Dev kırmızı ve mor auralar.
  - **Ayna simetrisi:** iki karakter birbirinin aynası pozlarda.
  - Parlayan gözlü karanlık yüz yakın çekimleri.
  - Simetrik yumruk çarpışması.
- **Arka plan sade:** çoğu sahne beyaz zemin üzerine gri bir yer çizgisi ya da düz renk.
  Resimli arka planlar yalnızca büyük anlarda.
- **Karakterler:**
  - 14 segmentlik çöp adam.
  - Beyaz yüz, kalın renkli kontur.
  - Gövde kalınlığı 14, kafa çerçevesi 20.
  - Yüz ifadesi ayrı figürlerle yapılmış.

## 5. Uygulama kontrol listesi (benim animasyonlarım için)

1. **Akış:** 12 fps, tween yok.
   - Poz → 2–3 karede yeni poz → 3–4 kare bekle.
   - Dövüş yağmurunda bekleme yok; vuruş başına 2–3 kare.
2. **Büyük vuruş:** 6–8 karelik yavaş hazırlık, 1 karelik vuruş, ardından:
   - 2–3 kare impact frame (siyah/beyaz ters siluet, büyük parıltı),
   - 4–6 karelik dönme sarsıntısı (2°'den başla, her karede ×0.6, işaret değiştir),
   - gerekirse yakın çekime kesme.
3. **Her temas:** gri kıvılcım (3 kare büyü+sol) ve 1 karelik `Effect` çizgileri.
4. **Dash:** tek karelik iz çizgileri ya da karakter renginde hız çizgisi bulutu
   (~12 karede seyrelir), varışta 2–3 afterimage.
5. **Efekt rengi** karakterin rengi ya da beyaz/gri. Siyah efekt yalnızca beyaz
   zeminde.
6. **Kurgu:** ara sıra tepki yakın çekimi (göz/kaş). Arka plan sade, büyük anlarda
   resimli.
