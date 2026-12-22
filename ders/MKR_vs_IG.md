# Proje: MKR vs I.G (tek ciddi proje)

Kaynak dosya: kullanıcının `MKR_vs_IG_MAIN.piv` dosyası. Dosya depoya eklenmedi.
- Tuval 400×300, **18 fps**.
- 1031 kare; ara karelerle 3173 görüntü (≈ 176 sn).
- 222 figür tipi, 20 arka plan.
- Codec dosyayı bayt bayt aynı okuyup yazıyor (zlib açıldıktan sonra).
- **Kare 420 öncesi kullanıcının değil.** Stil örneği olarak yalnızca 420–1030 alınır.

## Karakterler

| Karakter | Görünüş | Rol |
|---|---|---|
| **MKR** | Pivot'un yerleşik çöp adamı, siyah (renk değişikliği yok). Silahı tırpan ("Scythe of MidKnight"), siyaha boyanmış. | Bilgisayar virüsü, kötü karakter. |
| **I.G** | Yerleşik çöp adam, koyu zeytin `#646400`. Güçlenince açık sarı-zeytin `#919100`. Silahı glaive (mızrak). | Antivirüs ("I.G Software"), kahraman. |
| **TK** | Yerleşik çöp adam, açık zeytin `#808000`. | I.G'nin **ablası** ("Yo, sister"). |
| **YETO** | Yeşil. Silahı "Split Soul Katana". Her cümlesi "Ga" (aga) diye başlar. | MKR'nin **ağası** (abisi); MKR de ona "Ga" der. |

Diğer ortak noktalar:
- Etiketler (MKR, I.G, TK, YETO) kafanın üstünde küçük yazı figürleri olarak durur.
- Konuşmalar ekranda yazı figürüdür ("MKR: Join me" gibi).

## Hikâye (kare numaraları)

1. **0–104.** "POV: My best friend", MKR logosu, "YOU DIED.. BUT HOW?..". Uyarı: "GOOD JOB! YOU GOT YOUR COMPUTER THE MKR VIRUS! ... 50 MINUTES ...".
2. **105–300.** I.G kendini tanıtır: "Hi Fella, I'm I.G, your local pc hero".
   - MKR, I.G'yi yere serer; I.G glaive ile karşılık verir.
   - TK gelir: "Is this the guy we're fighting?"
   - MKR: "Join me, I.G Software. Together... We can be powerful." I.G reddeder. MKR: "PATHETIC...".
3. **300–419.** YETO MKR'ye yardıma gelir ("I thought you needed some help... GA!").
   - MKR TK ile dövüşür: "Am I gonna fight with you? Bastard TK."
   - YETO, I.G'yi "MUDA MUDA" yumruk yağmuruyla ezer. I.G: "THIS IS NOT GOOD... I'M GONNA DIE!".
4. **420–546** (kullanıcının kısmı başlar).
   - MKR, TK'yi duvara çiviler ve gider. TK kurtulur.
   - I.G karanlık bir boşluğa düşer. TK onu yerde bulur; ikisi **güçlerini birleştirir**.
   - Güçlenen I.G, YETO'yu tek yumrukta öldürür (kan efekti).
5. **548–674.** MKR arkadan gelip TK'yi öldürür.
   - I.G: "How dare you take away her life?! HOW DARE YOU!" MKR güler: "ouhhahah".
   - I.G sarı parlayarak güçlenir, büyük patlamalar olur.
6. **676–798.** MKR yerde oturuyor. "MKR: Look I.G. This is your last chance. Join me."
   - I.G el sıkışır ("You made the right decision"), sonra ihanet eder: MKR'nin **kolunu koparır/parçalar**, kan çıkar, ekranda "404" yazar.
7. **800–946.** Mavi ekran: ":( Your PC ran into a problem". Sonra ":) you need to suffer", ekran kırmızıya döner.
   - MKR glitch'lenir, **rejenerasyonla kollarını yeniden çıkarır**, beyaz siluetlerle dönüşür.
   - I.G uzaktan bakarken MKR kırmızı aura ve uçan kayalarla güç toplar.
8. **948–1030.** MKR ışınlanıp I.G'yi duvara yapıştırır.
   - Geri dönüşler: reddedilen teklif, YETO'nun ölümü, el sıkışma ihaneti.
   - MKR: "YOU DESERVE THIS". I.G'yi yere atar ve tekmeler (kan).
   - 1018–1022: MKR, yerde yatan I.G'nin üstünde soluklanır, eğilir.
   - 1023–1028: I.G'yi yakalayıp savurur. Siyah-beyaz siluet impact kareleri ve savurma izi var.
   - 1029–1030: zemin kadrajdan çıkar (havadayız). MKR kolu yukarıda, aparkatla I.G'yi havaya fırlatmış.
   - **Devam buradan:** I.G havada, MKR altında. Konumlar: I.G (134,145), MKR (240,167), ikisinin de ölçeği 1.0.
   - Durum (kullanıcı): MKR aşırı sinirli ve I.G'yi dövüyor. Silah yok, artık el ele dövüş var.
     Sonu kullanıcı belirleyecek ("sonunda farklı şeyler düşünüyorum").
   - Kullanıcının stilinde durgunluk %60, ama bunu kopyalamak zorunlu değil ("sende yapmana gerek yok").

## Kullanıcının stili (kare 420–1030 ölçümü)

- 611 kare, 1510 görüntü, 18 fps'te ≈ 84 sn.
- Karelerin **%78'i tek tek** (tween 1). Kalanlarda tween 2–10+, tutuş ve yavaş geçiş için.
- Karakterler zamanın **%60'ında durgun**. Hareketli dizi medyanı **2,5 kare**, durgun dizi medyanı **4 kare**.
  Bu, KJ vs JK'deki ritimle aynı: hızlı poz değişimi, sonra tutuş.
- Karakterler yerleşik çöp adamla çizilir (scale 1.0; yakın planda 0.45–1.05). Zemin gri `#808080` çubuk.
- VFX sahneye göre değişken:
  - kan (blood violence 1–7);
  - enerji ışınları (charge stage);
  - patlama dumanı;
  - kırmızı çarpı kesikleri;
  - beyaz siluet "impact" kareleri;
  - glitch (koyu kırmızı renkli kopya karakter);
  - BSOD / 404 metin sahneleri.
- Duygusal anlarda yakın plan ve uzun tutuş kullanılır: konuşma yazısı 8–16 kare ekranda kalır.

## Render aracı düzeltmeleri (bu dosya sayesinde bulundu)

Kullanıcı, render'larımda bazı figürlerin bozuk göründüğünü söyledi. Üç hata vardı:

