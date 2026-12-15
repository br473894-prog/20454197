# Ders 1 – VFX paketi incelemesi

> "Önemli olan arka plan, havalı kıyafetler ya da grafikler değil;
> önemli olan animasyonun akıcılığı ve VFX'ler."
> "12 fps ile bile şaheserler çıkar." (3+ yıllık Pivot deneyimi)

## Paketin yapısı

`vfx_pack.piv` içeriği:

- **Ayarlar:** 854×480 tuval, **12 fps**, tek boş kare.
- **Figür tipleri:** 351 adet. Paket bir *kütüphane*: efektler animasyonda kullanılmayı bekliyor.
- **Katalog:** `katalog/katalog_00..08.png` (yeniden üretmek için `python3 katalog_yap.py`).
- **Örnek diziler (12 fps):** `katalog/dizi_*.gif`.

## Asıl teknik: aşama aşama (flipbook) VFX

Efektler tween ile **büyütülmüyor**. Her kare için ayrı bir figür tipi çizilmiş ve
her karede sıradaki aşama konuyor. Bütün aşamalar **aynı kök noktaya hizalı**, bu
yüzden yerine koyunca kusursuz oynuyor.

### Diziler

| Dizi | Aşama | Ne yapıyor |
|---|---|---|
| Explosion Smoke 1–21 | 19 | Patlama dumanı. 3 karede küçükten dev patlamaya çıkıyor, sonra parçalanıp noktalara dönüşerek ~15 karede sönüyor. |
| charge stage 1–16 | 16 | İki yay dönerek içe doğru kapanıyor, top oluşuyor; top dikenlerle nabız gibi atıyor. |
| destroy stage 1–9 | 9 | Yok olma / kırılma. |
| skk / sui / fhs | – | Toz ve duman bulutları. |
| Aura 1 / aur, fege / AR / F2–F4 | – | Aura alevi. Dolu ve kontur (içi boş) sürümler karşılıklı. |
| Gls Fire / Gls Flame 1–8 | 8 | Kıvrılarak yükselen alev dili. |
| EL1–5, elec 1–5 | – | Elektrik ve şimşek. |
| DUZT1–8 | 8 | Alev parçacıkları ve kıvılcım kümeleri. |
| Smear 1–4, smear1–7 | – | Hızlı uzuv ya da silah için hareket izi (smear) kamaları. |
| Brillo 1_1–1_4, Destello 01/04 | – | Parıltı ve yüzlerce ince çizgiden ışık patlaması. |

**Dolu ve kırık ikilisi:** Bulut dizilerinin çoğunda (skk, sui, fhs) her aşamanın iki
sürümü var: tek parça bir sürüm (`skk 3`) ve parçalanmış bir sürüm (`skk 3-3`,
`_f`). Dolu ile kırık arasında gidip gelmek, dağılma ve titreşim etkisi veriyor.

### Zamanlama kuralı

| Faz | Süre (12 fps) |
|---|---|
| Patlama (atak) | 2–3 kare |
| Tepe | 1–2 kare |
| Dağılma | Uzun, 10–15 kare |

## Yapım teknikleri

- **Kalın segment yığını.** Duman ya da alev bir çokgen değil. Bir çok kalın (5–10)
  çizgi üst üste bindirilerek tek bir siyah siluet kütlesi elde ediliyor
  (100–600 segment).
- **Görünmez (0 kalınlık) segmentler.** Parçaları birbirine bağlayan gizli iskelet.
  Kök tek nokta olarak kalıyor, parçalar ise birbirinden bağımsız uçabiliyor.
  Katalogdaki ince gri çizgiler bunlar; Pivot'ta görünmüyorlar.
- **Siyah siluet.** VFX'lerin çoğu düz siyah ve okunurluğu yüksek.
  - Renkli olanlar: `fire 1–6` (turuncu, sarı ve beyaz katmanlı cel-shade),
    `elec` (beyaz ve camgöbeği), `KJ punch` (kırmızı ve pembe çokgen).
