# MKR + I.G ortak moveset (notlar)

`python3 mi_moveset.py <figur kaynagi .piv>` → `cikti/MKR_IG_Moveset.piv` (1156 kare, 24 fps, 854×480).

Kullanici karari: ikisi **takim**, gri rakibe karsi; silahlar **karisik** (cogu hareket yumruk/tekme). Saitama'daki sade normal hareketleri daha cok sevdi; bu yuzden sade 2B, temel hareket ve finisherlarda 3B cekim yok; ultta iki kisa 3B an var. Siyah-beyaz kareler yalniz finisherlarda ve ultta.

| Kare (1'den) | Modul | Hareket |
|---|---|---|
| 1–112 | mi_m1 | M1; rakip ikisinin arasinda gider gelir, MKR egilir, rakip ustunden ucar |
| 113–220 | mi_vole | VOLLEY; aparkat → havada tekme → uzatilan kola carpar |
| 221–311 | mi_supur | SWEEP SLAM; I.G supurur, MKR havadan iki yumrukla capar |
| 312–414 | mi_tirpan | SCYTHE THROW; I.G sapla iter, MKR tirpanla takip basinin ustunden atar |
| 415–536 | mi_sandvic | SANDWICH FINISHER; iki yandan yumruk, sonra yumruklar tokusur |
| 537–652 | mi_capraz | CROSS CUT FINISHER; capraz gecis, ust yari kayar |
| 653–780 | mi_gok | SKY SPIKE FINISHER; MKR firlatir ve sirtini basamak yapar, I.G gokten civiler |
| 781–1156 | mi_ult | HANDSHAKE (ortak ult, 404) |

## Motor (`ikili.py`, `sade.py` ustune)
- `Er`: silah tutabilen figur. `sa` DUNYA acisidir (0 sag, 90 yukari, 180 sol), `sx, sy` kabzanin gogse gore yeri, `iki`/`sl` sol el, `yan` tirpan bicaginin tarafi (yumusak gecirilince sap kendi ekseninde doner).
- `mkr()` one egik ve gergin, `ig()` dik gardli: iki karakter durustan ayrilir.
- `sahne()`: `cek()`'in cok kisilik hali; `ciz` verilirse figurleri sahne kendisi cizer (kesilen rakip, yere sapli mizrak).
- `yuzustu`, `dus(taban=360)`: rakibin farkli inisleri.

## Ogrenilenler
- Takim hissi vurustan degil, birbirine yer acmaktan geliyor: MKR egilir, sirtini basamak yapar; yumruklar rakip gidince tokusur.
- `air` anahtarindan sonra inise kadar ikinci bir `air=1` koyulmazsa bacaklar havada yavas yavas duzelir.
- Tirpan 118 + bicak 106 birim: alttan savururken kabza yerden en az 150 yukarida olmali, yoksa bicak zemine girer.
- `rh/lh` govde egiminden etkilenmez (kalca eksenine gore): one kapaklanan figurde eller asagi (u < 0) verilmeli.

## Ortak ult: HANDSHAKE / 404 (`mi_ult.py`)
Kullanici secimi: "404: El sikisma", 2B temel + birkac 3B an. Fikir ana projeden: orada MKR'nin "Join me" teklifini I.G ihanetle bitirir; burada gercekten sikar.

Akis: JOIN ME → sikisma → 3B guclenme (rakip arkadan kosar) → eli birakmadan katir tekmesi → savurma, ucan diz → MKR I.G'nin ustunden asip havada iki yumruk → rakibin icinden tokalasma (siyah-beyaz) → 3B donmus an → pikseller "404" olur, dagilir → MKR son pikseli ezer, I.G eline bakar.

- El sikisma hareketin kendisi: `el(t)` tutusan ellerin yeri, iki figur de `touch` ile ona baglanir. Tekme ve savurma bu noktanin etrafinda doner.
- `hucreler(R)` figuru 13 birimlik izgaraya cevirir; "404" 44 kare, rakip de asagi yukari o kadar. Artan kareler kuculup kaybolur.
- `kare()`: bir kalin dolgu + dort ince kenar; yalniz yatay cizgiyle yapinca yanlari tirtikli duruyor.
- `serit()`: govdeleri saran serit, kameraya uzak yarisi figurden once, yakin yarisi sonra cizilir.
- Hiz cizgilerini `once` icinde (figurlerin arkasinda) ciz; `ek` icinde figurun kafasindan geciyor.
- Siyah-beyaz karede ust uste gelen siluetler birlesiyor: her figurun altina zemin renginde 9 birim kalin kopya koy.
- Renk: MKR kirmizi, I.G zeytin sarisi (`#919100`, kullanicinin guclu I.G rengi).
