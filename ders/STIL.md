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

## 6. Clash (çarpışma) incelemesi

Yumruk yumruğa çarpışmalar kare 1036–1054, 1147–1164, 2600–2652 ve 2936–2953 arasında
(kaynak kare numaraları).

### Kalıp

1. **Ayna simetrisi.** İki karakter birbirinin aynası pozlarda geri çekilir
   (3995–3996).
2. **Arka arkaya impact frame'ler.** Her biri 1 kare ve her biri farklı bir grafik
   (3997–4002, 1252–1271):
   - beyaz zemin, siyah siluet (`#000000` renk değişikliği);
   - siyah zemin, üst üste binen beyaz ardıl görüntüler (3–4 kopya, saydamlık 212);
   - parıltılı versiyon (`KJ light`);
   - ters renkli versiyon;
   - yalnızca kontur;
   - tam beyaz flaş.

   Uzun çarpışmada (1252–1271) buna ışınsal çizgiler (`Destello`), çapraz kalın beyaz
   vuruş izi, yağmur çizgileri, yumruk resmi ve karakter renginde ışın patlaması da
   karışıyor. Yaklaşık 16 kare boyunca her kare farklı bir kompozisyon.
3. **Ağır çekim yaklaşma.** Yakın çekimde yumruklar birbirine doğru ilerler. Burada
   **tween** kullanılıyor (8, 3 ve 5 ara kare). Temas anında kamera geri çekilir
   (4003–4019).
