# Saitama Moveset (notlar)

`python3 sai_moveset.py <figur kaynagi .piv>` → `cikti/Saitama_Moveset.piv` (2123 kare, 24 fps, 854×480).

| Kare (1'den) | Modul | Hareket |
|---|---|---|
| 1–112 | sai_m1_n | M1; rakip sirtustu duser, dogrulup oturur |
| 113–204 | sai_normal_n | NORMAL PUNCH; rakip geri takla atip tek dizde durur |
| 205–320 | sai_seri_n | CONSECUTIVE PUNCHES; rakip tokezleyip kicustu duser |
| 321–401 | sai_shove_n | SHOVE (dirsek); rakip kayar, yeniden gard alir |
| 402–491 | sai_upper_n | UPPERCUT; rakip havalanip sirtustu duser, basini kaldirir |
| 492–604 | sai_m1 | M1 FINISHER; havada yetisip yere capalar |
| 605–721 | sai_normal | NORMAL PUNCH FINISHER; dagi deler |
| 722–838 | sai_seri | CONSECUTIVE PUNCHES FINISHER; donen 3B kamera, son yumruk |
| 839–933 | sai_shove | SHOVE FINISHER; kalas gibi devrilir |
| 934–1046 | sai_upper | UPPERCUT FINISHER; duserken ikinci aparkat |
| 1047–1133 | sai_serious | SERIOUS MODE |
| 1134–1323 | sai_death | DEATH COUNTER |
| 1324–1562 | sai_table | TABLE FLIP |
| 1563–1804 | sai_omni | OMNI DIRECTIONAL PUNCH |
| 1805–2123 | sai_punch | SERIOUS PUNCH (anime: Boros) |

Sira: normal hareketler → finisherlar → ultlar (kullanici: normal ve finisher ayri olmali). `sai_*_n` modulleri finisher sahnesinin ilk yarisini alir, `kirp(F, t)` ile keser ve kendi sonunu yazar. Normalde rakip `gard` ile baslar ve hayatta kalir; finisherda `bitkin` baslar.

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
- `otur`: yatan rakibi dogrultur ya da ayaktakini kicustu dusurur; ayaklarin dunya konumunu kare kare tasir.
- `hold` listesine "air" ve "pitch" yazilmazsa rakip vurustan once yukselir.
- Yatay serit dolgunun kenari merdiven gibi durur; ustune egri boyunca tek kalin cizgi cek.
- Esit aralikli dis/pul halkasi cicege benzer: aciyi ve boyu rastgele, ucu sivri yap.
- Siyah zeminde figurun onunden gecen kayalari ekrandaki yerine gore ele.
