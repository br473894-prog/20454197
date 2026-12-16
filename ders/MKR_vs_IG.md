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
| **TK** | Yerleşik çöp adam, açık zeytin `#808000`. | I.G'nin kız kardeşi ("Yo, sister"). |
| **YETO** | Yeşil. Silahı "Split Soul Katana". Her cümlesi "Ga" diye başlar. | MKR'nin yardımcısı. |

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
   - I.G karanlık bir boşluğa düşer. TK onu yerde bulur ve enerjiyle iyileştirir.
   - Güçlenen I.G, YETO'yu tek yumrukta öldürür (kan efekti).
5. **548–674.** MKR arkadan gelip TK'yi öldürür.
   - I.G: "How dare you take away her life?! HOW DARE YOU!" MKR güler: "ouhhahah".
   - I.G sarı parlayarak güçlenir, büyük patlamalar olur.
6. **676–798.** MKR yerde oturuyor. "MKR: Look I.G. This is your last chance. Join me."
   - I.G el sıkışır ("You made the right decision"), sonra ihanet eder: MKR'nin kafasına vurur, kan çıkar, ekranda "404" yazar.
7. **800–946.** Mavi ekran: ":( Your PC ran into a problem". Sonra ":) you need to suffer", ekran kırmızıya döner.
   - MKR bozuk (glitch) hâlde ayağa kalkar ve beyaz siluetlerle dönüşür.
   - I.G uzaktan bakarken MKR kırmızı aura ve uçan kayalarla güç toplar.
8. **948–1030.** MKR ışınlanıp I.G'yi duvara yapıştırır.
   - Geri dönüşler: reddedilen teklif, YETO'nun ölümü, el sıkışma ihaneti.
   - MKR: "YOU DESERVE THIS". I.G'yi yere atar ve tekmeler (kan).
   - 1018–1022: MKR, yerde yatan I.G'nin üstünde soluklanır, eğilir.
   - 1023–1028: I.G'yi yakalayıp savurur. Siyah-beyaz siluet impact kareleri ve savurma izi var.
   - 1029–1030: zemin kadrajdan çıkar (havadayız). MKR kolu yukarıda, aparkatla I.G'yi havaya fırlatmış.
   - **Devam buradan:** I.G havada, MKR altında. Konumlar: I.G (134,145), MKR (240,167), ikisinin de ölçeği 1.0.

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