4. **Temas noktası efekti.**
   - Camgöbeği (#00ffff) çatlak ya da şimşek patlaması.
   - Doğrusal solma: 0 → 63 → 127 → 191 → 255.
   - Aynı anda 5 karelik dönme sarsıntısı: −1,7° → +1,1° → −1,1° → +0,6° → −0,5°.
   - Sonra temas noktasından geçen dikey bir yıldırım sütunu yaklaşık 12 kare kalıyor.
5. **Kilitlenme.**
   - İki gri `wind3` konisi yumrukların iki yanında ayna gibi duruyor.
   - Her 9 karede bir nabız atıyor: 3 karede saydamlık 0 → 55 → 150.
   - Kollar boyunca karakter renginde `Effect` ışınları (4280–4291).
6. **Bölünmüş arka plan.** Her karakterin tarafı kendi renginde, karanlık bir gradyan
   (4156–4180). Bir yerde de kırmızıdan maviye doymuş bir gradyan kullanılmış (1243).
7. **Sessizlik.** Patlamadan sonra boş, geniş bir plan geliyor; ufukta tek bir ince gri
   şok dalgası çizgisi yaklaşık 2 saniyede soluyor (1272–1299). Dalış ve çarpma
   sahnelerinde ise kırık ekran (çatlak impact frame) 40 kare tutulup kamera yavaşça
   içeri giriyor (3343–3393).

### Diğer gözlemler

- **Düşüş ve dalış:** hareket yönünde çapraz hız çizgileri; kamera karakterleri takip
  ediyor (1374–1394).
- **Zemin:** 808080 griye boyanmış, 20 ölçekli tek bir `Effect` çizgisi (420 px kalın).
- **Pivot sayıları** (dosyaya yazarken):
  - `lengths_tag` = varsayılandan farklı uzunluktaki segment sayısı.
  - `values2_tag` = sıfır olmayan bükülme sayısı.

## 7. Uygulama: `clash.py`

`cikti/clash.piv`: 100 kare, 12 fps, 8,3 saniye. Senin KJ/JK figürlerin ve efektlerin
kullanıldı (`ders/kjjk/figurler.piv`).

| Kare | Bölüm |
|---|---|
| 0–13 | Bekleşme: poz → 2 karede nefes → 4 kare bekleme. Süzülen toz ve tek karelik rüzgâr çizgileri. |
| 14–21 | 8 karelik yavaş hazırlık. Kamera hafif içeri girer; karakter renginde titreşen aura çizgileri, ayak tozu. |
| 22 | Dash karesi: beden yok, karakter renginde hız çizgisi bulutu ve gri izler. |
| 23 | Temas: gri ve renkli ışınlar, gri kıvılcım. Dönme sarsıntısı (2°, ×0.6) ve dikey sıçrama. |
| 24–28 | Impact dizisi. |
| 29–58 | Kilitlenme (aşağıda). |
| 59–61 | Patlama: flaş, beyaz siluet + `Destello` + halka, sonra siyah siluet + çatlak. |
| 62–99 | Geri kayma ve sessizlik (aşağıda). |

**Impact dizisi (24–28):**
1. siyah zemin, beyaz siluet, halka;
2. beyaz zemin, siyah siluet, `Destello 01`;
3. ardıl görüntü katmanı;
4. hız çizgileri;
5. beyaz flaş.

**Kilitlenme (29–58):**
- Bölünmüş karanlık arka plan, sürekli titreme.
- Her karede yeni enerji çizgileri; sayıları ve boyları zamanla artıyor.
- Dışarı uçan kıvılcım noktaları.
- Her 9 karede `wind3` nabzı.
- 38–39'da 2 karelik aşırı yakın çekim, 44–45'te impact ara karesi.

**Geri kayma ve sessizlik (62–99):**
- Ease-out kayma, ayak tozu.
- Ortada duman ve yer çatlağı.
- Genişleyen gri halka.
- Zemin boyunca şok dalgası çizgisi.
- Balistik enkaz: düşer, 6 kare bekler, 4 karede solar.
- Toparlanma: biri 2 kare geriden gelir. Son pozda bekleme.

## 8. Uygulama: `yumruk.py`

`cikti/yumruk.piv`: 144 kare, 12 fps, 12,4 saniye. Ağırlık yumruk yumruğa çarpışmalarda: toplam 13 ayrı yumruk çarpışması ve bir final çarpışması.

| Kare | Bölüm |
|---|---|
| 0–12 | Bekleşme, 4 karelik hazırlık, titreşen aura, dash karesi (sadece hız çizgileri). |
| 13–18 | İlk çarpışma: temas → siyah zemin/beyaz siluet → beyaz zemin/siyah siluet → 2 kare hit-stop → geri sekme. |
| 19–51 | Yumruk yağmuru (aşağıda). |
| 52–59 | Sıçrayarak ayrılma, ayak tozu. |
| 60–70 | 8 karelik büyük hazırlık (yay germe pozu), giderek yoğunlaşan aura ve yükselen ışık noktaları, dash. |
| 71–74 | Aşırı yakın çekim (kamera 0.25). Kollar kalın kapsül gibi görünüyor. Tween 3+3+2+1 ile ağır çekim yaklaşma, karakter renginde parıltılar. |
| 75–86 | 12 karelik impact yağmuru, her kare farklı grafik. |
| 87–94 | Camgöbeği çatlak 0 → 255 solar, kamera yakından genişe çekilir, dikey yıldırım. |
| 95–110 | Kilitlenme: titreme, dikey ışınlar, kıvılcımlar, 3 `wind3` nabzı. |
| 111–113 | Patlama: beyaz flaş → beyaz siluet + halka + `Flair #4` → siyah siluet + çatlak. |
| 114–143 | Sessizlik: savrulma, kayma, toz, yer çatlağı, şok dalgası çizgisi, enkaz, gardda nefes. |

**Yumruk yağmuru (19–51):**
- 12 çarpışma. Döngü uzunlukları 4, 4, 3, 3, 3, 3, 2, 2, 2, 2, 2, 3: giderek hızlanıyor, sonuncusu nefes payı.
- Kollar sırayla (arka/ön). Yükseklikler değişiyor (−15° … +12°) ve yumruklar her seferinde tam ortada buluşuyor.
- Her çarpışma: 1 karelik gri ve karakter renginde ışınlar, gri `KJ light`, 3 karelik `Fig 11` kıvılcımı, çift sayılı çarpışmalarda 3 karelik `Sonic boom`, 2 karelik dönme sarsıntısı.
- Her 4. çarpışma ters renkli impact karesi; üçü de farklı (siyah/beyaz + halka, beyaz/siyah + `Destello 01`, doygun ters bölünmüş zemin + beyaz ışınlar).
- Vuruş → geri sekme (yumruk yüze döner) → hazırlık → vuruş.

**Impact yağmuru (75–86):**
1. siyah zemin/beyaz siluet + `KJ light`;
2. beyaz/siyah + `Destello 01`;
3. doygun ters bölünmüş zemin + `speedbackground3`;
4. ardıl görüntüler;
5. beyaz flaş;
6. siyah zemin + camgöbeği çatlak;
7. beyaz zemin + siyah çatlak;
8. karakter renginde ışınlar;
9. siyah `KJ light`;
10. doygun bölünmüş zemin + beyaz ışınlar;
11. halka;
12. beyaz flaş.

Ritim ölçümü (`analiz_piv.py --karakter KJ JK`): hareketli dizi medyanı 3 kare (senin dosyanda 3), durgun dizi medyanı 3 kare (seninkinde 4).

## 9. Uygulama: `dovus.py` (ayna yok, animasyon ağırlıklı)

Kullanıcı geri bildirimi: "mirror değil, gerçekten detaylı, animasyon yoğunluklu, VFX az". Seçimler:
- tam yakın dövüş;
- 15 sn istendi; okunurluk için 30 sn'ye çıktı (bkz. §10);
- üstünlük gidip gelir, KJ kazanır;
- farklı tarzlar: KJ ağır, JK hızlı/teknik.

Tablodaki numaralar "vuruş zamanı"dır (koreografinin yazıldığı kareler). Çıktı kareleri bundan
örneklenir, bkz. §10; dönüşüm `cikti/dovus_zaman.txt` dosyasında.

| Vuruş zamanı | Olay |
|---|---|
| 0–14 | Bekleşme. KJ nefes alır; JK zıplar, yaklaşır, yalancı cab atar, KJ irkilir. |
| 15–34 | KJ'nin büyük krosu. JK altından eğilir, karın–karın–aparkat; KJ sendeler, kafasını silker, JK el sallayıp çağırır. |
| 35–52 | JK sekerek itme tekmesi atar, KJ kollarla bloklayıp kayar. Ağır adım, ilk yumruk yumruğa: JK geri savrulur, elini silker. |
| 53–70 | KJ'nin cabı savuşturulur. KJ, JK'nin yumruğunu bileğinden yakalar, çeker, diz atar. Çekiç için kollar havada; JK doğrulup yüze vurur. |
| 71–90 | JK cab–kros, yakadan tutup omuz üstünden fırlatır. KJ yere çakılır, seker. JK ezmeye kalkar; KJ kip-up ile kalkar, döner. |
| 91–125 | KJ, JK'nin yumruğunu avucunda yakalar, bileği burar, 3 karelik hazırlık, aparkat. JK ters takla atar, eli yerde kayar, ağzını siler. İkisi koşar: ikinci yumruk yumruğa (impact karesi), KJ'nin gücü basar. |
| 126–150 | KJ iki adımda üstüne gelir, kroşe, 4 karelik büyük hazırlık, düz vuruş (impact karesi). JK uçar, yere çarpar, seker, kayar; son kolu yere düşer. |
| 150–219 | JK kalkmaya çalışır, çöker. KJ nefes nefese bakar, kollarını indirir, döner, yorgun yürüyüşle kadrajdan çıkar. |

Teknik notlar:
- Vuruş konumları kurbanın o karedeki gövdesinden hesaplanır (`reach_x`, `Ref`). Yumruk yüze/karna tam değer, kol ne kısa ne fazla.
- Yumruk yumruğa anlarında çarpışma noktası önce seçilir, iki kalça oradan geriye hesaplanır: kollar açık buluşur.
- Okunabilirlik kuralı: yakın dövüşte kalçalar ≥ ~120–150 px ayrı. Daha yakında kafalar üst üste biner.
- Takla ve fırlatmada uzuvlar gövdeye göre (`Tr`) verilir. Takladan sonra JK'nin eğimi 360 kaydırılarak sürdürülür, böylece ara değer ters dönmez.
- Tutuş filtresi: 5 px'ten az oynayan kare yeniden çizilmez.
- Ölçüm:
  - durgun kare oranı %21 (seninkinde %68; dövüş yoğun olduğu için düşük);
  - hareketli dizi medyanı 4 kare.

## 10. Okunurluk düzeltmesi (`dovus.py` 2. sürüm)

Kullanıcı geri bildirimi:
- "bazı hareketler aşırı hızlı ve okunmuyor, okununca garip duruyor";
- "yürümeler çok daha gerçekçi olabilir, tween yapamasan bile kendin yapmaya çalış";
- "böyle yamuk giden yumruklara dikkat et, gerçekçi olmalı".

### Elle ara kare (Pivot tween'i yok, ara kareler tek tek çizilir)
- Koreografi vuruş zamanında yazılır. Çıktı kareleri bu zamandan kesirli örneklenir.
- Bir karede eklemlerin en çok gittiği yol ~52 px'i geçerse araya kare eklenir (en çok 3).
  Vuruş anahtarında en çok 2 eklenir, böylece vuruş hızlı kalır.
- Vuruşun ara karesi zamanın %80'ine yerleşir (`1-(1-u)^2.3`): yumruk hızla gelir, sonda yavaşlar.
- Tutuşlar:
  - temasta 1–2 kare hit-stop;
  - büyük vuruştan önce 1 kare hazırlık tutuşu.
- Uçuş ve taklada her vuruş zamanı 2 çıktı karesi alır, yoksa beden havada "yüzer".
- Efektler, sarsıntı ve hız izleri çıktı karelerine yeniden eşlenir: impact karesi yine tek kare.
- Sonuç: 15 sn → 30 sn (362 kare). Dövüş yine kesik ritimli: hareketli dizi medyanı 4 kare,
  durgun kare oranı %28.

### Yürüyüş döngüsü (`rig.walk`)
- Adım başına 4 poz: temas → çöküş (kalça 6 px aşağı) → geçiş (ayak yerden kalkar, kalça yukarı)
  → uzanma (ayak önde, topuk inmek üzere) → yeni temas.
- Kollar bacaklara ters sallanır; arkadaki kolun dirseği hafif bükük.
- `tired` parametresi: yorgunlukta ayak az kalkar, gövde öne eğilir.
- Dövüş içindeki kısa adımlarda da ayak kaldırılır (`lift`), ayak sürünmez.
- Dönüşlerde yüz yönü tek karede değişir (`ease="step"`), bacaklar çaprazlanmaz.

### Gerçekçi yumruk kuralları
- **Düz yumruk (cab/kros):** yumruk omza göre düz bir çizgide ilerler. Ara karede kol açıyla
  dönmez, yay çizmez. Uzanan kol hedefe dönük dümdüz çizilir. Kol tam boydan kısaysa
  segment boyları kısaltılır (perspektifte kısalma, Pivot'ta kare başına segment boyu), böylece
  yarı yolda "V" kırılması olmaz.
- **Hazırlık:** vuracak yumruk çenenin önünde, dirsek aşağıda. Ön el ölçü için hafif öndedir.
  Kol başın arkasına "tavuk kanadı" gibi açılmaz. Büyüklüğü gövde verir: gövde geri döner,
  diz bükülür.
- **Gövde eğimi** vuruşta en çok ~25°. Fazla eğilince omuz düşer ve yumruk yamuk yukarı gider.
- **Aparkat:**
  - vurucu çöker; yumruk kalça hizasında, dirsek geride-aşağıda;
  - temasta omuz rakibin çenesinin altında, ön kol dik, yumruk alttan yukarı;
  - sonra bacaklarla patlar, kol tepeye uzar.
  - Gövde konumu omuzdan geriye hesaplanır (`place_shoulder`), aşağı doğru düz kol olmaz.
- **Çekiç (iki el):** eller başın üstünde ve biraz geride, dirsekler öne-yukarı. Kollar dimdik
  havada olmaz (teslim olma pozu gibi durur).
- **Dirsek yönü:** her anahtarda açıkça verilir. İki anahtar arasında dirsek taraf değiştirirse
  ara karede kol bir an dümdüz olur, ani "çubuk" görüntüsü verir.
- **Yakın plan kontrolü:** her vuruş, efektsiz ve kameradan bağımsız 2× yakın planda kare kare
  incelenir.

## 11. Çalışma kuralları (tek ciddi proje)

Kullanıcı kararı:
- Bundan sonra **tek bir ciddi proje** var. Yeni ayrı animasyonlar açılmaz; aynı proje parça parça uzar.
- Hikâyeyi ve karakterleri kullanıcı anlatır.
- VFX dengesi **değişken**: sahnenin ihtiyacına göre bazen az, bazen güçlü.

`dovus.py` 2. sürümüne gelen geri bildirim: "rastgele şeyler koymuşsun, buglı olan".
Sorun olan noktalar:
- alakasız hareketler;
- uzuv/poz hataları.

Kurallar:
- **Alakasız hareket yok.** Her hareketin bir sebebi olmalı: tepki, hazırlık, denge ya da duygu.
  Sebebi olmayan kıpırtı, kol sallama veya poz eklenmez.
- **Uzuv kontrolü.** Her sahnede şunlar aranır ve düzeltilir:
  - dirseğin veya dizin bir karede taraf değiştirmesi;
  - bir anda dümdüz olan kol;
  - iç içe geçen uzuvlar;
  - yerde kayan ayak.
  - Dirsek/diz yonu sabit bukulme yonuyle kurulur (kol one, kaval geriye katlanir). Ipucu vektoru
    taraf degistirebiliyor; sabit yon degistirmiyor (bkz. MKR_vs_IG.md, deneme).
- **İzle ve puanla.** Her sürüm gönderilmeden önce baştan sona izlenir. Gerçekçilik her başlıkta 10 üzerinden puanlanır:
  1. Fizik ve ağırlık: denge, yerçekimi, ayakların yere basması.
  2. Uzuv ve poz: eklem kırılması, ani sıçrama, iç içe geçme.
  3. Hareket sebebi: alakasız hareket var mı.
  4. Vuruş gerçekçiliği: yumruğun yolu, temas, darbeye tepki.
  5. Okunurluk ve zamanlama.
  6. Kamera ve VFX uyumu.
- Puan ve bulunan hatalar kullanıcıya dürüstçe yazılır. 7'nin altındaki başlık düzeltilmeden gönderilmez.
- **İnsan gibi dur.** Kullanıcı: "çok movement buglı/kötü ve insan durmuyor".
  - Ayakta bekleyen karakter dimdik ve düz bacaklı durmaz. Gövde öne eğik (8–23°), dizler bükük, ayaklar açık (ön ayak önde).
    Kollar gövdeye yapışık sarkmaz: biri aşağıda hafif bükük, öteki geride. Kullanıcının MKR'si: öne 23°, baş 23°, kollar 90° ve 140°.
  - Düşerken bacaklar gövdeyle birlikte döner. Gövde devrilirken bacak yerde "ayakta" kalmaz. İnişte dizler toplanır.
  - Yerden kalkış sırası: baş, dirsekler, oturma (eller arkada), ayakları çekme, el yerde çömelme, ayağa kalkma.
    Kol başın üstünden aşağı yel değirmeni gibi dönmez. Kalkarken rakibe doğru ilerlenmez.
  - Diz çökme: arka diz yerde, uyluk dik, baldır arkada yerde. Spagat gibi uzanan bacak yok.
  - Vuruştan önceki adımda arka ayak toplanır. Bacak geride gerili kalmaz.
  - Gardda yumruklar çenenin önünde, kafanın içinde değil.
  - Hiçbir uzuv zeminin altına inmez (`rig.ground_clamp`).
- **Nefes yok, titreme yok.** Kullanıcı: "nefes koymana gerek yok stick animasyonlarda" ve "titremeyi sil demiştim mkrde".
- **Öfke efektle verilir, titremeyle değil.** Göz parıltısı (BTS head glow), aura (AR 2-2, üç kat, saydam, karakterin arkasında), kollarda kırmızı elektrik ve koyu kırmızı ten (3e0000). Efektler karakteri takip eder ve yumuşak açılıp kapanır.
  - Bekleyen karakter kıpırdamadan durur. Soluk alıp verme, omuz inip kalkması gibi boşta kıpırtılar eklenmez.
  - Birkaç karede bir ileri-geri giden küçük hareketler titreme gibi okunur. Zorlanma bile tek yönlü, yavaş bir itişle gösterilir.
  - Hareket her anahtarda durup kalkmamalı. `Actor(smooth=True)` ve `walk(smooth=True)` kullanılır.

## Anlar (12:10) sonrasi geri bildirim: "cok guzel olmus"
- **Efektler BAZEN saydamlasarak sonsun.** Kullanici: "vfx/efektler icin BAZEN iyi durdugunda transparency kullanmaya calis, mesela smooth sekilde transparency ile fade outlasin".
  - Yalniz yakistigi yerde: duman, aura, savurma izi, toz, parilti kuyrugu. Her efekte degil; vurus yildizi ve siyah-beyaz kareler keskin kalir.
  - Karakterlere hayalet / ardil goruntu eklenmez (eski kural gecerli).
  - Teknik: `Instance.transparency` 0 opak, 255 gorunmez. `Cz2.fig_(..., tr=)` ve `pk(..., tr=)` hazir. Yumusak: son 4-6 karede 0 -> 255 `smooth` ile.
- Kalabalik sahneler arasina bol bol yalniz ikili sahne koy (KJ-JK, MKR-I.G, siyah-beyaz).
- Guc siralamasi tahmin edilmez: `ders/GUCLER.md` (kullanicinin form cevabi) esas alinir.

## Iki tarz: hangisi ne zaman (kullanicinin kurali)
- **Kullanici "benim tarzimda" derse:** kendi AG_VS_MKR.piv dosyasindaki gibi yap.
  - Az poz, aralari tween ile (kare basina 1-10); pozlar uzun durur, hareket sade.
  - Buyuk figur (olcek 1.45), 854x480, 18 fps, duz beyaz zemin, zemin cizgisi yok, sabit kamera.
  - Yuzde beyaz isim etiketi; konusma "AD:" + satirlar, Arial, asagidan yukari yavas kayar.
  - Dash: saydam yatay 'cubuh' cizgileri; gecis aninda tek siyah kare, beyaz siluet; sonra kayarak diz ustu inis ve sonen hiz cizgileri.
  - Bu dosyada aura, pencere, parcacik, sallanti yok. Dovuste zamanlama icin yukaridaki KJ vs JK olculeri gecerli (kare kare, poz -> 2-3 karede yeni poz -> bekletme); orada aura / impact kullaniyor.
- **Demezse:** AG vs MKR filminin tarziyla devam (ders/AG_vs_MKR.md): akici dovus, kesmeler, sade efektler, ciddi.
- Ikisinde de: kafada etiketten baska isaret yok, garip / asiri hizli hareket yok.
