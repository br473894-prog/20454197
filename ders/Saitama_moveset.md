# Saitama Moveset (notlar)

`python3 sai_moveset.py <figur kaynagi .piv>` → `cikti/Saitama_Moveset.piv` (1632 kare, 24 fps, 854×480).

| Kare (1'den) | Modul | Hareket |
|---|---|---|
| 1–113 | sai_m1 | M1 (3 yumruk + itme tekmesi), basit finisher |
| 114–230 | sai_normal | NORMAL PUNCH, dagi delen finisher |
| 231–347 | sai_seri | CONSECUTIVE PUNCHES |
| 348–442 | sai_shove | SHOVE (dirsek), kalas gibi devrilme |
| 443–555 | sai_upper | UPPERCUT + havada ikinci aparkat |
| 556–642 | sai_serious | SERIOUS MODE (yumruk avuca, ruzgar) |
| 643–832 | sai_death | DEATH COUNTER |
| 833–1071 | sai_table | TABLE FLIP |
| 1072–1313 | sai_omni | OMNI DIRECTIONAL PUNCH |
| 1314–1632 | sai_punch | SERIOUS PUNCH (anime: Boros) |

## Cizim dili (`sade.py`, motor `sai_motor.py`)
- Siyah cop adam + beyaz pelerin, gri rakip, beyaz zemin, tek yer cizgisi. Ultlarda siyah zemin; figurun yalniz en dis kenarinda ince beyaz cizgi, uzuvlarin arasinda cizgi yok.
- Ust renk yok; istisna: Death Counter / Omni kirmizisi, final isininin acik mavisi. Darbe kareleri yalniz siyah-beyaz, kamera sabit, sallanti sonra.
- Ulti parcalari: `yumruk` (karsidan dev yumruk), `olum_firca` (死), `kaya`/`kaya3`, `yarma` (dikilen kaya sirti), `ucan`, `yildiz` (hac isinli darbe karesi). Final isininin on yuzu `sai_punch.kenar`.

## Oyundan / animeden alinan akis
- Death Counter: rakibin arkasinda kalkmis yumruk → 死 → karanlikta buyuyen kirmizi yumruk ve iki beyaz goz → ic ice yaylar, yer boyunca kaya sirti.
- Table Flip: el topraga girer, catlak rakibin cevresini dolasir, "KILLER MOVE / SERIOUS SERIES", tabla devrilir, gezegenin yarisi dagilir.
- Omni: doner ve basar, kayadan kayaya beyaz cizgiler, rakip bosta tek basina, dort bir yandan yumruk kubbesi, siyah-beyaz hac.
- Serious Punch: gokten isin → omuzdan cekilmis yumruga kayan yakin plan → isin yumrukta ikiye ayrilir → beyaz → arkadan acilan daire gokyuzu → uzay → ikiye ayrilmis bulutlar.

## Ogrenilenler
- Pelerin, govde cok egilince kafaya dolanir: egilme boyunca geriye dogru sabit ruzgar ver (−30, −6).
- `hold` listesine "air" ve "pitch" yazilmazsa rakip vurustan once yukselir.
- Yatay serit dolgunun kenari merdiven gibi durur; ustune egri boyunca tek kalin cizgi cek.
- Esit aralikli dis/pul halkasi cicege benzer: aciyi ve boyu rastgele, ucu sivri yap.
- Siyah zeminde figurun onunden gecen kayalari ekrandaki yerine gore ele.
