# Anlar (cikti/Anlar.piv)

6 karakter (Black, White, MKR, I.G, KJ, JK), kullanicinin VFX paketi. 1080x720, 15 fps, 9005 kare, 45 sahne.

Uretim: `python3 anlar.py [cikti] [sahne ...]`; `DENET=1` hata raporu basar.

| sahne | kare |
|---|---|
| giris | 1-219 |
| patates | 220-439 |
| sandalyeler | 440-773 |
| bomba | 774-1012 |
| sirayla | 1013-1184 |
| telefon | 1185-1393 |
| tunel | 1394-1671 |
| kjjk | 1672-1881 |
| limbo | 1882-2089 |
| halter | 2090-2294 |
| silahci | 2295-2445 |
| uzay | 2446-2662 |
| asansor | 2663-2861 |
| kirmizi | 2862-3079 |
| ates | 3080-3288 |
| duello | 3289-3506 |
| saklambac | 3507-3687 |
| penalti | 3688-3901 |
| klon | 3902-4094 |
| domino | 4095-4225 |
| sihirbaz | 4226-4393 |
| elektrik | 4394-4600 |
| voleybol | 4601-4799 |
| tirpan | 4800-4974 |
| hediye | 4975-5201 |
| tahta_ | 5202-5369 |
| aurayarisi | 5370-5559 |
| olta | 5560-5800 |
| kosubandi | 5801-5967 |
| ucuc | 5968-6143 |
| uyku | 6144-6368 |
| kapilar | 6369-6589 |
| ipatla | 6590-6790 |
| agac | 6791-6942 |
| kalp | 6943-7136 |
| bilek | 7137-7332 |
| takim | 7333-7535 |
| bowling | 7536-7669 |
| korku | 7670-7866 |
| antrenman | 7867-8048 |
| kulekur | 8049-8272 |
| halat | 8273-8448 |
| saitama | 8449-8610 |
| yumruk | 8611-8805 |
| foto | 8806-9005 |

## Hata denetimi (an.py, Grup)
- `yumusat`: kol/bacak bir karede en cok 70 derece doner (vurus ani, donus, kesme haric).
- Rapor: `isinlanma`, `kayan`, `gomulu`, `ustuste`, `cizgi`, `uzak`.
- `cizgi`: 15 fps'te kare, yarim birimlik donusun ortasina denk gelince figur tek kare incelir. `ciz` donusun bitmis halini cizer.
- `koy(f, 0, x)` ve `otur_(f, 0)` ilk kareden gecerlidir. `gez` ayaklari kaydirmadan herhangi bir x(t) yolunu yurur.
- Rapordaki kalan `isinlanma` satirlari gokten dusus ve firlatmalar; `ustuste` satirlari asansor, ip, korku gibi bilerek sikisik anlar.
