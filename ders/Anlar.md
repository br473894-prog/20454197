# Anlar (cikti/Anlar.piv)

6 karakter (Black, White, MKR, I.G, KJ, JK), kullanicinin VFX paketi. 1080x720, 15 fps, 10950 kare (12:10), 57 sahne.

Uretim: `python3 anlar.py [cikti] [sahne ...]`; `DENET=1` hata raporu basar.

| sahne | kare |
|---|---|
| giris | 1-219 |
| kj_sira | 220-362 |
| patates | 363-582 |
| sb_mim | 583-753 |
| sandalyeler | 754-1087 |
| im_gosteri | 1088-1230 |
| bomba | 1231-1469 |
| kj_cak | 1470-1622 |
| telefon | 1623-1831 |
| tunel | 1832-2109 |
| kjjk | 2110-2319 |
| limbo | 2320-2527 |
| sb_semsiye | 2528-2680 |
| halter | 2681-2885 |
| silahci | 2886-3036 |
| im_tas | 3037-3201 |
| uzay | 3202-3418 |
| kirmizi | 3419-3636 |
| kj_hiz | 3637-3777 |
| ates | 3778-3986 |
| duello | 3987-4204 |
| saklambac | 4205-4385 |
| sb_balon | 4386-4561 |
| penalti | 4562-4775 |
| klon | 4776-4968 |
| domino | 4969-5099 |
| im_yumruk | 5100-5310 |
| sihirbaz | 5311-5478 |
| elektrik | 5479-5685 |
| voleybol | 5686-5884 |
| kj_okur | 5885-6017 |
| tirpan | 6018-6192 |
| hediye | 6193-6419 |
| tahta_ | 6420-6587 |
| aurayarisi | 6588-6777 |
| olta | 6778-7018 |
| kosubandi | 7019-7185 |
| ucuc | 7186-7361 |
| sb_dovus | 7362-7569 |
| uyku | 7570-7794 |
| kapilar | 7795-8015 |
| im_elma | 8016-8163 |
| ipatla | 8164-8364 |
| agac | 8365-8516 |
| kalp | 8517-8710 |
| bilek | 8711-8906 |
| takim | 8907-9109 |
| bowling | 9110-9243 |
| korku | 9244-9440 |
| antrenman | 9441-9622 |
| asansor | 9623-9821 |
| sirayla | 9822-9993 |
| kulekur | 9994-10217 |
| halat | 10218-10393 |
| saitama | 10394-10555 |
| yumruk | 10556-10750 |
| foto | 10751-10950 |

Tek ikili sahneler: `kj_*` (KJ-JK), `im_*` (MKR-I.G), `sb_*` (siyah-beyaz), `kjjk`, `duello`, `tirpan` (MKR-JK), `silahci`, `kalp`.
Kullanici istegi: her sahne kalabalik olmasin, bol bol yalniz ikili sahne.

## Hata denetimi (an.py, Grup)
- `yumusat`: kol/bacak bir karede en cok 70 derece doner (vurus ani, donus, kesme haric).
- Rapor: `isinlanma`, `kayan`, `gomulu`, `ustuste`, `cizgi`, `uzak`.
- `cizgi`: 15 fps'te kare, yarim birimlik donusun ortasina denk gelince figur tek kare incelir. `ciz` donusun bitmis halini cizer.
- `koy(f, 0, x)` ve `otur_(f, 0)` ilk kareden gecerlidir. `gez` ayaklari kaydirmadan herhangi bir x(t) yolunu yurur.
- Rapordaki kalan `isinlanma` satirlari gokten dusus ve firlatmalar; `ustuste` satirlari asansor, ip, korku gibi bilerek sikisik anlar.