- **Polyfill.** Kesik, smear, ateş ve kafatası şekilleri doldurulmuş çokgenlerle yapılmış.
- **Kılıç izi (Sword trail).** Kalınlık 9 → 8 → 7 → 6 diye inceliyor; parçalar
  görünmez tutamaklarla zincirlenmiş.
- **Ekran ve darbe efektleri:**
  - impact frame circle (234 çizgiden halka)
  - speedbackground 1–4 (hız çizgisi arka planları)
  - Sonic boom, windburst, DASH çizgileri
  - crack (çatlak), rock / rock fill (enkaz: kontur ve dolu sürüm)
- **Karakterler:** 14 segmentlik çöp adamlar.
  - KJ: kırmızı (203, 49, 25)
  - JK / Serious JK: mor (68, 0, 225)
  - DARK MODE KJ
  - Saitama
- **Yazılar ve kartlar:** "Five Seasons", "Awakened Combo", "KJ's 20 Series",
  "Stoic Bomb", "FACEKICK", "VS", "Part 2", ayrıca resimli başlık kartları (fist,
  supernova, 高圧殺拳). Hamle adı yazıyla gösteriliyor (Strongest Battlegrounds
  tarzı dövüş).

## Pivot formatı hakkında öğrenilenler

| Konu | Bulgu |
|---|---|
| Kalınlık 0 | Görünmez segment (ReadMe: "invisible (zero thickness) segments"). |
| Bükülme | `extra_values` listesi, segment başına bükülme değeri tutuyor (ör. KJ: 12 → −0.016). |
| Segment türleri | 0 çizgi, 1 daire, 2 resim, 5 yazı (kesin). 3 ve 4 daire/parlama türevleri ve 6 kare uçlu çizgi (masa ayağı, "darkness" bloğu) ise tahmin; `x24` alanı gradyan rengi gibi duruyor. |
| Çokgen bayrağı | 176 bir kez görüldü (smoke 1); muhtemelen saydamlık. |

## Bundan sonra uygulanacaklar

1. 12 fps.
2. Akıcılık. Az ama doğru anahtar poz; ön hazırlık (anticipation), takip (follow-through),
   gecikmeli uzuvlar.
3. VFX'leri aşama aşama çiz. Hızlı atak, uzun dağılma. Dolu ve kırık sürümleri
   dönüşümlü kullan, görünmez iskelet kullan.
4. Siluet okunurluğu. Arka plan sade kalsın.

## Araştırma: dövüş animasyonu zamanlaması (12 fps)

- **Twos'ta animasyon.** Anime çoğunlukla "twos" ile canlandırılır: 24 fps'de her çizim
  2 kare kalır, bu da saniyede yaklaşık 12 çizim demek. Darbenin gücü çizim sayısından
  çok zamanlamadan gelir.
- **Yumruk kalıbı.** 1–2 kare ön hazırlık (anticipation), 1 kare smear, sonra temas.
  Temas erken gelirse darbe daha sert hissettirir.
- **Smear karesi.** Tek bir smear karesi çoğu zaman yeter. Hareketin yönünü gösterir,
  silueti bozmaz.
- **Hit-stop.** Temastan sonra iki karakter birkaç kare donar. Bu, darbeye ağırlık verir
  (Street Fighter ve God of War gibi oyunlarda da aynı kural var).
- **Easing.** Gerçek hareket aniden başlamaz: önce hızlanır, sonra yavaşlar.
- **Konu.** Paketteki adlar The Strongest Battlegrounds'a gönderme yapıyor:
  - KJ: hızlı, ağır vuruşlu yakın dövüşçü.
  - Hamleler: Ravage, Swift Sweep, Collateral Ruin, Stoic Bomb.
  - Ultimate modu: 20 Series.
  - Saitama: The Strongest Hero.