1. **Yerleşik çöp adam** (nesne türü 1) hiç çizilmiyordu. Bu dosyada ana karakterlerin hepsi bu figürle çizildiği için sahneler boş görünüyordu.
2. **Bükülme değeri yanlış yorumlanıyordu.**
   - Değer yayın merkez açısının **tamamı**, yön de ters.
   - Kanıt: kalp figürünün lobları tam π değerinde, yani yarım daire. Değerler 4,75'e kadar çıkıyor.
   - Eski yay fonksiyonu ayrıca yalnızca yarım dairede B noktasında bitiyordu.
3. **Dolgular (polygon) bükülü kenarları izlemiyordu.** Pivot 5 sürüm notu: "Polygons with bent lines". Bu yüzden smear, kan ve tırpan sivri üçgenlere dönüyordu.

## Devam, parça 1: kare 1031–1200 (`mkr_devam.py`)

Kullanıcının dosyası olduğu gibi okunur, sonuna 172 kare eklenir (18 fps'te ≈ 9,6 sn).
İlk anahtar, kare 1030'daki iki pozdan birebir çıkarılır (açı hatası 0), yani geçişte sıçrama yok.

```
python3 mkr_devam.py MKR_vs_IG_MAIN.piv   ->  cikti/MKR_vs_IG_devam.piv
```

| Kareler | Olay |
|---|---|
| 1031–1047 | I.G aparkatın hızıyla (x −3,3, h +4,2 kare başına; 1029→1030'dan ölçüldü) yer çekimiyle düşer, sırtüstü çarpar, sekmeden yerleşir. Toz + küçük sarsıntı. MKR kaldırdığı dizi indirir, yumruğu bir an çenede tutup indirir. |
| 1047–1072 | I.G sersem yatar, kafasını kaldırır, oturur, çömelir, ayağa kalkar. MKR kıpırdamadan bakar. |
| 1072–1114 | I.G MKR'nin bakışı altında üç adım geri çekilir (yumruk menziline göre hesaplanır). Ağzındaki kanı siler, eline bakar, gardını alır. |
| 1114–1120 | I.G atılıp düz yumruk atar. MKR yumruğu yüzünün ~46 px önünde avucunda yakalar. I.G yavaşça iter, MKR'nin kolu biraz esner (titreme yok). |
| 1120–1136 | MKR yumruğu burup aşağı bastırır, I.G acıyla tek dizine çöker. MKR öne adım alır, arka ayağı kalkar, diz alttan gelir. |
| 1136–1139 | **Diz yüzüne.** Kullanıcının impact kareleri: siyah zemin + beyaz karakter + gri yaylar, sonra ters renk (beyaz/siyah yaylar). Beyaz parlama halkaları, kan, büyük sarsıntı. |
| 1139–1154 | I.G geriye savrulur, sırtüstü düşer, hızı sönümlenerek kayar. MKR dizini indirir, doğrulur. |
| 1154–1202 | I.G kafasını kaldırıp elini uzatır, kalkamaz, çöker. MKR iki ağır adımla gelir, ayaklarının dibinde durup ona bakar. **Son kullanıcının.** |

Teknik notlar:

- Havadaki her kare fizikle hesaplanır (`fly`): yer çekimi 3 px/kare², yere değdiği karede durur. Uzuvlar ara pozdan geçer: bacaklar toplanır, uzanıp MKR'ye değmez.
- `rig.Actor.k` aynı kareye verilen ikinci anahtarı artık birleştirir. Eskiden sıfır uzunluklu bir ara oluşuyordu ve pozda sıçrama yapıyordu. `dovus.piv` bundan etkilenmedi (bayt bayt aynı).
- Kamera kullanıcının sahnesindeki gibi sabittir. Yalnızca yerde kayan I.G kadrajdan taşacakken yumuşakça sola kayar. Sarsıntılar kullanıcının ölçüsündedir (~2–3°, sönüm 0,65).
- 1029–1030'da zemin yok (kullanıcının kareleri), 1031'de zemin geri gelir.

Denetim (her karede otomatik, `qa.py`):

- zeminin altına giren uzuv;
- iki karakterin istenmeyen teması;
- yerdeki ayağın kayması;
- dirsek/diz ters dönmesi;
- tek karede 55°'den büyük açı sıçraması.

217 bulgudan 27'ye inildi. Kalanlar kasıtlıdır: yakalama/diz temasları ve otururken ayakların içe çekilmesi.

Gerçekçilik puanı (STIL §11, /10):

| Fizik/ağırlık | Uzuv/poz | Hareket sebebi | Vuruş | Okunurluk/zamanlama | Kamera/VFX |
|---|---|---|---|---|---|
| 8 | 7 | 8 | 7 | 7 | 8 |

### Titreme temizliği ve akıcılık (kullanıcı: "titremeyi sil ve smoothlaştır", sonra "titremeyi sil demiştim mkrde", "nefes koymana gerek yok")

- MKR'nin 3 karede bir inip kalkan soluması (titreme gibi görünüyordu) tamamen silindi. Bekleyen karakterlerde nefes ya da boşta kıpırtı yok. MKR ve I.G yerdeyken kıpırdamadan durur.
- Yakalamadaki ileri-geri sarsma silindi. Yerine tek, yavaş bir itiş geldi.
- Yere çarpınca sekme (yukarı-aşağı) silindi. I.G çarpar ve yerleşir. İkinci düşüşte hızı (−8 px/kare) ~8 karede sönümlenerek kayar.
- `rig.Actor(smooth=True)`: 'io' aralıklarında gövde ve FK uzuv açıları artık monoton Hermite ile ara değerlenir.
  - Hareket her anahtarda durup yeniden başlamaz: komşu anahtarlar aynı yöne gidiyorsa o anahtardan hızla geçer.
  - Yön değişen ya da duran yerlerde sonuç eskisiyle (smoothstep) aynıdır.
  - 'lin' (havadaki) komşu aralık hızı taşır. Böylece yere iniş hızı kaymaya akar.
- `rig.walk(smooth=True)`: adım içinde kalça hızı sabit (≈3,5 px/kare). Önceden temas anında tek karede ~7 px'lik yalpalama vardı.
  Uzun adımda (10 kare) anahtarlar adıma orantılı yayılır: çökme %20'de, uzanma %80'de olur. Kollar temasa doğru salınmayı sürdürür.
  Önceden ayak yere basarken bacak ve kollar tek karede seğiriyordu.
- Bu seçenekler varsayılan olarak kapalı. `dovus.piv` bayt bayt aynı kaldı.
- Denetim (`jitter.py`, eklem hızının kare kare yön değiştirmesi): I.G'de 3+ eklemin birden ters döndüğü kareler yalnızca kasıtlı hareketlerde kaldı. Bunlar yumruk hazırlığı, savrulurken bacakların toplanıp açılması ve uzanan kol.

### Yere inişten sonra "tak diye durma" (kullanıcı: "ama bak tak diye durdu mkr yere indikten sonra")

Sorun: MKR aparkattan inince ön ayağını basıp ~12 karede donuyordu.
- Ayak basma anahtarı 'i' ile tam hızda varıyordu, sonraki aralık sıfır hızla başlıyordu.
- Kol çeneye gelip 4 kare bekliyor, sonra yeniden hızlanıp iniyordu.
- 1042'den yakalamaya (1112) kadar beden tamamen sabitti.

Düzeltme:
- İniş tek akış:
  - ön ayak basar, kalça bir kez çöker (h 95→92,8) ve yavaşça kalkar;
  - yalın, eğilme, göğüs ve x hiç geri dönmez (monoton);
  - kol önce dirsekten düşer, yumruk yüzün önünden geçer, sonra azalan hızla aşağı sallanır;
  - yumruk hızı (px/kare): 8, 17, 16, 12, 10, 8, 9, 11, 12, 10, 8, 7, 6, 5, 3, 1, 0. Arada durup yeniden kalkma yok.
  - Beden ~1 sn'de (1046) sönümlenerek yerleşir.
- Bakış: MKR'nin başı uçan I.G'yi yere kadar izler (boyun 8→21, aşağı bakar). I.G doğrulup ayağa kalkarken (1059–1074) başını kaldırır (21→9).
  Bu nefes ya da boşta kıpırtı değil; amaçlı, yavaş bir hareket.
- `hermite_io` teğetleri Fritsch–Carlson: komşu eğimlerin ortalaması, küçük eğimin 3 katıyla sınırlı. Aşma ve titreme olmaz; yavaşlama yumuşak.
- `Actor.channel_fill()` (yalnız smooth aktörde), anahtarlar kanal kanal yorumlanır:
  - Gövde değeri vermeyen anahtar (yalnız kol/ayak) gövdeyi dondurmaz. Gövde önceki ve sonraki gövde anahtarı arasında akar.
  - Gövde anahtarında verilmeyen tek kanal, o kanalın iki yanındaki açık değeri ≤12 kare aralıklıysa arasından akar.
    Örnek hata: yalnız boyun veren silme anahtarı I.G'nin geri çekilme x'ini 3 kare dondurup sonra tek karede 9 px sıçratıyordu (1096). Düzeldi.
  - Uzak aralıkta eski tutma kuralı geçerli. İlk denemede her kanal 80 kare boyunca kayıyordu, bu yüzden sınır konuldu.
  - FK uzuv, iki yanındaki FK değeri ≤12 kare aralıklıysa arasından dolar.
- I.G'nin çömelme kolları içeri çekildi: (80,−26)/(74,−22). Kalkarken eli MKR'nin kaval kemiğine değmiyor (1067–68 teması gitti).
- Denetim (`stops.py`: bir karede >3 px giden eklemin sonraki karede %35'in altına düşmesi):
  - MKR'de inişten sonra yalnız ön ayağın yere basması kaldı (doğal temas).
  - Kalanlar kasıtlı: yakalama, diz darbesi, ayak basmaları.
  - `dovus.piv` md5'i değişmedi (27dfaf25…).

### İnsan gibi durma (kullanıcı: "çok movement buglı/kötü ve insan durmuyor")

Bütün parça kare kare izlendi. Sorunlar:
- İki karakter de manken gibi duruyordu: gövde dik, bacaklar düz, kollar gövdeye yapışık sarkıyordu.
- I.G'nin uçuşunda bacaklar mutlak açıyla kalıyordu. Gövde düşerken bacaklar yerde "ayakta duruyor" gibiydi; kol dimdik yukarı bakıyordu.
- Kalkışta kollar başın üstünden aşağı, yel değirmeni gibi dönüyordu.
- Diz çökmede arka bacak yere uzanıyordu (spagat gibi).
- Dizden önce MKR'nin arka ayağı 72 px geride gerili kalıyordu, sonra 2 karede öne savruluyordu.
- Gardda yumruklar kafanın içindeydi.
- Yatarken kollar yer çizgisinin altına iniyordu.

Senin karelerinden ölçülen duruş (kare 1010–1018, MKR I.G'nin başında):
- gövde öne 23°, baş öne 23°;
- bir kol aşağıda (90°), öteki geride (140°);
- bacaklar açık, ön ayak önde.

Düzeltmeler:
- **MKR duruşu:** öne 12°, dizler bükük (kalça 90), bir kol aşağıda hafif bükük (92,−24), öteki geride (128,−24). Baş, bakışı izler.
  - İnişten sonra, yakalamada (itişi dizleriyle karşılar), bilek bükmede (öne 16°, bastırır) ve dizden sonra bu duruşa döner.
  - Sonda I.G'nin başında senin pozunu alır: öne 22°, baş 24°, kol geride (134,−20).
- **I.G'nin düşüşleri:** gövde tahta gibi geriye devrilir, bacaklar gövdeyle birlikte döner. İnişe yakın dizler yukarı toplanır. Kollar geride kalıp yanına düşer.
  - Dizden sonraki uçuşta dizler katlı kalır, bacaklar gövdeyle döner. Böylece baldır yerin içinden geçmez ve ayak sıçramaz (önceden 85 px).
- **Kalkış:**
  - Önce başını kaldırır.
  - Dirseklerine dayanır, sonra oturur (eller arkada yerde).
  - Ayaklarını çeker, bir elini yere basıp çömelir.
  - Ayağa kalkarken arka ayağı geri gider. MKR'ye doğru ilerlemez.
  - Kollar baştan aşağı dönmez; yerde yanında durur.
- **İkinci deneme:** dirseklerine dayanır, tek eliyle MKR'ye uzanır, çöker.
- **Gard:** yumruklar çenenin önünde, kafa çemberinin dışında. Hazırlıkta arka yumruk biraz geri çekilir ("tavuk kanadı" yok).
- **Diz çökme:** arka dizi yerde, uyluk dik, baldır arkada yerde.
- **Diz darbesi:** MKR önce arka ayağını toplar, sonra ön ayakla içeri girer. Arka ayak yerden kopar, diz alttan yükselir.
- **Yürüyüş:** `walk(crouch=5, bob=0.5, swing_h=11)`. Dizler bükük, kalça 5 px iner-kalkar (önceden 10). Sallanan ayak yerden 11 px kalkar (önceden 20). Kollar 14° salınır.
- **`rig.ground_clamp`** (yalnız smooth aktör): dirsek, diz ya da uç zeminin altına inerse uzuv en yakın yatay yöne doğru döndürülür. Dönüş sürekli, sıçrama olmaz.
- Yeni seçenekler varsayılan olarak kapalı. `dovus.piv` md5'i değişmedi.

Denetim:
- `qa.py`: 177 bulgudan 20'ye indi. Zemine gömülme kalmadı.
  - Kalanlar kasıtlı: diz darbesi temasları, yumruk ve yakalamanın hızı, düşünce sırtüstü kayma, yürürken ayak kalkışı.
- Senin 0–1030 arası karelerin bayt bayt aynı.

Gerçekçilik puanı (STIL §11, /10):

| Fizik/ağırlık | Uzuv/poz | Hareket sebebi | Vuruş | Okunurluk/zamanlama | Kamera/VFX |
|---|---|---|---|---|---|
| 8 | 7 | 8 | 8 | 7 | 8 |

Hâlâ zayıf olanlar:
- I.G, MKR'nin bir kol boyu önünde kalkıyor ve kalabalık görünebilir.
- Dizde iki gövde iç içe giriyor.
- Yürüyüşte geçiş pozu biraz dik.

### 1082–1109 düzeltmesi (kullanıcı: "1082 1109 civarı tek kötü")

- Kamera, I.G geri çekilirken 25 px sola kayıyordu. Bu yüzden geri çekilme ekranda yerinde yürüme gibi görünüyordu. Kameranın sol payı 44'ten 16 px'e indi; bu bölümde kamera sabit.
- Geri çekilme artık 2 adım (önceden 3 kısa adım vardı). Dizler bükük (kalça 86–88), önce arka ayak geri basıyor, sonra ön ayak sürünüyor. I.G dikleşmiyor.
- Kollar yarı gardda, yumruklar göğsün önünde. Önceden kol öne uzanmış "T-rex" gibi duruyordu.
- Ağız silme: el ağza gidiyor, kolun tersiyle siliyor, sonra elini çene önüne kaldırıp kana bakıyor. Önceden el karın hizasında "K" biçiminde bekliyordu.

### 1082–1109 ani hareketler (kullanıcı: "hala orda ani movementlar var")

Kare kare eklem hızı ölçüldü. Ani olanlar:
- Ön ayak 3 karede ~40 px sürünüyordu (20 px/kare).
- Yarı gard ve el-ağız hareketi 2 karede bitiyordu. Sebep: geri çekilmenin son anahtarı sonraki anahtarla çakışıyordu; kol bekleyip 2 karede gidiyordu (18 px/kare).
- Gard tek karede açılıyordu ('o', 23 px/kare).

Düzeltme:
- Adım periyodu 6'dan 9 kareye çıktı: arka ayak 4, ön ayak 5 kare. Ayak hızı en çok 10 px/kare.
- Yarı gard 6 karede kalkıyor.
- El ağza 5 karede gidiyor, silme 4, ele bakma 5 kare sürüyor. Gard 'io' ile 5 karede alınıyor.
- Bölümde yumruğa kadar hiçbir eklem 11 px/kareyi geçmiyor. Parça 15 kare (0,8 sn) uzadı.

### MKR'nin öfke patlamaları (kullanıcı: "titreme açısından değil, göz parlama, aura gibi")

Öfke titremeyle değil, kullanıcının kendi efektleriyle veriliyor. Hepsi MKR'yi kare kare takip ediyor. Her efektin açılıp kapanması yumuşak (smoothstep), ani açılma yok. Karakter hareketleri hiç değişmedi (qa çıktısı birebir aynı).

Kullanılan efektler (kullanıcının dosyasından ölçüldü):
- **Göz:** BTS head glow (fc0000). Hale, iç parıltı ve çekirdek olmak üzere üç kat. Başın ön yüzünde duruyor.
- **Göz parlaması:** aynı parıltı 5 karede büyüyüp sönüyor; gözden yana uzanan kırmızı çizgi. Destello 01 önizleyicide çizilmediği için kullanılmadı.
- **Aura:** AR 2-2, üç kat. Renk a00000; saydamlık 188 / 188 / 211, kare 899–946'daki gibi. Tabanı yerde ve karakterlerin arkasında, I.G okunur kalıyor. Patlama boyunca yavaşça büyüyor.
- **Kıvılcım:** electricidad (c70000, ölçek 0,10–0,13). Ön kollarda; her kıvılcım 2 kare yaşıyor.
- **Ten:** öfkede MKR'nin rengi siyahtan 3e0000'a geçiyor (kare 866 ve 884'teki gibi).
- Impact karelerinde (siyah ve ters) aura, kıvılcım ve ten rengi yok. Göz yanmaya devam ediyor.

Zamanlama:

| Kare | Olay | Efekt |
|---|---|---|
| ~1059 | Yere indikten sonra bakışı I.G'ye kilitleniyor | Göz yanıyor ve sona kadar yanık kalıyor; parlama |
| 1076–1108 | I.G ayağa kalkıyor ve onun bakışı altında geri çekiliyor | Küçük aura (0,55), kıvılcım, ten 0,6, parlama; sonra sönüyor |
| 1130–1176 | Yumruğu yakalıyor, büküyor, diz atıyor | Büyük aura giderek büyüyor; kollarda sürekli kıvılcım, ten tam koyu kırmızı. Dizden sonra 18 karede sönüyor |
| 1198–1220 | Yerdeki I.G'nin üstünde duruyor | Aura yavaşça yükseliyor ve kalıyor; parlama ve kıvılcım. Sonraki parçaya geçiş |

Puan (STIL §11):

| Ölçüt | Puan |
|---|---|
| Akıcılık | 8 |
| Okunurluk | 8 |
| Ağırlık | 8 |
| Poz | 8 |
| VFX | 8 |
| Hikâye | 8 |

## Parça 2: İkinci crashout (kare 1221–1450, `mkr_crash.py`)

Kullanıcı: "kamera MKR'nin yine önüne gelsin, MKR kafasını tutsun ve kıvransın, aura her saniye güçlensin; sonra benim tarzımda kaliteli bir impact frame sequence; sonra bütün aura ve güç (sağ) yumruğa iletilsin, yumruğunu geriye ve yukarı kaldırsın; aura elektrik gibi her yere dallansın, kalın kalın, slow mo, yerden de yükselsin."

Referans: kullanıcının ilk crashout'u (856–899). Önden büyük MKR, kırmızı küreler (yubarlak), kollarda electricidad, rengin koyu kırmızıya dönmesi, 889–896 arası impact dizisi, ardından dev aura geniş planı.

| Kare | Çekim | İçerik |
|---|---|---|
| 1221–1292 | Önden yakın plan | MKR başını tutup kıvranıyor. Her saniye (1226, 1244, 1262, 1280) bir güç dalgası geliyor: aura bir kademe büyüyor, ekran kırmızı parlıyor, kamera dönerek sarsılıyor, yumruklarda kırmızı küreler beliriyor, ten koyulaşıyor. Kıvılcım sayısı artıyor; 3. dalgadan sonra yerden taşlar kalkıyor. 4. dalgada kolları açılarak patlıyor. Kamera yavaşça yaklaşıyor. |
| 1293–1302 | Impact dizisi | 10 kare, her biri farklı (aşağıda). |
| 1303–1346 | Geniş yan plan | Dev aura (AR 1-1 ve 3 kat AR 2-2) ve yükselen taşlar. Ardından aura küçülüp yumruğa kayıyor; yerden yumruğa ince şimşekler akıyor ve yumruk parlıyor. |
| 1347–1368 | Yumruk yakın planı | Kullanıcının çizili yumruğu (KJ punch2), pembe-kırmızı katmanlı ve içten parlıyor. Etrafında siyah alev (siyah AR 2-2), arka planda koyu kırmızı gradyan. Referans görseldeki gibi. |
| 1369–1450 | Kaldırış ve şimşek | Sağ yumruk geriye-yukarı kalkıyor, gövde yay gibi geriliyor, öbür kol I.G'yi gösteriyor. Kalın kırmızı şimşekler (koyu kontur, kırmızı gövde, açık çekirdek) yumruktan her yöne dallanıyor; yerden de gökyüzüne yükseliyor. Ağır çekimde büyüyorlar: uçları sivri, 6–8 px/kare. Her biri bir süre kalıp sönüyor, yerine yenisi geliyor. Kamera yavaşça geri çekiliyor. |

Impact dizisi (kullanıcının 889–896'sındaki dil, her kare tek):
1. Siyah zemin, beyaz siluet, yerden beyaz smear dikenleri (890).
2. Beyaz zemin, siyah siluet, çapraz iğne çizgileri (892), kamera −6°.
3. Kırmızı gradyan, dev siyah aura, beyaz siluet.
4. Siyah zemin, KJ light yıldızları ve DUZT4 izi (893), kamera +5°.
5. Anime impact resmi (impact1), beyaz patlama MKR'nin arkasında, siyah siluet.
6. Beyaz zemin, gri ışınsal Destello 04 (895).
7. Siyah zemin, çatlaklar ve impact halkası.
8. Siyah zemin, kırmızı siluet, kalın kırmızı şimşekler (sonrasının habercisi).
9. Beyaz flaş.
10. Karanlıkta yalnızca iki kırmızı göz.

Teknik:
- **Önden figür (FrontFig):** rig yan görünüş için yapılmış. Önden görünüşte eklemler doğrudan hesaplanıyor.
  - Bacaklar: kullanıcı ilk denemede "bu ayaklar ne" dedi (dizler yana açılmış "M" bacak). Artık ayaklar omuz genişliğinde, bacak neredeyse düz. Çömelince uyluk kameraya doğru kısalıyor, dizler hafif içe dönüyor.
  - Kollar: eller başa giderken dışarıdan yay çiziyor. Dirsek her zaman aşağıda ve dışarıda, takla atmıyor (önceden bir karede 69 px zıplıyordu).
- **Şimşek (Bolt):** zikzak polyline; kökte kalın, uca doğru inceliyor; dallanma derinliği 2. Büyüyen ön uç sivri, böylece "sosis" gibi küt görünmüyor. Yumruktan çıkanlar yumrukla birlikte hareket ediyor.
- **Ayaklar (kullanıcı: "ayaklar ters duruyor"):** yumruk kalkarken öndeki ayak yanlışlıkla arkaya taşınmıştı. İki ayak kalçanın arkasında kalınca dizler ters görünüyordu. Artık öndeki ayak yerinde (diz önde bükük), arka ayak geri basıyor: hamle duruşu.
- Parça 1'in kareleri bayt bayt aynı; qa bulguları değişmedi.

Puan (STIL §11):

| Ölçüt | Puan |
|---|---|
| Akıcılık | 7 |
| Okunurluk | 7 |
| Ağırlık | 7 |
| Poz | 7 |
| VFX | 8 |
| Hikâye | 8 |

Zayıf yerler:
- Eller başa giderken kollar önce yana açılıyor (~1226), bir an T pozu gibi görünüyor.
- Yerden çıkan şimşekler biraz çalı gibi duruyor.
- Destello 01 önizleyicide görünmüyor; Destello 04 ve diğer tüm varlıklar görünüyor.

## Deneme: Ingilizce tariften tam dovus (kare 1032–1294, `deneme.py`)

Ayri dosya: `cikti/MKR_vs_IG_deneme.piv`. `MKR_vs_IG_devam` dokunulmadi. Onceki kisa denemenin yerine gecti.
Tarif 30 fps ve ~90 kare diyordu. Dosya 18 fps'te kaldi; 8 bolum tarifin saniyeleriyle ~14.6 sn (263 kare) tuttu.

- Kanal sistemi: kalca x/y, egim (lean/chest/neck), eller gogse gore, ayaklar dunyada. Ayak yalnizca
  `step` ile kalkar; boylece basan ayak kaymaz. Vurus hedefleri ("aim") en son, govdeler bitince cozulur.
- **Insan eklemi kurali (yeni, onemli):** dirsek ve diz yonu ipucu vektoruyle degil, sabit bukulme yonuyle
  kurulur. Yuzun baktigi uzayda kol hep +1 (on kol one katlanir), bacak hep -1 (kaval geriye katlanir).
  Govde donse de (takla, ucus) kural ayni kalir. Bu kural ters
  kirilmayi onler ama ani savrulmayi bitirmez: olcumde ani oynama 47'den 26'ya indi. Kalanlar en cok
  taklada, donen tekmede ve yakalama/diz kisminda.
- Yakin dovus araligi: kalcalar ~90–100 px arali olmali. Daha yakinda kafalar ust uste biniyor; daha uzakta
  yumruk (kol 78 px) yetismiyor. Katlanma ve egilmede kalca geri, bas one gider; kafalar arasi >= 45 px tutuldu.
- Orijinal sahne pozlari (B1–B5, A1–A3, B8–B9) kanallara cevrildi (`from_pose`). B1 ve B5 tarifte farkli
  yer hizasinda cizilmisti; dikey kaydirmayla ayak yere oturtuldu.
- Ucus balistik yay. Takla govde ortasi etrafinda doner, en alt nokta yere degecek sekilde kalca yuksekligi
  hesaplanir. Ayaklar 3 karede sarkik halden toplu hale gecer.
- **Kullanici: "durust olmak gerekirse kotu".** Kendi puanim (hepsi 7-8) gecersiz: video bastan sona
  izlenmeden, kare goruntulerinden verilmisti. Zayif yerler:
  - figurler dip dibe, karsi yumruk ve savusturmalar okunmuyor;
  - takla kare basina 30 derece donuyor, kosu ve donen tekme kopuk;
  - seri yumruk yelpazesi gri bir kama gibi;
  - 8 bolum bir seferde yapildi, hicbirine yeterince emek dusmedi.

## Deneme 2: yalniz ilk karsilasma (kare 1032–1091, `deneme.py` bastan yazildi)

8 bolumluk surum kullaniciya kotu geldi. Kullanici "Ilk karsilasmadan basla" dedi. Tek bolum, 60 kare (3,3 sn).
Eski 8 bolumluk kod git gecmisinde duruyor.

- **Kollar aciyla hareket eder** (ust kol + dirsek bukulmesi). Eskiden el duz cizgide tasiniyordu; el omza
  yaklasinca dirsek savruluyordu. Hedefe degen karede aci hedeften cozulur (`reach`).
- Her vurus: hazirlik (ters yone cokme) -> hizlanma -> temas -> takip. Basma, kalca ve omuz birlikte girer.
- Smear, kolun ara zamanlardaki gercek yeridir. Kroşede yelpaze boyle okunuyor.
- Hit-stop'ta zaman cok yavas akar, tam donma yok.
- Darbede once kalca geri gider, kafa bir an yerinde kalir, sonra govde yumrugun ustune katlanir.
- Mesafe: egilirken MKR'nin kalcasi 133 px uzakta, vurusta 108 px. Kafalar en yakin anda 41 px.
- Olculdu: basan ayak kaymasi 0, yetismeyen bacak 0, ilk 1031 kare bayt bayt ayni.
- Puan verilmedi: kareler tek tek kontrol edildi, normal hizda izlenemiyor. Akicilik karari kullanicinin.

### Deneme 2, devam: 3B kamerali seri yumruk (kare 1092–1206, `deneme_seri.py`)

Kullanici: "ileriye yumruklar ustten dusmesin", "seri yumrugu coklu 3d kamera angle'lari ile yap, hayal gucunu kullan".

- **Ileri yumruk duz cikar.** Kaburga/cene onunden hedefe duz cizgi; kol omzun ustunden donmez.
  Ilk bolumdeki ustten savrulan krose de duz sag yumruga cevrildi (kare 1048–1056).
- Iskelet 3 boyutlu, kamera perspektif. Uzuvlar "çıbuk" parcalariyla, kameraya yaklastikca kalinlasarak ve
  derinlik sirasiyla cizilir. Ayni renkte uzuvlar ust uste binince ince kenar cizgisi ayirir.
- Cekimler: yandan arkaya donus / omuz ustu (sayilabilir 5 yumruk) / I.G'nin gozunden / arkadan vinc gibi
  dolanan / tepeden donen / yandan son yumruk ve kolun geri cekilmesi.
- Kamera I.G'nin tam arkasindan gecerken yukselir; yoksa I.G, MKR'yi kapatiyor.
- **3B sahnelerde zemin/izgara yok.** Kullanici: "3d kamera sahneleri yer olarak belli olmasin". Izgara kaldirildi.
- **Buyuk vurus gerilmesi** (kullanici eskisine "cok kotu" dedi: kol buzulmus, agirlik onde). Dogrusu: govde geriye
  yay gibi, agirlik bukuk arka bacakta, on bacak uzanmis, arka kol geride neredeyse duz, on kol rakibi nisan alir.
- Olculdu: 56 yumrugun hepsi govdeye degiyor, MKR'nin ayagi kaymiyor.
- 3B karelerde karakterler tek cop adam degil, ayri cizgiler (karede en cok ~280). Pivot'ta elle duzenlemek zor.

**Guncel durum:** ilk karsilasma geri geldi (1032–1074) ama icindeki aparkat ve katlanip ucma cikarildi:
I.G'nin duz sagi bosa gider, iki adim geri kacar, MKR egildigi yerden kalkip dalar. Seri yumruk 1075–1189.
Yukaridaki kare numaralari eski surume ait. Aparkatli surum git gecmisinde.
Kullanicinin kendi karelerindeki aparkata (1026–1030) dokunulmadi.
- **Dis cizgi:** hep beyaz ve cok ince (ekranda 1 px), kamera yaklasinca kalinlasmaz. Kalin ya da renkli
  dis cizgi kullaniciya kotu gorundu.

### Deneme 3: kurulma + rontgenli son darbe (`deneme_son.py`, Pivot kare 1174–1250)

- **Kurulma pozu (son hali):** dirsek yandan acilip omuz hizasinda geriye gider, yumruk kulagin arkasinda yukarida
  (L sekli), on kol bukuk ve one, agirlik bukuk arka bacakta. Kolu duz arkaya acmak insan gibi durmadi.
- Vurusta yumruk kulak hizasindan DUZ gider, on kol kaburgaya cekilir, arka omuz one doner.
- Impact dizisi: siyah/beyaz isin, beyaz/siyah diken, kirmizi halka, 12 kare yandan rontgen, halka,
  kullanicinin `impact1` patlamasi, soluk flas.
- Rontgen: her kemik once acik kenar, sonra dolgu; catlaklar darbe noktasindan dallanir, cene ayri doner,
  yumruk kemikleri kafayla birlikte ilerler (ayrilmaz).
- Onizleme araci duzeltildi: capraz cizgiler ince cikiyordu, uclar boncuk gibi gorunuyordu (.piv'de sorun yoktu).
- Impact karelerinde bir karede ~590 cizgi var.

### Deneme 4: Naoya (`deneme_naoya.py`, Pivot kare 1245–1335)

Kullanici: "naoya gelsin, tekme atarak igyi havaya firlatsin, ig yere dusmeden dokunup cama cevirsin";
"basit stickman yap, boyle sacli kiyafetli basitce".

- Tasarim (kullanicinin attigi resimden, YUZSUZ): zeytin-sari duzgun sac, lacivert genis kollu kimono, icinde beyaz
  yakali gomlek ve manset, uzun pileli acik gri hakama, belde fiyonk; etegin altindan ayaklar az gorunur. Isim etiketi YOK (kullanici kaldirtti). Ayri figur yok, hepsi "çıbuk" cizgileriyle.
  Ilk surum (diken sac, acik kimono) "naoyaya benzemiyor" diye geri cevrildi.
- Gelisi: iki karede bir ATLAR; izi kendi renklerinde incelen firca cizgileri. Tekmede tek siyah kare var.
- **Cam sahnesi sade ve komik** (kullanici: "havali flashli degil, basit ve goofy"): flas, isin, sicrama yok. Naoya bir eli
  belinde yurur, eliyle dokunur (yazi, parmak ve cizgi yok); I.G sapsal pozda (kollar havada, YUZSUZ) cam olur, bir an havada
  asili kalir, dusup koselerinin ustunde sallanir.
- **3B -> 2B eklem hatasi** (kullanici buldu): omuz/kalca genisligi yan gorunuste de duruyordu, eklemler kalin gorunuyordu.
  Artik `width3d` ile kamera yana donerken sifira iner. Yeni 3B sahnelerde de ayni kural.
- Son darbe bolumunun sonundaki bekleme 6 kare kisaldi.

### "Daha az AI dursun" (kullanici, son sahneler icin)

- Surekli suzulen kamera yok: sabit cekim + kesme.
- Saydam mavi hayaletler, cerceveler, gri toz yuvarlaklari, geometrik yazilar kaldirildi; yerine kisa kalem cizgileri.
- Bekleyen karakter gardda donup kalmaz: MKR kollarini indirir, irkilir, ucan I.G'yi basiyla izler, egilip cama bakar.
- Kumas ve sac harekete geç uyar (etek, kol, tutamlar gecikir).

### Deneme 5: kilic (`deneme_kilic.py`, Pivot kare 1336–1621)

Kullanici: "mkr kafasini kasisin, ortasinda onune kilic dussun, alsin ve cama surup kivilcim cikarsin, sonra slash icin
gerilsin, on yogunluklu capraz 3d kamera acisi".

- Cekim 1 (sabit, yakin): kasir; kilic saplaninca eli kafasinda donar, kilica bakar, yukari bakar, sonra alir.
- Cekim 2 (sabit, yandan 2B; kullanici: "sadece gerilme 3d olsun"): kilic ucu camin yuzeyinde soldan saga kayar.
  Kivilcimlar gercek parcacik (hiz, yercekimi, omur), uc hizlandikca cogalir. Camda cizik kalir, taze kismi turuncu.
- Cekim 3 (3B, ~104 derece gorus acisi): "fov fazla olsun, naoyayi da gostersin". Uc sey yan yana dizilince sigmiyor;
  kesme aninda MKR camin capraz onune (kameraya yakin) alindi: onde buyuk MKR, arkada cam, solda Naoya.
- Gerilme: kilic kameraya YAKIN omza alinir. Uzak omuzda vucut kilici kapatiyordu.
- Siyah kolu siyah kafanin onunden gecirme: el basin arkasinda, dirsek disarida olunca okunur.
- Ikinci tur, "daha yavas ve akici yap, ai duruyor": sure 6.7 -> 14.6 sn. Robotik durmanin sebepleri ve cozumleri:
  - El her ara anahtarda duruyordu -> `track` artik surekli egri, ara noktadan hizini koruyarak kavisle gecer.
  - Butun vucut ayni karede baslayip bitiyordu -> kalca, gol +1, gogus +2.2, bas +3.4 kare gecikir; kilic bilekten gecikir.
  - Hazirlik ve oturma yoktu -> cekmeden once coker, tepede hafif fazla gider, sonra yavasca yerlesir.
  - Kasima esit sinustu -> uc kisa, duraklama, iki uzun.
  - Silindi: kilic pariltisi, duzgun koseli kivilcim yildizi, gri savrulma izi, irkilme cizgileri, kamera titremesi.
- Ucuncu tur, "surmeden once isinlaniyor / camin ortasina degil yanina / daha cok bounce":
  - Kesmede karakterin YERI degismez. Cama gercekten yurur; 3B gecisteki yer kaydirma hilesi de kalkti.
  - Kilic camin yan kenarina vurur, iki kez seker, kenar boyunca asagi surter (yolda bir an takilir, kurtulup hizlanir).
  - `Spring`: govde kanallari anahtarlari sonumlu yayla izler (kalca sert, bas yumusak) -> overshoot + settle bedava gelir.
  - Tepki: cam vurusta devrilir gibi olup sallanir, kivilcim yerden seker, Naoya irkilir.

### Deneme 6: atomik kesik (`deneme_atom.py`, Pivot kare 1640-1729)

Kullanici duzeltmeleri: "gerilip atildigi sahne 3d, sadece slashlar 2d", "ileri atilsin: Naoya'nin bile ilerisine",
"son atilma daha hizli, buildup'li", "atildiktan sonra hicbir sekilde vucudu hareket etmesin".

- Atilma: 16 kare sikisma (3B, 1622-1637), 2 kare firlama, sonra FIRLADIGI AN 2B siyah sahneye kesilir (kullanici: "gecip sahne
  baslamasin, direkt gecsin"). Hareket kesmede surer: 3B son kalca x -40, 2B ilk -165, ayni hiz. Ilk kesik pesinden cizilir.
- MKR inince DONAR (`A.STILL`): siyah sahnede de sonucta da tek poz. Kesikler kendiliginden cikar.
- IMPACT FRAME KURALI: kamera hic oynamaz (zoom, titresim yok), her biri 1 kare, alakasiz renk yok. Shake ancak BITTIKTEN sonra.
- Iki renk siniri: `Mono` cizici butun renkleri murekkep / ters murekkebe cevirir. Gri ve saydamlik yok.
- Beyaz ustune beyaz: figurler ters renkte konturla ayrilir, kesikler figurlerin ARKASINA cizilir.
- Kesik: iki ucu sivri igne; dogunca kalin, dort karede incelir, 1 px ip olarak kalir. Yonler altin aciyla dagilir.

### Deneme 7: sonuc (`deneme_sonuc.py`, Pivot kare 1730-1889)

Kullanici: "ignin cami kirilsin ve yaralansin, naoyanin bacagi ve ust vucudu ayrilsin kanlar icinde, patlasin sonra".

- Olduren kesik ilk kesiktir: ayni yatay cizgi siyahtan beyaza gecerken yerinde kalir, Naoya'nin belinden gecer.
- Gecikme sakasi: cam once catlar, sonra dagilir; Naoya dogrulur, ellerine bakar, rahatlar, SONRA ayrilir.
- Cam: dikdortgen 8 dogruyla bolunur, her parca ayri duser (yercekimi, sekme, donus). Yarisi I.G'nin arkasinda cizilir.
- Parcali cizim: `Part` vekili person()'in cizgilerini donusturur; ust ve alt ayni kodla cizilir.
- Kan: opak damla, hareket yonunde incelir; yere degince farkli derinlikte leke olur.

### Deneme 8: kilic kirilir, firlatilir (`deneme_firlat.py`, Pivot kare 1890-2135)

Kullanici: "sonda kilic parcalara ayrilsin, sonra mkr firlatsin kilici, sonrasini sen dusun".

- Kilic uc hamlede catlar (1902, 1911, 1916), 1923'te dagilir. MKR once basini, sonra elini oynatir; kirik sapa bakar.
- Dogrulur, ayaklari yerinde doner, sapi firlatir (2014). I.G arkasina bakmadan yakalar (2026), kalkar, doner, sapi birakir (2095).
- Son: ikisi de yumruk gardinda (silah yok, el ele dovuse donus). Devami acik.
- Donus: `Act.pose` yaw acisini 3B'de cevirir; bacaklar duzken donulur, eklem ters atlamaz.
- Dirsek hep ayni yone bukulur; el omzun ustune ONDEN gider (arkadan gidince dirsek ters doner).

### Deneme 9: son yumruk dovusu (`deneme_yumruk.py`, Pivot kare 2136-2490)

Kullanici secimi: "Son yumruk dovusu". Ikisi yorgun, yarali, silahsiz. Kimin kazandigi ACIK; sonu kullanici belirleyecek.

| Pivot kare | Olay |
|---|---|
| 2136–2178 | Genis: agir adimlarla yaklasirlar; I.G bir eliyle yarasini tutar |
| 2179–2246 | MKR'nin savurmasi bosa gider (I.G altindan egilir) → karin (2205) → aparkat (2219); MKR geri sendeler, ayagi kanda kayar, diz coker (2243) |
| 2247–2348 | I.G bitirmeye gelir; MKR dizinden firlayip kafa atar (2272) → yuz (2294) → karin (2307) → tepeden (2324); I.G kapaklanir (2333) |
| 2349–2368 | Yakin: I.G kandan dogrulur |
| 2369–2421 | Genis: MKR ellerini dizlerinden kaldirir; bakisirlar, birbirlerine atilirlar |
| 2422–2465 | Yumruklar AYNI ANDA iner (4 siyah-beyaz kare, kamera sabit), donup kalirlar, kollar duser |
| 2466–2490 | Genis: alin alina dayanip ayakta kalirlar |

- `python3 deneme_yumruk.py` cikti dosyasinin ilk 2135 karesini aynen alir, gerisini yeniden yazar (ana `MKR_vs_IG_MAIN.piv` gerekmez).
- `Dov`: `Act` + `pin` (yumruk hedefe, el yere/dize tam oturur) + `carp` (carpisma aninda govdenin hizi sifirlanir; yoksa yay yuzunden iki kafa ic ice geciyor).
- El omuz hizasindan gecerken dirsek bir karede ters atlar: kurulurken ve vururken eli govdenin ALTINDAN (0, +32) ya da USTUNDEN gecir.
- Karsi karsiya iki yumrukta kalca arasi 148 birim: kollar duz, kafalar ayrik kalir.
- Yorgunluk: vurustan sonra dengesi kacan adim, yarayi tutan el, dizlere dayanan eller. Nefes / titreme yok.

### Deneme 10: son (`deneme_final.py`, Pivot kare 2491-2788)

Kullanici "sen sec" dedi. Secim: I.G ayakta kalir ama MKR'yi oldurmek istemez. Hikayenin basindaki "Join me" teklifi tersine doner.

| Pivot kare | Olay |
|---|---|
| 2491–2544 | Alin alina; MKR son bir yumruk atar (2528), gucu yetmez, yumruk gogse dokunup kayar |
| 2545–2575 | MKR'nin dizleri cozulur, kicustu duser (2557); dayandigi sey gidince I.G de one tokezler |
| 2576–2623 | MKR kalkmaya calisir, eli kanda kayar (2588), basi duser; I.G iki adim yaklasir |
| 2624–2669 | I.G elini uzatir: "JOIN ME"; MKR ele bakar, uzanir, yarida durur, yine uzanir |
| 2670–2692 | Eller degmeden MKR'nin eli karelere ayrilir (o bir virustu); once kol, sonra govde, en son basi |
| 2693–2741 | I.G yakalamaya atilir, avucunda tek kare kalir |
| 2742–2788 | Genis: son kare de yukselir, I.G arkasindan bakar |

- `KEM`: uzuvlar sirayla (parmak ucundan basa) 11 birimlik izgara karelerine doner; kareler yavas kopar, sonra hizlanir. Saydamlik / hayalet yok.
- `Son.pose`: oturan figurde diz yukari bakar.
- Bu bolumde impact karesi yok; tek kamera sarsintisi MKR yere dusunce.

### Deneme 11: iz (`deneme_iz.py`, Pivot kare 2789-3004)

Kullanici: "Kisa sahne ekle" (MKR'nin donecegini belli eden kapanis). Virus dokunmayla bulasti: I.G, MKR'yi yakalamaya calistigi elinden kapar.

| Pivot kare | Olay |
|---|---|
| 2789–2819 | I.G basini egip arkasini doner; donunce elindeki siyah kare gorunur |
| 2820–2866 | Topallayarak gider (yaralisi 2. bacak: kisa adim, govde coker); 2840'ta yakin plana kesme |
| 2868–2896 | Kare bir kez yanip soner; I.G elini kaldirip bakar, iki kare daha cikar |
| 2897–2911 | Elini iki kez silkeler, gitmez |
| 2912–2937 | Kareler kolundan yukari tirmanir; I.G geri kacar, obur eliyle kolunu tutar; yuzune varinca kesilir |
| 2938–3004 | Karanlik: beyaz kare imlec gibi yanip soner, yazar: "MKR: I'M IN." |

- "I'M IN" iki anlamli: "JOIN ME" teklifine "varim" ve "icerideyim".
- Donus `yaw` ile gercek 3B donustur; yuzdeki izler `cos(yaw)` ile kayar, yakin/uzak kolun cizim sirasi degisir.
- `virus()`: kareler kemige bagli (kemik, u, yan); elden omza dogru sirayla dogar.
