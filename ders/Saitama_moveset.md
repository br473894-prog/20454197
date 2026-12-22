# Saitama Moveset (notlar)

`python3 sai_moveset.py <figur kaynagi .piv>` → `cikti/Saitama_Moveset.piv` (2036 kare, 24 fps, 854×480).

| Kare (1'den) | Modul | Hareket |
|---|---|---|
| 1–206 | sai_m1 | Giris + HERO FOR FUN (4'lu M1, son vurus fiske) |
| 207–409 | sai_normal | NORMAL PUNCH |
| 410–555 | sai_seri | CONSECUTIVE PUNCHES |
| 556–704 | sai_shove | SHOVE |
| 705–861 | sai_upper | UPPERCUT |
| 862–1089 | sai_serious | SERIOUS MODE (uyanis) |
| 1090–1317 | sai_death | DEATH COUNTER |
| 1318–1493 | sai_table | SERIOUS TABLE FLIP |
| 1494–1652 | sai_omni | OMNI DIRECTIONAL PUNCH |
| 1653–2036 | sai_punch | SERIOUS PUNCH (final) |

## Motor (`sai_motor.py`)
- `Cape`: iki zincirli verlet kumas; `wind(t)` hikaye zamaninda. Ruzgar yana verilince okunur, yukari verilince yuzu kapatir.
- `barrage`: 3B yumruk yagmuru. Kahramanin kendi kollari ayrica cizilmesin diye el/dirsek omuza cekilir (`sai_omni.bare`).
- `kart`: tam ekran isim karti. `impact`: siyah-beyaz tek kare; kamera o sirada sabit, sallanti sonra.
- `city(gone=...)`: arka plan sehri ekran x'ine gore asama asama yikilir.

## Ogrenilenler
- Dev efektin ortasinda figur okunmuyorsa ayri plana bol (Death Counter'da 死 tek basina bir plan oldu).
- Dolu kama/isik hunisi igne demetiyle cizilmez, aralari acik kalir; ust uste binen dikey seritlerle doldur.
- Vurulan kisi etkiyle ayni anda tepki vermeli: gec kalan ucus "AI" gibi duruyor.
- Ziplatan guc planindan sonra 1–2 sn sakinlik + kucuk saka (torba, el silkeleme, indirim gunu) Saitama'yi Saitama yapiyor.
- Hareket listesi oyun rehberlerinden; pozlar ve ara sahneler kendi tasarimimiz (kaynaklarda poz tarifi yok).
